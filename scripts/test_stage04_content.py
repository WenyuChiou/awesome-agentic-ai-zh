"""C1→C3 Agent Loop, framework, and workflow-graph route checks."""

from __future__ import annotations

import re
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
STAGE3 = {
    "zh-TW": ROOT / "stages/03-tool-use-and-hello-agent.md",
    "en": ROOT / "stages/03-tool-use-and-hello-agent.en.md",
    "zh-Hans": ROOT / "stages/03-tool-use-and-hello-agent.zh-Hans.md",
}
STAGE4 = {
    "zh-TW": ROOT / "stages/04-agent-frameworks.md",
    "en": ROOT / "stages/04-agent-frameworks.en.md",
    "zh-Hans": ROOT / "stages/04-agent-frameworks.zh-Hans.md",
}
STAGE3_TITLES = {
    "zh-TW": "# C1 — 工具使用與第一個 Agent Loop ⭐",
    "en": "# C1 — Tool Use & Your First Agent Loop ⭐",
    "zh-Hans": "# C1 — 工具使用与第一个 Agent Loop ⭐",
}
STAGE4_TITLES = {
    "zh-TW": "# C3 — 排流程：Workflow Graph 與 Agent 框架",
    "en": "# C3 — Arrange the workflow: Workflow Graphs & Agent Frameworks",
    "zh-Hans": "# C3 — 排流程：Workflow Graph 与 Agent 框架",
}
STAGE4_LEGACY_FRAMEWORK_ANCHORS = {
    "zh-TW": '-什麼是-multi-agent-framework',
    "en": '-what-is-a-multi-agent-framework',
    "zh-Hans": '-什么是-multi-agent-framework',
}
STAGE3_READING_URLS = (
    "https://docs.ollama.com/capabilities/tool-calling",
    "https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works",
    "https://arxiv.org/abs/2210.03629",
)
STAGE4_READING_URLS = (
    "https://www.anthropic.com/engineering/building-effective-agents",
    "https://docs.langchain.com/oss/python/langgraph/workflows-agents",
    "https://openai.github.io/openai-agents-python/multi_agent/",
    "https://docs.langchain.com/oss/python/langgraph/overview",
    "https://docs.crewai.com/",
)
STAGE4_PROJECT_COUNT_TEXT = {
    "zh-TW": ("19 個專案", "19 列比較表"),
    "en": ("19 projects", "19-row table"),
    "zh-Hans": ("19 个项目", "19 行对比表"),
}
BRIDGE_LABELS = (
    "Agent Loop",
    "Agent Framework",
    "Workflow Graph",
    "Loop Engineering",
    "Graph Engineering",
)
EXAMPLE_LINK_LABELS = {
    "zh-TW": (
        "C1 — 工具使用與第一個 Agent Loop",
        "C3 — Workflow Graph 與 Agent 框架",
    ),
    "en": (
        "C1 — Tool Use & Your First Agent Loop",
        "C3 — Workflow Graphs & Agent Frameworks",
    ),
    "zh-Hans": (
        "C1 — 工具使用与第一个 Agent Loop",
        "C3 — Workflow Graph 与 Agent 框架",
    ),
}


def _without_closed_details(text: str) -> str:
    return re.sub(
        r"<details(?![^>]*\bopen\b)[^>]*>.*?</details>",
        "",
        text,
        flags=re.DOTALL | re.IGNORECASE,
    )


@pytest.mark.parametrize("locale,page", STAGE3.items())
def test_stage3_title_and_agent_loop_definition_are_visible(
    locale: str, page: Path
) -> None:
    text = page.read_text(encoding="utf-8")
    visible = _without_closed_details(text)
    assert text.startswith(STAGE3_TITLES[locale])
    assert "model → tool call → execute → tool result → model" in visible
    assert visible.index("Agent Loop") < visible.index("Exercise 1" if locale == "en" else "練習 1" if locale == "zh-TW" else "练习 1")


