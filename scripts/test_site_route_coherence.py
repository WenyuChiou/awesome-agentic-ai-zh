from __future__ import annotations

import hashlib
import json
import re
from html import unescape
import struct
from pathlib import Path

import pytest
import yaml


def _rendered_link_titles(text: str) -> list[str]:
    import markdown

    rendered = markdown.markdown(text, extensions=["extra"])
    # A station shows its number above its name, so "C1<br>Tools" reads as "C1 Tools".
    return [" ".join(unescape(re.sub(r"<[^>]+>", "", title.replace("<br>", " "))).split())
            for title in re.findall(r"<a\b[^>]*>(.*?)</a>", rendered, flags=re.DOTALL)]


ROOT = Path(__file__).resolve().parents[1]

LOCALES = {
    "zh-TW": {
        "suffix": "",
        "track_a": "### 路線 A",
        "track_b": "### 路線 B",
        "track_c": "### 路線 C",
        "shared_bc": "### B、C 共用",
        "optional_heading": "### 選修：",
        "web_pages": "操作網頁",
        "optional": ("建議", "選修"),
        "stage5_skip": "第一次走路線 B 可以先不看",
        "readme_example_label": "可執行範例入口",
        "readme_forbidden": ("illustrative", "1-5", "想 USE", "想 BUILD", "5.5-5.7", "5.5–5.7"),
        "live_model_options": "本機或雲端模型",
        "walkthrough_next": (
            "../stages/07.5-advanced-agentic-concepts.md",
            "../stages/08-agent-interfaces.md",
            "../README.md",
        ),
        "walkthrough_stale": ("300 行", "for-researcher branch", "個人助理 branch"),
        "legacy_a2_anchor": "-進-a3-前的自我檢查",
        "legacy_stage5_anchor": "-進入-stage-6-前的自我檢查",
        "legacy_roadmap_anchors": (
            "近期想補的缺口",
            "進行中--隨時可貢獻",
            "-動手練習覆蓋補齊",
            "-audience-branch-深化",
            "-stage-2--stage-3-2026-freshness-小修",
            "基礎建設maintainer-進行中",
            "想法箱待討論還沒承諾",
        ),
        "foundation_route": "`Stage 0 → 1 → 2 → 3`",
        "track_a_route": "`A1 → A2 → A3 → A4`",
        "track_b_route": "`B1 → B2 → B3 → B4 → B、C 共用 → B5`",
        "track_c_route": "`C1 → C2 → C3 → B、C 共用 → C4`",
        "advanced_optional": "進階設計選修",
        "roadmap_stale": (
            "2026-05 snapshot",
            "Stage 2 / Stage 3 2026 freshness 小修",
            "GitHub Pages,評估中",
            "首頁學習地圖之後再重畫",
        ),
        "foundation3_title": "Stage 3 — 工具、連接、技能與記憶",
        "stage3_title": "C1 — 工具使用與第一個 Agent Loop",
        "stage3_topic": "工具使用與第一個 Agent Loop",
        "stage3_short": "工具與迴圈",
        "stage4_title": "C3 — 排流程：Workflow Graph 與 Agent 框架",
        "stage4_topic": "Workflow Graph 與 Agent 框架",
        "stage4_short": "排流程",
        "stage7_title": "C4 — Agent 上線工程：可測、可看、可停、可恢復",
        "stage7_short": "上線",
    },
    "en": {
        "suffix": ".en",
        "track_a": "### Track A",
        "track_b": "### Track B",
        "track_c": "### Track C",
        "shared_bc": "### Shared by B and C",
        "optional_heading": "### Optional:",
        "web_pages": "operating web pages",
        "optional": ("recommended", "optional"),
        "stage5_skip": "You can skip this page on your first time through Track B.",
        "readme_example_label": "Runnable examples",
        "readme_forbidden": ("illustrative", "1-5", "5.5-5.7", "5.5–5.7"),
        "live_model_options": "local or cloud model",
        "walkthrough_next": (
            "../stages/07.5-advanced-agentic-concepts.en.md",
            "../stages/08-agent-interfaces.en.md",
            "../README.en.md",
        ),
        "walkthrough_stale": ("300 lines", "for-researcher branch", "personal-assistant branch"),
        "legacy_a2_anchor": "-self-check-before-a3",
        "legacy_stage5_anchor": "-self-check-before-stage-6",
        "legacy_roadmap_anchors": (
            "near-term-gaps-we-want-to-fill",
            "in-progress--always-open-to-contributions",
            "-fill-out-hands-on-exercise-coverage",
            "-deepen-the-audience-branch-files",
            "-stage-2--stage-3-2026-freshness-touch-up",
            "infrastructure-maintainer-in-progress",
            "idea-box-pending-discussion-not-committed-yet",
        ),
        "foundation_route": "`Stage 0 → 1 → 2 → 3`",
        "track_a_route": "`A1 → A2 → A3 → A4`",
        "track_b_route": "`B1 → B2 → B3 → B4 → Shared by B and C → B5`",
        "track_c_route": "`C1 → C2 → C3 → Shared by B and C → C4`",
        "advanced_optional": "Advanced design is optional",
        "roadmap_stale": (
            "2026-05 snapshot",
            "Stage 2 / Stage 3 2026 freshness",
            "GitHub Pages, under evaluation",
            "homepage learning map is redrawn",
        ),
        "foundation3_title": "Stage 3 — Tools, connections, skills, and memory",
        "stage3_title": "C1 — Tool Use & Your First Agent Loop",
        "stage3_topic": "Tool Use & Your First Agent Loop",
        "stage3_short": "Tools and the loop",
        "stage4_title": "C3 — Arrange the workflow: Workflow Graphs & Agent Frameworks",
        "stage4_topic": "Workflow Graphs & Agent Frameworks",
        "stage4_short": "Arrange the workflow",
        "stage7_title": "C4 — Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable",
        "stage7_short": "Go live",
    },
    "zh-Hans": {
        "suffix": ".zh-Hans",
        "track_a": "### 路线 A",
        "track_b": "### 路线 B",
        "track_c": "### 路线 C",
        "shared_bc": "### B、C 共用",
        "optional_heading": "### 选修：",
        "web_pages": "操作网页",
        "optional": ("建议", "选修"),
        "stage5_skip": "第一次走路线 B 可以先不看",
        "readme_example_label": "可运行示例入口",
        "readme_forbidden": ("illustrative", "1-5", "想 USE", "想 BUILD", "5.5-5.7", "5.5–5.7"),
        "live_model_options": "本地或云端模型",
        "walkthrough_next": (
            "../stages/07.5-advanced-agentic-concepts.zh-Hans.md",
            "../stages/08-agent-interfaces.zh-Hans.md",
            "../README.zh-Hans.md",
        ),
        "walkthrough_stale": ("300 行", "for-researcher branch", "个人助理 branch"),
        "legacy_a2_anchor": "-进入-a3-前的自我检查",
        "legacy_stage5_anchor": "-进入-stage-6-前的自我检查",
        "legacy_roadmap_anchors": (
            "近期想补的缺口",
            "进行中--随时可贡献",
            "-动手练习覆盖补齐",
            "-audience-branch-深化",
            "-stage-2--stage-3-2026-freshness-小修",
            "基础建设maintainer-进行中",
            "想法箱待讨论还没承诺",
        ),
        "foundation_route": "`Stage 0 → 1 → 2 → 3`",
        "track_a_route": "`A1 → A2 → A3 → A4`",
        "track_b_route": "`B1 → B2 → B3 → B4 → B、C 共用 → B5`",
        "track_c_route": "`C1 → C2 → C3 → B、C 共用 → C4`",
        "advanced_optional": "进阶设计选修",
        "roadmap_stale": (
            "2026-05 snapshot",
            "Stage 2 / Stage 3 2026 freshness 小修",
            "GitHub Pages,评估中",
            "首页学习地图之后再重画",
        ),
        "foundation3_title": "Stage 3 — 工具、连接、技能与记忆",
        "stage3_title": "C1 — 工具使用与第一个 Agent Loop",
        "stage3_topic": "工具使用与第一个 Agent Loop",
        "stage3_short": "工具与循环",
        "stage4_title": "C3 — 排流程：Workflow Graph 与 Agent 框架",
        "stage4_topic": "Workflow Graph 与 Agent 框架",
        "stage4_short": "排流程",
        "stage7_title": "C4 — Agent 上线工程：可测、可看、可停、可恢复",
        "stage7_short": "上线",
    },
}


