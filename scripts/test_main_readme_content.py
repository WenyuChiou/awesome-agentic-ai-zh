"""Main README progressive-disclosure and trilingual route contracts."""

from __future__ import annotations

import re
from html import unescape
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "zh-TW": ROOT / "README.md",
    "en": ROOT / "README.en.md",
    "zh-Hans": ROOT / "README.zh-Hans.md",
}


def _section_icon(name: str) -> str:
    return f'## <img class="course-symbol" src="resources/ui/course/{name}.webp" width="28" height="28" alt="">'


HEADINGS = {
    "zh-TW": (
        _section_icon("goal") + " 這份地圖能幫你什麼？",
        _section_icon("launch") + " 我該從哪裡開始？",
        _section_icon("branches") + " 課程地圖",
        _section_icon("key") + " 讓 AI 陪你學習",
        _section_icon("reading") + " 常用學習資源",
    ),
    "en": (
        _section_icon("goal") + " What will you learn?",
        _section_icon("launch") + " Where should I start?",
        _section_icon("branches") + " Course map",
        _section_icon("key") + " Learn with an AI assistant",
        _section_icon("reading") + " Learning resources",
    ),
    "zh-Hans": (
        _section_icon("goal") + " 这份地图能帮你什么？",
        _section_icon("launch") + " 我该从哪里开始？",
        _section_icon("branches") + " 课程地图",
        _section_icon("key") + " 让 AI 陪你学习",
        _section_icon("reading") + " 常用学习资源",
    ),
}

LANDING_PAGES = {
    "zh-TW": ROOT / "index.md",
    "en": ROOT / "index.en.md",
    "zh-Hans": ROOT / "index.zh-Hans.md",
}

# Check what a new reader learns, without requiring a particular slogan.
README_INTRO = {
    "zh-TW": (("AI Agent", "白話", "練習"), ("開源專案", "免費課程")),
    "zh-Hans": (("AI Agent", "通俗", "练习"), ("开源项目", "免费课程")),
    "en": (("AI Agent", "plain language", "exercise"), ("open-source projects", "free course")),
}
PROJECT_FRAGMENTS = {
    "zh-TW": "-精選-projects",
    "zh-Hans": "-精选-projects",
    "en": "-curated-projects",
}
LANDING_AGENT_HEADINGS = {
    "zh-TW": "## 先懂一件事：AI Agent 是什麼？",
    "en": "## First: what is an AI Agent?",
    "zh-Hans": "## 先懂一件事：AI Agent 是什么？",
}
LANDING_AGENT_MARKERS = {
    "zh-TW": ("目標", "下一步", "工具", "結果", "繼續", "換個做法", "停下來問你", "權限", "博物館", "買票"),
    "zh-Hans": ("目标", "下一步", "工具", "结果", "继续", "换个做法", "停下来问你", "权限", "博物馆", "买票"),
    "en": ("goal", "next", "tools", "result", "keep going", "another approach", "stop and ask", "permission", "museum", "buy tickets"),
}

TRACK_A_LINKS = (
    "tracks/cli/A1-cli-intro",
    "tracks/cli/A2-cli-workflow",
    "stages/05-claude-code-ecosystem",
    "tracks/cli/A3-cli-production",
    "stages/08-agent-interfaces",
)
TRACK_B_LINKS = (
    "stages/03-tool-use-and-hello-agent",
    "stages/04-agent-frameworks",
    "stages/05-claude-code-ecosystem",
    "stages/06-memory-rag",
    "stages/07-multi-agent-production",
    "stages/07.5-advanced-agentic-concepts",
    "stages/08-agent-interfaces",
)
ROLE_LINKS = (
    "branches/for-researcher",
    "branches/for-developer",
    "branches/for-teacher",
    "branches/for-knowledge-worker",
    "branches/for-everyday-users",
)


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _without_details(text: str) -> str:
    return re.sub(r"<details\b[^>]*>.*?</details>", "", text, flags=re.DOTALL)


def _section(text: str, start: str, end: str) -> str:
    begin = text.index(start)
    return text[begin : text.index(end, begin + len(start))]


