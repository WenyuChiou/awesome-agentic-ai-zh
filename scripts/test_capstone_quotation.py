"""The downloadable exercise and the two worked examples must tell the same story."""

from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile

import pytest

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "examples/capstone/quotation-review/materials"
LOCALES = (("zh-TW", ""), ("zh-Hans", ".zh-Hans"), ("en", ".en"))


def sheet(path, number):
    with zipfile.ZipFile(path) as workbook:
        strings = []
        if "xl/sharedStrings.xml" in workbook.namelist():
            strings = [
                "".join(e.itertext())
                for e in ET.fromstring(workbook.read("xl/sharedStrings.xml"))
            ]
        xml = ET.fromstring(workbook.read(f"xl/worksheets/sheet{number}.xml"))
    cells = {}
    for cell in xml.findall(".//{*}c"):
        value = cell.findtext("{*}v", "")
        if cell.get("t") == "s":
            value = strings[int(value)]
        elif cell.get("t") == "inlineStr":
            value = "".join(cell.itertext())
        cells[cell.get("r")] = (value, cell.findtext("{*}f"))
    return cells


@pytest.mark.parametrize("locale,suffix", LOCALES)
def test_kit_contains_both_rounds_and_matches_links(locale, suffix):
    folder = KIT / locale
    expected = {
        "start.txt", "quotes.xlsx", "history.csv", "next-week/C.html",
        "attachments/Q17.pdf", "attachments/Q28.pdf",
        "reference/round-1.xlsx", "reference/round-2.xlsx",
        *(f"pages/{key}.html" for key in "ABC"),
        *(f"batch-{1 if n <= 12 else 2}/E{n:02}.txt" for n in range(1, 19)),
    }
    with zipfile.ZipFile(folder.with_suffix(".zip")) as kit:
        assert sorted(kit.namelist()) == sorted(expected)
        for name in expected:
            assert kit.read(name) == (folder / name).read_bytes()
    start = (folder / "start.txt").read_text(encoding="utf8")
    # The downloaded directions must preserve the first report before round two.
    assert start.index("work.xlsx") < start.index("0900.xlsx") < start.index("batch-2")
    assert start.index("batch-2") < start.rindex("work.xlsx") < start.index("1100.xlsx")
    # The reader writes both reports, so each has its own file and neither is in the kit.
    assert start.index("0900.xlsx") < start.index("0900.txt") < start.index("batch-2") < start.index("1100.txt")
    assert not {"0900.txt", "1100.txt"} & expected
    text = (ROOT / f"CAPSTONE{suffix}.md").read_text(encoding="utf8")
    visible = re.sub(r"<details.*?</details>", "", text, flags=re.S)
    assert f"materials/{locale}.zip)" in visible
    for name in ("start.txt", "quotes.xlsx", "reference/round-1.xlsx", "reference/round-2.xlsx"):
        assert f"materials/{locale}/{name})" in visible
    for target in ("track-a-project", "track-b-project"):
        assert visible.index(f"](#{target})") < visible.index(f'id="{target}"')
    assert f"quote-to-report{suffix}.png)" in visible
    assert visible.index("0900.xlsx") < visible.index("1100.xlsx")
    steps, _, done = visible.partition(f"materials/{locale}/reference/round-2.xlsx)")
    done = done.split("quotation-review/README", 1)[0]
    for name in ("0900.xlsx", "1100.xlsx", "0900.txt", "1100.txt"):
        assert f"`{name}`" in steps and f"`{name}`" in done
    # Every value the first answer sheet adds for B is on the page too.
    answer = sheet(folder / "reference/round-1.xlsx", 1)
    assert (answer["E8"][0], answer["D9"][0], answer["E9"][0]) == ("2", "Q28", "1")
    assert answer["L9"][0] in visible and answer["D9"][0] in visible
    assert visible.count("~~~text") >= 3
    assert all(term in visible for term in ("E08", "E10", "E18", "10,500", "9,600", "900", "work.xlsx"))