TRACK_A_ANCHORS = ("reminder-practice", "agent-permissions", "make-a-skill", "build-a-workflow")
TRACK_B_PAGES = (
    "tracks/cli/A1-cli-intro",
    "tracks/cli/A2-cli-workflow",
    "stages/05-claude-code-ecosystem",
    "tracks/cli/code-and-test",
    "stages/harness-and-loop",
    "tracks/cli/A3-cli-production",
)
TRACK_C_PAGES = (
    "stages/03-tool-use-and-hello-agent",
    "stages/06-memory-rag",
    "stages/04-agent-frameworks",
    "stages/harness-and-loop",
    "stages/07-multi-agent-production",
)
OPTIONAL_PAGES = ("stages/08-agent-interfaces", "stages/07.5-advanced-agentic-concepts")


def locale_path(stem: str, suffix: str) -> Path:
    return ROOT / f"{stem}{suffix}.md"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def plain_titles(text: str) -> str:
    """Drop the small picture in front of a title, so a check can look for its words."""
    return re.sub(r'^(#{2,3} )<img class="course-symbol"[^>]*> ', r"\1", text, flags=re.MULTILINE)


def between(text: str, start: str, end: str) -> str:
    start_at = text.index(start)
    end_at = text.index(end, start_at + len(start))
    return text[start_at:end_at]


