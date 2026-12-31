"""Exercise the offline files of the optional second project of Track B, in every edition."""
import csv
import importlib.util
from io import BytesIO, StringIO
from pathlib import Path
import re
from unicodedata import east_asian_width
from zipfile import ZipFile

import pytest

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "examples/ledger"
SPEC = importlib.util.spec_from_file_location("build_ledger", Path(__file__).with_name("build-ledger.py"))
build = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(build)
CHAPTERS = (
    "tracks/cli/A1-cli-intro", "tracks/cli/A2-cli-workflow",
    "stages/05-claude-code-ecosystem", "tracks/cli/code-and-test", "tracks/cli/A3-cli-production",
)


@pytest.mark.parametrize("locale,suffix", build.LOCALES.items())
def test_shipped_kit_matches_sources_and_the_five_steps(locale, suffix):
    path = KIT / f"ledger{suffix}.zip"
    guide = (KIT / f"README{suffix}.md").read_text(encoding="utf-8")
    assert f"]({path.name})" in guide
    with ZipFile(path) as kit, ZipFile(BytesIO(build.bundle(locale))) as expected:
        assert len(kit.namelist()) == len(set(kit.namelist())) == 17
        assert set(kit.namelist()) == set(expected.namelist())
        for name in expected.namelist():
            assert name.startswith("ledger/") and ".." not in Path(name).parts
            assert kit.read(name) == expected.read(name), name
        assert kit.read("ledger/check-ledger/SKILL.md").startswith(b"---\nname: check-ledger\n")
        for bill in ("A.csv", "B.csv"):
            assert kit.read("ledger/demo/inbox/" + bill) == kit.read("ledger/bills/" + bill)
        assert {p.split("/")[-1] for p in kit.namelist() if "/inbox/" in p} == {"A.csv", "B.csv"}
        assert kit.read("ledger/demo/private.txt").strip()
        lab = kit.read("ledger/lab/index.html").decode()
        assert "const claims = rows.filter(r => r.claim);" in lab and 'id="labWarning"' in lab
        for i, chapter in enumerate((None,) + CHAPTERS):
            folder = f"B{i}" if i else "work"
            page = kit.read(f"ledger/{folder}/index.html").decode()
            assert f'<html lang="{locale}">' in page
            assert "default-src 'none'" in page
            assert not re.search(r'<(?:script|img|link)\b[^>]*(?:src|href)=', page)
            for step, control in enumerate(("claims", "category", "csv", "chart", "download"), 1):
                assert (f'id="{control}"' in page) == (step <= i)
            assert ('id="monthlyClaim"' in page) == (i >= 4)
            if i >= 4:
                assert 'now.filter(r => r.claim)' in page and 'id="labWarning"' not in page
            if not chapter:
                continue
            # The guide has every step on one page. Each one names the chapter that taught the method.
            lesson = (ROOT / f"{chapter}{suffix}.md").read_text(encoding="utf-8")
            assert f'id="ledger-b{i}"' in lesson
            assert f"{chapter}{suffix}.md#ledger-b{i}" in guide
            step = guide.split(f'<a id="step-{i}"></a>', 1)[1].split("\n## ", 2)[1]
            assert "```text\n" in step
            screen = KIT / "screens" / f"B{i}{suffix}.png"
            assert screen.read_bytes().startswith(b"\x89PNG") and f"](screens/{screen.name})" in step


@pytest.mark.parametrize("locale", build.LOCALES)
def test_statement_identity_and_totals_survive_the_month_boundary(locale):
    _, entries = build.data(locale, 4)
    january = [r for r in entries if r["date"].startswith("2026-01")]
    assert [r["amount"] for r in january] == [80, 130, 150, 300, -100]
    assert sum(r["amount"] for r in january if r["claim"]) == 210
    assert sum(r["amount"] for r in january) == 560
    with ZipFile(BytesIO(build.bundle(locale))) as kit:
        def bill(name):
            content = kit.read(f"ledger/bills/{name}.csv").decode()
            row, = csv.DictReader(StringIO(content))
            return row

        first, second, another, missing = map(bill, ("A", "B", "another", "missing"))
        assert list(first) != list(second)
        assert first == dict(another, id=first["id"]) and first["id"] != another["id"]
        assert missing["date"] == ""
        expected = {r["id"]: (r["date"], r["name"], r["amount"]) for r in entries if r not in january}
        assert expected == {r["id"]: (r["date"], r["name"], int(r["amount"])) for r in (first, second)}
        assert sum(x[2] for x in expected.values()) == 180
        assert 180 + int(another["amount"]) == 240


