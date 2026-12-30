"""C4 reader path, its look-up page, current facts and the three languages."""

from __future__ import annotations

import re
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SUFFIX = {"zh-TW": "", "en": ".en", "zh-Hans": ".zh-Hans"}
PAGES = {
    locale: ROOT / f"stages/07-multi-agent-production{suffix}.md"
    for locale, suffix in SUFFIX.items()
}
# C4 keeps the shortest path. The comparisons, the hosted services and the longer
# checklist live on one look-up page.
REFERENCES = {
    locale: ROOT / f"resources/agent-build-reference{suffix}.md"
    for locale, suffix in SUFFIX.items()
}
BOTH = [*PAGES.values(), *REFERENCES.values()]
PAGE_TITLES = {
    "zh-TW": "# C4 — 朋友也想用，換個問題還準嗎？",
    "en": "# C4 — Your friends want to use it. Is it still right with other questions?",
    "zh-Hans": "# C4 — 朋友也想用，换个问题还准吗？",
}
# Links to the chapter as it was before the trip assistant must still land here.
LEGACY_ANCHORS = {
    "zh-TW": (
        "stage-7--agent-上線工程可測可看可停可恢復",
        "-先認識核心詞",
        "agent-harness",
        "stage7-practice",
    ),
    "en": (
        "stage-7--agent-production-engineering-testable-observable-stoppable-and-recoverable",
        "-meet-the-core-terms-first",
        "agent-harness",
        "stage7-practice",
    ),
    "zh-Hans": (
        "stage-7--agent-上线工程可测可看可停可恢复",
        "-先认识核心词",
        "agent-harness",
        "stage7-practice",
    ),
}
OPTIONAL_EXERCISES = (
    "02-eval",
    "03-observability",
    "06-safe-execution",
    "05-deploy",
    "04-sdk-advanced",
    "01-multi-agent-debate",
)
CURRENT_FACT_URLS = {
    "https://openai.github.io/openai-agents-python/running_agents/",
    "https://openai.github.io/openai-agents-python/multi_agent/",
    "https://www.ibm.com/think/topics/loop-engineering",
    "https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents",
    "https://platform.openai.com/docs/api-reference/graders?api-mode=chat",
    "https://openai.github.io/openai-agents-python/human_in_the_loop/",
    "https://docs.langchain.com/oss/python/langgraph/interrupts",
    "https://docs.langchain.com/oss/python/langgraph/workflows-agents",
    "https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/",
    "https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/builder-and-execution",
    "https://openai.com/index/harness-engineering/",
    "https://www.anthropic.com/engineering/managed-agents",
    "https://platform.claude.com/docs/en/test-and-evaluate/develop-tests",
    "https://opentelemetry.io/docs/concepts/signals/traces/",
    "https://github.com/earendil-works/pi",
    "https://github.com/anomalyco/opencode",
    "https://github.com/stablyai/orca",
    "https://github.com/yc-software/qm",
}
FORBIDDEN_TERMINOLOGY = (
    "Loop Engineering（本專案教學用語）",
    "Graph Engineering（本專案教學用語）",
    "Loop Engineering (a teaching term in this project)",
    "Graph Engineering (a teaching term in this project)",
    "Loop Engineering（本项目教学用语）",
    "Graph Engineering（本项目教学用语）",
    "Harness + Eval = Loop",
)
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
C4_URL_RATINGS = (
    ("https://github.com/promptfoo/promptfoo", "⭐⭐⭐⭐⭐"),
    ("https://adk.dev/evaluate/", "⭐⭐⭐⭐"),
    ("https://github.com/langfuse/langfuse", "⭐⭐⭐⭐⭐"),
    ("https://github.com/Arize-ai/phoenix", "⭐⭐⭐⭐"),
    ("https://github.com/temporalio/sdk-python", "⭐⭐⭐⭐"),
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


def _section(text: str, anchor: str, next_anchor: str) -> str:
    start = text.index(f'<a id="{anchor}"></a>')
    return text[start : text.index(f'<a id="{next_anchor}"></a>', start)]


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_reader_path_and_old_links(locale: str, page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    assert text.startswith(PAGE_TITLES[locale] + "\n")
    assert not re.search(r"<details[^>]*\bopen\b", text)
    for anchor in LEGACY_ANCHORS[locale]:
        assert f'<a id="{anchor}"></a>' in text, anchor
    visible = _without_closed_details(text)
    assert "Stage 7" not in visible
    completion = visible.split("## ✅", 1)[1]
    assert "C4" in completion.split("\n", 1)[0]
    suffix = SUFFIX[locale]
    assert f"](../CAPSTONE{suffix}.md#track-b-project)" in completion
    entry = visible.split("## 🚪", 1)[1].split("## 🧩", 1)[0]
    for lesson in ("03-tool-use-and-hello-agent", "06-memory-rag", "04-agent-frameworks", "harness-and-loop", "review-and-trim"):
        assert f"]({lesson}{suffix}.md)" in entry


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_seven_core_terms_are_grouped_by_when_the_reader_needs_them(
    locale: str, page: Path
) -> None:
    text = page.read_text(encoding="utf-8")
    core = text[text.index("## 🧩") : text.index("## 📚")]
    assert re.findall(r'scope="rowgroup" rowspan="(\d+)"', core) == ["3", "1", "2", "1"]
    terms = re.findall(r"<td nowrap><strong>([A-Za-z-]+)", core)
    assert terms == ["Evaluation", "Outcome", "Trajectory", "Trace", "Recovery", "Idempotency", "Deploy"]


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_three_exercises_run_before_the_optional_folders(locale: str, page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    visible = _without_closed_details(text)
    folder = "examples/trip/C4" if locale == "zh-TW" else f"examples/trip/{locale}/C4"
    assert f"cd {folder}\npython -m pip install -r requirements.txt" in visible
    assert (ROOT / folder / "demo.py").is_file()
    # Every exercise starts with something that needs no model.
    for command in ("python demo.py", "python demo.py 2", "python demo.py 3"):
        assert f"{command}\n" in visible
    practice = visible.index("## 🛠")
    path = visible.index("## 🚀")
    positions = [visible.index(f"../examples/stage-7/{name}/README") for name in OPTIONAL_EXERCISES]
    assert practice < path < positions[0]
    assert positions == sorted(positions)
    for name in OPTIONAL_EXERCISES:
        assert (ROOT / "examples/stage-7" / name / "README.md").is_file()
        assert f"cd examples/stage-7/{name}" not in visible


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_four_gates_keep_their_order_before_a_friend_uses_it(locale: str, page: Path) -> None:
    path = page.read_text(encoding="utf-8").split("## 🚀", 1)[1].split("\n## ", 1)[0]
    names = re.findall(r"^\| ([1-4])\. \*\*([^*]+)\*\*", path, flags=re.MULTILINE)
    assert [number for number, _ in names] == ["1", "2", "3", "4"]
    assert names[-1][1] in ("部署", "Deploy")
    assert f"../resources/agent-build-reference{SUFFIX[locale]}.md#production-checklist" in path
    checklist = _section(
        REFERENCES[locale].read_text(encoding="utf-8"), "production-checklist", "agent-harness"
    )
    order = [checklist.index(f"{n}. **{word}") for n, word in enumerate(("Eval", "Observability", "Approval", "Deploy"), 1)]
    assert order == sorted(order)
    assert "Outcome" in checklist and "Trajectory" in checklist
    assert "20–50" in checklist
    assert re.search(r"硬性最低[數数]|not a universal minimum", checklist)


@pytest.mark.parametrize("locale,page", REFERENCES.items())
def test_eval_case_is_complete_and_terms_follow_the_teaching_order(
    locale: str, page: Path
) -> None:
    section = _section(page.read_text(encoding="utf-8"), "eval-parts", "benchmarks")
    visible = _without_closed_details(section)
    fields = [
        visible.index(f"**{field}")
        for field in (
            "Input", "Initial State", "Success Criteria", "Forbidden Actions",
            "Reference Answer", "Grader", "Case Metadata", "Eval Suite",
            "Evaluation Harness", "Trial", "Baseline", "Regression",
            "Development Set", "Holdout Set",
        )
    ]
    assert fields == sorted(fields)
    assert re.search(r"Golden[^\n]*(?:not input alone|不只是 input)", visible, re.I)
    assert re.search(r"Golden[^\n]*(?:training data|訓練資料|训练数据)", visible, re.I)
    assert "few-shot" in visible.lower()


@pytest.mark.parametrize("page", BOTH)
def test_engineering_names_are_not_product_generations(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    assert not any(term in text for term in FORBIDDEN_TERMINOLOGY)
    assert not re.search(
        r"^## (?:五層工程分工|五层工程分工|The Five-Layer Engineering Split)",
        text,
        flags=re.MULTILINE,
    )


@pytest.mark.parametrize("locale,page", REFERENCES.items())
def test_loop_names_say_who_uses_them(locale: str, page: Path) -> None:
    text = _section(page.read_text(encoding="utf-8"), "tool-names", "projects")
    first = {"zh-TW": "程式迴圈", "en": "Program loop", "zh-Hans": "程序循环"}[locale]
    positions = [text.index(f"**{name}**") for name in (first, "Agent Loop", "Loop Engineering")]
    assert positions == sorted(positions)
    assert "IBM" in text and "Anthropic" in text
    assert {
        "zh-TW": "不是 Harness 的下一代產品",
        "en": "is not the next Harness product generation",
        "zh-Hans": "不是 Harness 的下一代产品",
    }[locale] in text


def test_three_locales_share_urls_and_current_fact_sources() -> None:
    from own_language_pages import without_own_language

    found: set[str] = set()
    for group in (PAGES, REFERENCES):
        urls = {
            locale: _external_urls(without_own_language(page.read_text(encoding="utf-8"), locale))
            for locale, page in group.items()
        }
        assert urls["zh-TW"] == urls["en"] == urls["zh-Hans"]
        found |= set(urls["zh-TW"])
    assert CURRENT_FACT_URLS <= found
    for page in BOTH:
        assert "2026-12-16 UTC" in page.read_text(encoding="utf-8")


@pytest.mark.parametrize(
    "page,expected,ratings",
    [(page, [2, 2, 1], C4_URL_RATINGS) for page in PAGES.values()]
    + [(page, [5, 7, 7, 5], RESOURCE_URL_RATINGS) for page in REFERENCES.values()],
)
def test_resource_tables_have_merged_groups_and_ratings(
    page: Path, expected: list[int], ratings: tuple[tuple[str, str], ...]
) -> None:
    visible = _without_closed_details(page.read_text(encoding="utf-8"))
    table = re.findall(r"<table align=\"center\">.*?</table>", visible.split("## 🎯" if "## 🎯" in visible else '<a id="projects"></a>', 1)[1], flags=re.DOTALL)[0]
    assert len(re.findall(r'<th scope="col">', table)) == 5
    groups = re.findall(r"<tbody>(.*?)</tbody>", table, flags=re.DOTALL)
    assert len(groups) == len(expected)
    for group, rows in zip(groups, expected):
        assert len(re.findall(r"<tr>", group)) == rows
        assert f'scope="rowgroup" rowspan="{rows}"' in group
    pairs = tuple(
        re.findall(
            r'<a href="([^"]+)">.*?</a></td><td align="center" valign="middle">(?:<span data-field="rating">)?(⭐{3,5})',
            table,
        )
    )
    assert pairs == ratings
    temporal = next(line for line in table.splitlines() if "temporalio/sdk-python" in line)
    assert "MIT" in temporal and "Temporal" in temporal
    assert "sandbase-harness" not in table


@pytest.mark.parametrize("page", BOTH)
def test_static_leaderboard_and_stale_project_claims_are_absent(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    prose = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    forbidden = (
        "benchmarkingagents.com",
        "rapidclaw.dev",
        "anthropics/anthropic-cookbook",
        "laude-institute/terminal-bench",
        "princeton-nlp/SWE-agent",
        "geekan/MetaGPT",
        "hiyouga/LLaMA-Factory",
        "langchain-ai/langserve",
        "Prompt Caching（Anthropic-only）",
        "Fable 5",
        "Mythos 5",
        "Opus 4.8",
        "Rerun the same hold-out cases whenever you change",
        "每次更换模型、Prompt、Tool 或 Harness，都重新运行同一组 hold-out cases",
        "Start with five fixed questions",
        "先用 5 个固定题目做 baseline",
        "“”",
    )
    assert not any(term in text for term in forbidden)
    assert '""' not in prose
    assert not re.search(
        r"SOTA.{0,80}\d+(?:\.\d+)?%|\d+(?:\.\d+)?%.{0,80}SOTA",
        text,
        flags=re.IGNORECASE | re.DOTALL,
    )


@pytest.mark.parametrize("group", (PAGES, REFERENCES))
def test_english_page_has_no_untranslated_cjk(group: dict[str, Path]) -> None:
    text = group["en"].read_text(encoding="utf-8")
    text = text.replace("繁體中文", "").replace("简体中文", "")
    assert re.search(r"[\u3400-\u9fff]", text) is None


HOSTED_CLAUSES = {
    "zh-TW": {
        "openai": (
            "支援 GPT-6.3 Astra、GPT-6.2 Astra／Sol、GPT-6.1 Sol，以及所有 GPT-5.6 模型。",
            "共用同一個模型和同一組工具。對話分開，不代表權限也分開，敏感的工具還是要由你的程式先擋下來問人。",
            "`max_concurrent_subagents` 預設同時跑 3 個，不含主助手。總數和層數沒有固定上限，要自己設停止條件。",
            "不支援 `max_tool_calls`、`reasoning.summary` 和 `/responses/compact`。對話太長時，每個助手會各自自動壓縮。",
            "分工由 API 執行，你自己寫的函式還是在你的程式裡執行。",
        ),
        "google": (
            "`antigravity-preview-09-2026` 預設用 Gemini 4 Hydrogen，下一輪還能讀到先前的檔案。",
            "它能執行程式、呼叫自訂函式，也能連接遠端 MCP 伺服器。它會搜尋和讀網址，但不會操作瀏覽器畫面，目前不支援 `computer_use`。",
            "先設好能連哪些網站（allowlist）和最少的工具權限。隔離環境不能取代考題、核准和復原。",
            "隔離環境裡看不到內容。不過助手能用到那把金鑰的全部權限，所以只給最小範圍的金鑰。",
        ),
    },
    "en": {
        "openai": (
            "It supports GPT-6.3 Astra, GPT-6.2 Astra and Sol, GPT-6.1 Sol, and all GPT-5.6 models.",
            "all share one model and one set of tools. Separate conversations do not mean separate permissions. Your program must still stop and ask before a sensitive tool runs.",
            "`max_concurrent_subagents` defaults to 3 at a time, not counting the main one. There is no fixed cap on the total or the depth, so set your own stop conditions.",
            "`max_tool_calls`, `reasoning.summary` and `/responses/compact` are not supported. Each agent compacts its own long conversation automatically.",
            "The API runs the teamwork. Functions you wrote still run in your own program.",
        ),
        "google": (
            "`antigravity-preview-09-2026` defaults to Gemini 4 Hydrogen, and it can read files from earlier turns.",
            "It can run code, call custom functions and connect to remote MCP servers. It can search and read URLs, but it does not operate a browser window. `computer_use` is not supported yet.",
            "Set which sites it may reach (an allowlist) and give it the fewest tools it needs. A sandbox does not replace tests, approval and recovery.",
            "so the sandbox never sees them. The agent can still use everything that credential allows, so hand over only the narrowest one.",
        ),
    },
    "zh-Hans": {
        "openai": (
            "支持 GPT-6.3 Astra、GPT-6.2 Astra／Sol、GPT-6.1 Sol，以及所有 GPT-5.6 模型。",
            "共用同一个模型和同一组工具。对话分开，不代表权限也分开，敏感的工具还是要由你的程序先拦下来问人。",
            "`max_concurrent_subagents` 默认同时跑 3 个，不含主助手。总数和层数没有固定上限，要自己设停止条件。",
            "不支持 `max_tool_calls`、`reasoning.summary` 和 `/responses/compact`。对话太长时，每个助手会各自自动压缩。",
            "分工由 API 执行，你自己写的函数还是在你的程序里运行。",
        ),
        "google": (
            "`antigravity-preview-09-2026` 默认用 Gemini 4 Hydrogen，下一轮还能读到之前的文件。",
            "它能运行程序、调用自定义函数，也能连接远程 MCP 服务器。它会搜索和读网址，但不会操作浏览器画面，目前不支持 `computer_use`。",
            "先设好能连哪些网站（allowlist）和最少的工具权限。隔离环境不能取代考题、批准和恢复。",
            "隔离环境里看不到内容。不过助手能用到那把密钥的全部权限，所以只给最小范围的密钥。",
        ),
    },
}


def _assert_hosted_boundaries(text: str, locale: str) -> None:
    # Scope the clauses to their provider's notes, so a correct phrase elsewhere
    # cannot mask a reversed limit or execution responsibility here.
    notes = _section(text, "hosted-agents", "production-checklist")
    openai, google = notes.split("**OpenAI Responses Multi-agent**", 1)[1].split("**Google Managed Agents**", 1)
    for provider, part in (("openai", openai), ("google", google)):
        for clause in HOSTED_CLAUSES[locale][provider]:
            assert clause in part, f"{locale}/{provider}: missing boundary: {clause}"


@pytest.mark.parametrize("locale,page", REFERENCES.items())
def test_hosted_services_are_dated_and_keep_security_boundaries(locale: str, page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    notes = _without_closed_details(_section(text, "hosted-agents", "production-checklist"))
    assert "2026-12-16 UTC" in notes and "2026-12-26 UTC" in notes
    assert "verified_on=2026-12-16" in text
    assert "https://developers.openai.com/api/docs/guides/responses-multi-agent" in notes
    assert "https://aistudio.google.com/docs/antigravity-agent#model-selection" in notes
    assert re.search(r"\| Beta[,，]", notes) and "Public Preview" in notes
    _assert_hosted_boundaries(text, locale)
    # The provider's orchestration is a reading option, not a new runnable path.
    assert "client.beta.responses" not in text
    assert "client.interactions.create" not in text
    assert "Gemini 4 Argon" not in text


@pytest.mark.parametrize("locale,page", REFERENCES.items())
@pytest.mark.parametrize("provider", ("openai", "google"))
def test_hosted_boundary_checks_reject_direction_and_number_mutations(
    locale: str, page: Path, provider: str
) -> None:
    text = page.read_text(encoding="utf-8")
    # Exercise every requirement clause in memory without editing the checkout.
    for clause in HOSTED_CLAUSES[locale][provider]:
        mutation = re.sub(r"(同時跑|同时跑|defaults to) 3 ", r"\1 13 ", clause)
        for before, after in (("not supported", "supported"), ("不支援", "支援"), ("不支持", "支持"), ("不能取代", "可以取代"), ("does not replace", "replaces")):
            if mutation == clause:
                mutation = clause.replace(before, after)
        if mutation == clause:
            mutation = clause[:-1] + " [reversed boundary]"
        assert mutation != clause
        with pytest.raises(AssertionError, match=f"{locale}/{provider}"):
            _assert_hosted_boundaries(text.replace(clause, mutation), locale)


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


@pytest.mark.parametrize("locale", ("zh-TW", "zh-Hans"))
def test_hosted_notes_keep_short_sentences(locale: str) -> None:
    notes = _section(REFERENCES[locale].read_text(encoding="utf-8"), "hosted-agents", "production-checklist")
    # Count what the reader sees: no link targets, no Markdown marks.
    notes = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", notes).replace("**", "").replace("`", "")
    for line in notes.splitlines():
        if line.startswith(("#", "|", "<")):
            continue
        for sentence in re.split(r"(?<=[。！？])", line.lstrip("- ")):
            assert len(sentence.strip()) <= 70, sentence


@pytest.mark.parametrize("locale,page", REFERENCES.items())
def test_ratings_of_hosted_services_are_document_based(locale: str, page: Path) -> None:
    text = page.read_text(encoding="utf-8").split('<a id="projects"></a>', 1)[1]
    paragraph = next(line for line in text.splitlines() if "OpenAI Responses Multi-agent" in line and not line.startswith(("<", " ")))
    assert {
        "zh-TW": "只看過文件，沒有實跑",
        "en": "were rated from their documents and not run",
        "zh-Hans": "只看过文档，没有实跑",
    }[locale] in paragraph