def assert_in_order(text: str, needles: tuple[str, ...]) -> None:
    positions = [text.index(needle) for needle in needles]
    assert positions == sorted(positions), dict(zip(needles, positions, strict=True))


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_readme_uses_one_track_a_order(locale: str, config: dict[str, object]) -> None:
    suffix = str(config["suffix"])
    text = plain_titles(read(locale_path("README", suffix)))
    track_a = between(text, str(config["track_a"]), str(config["track_b"]))
    assert_in_order(
        track_a,
        tuple(f"branches/for-everyday-users{suffix}.md#{anchor}" for anchor in TRACK_A_ANCHORS),
    )
    # Phone and browser readers must not be sent to the terminal lessons.
    assert "tracks/cli/" not in track_a


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_readme_keeps_shared_foundation_and_track_order(
    locale: str, config: dict[str, object]
) -> None:
    text = plain_titles(read(locale_path("README", str(config["suffix"]))))
    # Quick links can lead straight to a task. The formal map still starts at 0.
    # The retired map put A3 before Stage 5 and omitted Stage 7.5.
    assert "resources/diagrams/learning-map" not in text
    assert f'resources/diagrams/banner{config["suffix"]}.svg' in text
    heading = re.search(r"^### [^\n]*0–3$", text, re.MULTILINE)
    assert heading
    foundation = between(text, heading.group(), str(config["track_a"]))
    assert_in_order(
        foundation,
        (
            "stages/00-foundations",
            "stages/01-llm-basics",
            "stages/02-prompt-engineering",
            "stages/tools-and-skills",
        ),
    )
    # The text above each table can link ahead, so read the order from the table.
    track_b = between(text, str(config["track_b"]), str(config["track_c"])).split("<table", 1)[1]
    track_c = between(text, str(config["track_c"]), str(config["shared_bc"])).split("<table", 1)[1]
    assert_in_order(track_b, TRACK_B_PAGES)
    assert_in_order(track_c, TRACK_C_PAGES)
    optional = between(text, str(config["optional_heading"]), "CAPSTONE")
    for page in OPTIONAL_PAGES:
        assert page in optional, (locale, page)
        assert page not in track_b and page not in track_c, (locale, page)


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_progress_matches_route_and_marks_stage8_recommended(
    locale: str, config: dict[str, object]
) -> None:
    suffix = str(config["suffix"])
    text = read(locale_path("PROGRESS", suffix))
    section = {key: str(config[key]).removeprefix("#") for key in ("track_a", "track_b", "track_c")}
    track_a = between(text, section["track_a"], "\n## ")
    track_b = between(text, section["track_b"], section["track_c"])
    track_c = between(text, section["track_c"], "\n## ")
    assert_in_order(
        track_a,
        tuple(f"branches/for-everyday-users{suffix}.md#{anchor}" for anchor in TRACK_A_ANCHORS),
    )
    assert_in_order(track_b, (*TRACK_B_PAGES, "stages/08-agent-interfaces"))
    assert_in_order(track_c, (*TRACK_C_PAGES, *reversed(OPTIONAL_PAGES)))
    stage8_line = next(line for line in track_b.splitlines() if "08-agent-interfaces" in line)
    for marker in config["optional"]:
        assert marker in stage8_line, (locale, marker, stage8_line)
    for page in OPTIONAL_PAGES:
        line = next(line for line in track_c.splitlines() if page in line)
        assert config["optional"][1] in line, (locale, page)


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_a2_sends_reader_to_stage5_not_directly_to_a3(
    locale: str, config: dict[str, object]
) -> None:
    suffix = str(config["suffix"])
    text = read(locale_path("tracks/cli/A2-cli-workflow", suffix))
    header = text.split("\n## ", 1)[0]
    self_check = text[text.index("## ✅") :]
    target = "../../stages/05-claude-code-ecosystem"
    assert f"](A1-cli-intro{suffix}.md)" in header
    assert target in header
    assert target in self_check
    assert "A3-cli-production" not in header


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_tracks_b_and_c_meet_on_the_shared_page_then_split(
    locale: str, config: dict[str, object]
) -> None:
    suffix = str(config["suffix"])

    def header(stem: str) -> str:
        return read(locale_path(f"stages/{stem}", suffix)).split("\n## ", 1)[0]

    def self_check(stem: str) -> str:
        text = read(locale_path(f"stages/{stem}", suffix))
        section = text[text.index("## ✅") :].split('<a id="reference"></a>', 1)[0]
        return re.sub(r"<details\b[^>]*>.*?</details>", "", section, flags=re.S)

    b4 = read(locale_path("stages/05-claude-code-ecosystem", suffix))
    entry = b4[b4.index("## 🚪") : b4.index("<details", b4.index("## 🚪"))]
    assert f"](../tracks/cli/A2-cli-workflow{suffix}.md)" in entry

    next_stops = {
        "05-claude-code-ecosystem": ("../tracks/cli/code-and-test",),
        "03-tool-use-and-hello-agent": ("06-memory-rag",),
        "06-memory-rag": ("04-agent-frameworks",),
        "04-agent-frameworks": ("harness-and-loop",),
        "harness-and-loop": ("review-and-trim",),
        "review-and-trim": ("../tracks/cli/A3-cli-production", "07-multi-agent-production"),
    }
    for stem, targets in next_stops.items():
        for target in targets:
            assert f"]({target}{suffix}.md)" in header(stem), (locale, stem, target)
            assert f"]({target}{suffix}.md)" in self_check(stem), (locale, stem, target)


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_a3_requires_the_shared_page_and_offers_stage8_next(
    locale: str, config: dict[str, object]
) -> None:
    text = read(locale_path("tracks/cli/A3-cli-production", str(config["suffix"])))
    entry = between(text, "## 🚪", "\n## ")
    self_check = text[text.index("## ✅") :]
    assert "../../stages/harness-and-loop" in entry
    stage8_line = next(
        line for line in self_check.splitlines() if "../../stages/08-agent-interfaces" in line
    )
    assert config["optional"][1] in stage8_line, (locale, stage8_line)


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_capstone_entry_lists_each_track_and_keeps_stage8_optional(
    locale: str, config: dict[str, object]
) -> None:
    suffix = str(config["suffix"])
    text = read(locale_path("CAPSTONE", suffix))
    assistant = between(text, '<a id="track-a-project"></a>', '<a id="track-b-project"></a>')
    entry = assistant.split("\n### ", 1)[0]
    assert f"branches/for-everyday-users{suffix}.md#reminder-practice" in entry
    assert "A1–A4" in entry
    assert "Stage 0–3" in entry or "Stages 0–3" in entry
    assert "B1–B5" in entry and f"(stages/harness-and-loop{suffix}.md)" in entry
    web_pages = [
        sentence for sentence in re.split(r"[。.]\s*", entry) if str(config["web_pages"]) in sentence
    ]
    assert any(config["optional"][1] in sentence for sentence in web_pages), locale
    # Track C needs the shared page too, not only C1–C4.
    start = next(line for line in text.splitlines() if "C1–C4" in line)
    assert str(config["shared_bc"]).removeprefix("### ") in start, (locale, start)


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_the_look_up_page_of_b3_says_it_can_be_skipped(
    locale: str, config: dict[str, object]
) -> None:
    core = read(locale_path("stages/05-claude-code-ecosystem", str(config["suffix"])))
    reference = read(locale_path("resources/coding-agent-reference", str(config["suffix"])))
    assert "## 🛠" in core and "## ✅" in core
    assert "### 5." not in core
    assert str(config["stage5_skip"]) in reference.split("### 5.", 1)[0]
    assert_in_order(reference, tuple(f"\n### 5.{number} — " for number in range(1, 9)))


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_readme_uses_plain_runnable_example_copy(
    locale: str, config: dict[str, object]
) -> None:
    text = read(locale_path("README", str(config["suffix"])))

    examples = locale_path("examples/README", str(config["suffix"]))
    href = examples.relative_to(ROOT).as_posix()
    assert f'<a href="{href}">{config["readme_example_label"]}</a>' in text
    assert str(config["live_model_options"]) in read(examples)
    for stale in config["readme_forbidden"]:
        assert str(stale).casefold() not in text.casefold(), (locale, stale)


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_roadmap_states_the_exact_canonical_routes(
    locale: str, config: dict[str, object]
) -> None:
    suffix = str(config["suffix"])
    text = read(locale_path("ROADMAP", suffix))
    progress = read(locale_path("PROGRESS", suffix))
    for route in ("foundation_route", "track_b_route", "track_c_route"):
        assert str(config[route]) in text, (locale, route)
        assert str(config[route]) in progress, (locale, route)
    assert str(config["track_a_route"]) in progress
    for page in (text, progress):
        route_line = next(line for line in page.splitlines() if str(config["track_c_route"]) in line)
        assert str(config["advanced_optional"]) in route_line
    if locale == "zh-TW":
        design = read(ROOT / "stages/DESIGN.md")
        for route in ("foundation_route", "track_a_route", "track_b_route", "track_c_route"):
            assert str(config[route]) in design, route
    reminder = f"(branches/for-everyday-users{suffix}.md#reminder-practice)"
    app_check = f"(CAPSTONE{suffix}.md#track-a-project)"
    tool_check = f"(CAPSTONE{suffix}.md#track-b-project)"
    # Everyone starts with the shared stages, then each track leads to its own project.
    assert text.index(str(config["foundation_route"])) < text.index(reminder) < text.index(app_check)
    assert text.index(app_check) < text.index(tool_check)
    assert str(config["track_a_route"]) in text


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_developer_branch_points_to_the_canonical_tracks(
    locale: str, config: dict[str, object]
) -> None:
    suffix = str(config["suffix"])
    text = read(locale_path("branches/for-developer", suffix))
    routes = between(text, '<a id="choose-your-route"></a>', "\n## ")
    rows = [line for line in routes.splitlines() if line.startswith("| ") and "](" in line]
    expected = (
        ("track_b", ("../tracks/cli/A1-cli-intro",)),
        ("track_b", ("../tracks/cli/A2-cli-workflow", "../stages/harness-and-loop")),
        ("track_c", ("../stages/03-tool-use-and-hello-agent",)),
        ("track_a", ("./for-everyday-users",)),
    )
    assert len(rows) == len(expected)
    for row, (track, pages) in zip(rows, expected, strict=True):
        assert f'**{str(config[track]).removeprefix("### ")}**' in row, (locale, row)
        assert_in_order(row, tuple(f"]({page}{suffix}.md" for page in pages))
    # New readers get the shared stages. Daily users can go straight to the check.
    after = routes.split(rows[-1], 1)[1]
    assert_in_order(
        after,
        (
            f"](../README{suffix}.md#",
            f"](../stages/harness-and-loop{suffix}.md#harness)",
            f"](../tracks/cli/A3-cli-production{suffix}.md)",
        ),
    )


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_roadmap_drops_completed_or_stale_gap_claims(
    locale: str, config: dict[str, object]
) -> None:
    text = read(locale_path("ROADMAP", str(config["suffix"])))
    for stale in config["roadmap_stale"]:
        assert stale not in text, (locale, stale)


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_walkthrough_returns_to_stage75_stage8_and_role_paths(
    locale: str, config: dict[str, object]
) -> None:
    text = read(
        locale_path("walkthroughs/build-first-agent-in-7-steps", str(config["suffix"]))
    )

    for target in config["walkthrough_next"]:
        assert str(target) in text, (locale, target)
    for target in (
        "../branches/for-researcher",
        "../branches/for-knowledge-worker",
        "../branches/for-everyday-users",
    ):
        assert target in text, (locale, target)
    for stale in config["walkthrough_stale"]:
        assert str(stale) not in text, (locale, stale)
    assert not re.search(r"~\d+\s*(?:行|lines)", text), locale


