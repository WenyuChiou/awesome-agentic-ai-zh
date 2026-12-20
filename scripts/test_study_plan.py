"""Keep the site planner grounded in the same readable GitHub exercises."""

from pathlib import Path
import re
from unicodedata import east_asian_width

import markdown
from mkdocs.config import load_config
import pytest


ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("suffix", ["", ".zh-Hans", ".en"])
def test_study_plan_is_readable_without_scripting(suffix, tmp_path):
    name = f"resources/study-plan{suffix}.md"
    for entry in ("README", "index"):
        home = (ROOT / f"{entry}{suffix}.md").read_text(encoding="utf-8")
        assert f"]({name})" in home.split('<a id="course-map">')[0].split("<details")[0]

    text = (ROOT / name).read_text(encoding="utf-8")
    cfg = load_config(str(ROOT / "mkdocs.yml"), docs_dir=str(tmp_path))
    html = markdown.markdown(
        text,
        extensions=cfg["markdown_extensions"],
        extension_configs=cfg["mdx_configs"],
    )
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
    for (example, tasks), slug in zip(topics, (
        "../stages/05-claude-code-ecosystem",
        "../stages/01-llm-basics",
        "../branches/for-everyday-users",
        "../stages/03-tool-use-and-hello-agent",
    ), strict=True):
        assert example and tasks.count("<li>") == 3
        assert f'href="{slug}{suffix}.md' in tasks
    assert "Skill" in topics[0][0]
    assert all(t in topics[2][0] for t in ("14:00–15:00", "14:30–16:00"))
    assert "15:30–16:00" in topics[2][1] and "26°C" in topics[3][0]
    assert guide.count("<pre>") == 0 and instructions.count("<pre>") == 1
    lines = text.split("```text", 1)[1].split("```", 1)[0].strip().splitlines()
    # GitHub code blocks do not wrap. Leave room for padding on a 320px screen.
    for line in lines:
        assert sum(2 if east_asian_width(c) in "FW" else 1 for c in line) <= 22, line
    prompt = (" " if suffix == ".en" else "").join(lines)
    # The selected plan may begin at step 2 or 3. Ask for source text only if missing.
    supplied, absent, missing = {
        "": ("有計畫就從列出的第一步開始", "沒有計畫才問我", "需要原文卻沒看到時，才請我貼"),
        ".zh-Hans": ("有计划就从列出的第一步开始", "没有计划才问我", "需要原文却没看到时，才请我贴"),
        ".en": ("start with the first step listed", "If there's no plan", "only if you need it and I haven't sent it"),
    }[suffix]
    assert prompt.index(supplied) < prompt.index(absent) < prompt.index(missing)


def test_site_ships_the_planner_and_keeps_the_draft_local():
    path = "docs/javascripts/study-plan.js"
    assert f"  - {path}" in (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    staging = (ROOT / "scripts/build-docs-tree.py").read_text(encoding="utf-8")
    assert f'"{path}",' in staging
    js = (ROOT / path).read_text(encoding="utf-8")
    assert "link.href" in js and "selected.map" in js
    assert "navigator.clipboard.writeText" in js and "manual.select()" in js
    assert not re.search(r"\b(?:fetch|XMLHttpRequest|sendBeacon|localStorage|sessionStorage|innerHTML)\b", js)


@pytest.mark.parametrize("suffix", ["", ".zh-Hans", ".en"])
def test_resume_links_and_weekly_report_order(suffix):
    def page(stem):
        return (ROOT / f"{stem}{suffix}.md").read_text(encoding="utf-8")

    home = page("README").split("<strong>B · ", 1)[1].split("</tr>", 1)[0]
    assert f"00-foundations{suffix}.md#expense-practice" in home
    assert f"01-llm-basics{suffix}.md" in home
    assert f"A2-cli-workflow{suffix}.md#cli-6" in page("tracks/cli/A3-cli-production").split("<details", 1)[0]
    assert "#reminder-practice" in page("branches/for-knowledge-worker")
    text = page("CAPSTONE")
    assert "E01" in text and "E12" in text
    # Keep the workbook in supplier order even when the recommendation starts with B.
    weekly = text.split("C8:C11", 1)[1].split("1100.xlsx", 1)[0]
    for cell, ids in (("E8", "E02 + E08"), ("E9", "E10 + E18"), ("E10", "E07 + E16")):
        assert f"{cell}　`{ids}`" in weekly
