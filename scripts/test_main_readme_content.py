"""Main README progressive-disclosure and trilingual route contracts."""

from __future__ import annotations

import importlib.util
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


def _icon(name: str) -> str:
    return f'<img class="course-symbol" src="resources/ui/course/{name}.webp" width="28" height="28" align="absmiddle" alt="">'


def _section_icon(name: str) -> str:
    return "## " + _icon(name)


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
    "zh-TW": _section_icon("key") + " 先懂一件事：AI Agent 是什麼？",
    "en": _section_icon("key") + " First: what is an AI agent?",
    "zh-Hans": _section_icon("key") + " 先懂一件事：AI Agent 是什么？",
}
# One finished result, shown on both home pages before a visitor picks a track.
FINISHED_EXAMPLE = {
    locale: f"https://wenyuchiou.github.io/awesome-agentic-ai-zh/{prefix}examples/dinner/B5/"
    for locale, prefix in {"zh-TW": "", "en": "en/", "zh-Hans": "zh-Hans/"}.items()
}
FINISHED_PICTURE = {
    "zh-TW": "examples/dinner/screens/B2.png",
    "en": "examples/dinner/screens/B2.en.png",
    "zh-Hans": "examples/dinner/screens/B2.zh-Hans.png",
}
LANDING_AGENT_MARKERS = {
    "zh-TW": ("目標", "下一步", "工具", "結果", "繼續", "換個做法", "停下來問你", "權限", "博物館", "買票"),
    "zh-Hans": ("目标", "下一步", "工具", "结果", "继续", "换个做法", "停下来问你", "权限", "博物馆", "买票"),
    "en": ("goal", "next", "tools", "result", "keep going", "another approach", "stop and ask", "permission", "museum", "buy tickets"),
}

TRACK = {"zh-TW": "路線", "en": "Track", "zh-Hans": "路线"}
# Fill each {} with the locale suffix.
FOUNDATION_LINKS = (
    "stages/00-foundations{}.md",
    "stages/01-llm-basics{}.md",
    "stages/02-prompt-engineering{}.md",
    "stages/tools-and-skills{}.md",
)
TRACK_A_LINKS = (
    "tracks/personal/A1-read-messages{}.md",
    "tracks/personal/A2-check-calendar{}.md",
    "tracks/personal/A3-save-the-method{}.md",
    "tracks/personal/A4-every-sunday{}.md",
)
TRACK_B_LINKS = (
    "tracks/cli/A1-cli-intro{}.md",
    "tracks/cli/A2-cli-workflow{}.md",
    "stages/05-claude-code-ecosystem{}.md",
    "tracks/cli/code-and-test{}.md",
    "stages/harness-and-loop{}.md",
    "tracks/cli/A3-cli-production{}.md",
)
TRACK_C_LINKS = (
    "stages/03-tool-use-and-hello-agent{}.md",
    "stages/06-memory-rag{}.md",
    "stages/04-agent-frameworks{}.md",
    "stages/harness-and-loop{}.md",
    "stages/07-multi-agent-production{}.md",
)
SHARED_LINKS = (
    "stages/harness-and-loop{}.md#boundaries",
    "stages/harness-and-loop{}.md#harness",
    "stages/harness-and-loop{}.md#loop",
    "stages/review-and-trim{}.md#review",
)
OPTIONAL_LINKS = (
    "stages/08-agent-interfaces{}.md",
    "stages/07.5-advanced-agentic-concepts{}.md",
)
ROLE_LINKS = (
    "branches/for-researcher",
    "branches/for-developer",
    "branches/for-student",
    "branches/for-teacher",
    "branches/for-knowledge-worker",
    "branches/for-everyday-users",
)


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


# The README shows a title and a line for each part. Its table opens on demand.
_README_FOLD = re.compile(
    r'<details class="readme-fold" markdown="1">\n<summary>([^\n]+)</summary>\n\n(.*?)\n</details>\n',
    re.DOTALL,
)


def _markdown_links(text: str) -> str:
    """The lessons write some links as HTML. Read both kinds the same way."""
    return re.sub(r'<a href="([^"]+)">(.*?)</a>', r"[\2](\1)", text)


def _without_details(text: str) -> str:
    """Return the lesson itself: titled rows opened, optional background left out."""
    text = _README_FOLD.sub(r"\2\n", text)
    return re.sub(r"<details\b[^>]*>.*?</details>", "", text, flags=re.DOTALL)


def _first_view(text: str) -> str:
    """Return what a visitor reads before opening anything, plus the name of each row."""
    return re.sub(
        r"<details\b[^>]*>\s*<summary>(.*?)</summary>.*?</details>", r"\1", text, flags=re.DOTALL,
    )