def test_stage_design_matches_current_stage0_and_stage5_shapes() -> None:
    text = read(ROOT / "stages/DESIGN.md")

    assert "認識 AI 代理人" in text
    assert "resources/first-python.md" in text and "resources/github-guide.md" in text
    for page in ("tools-and-skills", "code-and-test", "harness-and-loop", "review-and-trim"):
        assert page in text, page
    # The five notice exercises became three on connecting a tool.
    assert "五題累加練習、5.1–5.8" not in text and "5.1–5.8" in text
    assert "4 個 動手練習 self-test" not in text
    assert "4 個 sub-stage" not in text


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_renamed_route_headings_keep_legacy_deep_links(
    locale: str, config: dict[str, object]
) -> None:
    suffix = str(config["suffix"])
    a2 = read(locale_path("tracks/cli/A2-cli-workflow", suffix))
    stage5 = read(locale_path("stages/05-claude-code-ecosystem", suffix))
    roadmap = read(locale_path("ROADMAP", suffix))

    assert f'<a id="{config["legacy_a2_anchor"]}"></a>' in a2
    assert f'<a id="{config["legacy_stage5_anchor"]}"></a>' in stage5
    for anchor in config["legacy_roadmap_anchors"]:
        assert f'<a id="{anchor}"></a>' in roadmap


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_stage3_stage4_titles_match_across_reader_entry_points(
    locale: str, config: dict[str, object]
) -> None:
    suffix = str(config["suffix"])
    foundation3_title = str(config["foundation3_title"])
    stage3_title = str(config["stage3_title"])
    stage3_topic = str(config["stage3_topic"])
    stage4_title = str(config["stage4_title"])
    stage4_topic = str(config["stage4_topic"])

    readme = read(locale_path("README", suffix))
    index = read(locale_path("index", suffix))
    progress = read(locale_path("PROGRESS", suffix))
    stage2 = read(locale_path("stages/02-prompt-engineering", suffix))
    examples_index = read(locale_path("examples/README", suffix))

    for stem, title in (
        ("tools-and-skills", foundation3_title),
        ("03-tool-use-and-hello-agent", stage3_title),
        ("04-agent-frameworks", stage4_title),
    ):
        assert read(locale_path(f"stages/{stem}", suffix)).startswith(f"# {title}"), stem
        assert f"**{title}**" in progress
    foundation3_topic = foundation3_title.removeprefix("Stage 3 — ")
    stations = _rendered_link_titles(readme)
    assert f"3 {foundation3_topic}" in stations
    assert any(foundation3_topic in title for title in _rendered_link_titles(index))
    assert f"C1 {config['stage3_short']}" in stations
    assert f"C3 {config['stage4_short']}" in stations
    # The home page uses the same short station names as the README.
    assert any(str(config["stage3_short"]) in title for title in _rendered_link_titles(index))
    assert any(str(config["stage4_short"]) in title for title in _rendered_link_titles(index))
    assert f"[{foundation3_title}](tools-and-skills{suffix}.md)" in stage2
    assert stage3_topic in examples_index
    assert stage4_topic in examples_index


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_all_stage3_companion_pages_use_the_current_localized_title(
    locale: str, config: dict[str, object]
) -> None:
    suffix = str(config["suffix"])
    stage3_title = str(config["stage3_title"])
    label = f"[{stage3_title}]"

    examples = sorted((ROOT / "examples/stage-3").glob(f"*/README{suffix}.md"))
    assert len(examples) == 6, (locale, examples)
    for page in examples:
        assert label in read(page), (locale, page)

    tutor = ROOT / f"examples/stage-5/tool-calling-tutor/README{suffix}.md"
    cheatsheet = locale_path("resources/schema-design-cheatsheet", suffix)
    assert label in read(tutor)
    assert read(cheatsheet).count(label) == 2


@pytest.mark.parametrize("suffix", ["", ".zh-Hans", ".en"])
def test_strict_weather_example_allows_a_null_unit(suffix: str) -> None:
    page = read(ROOT / f"resources/schema-design-cheatsheet{suffix}.md")
    # A required weather unit can be null only if both constraints allow it.
    units = [json.loads(part) for part in re.findall(r"`(\{[^\n`]+\})`", page)
             if '"enum"' in part and '"celsius"' in part]
    assert len(units) == 1
    unit = units[0]
    assert set(unit["type"]) == {"string", "null"}
    assert set(unit["enum"]) == {"celsius", "fahrenheit", None}


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_stage7_umbrella_title_matches_all_direct_reader_routes(
    locale: str, config: dict[str, object]
) -> None:
    suffix = str(config["suffix"])
    stage7_title = str(config["stage7_title"])
    stage7_short = str(config["stage7_short"])
    umbrella = "Agent Production Engineering"

    stage7 = read(locale_path("stages/07-multi-agent-production", suffix))
    readme = read(locale_path("README", suffix))
    index = read(locale_path("index", suffix))
    progress = read(locale_path("PROGRESS", suffix))
    shared = read(locale_path("stages/review-and-trim", suffix))
    examples_index = read(locale_path("examples/README", suffix))

    assert stage7.startswith(f"# {stage7_title}\n")
    assert f"C4 {stage7_short}" in _rendered_link_titles(readme)
    assert any(stage7_short in title for title in _rendered_link_titles(index))
    assert f"**{stage7_title}**" in progress
    assert f"[C4 {stage7_short}](07-multi-agent-production{suffix}.md)" in shared
    assert umbrella in examples_index

    examples = sorted((ROOT / "examples/stage-7").glob(f"*/README{suffix}.md"))
    assert len(examples) == 6, (locale, examples)
    for page in examples:
        assert f"[{stage7_title}]" in read(page), (locale, page)

    mkdocs = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    if locale == "zh-TW":
        assert f"- {stage7_title}: stages/07-multi-agent-production.md" in mkdocs
        assert f"[{stage7_title}](stages/07-multi-agent-production.md)" in (
            ROOT / "scripts/build-mdbook.sh"
        ).read_text(encoding="utf-8")
    else:
        # Load labels without evaluating MkDocs' Python-specific tags.
        plugins = yaml.load(mkdocs, Loader=yaml.BaseLoader)["plugins"]
        languages = next(p["i18n"]["languages"] for p in plugins if "i18n" in p)
        labels = next(lang["nav_translations"] for lang in languages if lang["locale"] == locale)
        for key in ("foundation3_title", "stage3_title", "stage7_title"):
            assert labels[LOCALES["zh-TW"][key]] == str(config[key]), (locale, key)


