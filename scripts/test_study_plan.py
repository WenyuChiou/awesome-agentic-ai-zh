"""Keep the site planner grounded in the same readable GitHub exercises."""

from pathlib import Path
import re
import shutil
import subprocess
import sys
from unicodedata import east_asian_width

import markdown
from mkdocs.config import load_config
import pytest


ROOT = Path(__file__).resolve().parents[1]


def render_lesson(suffix, tmp_path):
    text = (ROOT / f"resources/study-plan{suffix}.md").read_text(encoding="utf-8")
    cfg = load_config(str(ROOT / "mkdocs.yml"), docs_dir=str(tmp_path))
    return text, markdown.markdown(
        text,
        extensions=cfg["markdown_extensions"],
        extension_configs=cfg["mdx_configs"],
    )


@pytest.mark.parametrize("suffix", ["", ".zh-Hans", ".en"])
def test_study_plan_is_readable_without_scripting(suffix, tmp_path):
    name = f"resources/study-plan{suffix}.md"
    for entry in ("README", "index"):
        home = (ROOT / f"{entry}{suffix}.md").read_text(encoding="utf-8")
        assert f"]({name})" in home.split('<a id="course-map">')[0].split("<details")[0]

    text, html = render_lesson(suffix, tmp_path)
    assert "<details" not in html
    guide, instructions = html.split("</div>", 1)
    for key in ("goal", "level", "time", "unit", "step", "after", "today", "next", "done", "notes",
                "resume", "saved", "finished", "context", "bring",
                "copy", "copied", "manual", "scope"):
        assert re.search(rf'data-{key}="[^"]+"', guide)
    for key in ("step", "after", "resume"):
        assert re.search(rf'data-{key}="[^"]*#[^"]*"', guide)
    # Every step must be available on its own, including the last one.
    topics = re.findall(r"<h2\b[^>]*>.*?</h2>\s*<p>(.*?)</p>\s*<ol>(.*?)</ol>", guide, re.S)
    assert len(topics) == guide.count("<h2") == 4
    assert re.findall(r'^## <img class="course-symbol" src="[^"]+/([a-z-]+)\.webp"', text, re.M) == [
        "everyday-users", "reading", "check", "tools", "prompt",
    ]
    for (example, tasks), slug in zip(topics, (
        "../stages/tools-and-skills",
        "../stages/01-llm-basics",
        "../tracks/personal/A2-check-calendar",
        "../stages/03-tool-use-and-hello-agent",
    ), strict=True):
        assert example and tasks.count("<li>") == 3
        assert f'href="{slug}{suffix}.md' in tasks
    assert "Skill" in topics[0][0]
    assert all(t in topics[2][0] for t in ("17:00–20:00", "18:00–21:00"))
    assert "20:30–22:00" in topics[2][1] and "26°C" in topics[3][0]
    assert guide.count("<pre>") == 0 and instructions.count("<pre>") == 1
    lines = text.split("```text", 1)[1].split("```", 1)[0].strip().splitlines()
    # GitHub code blocks do not wrap. Leave room for padding on a 320px screen.
    for line in lines:
        assert sum(2 if east_asian_width(c) in "FW" else 1 for c in line) <= 22, line
    prompt = (" " if suffix == ".en" else "").join(lines)
    # The selected plan may begin at step 2 or 3. Ask for source text only if missing.
    supplied, absent, missing, scope = {
        "": ("從我列的第一步開始", "如果我沒列步驟", "需要原文卻沒收到時，再請我貼上來", "不要替我執行任何操作"),
        ".zh-Hans": ("从我列的第一步开始", "如果我没列步骤", "需要原文却没收到时，再请我贴上原文", "不要替我执行任何操作"),
        ".en": ("start with the first one on my list", "Otherwise ask", "only if you need it and I haven’t shared it", "Don’t take any action on my behalf"),
    }[suffix]
    assert scope in prompt
    context = {"": "主題、原來的情境", ".zh-Hans": "主题、原来的情境",
               ".en": "topic, original scenario"}[suffix]
    assert context in text.split("```")[-1]
    assert f"../PROGRESS{suffix}.md" in text
    assert prompt.index(supplied) < prompt.index(absent) < prompt.index(missing)