def _plain_titles(text: str) -> str:
    """Drop the picture before a track name, so a test can look for "### Track A"."""
    return re.sub(r'(?m)^(### )<img class="course-symbol"[^>]*> ', r"\1", text)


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
    # The project list and the researcher heading have language-specific
    # fragments. Exact destinations are checked above.
    if target.startswith("stages/04-agent-frameworks.md#") and target.split("#")[1] in PROJECT_FRAGMENTS.values():
        return "stages/04-agent-frameworks.md#projects"
    if target.startswith("branches/for-researcher.md#"):
        target = target.partition("#")[0]
    return target.removeprefix("./")


def _rated_resource_links(text: str, heading: str) -> list[tuple[str, str]]:
    section = text[text.index(heading) :]
    next_heading = section.find("\n## ", len(heading))
    if next_heading != -1:
        section = section[:next_heading]
    rows = re.findall(
        r'<td><a href="([^"]+)">[^<]+</a><br>(⭐{4,5})</td><td>[^<]+</td></tr>',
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
    visible = _plain_titles(_without_details(text))
    positions = [visible.index(heading) for heading in HEADINGS[locale]]
    assert positions == sorted(positions)
    # Choosing comes first. The definition follows, before the map that uses the term.
    start = _section(visible, HEADINGS[locale][1], _section_icon("model"))
    assert visible.index(_section_icon("model")) < visible.index(HEADINGS[locale][2])
    rows = re.findall(r"<tr><td\b[^>]*>(.*?)</tr>", start)
    assert len(rows) == 3
    # Each choice says how long all the exercises at its first station take.
    scope = {"zh-TW": "第一站的練習", "zh-Hans": "第一站的练习", "en": "A1, B1 or C1 exercises"}[locale]
    assert scope in start.split("<table", 1)[0]
    minutes, hours = {"zh-TW": ("分鐘", "小時"), "zh-Hans": ("分钟", "小时"), "en": ("minutes", "hours")}[locale]
    assert [re.search(r"<br>\D*(\d+) (\w+)</td>$", row).groups() for row in rows] == [
        ("30", minutes), ("40", minutes), ("2", hours),
    ]
    # The app is a complete first task. Files and code belong to B and C.
    assert not re.search(rf"{TRACK[locale]} [ABC]", start)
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
    app_track = _section(course, f"### {TRACK[locale]} A", f"### {TRACK[locale]} B")
    coding_track = _section(course, f"### {TRACK[locale]} B", f"### {TRACK[locale]} C")
    landing = _text(LANDING_PAGES[locale])
    tracks = re.findall(r'<a href="([^"]+)" class="aaz-map-track">', landing)
    assert tracks == [
        links[0].format(suffix) for links in (TRACK_A_LINKS, TRACK_B_LINKS, TRACK_C_LINKS)
    ]
    # Reusing steps and scheduling a reminder must not require a terminal.
    for link in TRACK_A_LINKS:
        assert f'href="{link.format(suffix)}"' in app_track
        assert f"]({link.format(suffix)})" in landing
    assert "tracks/cli/" not in app_track
    assert f"]({tracks[1]})" in coding_track
    assert re.findall(r"^<img[^>]+> <strong>([ABC])<br>", "\n".join(rows), re.M) == ["A", "B", "C"]
    assert "app" in rows[0].lower()
    assert re.search(r'<a href="https://muse\.ai/"><img [^>]*src="resources/ui/brands/muse\.webp"[^>]*> Meta Muse</a>', rows[0])
    assert "coding agent" in rows[1].lower()
    workflow = {"zh-TW": "工作流程", "zh-Hans": "工作流程", "en": "in code"}[locale]
    assert workflow in rows[2] and "agentic workflow" in rows[2].lower() and "C1" in rows[2]
    # Each old heading now leads to the track that took over its lessons.
    legacy_app, legacy_cli, legacy_builder = {
        "zh-TW": ("track-a使用現成的-agent", "track-a使用-cli-agent-把工作做完", "track-b從零打造-agent"),
        "zh-Hans": ("track-a使用现成的-agent", "track-a使用-cli-agent-把工作做完", "track-b从零打造-agent"),
        "en": ("track-a-use-an-existing-agent", "track-a-get-work-done-with-a-cli-agent",
               "track-b-build-an-agent-from-scratch"),
    }[locale]
    for anchor, letter in ((legacy_app, "A"), (legacy_cli, "B"), (legacy_builder, "C")):
        assert re.search(
            rf'<a id="{anchor}"></a>(?:<a id="[^"]+"></a>)*\n### {TRACK[locale]} {letter}', visible,
        )
    role_list = landing.split('<div class="aaz-role-links"', 1)[1].split("</ul>", 1)[0]
    roles = re.findall(r'<a href="(branches/for-[^"]+#[^"]+|tracks/personal/[^"]+)">', role_list)
    table = _section(visible, "branch-decision-tree", HEADINGS[locale][3])
    assert len(roles) == 6
    assert re.findall(r'href="([^"]+)"', table) == roles
    assert re.findall(r'href="([^"]+)"', start) == [
        "https://muse.ai/", roles[-1], *tracks[1:], f"resources/first-python{suffix}.md#developer-tools",
        FINISHED_EXAMPLE[locale],
    ]
    finished = _section(landing, 'class="aaz-showcase"', "\n## ")
    for copy in (start, finished):
        assert f'src="{FINISHED_PICTURE[locale]}"' in copy
    assert re.findall(r'href="([^"]+)"', finished) == [FINISHED_EXAMPLE[locale]] * 2
    personal = TRACK_A_LINKS[1].format(suffix)
    opening = landing.split('class="aaz-map-foundation"', 1)[0]
    site_map = _section(landing, 'class="aaz-start"', 'class="aaz-role-links"')
    assert f"]({personal})" in site_map
    assert "C1" in opening
    assert all(term in site_map.lower() for term in ("stage 0", "meta muse", "coding agent", "agentic workflow"))
    for copy in (visible, site_map):
        for target in ("expense-practice", "first-local-exercise", "developer-tools"):
            lesson = foundation if target == "expense-practice" else f"resources/first-python{suffix}.md"
            assert f"{lesson}#{target}" in copy
    for cls, track in zip(("primary", "coding", "build"), tracks, strict=True):
        assert opening.count(f'<a class="aaz-{cls}" href="{track}">') == 1
    import markdown
    rendered = markdown.markdown(visible, extensions=["extra"])
    no_code, calendar, weekly = {
        "zh-TW": ("免寫程式", "行事曆", "每週日"),
        "zh-Hans": ("不用写代码", "日历", "每周日"),
        "en": ("no code", "calendar", "every Sunday"),
    }[locale]
    assert no_code in rows[0]
    assert no_code in opening
    assert all(term.lower() in app_track.lower() and term in site_map for term in (calendar, weekly))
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

    section = _section(_text(page), HEADINGS[locale][0], HEADINGS[locale][1])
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
    definition = _section(_without_details(_text(page)), _section_icon("model"), HEADINGS[locale][2])
    site = _without_details(landing)
    lead, resources = intro.split("\n\n")
    heading = LANDING_AGENT_HEADINGS[locale]
    order = [lead, 'class="aaz-start-actions"', 'class="aaz-map-foundation"',
             'class="aaz-map-tracks"', heading, resources]
    positions = [site.index(part) for part in order]
    assert positions == sorted(positions)
    explanation = _section(site, heading, "\n## ")
    assert f'href="stages/00-foundations{suffix}.md" target="_self"' in explanation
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
    # GitHub strips the route styles. Keep the choices on separate lines there.
    links = actions.split("</p>", 1)[0]
    assert len(re.findall(r'</a><br\s*/?>\s*<a class="aaz-(?:coding|build)"', links)) == 2
    css = _text(ROOT / "docs/stylesheets/extra.css")
    assert re.search(r'\.aaz-start-actions > p:first-child > br\s*\{\s*display:\s*none;', css)
    assert f'class="aaz-primary" href="{TRACK_A_LINKS[0].format(suffix)}"' in actions
    assert f'href="resources/first-python{suffix}.md#first-local-exercise"' in html
    assert f'class="aaz-coding" href="tracks/cli/A1-cli-intro{suffix}.md"' in actions
    assert f'class="aaz-build" href="stages/03-tool-use-and-hello-agent{suffix}.md"' in actions
    assert 'href="#course-map"' in actions
    for scope, route in (
        ("aaz-map-foundation", FOUNDATION_LINKS),
        # Every lane ends at the optional browser chapter, as on the roadmap picture.
        ("aaz-map-lane-a", (*TRACK_A_LINKS, OPTIONAL_LINKS[0])),
        ("aaz-map-lane-b", (*TRACK_B_LINKS, OPTIONAL_LINKS[0])),
        ("aaz-map-lane-c", (*TRACK_C_LINKS, OPTIONAL_LINKS[0])),
    ):
        section = html.split(scope + '"', 1)[1].split("</ol>", 1)[0]
        stops = section.split('<ol class="aaz-map-stops" role="list">', 1)[1]
        assert re.findall(r'href="([^"]+)"', stops) == [link.format(suffix) for link in route]
    assert html.index('class="aaz-map-foundation"') < html.index('class="aaz-map-tracks"')
    # The chapters come in five groups, so a visitor opens one track at a time.
    groups = re.findall(r'<h3>[^<]+</h3>\s*<ul class="aaz-route-list aaz-catalog" role="list">(.*?)</ul>', html, re.S)
    assert [re.findall(r'<a href="([^"]+)"', group) for group in groups] == [
        [link.format(suffix) for link in links]
        for links in (
            FOUNDATION_LINKS, TRACK_A_LINKS,
            (*TRACK_B_LINKS[:5], "stages/review-and-trim{}.md", TRACK_B_LINKS[5]),
            (*TRACK_C_LINKS[:4], "stages/review-and-trim{}.md", TRACK_C_LINKS[4]), OPTIONAL_LINKS[::-1],
        )
    ]
    # Four route lists on the map, the roles, five chapter groups and the brands.
    assert len(re.findall(r'<(?:ul|ol)[^>]*role="list"', html)) == 11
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
    # Students share the open book with the reading chapters.
    roles = ("researcher", "developer", "reading", "teacher", "knowledge-worker", "everyday-users")
    role_list = source.split('class="aaz-role-links"', 1)[1].split("</ul>", 1)[0]
    assert tuple(re.findall(r'aaz-glyph--([\w-]+)" aria-hidden="true"', role_list)) == roles
    route_icons = dict(re.findall(
        r'<a href="tracks/(personal/A[1-4]|cli/A[1-3]|cli/code-and-test)[^"]*">\s*'
        r'<span class="aaz-glyph aaz-glyph--([^"]+)" aria-hidden="true">',
        re.sub(r' aria-label="[^"]+"', '', source.replace(role_list, "")),
    ))
    assert route_icons == {
        "personal/A1": "prompt", "personal/A2": "key", "personal/A3": "reading", "personal/A4": "workflow",
        "cli/A1": "knowledge-worker", "cli/code-and-test": "terminal", "cli/A2": "reading", "cli/A3": "check",
    }
    glyphs = re.findall(r'aaz-glyph--([\w-]+)" aria-hidden="true"', source)
    choices = source.split('class="aaz-start-actions"', 1)[1].split("</div>", 1)[0]
    assert re.findall(r'aaz-glyph--([\w-]+)" aria-hidden="true"', choices) == ["everyday-users", "terminal", "tools"]
    assert choices.count('class="aaz-choice-task"') == 3
    # Three route choices, 22 course nodes (three shared repeats), six roles and 23 chapter cards.
    assert len(glyphs) == 54
    # Track B fits any vendor, so no stop carries a product mark. Goals are lesson-only.
    assert set(glyphs) == icon_ids - {"goal"}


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

@pytest.mark.parametrize("locale,page", PAGES.items())
def test_readme_starts_with_titles_and_one_line_each(locale: str, page: Path) -> None:
    """A newcomer sees where to start and what each part is for. Most tables wait until opened."""
    text = _text(page)
    first = _plain_titles(_first_view(text))
    # The definition, the three choices and the study time need no click.
    start = _section(first, HEADINGS[locale][1], HEADINGS[locale][2])
    assert len(re.findall(r"<tr><td\b", start)) == 3
    assert "**AI Agent**" in first and "16–22" in first
    # Every track starts with the four shared chapters, so their table is open. No other table is.
    course = _section(first, HEADINGS[locale][2], HEADINGS[locale][3])
    parts = re.split(r"^### ", course, flags=re.MULTILINE)[1:]
    assert len(parts) == 7
    assert first.count("<table") == 2 and parts[0].count("<tr><td") == 4
    for part in parts:
        title, line = part.split("\n")[:2]
        assert title and line.strip(), f"{title} needs one line that says what it is for"
    # Every row names what is inside, in a few words.
    rows = [label for label, _ in _README_FOLD.findall(text)]
    assert len(set(rows)) == 8
    assert all(5 <= len(label) <= 32 and "<" not in label for label in rows)
    # Before this change the same page showed two to three times as much text at once.
    prose = re.sub(r"<[^>]+>|\]\([^)]+\)|[\s|*#\[]", "", first[first.index("# awesome-agentic-ai-zh"):])
    assert len(prose) <= (4_200 if locale == "en" else 2_400)
    # Nobody sees a line that only opens or closes a table, so it does not count. Its rows do.
    frame = re.compile(r"</?(?:div|table|tbody)\b[^>]*>")
    assert len([line for line in first.splitlines() if not frame.fullmatch(line)]) <= 150


@pytest.mark.parametrize(("locale", "page"), PAGES.items())
def test_readme_and_site_home_each_serve_their_own_readers(locale: str, page: Path) -> None:
    """GitHub visitors judge a project. Site readers came to learn, often on a phone."""
    suffix = {"zh-TW": "", "en": ".en", "zh-Hans": ".zh-Hans"}[locale]
    readme, home = _text(page), _text(ROOT / f"index{suffix}.md")
    # GitHub: right under the badges, a first exercise, then one line for learners and one for
    # people who read code.
    top = readme[:readme.index("\n## ")]
    newcomers, learners, coders = [line for line in top.splitlines() if line.startswith("> ")]
    site = "https://wenyuchiou.github.io/awesome-agentic-ai-zh/" + {"zh-TW": "", "en": "en/"}.get(locale, f"{locale}/")
    assert f"](stages/00-foundations{suffix}.md#expense-practice)" in newcomers
    assert f"]({site})" in learners
    assert f"](examples/README{suffix}.md#first-run)" in coders
    assert '<a id="first-run"></a>' in _text(ROOT / f"examples/README{suffix}.md")
    # Site: the first screen offers a first exercise, and project matters stay out of the way.
    for project_matter in (
        "img.shields.io", "star-history", "contrib.rocks", "CONTRIBUTING", "CONTRIBUTORS",
        "sponsorship", "buymeacoffee", "bibtex", "/issues",
    ):
        assert project_matter in readme, project_matter
        assert project_matter not in home, f"{project_matter} belongs in the README"
    # GitHub displays Markdown attribute lists literally in the source page.
    assert not re.search(r"\)\s*\{\s*(?:\.aaz-|target=)", home)
    assert home.index('class="aaz-primary"') < home.index('class="aaz-map-foundation"')
    assert f"(README{suffix}.md)" in home, "curious readers can still reach the project notes"


def test_readme_badges_speak_the_language_of_the_page() -> None:
    """The site badge is translated and opens the same language. The other badges are shared."""
    badges = {
        locale: re.findall(r"\[!\[[^\]]*\]\(https://img\.shields\.io/badge/([^)?]+)[^)]*\)\]\(([^)]+)\)", _text(page))
        for locale, page in PAGES.items()
    }
    shared = [
        ("license-MIT-blue", "LICENSE"),
        ("語言-繁體中文-red", "README.md"),
        ("语言-简体中文-orange", "README.zh-Hans.md"),
        ("lang-English-blue", "README.en.md"),
    ]
    site = "https://wenyuchiou.github.io/awesome-agentic-ai-zh/"
    assert badges == {
        "zh-TW": [*shared, ("線上閱讀-立即開始-2ea44f", site)],
        "en": [*shared, ("docs-start_reading-2ea44f", site + "en/")],
        "zh-Hans": [*shared, ("在线阅读-立即开始-2ea44f", site + "zh-Hans/")],
    }


def _roadmap_pictures() -> dict[str, str]:
    """Read which picture the generator of the main image gives to each stop."""
    spec = importlib.util.spec_from_file_location("build_banner", ROOT / "scripts" / "build-banner.py")
    banner = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(banner)
    foundation = {str(number): icon for number, icon in enumerate(banner.CIRCLES["base"]["icons"])}
    return foundation | {name.upper(): icon for name, icon in banner.STATIONS.items()}


@pytest.mark.parametrize("locale", PAGES)
def test_every_stop_uses_the_picture_from_the_roadmap(locale: str) -> None:
    """The README table, the site map and the chapter cards all match the main picture."""
    expected = _roadmap_pictures()
    readme = _without_details(_text(PAGES[locale]))
    rows = re.findall(
        r'<tr><td\b[^>]*><a href="[^"]+"><img class="course-symbol" src="resources/ui/course/([a-z-]+)\.webp"[^>]*> '
        r"<strong>([^<]+)</strong><br>", readme,
    )
    assert len(rows) == 19
    landing = _text(LANDING_PAGES[locale])
    stops = re.findall(
        r'<span class="aaz-glyph aaz-glyph--([a-z-]+)" aria-hidden="true"></span><span><span class="aaz-map-number">([^<]+)</span>',
        landing,
    )
    cards = re.findall(
        r'<span class="aaz-glyph aaz-glyph--([a-z-]+)" aria-hidden="true"></span>\s*<span class="aaz-route-label">(?:Stage )?([^<]+)</span>',
        landing,
    )
    assert len(stops) == 22 and len(cards) == 23
    for shown in (rows, stops, cards):
        numbered = {name: icon for icon, name in shown if name in expected}
        assert numbered == expected
    # B and C share two pages, marked with a key. The optional web chapter shows a browser.
    shared = [icon for icon, name in (*rows, *stops) if name not in expected]
    assert set(shared) == {"key", "interface"}


@pytest.mark.parametrize("page", PAGES.values())
def test_only_secondary_homepage_information_is_collapsed(page: Path) -> None:
    text = _text(page)
    openings = re.findall(r'^<details markdown="1">$', text, flags=re.MULTILINE)
    assert len(openings) == 2
    # Eight more rows hold a table or a list, each right under its title.
    assert len(_README_FOLD.findall(text)) == 8
    assert not re.search(r"<details[^>]*\sopen(?:\s|>)", text)
    assert text.count("<details") == text.count("</details>") == 10
    # C1 tells builders how to get the files, so the homepage needs no commands.
    assert "git clone" not in text
    suffix = page.name.removeprefix("README")
    builder = _markdown_links(_without_details(_text(ROOT / "stages" / f"03-tool-use-and-hello-agent{suffix}")))
    assert re.search(
        r"\[GitHub\]\(https://github\.com/WenyuChiou/awesome-agentic-ai-zh\)[^\n]+\*\*Code → Download ZIP\*\*", builder,
    )
    visible = _without_details(text)
    assert "**Context Engineering**" not in visible
    for term in ("Stage 0", "07.5-advanced-agentic-concepts", "MCP", "RAG", "Eval", "harness-and-loop", "CAPSTONE", "PROGRESS"):
        assert term in visible
    # Readers compare the tracks before they choose one, so the hours stay in view.
    intro = re.sub(r"<[^>]+>", "", _section(visible, _section_icon("branches"), "\n### "))
    hours = [line for line in intro.splitlines() if "16–22" in line]
    assert [re.findall(r"\d+(?:–\d+)?", line) for line in hours] == [["5–8", "2", "8–10", "16–22"]]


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
    suffix = "" if locale == "zh-TW" else f".{locale}"
    first_steps = re.findall(r'href="((?:branches|tracks)/[^"]+)"', roles)
    assert len(first_steps) == 6 and first_steps[-1] == TRACK_A_LINKS[0].format(suffix)


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_workflow_branch_and_capstone_requirements_are_visible(locale: str, page: Path) -> None:
    text = _plain_titles(_without_details(_text(page)))
    name = TRACK[locale]
    track_c = _section(text, f"### {name} C", "\n### ")
    graph = _section(track_c, "stages/04-agent-frameworks", "</tr>")
    plan, lookup, approval = {
        "zh-TW": ("先列步驟", "照著查", "等你同意才送出"),
        "zh-Hans": ("先列步骤", "照着查", "等你同意才发出"),
        "en": ("List the steps", "look things up", "wait for your OK before sending"),
    }[locale]
    positions = [graph.index(term) for term in (plan, lookup, approval)]
    assert positions == sorted(positions)
    first_result, shared, same_project = {
        "zh-TW": ("A1 的下週清單", "B、C 共用", "同一個專題"),
        "zh-Hans": ("A1 的下周清单", "B、C 共用", "同一个专题"),
        "en": ("A1 list", "the shared part", "the same project"),
    }[locale]
    rules = dict(re.findall(rf"^- \*\*{name} ([ABC])\*\* (.+)$", text.split("CAPSTONE.", 1)[1], re.M))
    assert first_result in rules["A"] and not re.search(r"\b[BC]\d", rules["A"])
    assert all(term in rules["B"] for term in ("0–3", "B1–B5", shared, same_project))
    assert all(term in rules["C"] for term in ("0–3", "C1–C4", shared))
    suffix = page.name.removeprefix("README")
    progress = _text(page.with_name("PROGRESS" + suffix))
    home = _text(page.with_name("index" + suffix))
    assistant, builder = (f"CAPSTONE{suffix}#track-{key}-project" for key in "ab")
    assert f"({assistant})" in rules["A"] and f"({builder})" in rules["C"]
    assert re.findall(rf"\[{name} ([ABC]) · [^\]]+\]\((CAPSTONE[^)]+)\)", home) == [
        ("A", assistant), ("B", assistant), ("C", builder),
    ]
    both = "A and B" if locale == "en" else "A、B"
    for tracks, link in ((both, assistant), ("C", builder)):
        rows = [line for line in progress.splitlines() if line.startswith("- [ ] ") and f"({link})" in line]
        assert len(rows) == 1 and rows[0].startswith(f"- [ ] **{name} {tracks} ")

    # Optional chapters must never look like a graduation requirement.
    optional, coding_note, building_note = {
        "zh-TW": ("選修", "「操作網頁與電腦」是選修", "「進階設計」和「操作網頁與電腦」是選修"),
        "zh-Hans": ("选修", "“操作网页与电脑”是选修", "“进阶设计”和“操作网页与电脑”是选修"),
        "en": ("optional", "“Operate web pages and computers” is optional", "“Advanced design” and “Operate web pages and computers” are optional"),
    }[locale]
    picks = _section(text, f"\n### {optional.capitalize()}", "CAPSTONE.")
    for link in OPTIONAL_LINKS:
        target = f"({link.format(suffix.removesuffix('.md'))})"
        assert target in picks
        rows = [line for line in progress.splitlines() if line.startswith("- [ ] ") and target in line]
        assert rows and all(optional in row for row in rows)
    after_b5 = {"zh-TW": "建議在 B5 後學", "zh-Hans": "建议在 B5 后学", "en": "recommended after B5"}[locale]
    assert any("stages/08-agent-interfaces" in row and after_b5 in row for row in progress.splitlines())
    for lane, note in (("b", coding_note), ("c", building_note)):
        assert note in home.split(f'class="aaz-next-{lane}"', 1)[1].split("</div>", 1)[0]

    # An app user must be able to complete Track A without a shell or a live inbox.
    daily_name = "branches/for-everyday-users" + suffix
    daily = _text(ROOT / daily_name)
    brief = _text(page.with_name("CAPSTONE" + suffix))
    stops = [link.format(suffix.removesuffix(".md")) for link in TRACK_A_LINKS]
    assert f"({stops[0]})" in brief
    assert f"(../{assistant})" in daily
    for stop in stops:
        assert f"(../{stop})" in daily or f'href="../{stop}"' in daily
        assert "tracks/cli" not in _text(ROOT / stop).split("## ✅", 1)[0]
    assert "tracks/cli/" not in daily.split("## ✅", 1)[0]
    app = progress.split(f"## {name} A · ", 1)[1].split("\n## ", 1)[0]
    assert app.count("- [ ]") == 4
    positions = [app.index(f"({stop})") for stop in (*stops, assistant)]
    assert positions == sorted(positions)


@pytest.mark.parametrize("locale,page", PAGES.items())
def test_track_order_matches_the_canonical_curriculum(locale: str, page: Path) -> None:
    suffix = "" if locale == "zh-TW" else f".{locale}"
    visible = _plain_titles(_without_details(_text(page)))
    name = TRACK[locale]
    foundation = _section(visible, "0–3\n", f"### {name} A")
    track_a = _section(visible, f"### {name} A", f"### {name} B")
    track_b = _section(visible, f"### {name} B", f"### {name} C")
    track_c = _section(visible, f"### {name} C", "\n### ")
    for section, links in (
        (foundation, FOUNDATION_LINKS), (track_a, TRACK_A_LINKS),
        (track_b, TRACK_B_LINKS), (track_c, TRACK_C_LINKS),
    ):
        table = _section(section, "<table", "</table>")
        assert re.findall(r'href="([^"]+)"', table) == [link.format(suffix) for link in links]
    # B and C meet on one page, right after the two tracks.
    shared = visible.split('<a id="bc-shared"></a>\n### ', 1)[1].split("\n### ", 1)[0]
    assert re.findall(r"^- <img[^>]+> \[[^\]]+\]\(([^)]+)\)", shared, re.M) == [
        link.format(suffix) for link in SHARED_LINKS
    ]
    # Builders can still start the travel-guide exercise where the old Stage 5 link led.
    lookup = f"resources/coding-agent-reference{suffix}.md"
    assert _text(ROOT / lookup).count('id="track-b-start"') == 1
    assert f"({lookup}#track-b-start)" in _text(ROOT / f"PROGRESS{suffix}.md")
    # The chapter that used to hold it keeps the address for old bookmarks.
    assert 'id="track-b-start"' in _text(ROOT / f"stages/05-claude-code-ecosystem{suffix}.md")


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
            re.sub(r"(?<=github.io/awesome-agentic-ai-zh/)(?:en|zh-Hans)/(?=(?:about/)?$|examples/dinner/)", "", target)
            for target in targets if re.match(r"https?://", target)
            and "img.shields.io/badge/" not in target
        ]
    assert internal["zh-TW"] == internal["en"] == internal["zh-Hans"]
    assert external["zh-TW"] == external["en"] == external["zh-Hans"]
    rated = {
        locale: _rated_resource_links(text, HEADINGS[locale][4])
        for locale, text in texts.items()
    }
    assert rated["zh-TW"] == rated["en"] == rated["zh-Hans"]


