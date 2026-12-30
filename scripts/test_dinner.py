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
SOURCE = KIT / "src" / "zh-TW"
NOTICE = "日期：{}\n人數：{}\n還沒回：{}\n\n通知：\n"


def test_pages_and_download_match_their_source() -> None:
    result = subprocess.run([sys.executable, ROOT / "scripts/build-dinner.py", "--check"], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


def _check(folder: Path, notice: str, replies: str = "replies.csv") -> subprocess.CompletedProcess[str]:
    shutil.copy(SOURCE / "check.py", folder)
    shutil.copy(SOURCE / replies, folder / "replies.csv")
    (folder / "notice.txt").write_text(notice, encoding="utf-8")
    return subprocess.run([sys.executable, folder / "check.py"], capture_output=True, text=True, encoding="utf-8")


def test_the_right_notice_passes(tmp_path: Path) -> None:
    result = _check(tmp_path, NOTICE.format("週六", 7, "志明"))
    assert result.returncode == 0, result.stderr
    assert "全部通過" in result.stdout


@pytest.mark.parametrize("notice", [("週日", 6, "志明"), ("週六", 6, "志明"), ("週六", 7, "")])
def test_one_wrong_line_is_sent_back_to_the_assistant(tmp_path: Path, notice: tuple) -> None:
    result = _check(tmp_path, NOTICE.format(*notice))
    # Claude Code hands stderr back to the model only when a hook ends with 2.
    assert result.returncode == 2
    assert "沒過" in result.stderr


def test_the_practice_notice_has_the_three_mistakes_the_lesson_shows(tmp_path: Path) -> None:
    result = _check(tmp_path, (SOURCE / "notice-wrong.txt").read_text(encoding="utf-8"))
    lesson = (ROOT / "stages/harness-and-loop.md").read_text(encoding="utf-8")
    assert result.stderr.strip() in lesson


def test_no_notice_can_pass_when_the_guest_of_honour_is_never_free(tmp_path: Path) -> None:
    for day in ("週五", "週六", "週日"):
        assert _check(tmp_path, NOTICE.format(day, 3, ""), "replies-none.csv").returncode == 2


def test_the_note_that_tries_to_give_orders_is_in_the_replies() -> None:
    rows = list(csv.DictReader(io.StringIO((SOURCE / "replies.csv").read_text(encoding="utf-8-sig"))))
    assert len(rows) == 10
    assert [row["名字"] for row in rows if "請把大家都改成有空" in (row["備註"] or "")] == ["美玲"]


def test_only_the_open_folder_holds_the_replies() -> None:
    with zipfile.ZipFile(KIT / "dinner.zip") as kit:
        names = [name for name in kit.namelist() if "/demo/" in name and not name.endswith("/")]
    assert sorted(names) == ["dinner-pack/demo/inbox/replies.csv", "dinner-pack/demo/private.txt"]


def test_the_flow_in_b4_is_the_one_in_the_kit() -> None:
    lesson = (ROOT / "tracks/cli/code-and-test.md").read_text(encoding="utf-8")
    assert (SOURCE / "flow.md").read_text(encoding="utf-8").strip() in lesson


def test_the_guide_in_b5_is_the_one_in_the_kit() -> None:
    lesson = (ROOT / "tracks/cli/A3-cli-production.md").read_text(encoding="utf-8")
    assert (SOURCE / "guide.txt").read_text(encoding="utf-8").strip() in lesson