def test_secondary_stage4_route_surfaces_put_the_graph_before_the_framework() -> None:
    expected_en = "C3 (Workflow Graphs & Agent Frameworks)"
    for path in (
        ROOT / ".github/outreach/_send-day-packages.md",
        ROOT / ".github/outreach/langchain-ai.md",
    ):
        assert expected_en in read(path), path

    assert "C3（Workflow Graph／Agent Framework）" in read(
        ROOT / "docs/HOW_TO_USE.md"
    )
    assert "C3 — Workflow Graphs & Agent Frameworks" in read(
        ROOT / ".github/ISSUE_TEMPLATE/project-suggestion.md"
    )


@pytest.mark.parametrize("locale,config", LOCALES.items())
def test_readme_explains_learning_order_separately_from_control_scope(
    locale: str, config: dict[str, object]
) -> None:
    text = read(locale_path("README", str(config["suffix"])))
    # Keep one worked example separate from the visible course tables.
    block = next(
        part for part in re.findall(r"<details[^>]*>(.*?)</details>", text, re.DOTALL)
        if "**Context Engineering**" in part
    )
    route = block.split("</summary>", 1)[1]
    shared = str(config["shared_bc"]).removeprefix("### ")
    suffix = str(config["suffix"])
    advanced = {"zh-TW": "進階設計", "zh-Hans": "进阶设计", "en": "Advanced design"}[locale]
    expected = (
        ("Stage 2", f"stages/02-prompt-engineering{suffix}.md"),
        ("C1", f"stages/03-tool-use-and-hello-agent{suffix}.md"),
        ("C2", f"stages/06-memory-rag{suffix}.md"),
        ("C3", f"stages/04-agent-frameworks{suffix}.md"),
        (shared, f"stages/harness-and-loop{suffix}.md#harness"),
        ("C4", f"stages/07-multi-agent-production{suffix}.md"),
        (advanced, f"stages/07.5-advanced-agentic-concepts{suffix}.md"),
    )
    assert tuple(re.findall(r"^- \[([^\]]+)\]\(([^)]+)\) · ", route, re.MULTILINE)) == expected
    assert "**Agent Loop**" in route
    assert "**Workflow Graph**" in route
    assert "**Context Engineering**" in route
    assert all(term in route for term in ("Prompt", "Context", "Harness", "Loop", "Graph"))
    assert any(marker in route for marker in ("不是五層", "not as layers", "不是五层"))


def test_legacy_stage_titles_are_absent_repo_wide() -> None:
    stale = (
        "Tool Use & Hello Agent",
        "Tool Use & Agent Intro",
        "Tool Use & Agent intro",
        "Tool Use and Agent Basics",
        "Tool Use & Agent 入門",
        "Tool Use & Agent 入门",
        "Tool Use 與 Agent 入門",
        "Tool Use 与 Agent 入门",
        "Stage 3 — 工具呼叫__",
        "Stage 3 — 工具调用__",
        "Stage 4 (Agent Frameworks)",
        "**4** Agent 框架 |",
        "Stage 7 — Loop／Graph Engineering：多 Agent 與穩定運作",
        "Stage 7 — Loop & Graph Engineering: Multi-Agent Production",
        "Stage 7 — Loop／Graph Engineering：多 Agent 与稳定运行",
        "Stage 7 — Agent Production Engineering：Harness、Loop 與 Graph",
        "Stage 7 — Agent Production Engineering: Harness, Loops, and Graphs",
        "Stage 7 — Agent Production Engineering：Harness、Loop 与 Graph",
        "Stage 7 — Multi-Agent · 進階應用",
        "Stage 7 — Multi-Agent · Advanced Applications",
        "Stage 7 — Multi-Agent · 进阶应用",
        "Stage 7 — Multi-Agent 與 Production",
        "Stage 7 — Multi-Agent & Production",
        "Stage 7 — Multi-Agent 与 Production",
        # Tracks renamed these chapters C1, C3 and C4. Stage 3 is now a shared page.
        "Stage 3 — 工具使用與第一個 Agent Loop",
        "Stage 3 — Tool Use & Your First Agent Loop",
        "Stage 3 — 工具使用与第一个 Agent Loop",
        "Stage 4 — Workflow Graph 與 Agent 框架",
        "Stage 4 — Workflow Graphs & Agent Frameworks",
        "Stage 4 — Workflow Graph 与 Agent 框架",
        "Stage 7 — Agent 上線工程",
        "Stage 7 — Agent Production Engineering",
        "Stage 7 — Agent 上线工程",
    )
    excluded = {ROOT / "CHANGELOG.md"}
    excluded_root = ROOT / "docs/plans"
    generated_or_private = {ROOT / ".ai", ROOT / ".git", ROOT / "_build"}
    offenders: list[tuple[Path, str]] = []

    for page in ROOT.rglob("*.md"):
        if (
            page in excluded
            or excluded_root in page.parents
            or any(root in page.parents for root in generated_or_private)
        ):
            continue
        text = read(page)
        for phrase in stale:
            if phrase in text:
                offenders.append((page.relative_to(ROOT), phrase))

    assert not offenders, offenders


ENTRY_ROUTE = {
    "zh-TW": {
        "suffix": "",
        "time": "**要花多久？**",
        "estimate": "**路線 A 約 2 週、B 約 8–10 週、C 約 16–22 週**",
        "heading": "## 各章會做什麼？",
        "shared": "B、C 共用",
        "optional": "選修",
        "banner": "banner.png",
    },
    "en": {
        "suffix": ".en",
        "time": "**How long?**",
        "estimate": "**Track A takes about 2 weeks, B 8–10 and C 16–22**",
        "heading": "## What will you do in each chapter?",
        "shared": "Shared by B and C",
        "optional": "Optional",
        "banner": "banner.en.png",
    },
    "zh-Hans": {
        "suffix": ".zh-Hans",
        "time": "**要花多久？**",
        "estimate": "**路线 A 约 2 周、B 约 8–10 周、C 约 16–22 周**",
        "heading": "## 各章会做什么？",
        "shared": "B、C 共用",
        "optional": "选修",
        "banner": "banner.zh-Hans.png",
    },
}


@pytest.mark.parametrize("locale,config", ENTRY_ROUTE.items())
def test_readme_names_all_learning_stops_and_gives_one_time_estimate(
    locale: str, config: dict[str, str]
) -> None:
    text = read(locale_path("README", config["suffix"]))
    course_map = text[: text.index("CAPSTONE")]
    for page in (
        "stages/00-foundations",
        "stages/01-llm-basics",
        "stages/02-prompt-engineering",
        "stages/tools-and-skills",
        *TRACK_B_PAGES,
        *TRACK_C_PAGES,
        *OPTIONAL_PAGES,
    ):
        assert f'{page}{config["suffix"]}.md' in course_map, (locale, page)

    # One visible line covers all three tracks. Tables and details stay free of weeks.
    lines = [line for line in text.splitlines() if config["time"] in line]
    assert len(lines) == 1, (locale, lines)
    assert config["estimate"] in lines[0] and "5–8" in lines[0]
    assert config["time"] not in "".join(re.findall(r"<details.*?</details>", text, re.S))
    others = text.replace(lines[0], "")
    for weeks in ("8–10", "16–22", "8-10", "16-22", "5-7", "5–7"):
        assert weeks not in others, (locale, weeks)
    assert "2024-2026" not in text and "2024–2026" not in text
    assert "~300" not in text
    assert "mv starter.py" not in text and "starter_" + "reference.py" not in text
    assert "### 🤖" not in text
    for term in (
        "Zero-Shot",
        "One-Shot",
        "Few-Shot",
        "CoT",
        "Workflow Graph",
        "MCP",
        "RAG",
        "Human-in-the-loop",
    ):
        assert term.casefold() in text.casefold(), (locale, term)