PREVIOUS_TRACK_TITLES = {
    "zh-TW": ("路線-a{}直接用-ai-agent", "路線-b{}用-coding-agent-開發", "路線-c{}自己建一套-agentic-workflow"),
    "zh-Hans": ("路线-a{}直接用-ai-agent", "路线-b{}用-coding-agent-开发", "路线-c{}自己建一套-agentic-workflow"),
    "en": ("track-a{}use-an-ai-agent-directly", "track-b{}develop-with-a-coding-agent", "track-c{}build-your-own-agentic-workflow"),
}


@pytest.mark.parametrize("locale", PREVIOUS_TRACK_TITLES)
def test_links_to_the_previous_track_titles_still_land(locale: str) -> None:
    suffix = "" if locale == "zh-TW" else f".{locale}"
    # The contributor list has one page for all three languages.
    pages = ("index", "PROGRESS", "README") + (("CONTRIBUTORS",) if locale == "zh-TW" else ())
    for name in pages:
        text = (ROOT / f"{name}{suffix}.md").read_text(encoding="utf-8")
        for title in PREVIOUS_TRACK_TITLES[locale]:
            # GitHub starts the link with a hyphen where a title starts with a picture.
            link = "-" + title.format("-" if locale == "en" else "") if name == "README" else title.format("--")
            assert re.search(rf'<a id="{re.escape(link)}"></a>\n###? ', text), (name, link)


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
        r'<img class="course-symbol" src="resources/ui/course/[a-z-]+\.webp" width="28" height="28" align="absmiddle" alt=""> ',
        "", measured,
    )
    measured, aliases = re.subn(
        r'^<a id="-[^"]+"></a>\n(?=## )', "", measured, flags=re.MULTILINE,
    )
    # The previous names of the three tracks, on the line that already holds their older links.
    measured, track_aliases = re.subn(r'<a id="-[^"]+"></a>(?=\n### )', "", measured)
    assert track_aliases == 3
    # Eleven sections, three tracks, four shared steps, two optional chapters, two background
    # rows, the capstone line and three lines for visitors. The map test checks the ones in tables.
    assert (images, aliases) == (26, 9)
    # A row hides its table until a reader opens it. Its name counts, its tags do not.
    measured = _README_FOLD.sub(r"\1 \2\n", measured)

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
        # A term may open a sentence.
        assert required in text or required.capitalize() in text


