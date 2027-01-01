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
    "zh-TW": "# C1 — 週末哪天適合出門？寫一個會自己查的助手",
    "en": "# C1 — Which day is good for a trip? Write an assistant that checks",
    "zh-Hans": "# C1 — 周末哪天适合出门？写一个会自己查的助手",
}
STAGE4_TITLES = {
    "zh-TW": "# C3 — 去看星星，週六還是週日好？教助手先列步驟",
    "en": "# C3 — Stargazing on Saturday or Sunday? Teach your assistant to plan first",
    "zh-Hans": "# C3 — 去看星星，周六还是周日好？教助手先列步骤",
}
STAGE4_LEGACY_FRAMEWORK_ANCHORS = {
    "zh-TW": '-什麼是-multi-agent-framework',
    "en": '-what-is-a-multi-agent-framework',
    "zh-Hans": '-什么是-multi-agent-framework',
}
HELLO_AGENTS = "https://github.com/datawhalechina/hello-agents/blob/main/docs/"
STAGE3_READING_URLS = (
    "https://docs.ollama.com/capabilities/tool-calling",
    "https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works",
    HELLO_AGENTS + "chapter1/",
)
STAGE4_READING_URLS = (
    "https://www.anthropic.com/engineering/building-effective-agents",
    HELLO_AGENTS + "chapter4/",
    "https://docs.langchain.com/oss/python/langgraph/workflows-agents",
)
# C3 lists the two to start with in each group. The rest stay on the look-up page.
REFERENCES = {
    "zh-TW": ROOT / "resources/agent-build-reference.md",
    "en": ROOT / "resources/agent-build-reference.en.md",
    "zh-Hans": ROOT / "resources/agent-build-reference.zh-Hans.md",
}
STAGE4_PROJECT_COUNT_TEXT = {"zh-TW": "21 個專案", "en": "21 projects", "zh-Hans": "21 个项目"}
EXAMPLE_LINK_LABELS = {
    "zh-TW": ("C1 — 工具與迴圈", "C3 — 排流程"),
    "en": ("C1 — Tools and the loop", "C3 — Arrange the workflow"),
    "zh-Hans": ("C1 — 工具与循环", "C3 — 排流程"),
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
    assert text.startswith(STAGE3_TITLES[locale] + "\n")
    core = visible.split("## 🧩", 1)[1].split("## 📚", 1)[0]
    # One trip through the loop, in the order it really happens.
    terms = [core.index(f"<strong>{term}") for term in ("Tool Use", "Tool Schema", "Tool Call", "Tool Result", "Agent Loop", "ReAct")]
    assert terms == sorted(terms)
    assert visible.index("Agent Loop") < visible.index({"zh-TW": "### 練習 1", "en": "### Exercise 1", "zh-Hans": "### 练习 1"}[locale])


@pytest.mark.parametrize("locale,page", STAGE4.items())
def test_stage4_title_and_framework_graph_bridge_are_visible(
    locale: str, page: Path
) -> None:
    text = page.read_text(encoding="utf-8")
    visible = _without_closed_details(text)
    assert text.startswith(STAGE4_TITLES[locale] + "\n")
    core = visible.split("## 🧩", 1)[1].split("## 📚", 1)[0]
    for term in ("Plan-and-Solve", "Workflow", "Framework", "Graph", "State", "Checkpoint", "Human-in-the-loop"):
        assert f"<strong>{term}" in core, term
    # A reader coming from C1 can still see how the two ways differ.
    assert "ReAct" in text.split("## 📚", 1)[0]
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
    assert len(re.findall(r'<td align="center" valign="middle"><span data-field="rating">⭐{2,5}</span></td>', table.group())) == 17
    assert 'scope="rowgroup"' in table.group()


@pytest.mark.parametrize("locale,page", STAGE4.items())
def test_stage4_required_reading_and_all_rated_resources_are_visible(
    locale: str, page: Path,
) -> None:
    visible = _without_closed_details(page.read_text(encoding="utf-8"))
    assert all(url in visible for url in STAGE4_READING_URLS)
    projects = visible[visible.index("## 🎯") :]
    table = re.search(r"<table align=\"center\">.*?</table>", projects, flags=re.DOTALL)
    assert table
    rating = r'<td align="center" valign="middle"><span data-field="rating">⭐{2,5}</span></td>'
    assert len(re.findall(rating, table.group())) == 8
    assert 'scope="rowgroup"' in table.group()
    # Every project the chapter used to compare is one named link away.
    assert STAGE4_PROJECT_COUNT_TEXT[locale] in visible
    assert f"../resources/{REFERENCES[locale].name}#agent-frameworks" in visible
    reference = REFERENCES[locale].read_text(encoding="utf-8")
    full = reference.split('<a id="agent-frameworks"></a>', 1)[1].split('<a id="agent-patterns"></a>', 1)[0]
    assert len(re.findall(r'<span data-field="rating">⭐{2,5}</span>', full)) == 21
    for repo, stars in (("anthropics/claude-agent-sdk-python", 5), ("google/adk-python", 3)):
        row = next(line for line in full.splitlines() if f'href="https://github.com/{repo}"' in line)
        assert f'<span data-field="rating">{"⭐" * stars}</span>' in row
    for url in ("https://github.com/maximhq/bifrost", "https://github.com/BerriAI/litellm"):
        assert url in full
    for url in re.findall(r'<td><a href="([^"]+)"', table.group()):
        assert url in full, url


@pytest.mark.parametrize("locale,page", STAGE4.items())
def test_agent_framework_is_not_defined_as_multi_agent_only(locale: str, page: Path) -> None:
    visible = _without_closed_details(page.read_text(encoding="utf-8"))
    assert "multi-agent framework?" not in visible.lower()
    assert "multi-agent framework？" not in visible.lower()
    # Start with one assistant. Sharing the work out is the exception.
    assert {
        "zh-TW": "先讓一個做完。真的做不好，再看",
        "en": "Let one finish it first. If it really cannot, see",
        "zh-Hans": "先让一个做完。真的做不好，再看",
    }[locale] in visible


@pytest.mark.parametrize("locale,suffix", (("zh-TW", ""), ("en", ".en"), ("zh-Hans", ".zh-Hans")))
def test_direct_example_return_labels_match_localized_stage_titles(
    locale: str, suffix: str
) -> None:
    stage3 = ROOT / f"examples/stage-3/01-function-calling/README{suffix}.md"
    stage3_label, stage4_label = EXAMPLE_LINK_LABELS[locale]
    assert f"[{stage3_label}]" in stage3.read_text(encoding="utf-8")
    for label in (stage3_label, stage4_label):
        assert label.split(" — ")[1] in (ROOT / f"PROGRESS{suffix}.md").read_text(encoding="utf-8")

    for example in sorted((ROOT / "examples/stage-4").glob("*/README.md")):
        localized = example.with_name(f"README{suffix}.md")
        assert f"[{stage4_label}]" in localized.read_text(encoding="utf-8")


def test_mdbook_summary_generator_uses_current_canonical_titles() -> None:
    script = (ROOT / "scripts/build-mdbook.sh").read_text(encoding="utf-8")
    assert "[C1 — 工具與迴圈](stages/03-tool-use-and-hello-agent.md)" in script
    assert "[C3 — 排流程](stages/04-agent-frameworks.md)" in script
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

@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_first_comparison_runs_both_offline_checks_before_the_local_examples(suffix: str) -> None:
    readme = (ROOT / f"examples/stage-4/01-same-agent-two-frameworks/README{suffix}.md").read_text(encoding="utf-8")
    local = re.split(r"### (?:雲端版|云端版|Cloud version)", readme.split('id="local-comparison"', 1)[1], maxsplit=1)[0]
    python = r".\.venv\Scripts\python.exe"
    commands = [f"{python} test.py", f"{python} test_crewai.py", "ollama pull", f"{python} starter.py", f"{python} starter_crewai.py"]
    positions = [local.index(command) for command in commands]
    assert positions == sorted(positions)


@pytest.mark.parametrize("locale", STAGE3)
def test_the_same_trip_assistant_leads_from_c1_to_c3(locale: str) -> None:
    source = STAGE3[locale].read_text(encoding="utf-8")
    tools = _without_closed_details(source)
    workflow = STAGE4[locale].read_text(encoding="utf-8")
    visible = _without_closed_details(workflow)
    kit = "examples/trip/" + ("" if locale == "zh-TW" else f"{locale}/")
    # The opening result is the one the exercises print.
    for number in ("26", "29", "80", "10"):
        assert number in tools.split("## 📌", 1)[0]
        assert number in tools.split("## 🛠", 1)[1].split("## 🎒", 1)[0]
    assert f"cd {kit}C1\npython -m pip install -r requirements.txt" in tools
    assert f"cd {kit}C3\npython -m pip install -r requirements.txt" in visible
    for name in ("01-function-calling", "02-multi-tool-selection", "03-react-from-scratch",
                 "04-multi-step-reasoning", "05-error-handling", "06-schema-design"):
        assert f"../examples/stage-3/{name}/README" in tools.split("## 🔎", 1)[1]
    assert "celsius_to_fahrenheit" not in source
    entry = visible.split("## 🚪", 1)[1].split("## 🧩", 1)[0]
    memory = STAGE4[locale].name.replace("04-agent-frameworks", "06-memory-rag")
    assert f"]({memory})" in entry and "`my_search.py`" in entry
    assert "cp ../C2/my_search.py ." in visible
    # Nothing leaves the computer before the reader says yes.
    tasks = visible.split("## 🛠", 1)[1].split("## 🩺", 1)[0]
    assert tasks.index("python demo.py") < tasks.index("python starter.py\n") < tasks.index("python starter.py y")
    assert "`outbox.txt`" in tasks and "interrupt(" in tasks
    ending = workflow.split("## ✅", 1)[1]
    for shared in ("harness-and-loop", "review-and-trim"):
        assert f"]({STAGE4[locale].name.replace('04-agent-frameworks', shared)})" in ending
    # Land just above the localized 5.5 heading, not at a legacy alias below it.
    lookup = STAGE4[locale].name.replace("04-agent-frameworks", "coding-agent-reference")
    assert f"../resources/{lookup}#track-b-start" in workflow
    handoff = (ROOT / "resources" / lookup).read_text(encoding="utf-8")
    landing = re.sub(r'<a id="[^"]+"></a>', "", handoff.split('<a id="track-b-start"></a>', 1)[1])
    assert landing.lstrip().startswith("### 5.5")


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_each_framework_lab_has_its_own_python_environment(suffix: str) -> None:
    text = _without_closed_details((ROOT / f"stages/04-agent-frameworks{suffix}.md").read_text(encoding="utf-8"))
    labs = sorted((ROOT / "examples/stage-4").glob("0[1-5]-*"))
    assert len(labs) == 5
    links = [text.index(f"../examples/stage-4/{lab.name}/README{suffix}.md") for lab in labs]
    assert links == sorted(links)
    for lab in labs:
        guide = (lab / f"README{suffix}.md").read_text(encoding="utf-8")
        # The frameworks pin different versions, so no lab reuses the C1–C3 environment.
        assert re.search(r"-m venv .venv|uv venv|uv run", guide), lab.name
        assert (lab / "requirements.txt").is_file()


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
    assert '<div class="reader-core-terms reader-terms-list">' in section
    table = section.split("<table", 1)[1].split("</table>", 1)[0]
    assert table.count('scope="col"') == 4
    # GitHub strips custom CSS. The first two columns stay on one line there.
    assert table.split("</thead>", 1)[0].count(" nowrap>") == 1
    groups = re.findall(r"<tbody>(.*?)</tbody>", table, re.DOTALL)
    expected_rows = 6 if page in STAGE3.values() else 7
    assert len(groups) >= 2 and table.count("<tr>") == expected_rows + 1
    assert table.count("<td nowrap>") == expected_rows
    for group in groups:
        rows = re.findall(r"<tr>(.*?)</tr>", group, re.DOTALL)
        assert f'scope="rowgroup" rowspan="{len(rows)}"' in rows[0]
        for row in rows:
            assert row.count("<td") == 3 and "<strong>" in row.split("</td>", 1)[0]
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
        *terms, structured = expected[locale].split()
        assert re.findall(r'<a id="([^"]+)"></a>', table) == terms
        # A fixed answer format is optional reading now, right above its own heading.
        assert re.search(rf'<a id="{re.escape(structured)}"></a>\n(?:<a id="[^"]+"></a>\n)*### ', text)