@pytest.mark.parametrize("locale,page", STAGE4.items())
def test_stage4_title_and_framework_graph_bridge_are_visible(
    locale: str, page: Path
) -> None:
    text = page.read_text(encoding="utf-8")
    visible = _without_closed_details(text)
    assert text.startswith(STAGE4_TITLES[locale])
    assert "model → tool call → execute → tool result → model" in visible
    assert all(f"**{label}" in visible for label in BRIDGE_LABELS)
    assert "toolbox" in visible.lower() or "工具箱" in visible
    assert "design" in visible.lower() or "設計" in visible or "设计" in visible
    assert "Multi-Agent" in visible
    assert f'id="{STAGE4_LEGACY_FRAMEWORK_ANCHORS[locale]}"' in text


@pytest.mark.parametrize("page", STAGE3.values())
def test_stage3_required_reading_and_all_rated_resources_are_visible(
    page: Path,
) -> None:
    visible = _without_closed_details(page.read_text(encoding="utf-8"))
    assert all(url in visible for url in STAGE3_READING_URLS)
    projects = visible[visible.index("## 🎯") :]
    table = re.search(r"<table align=\"center\">.*?</table>", projects, flags=re.DOTALL)
    assert table
    assert len(re.findall(r'<td align="center" valign="middle"><span data-field="rating">⭐{2,5}</span></td>', table.group())) == 21
    assert 'scope="rowgroup"' in table.group()


@pytest.mark.parametrize("locale,page", STAGE4.items())
def test_stage4_required_reading_and_all_rated_resources_are_visible(
    locale: str, page: Path,
) -> None:
    source = page.read_text(encoding="utf-8")
    visible = _without_closed_details(source)
    assert all(url in visible for url in STAGE4_READING_URLS)
    assert all(text in source for text in STAGE4_PROJECT_COUNT_TEXT[locale])
    projects = visible[visible.index("## 🎯") :]
    table = re.search(r"<table align=\"center\">.*?</table>", projects, flags=re.DOTALL)
    assert table
    table_html = table.group()
    assert len(
        re.findall(r'<td align="center" valign="middle"><span data-field="rating">⭐{2,5}</span></td>', table_html)
    ) == 19
    assert "https://github.com/maximhq/bifrost" in table_html
    assert "https://github.com/BerriAI/litellm" in table_html
    assert 'scope="rowgroup"' in table_html


@pytest.mark.parametrize("page", STAGE4.values())
def test_agent_framework_is_not_defined_as_multi_agent_only(page: Path) -> None:
    visible = _without_closed_details(page.read_text(encoding="utf-8"))
    assert "multi-agent framework?" not in visible.lower()
    assert "multi-agent framework？" not in visible.lower()
    assert "one Agent" in visible or "一個 Agent" in visible or "一个 Agent" in visible


@pytest.mark.parametrize("locale,suffix", (("zh-TW", ""), ("en", ".en"), ("zh-Hans", ".zh-Hans")))
def test_direct_example_return_labels_match_localized_stage_titles(
    locale: str, suffix: str
) -> None:
    stage3 = ROOT / f"examples/stage-3/01-function-calling/README{suffix}.md"
    stage3_label, stage4_label = EXAMPLE_LINK_LABELS[locale]
    assert f"[{stage3_label}]" in stage3.read_text(encoding="utf-8")

    for example in sorted((ROOT / "examples/stage-4").glob("*/README.md")):
        localized = example.with_name(f"README{suffix}.md")
        assert f"[{stage4_label}]" in localized.read_text(encoding="utf-8")


def test_mdbook_summary_generator_uses_current_canonical_titles() -> None:
    script = (ROOT / "scripts/build-mdbook.sh").read_text(encoding="utf-8")
    assert "[C1 — 工具使用與第一個 Agent Loop](stages/03-tool-use-and-hello-agent.md)" in script
    assert "[C3 — 排流程：Workflow Graph 與 Agent 框架](stages/04-agent-frameworks.md)" in script
    # Stage 3 now names the shared page on tools and skills, not this one.
    assert "[Stage 3 — 工具使用與第一個 Agent Loop]" not in script
    assert "[Stage 4 — " not in script