@pytest.mark.parametrize("locale", [locale for locale, _ in LOCALES])
def test_quotes_survive_the_delivery_update(locale):
    folder = KIT / locale
    before = sheet(folder / "quotes.xlsx", 1)
    first, later = [folder / f"reference/round-{i}.xlsx" for i in (1, 2)]
    a, b = sheet(first, 1), sheet(later, 1)
    assert float(before["K8"][0]) == 11100
    assert before["O8"][0] and before["O8"] == a["O8"] == b["O8"]
    assert [float(a[k][0]) for k in ("C5", "K8", "K9", "J9", "P8", "P9")] == [
        120, 10500, 9600, 12, 95, 88,
    ]
    assert not a.get("P10", ("",))[0]
    for row in range(8, 11):
        for col in "IJK":
            key = col + str(row)
            assert before[key][1] and before[key][1] == a[key][1] == b[key][1]
    assert "E18" not in a["M9"][0] and "E18" in b["M9"][0]
    assert "16:00" in b["L9"][0]
    assert {k for k in a.keys() | b.keys() if re.fullmatch(r"[B-R](8|9|10)", k)
            and a.get(k) != b.get(k)} == {"L9", "M9", "N9"}
    for key in ("D8", "D9", "D10"):
        assert sheet(first, 2)[key] == sheet(later, 2)[key]
    assert any("E18" in value for value, _ in sheet(later, 4).values())


def test_repacking_gives_every_reader_the_same_bytes(tmp_path):
    """The pack script is the only way to change a kit, and it always writes the same file."""
    copy = tmp_path / "materials"
    shutil.copytree(KIT, copy, ignore=shutil.ignore_patterns("*.zip", "__pycache__"))
    subprocess.run([sys.executable, "-B", str(copy / "generate.py"), "--zip-only"],
                   check=True, capture_output=True, timeout=60)
    start = runpy.run_path(str(KIT / "generate.py"))["START"]
    for (locale, _), text in zip(LOCALES, start, strict=True):
        assert (copy / f"{locale}.zip").read_bytes() == (KIT / f"{locale}.zip").read_bytes()
        assert (KIT / locale / "start.txt").read_text(encoding="utf8") == text + "\n"


def test_approval_lesson_ships_the_reviewed_skill_and_a_manual_exit():
    folder = KIT.parent
    for locale, suffix in LOCALES:
        archive = f"skills/{locale}.zip"
        source = folder / f"SKILL{suffix}.md"
        with zipfile.ZipFile(folder / archive) as bundle:
            assert bundle.namelist() == ["quotation-review/SKILL.md"]
            assert bundle.read(bundle.namelist()[0]).decode("utf8") == source.read_text(encoding="utf8")
        capstone = (ROOT / f"CAPSTONE{suffix}.md").read_text(encoding="utf8")
        name = f"README{suffix}.md"
        assert f"quotation-review/{name})" in capstone.split("<details", 1)[0]
        lesson = (folder / name).read_text(encoding="utf8")
        assert f"CAPSTONE{suffix}.md#track-a-project" in lesson
        assert f"({archive})" in lesson
        assert lesson.index("Manually trigger a flow") < lesson.index("Update a row") < lesson.index("Scheduled cloud flow")
        setup = lesson.split("Scheduled cloud flow", 1)[0].rsplit("~~~", 1)[-1]
        assert all(term in setup for term in ("reference/round-1.xlsx", "`Review`", "`Q28`", "`Pending`", "`QuoteLab`"))
        assert "Skip forwards" not in lesson and "that arrived at 11 am" not in lesson
        assert lesson.index("Get emails (V3)") < lesson.index("Start and wait for an approval")
        assert lesson.index("`Approve`") < lesson.index("Update a row")
        assert "QuoteID\tTotal\tDue\tSource\nQ28\t9600\tPending\tE10" in lesson
        assert all(term in lesson for term in ("MCP", "09:00", "E10 + E18", "16:00 Taipei"))