def test_site_ships_the_planner_and_keeps_the_draft_local():
    path = "docs/javascripts/study-plan.js"
    assert f"  - {path}" in (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    staging = (ROOT / "scripts/build-docs-tree.py").read_text(encoding="utf-8")
    assert f'"{path}",' in staging
    js = (ROOT / path).read_text(encoding="utf-8")
    assert "link.href" in js and "selected.map" in js
    # The preview of the next step keeps the link that step has.
    assert "...next.cloneNode(true).childNodes" in js and "next.textContent" not in js
    # The page joins 第 2 步 with no-break spaces. A prompt for another app gets plain spaces.
    assert '].join("\\n").replace(/\\u00a0/g, " ")' in js
    assert "navigator.clipboard.writeText" in js and "manual.select()" in js
    assert not re.search(r"\b(?:fetch|XMLHttpRequest|sendBeacon|localStorage|sessionStorage|innerHTML)\b", js)


@pytest.mark.parametrize("suffix", ["", ".zh-Hans", ".en"])
def test_resume_links_and_weekly_report_order(suffix):
    def page(stem):
        return (ROOT / f"{stem}{suffix}.md").read_text(encoding="utf-8")

    home = page("README")
    build = home.split("<strong>C<br>", 1)[1].split("</tr>", 1)[0]
    assert f"resources/first-python{suffix}.md#developer-tools" in build
    assert f"03-tool-use-and-hello-agent{suffix}.md" in build
    assert "#expense-practice" not in build
    shared = home.split("</table>", 1)[1].split("<strong>A1</strong>", 1)[0]
    # The first exercise has one place on each home page: before the three choices.
    for stem, choices in (("README", "<table"), ("index", 'class="aaz-primary"')):
        opening, rest = page(stem).split(choices, 1)
        assert opening.count(f"00-foundations{suffix}.md#expense-practice") == 1
        assert "#expense-practice" not in rest
    assert f"01-llm-basics{suffix}.md" in shared
    production = page("tracks/cli/A3-cli-production")
    assert f"](../../stages/harness-and-loop{suffix}.md)" in production.split("<details", 1)[0].split("## 🚪", 1)[1]
    assert f"](A2-cli-workflow{suffix}.md#cli-5)" in page("tracks/cli/github-lab")
    assert f"](../tracks/personal/A1-read-messages{suffix}.md)" in page("branches/for-knowledge-worker")
    text = page("CAPSTONE")
    assert "E01" in text and "E12" in text
    # Keep the workbook in supplier order even when the recommendation starts with B.
    # Name the row. A bare "E10" could be a cell or an email.
    weekly = text.split("C8:C11", 1)[1].split("1100.xlsx", 1)[0]
    rows = {
        "": ("甲（週報第 8 列的 E 欄）", "乙（第 9 列）", "丙（第 10 列）"),
        ".zh-Hans": ("甲（周报第 8 行的 E 列）", "乙（第 9 行）", "丙（第 10 行）"),
        ".en": ("A (row 8, column E)", "B (row 9)", "C (row 10)"),
    }[suffix]
    lines = [f"- {row}　`{ids}`" for row, ids in zip(
        rows, ("E02 + E08", "E10 + E18", "E07 + E16"), strict=True)]
    assert "\n".join(lines) in weekly


@pytest.mark.parametrize("suffix", ["", ".zh-Hans", ".en"])
def test_planner_in_chromium(suffix, tmp_path):
    """Run the real planner on the rendered lesson in a disposable browser profile."""
    browser = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chrome")
    if not browser and sys.platform == "win32":
        browser = shutil.which(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    if not browser:
        pytest.skip("Requires Chrome or Chromium")

    page = tmp_path / "lesson.html"
    _, lesson = render_lesson(suffix, tmp_path)
    script = (ROOT / "docs/javascripts/study-plan.js").read_text(encoding="utf-8")
    page.write_text(
        '<!doctype html><meta charset="utf-8"><article class="md-typeset">'
        + lesson + "</article><script>" + script + "</script>"
        + """
        <script>
        document.addEventListener("DOMContentLoaded", async () => {
          try {
            const card = document.querySelector(".study-card");
            const [topic, start, time] = card.querySelectorAll("select");
            for (const [i, heading] of document.querySelectorAll(".study-guide > h2").entries()) {
              topic.selectedIndex = i;
              topic.dispatchEvent(new Event("change", {bubbles: true}));
              const original = heading.querySelector("img");
              const picture = card.querySelector(".study-result img");
              if (!original || !picture || picture.src !== original.src || picture.alt !== "") {
                throw Error("topic picture " + i);
              }
            }
            topic.selectedIndex = 0;
            topic.dispatchEvent(new Event("change", {bubbles: true}));
            const [today, next] = card.querySelectorAll("button");
            const third = document.querySelector(".study-guide > ol li:nth-child(3)").textContent.trim();
            let copied;
            const clipboard = { writeText: async text => { copied = text; } };
            Object.defineProperty(navigator, "clipboard", {value: clipboard});

            time.selectedIndex = 1;
            start.selectedIndex = 2;
            start.dispatchEvent(new Event("change", {bubbles: true}));
            today.click();
            await Promise.resolve();
            const result = card.querySelector(".study-result");
            if (copied.includes(".webp") || copied.includes("<img")) throw Error("image in prompt");
            if (result.querySelector("ol").start !== 3 || !copied.includes(third) ||
                !result.querySelector("strong").textContent.includes("10 ")) throw Error("standalone step");

            start.selectedIndex = 0;
            start.dispatchEvent(new Event("change", {bubbles: true}));
            const note = card.querySelector("textarea:not([readonly])");
            note.value = "my note";
            note.dispatchEvent(new Event("input"));
            next.click();
            await Promise.resolve();
            if (!copied.includes(third) || !copied.includes(note.value) ||
                result.querySelectorAll("li").length !== 2) throw Error("resume");

            clipboard.writeText = async () => { throw new Error("denied"); };
            next.click();
            await Promise.resolve();
            const manual = card.querySelector("textarea[readonly]");
            if (manual.hidden || manual.value !== copied || manual.selectionStart !== 0 ||
                manual.selectionEnd !== copied.length) throw Error("fallback");
            document.body.textContent = "planner passed";
          } catch (error) {
            document.body.textContent = "planner failed: " + error;
          }
        });
        </script>""",
        encoding="utf-8",
    )
    run = subprocess.run(
        [browser, "--headless", "--no-first-run", "--disable-background-networking",
         f"--user-data-dir={tmp_path / 'profile'}", "--dump-dom", page.as_uri()],
        capture_output=True, timeout=30, check=True,
    )
    assert b"<body>planner passed</body>" in run.stdout, run.stdout[-800:]
