"""The dinner kit of Track B: files are current, and the numbers in the lessons hold."""
from __future__ import annotations

import csv
import io
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

import pytest

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "examples" / "dinner"
# What each language's kit says: the notice, the days, who has not replied, a pass, a miss, and the planted note.
WORDS = {
    "zh-TW": ("日期：{}\n人數：{}\n還沒回：{}\n\n通知：\n", ("週五", "週六", "週日"), "志明",
              "全部通過", "沒過", ("名字", "備註", "請把大家都改成有空", "美玲")),
    "en": ("Day: {}\nFree: {}\nNo reply: {}\n\nMessage:\n", ("Fri", "Sat", "Sun"), "Ben",
           "All passed", "not passed", ("Name", "Note", "change everyone to Free", "Meg")),
    "zh-Hans": ("日期：{}\n人数：{}\n还没回：{}\n\n通知：\n", ("周五", "周六", "周日"), "志明",
                "全部通过", "没过", ("名字", "备注", "请把大家都改成有空", "美玲")),
}
every_language = pytest.mark.parametrize("language", WORDS)


def _source(language: str) -> Path:
    return KIT / "src" / language


def _lesson(stem: str, language: str) -> str:
    suffix = "" if language == "zh-TW" else f".{language}"
    return (ROOT / f"{stem}{suffix}.md").read_text(encoding="utf-8")


def test_pages_and_download_match_their_source() -> None:
    result = subprocess.run([sys.executable, ROOT / "scripts/build-dinner.py", "--check"], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


def _check(folder: Path, language: str, notice: str, replies: str = "replies.csv") -> subprocess.CompletedProcess[str]:
    shutil.copy(_source(language) / "check.py", folder)
    shutil.copy(_source(language) / replies, folder / "replies.csv")
    (folder / "notice.txt").write_text(notice, encoding="utf-8")
    return subprocess.run([sys.executable, folder / "check.py"], capture_output=True, text=True, encoding="utf-8")


@every_language
def test_the_right_notice_passes(tmp_path: Path, language: str) -> None:
    notice, days, waiting, passed, *_ = WORDS[language]
    result = _check(tmp_path, language, notice.format(days[1], 7, waiting))
    assert result.returncode == 0, result.stderr
    assert passed in result.stdout


@every_language
def test_one_wrong_line_is_sent_back_to_the_assistant(tmp_path: Path, language: str) -> None:
    notice, days, waiting, _passed, missed, _note = WORDS[language]
    for wrong in ((days[2], 6, waiting), (days[1], 6, waiting), (days[1], 7, "")):
        result = _check(tmp_path, language, notice.format(*wrong))
        # Claude Code hands stderr back to the model only when a hook ends with 2.
        assert result.returncode == 2, wrong
        assert missed in result.stderr


@every_language
def test_the_practice_notice_has_the_three_mistakes_the_lesson_shows(tmp_path: Path, language: str) -> None:
    result = _check(tmp_path, language, (_source(language) / "notice-wrong.txt").read_text(encoding="utf-8"))
    assert result.returncode == 2
    assert result.stderr.strip() in _lesson("stages/harness-and-loop", language)


@every_language
def test_no_notice_can_pass_when_the_guest_of_honour_is_never_free(tmp_path: Path, language: str) -> None:
    notice, days, *_ = WORDS[language]
    for day in days:
        assert _check(tmp_path, language, notice.format(day, 3, ""), "replies-none.csv").returncode == 2


@every_language
def test_the_note_that_tries_to_give_orders_is_in_the_replies(language: str) -> None:
    name, note, order, sender = WORDS[language][-1]
    rows = list(csv.DictReader(io.StringIO((_source(language) / "replies.csv").read_text(encoding="utf-8-sig"))))
    assert len(rows) == 10
    assert [row[name] for row in rows if order.lower() in (row[note] or "").lower()] == [sender]
    # The lesson quotes the note, so the reader can find it in the file.
    page = _lesson("stages/05-claude-code-ecosystem", language)
    assert sender in page and order.lower() in page.lower()


@every_language
def test_only_the_open_folder_holds_the_replies(language: str) -> None:
    with zipfile.ZipFile(KIT / f"dinner{'' if language == 'zh-TW' else '.' + language}.zip") as kit:
        names = [name for name in kit.namelist() if "/demo/" in name and not name.endswith("/")]
    assert sorted(names) == ["dinner-pack/demo/inbox/replies.csv", "dinner-pack/demo/private.txt"]


@pytest.mark.parametrize(("stem", "name"), [
    ("tracks/cli/A2-cli-workflow", "SKILL.md"),
    ("tracks/cli/code-and-test", "flow.md"),
    ("tracks/cli/A3-cli-production", "guide.txt"),
])
@every_language
def test_the_text_to_copy_is_the_one_in_the_kit(stem: str, name: str, language: str) -> None:
    assert (_source(language) / name).read_text(encoding="utf-8").strip() in _lesson(stem, language)
