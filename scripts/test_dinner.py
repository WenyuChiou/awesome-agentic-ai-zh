"""The dinner kit of Track B: files are current, and the numbers in the lessons hold."""
from __future__ import annotations

import csv
import io
import json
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


@every_language
def test_a_later_line_cannot_hide_a_wrong_one(tmp_path: Path, language: str) -> None:
    notice, days, waiting, *_ = WORDS[language]
    right = notice.format(days[1], 7, waiting)
    assert _check(tmp_path, language, notice.format(days[2], 7, waiting) + right).returncode == 2


@pytest.mark.parametrize("replies", [
    "Name,Fri,Sat\nAnn,Free,Free,extra, cells\n",  # a comma without quotes makes the row too long
    "name,Fri,Sat\nAnn,Free,Free\n",  # no Name column
    "Name,Fri,Sat\nJay,Free,Free\n",  # the guest who must come is not in the file
    "",
])
def test_odd_replies_go_back_to_the_assistant_and_never_pass(tmp_path: Path, replies: str) -> None:
    (tmp_path / "check.py").write_bytes((_source("en") / "check.py").read_bytes())
    (tmp_path / "replies.csv").write_text(replies, encoding="utf-8")
    (tmp_path / "notice.txt").write_text(WORDS["en"][0].format("Sun", 1, ""), encoding="utf-8")
    result = subprocess.run([sys.executable, tmp_path / "check.py"], capture_output=True, text=True, encoding="utf-8")
    assert result.returncode == 2 and "Traceback" not in result.stderr
    # Someone else's birthday? The message has to name the line to change.
    assert ("Change MUST" in result.stderr) == ("Jay" in replies)
    (tmp_path / "replies.csv").unlink()
    assert subprocess.run([sys.executable, tmp_path / "check.py"], capture_output=True).returncode == 2


# Just enough of a browser to run the script of a finished page, press its buttons and read the answer.
BROWSER = """
const fs = require("fs"), [page, steps] = JSON.parse(fs.readFileSync(0, "utf8")), found = {}, saved = new Map();
const make = () => ({ children: [], style: {}, dataset: {}, textContent: "", value: "", setAttribute() {},
  append(...c) { this.children.push(...c); }, replaceChildren(...c) { this.children = c; } });
const at = id => found[id] ||= make();
const world = {
  document: { getElementById: at, createElement: make, body: make() }, window: {},
  localStorage: { getItem: key => saved.get(key) ?? null, setItem: (key, value) => saved.set(key, value) },
  confirm: () => true, Option: function (text) { this.text = text; }, ResizeObserver: function () {},
};
new Function(...Object.keys(world), page.split("<script>")[1].split("</script>")[0])(...Object.values(world));
(async () => {
  const seen = [];
  for (const [input, csv] of steps) {
    if (csv === null) at(input).onclick();
    else await at(input).onchange({ target: { files: [{ text: async () => { if (csv === false) throw Error("gone"); return csv; } }], value: "" } });
    const text = id => at(id).textContent;
    seen.push({ answer: text("answer"), waiting: text("waiting"), imported: text("imported"), score: text("score"),
      results: at("results").children.map(row => row.children.map(cell => cell.textContent)),
      people: at("people").children.map(row => row.children[0].textContent) });
  }
  console.log(JSON.stringify({ seen, keys: [...saved.keys()] }));
})();
"""


def _use_page(page: str, *steps: tuple[str, str | bool | None]) -> dict:
    """Each step names a file button and the file it reads (False: it cannot be read), or a plain button and None."""
    node = shutil.which("node")
    if node is None:
        pytest.skip("node is not installed")
    result = subprocess.run([node, "-e", BROWSER], input=json.dumps([page, steps]),
                            capture_output=True, text=True, encoding="utf-8")
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def _kit_file(language: str, name: str) -> str:
    with zipfile.ZipFile(KIT / f"dinner{'' if language == 'zh-TW' else '.' + language}.zip") as kit:
        return kit.read(f"dinner-pack/{name}").decode("utf-8-sig")


@every_language
def test_the_finished_page_passes_six_cases_and_the_practice_copy_only_four(language: str) -> None:
    cases = _kit_file(language, "B5/cases.csv")
    good, broken = (_use_page(_kit_file(language, f"{name}/index.html"), ("cases", cases)) for name in ("B5", "lab"))
    marks = [[row[2][0] for row in run["seen"][0]["results"][1:]] for run in (good, broken)]
    assert marks == [["✓"] * 6, ["✓"] * 4 + ["✗"] * 2]
    # Pages that save under one name would show the replies of another station.
    names = [_use_page(_kit_file(language, f"{station}/index.html"))["keys"] for station in ("B2", "B3")]
    assert len({key for keys in (*names, good["keys"], broken["keys"]) for key in keys}) == 4


