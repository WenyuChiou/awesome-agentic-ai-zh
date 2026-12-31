"""Reader-facing contract for structures, engineering work, and chapter order."""

from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
DIAGRAM_PROMPT = ROOT / "resources/diagrams/locale-variant-prompts.md"
LOCALES = {
    "zh-TW": {
        "stage4": ROOT / "stages/04-agent-frameworks.md",
        "stage7": ROOT / "stages/07-multi-agent-production.md",
        "reference": ROOT / "resources/agent-build-reference.md",
        "readme": ROOT / "README.md",
        "stage4_title": "# C3 — 去看星星，週六還是週日好？教助手先列步驟",
        "stage7_title": "# C4 — 朋友也想用，換個問題還準嗎？",
        "old_anchors": (
            "stage-4--workflow-graph-與-agent-框架",
            "stage-7--agent-上線工程可測可看可停可恢復",
        ),
        "harness": "外面那一層把工具和規則接上去，叫 **Agent Harness**",
        "one_checklist": "不是業界唯一的分法",
        "separate_grader": "評分者最好和執行者分開",
        "readme_route": "- [C3](stages/04-agent-frameworks.md) · 先畫工作流程圖（**Workflow Graph**），再用框架實作",
        "loop_source": "IBM 的 Loop Engineering 範圍更大",
    },
    "en": {
        "stage4": ROOT / "stages/04-agent-frameworks.en.md",
        "stage7": ROOT / "stages/07-multi-agent-production.en.md",
        "reference": ROOT / "resources/agent-build-reference.en.md",
        "readme": ROOT / "README.en.md",
        "stage4_title": "# C3 — Stargazing on Saturday or Sunday? Teach your assistant to plan first",
        "stage7_title": "# C4 — Your friends want to use it. Is it still right with other questions?",
        "old_anchors": (
            "stage-4--workflow-graphs--agent-frameworks",
            "stage-7--agent-production-engineering-testable-observable-stoppable-and-recoverable",
        ),
        "harness": "The layer that connects tools and rules is the **Agent Harness**",
        "one_checklist": "not the only way to divide it",
        "separate_grader": "Keep the grader separate from the worker",
        "readme_route": "- [C3](stages/04-agent-frameworks.en.md) · Draw the **Workflow Graph**, then use a framework",
        "loop_source": "IBM’s Loop Engineering is broader",
    },
    "zh-Hans": {
        "stage4": ROOT / "stages/04-agent-frameworks.zh-Hans.md",
        "stage7": ROOT / "stages/07-multi-agent-production.zh-Hans.md",
        "reference": ROOT / "resources/agent-build-reference.zh-Hans.md",
        "readme": ROOT / "README.zh-Hans.md",
        "stage4_title": "# C3 — 去看星星，周六还是周日好？教助手先列步骤",
        "stage7_title": "# C4 — 朋友也想用，换个问题还准吗？",
        "old_anchors": (
            "stage-4--workflow-graph-与-agent-框架",
            "stage-7--agent-上线工程可测可看可停可恢复",
        ),
        "harness": "外面那一层把工具和规则接上去，叫 **Agent Harness**",
        "one_checklist": "不是业界唯一的分法",
        "separate_grader": "评分者最好和运行者分开",
        "readme_route": "- [C3](stages/04-agent-frameworks.zh-Hans.md) · 先画工作流程图（**Workflow Graph**），再用框架实现",
        "loop_source": "IBM 的 Loop Engineering 范围更大",
    },
}


def without_closed_details(text: str) -> str:
    return re.sub(
        r"<details(?![^>]*\bopen\b)[^>]*>.*?</details>",
        "",
        text,
        flags=re.DOTALL | re.IGNORECASE,
    )


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_chapter_titles_put_the_concept_before_the_tool_and_production_details(
    locale: str, config: dict[str, object]
) -> None:
    stage4 = Path(config["stage4"]).read_text(encoding="utf-8")
    stage7 = Path(config["stage7"]).read_text(encoding="utf-8")
    assert stage4.startswith(str(config["stage4_title"]))
    assert stage7.startswith(str(config["stage7_title"]))
    # Links to the old "Stage 4" and "Stage 7" titles must still land here.
    for page, anchor in zip((stage4, stage7), config["old_anchors"], strict=True):
        assert f'<a id="{anchor}"></a>' in page, anchor
    # The reader meets the assistant's problem first. The engineering names wait.
    first_screen = stage7.split("## 🧩", 1)[0]
    for name in ("Production Engineering", "Loop Engineering", "Graph Engineering"):
        assert name not in without_closed_details(first_screen)