def test_active_public_and_export_surfaces_drop_the_old_stage_count_shorthand() -> None:
    paths = [
        ROOT / "README.md",
        ROOT / "README.en.md",
        ROOT / "README.zh-Hans.md",
        ROOT / "mkdocs.yml",
        ROOT / "scripts/build-pdf.sh",
        *sorted((ROOT / ".github/outreach").glob("*.md")),
    ]
    stale = re.compile(
        r"\b8[- ]stages?\b|"
        r"8\s*(?:(?:個|个)\s*(?:階段|阶段)|(?:階段|阶段))"
    )
    offenders = [path.relative_to(ROOT) for path in paths if stale.search(read(path))]
    assert not offenders, offenders


EXERCISE_CALLOUT_DIRS = (
    "stage-1/04-cross-provider",
    "stage-1/05-error-handling",
    "stage-2/01-prompt-eval-loop",
    "stage-3/02-multi-tool-selection",
    "stage-3/03-react-from-scratch",
    "stage-3/04-multi-step-reasoning",
    "stage-3/05-error-handling",
    "stage-3/06-schema-design",
    "stage-4/01-same-agent-two-frameworks",
    "stage-4/02-multi-agent-roles",
    "stage-4/03-graph-workflow",
    "stage-4/04-codeact-vs-json-tool",
    "stage-4/05-typed-agent",
)


@pytest.mark.parametrize(
    "suffix,required",
    (
        ("", ("先執行", "只改一個", "重新執行", "不需要改名", "不需要整份")),
        (
            ".en",
            (
                "First run",
                "change exactly one",
                "run the existing test",
                "do not need to rename",
                "rewrite the whole solution",
            ),
        ),
        (".zh-Hans", ("先运行", "只改一个", "重新运行", "不需要重命名", "不需要重写整份")),
    ),
)
def test_exercise_callouts_teach_run_change_one_thing_and_retest(
    suffix: str, required: tuple[str, ...]
) -> None:
    pages = [ROOT / "examples" / folder / f"README{suffix}.md" for folder in EXERCISE_CALLOUT_DIRS]
    assert len(pages) == 13
    forbidden = (
        "mv starter.py",
        "starter_" + "reference.py",
        "starter_template.py",
        "write your own `starter.py` from scratch",
        "自己重寫一份",
        "自己重写一份",
    )
    for page in pages:
        text = read(page)
        callout = next(line for line in text.splitlines() if line.startswith("> 🎓"))
        assert f"docs/HOW_TO_USE{suffix}.md" in callout, page
        for marker in required:
            assert marker in callout, (page, marker)
        for marker in forbidden:
            assert marker not in callout, (page, marker)

    testing_plan = read(ROOT / "docs/TESTING_PLAN.md")
    active_v2 = between(testing_plan, "## v2 path (deferred)", "## Historical:")
    for marker in forbidden:
        assert marker not in active_v2, marker
        assert marker not in testing_plan, marker


def test_exercises_activate_the_shared_environment_before_entering_their_folder() -> None:
    examples = ROOT / "examples"
    folders = [*examples.glob("stage-3/0[2-6]-*"), *examples.glob("stage-6/0[1-5]-*")]
    assert len(folders) == 10
    for folder in folders:
        enter = f"`cd {folder.relative_to(ROOT).as_posix()}`"
        for suffix in ("", ".zh-Hans", ".en"):
            text = read(folder / f"README{suffix}.md")
            activate = text.index(f"setup-guide{suffix}.md#stage-3")
            assert activate < text.index(enter), (folder.name, suffix)


@pytest.mark.parametrize("locale,config", ENTRY_ROUTE.items())
def test_landing_page_shows_every_stop_in_track_order(
    locale: str, config: dict[str, str]
) -> None:
    suffix = config["suffix"]
    text = plain_titles(read(locale_path("index", suffix)))
    assert config["heading"] in text
    route_cards = text[text.index(config["heading"]) :]
    cards = re.findall(
        r'<li><a href="([^"]+)"[^>]*class="aaz-route-link">\s*'
        r'<span class="aaz-glyph aaz-glyph--[a-z-]+" aria-hidden="true"></span>\s*'
        r'<span class="aaz-route-label">([^<]+)</span>',
        route_cards,
    )
    everyday = f"branches/for-everyday-users{suffix}.md#"
    track_a = [(everyday + anchor, f"A{number}") for number, anchor in enumerate(TRACK_A_ANCHORS, 1)]
    assert cards == [
        (f"{page}{suffix}.md", label)
        for page, label in (
            ("stages/00-foundations", "Stage 0"),
            ("stages/01-llm-basics", "Stage 1"),
            ("stages/02-prompt-engineering", "Stage 2"),
            ("stages/tools-and-skills", "Stage 3"),
        )
    ] + track_a + [
        (f"{page}{suffix}.md", label)
        for page, label in (
            ("tracks/cli/A1-cli-intro", "B1"),
            ("tracks/cli/A2-cli-workflow", "B2"),
            ("stages/05-claude-code-ecosystem", "B3"),
            ("tracks/cli/code-and-test", "B4"),
            ("stages/harness-and-loop", config["shared"]),
            ("stages/review-and-trim", config["shared"]),
            ("tracks/cli/A3-cli-production", "B5"),
            ("stages/03-tool-use-and-hello-agent", "C1"),
            ("stages/06-memory-rag", "C2"),
            ("stages/04-agent-frameworks", "C3"),
            ("stages/harness-and-loop", config["shared"]),
            ("stages/review-and-trim", config["shared"]),
            ("stages/07-multi-agent-production", "C4"),
            ("stages/07.5-advanced-agentic-concepts", config["optional"]),
            ("stages/08-agent-interfaces", config["optional"]),
        )
    ]
    # The map above the cards carries the full order of each track.
    lanes = {
        "a": (*(everyday + anchor for anchor in TRACK_A_ANCHORS), f"{OPTIONAL_PAGES[0]}{suffix}.md"),
        "b": tuple(f"{page}{suffix}.md" for page in (*TRACK_B_PAGES, OPTIONAL_PAGES[0])),
        "c": tuple(f"{page}{suffix}.md" for page in (*TRACK_C_PAGES, OPTIONAL_PAGES[0])),
    }
    for lane, expected in lanes.items():
        stops = between(text, f'aaz-map-lane-{lane}"', "</ol>")
        assert tuple(re.findall(r'<li><a href="([^"]+)"', stops)) == expected, (locale, lane)