@pytest.mark.parametrize("locale,suffix", build.LOCALES.items())
def test_the_guide_states_the_amounts_that_the_kit_produces(locale, suffix):
    guide = (KIT / f"README{suffix}.md").read_text(encoding="utf-8")
    steps = [part.split("\n## ", 2)[1] for part in re.split(r'<a id="step-\d"></a>', guide)[1:]]
    _, entries = build.data(locale, 4)
    january = [r for r in entries if r["date"].startswith("2026-01")]
    meals = [r["amount"] for r in january[:3]]
    claimed = sum(r["amount"] for r in january if r["claim"])
    assert (sum(meals), claimed) == (360, 210)
    for step, amounts in zip(steps, (
        (sum(meals), claimed, meals[0]),
        (sum(r["amount"] for r in january), claimed),
        (560 + 60, 560 + 180, 180),
        (560, 210, 180),
        (180, 240),
    ), strict=True):
        assert all(re.search(rf"\*\*[^*]*\b{amount}\b[^*]*\*\*", step) for amount in amounts), (suffix, amounts)


@pytest.mark.parametrize("locale,suffix", build.LOCALES.items())
def test_b3_navigation_explains_mcp_with_the_replies_everyone_uses(locale, suffix):
    home = (ROOT / f"README{suffix}.md").read_text(encoding="utf-8")
    line, = [row for row in home.splitlines() if "<strong>B3</strong>" in row]
    assert f'href="{CHAPTERS[2]}{suffix}.md"' in line and "<strong>MCP</strong>" in line
    assert "Google" in line and "Model Context Protocol" in line
    # One example runs through B1 to B5. The ledger and the recipe are other projects.
    term, stale = {"zh-TW": ("回覆", ("帳單", "食譜")), "zh-Hans": ("回复", ("账单", "食谱")),
                   "en": ("reply", ("statement", "recipe"))}[locale]
    assert term in line.lower() and not any(word in line.lower() for word in stale)
    with ZipFile(KIT / f"ledger{suffix}.zip") as kit:
        for name in ("A.csv", "B.csv"):
            assert kit.read(f"ledger/demo/inbox/{name}") == kit.read(f"ledger/bills/{name}")


# Readers may have bookmarked the old titles even though the lesson numbers moved.
LEGACY_FRAGMENTS = {
    "zh-TW": (
        ("-助手沒照預期做",),
        (
            "-進-b4-前的自我檢查",
            "b3--每次都要重講一次嗎",
        ),
        (
            "-進入條件與閱讀路線",
            "b4--接工具資料放在別的地方助手怎麼讀",
            "練習-1接上家人的食譜只能讀",
        ),
        ("b2--改完程式怎麼知道沒弄壞",),
        ("b5--從一個需求跑到可以合併",),
    ),
    "zh-Hans": (
        ("-助手没按预期做",),
        (
            "-进-b4-前的自我检查",
            "b3--每次都要重讲一次吗",
        ),
        (
            "-进入条件与阅读路径",
            "-进入条件与阅读路线",
            "b4--接工具资料放在别的地方助手怎么读",
            "练习-1接上家人的食谱只能读",
        ),
        ("b2--改完程序怎么知道没弄坏",),
        ("b5--从一个需求跑到可以合并",),
    ),
    "en": (
        ("-what-if-the-assistant-didnt-do-what-you-expected",),
        (
            "-self-check-before-b4",
            "b3--do-you-have-to-say-it-again-every-time",
        ),
        (
            "-entry-requirements-and-reading-paths",
            "b4--connect-a-tool-how-can-the-assistant-read-data-kept-elsewhere",
            "exercise-1-connect-the-family-recipes-read-only",
        ),
        (
            "-entry-conditions",
            "b2--you-changed-the-code-how-do-you-know-nothing-broke",
        ),
        ("b5--from-one-request-to-a-change-you-can-merge",),
    ),
}


@pytest.mark.parametrize("locale,suffix", build.LOCALES.items())
def test_old_track_b_bookmarks_and_reading_order(locale, suffix):
    for chapter, fragments in zip(CHAPTERS, LEGACY_FRAGMENTS[locale], strict=True):
        text = (ROOT / f"{chapter}{suffix}.md").read_text(encoding="utf-8")
        for fragment in fragments:
            assert text.count(f'<a id="{fragment}"></a>') == 1, fragment
        assert text.index("## 🧩") < text.index("## 📚") < text.index("## 🛠")


@pytest.mark.parametrize("suffix", build.LOCALES.values())
def test_review_skill_covers_before_and_after_restore(suffix):
    with ZipFile(KIT / f"ledger{suffix}.zip") as kit:
        skill = kit.read("ledger/check-ledger/SKILL.md").decode()
    step = skill.split("\n4. ", 1)[1].split("\n5. ", 1)[0]
    assert all(name in step for name in ("A.csv", "B.csv", "another.csv", "F03", "180", "240"))
    restored = step.rsplit("F03", 1)[-1]
    assert "240" in restored and "180" not in restored
    assert step.count("F03") >= 2 and step.count("240") >= 2