def test_links_to_the_headings_before_the_rewrite_still_land() -> None:
    """The C pages were rewritten in 2026-12. Blog posts and bookmarks still point at the old headings."""
    spec = importlib.util.spec_from_file_location("check_anchors_for_old_links", ROOT / "scripts/check-anchors.py")
    assert spec and spec.loader
    anchors = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(anchors)
    old = json.loads((ROOT / "scripts/track-c-old-headings.json").read_text(encoding="utf-8"))
    assert len(old) == 15 and sum(map(len, old.values())) == 196
    lost = {
        page: sorted(set(headings) - anchors.collect_anchors((ROOT / page).read_text(encoding="utf-8")))
        for page, headings in old.items()
    }
    assert not any(lost.values()), {page: names for page, names in lost.items() if names}


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_harness_loop_and_eval_keep_separate_responsibilities(
    locale: str, config: dict[str, object]
) -> None:
    reference = Path(config["reference"]).read_text(encoding="utf-8")
    harness = reference.split('<a id="agent-harness"></a>', 1)[1].split('<a id="eval-parts"></a>', 1)[0]
    visible = without_closed_details(harness)
    assert str(config["harness"]) in visible, locale
    assert str(config["one_checklist"]) in visible
    parts = [visible.index(f"| **{number}. ") for number in range(1, 9)]
    assert parts == sorted(parts)
    for name in ("Run loop", "Permission boundary", "Checkpoint", "Idempotency", "Human approval", "Observability", "Eval harness", "budget"):
        assert name in visible, name
    assert str(config["separate_grader"]) in harness
    names = reference.split('<a id="tool-names"></a>', 1)[1].split('<a id="projects"></a>', 1)[0]
    assert str(config["loop_source"]) in names
    assert "Harness + Eval = Loop" not in reference + Path(config["stage7"]).read_text(encoding="utf-8")


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_stage4_teaches_workflow_graph_before_presenting_framework_as_the_toolbox(
    locale: str, config: dict[str, object]
) -> None:
    stage4 = without_closed_details(
        Path(config["stage4"]).read_text(encoding="utf-8")
    )
    stage4 = stage4.replace("<strong>", "**").replace("</strong>", "**")
    graph_pos = stage4.index("**Workflow")
    framework_pos = stage4.index("**Framework")
    langgraph_pos = stage4.index("from langgraph")
    # Write the plan by hand first, then see what the framework saves.
    hand_written_pos = stage4.index("def make_plan")
    assert graph_pos < framework_pos < hand_written_pos < langgraph_pos, locale


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_readme_names_the_graph_before_the_framework_toolbox(
    locale: str, config: dict[str, object]
) -> None:
    readme = Path(config["readme"]).read_text(encoding="utf-8")
    assert str(config["readme_route"]) in readme, locale


def test_diagram_regeneration_contract_keeps_responsibilities_distinct() -> None:
    prompt = DIAGRAM_PROMPT.read_text(encoding="utf-8")
    # Retired pictures leave a note, and nothing links to them any more.
    retired = ("agent-framework-choice-map", "agent-production-relationship", "eval-case-anatomy")
    for name in retired:
        assert f"`{name}`" in prompt
        assert not list((ROOT / "resources/diagrams").glob(f"{name}*"))
    for config in LOCALES.values():
        suffix = Path(config["stage4"]).name.removeprefix("04-agent-frameworks").removesuffix(".md")
        pages = [Path(config[key]).read_text(encoding="utf-8") for key in ("stage4", "stage7", "reference")]
        assert not any(name in page for name in retired for page in pages)
        assert f"trip-plan-flow{suffix}.png" in pages[0]
        assert f"trip-send-once{suffix}.png" in pages[1]