def test_banner_trio_uses_one_wide_canvas_and_distinct_locale_assets() -> None:
    hashes: set[str] = set()
    for config in ENTRY_ROUTE.values():
        path = ROOT / "resources" / "diagrams" / config["banner"]
        data = path.read_bytes()
        assert data.startswith(b"\x89PNG\r\n\x1a\n"), path
        width, height = struct.unpack(">II", data[16:24])
        assert (width, height) == (1672, 1012), (path, width, height)
        assert len(data) < 2_000_000, (path, len(data))
        hashes.add(hashlib.sha256(data).hexdigest())

    assert len(hashes) == 3


def test_banner_regeneration_contract_avoids_mutable_metrics() -> None:
    prompt = read(ROOT / "resources" / "diagrams" / "locale-variant-prompts.md")
    section = prompt[prompt.index("## 2026-08-30：首頁學習路徑 Banner") :]
    for marker in (
        "1672×1012",
        "Stage 0–3",
        "A1 → A2 → A3 → A4",
        "B1 → B2 → B3 → B4 → B、C 共用 → B5",
        "C1 → C2 → C3 → B、C 共用 → C4",
    ):
        assert marker in section
    for forbidden in ("週數", "月份", "每週時數", "價格", "版本", "年份", "stars"):
        assert forbidden in section


@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
def test_every_how_to_use_jump_link_has_a_heading(suffix: str, tmp_path: Path) -> None:
    import importlib.util

    spec = importlib.util.spec_from_file_location("hooks", ROOT / "scripts/mkdocs_hooks.py")
    hooks = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(hooks)
    text = read(ROOT / f"docs/HOW_TO_USE{suffix}.md")
    old_title = {
        "": "怎麼用這份教材--每次只改一件事",
        ".zh-Hans": "怎么用这份教材--每次只改一件事",
        ".en": "how-to-use-this-curriculum--change-one-thing-at-a-time",
    }[suffix]
    assert text.count(f'<a id="{old_title}"></a>') == 1
    # Existing bookmarks must still reach the troubleshooting section.
    former_help = "if-you-get-stuck" if suffix == ".en" else "如果卡住"
    assert text.count(f'<a id="{former_help}"></a>') == 1
    # GitHub also generated a leading hyphen after the old course icon.
    assert text.count(f'<a id="-{former_help}"></a>') == 1
    slugs = [
        re.sub(r"[^\w -]", "", heading.lower()).strip().replace(" ", "-")
        for heading in re.findall(r"^## (.+)$", plain_titles(text), re.M)
    ]
    assert len(slugs) == 6
    # GitHub keeps the space after a leading image as a hyphen.
    # Keep the original text-only fragments on both illustrated pages.
    for page, count in ((text, 6), (read(ROOT / f"resources/study-plan{suffix}.md"), 5)):
        headings = re.findall(r'^## <img class="course-symbol" [^>]+> (.+)$', page, re.M)
        assert len(headings) == count
        for title in headings:
            fragment = re.sub(r"[^\w -]", "", title.lower()).strip().replace(" ", "-")
            assert page.count(f'<a id="{fragment}"></a>') == 1
    assert set(hooks._GUIDE_FRAGMENTS[suffix.lstrip(".") or "zh-TW"]) <= set(slugs)
    # A new reader can use both prompts before opening any code instructions.
    import markdown
    from mkdocs.config import load_config

    config = load_config(str(ROOT / "mkdocs.yml"), docs_dir=str(tmp_path))
    html = markdown.markdown(
        hooks.strip_github_language_switcher(text),
        extensions=config["markdown_extensions"],
        extension_configs=config["mdx_configs"],
    )
    locale = suffix.lstrip(".") or "zh-TW"
    guide = hooks._quick_guide(html, locale=locale, page_url="docs/HOW_TO_USE/")
    assert 'class="aaz-quick-guide"' in guide
    folded = hooks.fold_sections(guide, locale=locale)
    states = re.findall(r'<details class="aaz-fold aaz-fold--2"( open)?>', folded)
    assert states[:5] == [" open", " open", " open", " open", ""]


def test_how_to_use_teaches_run_change_one_thing_and_retest() -> None:
    text = plain_titles(read(ROOT / "docs" / "HOW_TO_USE.md"))
    assert_in_order(
        text,
        (
            "## 從哪裡開始？",
            "## 今晚吃什麼？",
            "## 讀到不懂的地方，怎麼問？",
            "## 怎麼知道自己學會了？",
            "## 路線 C 選讀",
            "### 先認識 `starter.py`",
            "### 改一行，看看結果有什麼不同",
            "### 可以改什麼？",
            "### 回頭看看助手做了什麼",
            "### 章節怎麼接",
            "## 看不懂回答，或是程式跑不起來？",
        ),
    )
    for required in ("直接執行", "只改一個", "再跑測試", "git diff", "不要貼 API key"):
        assert required in text
    # A new computer has no model yet, so the download comes before the live run.
    for suffix in ("", ".en", ".zh-Hans"):
        guide = read(ROOT / f"docs/HOW_TO_USE{suffix}.md")
        intro, code = guide.split("`starter.py`", 1)
        assert "Python" not in intro and "Ollama" not in intro
        assert intro.count("```text") == 2
        # GitHub shrinks the first column on phones. Put only the link in it.
        # A single unbreakable label leaves room for the two-character header.
        starts = re.findall(
            r'^\| \[<img class="course-symbol" src="../resources/ui/course/([a-z-]+)\.webp" '
            r'width="28" height="28" align="absmiddle" alt=""><br>([^\]]+)\]\([^)]+\) \| ',
            intro, re.M,
        )
        assert starts == [
            ("setup", "Stage&nbsp;0"), ("everyday-users", "A1"), ("terminal", "B1"), ("tools", "C1"),
        ]
        assert re.findall(r'^## <img class="course-symbol" src="[^"]+/([a-z-]+)\.webp"', guide, re.M) == [
            "branches", "everyday-users", "prompt", "check", "terminal", "key",
        ]
        assert_in_order(
            intro,
            (
                f"00-foundations{suffix}.md",
                f"for-everyday-users{suffix}.md#reminder-practice",
                f"A1-cli-intro{suffix}.md",
                f"03-tool-use-and-hello-agent{suffix}.md",
                f"tools-and-skills{suffix}.md#step-card",
                f"study-plan{suffix}.md",
                f"PROGRESS{suffix}.md",
            ),
        )
        assert_in_order(
            code,
            (
                "\ncd examples/stage-3/03-react-from-scratch\npip install -r requirements.txt\npython test.py\n```",
                "\nollama pull qwen2.5:3b\npython starter.py\n",
                "`test_calculator_basic`", "`2 + 3`", "`2 + 4`", "`5`",
            ),
        )
        assert code.count("`2 + 3`") == 2
        old_steps = {"": "六步學習循環", ".zh-Hans": "六步学习循环", ".en": "six-steps-to-learn"}
        assert f'<a id="{old_steps[suffix]}"></a>' in code
    for stale in (
        "mv starter.py",
        "starter_" + "reference.py",
        "學到 100%",
        "學到 60%",
        "自己重寫",
        "默寫一遍",
        "v2 規劃",
    ):
        assert stale not in text
    time = text[text.index('查看練習時間安排</summary>') :]
    assert "練習時間可以自己安排" in time
    assert not re.search(r"<details[^>]*\sopen(?:\s|>)", text)