@pytest.mark.parametrize("suffix", build.LOCALES.values())
def test_track_b_copyable_prompts_fit_eleven_full_width_characters(suffix):
    """DESIGN limits prompts to 11 full-width characters (22 ASCII columns)."""
    for chapter in (*CHAPTERS, "tracks/cli/shopping-list-lab", "tracks/cli/github-lab", "examples/ledger/README",
                    "stages/harness-and-loop", "stages/review-and-trim"):
        path = ROOT / f"{chapter}{suffix}.md"
        blocks = re.findall(r"```(?:text|markdown)\n(.*?)\n```", path.read_text(encoding="utf-8"), re.S)
        assert blocks, path
        for block in blocks:
            # Directory trees, raw test output, run logs and YAML metadata are not prompts.
            if block.startswith(("my-plugin/", "FAIL:", "---\n", "Try 1:", "第 1 次：", "Test added:", "加考題　", "加考题　",
                                 "查到：", "Found: ",
                                 "✗ ", "Start: ")):
                continue
            for line in block.splitlines():
                width = sum(2 if east_asian_width(c) in "WF" else 1 for c in line)
                assert width <= 22, (path.name, line)


@pytest.mark.parametrize("project,license_id", [("Actual Budget", "MIT"), ("Firefly III", "AGPL-3.0")])
def test_reference_license_has_a_visible_scoped_date(project, license_id):
    dates = set()
    for suffix in build.LOCALES.values():
        text = (KIT / f"README{suffix}.md").read_text(encoding="utf-8")
        public = re.sub(r"<details\b.*?</details>", "", text, flags=re.S)
        after_link = public.split(f"[{project}](", 1)[1].splitlines()
        assert license_id in after_link[0]
        date = re.search(r"<small>[^<]*?(\d{4}-\d{2}-\d{2}) UTC</small>", "\n".join(after_link[:4]))
        assert date, (project, suffix)
        dates.add(date[1])
        scope = project.lower().replace(" ", "-") + "-license"
        assert re.search(rf"verified_on={date[1]}; scope=[^;]*\b{scope}\b", text)
        if project == "Firefly III":
            # Say what the license asks for, not only its name.
            note = {"": "也要附上原始碼", ".zh-Hans": "也要附上源代码", ".en": "share its source"}[suffix]
            assert note in after_link[0]
    assert len(dates) == 1


@pytest.mark.parametrize("suffix", build.LOCALES.values())
def test_optional_exercises_explain_the_result_before_any_steps_are_folded(suffix):
    for stem, numbers, prompted in (
        ("tracks/cli/code-and-test", range(1, 5), (2, 3)),
        ("tracks/cli/shopping-list-lab", range(1, 7), (3, 4)),
        ("tracks/cli/github-lab", (3, 4, 7), (3, 4)),
    ):
        text = (ROOT / f"{stem}{suffix}.md").read_text(encoding="utf-8")
        exercises = text.split("## 🛠", 1)[1].split("\n### ")
        for number in numbers:
            section = exercises[number].split("\n## ", 1)[0]
            intro = section.split("\n", 1)[1].split("<details", 1)[0]
            assert re.search(r"\w", intro), (stem, suffix, number)
            if number in prompted:
                assert "```text\n" in intro and "```" in intro.split("```text\n", 1)[1]
            if stem == "tracks/cli/shopping-list-lab" and number == 1:
                assert "4 files changed" in intro


@pytest.mark.parametrize("suffix", build.LOCALES.values())
def test_shared_reading_links_explain_what_to_look_for(suffix):
    for stem, expected in (("harness-and-loop", 2), ("review-and-trim", 3)):
        text = (ROOT / "stages" / f"{stem}{suffix}.md").read_text(encoding="utf-8")
        reading = text.split("## 📚", 1)[1].split("\n## ", 1)[0]
        reading = re.sub(r'<a href="([^"]+)">(.*?)</a>', r"[\2](\1)", reading)
        links = re.findall(r"^\d+\. \[.+?\]\([^)]+\)(.*)$", reading, re.M)
        assert len(links) == expected and all(note.strip() for note in links)
        assert "<details" not in reading


def test_simplified_chinese_ledger_uses_clear_file_terms():
    for stem in ("README", CHAPTERS[2], "examples/ledger/README"):
        text = (ROOT / f"{stem}.zh-Hans.md").read_text(encoding="utf-8")
        assert not re.search(r"测试档|读档|模拟档|练习档", text), stem