def _route_table_budget_text(table: str) -> str:
    """Exclude route layout markup while retaining every word and URL target."""
    columns = len(re.findall(r"<th\b", table))
    assert columns in (2, 3)
    rows = []
    for row in re.findall(r"<tr>(.*?)</tr>", table, flags=re.DOTALL):
        cells = re.findall(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", row, flags=re.DOTALL)
        assert len(cells) == columns, "Route accounting must retain every field"
        values = []
        for cell in cells:
            cell = re.sub(r'<a href="([^"]+)">(.*?)</a>', r'[\2](\1)', cell, flags=re.DOTALL)
            cell = re.sub(r'<strong>(.*?)</strong>', r'**\1**', cell, flags=re.DOTALL)
            cell = re.sub(r'<code>(.*?)</code>', r'`\1`', cell, flags=re.DOTALL)
            values.append(unescape(re.sub(r'<[^>]+>', '', cell)).strip())
        rows.append('| ' + ' | '.join(values) + ' |')
    assert rows
    return '\n'.join([rows[0], '|' + '---|' * columns, *rows[1:]])


def _normalized_internal_target(target: str) -> str:
    target = re.sub(r"\.(?:en|zh-Hans)(?=\.(?:md|png|svg)(?:#|$))", "", target)
    # The five translated exercise headings and personal-agent heading have
    # language-specific fragments. Exact destinations are checked above.
    if target.startswith("stages/04-agent-frameworks.md#") and target.split("#")[1] in PROJECT_FRAGMENTS.values():
        return "stages/04-agent-frameworks.md#projects"
    if target.startswith("examples/capstone/quotation-review/README.md#") and target.split("#")[1] in (
        "哪一封信值得提醒你", "哪封邮件值得提醒你", "which-update-deserves-your-attention",
    ):
        return "examples/capstone/quotation-review/README.md#scheduled-checks"
    if target.startswith("branches/for-"):
        target = target.partition("#")[0]
    return target.removeprefix("./")


def _rated_resource_links(text: str, heading: str) -> list[tuple[str, str]]:
    section = text[text.index(heading) :]
    next_heading = section.find("\n## ", len(heading))
    if next_heading != -1:
        section = section[:next_heading]
    rows = re.findall(
        r'<tr>.*?href="([^"]+)".*?<td align="center" valign="middle">(⭐{4,5})</td>.*?</tr>',
        section,
        flags=re.DOTALL,
    )
    return [(_normalized_internal_target(target), rating) for target, rating in rows]


def _assert_clean_navigation_header(text: str, locale: str) -> None:
    suffix = "" if locale == "zh-TW" else f".{locale}"
    hero = text.split('<div align="center" markdown="1">', 1)[1].split("</div>", 1)[0]
    banner = re.search(
        rf"^!\[[^\n]+\]\(resources/diagrams/banner{re.escape(suffix)}\.svg\)$",
        hero,
        flags=re.MULTILINE,
    )
    assert banner is not None
    assert not hero[:banner.start()].strip(), "The banner leads the README header"
    assert hero[banner.end():].lstrip().startswith("# awesome-agentic-ai-zh\n")
    for full_name in ("Command-Line Interface", "Model Context Protocol"):
        assert full_name not in hero, "Definitions belong at the learning destination"


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_navigation_header_starts_with_banner_and_keeps_definition_routes(
    locale: str, page: Path
) -> None:
    text = _text(page)
    _assert_clean_navigation_header(text, locale)
    suffix = "" if locale == "zh-TW" else f".{locale}"
    visible = _without_details(text)
    targets = re.findall(r'(?:href=|\]\()["\']?([^"\') >]+)', visible)
    for stem in ("tracks/cli/A1-cli-intro", "resources/glossary"):
        assert f"{stem}{suffix}.md" in targets


@pytest.mark.parametrize("locale,page", PAGES.items())
@pytest.mark.parametrize("position", ("before_banner", "after_banner", "after_title"))
@pytest.mark.parametrize("term,full_name", (
    ("CLI", "Command-Line Interface"),
    ("MCP", "Model Context Protocol"),
))
def test_navigation_header_rejects_restored_definition_paragraphs(
    locale: str, page: Path, position: str, term: str, full_name: str
) -> None:
    text = _text(page)
    if position == "before_banner":
        index = text.index('<div align="center" markdown="1">') + len('<div align="center" markdown="1">')
    elif position == "after_banner":
        index = text.index("# awesome-agentic-ai-zh")
    else:
        index = text.index("# awesome-agentic-ai-zh") + len("# awesome-agentic-ai-zh")
    mutated = text[:index] + f"\n\n**{term}** ({full_name}): definition.\n\n" + text[index:]
    with pytest.raises(AssertionError):
        _assert_clean_navigation_header(mutated, locale)


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_visible_mainline_keeps_reader_decisions_and_resources(locale: str, page: Path) -> None:
    text = _text(page)
    visible = _without_details(text)
    positions = [visible.index(heading) for heading in HEADINGS[locale]]
    assert positions == sorted(positions)
    start = _section(visible, HEADINGS[locale][1], HEADINGS[locale][2])
    rows = re.findall(r"<tr><td>(.*?)</tr>", start)
    assert len(rows) == 2
    # The app is a complete first task. The terminal is an optional path on A.
    assert "Track A" not in start and "Track B" not in start
    suffix = "" if locale == "zh-TW" else f".{locale}"
    foundation = f"stages/00-foundations{suffix}.md"
    assert f"]({foundation})" in start.split("<table", 1)[0]
    assert "Stage 0" in start and "Python" not in start
    assert "resources/setup-guide" in visible.split(HEADINGS[locale][4], 1)[1]
    steps = {
        "zh-TW": ("先看學習目標", "跟著範例做一次", "只改一個地方"),
        "zh-Hans": ("先看学习目标", "跟着示例做一次", "只改一个地方"),
        "en": ("Read the learning goal", "Try the example", "Change one thing"),
    }[locale]
    study = _section(visible, HEADINGS[locale][3], HEADINGS[locale][4])
    for intro in (study.split("```", 1)[0], _without_details(_text(LANDING_PAGES[locale]))):
        positions = [intro.index(step) for step in steps]
        assert positions == sorted(positions)
    course = _section(visible, HEADINGS[locale][2], HEADINGS[locale][3])
    app_track = _section(course, "### Track A", "### Track B")
    landing = _text(LANDING_PAGES[locale])
    tracks = re.findall(r'<a href="([^"]+)" class="aaz-map-track">', landing)
    assert tracks == [
        f"branches/for-everyday-users{suffix}.md#reminder-practice",
        f"stages/03-tool-use-and-hello-agent{suffix}.md",
    ]
    assert f"]({tracks[0]})" in app_track
    assert f"](tracks/cli/A1-cli-intro{suffix}.md)" in app_track
    assert f"](tracks/cli/A2-cli-workflow{suffix}.md#cli-5)" in app_track
    schedule_fragment = {
        "zh-TW": "哪一封信值得提醒你",
        "zh-Hans": "哪封邮件值得提醒你",
        "en": "which-update-deserves-your-attention",
    }[locale]
    schedule = f"](examples/capstone/quotation-review/README{suffix}.md#{schedule_fragment})"
    assert schedule in app_track and schedule in landing
    assert re.findall(r"^<strong>([AB]) · ", "\n".join(rows), re.M) == ["A", "B"]
    assert "app" in rows[0].lower() and '<a href="https://muse.ai/">Meta Muse</a>' in rows[0]
    workflow = {"zh-TW": "工作流程", "zh-Hans": "工作流程", "en": "workflow"}[locale]
    assert workflow in rows[1] and "Stage 3" in rows[1]
    legacy_track_a = (
        "track-a-get-work-done-with-a-cli-agent" if locale == "en"
        else "track-a使用-cli-agent-把工作做完"
    )
    assert f'<a id="{legacy_track_a}"></a>' in visible
    roles = re.findall(r'<a href="(branches/for-[^"]+#[^"]+)">', landing)
    table = _section(visible, "branch-decision-tree", HEADINGS[locale][3])
    assert len(roles) == 5
    assert re.findall(r'href="([^"]+)"', table) == roles
    assert re.findall(r'href="([^"]+)"', start) == [
        "https://muse.ai/", roles[-1], tracks[1], f"resources/first-python{suffix}.md#developer-tools",
    ]
    personal = f"branches/for-everyday-users{suffix}.md#agent-permissions"
    opening = landing.split('class="aaz-map-foundation"', 1)[0]
    site_map = _section(landing, 'class="aaz-start"', 'class="aaz-role-links"')
    assert f"]({personal})" in app_track and f"]({personal})" in site_map
    assert "Stage 3" in opening
    assert all(term in site_map for term in ("Stage 0", "Meta Muse", workflow))
    for copy in (visible, site_map):
        for target in ("expense-practice", "first-local-exercise", "developer-tools"):
            lesson = foundation if target == "expense-practice" else f"resources/first-python{suffix}.md"
            assert f"{lesson}#{target}" in copy
    assert f"]({tracks[1]})" in opening
    import markdown
    rendered = markdown.markdown(visible, extensions=["extra"])
    no_code, missing_time, unsent = {
        "zh-TW": ("免寫程式", "待確認", "沒送出"),
        "zh-Hans": ("不用写代码", "待确认", "没发送"),
        "en": ("no code", "missing time", "unsent"),
    }[locale]
    assert no_code in rows[0]
    assert no_code in opening
    assert all(term in app_track and term in site_map for term in (missing_time, unsent))
    assert "<strong>AI Agent</strong>" in rendered
    assert all("<strong>" in row for row in rows)
    for term in ("CAPSTONE", "PROGRESS"):
        assert term in visible
    for target in (*ROLE_LINKS, "resources/glossary", "resources/cookbook", "examples/README"):
        assert target in visible
    assert '<table align="center">' in visible and "rowspan=" in visible


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_readme_and_site_explain_the_roadmap_and_link_to_learning_material(
    locale: str, page: Path
) -> None:
    import markdown

    section = _section(_text(page), HEADINGS[locale][0], _section_icon("model"))
    landing = _text(LANDING_PAGES[locale])
    section = re.sub(r'\n<a id="-[^"]+"></a>\s*$', "", section)
    intro = section.split("\n", 1)[1].strip()
    html = markdown.markdown(section, extensions=["extra"])
    paragraphs = re.findall(r"<p>(.*?)</p>", html, flags=re.DOTALL)
    assert len(paragraphs) == 2
    assert "<strong>AI Agent</strong>" in paragraphs[0]
    assert paragraphs[1].count("<strong>") == 2
    suffix = "" if locale == "zh-TW" else f".{locale}"
    assert re.findall(r'href="([^"]+)"', paragraphs[1]) == [
        f"stages/04-agent-frameworks{suffix}.md#{PROJECT_FRAGMENTS[locale]}",
        f"resources/courses{suffix}.md",
    ]
    subtitle = _text(page).split("# awesome-agentic-ai-zh\n", 1)[1].strip().splitlines()[0]
    assert "roadmap" in subtitle.lower() or "地圖" in subtitle or "地图" in subtitle
    audience = {"zh-TW": "初學者", "zh-Hans": "初学者", "en": "beginner"}
    assert "ai agent" in subtitle.lower() and audience[locale] in subtitle.lower()
    assert "Meta Muse" not in subtitle and "Python" not in subtitle
    # The site says what the roadmap is, offers both routes and the map, and only
    # then explains the term and lists resources. Each paragraph appears once.
    definition = _section(_without_details(_text(page)), _section_icon("model"), HEADINGS[locale][1])
    site = _without_details(landing)
    lead, resources = intro.split("\n\n")
    heading = LANDING_AGENT_HEADINGS[locale]
    order = [lead, 'class="aaz-start-actions"', 'class="aaz-map-foundation"',
             'class="aaz-map-tracks"', heading, resources]
    positions = [site.index(part) for part in order]
    assert positions == sorted(positions)
    explanation = _section(site, heading, "\n## ")
    assert f"](stages/00-foundations{suffix}.md)" in explanation
    body = definition.split("\n", 1)[1].split("<a id=", 1)[0].strip().split("\n\n")
    assert len(body) == 2 and "**AI Agent**" in body[0]
    assert all(paragraph in explanation for paragraph in body)
    assert all(site.count(paragraph) == 1 for paragraph in (lead, resources, *body))
    assert "**" not in html
    assert not re.search(r"<(?:ul|ol|table|details|blockquote)\b", html)
    for paragraph, terms in zip(paragraphs, README_INTRO[locale], strict=True):
        text = unescape(re.sub(r"<[^>]*>", "", paragraph))
        assert all(term.casefold() in text.casefold() for term in terms)
        assert len(text) <= (150 if locale == "en" else 65)


@pytest.mark.parametrize("locale,page", LANDING_PAGES.items())
def test_docs_landing_keeps_the_agent_definition_visible(locale: str, page: Path) -> None:
    visible = _without_details(_text(page))
    heading = LANDING_AGENT_HEADINGS[locale]
    section = _section(visible, heading, "\n## ")
    assert "**AI Agent**" in section
    for copy in (section, _without_details(_text(PAGES[locale]))):
        assert all(marker in copy for marker in LANDING_AGENT_MARKERS[locale])


@pytest.mark.parametrize("locale,legacy_fragment", (
    ("zh-TW", "-先懂一件事ai-agent-是什麼"),
    ("en", "-first-what-is-an-ai-agent"),
    ("zh-Hans", "-先懂一件事ai-agent-是什么"),
))
def test_landing_project_mark_and_definition_fragment(locale: str, legacy_fragment: str) -> None:
    import markdown

    source = _without_details(_text(LANDING_PAGES[locale]))
    assert f'<a id="{legacy_fragment}"></a></div>\n\n{LANDING_AGENT_HEADINGS[locale]}' in source
    rendered = markdown.markdown(source, extensions=["extra", "meta"])
    project_link = '<a class="aaz-project" href="https://github.com/WenyuChiou/awesome-agentic-ai-zh">'
    assert project_link + "awesome-agentic-ai-zh</a>" in rendered
    assert "learning-map-mark.webp" not in source
    css = (ROOT / "docs" / "stylesheets" / "extra.css").read_text(encoding="utf-8")
    assert '.aaz-project::before {\n  background: url("../../resources/ui/learning-map-mark.webp")' in css
    assert (ROOT / "resources/ui/learning-map-mark.webp").is_file()


@pytest.mark.parametrize("locale,page", LANDING_PAGES.items())
def test_docs_landing_exposes_the_localized_first_steps(locale: str, page: Path) -> None:
    import markdown

    suffix = "" if locale == "zh-TW" else f".{locale}"
    html = markdown.markdown(
        _without_details(_text(page)), extensions=["extra", "meta"]
    )
    actions = html.split('<div class="aaz-start-actions">', 1)[1].split("</div>", 1)[0]
    assert f'class="aaz-primary" href="branches/for-everyday-users{suffix}.md#' in actions
    assert f'href="resources/first-python{suffix}.md#first-local-exercise"' in html
    assert f'class="aaz-build" href="stages/03-tool-use-and-hello-agent{suffix}.md"' in actions
    assert 'href="#course-map"' in actions
    for scope, route in (
        ("aaz-map-foundation", (
            "stages/00-foundations", "stages/01-llm-basics", "stages/02-prompt-engineering"
        )),
        ("aaz-map-lane-a", TRACK_A_LINKS),
        ("aaz-map-lane-b", TRACK_B_LINKS),
    ):
        section = html.split(scope + '"', 1)[1].split("</ol>", 1)[0]
        stops = section.split('<ol class="aaz-map-stops" role="list">', 1)[1]
        expected = [f"{name}{suffix}.md" for name in route]
        if scope == "aaz-map-lane-b":
            # Stage 5 starts with A2's handout. Builders need the travel-guide exercise.
            expected[expected.index(f"stages/05-claude-code-ecosystem{suffix}.md")] += "#track-b-start"
        assert re.findall(r'href="([^"]+)"', stops) == expected
    assert html.index('class="aaz-map-foundation"') < html.index('class="aaz-map-tracks"')
    # Three route lists, the role and stage lists, and the brand reference list.
    assert len(re.findall(r'<(?:ul|ol)[^>]*role="list"', html)) == 6
    assert not re.search(r'</span><span class="aaz-route-(?:title|result)"', html)


@pytest.mark.parametrize("page", LANDING_PAGES.values())
def test_cover_uses_the_same_course_and_role_icons_in_each_locale(page: Path) -> None:
    from PIL import Image

    folder = ROOT / "resources" / "ui" / "course"
    css = _text(ROOT / "docs" / "stylesheets" / "extra.css")
    icon_ids = {p.stem for p in folder.glob("*.webp")}
    assert icon_ids == {
        "setup", "model", "prompt", "terminal", "workflow", "integrate", "tools",
        "branches", "goal", "memory", "launch", "reading", "interface", "researcher",
        "developer", "teacher", "knowledge-worker", "everyday-users", "check", "key",
    }
    for name in icon_ids:
        assert f"resources/ui/course/{name}.webp" in css
        with Image.open(folder / f"{name}.webp") as image:
            assert image.format == "WEBP" and image.size == (192, 192)
            assert image.getchannel("A").getextrema() == (0, 255)

    source = _without_details(_text(page))
    route_icons = {
        name: glyph
        for name, glyph in re.findall(
            r'<a href="(?:tracks/cli/|branches/for-)(A[123]|researcher|developer|teacher|'
            r'knowledge-worker|everyday-users)[^"]*">\s*'
            r'<span class="aaz-glyph aaz-glyph--([^"]+)" aria-hidden="true">',
            re.sub(r' aria-label="[^"]+"', '', source),
        )
    }
    roles = ("researcher", "developer", "teacher", "knowledge-worker", "everyday-users")
    assert route_icons == {
        "A1": "terminal", "A2": "workflow", "A3": "integrate",
        **{role: role for role in roles},
    }
    glyphs = re.findall(r'aaz-glyph--([\w-]+)" aria-hidden="true"', source)
    choices = source.split('class="aaz-start-actions"', 1)[1].split("</div>", 1)[0]
    assert re.findall(r'aaz-glyph--([\w-]+)" aria-hidden="true"', choices) == ["setup", "tools"]
    assert choices.count('class="aaz-choice-task"') == 2
    assert len(glyphs) == 22  # Two route choices, 15 course nodes (two shared repeats) and five roles.
    # Stage 5 keeps the official product mark. Checklists and keys are lesson-only.
    assert set(glyphs) == (icon_ids - {"goal", "check", "key"}) | {"ecosystem"}
    assert "resources/ui/brands/claude.svg" in css


@pytest.mark.parametrize("locale", LANDING_PAGES)
def test_stage_zero_links_to_the_existing_exercise_from_its_opening(locale: str) -> None:
    suffix = "" if locale == "zh-TW" else f".{locale}"
    text = _without_details(_text(ROOT / "stages" / f"00-foundations{suffix}.md"))
    opening = text.split("\n## ", 1)[0]
    assert '<div class="aaz-stage-start" markdown="1">' in opening
    assert '<a class="aaz-primary" href="#expense-practice" target="_self">' in opening
    assert "Python" not in text.split('id="expense-practice"', 1)[0]
    assert f'href="../resources/first-python{suffix}.md" target="_self"' in text
    assert f'href="../resources/github-guide{suffix}.md" target="_self"' in text
    for target in ("expense-practice", "first-local-exercise"):
        assert text.count(f'id="{target}"') == 1

@pytest.mark.parametrize("page", PAGES.values())
def test_only_secondary_homepage_information_is_collapsed(page: Path) -> None:
    text = _text(page)
    openings = re.findall(r'^<details markdown="1">$', text, flags=re.MULTILINE)
    assert len(openings) == 5
    assert not re.search(r"<details[^>]*\sopen(?:\s|>)", text)
    assert "git clone" not in _without_details(text)
    assert text.count("<details") == text.count("</details>") == 5
    visible = _without_details(text)
    assert "**Context Engineering**" not in visible
    for term in ("Stage 0", "Stage 7.5", "MCP", "RAG", "Eval", "CAPSTONE", "PROGRESS"):
        assert term in visible


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_course_map_links_directly_to_the_first_exercises(locale: str, page: Path) -> None:
    visible = _without_details(_text(page))
    course = _section(visible, HEADINGS[locale][2], _section_icon("key"))
    legacy_map, legacy_resources = {
        "zh-TW": ("從-stage-0-到-stage-8另有-stage-75-閱讀站", "-先收藏的學習入口"),
        "zh-Hans": ("从-stage-0-到-stage-8另有-stage-75-阅读站", "-先收藏的学习入口"),
        "en": ("stage-0-through-stage-8-plus-the-stage-75-reading-stop", "-learning-entrances-to-bookmark"),
    }[locale]
    for anchor, heading in zip((legacy_map, legacy_resources), HEADINGS[locale][2::2], strict=True):
        assert re.search(
            rf'<a id="{re.escape(anchor)}"></a>\n<a id="-[^"]+"></a>\n{re.escape(heading)}', visible,
        )
    intro = course.split("### ", 1)[0]
    roles = course.rsplit("### ", 1)[1]
    heading = roles.splitlines()[0]
    fragment = heading.lower().replace(" ", "-")
    assert f"](#{fragment})" in intro
    foundations = _section(course, 'class="reader-route-table"', "</table>")
    assert not re.search(r"\b(?:Python|JSON|Git|CLI|CoT)\b", foundations)
    assert "branch-decision-tree" in roles
    assert roles.count('href="branches/') == 5


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_stage4_branch_and_capstone_requirements_are_visible(locale: str, page: Path) -> None:
    text = _without_details(_text(page))
    track_b = _section(text, "### Track B", "### ")
    graph = _section(track_b, "stages/04-agent-frameworks", "</tr>")
    lookup, direct, review, recommended, optional = {
        "zh-TW": ("先查再寫", "直接寫", "都要等人確認", "建議接著學 Stage 8", "Stage 7.5 選修"),
        "zh-Hans": ("先查再写", "直接写", "都要等人确认", "建议接着学 Stage 8", "Stage 7.5 选修"),
        "en": ("look up", "draft directly", "both for human review", "Stage 8 is recommended", "Stage 7.5 is optional"),
    }[locale]
    assert all(term in graph for term in (lookup, direct, review))
    rules = dict(re.findall(r"^- \*\*Track ([AB])\*\* (.+)$", track_b.split("CAPSTONE.", 1)[1], re.M))
    assert all(term in rules["A"] for term in ("A1", "A2", "Stage 5", "A3", recommended))
    assert optional in rules["B"]
    suffix = page.name.removeprefix("README")
    progress = _text(page.with_name("PROGRESS" + suffix))
    home = _text(page.with_name("index" + suffix))
    for track in "AB":
        link = f"(CAPSTONE{suffix}#track-{track.lower()}-project)"
        assert link in rules[track] and link in home
        rows = [line for line in progress.splitlines() if line.startswith(f"- [ ] **Track {track} Capstone**")]
        assert len(rows) == 1 and link in rows[0]
    assert optional in home and optional in progress

    # An app user must be able to complete Track A without a shell or a live inbox.
    daily_name = "branches/for-everyday-users" + suffix
    daily = _text(ROOT / daily_name)
    brief = _text(page.with_name("CAPSTONE" + suffix))
    practice = daily_name + "#reminder-practice"
    permission = daily_name + "#agent-permissions"
    project = f"CAPSTONE{suffix}#track-a-project"
    assert f"({practice})" in brief
    assert f"(../{project})" in daily
    assert f"(../tracks/cli/A2-cli-workflow{suffix}#cli-5)" in daily
    app = progress.split("## Track A · ", 1)[1].split("\n## ", 1)[0]
    assert app.count("- [ ]") == 2
    assert app.index(practice) < app.index(permission) < app.index(project)
    assert re.search(r"Stage 0(?:–8| through Stage 8)", rules["B"])


@pytest.mark.parametrize("page", PAGES.values())
def test_track_order_matches_the_canonical_curriculum(page: Path) -> None:
    visible = _without_details(_text(page))
    # An app-only shortcut can point to A2 before the optional terminal curriculum.
    track_a = _section(visible, "### Track A", "### Track B").split("<table", 1)[1]
    track_b = _section(visible, "### Track B", "### ")
    assert re.search(r'href="stages/05-claude-code-ecosystem(?:\.en|\.zh-Hans)?\.md#track-b-start"', track_b)
    assert [track_a.index(link) for link in TRACK_A_LINKS] == sorted(
        track_a.index(link) for link in TRACK_A_LINKS
    )
    assert [track_b.index(link) for link in TRACK_B_LINKS] == sorted(
        track_b.index(link) for link in TRACK_B_LINKS
    )


@pytest.mark.parametrize("page", PAGES.values())
def test_curated_learning_table_is_visible_grouped_and_rated(page: Path) -> None:
    visible = _without_details(_text(page))
    assert re.findall(r'rowspan="(\d+)"', visible) == ["3", "3", "4"]
    rated_links = _rated_resource_links(visible, _section_icon("reading"))
    assert len(rated_links) == 10
    assert [rating for _, rating in rated_links] == [
        "⭐⭐⭐⭐⭐",
        "⭐⭐⭐⭐⭐",
        "⭐⭐⭐⭐",
        "⭐⭐⭐⭐⭐",
        "⭐⭐⭐⭐⭐",
        "⭐⭐⭐⭐",
        "⭐⭐⭐⭐⭐",
        "⭐⭐⭐⭐",
        "⭐⭐⭐⭐",
        "⭐⭐⭐⭐",
    ]
    assert "GitHub stars" in visible


def test_trilingual_links_and_stable_facts_match() -> None:
    texts = {locale: _text(path) for locale, path in PAGES.items()}
    internal = {}
    external = {}
    for locale, text in texts.items():
        targets = re.findall(r'(?:href=|\]\()["\']?([^"\') >]+)', text)
        internal[locale] = [
            _normalized_internal_target(target)
            for target in targets
            if not re.match(r"(?:https?:|mailto:|#)", target)
        ]
        external[locale] = [
            re.sub(r"(?<=github.io/awesome-agentic-ai-zh/)(?:en|zh-Hans)/(?=about/$)", "", target)
            for target in targets if re.match(r"https?://", target)
        ]
    assert internal["zh-TW"] == internal["en"] == internal["zh-Hans"]
    assert external["zh-TW"] == external["en"] == external["zh-Hans"]
    rated = {
        locale: _rated_resource_links(text, HEADINGS[locale][4])
        for locale, text in texts.items()
    }
    assert rated["zh-TW"] == rated["en"] == rated["zh-Hans"]


@pytest.mark.parametrize("page", PAGES.values())
def test_homepage_is_shorter_without_deleting_key_terms(page: Path) -> None:
    text = _text(page)
    # English naturally uses more characters than either CJK mirror. All three
    # stay well below their previous 16k–22k versions without rewarding terse,
    # under-explained translations.
    # The English-only refresh equals its measured source length after the
    # audited first-use names/meanings are added and compressed. Chinese limits
    # stay unchanged; banner delivery has its own contract.
    # Measure the original content budget without counting centering-only markup.
    # Keep the table text, links and delimiter widths; the wrapper adds no prose.
    measured = re.sub(
        r'<div align="center" markdown="1">\n\n(?=[^\n]*\n[ \t|:\-]+\n)(.*?)\n</div>\n',
        lambda match: match.group(1), text, flags=re.DOTALL,
    )
    measured = re.sub(r'(?m)^(\|(?::?-{3,}\|)+)$',
                      lambda match: match.group(1).replace(":---", "---"), measured)
    measured = re.sub(
        r'<div class="reader-reference-table" role="region" tabindex="0" aria-label="[^"]+">\n(<table.*?</table>)\n</div>',
        lambda match: match[1], measured, flags=re.DOTALL,
    )
    measured = re.sub(
        r'<div class="reader-route-table" role="region" tabindex="0" aria-label="[^"]+">\n(<table.*?</table>)\n</div>',
        lambda match: _route_table_budget_text(match[1]), measured, flags=re.DOTALL,
    )
    measured = measured.replace('<table align="center">', '<table>')
    measured = measured.replace(' align="center" valign="middle"', '')
    # Star History embeds add delivery URLs, not reading material. Keep their
    # headings/alt text in the original prose budget and validate each exact URL;
    # do not shorten teaching text merely to fit third-party image metadata.
    for delivery_url in (
        "https://api.star-history.com/svg?repos=WenyuChiou/awesome-agentic-ai-zh&type=Date",
        "https://www.star-history.com/#WenyuChiou/awesome-agentic-ai-zh&Date",
        "https://api.star-history.com/badge?repo=WenyuChiou/awesome-agentic-ai-zh&type=rank",
        "https://www.star-history.com/wenyuchiou/awesome-agentic-ai-zh",
    ):
        assert measured.count(delivery_url) == 1
        measured = measured.replace(delivery_url, "star-history-url")
    # The requested Greptile badge adds image/attribution URLs, not teaching
    # prose. Match both exact URLs once; retain the alt text and existing caps.
    for delivery_url in (
        "https://www.greptile.com/badge.svg",
        "https://www.greptile.com/?utm_source=oss_badge&utm_medium=readme&utm_campaign=greptile_for_open_source",
    ):
        assert measured.count(delivery_url) == 1
        measured = measured.replace(delivery_url, "greptile-url")
    # Ignore only the decorative thumbnails and their compatibility anchors.
    measured, images = re.subn(
        r'<img class="course-symbol" src="resources/ui/course/[a-z-]+\.webp" width="28" height="28" alt=""> ',
        "", measured,
    )
    measured, aliases = re.subn(
        r'^<a id="-[^"]+"></a>\n(?=## )', "", measured, flags=re.MULTILINE,
    )
    assert (images, aliases) == (16, 9)

    # Count the visible tool names and descriptions without the image/link markup.
    measured = re.sub(
        r'<ul class="aaz-brand-links" role="list">\n(.*?)\n</ul>',
        lambda match: re.sub(r"<[^>]*>", "", match[1]),
        measured,
        flags=re.DOTALL,
    )
    content = measured[measured.index("# awesome-agentic-ai-zh"):]
    assert len(measured) - len(content) <= 550
    assert len(content) <= (14_630 if page == PAGES["en"] else 14_000)
    assert len(measured.splitlines()) <= 230
    for banned in ("240+", "81+", "Agent Workflow Audit", "mv starter.py"):
        assert banned not in text
    for required in (
        "Zero-Shot",
        "One-Shot",
        "Few-Shot",
        "Workflow Graph",
        "MCP",
        "RAG",
        "Eval",
        "Human",
        "long-term memory",
        "contextual retrieval",
        "PAR loop",
        "agent-as-judge",
    ):
        assert required in text


def test_route_layout_accounting_preserves_text_formatting_and_url_targets() -> None:
    table = '<table><tr><th>Stage</th><th>Question</th><th>Outcome</th></tr><tr><td><strong>A2</strong> · <a href="tracks/cli/A2-cli-workflow.md">建立可重複流程</a></td><td>What next?</td><td>Save &amp; repeat</td></tr></table>'
    measured = _route_table_budget_text(table)
    assert measured == '| Stage | Question | Outcome |\n|---|---|---|\n| **A2** · [建立可重複流程](tracks/cli/A2-cli-workflow.md) | What next? | Save & repeat |'


@pytest.mark.parametrize("page", PAGES.values())
def test_homepage_route_tables_keep_names_and_complete_visible_fields(page: Path) -> None:
    visible = _without_details(_text(page))
    tables = re.findall(r'<div class="reader-route-table" role="region" tabindex="0" aria-label="[^"]+">\s*(<table.*?</table>)\s*</div>', visible, re.DOTALL)
    assert len(tables) == 5
    for index, (table, rows) in enumerate(zip(tables, (2, 3, 5, 7, 5), strict=True)):
        # Keep each lesson's question and answer together on narrow GitHub views.
        columns = 3 if index == 4 else 2
        assert len(re.findall(r'<th\b', table)) == columns
        if index == 0:
            actions = re.findall(r'<tr><td><strong>[^<]+</strong></td><td>(.*?)</td></tr>', table)
            # B offers the first tool lesson and an optional programming primer.
            assert len(actions) == rows
            assert [action.count('<a href=') for action in actions] == [2, 2]
            assert 'href="branches/for-everyday-users' in actions[0]
            assert 'href="resources/first-python' in actions[1] and "#developer-tools" in actions[1]
            assert 'href="stages/03-tool-use-and-hello-agent' in actions[1]
        assert len(re.findall(r'<tbody>.*?<tr>', table, re.DOTALL)) == 1
        assert len(re.findall(r'<tr>', table)) == rows + 1
        assert len(re.findall(r'<td\b', table)) == rows * columns
        if index < 4:
            assert '<th scope="col" width="31%">' in table
        if index in (1, 2, 3):
            answers = re.findall(r'</a></td><td><strong>[^<]+</strong><br>(.*?)</td>', table)
            assert len(answers) == rows
            assert all(re.sub(r'<[^>]+>', '', answer).strip() for answer in answers)


@pytest.mark.parametrize("locale", PAGES)
def test_tool_brand_references_match_in_readme_and_website(locale):
    def brands(page):
        block = _text(page).split('<ul class="aaz-brand-links" role="list">', 1)[1].split("</ul>", 1)[0]
        links = re.findall(r'<a href="([^"]+)">.*?<strong>([^<]+)</strong>', block)
        images = re.findall(r'(?:src|srcset)="(resources/ui/brands/[^"]+)"', block)
        return links, images

    repo_links, repo_images = brands(PAGES[locale])
    assert brands(LANDING_PAGES[locale]) == (repo_links, repo_images)
    assert [name for _, name in repo_links] == [
        "Anthropic · Claude Code", "Google Antigravity", "OpenAI", "DeepSeek", "Hermes Agent",
        "Meta Muse", "Grok Bot",
    ]
    assert repo_images == [
        "resources/ui/brands/claude.svg",
        "resources/ui/brands/antigravity.svg",
        "resources/ui/brands/openai-dark.svg",
        "resources/ui/brands/openai.svg",
        "resources/ui/brands/deepseek.svg",
        "resources/ui/brands/hermes-agent.svg",
        "resources/ui/brands/muse.webp",
        "resources/ui/brands/grok-bot.png",
    ]
    assert all((ROOT / path).is_file() for path in repo_images)


@pytest.mark.parametrize("locale", PAGES)
def test_role_lists_reuse_the_map_illustrations(locale: str) -> None:
    suffix = "" if locale == "zh-TW" else f".{locale}"
    assert "> " + _section_icon("interface")[3:] in _text(PAGES[locale])
    for stem in ("CAPSTONE", "PROGRESS"):
        text = _text(ROOT / f"{stem}{suffix}.md")
        for role in ("researcher", "developer", "teacher", "knowledge-worker", "everyday-users"):
            assert text.count(_section_icon(role)[3:]) == 1
