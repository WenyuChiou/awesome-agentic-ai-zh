"""C4 reader path, current-fact, diagram, and locale regression checks."""

from __future__ import annotations

import hashlib
import re
import struct
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "zh-TW": ROOT / "stages/07-multi-agent-production.md",
    "en": ROOT / "stages/07-multi-agent-production.en.md",
    "zh-Hans": ROOT / "stages/07-multi-agent-production.zh-Hans.md",
}
DIAGRAMS = {
    "zh-TW": (
        ROOT / "resources/diagrams/agent-production-relationship.png",
        ROOT / "resources/diagrams/eval-case-anatomy.png",
    ),
    "en": (
        ROOT / "resources/diagrams/agent-production-relationship.en.png",
        ROOT / "resources/diagrams/eval-case-anatomy.en.png",
    ),
    "zh-Hans": (
        ROOT / "resources/diagrams/agent-production-relationship.zh-Hans.png",
        ROOT / "resources/diagrams/eval-case-anatomy.zh-Hans.png",
    ),
}
EVAL_DIAGRAM_ALT_MARKERS = {
    "zh-TW": ("完整 Eval Case", "Input 只是其中一格"),
    "en": ("complete Eval Case", "Input is only one part"),
    "zh-Hans": ("完整 Eval Case", "Input 只是其中一格"),
}
CONTROL_DIAGRAM_ALT_MARKERS = {
    "zh-TW": (
        "Agent Harness 是工作環境",
        "Workflow Graph 是帶分支的路線",
        "Eval 用 Grader 檢查 Outcome 與 Trajectory",
    ),
    "en": (
        "Agent Harness is the work environment",
        "Workflow Graph is the branching route",
        "Eval uses a Grader to check Outcome and Trajectory",
    ),
    "zh-Hans": (
        "Agent Harness 是工作环境",
        "Workflow Graph 是带分支的路线",
        "Eval 用 Grader 检查 Outcome 与 Trajectory",
    ),
}
CORE_LABELS = {
    "zh-TW": (
        "Agent Harness（Agent 執行架構）",
        "Agent Loop（Agent 迴圈）",
        "Workflow Graph（工作流程圖）",
        "Orchestration（編排）",
        "Multi-Agent（多 Agent）",
        "Handoff（交接）",
        "Evaluation／Eval（評測）",
        "Outcome（結果）",
        "Trajectory（軌跡）",
        "Grader（評分器）",
        "Evaluation Harness（評測執行架構）",
        "Trace（追蹤紀錄）",
        "Observability（可觀測性）",
        "Guardrail（護欄）",
        "Human Approval（人工核准）",
        "Checkpoint（檢查點）",
        "Resume（續跑）",
        "Recovery（復原）",
        "Idempotency（冪等）",
    ),
    "en": (
        "Agent Harness",
        "Agent Loop",
        "Workflow Graph",
        "Orchestration",
        "Multi-Agent",
        "Handoff",
        "Evaluation / Eval",
        "Outcome",
        "Trajectory",
        "Grader",
        "Evaluation Harness",
        "Trace",
        "Observability",
        "Guardrail",
        "Human Approval",
        "Checkpoint",
        "Resume",
        "Recovery",
        "Idempotency",
    ),
    "zh-Hans": (
        "Agent Harness（Agent 执行架构）",
        "Agent Loop（Agent 循环）",
        "Workflow Graph（工作流程图）",
        "Orchestration（编排）",
        "Multi-Agent（多 Agent）",
        "Handoff（交接）",
        "Evaluation／Eval（评测）",
        "Outcome（结果）",
        "Trajectory（轨迹）",
        "Grader（评分器）",
        "Evaluation Harness（评测执行架构）",
        "Trace（追踪纪录）",
        "Observability（可观测性）",
        "Guardrail（护栏）",
        "Human Approval（人工批准）",
        "Checkpoint（检查点）",
        "Resume（续跑）",
        "Recovery（恢复）",
        "Idempotency（幂等）",
    ),
}
CORE_SECTION_HEADINGS = {
    "zh-TW": ("## 🧩 先認識十九個核心詞", "## 🚪 進入條件"),
    "en": ("## 🧩 Meet Nineteen Core Terms First", "## 🚪 Entry Conditions"),
    "zh-Hans": ("## 🧩 先认识十九个核心词", "## 🚪 进入条件"),
}
LEGACY_CORE_ANCHORS = {
    "zh-TW": '<a id="-先認識核心詞"></a>',
    "en": '<a id="-meet-the-core-terms-first"></a>',
    "zh-Hans": '<a id="-先认识核心词"></a>',
}
CORE_TABLE_HEADERS = {
    "zh-TW": (
        "先解決什麼",
        "核心詞",
        "白話解釋",
        "本章用途／技術界線",
    ),
    "en": (
        "What to solve first",
        "Core term",
        "Plain-language meaning",
        "How this chapter uses it / technical boundary",
    ),
    "zh-Hans": (
        "先解决什么",
        "核心词",
        "通俗解释",
        "本章用途／技术边界",
    ),
}
EVAL_SECTION_HEADINGS = {
    "zh-TW": (
        "## 🧪 Eval：先說要什麼，再決定怎麼評",
        "## 🔎 Observability：出錯時看得見是哪一步",
    ),
    "en": (
        "## 🧪 Eval: State What Good Means, Then Decide How to Grade",
        "## 🔎 Observability: See Which Step Failed",
    ),
    "zh-Hans": (
        "## 🧪 Eval：先说要什么，再决定怎么评",
        "## 🔎 Observability：出错时看得见是哪一步",
    ),
}
EVAL_TEACHING_TERMS = (
    "Outcome",
    "Eval Case",
    "Eval Suite",
    "Reviewed Eval Set",
    "Golden",
    "Trial",
    "Baseline",
    "Regression",
    "Development Set",
    "Holdout Set",
)
PAGE_TITLES = {
    "zh-TW": "# C4 — Agent 上線工程：可測、可看、可停、可恢復",
    "en": "# C4 — Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable",
    "zh-Hans": "# C4 — Agent 上线工程：可测、可看、可停、可恢复",
}
OLD_PAGE_TITLES = {
    "zh-TW": "# Stage 7 — Loop／Graph Engineering：多 Agent 與穩定運作",
    "en": "# Stage 7 — Loop & Graph Engineering: Multi-Agent Production",
    "zh-Hans": "# Stage 7 — Loop／Graph Engineering：多 Agent 与稳定运行",
}
EXERCISE_DIRS = (
    "01-multi-agent-debate",
    "02-eval",
    "03-observability",
    "04-sdk-advanced",
    "05-deploy",
    "06-safe-execution",
)
CORE_EXERCISE_DIRS = (
    "02-eval",
    "03-observability",
    "06-safe-execution",
    "05-deploy",
)
CURRENT_FACT_URLS = {
    "https://openai.github.io/openai-agents-python/running_agents/",
    "https://openai.github.io/openai-agents-python/multi_agent/",
    "https://www.ibm.com/think/topics/loop-engineering",
    "https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents",
    "https://platform.openai.com/docs/api-reference/graders?api-mode=chat",
    "https://openai.github.io/openai-agents-python/tracing/",
    "https://openai.github.io/openai-agents-python/human_in_the_loop/",
    "https://docs.langchain.com/oss/python/langgraph/persistence",
    "https://docs.langchain.com/oss/python/langgraph/interrupts",
    "https://docs.langchain.com/oss/python/langgraph/workflows-agents",
    "https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/",
    "https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/builder-and-execution",
    "https://openai.com/index/harness-engineering/",
    "https://www.anthropic.com/engineering/managed-agents",
    "https://www.anthropic.com/engineering/harness-design-long-running-apps",
    "https://platform.claude.com/docs/en/test-and-evaluate/develop-tests",
    "https://opentelemetry.io/docs/concepts/signals/traces/",
    "https://github.com/earendil-works/pi",
    "https://github.com/anomalyco/opencode",
    "https://github.com/stablyai/orca",
    "https://github.com/yc-software/qm",
}
REQUIRED_READING_URLS = (
    "https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents",
    "https://openai.github.io/openai-agents-python/tracing/",
    "https://openai.github.io/openai-agents-python/human_in_the_loop/",
    "https://docs.langchain.com/oss/python/langgraph/persistence",
    "https://docs.langchain.com/oss/python/langgraph/interrupts",
    "https://www.anthropic.com/engineering/building-effective-agents",
)
FORBIDDEN_TERMINOLOGY = (
    "Loop Engineering（本專案教學用語）",
    "Graph Engineering（本專案教學用語）",
    "Loop Engineering (a teaching term in this project)",
    "Graph Engineering (a teaching term in this project)",
    "Loop Engineering（本项目教学用语）",
    "Graph Engineering（本项目教学用语）",
)
ROUTE_MARKERS = {
    "zh-TW": (
        "C1 的 Agent Loop",
        "C3 的 Workflow Graph",
        "本章的安全上線整合",
    ),
    "en": (
        "Agent Loop in C1",
        "Workflow Graph / Agent Framework in C3",
        "safe production integration in this chapter",
    ),
    "zh-Hans": (
        "C1 的 Agent Loop",
        "C3 的 Workflow Graph",
        "本章的安全上线集成",
    ),
}
RESOURCE_URL_RATINGS = (
    ("https://www.anthropic.com/engineering/building-effective-agents", "⭐⭐⭐⭐⭐"),
    ("https://openai.github.io/openai-agents-python/multi_agent/", "⭐⭐⭐⭐⭐"),
    ("https://developers.openai.com/api/docs/guides/responses-multi-agent", "⭐⭐⭐"),
    ("https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/", "⭐⭐⭐⭐"),
    ("https://github.com/langchain-ai/langgraph", "⭐⭐⭐⭐⭐"),
    ("https://platform.claude.com/docs/en/test-and-evaluate/develop-tests", "⭐⭐⭐⭐⭐"),
    ("https://github.com/promptfoo/promptfoo", "⭐⭐⭐⭐⭐"),
    ("https://pypi.org/project/autoevals/", "⭐⭐⭐"),
    ("https://opentelemetry.io/docs/concepts/signals/traces/", "⭐⭐⭐⭐"),
    ("https://github.com/langfuse/langfuse", "⭐⭐⭐⭐⭐"),
    ("https://github.com/Arize-ai/phoenix", "⭐⭐⭐⭐"),
    ("https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents", "⭐⭐⭐⭐⭐"),
    ("https://github.com/anthropics/claude-agent-sdk-python", "⭐⭐⭐⭐⭐"),
    ("https://aistudio.google.com/docs/antigravity-agent", "⭐⭐⭐"),
    ("https://github.com/deepseek-ai/deepseek-harness", "⭐⭐⭐"),
    ("https://openai.github.io/openai-agents-python/human_in_the_loop/", "⭐⭐⭐⭐⭐"),
    ("https://docs.langchain.com/oss/python/langgraph/interrupts", "⭐⭐⭐⭐⭐"),
    ("https://github.com/temporalio/sdk-python", "⭐⭐⭐⭐"),
    ("https://github.com/bentoml/BentoML", "⭐⭐⭐⭐"),
    ("https://github.com/crewAIInc/crewAI", "⭐⭐⭐⭐"),
    ("https://github.com/stablyai/orca", "⭐⭐⭐⭐"),
    ("https://github.com/yc-software/qm", "⭐⭐⭐⭐"),
    ("https://github.com/AMAP-ML/LongHorizon-Harness", "⭐⭐⭐"),
    ("https://github.com/cft0808/edict", "⭐⭐⭐"),
)