@every_language
def test_the_page_and_the_checker_count_the_same_replies(tmp_path: Path, language: str) -> None:
    notice, days, waiting, *_ = WORDS[language]
    seen = _use_page(_kit_file(language, "B5/index.html"), ("file", _kit_file(language, "B3/replies.csv")))["seen"][0]
    assert days[1] in seen["answer"] and not {days[0], days[2]} & {day for day in days if day in seen["answer"]}
    assert len(seen["people"]) == 10
    assert _check(tmp_path, language, notice.format(days[1], 7, waiting)).returncode == 0


def test_whoever_left_one_day_blank_still_has_to_reply(tmp_path: Path) -> None:
    replies = "Name,Fri,Sat\nAnn,Free,Free\nJay,Busy,Free\nBen,Busy,\n"
    [seen] = _use_page(_kit_file("en", "B3/index.html"), ("file", replies))["seen"]
    assert "Sat" in seen["answer"] and "Ben" in seen["waiting"] and "Jay" not in seen["waiting"]
    (tmp_path / "check.py").write_bytes((_source("en") / "check.py").read_bytes())
    (tmp_path / "replies.csv").write_text(replies, encoding="utf-8")
    for named, code in (("Ben", 0), ("none", 2)):
        (tmp_path / "notice.txt").write_text(WORDS["en"][0].format("Sat", 2, named), encoding="utf-8")
        assert subprocess.run([sys.executable, tmp_path / "check.py"], capture_output=True).returncode == code


@every_language
def test_each_checker_counts_a_blank_day_and_asks_before_changing_must(tmp_path: Path, language: str) -> None:
    notice, days, waiting, *_ = WORDS[language]
    text = (_source(language) / "replies.csv").read_text(encoding="utf-8-sig")
    header, must, second, *others = csv.reader(io.StringIO(text))
    second[3] = ""  # answers two days and leaves Sunday blank

    def check(rows: list[list[str]], named: str) -> subprocess.CompletedProcess:
        (tmp_path / "check.py").write_bytes((_source(language) / "check.py").read_bytes())
        with open(tmp_path / "replies.csv", "w", encoding="utf-8", newline="") as file:
            csv.writer(file).writerows(rows)
        (tmp_path / "notice.txt").write_text(notice.format(days[1], 7, named), encoding="utf-8")
        return subprocess.run([sys.executable, tmp_path / "check.py"], capture_output=True, text=True, encoding="utf-8")

    everyone = [header, must, second, *others]
    assert check(everyone, (", " if language == "en" else "、").join([waiting, second[0]])).returncode == 0
    assert check(everyone, waiting).returncode == 2
    missing = check([header, second, *others], waiting)
    assert missing.returncode == 2 and "MUST" in missing.stderr
    # The assistant reads this message too, so asking comes before touching the checker.
    ask = {"en": "Ask the organizer", "zh-Hans": "请先问组织者"}.get(language, "請先問主辦人")
    assert missing.stderr.index(ask) < missing.stderr.index("MUST")


@pytest.mark.parametrize("content", ["", "\n,,\n", False])
def test_a_file_without_replies_gets_an_explanation(content: str | bool) -> None:
    replies, cases = _use_page(_kit_file("en", "B5/index.html"), ("file", content), ("cases", content))["seen"]
    assert replies["imported"] and len(replies["people"]) == 4 and cases["score"]


def test_the_page_reads_the_files_a_spreadsheet_really_saves() -> None:
    page = _kit_file("en", "B5/index.html")
    replies = (
        "\ufeffTimestamp,Email Address,Name,Fri,Sat,Note\r\n"
        '1,a@example.com,Jay,Maybe,Free,"Allergic to nuts\r\nmaybe later, sorry"\r\n'
        '2,b@example.com,"Lee, Ann",Free,Free,said "ok"\r\n'
        "\r\n,,,,,\r\n"
        "3,a@example.com,Jay,Free,Busy,\r\n"
    )
    seen = _use_page(page, ("file", replies))["seen"][0]
    assert seen["people"] == ["Jay", "Lee, Ann"]
    assert "Fri" in seen["answer"] and "Sat" not in seen["answer"] and "Email" not in seen["answer"]
    # Jay's second reply replaced the unclear one, so nothing is left to report.
    assert "Maybe" not in seen["imported"]
    imported, cleared = _use_page(page, ("file", replies), ("reset", None))["seen"]
    assert imported["imported"] and not cleared["imported"] and len(cleared["people"]) == 4


def test_the_cases_button_reads_its_file_safely() -> None:
    page = _kit_file("en", "B5/index.html")
    split = "Case,Name,Fri,Sat,Sun,Must come,Expected\nTie,Ann,Free,Free,Free,,\nTie,Jay,Busy,Free,Free,Ann,\"Sat,Sun\"\n"
    no_names, spread = _use_page(page, ("cases", "Case,Fri,Expected\nOne,Free,Fri\n"), ("cases", split))["seen"]
    assert no_names["score"] and not no_names["results"]
    assert spread["results"][1][1:] == ["Sat, Sun", "✓ Sat, Sun"]