@pytest.mark.parametrize("page", STAGE4.values())
def test_visible_resource_copy_does_not_claim_visible_lists_are_collapsed(
    page: Path,
) -> None:
    text = page.read_text(encoding="utf-8")
    stale_claims = (
        "完整清單預設收合",
        "The full list is collapsed by default",
        "完整清单默认收起",
        "其他 17 筆依用途收合",
        "The other 17 entries are collapsed by purpose",
        "其他 17 笔依用途收合",
    )
    assert not any(claim in text for claim in stale_claims)

@pytest.mark.parametrize("page", STAGE4.values())
def test_first_comparison_runs_both_offline_checks_before_the_local_examples(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    setup = text.index("cd examples/stage-4/01-same-agent-two-frameworks")
    block = text[setup:text.index("```", setup)].splitlines()
    run = "uv run --python 3.11 --with-requirements requirements.txt python"
    assert block[1:] == [f"{run} test.py", f"{run} test_crewai.py", "cd ../../.."]
    suffix = page.name.removeprefix("04-agent-frameworks")
    guide = f"../examples/stage-4/01-same-agent-two-frameworks/README{suffix}#local-comparison"
    assert guide in text[text.index("```", setup):].split("### ", 1)[0]
    readme = (page.parent / guide.split("#")[0]).read_text(encoding="utf-8")
    local = re.split(r"### (?:雲端版|云端版|Cloud version)", readme.split('id="local-comparison"', 1)[1], maxsplit=1)[0]
    python = r".\.venv\Scripts\python.exe"
    commands = [f"{python} test.py", f"{python} test_crewai.py", "ollama pull", f"{python} starter.py", f"{python} starter_crewai.py"]
    positions = [local.index(command) for command in commands]
    assert positions == sorted(positions)


@pytest.mark.parametrize("locale", STAGE3)
def test_tool_examples_lead_to_the_first_workflow(locale: str) -> None:
    tools = _without_closed_details(STAGE3[locale].read_text(encoding="utf-8"))
    workflow = STAGE4[locale].read_text(encoding="utf-8")
    visible = _without_closed_details(workflow)
    assert "26°C" in tools.split("## 📌", 1)[0]
    assert "python examples/stage-3/01-function-calling/test.py" in tools
    # Bind tool names to the exercise where the reader can actually find them.
    tasks = tools.split("## 🛠", 1)[1].split("## 🎒", 1)[0]
    for folder, names in [
        ("02-multi-tool-selection", ("calendar_lookup", "calculator", "web_search")),
        ("03-react-from-scratch", ("lookup_fact", "calculator")),
    ]:
        section = tasks.split(f"examples/stage-3/{folder}/test.py", 1)[0].rsplit("### ", 1)[1]
        assert all(f"`{name}`" in section for name in names)
    assert "celsius_to_fahrenheit" not in STAGE3[locale].read_text(encoding="utf-8")
    entry = visible.split("## 🚪", 1)[1].split("## 📚", 1)[0]
    assert "1–3" in entry
    assert re.search(r"4–7 (?:選做|选做|are optional)", tasks.split("### ", 1)[0])
    memory = STAGE4[locale].name.replace("04-agent-frameworks", "06-memory-rag")
    assert f"]({memory})" in entry
    assert "stacked 04B" not in workflow
    assert "`PUBLISHED`" in visible and "`REJECTED`" in visible
    shared = STAGE4[locale].name.replace("04-agent-frameworks", "harness-and-loop")
    assert f"]({shared})" in visible.split("## ✅", 1)[1]
    # Land just above the localized 5.5 heading, not at a legacy alias below it.
    lookup = STAGE4[locale].name.replace("04-agent-frameworks", "coding-agent-reference")
    assert f"](../resources/{lookup}#track-b-start)" in workflow.split("## ✅", 1)[1]
    handoff = (ROOT / "resources" / lookup).read_text(encoding="utf-8")
    landing = re.sub(r'<a id="[^"]+"></a>', "", handoff.split('<a id="track-b-start"></a>', 1)[1])
    assert landing.lstrip().startswith("### 5.5")


@pytest.mark.parametrize("page", STAGE4.values())
def test_each_framework_lab_has_its_own_python_environment(page: Path) -> None:
    text = _without_closed_details(page.read_text(encoding="utf-8"))
    blocks = re.findall(r"```bash\n(cd examples/stage-4/.*?)\n```", text, flags=re.DOTALL)
    assert len(blocks) == 5
    # uv builds one throwaway environment per requirements.txt and never touches C1's .venv.
    run = "uv run --python 3.11 --with-requirements requirements.txt python"
    for index, block in enumerate(blocks, 1):
        lines = block.splitlines()
        assert lines[0].startswith(f"cd examples/stage-4/{index:02d}-")
        tests = ["test.py", "test_crewai.py"] if index == 1 else ["test.py"]
        assert lines[1:-1] == [f"{run} {name}" for name in tests]
        # ZIP downloads have no .git, so going back cannot rely on Git.
        assert lines[-1] == "cd ../../.."


@pytest.mark.parametrize("page", [*STAGE3.values(), *STAGE4.values()])
def test_project_list_keeps_ratings_next_to_names_on_phones(page: Path) -> None:
    content = _without_closed_details(page.read_text(encoding="utf-8")).split("## 🎯", 1)[1]
    catalog = content.split('<div class="reader-resource-catalog"', 1)[1].split("</table>", 1)[0]
    assert 'aria-label="' in catalog and 'data-stage-projects="true"' in catalog
    for row in re.findall(r"<tr>(.*?)</tr>", catalog, re.DOTALL):
        cells = re.findall(r"<td[^>]*>(.*?)</td>", row)
        if cells:
            assert len(cells) == 4 and "<a " in cells[0]
            assert re.fullmatch(r'<span data-field="rating">⭐{2,5}</span>', cells[1])


@pytest.mark.parametrize("page", [*STAGE3.values(), *STAGE4.values()])
def test_terms_are_grouped_before_the_diagram(page: Path) -> None:
    text = _without_closed_details(page.read_text(encoding="utf-8"))
    section = text.split("## 🧩", 1)[1].split("![", 1)[0]
    assert '<div class="reader-core-terms">' in section
    table = section.split("<table", 1)[1].split("</table>", 1)[0]
    assert table.count('scope="col"') == 4
    # GitHub strips custom CSS. Each unbroken heading sets a readable minimum width.
    assert table.split("</thead>", 1)[0].count('nowrap="nowrap"') == 4
    groups = re.findall(r"<tbody>(.*?)</tbody>", table, re.DOTALL)
    assert len(groups) >= 2 and table.count("<tr>") == 9
    for group in groups:
        rows = re.findall(r"<tr>(.*?)</tr>", group, re.DOTALL)
        assert f'scope="rowgroup" rowspan="{len(rows)}"' in rows[0]
        for row in rows:
            assert row.count("<td>") == 3 and "<strong>" in row.split("</td>", 1)[0]
    if page in STAGE3.values():
        locale = next(key for key, value in STAGE3.items() if value == page)
        # Bookmarks to the original headings still need to land on the same term.
        expected = {
            "zh-TW": (
                "tool-use工具使用 function-calling函式呼叫 tool-schema工具綱要 tool-call工具請求 "
                "tool-result工具結果 agent-loopagent-執行迴圈 reactreasoning--acting structured-output結構化輸出"
            ),
            "zh-Hans": (
                "tool-use工具使用 function-calling函数调用 tool-schema工具纲要 tool-call工具请求 "
                "tool-result工具结果 agent-loopagent-执行循环 reactreasoning--acting structured-output结构化输出"
            ),
            "en": "tool-use function-calling tool-schema tool-call tool-result agent-loop react structured-output",
        }
        assert re.findall(r'<a id="([^"]+)"></a>', table) == expected[locale].split()
    else:
        bridge = next(s for s in section.splitlines() if s.startswith("| **Production orchestration"))
        assert "C4" in bridge
        for term in ("預算|预算|budget", "檢查|检查|check", "監看|监看|monitor", "復原|恢复|recover", "同意|approve"):
            assert re.search(term, bridge, re.I)