def _without_closed_details(text: str) -> str:
    return re.sub(
        r"<details(?![^>]*\bopen\b)[^>]*>.*?</details>",
        "",
        text,
        flags=re.DOTALL | re.IGNORECASE,
    )


def _external_urls(text: str) -> list[str]:
    return re.findall(r"https://[^\s<>)\"']+", text)


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_reader_path_has_seven_closed_disclosures(locale: str, page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    assert text.startswith(PAGE_TITLES[locale])
    assert OLD_PAGE_TITLES[locale] not in text
    assert len(re.findall(r'<details markdown="1">', text)) == 7
    assert not re.search(r"<details[^>]*\bopen\b", text)
    visible = _without_closed_details(text)
    assert "Stage 7" not in visible
    assert "python test.py" in visible
    completion = visible.split("## ✅", 1)[1]
    assert "C4" in completion.split("\n", 1)[0]
    suffix = page.name.removeprefix("07-multi-agent-production")
    assert f"](../CAPSTONE{suffix}#track-b-project)" in completion


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_all_core_terms_are_bold_and_defined_before_exercises(
    locale: str, page: Path
) -> None:
    text = page.read_text(encoding="utf-8")
    core_heading, next_heading = CORE_SECTION_HEADINGS[locale]
    core_start = text.index(core_heading)
    core_end = text.index(next_heading, core_start)
    core = text[core_start:core_end]
    assert LEGACY_CORE_ANCHORS[locale] in text[:core_start]
    header = "".join(
        f'<th scope="col">{label}</th>' for label in CORE_TABLE_HEADERS[locale]
    )
    assert f"<thead><tr>{header}</tr></thead>" in core
    positions = []
    for label in CORE_LABELS[locale]:
        marker = f"<strong>{label}</strong>"
        assert marker in core
        positions.append(core.index(marker))
    assert re.search(r"^- \*\*", core, flags=re.MULTILINE) is None
    assert core.index("<strong>Grader") < core.index("<strong>Evaluation Harness")
    assert positions == sorted(positions)
    assert re.findall(r'scope="rowgroup" rowspan="(\d+)"', core) == ["6", "7", "6"]
    assert len(re.findall(r"<tr>", core)) == 20


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_eval_case_is_complete_and_terms_follow_the_teaching_order(
    locale: str, page: Path
) -> None:
    text = page.read_text(encoding="utf-8")
    start_heading, next_heading = EVAL_SECTION_HEADINGS[locale]
    start = text.index(start_heading)
    end = text.index(next_heading, start)
    section = text[start:end]
    visible = _without_closed_details(section)
    assert start_heading in visible
    positions = [visible.index(term) for term in EVAL_TEACHING_TERMS]
    assert positions == sorted(positions)
    for field in (
        "Input",
        "Initial State",
        "Success Criteria",
        "Forbidden Actions",
        "Optional Reference Answer",
        "Grader",
        "Case Metadata",
    ):
        assert field in visible
    assert re.search(r"Golden[^\n]*(?:not input alone|不只是 input)", visible, re.I)
    assert re.search(r"Golden[^\n]*(?:training data|訓練資料|训练数据)", visible, re.I)
    assert "few-shot" in visible.lower()
    assert "20–50" in text and (
        "not a universal minimum" in text
        or "不是所有專案的硬性最低數" in text
        or "不是所有项目的硬性最低数" in text
        or "不是通用最低要求" in text
    )


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_control_questions_are_not_product_generations_or_chapter_numbering(
    locale: str, page: Path
) -> None:
    text = page.read_text(encoding="utf-8")
    visible = _without_closed_details(text)
    assert all(marker in visible for marker in ROUTE_MARKERS[locale])
    assert not any(term in text for term in FORBIDDEN_TERMINOLOGY)
    assert not re.search(
        r"^## (?:五層工程分工|五层工程分工|The Five-Layer Engineering Split)",
        text,
        flags=re.MULTILINE,
    )
    old_backpack_phrases = (
        "一次出門用的安全書包",
        "一次出门用的安全书包",
        "A safe backpack for one trip",
    )
    assert not any(phrase in text for phrase in old_backpack_phrases)


BOUNDARY_HEADINGS = {
    "zh-TW": (
        "## 🧭 Harness、Loop、Graph 與 Eval 怎麼合作？",
        "## 🏗 Agent Harness：先把安全工作間準備好",
        "## 🔁 Agent Loop：做一步、看結果，再決定",
        "## 🗺 Workflow Graph：遇到岔路時知道往哪走",
        "## 🧪 Eval：先說要什麼，再決定怎麼評",
        "## 🔎 Observability：出錯時看得見是哪一步",
        "## 🛑 Approval、Checkpoint、Resume 與 Recovery：先停，再安全繼續",
    ),
    "en": (
        "## 🧭 Harness, Loop, Graph, and Eval: How They Work Together",
        "## 🏗 Agent Harness: Prepare the Safe Workspace",
        "## 🔁 Agent Loop: Act, Observe, Then Decide",
        "## 🗺 Workflow Graph: Know Where to Go at a Branch",
        "## 🧪 Eval: State What Good Means, Then Decide How to Grade",
        "## 🔎 Observability: See Which Step Failed",
        "## 🛑 Approval, Checkpoint, Resume, and Recovery: Stop, Then Continue Safely",
    ),
    "zh-Hans": (
        "## 🧭 Harness、Loop、Graph 与 Eval 怎么合作？",
        "## 🏗 Agent Harness：先把安全工作间准备好",
        "## 🔁 Agent Loop：做一步、看结果，再决定",
        "## 🗺 Workflow Graph：遇到岔路时知道往哪走",
        "## 🧪 Eval：先说要什么，再决定怎么评",
        "## 🔎 Observability：出错时看得见是哪一步",
        "## 🛑 Approval、Checkpoint、Resume 与 Recovery：先停，再安全继续",
    ),
}


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_harness_loop_graph_boundaries_are_visible_and_ordered(
    locale: str, page: Path
) -> None:
    visible = _without_closed_details(page.read_text(encoding="utf-8"))
    positions = [visible.index(heading) for heading in BOUNDARY_HEADINGS[locale]]
    assert positions == sorted(positions)
    loop_names = {
        "zh-TW": ("程式迴圈", "Agent Loop", "Loop Engineering"),
        "en": ("Program loop", "Agent Loop", "Loop Engineering"),
        "zh-Hans": ("程序循环", "Agent Loop", "Loop Engineering"),
    }
    assert all(name in visible for name in loop_names[locale])
    assert "IBM" in visible
    assert "Anthropic" in visible


@pytest.mark.parametrize("page", PAGES.values())
def test_required_reading_and_featured_resources_are_visible(page: Path) -> None:
    visible = _without_closed_details(page.read_text(encoding="utf-8"))
    assert all(url in visible for url in REQUIRED_READING_URLS)
    assert all(url in visible and rating in visible for url, rating in RESOURCE_URL_RATINGS)


ENTRY_SENTENCES = {
    "zh-TW": "先做四個核心練習。",
    "en": "Start with the four core exercises.",
    "zh-Hans": "先做四个核心练习。",
}
DOCKER_NOTES = {
    "zh-TW": "練習 4 想試容器部署，再安裝 Docker。",
    "en": "Install Docker only to try deploying in a container in Exercise 4.",
    "zh-Hans": "练习 4 想试容器部署，再安装 Docker。",
}


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_six_real_exercises_exist_and_the_four_step_core_path_is_visible(
    locale: str, page: Path
) -> None:
    text = page.read_text(encoding="utf-8")
    visible = _without_closed_details(text)
    for folder in EXERCISE_DIRS:
        assert (ROOT / "examples/stage-7" / folder / "README.md").is_file()
    positions = []
    for folder in CORE_EXERCISE_DIRS:
        command = f"cd examples/stage-7/{folder}"
        block_prefix = f"[ -d ../../../examples ] && cd ../../..\n{command}\n"
        commands = visible.split(block_prefix, 1)[1].split("```", 1)[0]
        if folder in ("03-observability", "05-deploy"):
            assert commands.startswith("python -m venv .venv\n")
            assert "py=.venv/Scripts/python.exe" in commands
            assert "py=.venv/bin/python" in commands
            assert '"$py" -m pip install -r requirements.txt && "$py" test.py' in commands
        else:
            assert commands.strip() == "python test.py"
        positions.append(visible.index(command))
    assert positions == sorted(positions)
    assert "../examples/stage-7/01-multi-agent-debate/README" in visible
    assert "../examples/stage-7/04-sdk-advanced/README" in visible
    assert "cd examples/stage-7/01-multi-agent-debate" not in visible
    assert "cd examples/stage-7/04-sdk-advanced" not in visible
    entry = visible.split("## 🚪", 1)[1].split("## 📚", 1)[0]
    assert ENTRY_SENTENCES[locale] in entry
    suffix = page.name.removeprefix("07-multi-agent-production")
    for lesson in ("03-tool-use-and-hello-agent", "06-memory-rag", "04-agent-frameworks", "harness-and-loop"):
        assert f"]({lesson}{suffix})" in entry
    # Say that Docker is optional before the reader starts installing things.
    assert DOCKER_NOTES[locale] in text.split("## 🧩", 1)[0]
    # The CLI reports passing tests. The per-case scores are in the fixture.
    first_lab = visible[positions[0] : positions[1]]
    locator = "def test_baseline_reports"
    for field in (locator, "case_pass_rates", "baseline", "report"):
        assert f"`{field}`" in first_lab
    example = (ROOT / "examples/stage-7/02-eval/test.py").read_text(encoding="utf-8")
    assert example.count(locator) == 1
    comparison = example.split(locator, 1)[1].split("\ndef ", 1)[0]
    assert comparison.count('"case_pass_rates":') == 2


PRODUCTION_PATH_HEADINGS = {
    "zh-TW": "## 🛡 完整上線路線：Eval → Observability → Approval／Recovery → Deploy",
    "en": "## 🛡 Complete Production Route: Eval → Observability → Approval / Recovery → Deploy",
    "zh-Hans": "## 🛡 完整上线路线：Eval → Observability → Approval／Recovery → Deploy",
}


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_production_path_is_visible_and_multi_agent_stays_optional(
    locale: str, page: Path
) -> None:
    visible = _without_closed_details(page.read_text(encoding="utf-8"))
    assert PRODUCTION_PATH_HEADINGS[locale] in visible
    assert "Outcome" in visible and "Trajectory" in visible
    core_path = visible.index(PRODUCTION_PATH_HEADINGS[locale])
    exercise_path = visible.index(CORE_EXERCISE_DIRS[0])
    optional_path = visible.index("01-multi-agent-debate")
    assert core_path < exercise_path < optional_path


def test_three_locales_have_the_same_external_urls_and_current_fact_sources() -> None:
    url_lists = {
        locale: _external_urls(page.read_text(encoding="utf-8"))
        for locale, page in PAGES.items()
    }
    assert url_lists["zh-TW"] == url_lists["en"] == url_lists["zh-Hans"]
    assert CURRENT_FACT_URLS <= set(url_lists["zh-TW"])
    for page in PAGES.values():
        assert "2026-12-16 UTC" in page.read_text(encoding="utf-8")


@pytest.mark.parametrize("page", PAGES.values())
def test_resource_table_has_accessible_merged_groups_and_24_ratings(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    tables = re.findall(r"<table align=\"center\">.*?</table>", text, flags=re.DOTALL)
    rated_tables = [table for table in tables if re.search(r"⭐{3,5}", table)]
    assert len(rated_tables) == 1
    table = rated_tables[0]
    assert len(re.findall(r'<th scope="col">', table)) == 5
    groups = re.findall(r"<tbody>(.*?)</tbody>", table, flags=re.DOTALL)
    expected = [5, 7, 7, 5]
    assert len(groups) == len(expected)
    for group, rows in zip(groups, expected):
        assert len(re.findall(r"<tr>", group)) == rows
        assert f'scope="rowgroup" rowspan="{rows}"' in group
    pairs = tuple(
        re.findall(
            r'<a href="([^"]+)">.*?</a></td><td align="center" valign="middle">(⭐{3,5})</td>',
            table,
        )
    )
    assert pairs == RESOURCE_URL_RATINGS
    temporal = next(line for line in table.splitlines() if "temporalio/sdk-python" in line)
    assert "MIT" in temporal and "Temporal" in temporal
    assert "sandbase-harness" not in table


@pytest.mark.parametrize("page", PAGES.values())
def test_static_leaderboard_and_stale_project_claims_are_absent(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    forbidden = (
        "benchmarkingagents.com",
        "rapidclaw.dev",
        "anthropics/anthropic-cookbook",
        "laude-institute/terminal-bench",
        "princeton-nlp/SWE-agent",
        "geekan/MetaGPT",
        "hiyouga/LLaMA-Factory",
        "langchain-ai/langserve",
        "qwen2.5:3b",
        "Prompt Caching（Anthropic-only）",
        "Fable 5",
        "Mythos 5",
        "Opus 4.8",
        "Rerun the same hold-out cases whenever you change",
        "每次更换模型、Prompt、Tool 或 Harness，都重新运行同一组 hold-out cases",
        "Start with five fixed questions",
        "先用 5 个固定题目做 baseline",
        '""',
        "“”",
    )
    assert not any(term in text for term in forbidden)
    assert not re.search(
        r"SOTA.{0,80}\d+(?:\.\d+)?%|\d+(?:\.\d+)?%.{0,80}SOTA",
        text,
        flags=re.IGNORECASE | re.DOTALL,
    )


def test_locale_diagrams_are_distinct_large_assets_and_referenced() -> None:
    hashes: set[str] = set()
    for locale, diagrams in DIAGRAMS.items():
        page_text = PAGES[locale].read_text(encoding="utf-8")
        assert all(marker in page_text for marker in CONTROL_DIAGRAM_ALT_MARKERS[locale])
        assert all(marker in page_text for marker in EVAL_DIAGRAM_ALT_MARKERS[locale])
        for diagram in diagrams:
            data = diagram.read_bytes()
            assert diagram.suffix == ".png"
            assert data.startswith(b"\x89PNG\r\n\x1a\n")
            width, height = struct.unpack(">II", data[16:24])
            assert width >= 1600 and height >= 900
            assert (width, height) == (1672, 941)
            hashes.add(hashlib.sha256(data).hexdigest())
            assert f"../resources/diagrams/{diagram.name}" in page_text
    assert len(hashes) == 6


def test_new_stage7_diagrams_use_png_only() -> None:
    diagram_dir = ROOT / "resources/diagrams"
    assert not list(diagram_dir.glob("agent-production-relationship*.svg"))
    assert not list(diagram_dir.glob("eval-case-anatomy*.svg"))


def test_stage7_diagram_provenance_records_both_new_layouts() -> None:
    provenance = (ROOT / "resources/diagrams/locale-variant-prompts.md").read_text(
        encoding="utf-8"
    )
    section = provenance[provenance.index("## 2026-09-13 · Stage 7 上線工程關係與 Eval Case") :]
    assert "agent-production-relationship" in section
    assert "eval-case-anatomy" in section
    assert "Input 只是完整 Eval Case 的其中一格" in section
    assert "內建圖片生成工具沒有暴露可選 model ID" in section


def test_english_page_has_no_untranslated_cjk() -> None:
    text = PAGES["en"].read_text(encoding="utf-8")
    text = text.replace("繁體中文", "").replace("简体中文", "")
    assert re.search(r"[\u3400-\u9fff]", text) is None


OPTIONAL_READING_CLAUSES = {
    "zh-TW": {
        "openai": (
            "仍是 Beta。支援 GPT-6.3 Astra、GPT-6.2 Astra／Sol 與 GPT-6.1 Sol。也支援所有 GPT-5.6 模型。",
            "有各自 context，但共用請求的模型與工具。這不等於 SDK 的 manager／handoff。",
            "`max_concurrent_subagents` 預設為 3，計算整棵樹的活躍 subagent，不含 root。",
            "並行設定、總數與樹深沒有固定上限；分工可能增加 token。",
            "`max_tool_calls` 不支援。`reasoning.summary` 與 `/responses/compact` 也不支援。各 Agent 改用獨立的 server-side 自動 compaction。",
            "Hosted collaboration 由 API 執行；自訂 function call 仍由應用程式執行。",
            "Context 分開不代表工具權限隔離；應用程式仍須核准敏感工具，並限制成本與停止條件。",
        ),
        "google": (
            "Antigravity 是 Public Preview。",
            "`antigravity-preview-09-2026` 預設用 Gemini 4 Hydrogen。",
            "下一輪還能讀到先前的檔案。它能執行程式、呼叫自訂函式，也能連接遠端 MCP 伺服器。",
            "網路預設不限對外連線；先設 allowlist 與最小工具權限。",
            "搜尋與 URL 擷取不代表 GUI 瀏覽器控制；目前 `computer_use` 不支援。",
            "Google 文件說明：以 managed credential ID 引用秘密。Egress proxy 注入秘密，不暴露在 sandbox。",
            "Agent 能使用所提供 credential 的完整權限範圍；只授予任務需要的最小範圍。",
        ),
    },
    "en": {
        "openai": (
            "is in Beta for GPT-6.3 Astra, GPT-6.2 Astra and Sol, GPT-6.1 Sol, and all GPT-5.6 models.",
            "subagents with separate contexts. They share the request's model and tools; this is not SDK manager / handoff orchestration.",
            "`max_concurrent_subagents` defaults to 3 active subagents across the tree and excludes the root.",
            "Concurrency settings, total agents, and tree depth have no fixed cap; delegation can add tokens.",
            "`max_tool_calls`, `reasoning.summary`, and `/responses/compact` are unsupported; server-side automatic compaction runs independently for each Agent.",
            "The API executes hosted collaboration; your application executes custom function calls.",
            "Separate contexts do not isolate tool permissions: the application must still approve sensitive tools and enforce budgets and stop conditions.",
        ),
        "google": (
            "offers Antigravity in Public Preview.",
            "`antigravity-preview-09-2026` defaults to Gemini 4 Hydrogen.",
            "can read files from earlier turns. It can run code, call custom functions and connect to remote MCP servers.",
            "Outbound network access is unrestricted by default; set an allowlist and minimal tool permissions.",
            "Search and URL fetching do not imply GUI browser control; `computer_use` is unsupported.",
            "Google's docs describe referencing secrets by managed credential ID: the egress proxy injects them without exposing them in the sandbox.",
            "An Agent can use the full scope of a supplied credential; grant only the minimum scope needed.",
        ),
    },
    "zh-Hans": {
        "openai": (
            "仍是 Beta。支持 GPT-6.3 Astra、GPT-6.2 Astra／Sol 和 GPT-6.1 Sol。也支持所有 GPT-5.6 模型。",
            "有各自 context，但共用请求的模型与工具。这不等于 SDK 的 manager／handoff。",
            "`max_concurrent_subagents` 默认为 3，计算整棵树的活跃 subagent，不含 root。",
            "并行设置、总数与树深没有固定上限；分工可能增加 token。",
            "`max_tool_calls` 不支持。`reasoning.summary` 与 `/responses/compact` 也不支持。各 Agent 改用独立的 server-side 自动 compaction。",
            "Hosted collaboration 由 API 运行；自定义 function call 仍由应用程序运行。",
            "Context 分开不代表工具权限隔离；应用程序仍须批准敏感工具，并限制成本与停止条件。",
        ),
        "google": (
            "Antigravity 是 Public Preview。",
            "`antigravity-preview-09-2026` 默认用 Gemini 4 Hydrogen。",
            "下一轮还能读到之前的文件。它能运行程序、调用自定义函数，也能连接远程 MCP 服务器。",
            "网络默认不限对外连接；先设 allowlist 与最小工具权限。",
            "搜索与 URL 获取不代表 GUI 浏览器控制；目前 `computer_use` 不支持。",
            "Google 文档说明：以 managed credential ID 引用秘密。Egress proxy 注入秘密，不暴露在 sandbox。",
            "Agent 能使用所提供 credential 的完整权限范围；只授予任务需要的最小范围。",
        ),
    },
}


def _assert_optional_reading_boundaries(text: str, locale: str) -> None:
    # Scope the clauses to their provider's optional notes, so a correct phrase
    # elsewhere cannot mask a reversed limit or execution responsibility here.
    openai_start = text.index("- **" + OPTIONAL_READING_LABELS[locale])
    google_start = text.index("- [Google Managed Agents]", openai_start)
    notes_end = text.index("\n</details>", google_start)
    for provider, notes in (
        ("openai", text[openai_start:google_start]),
        ("google", text[google_start:notes_end]),
    ):
        for clause in OPTIONAL_READING_CLAUSES[locale][provider]:
            assert clause in notes, f"{locale}/{provider}: missing boundary: {clause}"


OPTIONAL_READING_LABELS = {
    "zh-TW": "選修官方文件",
    "en": "Optional official docs",
    "zh-Hans": "选修官方文档",
}


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_optional_managed_readings_are_dated_and_keep_security_boundaries(
    locale: str, page: Path
) -> None:
    text = page.read_text(encoding="utf-8")
    visible = _without_closed_details(text)
    assert "2026-12-16 UTC" in visible
    assert "verified_on=2026-12-16" in text
    assert "https://developers.openai.com/api/docs/guides/responses-multi-agent" in visible
    assert "https://aistudio.google.com/docs/antigravity-agent" in visible
    assert "https://aistudio.google.com/docs/antigravity-agent#model-selection" in text
    assert "https://adk.dev/evaluate/" in visible
    _assert_optional_reading_boundaries(text, locale)
    # The provider's orchestration is a reading option, not a new runnable path.
    assert "client.beta.responses" not in text
    assert "client.interactions.create" not in text
    assert "Gemini 4 Argon" not in text


@pytest.mark.parametrize("locale,page", PAGES.items())
@pytest.mark.parametrize("provider", ("openai", "google"))
def test_optional_boundary_checks_reject_direction_and_number_mutations(
    locale: str, page: Path, provider: str
) -> None:
    text = page.read_text(encoding="utf-8")
    # Exercise every requirement clause in memory without editing the checkout.
    for clause in OPTIONAL_READING_CLAUSES[locale][provider]:
        mutation = clause.replace("3 active", "13 active").replace("為 3，", "為 13，").replace("为 3，", "为 13，")
        if mutation == clause:
            mutation = clause.replace("unsupported", "supported").replace("不支援", "支援").replace("不支持", "支持")
        if mutation == clause:
            mutation = clause.replace("independently", "jointly").replace("獨立", "共同").replace("独立", "共同")
        if mutation == clause:
            mutation = clause[:-1] + " [reversed boundary]"
        assert mutation != clause
        with pytest.raises(AssertionError, match=f"{locale}/{provider}"):
            _assert_optional_reading_boundaries(text.replace(clause, mutation), locale)



def test_optional_resource_reviews_do_not_relabel_the_full_fact_pack() -> None:
    import yaml

    pack = yaml.safe_load(
        (ROOT / "scripts/freshness-models.yml").read_text(encoding="utf-8")
    )["stage07_fact_pack"]
    assert pack["verified_on"] == "2026-12-16"
    assert pack["resource_updates"] == {
        "openai_responses_multi_agent": "2026-12-16",
        "google_managed_agents": "2026-12-16",
    }
    assert pack["official_sources"]["openai_responses_multi_agent"] == (
        "https://developers.openai.com/api/docs/guides/responses-multi-agent"
    )
    assert pack["official_sources"]["google_managed_agents"] == (
        "https://ai.google.dev/gemini-api/docs/agents"
    )
    assert pack["official_sources"]["google_antigravity_agent"] == (
        "https://aistudio.google.com/docs/antigravity-agent#model-selection"
    )


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_new_official_reading_rows_state_audience_and_form(locale: str, page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    audience, form = {
        "zh-TW": ("已完成單 Agent 者", "官方文件"),
        "zh-Hans": ("已完成单 Agent 者", "官方文档"),
        "en": ("Readers with a single-Agent baseline", "official docs"),
    }[locale]
    for url in ("https://developers.openai.com/api/docs/guides/responses-multi-agent", "https://aistudio.google.com/docs/antigravity-agent"):
        row = next(line for line in text.splitlines() if "<tr>" in line and f'href="{url}"' in line)
        assert audience in row
        assert form in row


def _modified_chinese_prose(text: str, locale: str, scope: str) -> str:
    if scope == "optional-notes":
        start = text.index("- **" + OPTIONAL_READING_LABELS[locale])
        return text[start:text.index("\n</details>", start)]
    if scope == "intro":
        start = text.index("-->", text.index("<!-- freshness:")) + 3
        return text[start:text.index("\n> **", start)]
    assert scope == "receipt"
    return next(paragraph for paragraph in text.split("\n\n") if "**execution receipt" in paragraph)


def _assert_short_chinese_sentences(prose: str) -> None:
    # Count visible sentences, excluding link destinations and Markdown
    # decoration, while preserving exact technical identifier characters.
    prose = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", prose)
    prose = prose.replace("**", "").replace("`", "")
    for line in prose.splitlines():
        if line.startswith("#"):
            continue
        for sentence in re.split(r"(?<=[。！？])", line.lstrip("- ")):
            if sentence.strip():
                assert len(sentence.strip()) <= 60, sentence


@pytest.mark.parametrize("locale", ("zh-TW", "zh-Hans"))
@pytest.mark.parametrize("scope", ("optional-notes", "intro", "receipt"))
def test_modified_chinese_prose_fits_written_sentence_style(locale: str, scope: str) -> None:
    text = PAGES[locale].read_text(encoding="utf-8")
    _assert_short_chinese_sentences(_modified_chinese_prose(text, locale, scope))


@pytest.mark.parametrize("locale", ("zh-TW", "zh-Hans"))
@pytest.mark.parametrize("scope", ("intro", "receipt"))
def test_sentence_style_rejects_rejoined_intro_and_receipt(locale: str, scope: str) -> None:
    text = PAGES[locale].read_text(encoding="utf-8")
    prose = _modified_chinese_prose(text, locale, scope)
    if scope == "intro":
        boundary = "可恢復。這稱為" if locale == "zh-TW" else "可恢复。这称为"
    else:
        boundary = "**。記下" if locale == "zh-TW" else "**。记下"
    assert boundary in prose
    with pytest.raises(AssertionError):
        _assert_short_chinese_sentences(prose.replace(boundary, boundary.replace("。", "，")))


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_new_reading_ratings_are_document_based_and_live_apis_are_untested(locale: str, page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    paragraph = next(line for line in text.splitlines() if "GitHub stars" in line and not line.startswith("<"))
    basis, untested = {
        "zh-TW": ("三星依文件教學價值", "未實跑 API"),
        "zh-Hans": ("三星依文档教学价值", "未实跑 API"),
        "en": ("Their ratings reflect documented teaching value", "they haven't been run against live APIs"),
    }[locale]
    assert basis in paragraph
    assert untested in paragraph
