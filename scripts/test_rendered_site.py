"""Regression tests for the post-build site contract."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest


ROOT = Path(__file__).resolve().parent.parent


def test_markdown_renderer_pin_matches_reader_ux_lock_and_runtime() -> None:
    import markdown

    requirements = (ROOT / "requirements-docs.txt").read_text(encoding="utf-8")
    reader_lock = (ROOT / "scripts" / "requirements-reader-ux.txt").read_text(
        encoding="utf-8"
    )
    pins = [line.strip() for line in requirements.splitlines() if line.startswith("Markdown==")]
    assert len(pins) == 1, "Pin the shared Markdown renderer used by PR, Pages and release builds"
    expected = pins[0].split("==", 1)[1]
    assert f"Markdown=={expected} \\" in reader_lock
    assert markdown.__version__ == expected


@pytest.mark.parametrize(
    "source,term",
    [
        ("**Context（上下文）**是這次能看到的資料。", "Context（上下文）"),
        ("**Context（上下文）**是这次能看到的资料。", "Context（上下文）"),
        ("先認識**記憶**，再決定要保存什麼。", "記憶"),
        ("先认识**记忆**，再决定要保存什么。", "记忆"),
        ("**Agent Memory** stores approved information.", "Agent Memory"),
    ],
)
@pytest.mark.parametrize("inside_details", [False, True])
def test_project_markdown_renders_adjacent_core_terms(
    tmp_path: Path, source: str, term: str, inside_details: bool
) -> None:
    import markdown
    from mkdocs.config import load_config

    config = load_config(str(ROOT / "mkdocs.yml"), docs_dir=str(tmp_path))
    if inside_details:
        source = '<details markdown="1">\n<summary>More</summary>\n\n' + source + "\n\n</details>"
    rendered = markdown.markdown(
        source,
        extensions=config["markdown_extensions"],
        extension_configs=config["mdx_configs"],
    )
    assert f"<strong>{term}</strong>" in rendered
    assert "**" not in rendered
    if inside_details:
        assert "<details>" in rendered
        assert "<details open" not in rendered


def _load(name: str):
    path = ROOT / "scripts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


audit = _load("check-rendered-site")
build_docs = _load("build-docs-tree")
hooks = _load("mkdocs_hooks")
SITE_URL = "https://example.test/docs/"


def _page(
    lang: str,
    *,
    href: str = "asset.txt",
    alternate_overrides: dict[str, str] | None = None,
) -> str:
    links = {
        "zh-TW": SITE_URL,
        "zh-Hans": SITE_URL + "zh-Hans/",
        "en": SITE_URL + "en/",
        "x-default": SITE_URL,
    }
    links.update(alternate_overrides or {})
    alternates = "".join(
        f'<link rel="alternate" hreflang="{item}" href="{destination}">'
        for item, destination in links.items()
    )
    return f'<html lang="{lang}"><head>{alternates}</head><body><a href="{href}">x</a></body></html>'


def _good_site(tmp_path: Path) -> Path:
    site = tmp_path / "site"
    for directory, lang in ((Path(), "zh-TW"), (Path("en"), "en"), (Path("zh-Hans"), "zh-Hans")):
        target = site / directory
        target.mkdir(parents=True)
        (target / "index.html").write_text(_page(lang), encoding="utf-8")
        (target / "asset.txt").write_text("ok", encoding="utf-8")
        search = target / "search"
        search.mkdir()
        (search / "search_index.json").write_text(json.dumps({"docs": []}), encoding="utf-8")
    return site


def test_good_rendered_site_passes(tmp_path: Path) -> None:
    assert audit.audit_site(
        _good_site(tmp_path), base_path="/docs/", site_url=SITE_URL
    ) == []


def test_visible_literal_markdown_emphasis_fails_but_code_is_allowed(
    tmp_path: Path,
) -> None:
    site = _good_site(tmp_path)
    broken = _page("zh-TW").replace(
        "</body>",
        "<p>**Context（上下文）**</p>"
        "<pre><code>**intentional example**</code></pre></body>",
    )
    (site / "index.html").write_text(broken, encoding="utf-8")

    problems = audit.audit_site(site, base_path="/docs/", site_url=SITE_URL)

    assert sum("visible literal Markdown emphasis" in item for item in problems) == 1


@pytest.mark.parametrize(
    "raw_markdown",
    (
        "- dash item",
        "+ plus item",
        "* star item",
        "1. ordered item",
        "1) ordered item",
        "# heading",
        "> quote",
        "[a link](asset.txt)",
        "Use `inline_code` here",
    ),
)
def test_unparsed_markdown_inside_details_fails(
    tmp_path: Path,
    raw_markdown: str,
) -> None:
    site = _good_site(tmp_path)
    broken = _page("zh-TW").replace(
        "</body>",
        "<details><summary>More</summary>\n"
        f"{raw_markdown}\n"
        "</details></body>",
    )
    (site / "index.html").write_text(broken, encoding="utf-8")

    problems = audit.audit_site(site, base_path="/docs/", site_url=SITE_URL)

    assert any("unparsed Markdown inside <details>" in item for item in problems)


def test_rendered_markdown_inside_details_passes(tmp_path: Path) -> None:
    site = _good_site(tmp_path)
    rendered = _page("zh-TW").replace(
        "</body>",
        "<details><summary>More</summary>"
        "<ul><li><strong>Bold item</strong> with <a href=\"asset.txt\">a link</a></li></ul>"
        "</details></body>",
    )
    (site / "index.html").write_text(rendered, encoding="utf-8")

    assert audit.audit_site(site, base_path="/docs/", site_url=SITE_URL) == []


def test_broken_link_and_wrong_language_fail(tmp_path: Path) -> None:
    site = _good_site(tmp_path)
    (site / "en" / "index.html").write_text(
        _page("zh", href="missing.txt"), encoding="utf-8"
    )
    problems = audit.audit_site(site, base_path="/docs/", site_url=SITE_URL)
    assert any("html lang" in item for item in problems)
    assert any("broken rendered target" in item for item in problems)


def test_maintainer_plan_cannot_enter_site_or_search(tmp_path: Path) -> None:
    site = _good_site(tmp_path)
    plan = site / "docs" / "plans" / "draft" / "index.html"
    plan.parent.mkdir(parents=True)
    plan.write_text(_page("zh-TW", href="../../../../asset.txt"), encoding="utf-8")
    search = site / "search" / "search_index.json"
    search.write_text(json.dumps({"docs": [{"location": "docs/plans/draft/"}]}), encoding="utf-8")
    problems = audit.audit_site(site, base_path="/docs/", site_url=SITE_URL)
    assert any("maintainer-only page" in item for item in problems)
    assert any("leaked into search" in item for item in problems)


def test_search_text_may_name_maintainer_files_without_publishing_them(tmp_path: Path) -> None:
    site = _good_site(tmp_path)
    search = site / "search" / "search_index.json"
    search.write_text(
        json.dumps(
            {
                "docs": [
                    {
                        "location": "CHANGELOG/",
                        "text": "Historical note about docs/TESTING_PLAN.md",
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    assert audit.audit_site(site, base_path="/docs/", site_url=SITE_URL) == []


def test_empty_site_and_missing_search_index_fail(tmp_path: Path) -> None:
    empty = tmp_path / "empty"
    empty.mkdir()
    assert any("no HTML pages" in item for item in audit.audit_site(empty))

    site = _good_site(tmp_path)
    for index in site.rglob("search_index.json"):
        index.unlink()
    problems = audit.audit_site(site, base_path="/docs/", site_url=SITE_URL)
    assert any("no search index" in item for item in problems)


def test_active_content_and_existing_escape_target_fail(tmp_path: Path) -> None:
    site = _good_site(tmp_path)
    (site / "index.html").write_text(
        _page("zh-TW", href="javascript:alert(1)"), encoding="utf-8"
    )
    problems = audit.audit_site(site, base_path="/docs/", site_url=SITE_URL)
    assert any("forbidden active-content" in item for item in problems)

    outside = tmp_path / "outside.txt"
    outside.write_text("not public", encoding="utf-8")
    (site / "index.html").write_text(
        _page("zh-TW", href="../outside.txt"), encoding="utf-8"
    )
    problems = audit.audit_site(site, base_path="/docs/", site_url=SITE_URL)
    assert any("escapes site root" in item for item in problems)


def test_dangerous_first_duplicate_href_cannot_hide_from_audit(tmp_path: Path) -> None:
    site = _good_site(tmp_path)
    unsafe = _page("zh-TW").replace(
        '<a href="asset.txt">',
        '<a href="javascript:alert(1)" href="#safe">',
    )
    (site / "index.html").write_text(unsafe, encoding="utf-8")

    problems = audit.audit_site(site, base_path="/docs/", site_url=SITE_URL)
    assert any("duplicate URL attribute on <a> href" in item for item in problems)
    assert any("forbidden active-content" in item for item in problems)


def test_hreflang_destination_and_x_default_must_match_page(tmp_path: Path) -> None:
    site = _good_site(tmp_path)
    (site / "index.html").write_text(
        _page(
            "zh-TW",
            alternate_overrides={
                "zh-Hans": SITE_URL + "en/",
                "x-default": "https://external.example/",
            },
        ),
        encoding="utf-8",
    )
    problems = audit.audit_site(site, base_path="/docs/", site_url=SITE_URL)
    assert any("hreflang 'zh-Hans'" in item for item in problems)
    assert any("hreflang 'x-default'" in item for item in problems)


def test_public_build_rejects_external_target_symlink(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = tmp_path / "repo"
    public = repo / "public"
    public.mkdir(parents=True)
    (repo / "index.md").write_text("# Home", encoding="utf-8")
    outside = tmp_path / "private.txt"
    outside.write_text("private", encoding="utf-8")
    try:
        (public / "escape.txt").symlink_to(outside)
    except (NotImplementedError, OSError) as exc:
        pytest.skip(f"symlinks unavailable: {exc}")

    monkeypatch.setattr(build_docs, "REPO", repo)
    monkeypatch.setattr(build_docs, "DEST", repo / "_build" / "docs")
    monkeypatch.setattr(build_docs, "CONTENT_DIRS", ["public"])
    monkeypatch.setattr(build_docs, "CONTENT_FILES", [])
    monkeypatch.setattr(build_docs, "ROOT_STEMS", ["index"])

    assert build_docs.main() == 1
    assert not build_docs.DEST.exists()


def test_hooks_strip_source_switcher_rewrite_links_and_add_metadata(tmp_path: Path) -> None:
    markdown = "# Title\n\n> **繁體中文** | [简体中文](./page.zh-Hans.md) | [English](./page.en.md)\n\nBody"
    assert "page.zh-Hans.md" not in hooks.strip_github_language_switcher(markdown)

    (tmp_path / "resources").mkdir()
    (tmp_path / "resources" / "guide.md").write_text("# guide", encoding="utf-8")
    rewritten = hooks.rewrite_local_html_links(
        '<a href="resources/guide.md">guide</a>',
        src_path="about.md",
        page_url="about/",
        repo_root=tmp_path,
    )
    assert 'href="../resources/guide/"' in rewritten

    (tmp_path / "CONTRIBUTORS.md").write_text("# contributors", encoding="utf-8")
    fallback = hooks.rewrite_local_html_links(
        '<a href="CONTRIBUTORS.en.md?view=full#people">contributors</a>',
        src_path="ROADMAP.en.md",
        page_url="en/ROADMAP/",
        repo_root=tmp_path,
    )
    assert 'href="../CONTRIBUTORS/?view=full#people"' in fallback

    output = hooks.add_locale_metadata(
        '<html lang="zh"><head></head><body></body></html>',
        src_path="stages/page.zh-Hans.md",
        site_url="https://example.test/docs/",
    )
    assert '<html lang="zh-Hans"' in output
    assert output.count('rel="alternate"') == 4


def test_hooks_keep_individual_language_badges() -> None:
    badges = (
        "[![繁體中文](badge.svg)](README.md)\n"
        "[![简体中文](badge.svg)](README.zh-Hans.md)\n"
        "[![English](badge.svg)](README.en.md)\n"
    )
    assert hooks.strip_github_language_switcher(badges) == badges


def test_only_theme_search_share_placeholder_is_sanitized() -> None:
    html = (
        '<a href="javascript:void(0)" data-md-component="search-share">share</a>'
        '<a href="javascript:alert(1)">unsafe</a>'
    )
    sanitized = hooks.sanitize_theme_placeholders(html)
    assert 'href="#" data-md-component="search-share"' in sanitized
    assert 'href="javascript:alert(1)"' in sanitized


def test_metadata_replaces_plugin_relative_alternates() -> None:
    plugin_links = "".join(
        f'<link rel="alternate" hreflang="{language}" href="{href}">'
        for language, href in (
            ("zh-TW", "./"),
            ("zh-Hans", "../zh-Hans/stages/page/"),
            ("en", "../en/stages/page/"),
        )
    )
    output = hooks.add_locale_metadata(
        f'<html lang="zh"><head>{plugin_links}</head><body></body></html>',
        src_path="stages/page.md",
        site_url=SITE_URL,
        page_url="stages/page/",
    )

    assert output.count('rel="alternate"') == 4
    assert 'hreflang="x-default"' in output
    assert 'href="./"' not in output
    assert f'href="{SITE_URL}stages/page/"' in output
    assert f'href="{SITE_URL}zh-Hans/stages/page/"' in output
    assert f'href="{SITE_URL}en/stages/page/"' in output


@pytest.mark.parametrize(
    ("page_url", "label"),
    [
        ("en/branches/DESIGN/", "Open full-size image"),
        ("zh-Hans/branches/DESIGN/", "打开原图"),
    ],
)
def test_diagram_caption_uses_rendered_fallback_locale(page_url: str, label: str) -> None:
    page = SimpleNamespace(
        url=page_url,
        file=SimpleNamespace(src_path="branches/DESIGN.md"),
    )
    rendered = hooks.on_page_content(
        '<p><img src="../../resources/diagrams/example.png" alt="map"></p>',
        page=page,
        config=None,
        files=None,
    )
    assert label in rendered


@pytest.mark.parametrize(
    ("stem", "suffix", "title", "subtitle"),
    [
        ("stages/07-multi-agent-production", "", "Stage 7 — Agent 上線工程：可測、可看", "可測、可看"),
        ("stages/07.5-advanced-agentic-concepts", ".zh-Hans", "Stage 7.5 — 进阶选择：看证据", "看证据"),
        ("stages/08-agent-interfaces", ".en", "Stage 8 — Agent Interfaces: Browser Use", "Browser Use"),
        ("tracks/cli/A2-cli-workflow", ".en", "A2 — Reuse a rule", None),
    ],
)
def test_chapter_heading_keeps_words_and_permalink(stem, suffix, title, subtitle):
    from xml.etree import ElementTree

    page = SimpleNamespace(url=f"{stem}/", file=SimpleNamespace(src_path=f"{stem}{suffix}.md"))
    html = f'<h1 id="lesson">{title}<a class="headerlink" href="#lesson">¶</a></h1>'
    root = ElementTree.fromstring(hooks.on_page_content(html, page=page, config=None, files=None))
    assert root.get("id") == "lesson" and root.find("a").get("href") == "#lesson"
    assert "".join(root.itertext()) == title + "¶"
    assert root.findtext('span[@class="aaz-chapter-number"]') == title.split(" — ")[0]
    assert root.findtext('span[@class="aaz-chapter-subtitle"]') == subtitle


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
@pytest.mark.parametrize(
    ("stem", "icon"),
    (
        ("stages/06-memory-rag", "memory"),
        ("stages/07.5-advanced-agentic-concepts", "reading"),
        ("tracks/cli/A2-cli-workflow", "workflow"),
        ("branches/for-researcher", "researcher"),
        ("index", None),
        ("examples/stage-6/README", None),
    ),
)
def test_reader_title_icon_preserves_heading_and_fragment(stem, suffix, icon):
    source = f"{stem}{suffix}.md"
    page = SimpleNamespace(url=f"{stem}/", file=SimpleNamespace(src_path=source))
    heading = '<h1 id="example">Title<a class="headerlink" href="#example">¶</a></h1>'
    rendered = hooks.on_page_content(heading, page=page, config=None, files=None)
    if icon is None:
        assert rendered == heading
    else:
        badge = f'<span class="aaz-glyph aaz-title-glyph aaz-glyph--{icon}" aria-hidden="true"></span>'
        assert rendered.replace(badge, "", 1) == heading
        assert rendered.startswith(f'<h1 id="example">{badge}')


@pytest.mark.parametrize(
    ("locale", "suffix", "definition", "exercise", "labels"),
    [
        ("zh-TW", "", "skillskillmd", "練習-2把重複流程做成-skill", ("認識 Skill", "動手做 Skill")),
        ("zh-Hans", ".zh-Hans", "skillskillmd", "练习-2把重复流程做成-skill", ("认识 Skill", "动手做 Skill")),
        ("en", ".en", "skill-skillmd", "exercise-2-turn-a-repeated-workflow-into-a-skill",
         ("Learn about Skills", "Build a Skill")),
    ],
)
def test_stage_5_cover_reuses_heading_and_links_to_local_fragments(
    locale, suffix, definition, exercise, labels
):
    stem = "stages/05-claude-code-ecosystem"
    prefix = "" if locale == "zh-TW" else f"{locale}/"
    page = SimpleNamespace(url=f"{prefix}{stem}/", file=SimpleNamespace(src_path=f"{stem}{suffix}.md"))
    opening = (
        '<h1 id="stage-5">Stage 5 — Claude Code ⭐⭐<a href="#stage-5">¶</a></h1>\n'
        '<!-- freshness marker -->\n'
    )
    lead = "<p><strong>Claude Code</strong> uses files.</p>"
    body = f'<h2>Goals</h2><h3 id="{definition}">Skill</h3><h3 id="{exercise}">Exercise</h3>'

    rendered = hooks.on_page_content(opening + lead + body, page=page, config=None, files=None)

    assert rendered.count("<h1 ") == 1
    assert 'id="stage-5"' in rendered
    assert 'class="aaz-stage-cover__number">Stage 5 <span class="aaz-stage-cover__rating">⭐⭐</span></span>' in rendered
    assert rendered.count("⭐⭐") == 1
    assert 'href="#stage-5">¶</a></h1>\n<!-- freshness marker -->\n' + lead in rendered
    assert f'src="{"../" * (3 if prefix else 2)}resources/ui/brands/claude.svg" alt=""' in rendered
    assert f'<a href="#{definition}">{labels[0]}</a>' in rendered
    assert f'<a href="#{exercise}">{labels[1]}</a>' in rendered
    assert rendered.endswith('</header>' + body)
    without_exercise = hooks.on_page_content(
        opening + lead + f'<h3 id="{definition}">Skill</h3>', page=page, config=None, files=None
    )
    assert 'class="aaz-stage-cover"' not in without_exercise


@pytest.mark.parametrize(
    ("path", "url", "prefix"),
    [
        ("index.md", "", ""),
        ("about.zh-Hans.md", "zh-Hans/about/", "../../"),
        ("index.en.md", "en/", "../"),
    ],
)
def test_local_brand_assets_follow_the_site_url(path, url, prefix):
    page = SimpleNamespace(url=url, file=SimpleNamespace(src_path=path))
    raw = (
        '<ul class="aaz-brand-links" role="list"><li><a href="https://openai.com/codex/">'
        '<picture><source media="(prefers-color-scheme: dark)" '
        'srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" '
        'src="resources/ui/brands/openai.svg" alt=""></picture> <strong>OpenAI</strong>'
        '</a></li></ul>'
    )

    result = hooks.on_page_content(raw, page=page, config=None, files=None)

    assert f'srcset="{prefix}resources/ui/brands/openai-dark.svg"' in result
    assert f'src="{prefix}resources/ui/brands/openai.svg"' in result
    assert 'href="https://openai.com/codex/"' in result


@pytest.mark.parametrize(
    ("path", "url", "asset", "relative_prefix"),
    [
        ("about.md", "about/", "muse.webp", "../"),
        ("about.en.md", "en/about/", "grok-bot.png", "../../"),
        ("branches/for-everyday-users.md", "branches/for-everyday-users/", "grok-bot.png", "../../"),
        ("stages/01-llm-basics.zh-Hans.md", "zh-Hans/stages/01-llm-basics/", "grok.png", "../../../"),
        ("stages/01-llm-basics.en.md", "en/stages/01-llm-basics/", "claude.svg", "../../../"),
    ],
)
def test_brand_assets_in_body_follow_nested_site_urls(path, url, asset, relative_prefix):
    page = SimpleNamespace(url=url, file=SimpleNamespace(src_path=path))
    markdown_prefix = "../" if "/" in path else ""
    raw = f'<p><img src="{markdown_prefix}resources/ui/brands/{asset}" alt=""></p>'

    result = hooks.on_page_content(raw, page=page, config=None, files=None)

    assert f'src="{relative_prefix}resources/ui/brands/{asset}"' in result


@pytest.mark.parametrize("locale,suffix,prefix", [
    ("zh-TW", "", ""), ("zh-Hans", ".zh-Hans", "zh-Hans/"), ("en", ".en", "en/"),
])
def test_capstone_downloads_use_site_assets(tmp_path, locale, suffix, prefix):
    from urllib.parse import urljoin

    folder = "examples/capstone/quotation-review/"
    for target in [f"skills/{locale}.zip", f"materials/{locale}.zip",
                   f"materials/{locale}/batch-1/E10.txt", "SKILL.md"]:
        asset = tmp_path / folder / target
        asset.parent.mkdir(parents=True, exist_ok=True)
        asset.write_text("fixture", encoding="utf-8")
        page = prefix + folder
        link = hooks.rewrite_local_html_links(
            f'<a href="{target}">file</a>',
            src_path=folder + f"README{suffix}.md", page_url=page, repo_root=tmp_path,
        )
        href = link.split('"')[1]
        if target == "SKILL.md":
            assert href == hooks._GITHUB_BLOB_ROOT + folder + target
        else:
            base = "https://example.org/docs/"
            assert urljoin(base + page, href) == base + folder + target


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_model_reference_uses_native_fragment_navigation(suffix: str) -> None:
    page = SimpleNamespace(
        url="stages/01-llm-basics/",
        file=SimpleNamespace(src_path=f"stages/01-llm-basics{suffix}.md"),
    )
    jump = '<a href="#user-content-model-reference">Models</a>'
    next_link = '<a href="../02-prompt-engineering/">Next</a>'
    rendered = hooks.on_page_content(jump + next_link, page=page, config=None, files=None)
    assert '<a href="#user-content-model-reference" target="_self">Models</a>' in rendered
    assert next_link in rendered


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
@pytest.mark.parametrize(
    "lesson,fragment",
    [
        ("tracks/cli/A1-cli-intro", "practice-copy"),
        ("tracks/cli/A2-cli-workflow", "style-practice"),
        ("stages/05-claude-code-ecosystem", "track-a-practice"),
        ("tracks/cli/A3-cli-production", "cli-10"),
    ],
)
def test_track_a_repeat_jumps_use_native_navigation(
    suffix: str, lesson: str, fragment: str
) -> None:
    page = SimpleNamespace(
        url=f"{lesson}/",
        file=SimpleNamespace(src_path=f"{lesson}{suffix}.md"),
    )
    jump = f'<a href="#{fragment}">Try it</a>'
    other = (
        '<a href="../next/#go">Next</a><a href="#keep" target="_blank">Keep</a>'
        '<h2 id="section">Section<a href="#section">¶</a></h2>'
    )
    rendered = hooks.on_page_content(jump + other, page=page, config=None, files=None)
    assert f'<a href="#{fragment}" target="_self">Try it</a>' in rendered
    assert other in rendered


@pytest.mark.parametrize("prefix", ("", "en/", "zh-Hans/"))
def test_tracks_b_and_c_pass_through_the_shared_page(prefix: str) -> None:
    def page(path):
        return SimpleNamespace(url=prefix + path + "/", title=path, is_link=False,
                               file=SimpleNamespace(src_uri=path + ".md"),
                               previous_page=None, next_page=None)

    b3, b4, b5 = (page(path) for path in (
        "tracks/cli/A2-cli-workflow", "stages/05-claude-code-ecosystem", "tracks/cli/A3-cli-production"))
    c3, c4 = page("stages/04-agent-frameworks"), page("stages/07-multi-agent-production")
    shared, security, project = (page(path) for path in (
        "stages/harness-and-loop", "resources/agent-security", "CAPSTONE"))
    track_b, track_c = SimpleNamespace(children=[b3, b4, b5]), SimpleNamespace(children=[c3, c4])
    for item in track_b.children:
        item.parent = track_b
    for item in track_c.children:
        item.parent = track_c
    nav = SimpleNamespace(pages=[b3, b4, b5, c3, c4, shared, security, project])
    for current, following in zip(nav.pages, nav.pages[1:]):
        current.next_page, following.previous_page = following, current
    for _ in range(2):
        hooks.on_nav(nav, config={}, files=[])
    assert b3.next_page is b4 and b4.previous_page is b3
    for before, after, track in ((b4, b5, track_b), (c3, c4, track_c)):
        assert before.next_page is shared and after.previous_page is shared
        urls = [item.url for item in track.children]
        assert urls[urls.index(before.url):] == [before.url, shared.url, after.url]
    assert b5.next_page.url == project.url + "#track-a-project"
    assert b5.next_page.title == {"": "結業專題", "en/": "Capstone", "zh-Hans/": "结业专题"}[prefix]
    # The shared page has two possible next lessons. Its text links to both.
    assert shared.previous_page is None and shared.next_page is None
    assert len(nav.pages) == 8


@pytest.mark.parametrize("prefix", ("", "en/", "zh-Hans/"))
def test_core_footers_keep_optional_lessons_in_the_sidebar(prefix: str) -> None:
    paths = [
        "stages/01-llm-basics", "resources/model-training-guide", "stages/02-prompt-engineering",
        "stages/tools-and-skills", "branches/for-everyday-users", "tracks/cli/A1-cli-intro",
        "stages/03-tool-use-and-hello-agent", "stages/06-memory-rag", "resources/advanced-rag",
        "resources/agent-memory", "stages/04-agent-frameworks", "stages/07-multi-agent-production",
        "stages/08-agent-interfaces", "branches/for-researcher", "CAPSTONE",
    ]
    pages = [SimpleNamespace(url=prefix + path + "/", file=SimpleNamespace(src_uri=path + ".md"))
             for path in paths]
    for current, following in zip(pages, pages[1:]):
        current.next_page = following
        following.previous_page = current
    nav = SimpleNamespace(pages=pages.copy())
    hooks.on_nav(nav, config={}, files=[])
    (one, training, two, skills, track_a, b1, c1, c2, rag, memory, c3, c4,
     web, researcher, project) = pages
    assert nav.pages == pages
    assert one.next_page is two and two.previous_page is one
    assert two.next_page is skills and skills.next_page is track_a
    # Track A ends at the capstone, not at the first lesson of the coding track.
    assert track_a.next_page.url == project.url + "#track-a-project"
    assert b1.previous_page is skills and c1.previous_page is skills
    assert c1.next_page is c2 and c2.next_page is c3 and c3.previous_page is c2
    assert c4.next_page is web and web.previous_page is c4 and web.next_page is project
    assert training.next_page is two and rag.next_page is memory and memory.next_page is c3
    assert researcher.next_page is project