@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
def test_optional_guides_explain_terms_before_their_figure_and_practice(suffix):
    import markdown
    from html.parser import HTMLParser

    class VisibleText(HTMLParser):
        def __init__(self):
            super().__init__()
            self.text = []
            self.bold = 0

        def handle_starttag(self, tag, attrs):
            if tag == "strong":
                self.bold += 1

        def handle_data(self, data):
            self.text.append(data)

    source = read(locale_path("resources/first-python", suffix))
    github = read(locale_path("resources/github-guide", suffix))
    core = source.index('<div class="reader-core-terms"')
    image = github.index("diagrams/github-change-flow")
    practice = source.index('id="first-local-exercise"')
    assert source.index("terminal.webp") < core < practice
    explanation = source[core:practice]
    assert "<details" not in explanation
    for term in ("Python", "Terminal", "CLI", "Shell", "API", "JSON", "YAML",
                 "API token", "GitHub", "Git", "Repository"):
        assert term in explanation, term
    # Readers who only want to run a program can skip the sharing vocabulary.
    share = github.index('<a id="share-changes">')
    assert github.index('id="find-a-project"') < share < image
    glossary = github[share:image]
    assert "<details" not in glossary
    assert glossary.count('<div class="reader-core-terms"') == 1
    terms = re.findall(r"<td><strong>([^<]+)</strong></td><td>(.*?)</td>", glossary)
    assert [re.split(r"[（(]", label)[0].strip() for label, _ in terms] == [
        "README", "License", "Issue", "Branch", "Commit", "Push", "Pull Request", "Merge"
    ]
    assert all(len(re.sub(r"<[^>]+>", "", definition)) >= 16 for _, definition in terms)
    assert "**History" in glossary and "**Diff" in glossary
    rendered = VisibleText()
    rendered.feed(markdown.markdown(explanation))
    rendered.feed(markdown.markdown(glossary.strip()))
    assert rendered.bold >= 21
    assert "**" not in "".join(rendered.text)


@pytest.mark.parametrize("suffix,city", [("", "東京"), (".en", "Tokyo"), (".zh-Hans", "东京")])
def test_trip_continues_across_the_shared_foundation(suffix: str, city: str) -> None:
    for stem in ("README", "index", "PROGRESS", "stages/00-foundations",
                 "stages/01-llm-basics", "stages/02-prompt-engineering"):
        text = read(locale_path(stem, suffix))
        # On the README each chapter's line opens from the track title.
        lesson = re.sub(r'<details(?! class="readme-fold")[^>]*>.*?</details>', "", text, flags=re.S)
        assert city in lesson, stem
    entry = read(locale_path("tracks/cli/A1-cli-intro", suffix)).split("## ", 1)[0]
    # One dinner with friends runs through B1 to B5. Earlier examples do not come back here.
    dinner, *earlier = {
        "": ("吃飯", "答應開會", "記帳", "買菜清單"),
        ".en": ("dinner", "about a meeting", "expense tracker", "shopping list"),
        ".zh-Hans": ("吃饭", "答应开会", "记账", "买菜清单"),
    }[suffix]
    # The old titles stay in hidden link targets, so that bookmarks still work.
    entry = re.sub(r'<a id="[^"]+"></a>', "", entry)
    assert dinner in entry and not any(example in entry for example in earlier)


@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
def test_beginner_routes_are_visible_without_opening_code_samples(suffix: str) -> None:
    def visible(stem: str) -> str:
        source = read(locale_path(f"stages/{stem}", suffix))
        return re.sub(r"<details\b[^>]*>.*?</details>", "", source, flags=re.S)

    start = visible("00-foundations").split("goal.webp", 1)[0]
    assert f"../branches/for-everyday-users{suffix}.md#reminder-practice" in start
    assert f"01-llm-basics{suffix}.md" in start

    basics = visible("01-llm-basics").split("## 🚪", 1)[0]
    assert f"02-prompt-engineering{suffix}.md" in basics
    assert f"../resources/study-plan{suffix}.md" in basics

    prompts = visible("02-prompt-engineering")
    assert 'href="#tokyo-practice" target="_self"' in prompts
    assert prompts.count('id="tokyo-practice"') == 1
    finish = prompts.rsplit("## ✅", 1)[1]
    assert f"](tools-and-skills{suffix}.md)" in finish

    # The last shared stage is where readers choose a track.
    choose = visible("tools-and-skills").rsplit("## ✅", 1)[1]
    for destination in (
        f"../branches/for-everyday-users{suffix}.md",
        f"../tracks/cli/A1-cli-intro{suffix}.md",
        f"03-tool-use-and-hello-agent{suffix}.md",
    ):
        assert f"]({destination})" in choose

    exercises = prompts.split("## 🛠", 1)[1].split("## 🎒", 1)[0].split("\n### ")[1:]
    assert len(exercises) == 3
    for exercise in exercises:
        assert all(amount in exercise for amount in ("`$0`", "`$0.05`"))
    assert "`$0.10`" in exercises[-1]


@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
def test_stage1_optional_checks_are_a_separate_list(suffix: str) -> None:
    section = read(locale_path("stages/01-llm-basics", suffix)).rsplit("\n## ", 1)[1]
    groups = [block for block in section.split("\n\n") if block.startswith("- [ ] ")]
    assert [len(group.splitlines()) for group in groups] == [4, 2]
    assert all(line.startswith("- [ ] ") for group in groups for line in group.splitlines())


@pytest.mark.parametrize("suffix", ["", ".zh-Hans"])
@pytest.mark.parametrize("stem", ["00-foundations", "01-llm-basics", "02-prompt-engineering"])
def test_intro_chapters_separate_bold_terms_from_following_words(stem: str, suffix: str) -> None:
    source = read(locale_path(f"stages/{stem}", suffix))
    # GitHub leaves ** visible when a closing parenthesis touches the next word.
    assert not re.search(r"）\*\*(?=\w)", source)


@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
@pytest.mark.parametrize(
    "role, first_link",
    [("developer", "Claude Code permissions"), ("researcher", "Gemini Notebook citation")],
)
def test_role_steps_render_as_lists(suffix: str, role: str, first_link: str) -> None:
    import markdown

    text = read(locale_path(f"branches/for-{role}", suffix))
    section = next(part for part in text.split("\n## ") if f"1. [{first_link}" in part)
    # A missing blank line can leave every item inside one paragraph on the site.
    rendered = markdown.markdown(section, extensions=["extra"])
    lists = re.findall(r"<ol>(.*?)</ol>", rendered, re.S)
    readings = next((block for block in lists if first_link in block), "")
    assert readings.count("<li>") == 6
    if role == "developer":
        goals = text.split("## 🎯", 1)[1].split("\n## ", 1)[0]
        assert markdown.markdown(goals, extensions=["extra"]).count("<li>") == 4