def test_route_layout_accounting_preserves_text_formatting_and_url_targets() -> None:
    table = '<table><tr><th>Stage</th><th>Question</th><th>Outcome</th></tr><tr><td><strong>A2</strong> · <a href="tracks/cli/A2-cli-workflow.md">建立可重複流程</a></td><td>What next?</td><td>Save &amp; repeat</td></tr></table>'
    measured = _route_table_budget_text(table)
    assert measured == '| Stage | Question | Outcome |\n|---|---|---|\n| **A2** · [建立可重複流程](tracks/cli/A2-cli-workflow.md) | What next? | Save & repeat |'


@pytest.mark.parametrize("page", PAGES.values())
def test_homepage_route_tables_keep_names_and_complete_visible_fields(page: Path) -> None:
    visible = _without_details(_text(page))
    tables = re.findall(r'<div class="reader-route-table" role="region" tabindex="0" aria-label="[^"]+">\s*(<table.*?</table>)\s*</div>', visible, re.DOTALL)
    assert len(tables) == 6
    for index, (table, rows) in enumerate(zip(tables, (3, 4, 4, 6, 5, 6), strict=True)):
        # Keep each lesson's question and answer together on narrow GitHub views.
        assert len(re.findall(r'<th\b', table)) == 2
        if index == 0:
            actions = re.findall(r'<tr><td\b[^>]*><img[^>]+> <strong>[ABC]<br>[^<]+</strong></td><td>(.*?)</td></tr>', table)
            # C offers the first tool lesson and an optional programming primer.
            assert len(actions) == rows
            assert [action.count('<a href=') for action in actions] == [2, 1, 2]
            assert 'href="tracks/personal/A1-read-messages' in actions[0]
            assert 'href="tracks/cli/A1-cli-intro' in actions[1]
            assert 'href="resources/first-python' in actions[2] and "#developer-tools" in actions[2]
            assert 'href="stages/03-tool-use-and-hello-agent' in actions[2]
        assert len(re.findall(r'<tbody>.*?<tr>', table, re.DOTALL)) == 1
        assert len(re.findall(r'<tr>', table)) == rows + 1
        assert len(re.findall(r'<td\b', table)) == rows * 2
        assert '<th scope="col" width="31%">' in table
        # GitHub drops our styles. `nowrap` keeps a short Chinese name from losing its last character.
        assert table.count("<td nowrap>") == (0 if page == PAGES["en"] else (1, 1, 1, 3, 1, 1)[index])
        if index in (1, 2, 3, 4):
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
        "Anthropic · Claude Code", "Google Antigravity", "Gemini", "OpenAI", "DeepSeek", "Hermes Agent",
        "Meta Muse", "Grok Bot",
    ]
    assert repo_images == [
        "resources/ui/brands/claude.svg",
        "resources/ui/brands/antigravity.svg",
        "resources/ui/brands/gemini.svg",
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
        for role in ("researcher", "developer", "reading", "teacher", "knowledge-worker", "everyday-users"):
            assert text.count(_section_icon(role)[3:]) == 1
