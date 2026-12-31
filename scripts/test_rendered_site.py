"""Regression tests for the post-build site contract."""

from __future__ import annotations

import importlib.util
import json
import re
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


THEME_SEARCH = "search.0a1b2c3d.min.js"


def _page(
    lang: str,
    *,
    href: str = "asset.txt",
    picture: str | None = None,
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
    if picture is None:
        picture = links.get(lang, SITE_URL) + audit.SHARE_PICTURE
    share = f'<meta property="og:image" content="{picture}">'
    up = "" if lang == "zh-TW" else "../"
    settings = json.dumps({"base": ".", "search": f"{up}assets/javascripts/workers/{THEME_SEARCH}"})
    settings = f'<script id="__config" type="application/json">{settings}</script>'
    return (
        f'<html lang="{lang}"><head>{alternates}{share}</head>'
        f'<body><a href="{href}">x</a>{hooks.search_one_language(settings, locale=lang)}</body></html>'
    )


def _good_site(tmp_path: Path) -> Path:
    site = tmp_path / "site"
    workers = site / "assets/javascripts/workers"
    workers.mkdir(parents=True)
    for name in (THEME_SEARCH, "search-one-language.js"):
        (workers / name).write_text("", encoding="utf-8")
    for directory, lang in ((Path(), "zh-TW"), (Path("en"), "en"), (Path("zh-Hans"), "zh-Hans")):
        target = site / directory
        target.mkdir(parents=True, exist_ok=True)
        (target / "index.html").write_text(_page(lang), encoding="utf-8")
        (target / "asset.txt").write_text("ok", encoding="utf-8")
        (target / audit.SHARE_PICTURE).parent.mkdir(parents=True)
        (target / audit.SHARE_PICTURE).write_text("ok", encoding="utf-8")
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


@pytest.mark.parametrize("broken", [
    '<p>**<span class="aaz-name">Stage 3</span> 的重點**</p>',
    "<p>**先讀這裡，<wbr>再往下**</p>",
    "<p>這是一段文字：\n1.\u00a0先做第一件事</p>",
    '<details><summary>更多</summary>看 [<span class="aaz-name">Stage 3</span> 的例子](glossary.md)。</details>',
])
def test_a_line_break_helper_does_not_hide_a_mistake_from_the_audit(tmp_path: Path, broken: str) -> None:
    site = _good_site(tmp_path)
    (site / "index.html").write_text(_page("zh-TW").replace("</body>", broken + "</body>"), encoding="utf-8")
    assert len(audit.audit_site(site, base_path="/docs/", site_url=SITE_URL)) == 1


@pytest.mark.parametrize(
    ("body", "count"),
    (
        ("<p>先做兩件事：\n1. 打開檔案\n2. 存檔</p>", 1),
        ("<p><strong>接著讀</strong>\n- <a href=\"asset.txt\">教材</a></p>", 1),
        ("<p>價目表\n| 項目 | 價格 |</p>", 1),
        ("<p>先做兩件事：</p>\n<ol><li>打開檔案</li><li>存檔</li></ol>", 0),
        ("<p>溫度是\n-5 度</p>", 0),
        ("<pre><code>清單\n- 蛋\n- 番茄</code></pre>", 0),
    ),
)
def test_list_stuck_to_the_paragraph_above_fails(
    tmp_path: Path, body: str, count: int
) -> None:
    site = _good_site(tmp_path)
    page = _page("zh-TW").replace("</body>", f"{body}</body>")
    (site / "index.html").write_text(page, encoding="utf-8")

    problems = audit.audit_site(site, base_path="/docs/", site_url=SITE_URL)

    assert sum("add a blank line in the source" in item for item in problems) == count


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


def test_only_an_author_block_is_searched_for_unparsed_markdown(tmp_path: Path) -> None:
    site = _good_site(tmp_path)
    section = (
        '<details class="aaz-fold aaz-fold--2"><summary><h2>3. 比較報價</h2></summary>'
        "<p>1. 先看單價</p>{}</details>"
    )
    page = _page("zh-TW")

    # The build folded this section after Markdown was rendered. Its numbers are plain text.
    (site / "index.html").write_text(page.replace("</body>", section.format("") + "</body>"), encoding="utf-8")
    assert audit.audit_site(site, base_path="/docs/", site_url=SITE_URL) == []

    author_block = "<details><summary>More</summary>\n- dash item\n</details>"
    (site / "index.html").write_text(
        page.replace("</body>", section.format(author_block) + "</body>"), encoding="utf-8"
    )
    problems = audit.audit_site(site, base_path="/docs/", site_url=SITE_URL)
    assert len(problems) == 1 and "unparsed Markdown inside <details>: '- dash item'" in problems[0]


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


@pytest.mark.parametrize(
    "picture",
    [
        "",
        audit.SHARE_PICTURE,
        SITE_URL + audit.SHARE_PICTURE,  # the Traditional Chinese one
        SITE_URL + "resources/ui/social/social-preview.en.png",  # its name in the repository
    ],
)
def test_every_page_shares_the_picture_of_its_own_language(tmp_path: Path, picture: str) -> None:
    site = _good_site(tmp_path)
    (site / "en" / "index.html").write_text(_page("en", picture=picture), encoding="utf-8")
    problems = audit.audit_site(site, base_path="/docs/", site_url=SITE_URL)
    assert len(problems) == 1 and f"share picture is {picture!r}" in problems[0]


def test_a_share_picture_must_be_in_the_site(tmp_path: Path) -> None:
    site = _good_site(tmp_path)
    (site / "en" / audit.SHARE_PICTURE).unlink()
    problems = audit.audit_site(site, base_path="/docs/", site_url=SITE_URL)
    assert len(problems) == 1 and "share picture is not in the site" in problems[0]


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


@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
def test_site_copy_of_the_readme_does_not_send_readers_to_the_site(suffix: str) -> None:
    from types import SimpleNamespace

    root = Path(__file__).resolve().parents[1]
    source = (root / f"README{suffix}.md").read_text(encoding="utf-8")
    page = SimpleNamespace(file=SimpleNamespace(src_path=f"about{suffix}.md"))
    copy = hooks.on_page_markdown(source, page=page, config=None, files=None)
    pointers = [line for line in source.splitlines() if line.startswith("> ")]
    newcomers, site_link, examples = pointers
    assert newcomers in copy, "a first exercise helps readers of both"
    assert site_link not in copy, "this line only helps GitHub visitors"
    assert examples in copy, "the runnable examples help readers of both"
    # Every other page keeps its links to the site.
    other = SimpleNamespace(file=SimpleNamespace(src_path=f"stages/page{suffix}.md"))
    assert site_link in hooks.on_page_markdown(source, page=other, config=None, files=None)


@pytest.mark.parametrize(
    ("page_url", "src", "served"),
    [
        ("about/", "examples/dinner/screens/B2.png", "../examples/dinner/screens/B2.png"),
        ("en/about/", "examples/dinner/screens/B2.en.png", "../examples/dinner/screens/B2.png"),
        ("zh-Hans/", "examples/dinner/screens/B2.zh-Hans.png", "examples/dinner/screens/B2.png"),
        ("en/about/", "resources/ui/course/goal.webp", "../../resources/ui/course/goal.webp"),
    ],
)
def test_pictures_in_raw_html_point_at_the_published_file(page_url: str, src: str, served: str) -> None:
    from types import SimpleNamespace

    page = SimpleNamespace(url=page_url, file=SimpleNamespace(src_path="notes.txt"))
    html = hooks.on_page_content(f'<p><img src="{src}" alt=""></p>', page=page, config=None, files=None)
    assert f'src="{served}"' in html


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
        ("stages/07-multi-agent-production", "", "C4 — Agent 上線工程：可測、可看", "可測、可看"),
        ("stages/07.5-advanced-agentic-concepts", ".zh-Hans", "B、C 选修 — 进阶设计：多加一步", "多加一步"),
        ("stages/08-agent-interfaces", ".en", "Optional chapter — Agent Interfaces: Browser Use", "Browser Use"),
        ("stages/review-and-trim", ".en", "Shared by B and C — Your model got better", None),
        ("stages/02-prompt-engineering", "", "Stage 2 — 提示詞設計", None),
        ("tracks/cli/A2-cli-workflow", ".en", "B2 — Reuse a rule", None),
    ],
)
def test_chapter_heading_keeps_words_and_permalink(stem, suffix, title, subtitle):
    from xml.etree import ElementTree

    page = SimpleNamespace(url=f"{stem}/", file=SimpleNamespace(src_path=f"{stem}{suffix}.md"))
    html = f'<h1 id="lesson">{title}<a class="headerlink" href="#lesson">¶</a></h1>'
    html = hooks.on_page_content(html, page=page, config=None, files=None).replace("<wbr>", "")
    root = ElementTree.fromstring(html)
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
        ("tracks/cli/A2-cli-workflow", "reading"),
        ("stages/05-claude-code-ecosystem", "integrate"),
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


def test_every_title_icon_is_on_disk_and_matches_the_home_page_map():
    home = (ROOT / "index.md").read_text(encoding="utf-8")
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf-8")
    for stem, icon in hooks._PAGE_TITLE_ICONS.items():
        assert (ROOT / f"resources/ui/course/{icon}.webp").exists(), stem
        assert f".aaz-glyph--{icon} {{" in css, stem
        if stem.startswith(("stages/", "tracks/")):
            on_map = re.search(rf'<li><a href="{re.escape(stem)}\.md"[^>]*><span class="aaz-glyph aaz-glyph--([a-z-]+)"', home)
            assert on_map is None or on_map[1] == icon, stem


def test_track_tabs_are_short_and_keep_the_full_name_as_a_tooltip():
    tab = '<a href="../x/" class="md-tabs__link">\n  {}\n</a>'
    for full, short, rest in (
        ("路線 B — 用 Coding Agent", "路線 B", "用 Coding Agent"),
        ("路线 C — 自己做 Agent", "路线 C", "自己做 Agent"),
        ("Track A — Use a personal agent", "Track A", "Use a personal agent"),
    ):
        assert hooks.shorten_track_tabs(tab.format(full)) == tab.format(short).replace(
            'class="md-tabs__link"', f'class="md-tabs__link" title="{rest}"'
        )
    # Other tabs and the sidebar are left alone.
    for other in (tab.format("B、C 共用"), '<span class="md-ellipsis">路線 B — 用 Coding Agent</span>'):
        assert hooks.shorten_track_tabs(other) == other


@pytest.mark.parametrize(
    ("locale", "name"),
    [("zh-TW", None), ("en", "shopping-list.en.zip"), ("zh-Hans", "shopping-list.zh-Hans.zip")],
)
@pytest.mark.parametrize("kit", ("shopping-list", "ledger"))
def test_translated_practice_kits_keep_their_source_name_when_saved(locale, name, kit):
    if name:
        name = name.replace("shopping-list", kit)
    # The multilingual build strips the locale suffix from the URL.
    link = f'<a href="../../../examples/{kit}/{kit}.zip">kit</a>'
    other = '<a href="../examples/capstone/quotation-review/materials/en.zip">kit</a>'
    saved = hooks.name_kit_downloads(link + other, locale=locale)
    assert saved.endswith(other)
    assert (f'.zip" download="{name}">' in saved) if name else saved == link + other
    if name:
        assert (ROOT / "examples" / kit / name).is_file()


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


@pytest.mark.parametrize("code,expected", [
    # A command wraps at its spaces, and each flag or file name stays whole.
    ("git restore --staged a-b.txt",
     'git restore <span class="aaz-code-word">--staged</span> <span class="aaz-code-word">a-b.txt</span>'),
    ("&#39;--&#39;", '<span class="aaz-code-word">&#39;--&#39;</span>'),
    # A word on its own stays whole in a narrow column. Long paths must still fit on a phone.
    ("docx", '<span class="aaz-code-word">docx</span>'),
    ("NOASSERTION（上游未提供", "NOASSERTION（上游未提供"),
    ("@modelcontextprotocol/server-filesystem@2.5.0", "@modelcontextprotocol/server-filesystem@2.5.0"),
])
def test_short_inline_code_never_breaks_inside_a_word(code, expected):
    assert hooks.keep_code_words_whole(f"<p><code>{code}</code></p>") == f"<p><code>{expected}</code></p>"
    block = f"<pre><span></span><code>{code}</code></pre>"
    assert hooks.keep_code_words_whole(block) == block


@pytest.mark.parametrize("text,expected", [
    ("說出第 4 行的錯", "說出第\u00a04\u00a0行的錯"),
    ("從 100 句話找出 5 句", "從 100\u00a0句話找出 5\u00a0句"),
    ("約 1,000 行", "約 1,000\u00a0行"),
    ("再做一次第 ③ 步", "再做一次第\u00a0③\u00a0步"),
    ("about 4 GB, in 2 hours", "about 4\u00a0GB, in 2\u00a0hours"),
    ("查核日 2026-12-22 UTC。", '查核日 <span class="aaz-date">2026-12-22 UTC</span>。'),
    ("2026-04 已封存", '<span class="aaz-date">2026-04</span>\u00a0已封存'),
    ("先看 ⭐⭐⭐⭐ 的", '先看 <span class="aaz-whole">⭐⭐⭐⭐</span> 的'),
    # Prices wrap after a slash, and a separator dot stays with the words before it.
    ("US$0.105/$0.0125/$0.30", "US$0.105/<wbr>$0.0125/<wbr>$0.30"),
    ("上一站 · 路線 B", '上一站\u00a0· <span class="aaz-name">路線 B</span>'),
    ("Planner/Generator and CI/CD", "Planner/<wbr>Generator and CI/CD"),
    # A station code, a version and an English word that is not a unit keep their ordinary space.
    ("A1 交代事情", "A1 交代事情"),
    ("v2.5 版", "v2.5 版"),
    ("about 4 lines", "about 4 lines"),
])
def test_a_number_stays_on_the_line_of_its_unit(text, expected):
    assert hooks.keep_numbers_with_units(f"<p>{text}</p>") == f"<p>{expected}</p>"
    # Commands and attributes must be copied exactly as written.
    for untouched in (
        f"<pre><code>{text}</code></pre>",
        f"<code>{text}</code>",
        f'<img alt="{text}">',
        f'<img alt="A > B {text}">',
        f"<!-- A > B {text} -->",
        f"<svg><title>{text}</title><text>{text}</text></svg>",
    ):
        assert hooks.keep_numbers_with_units(untouched) == untouched


@pytest.mark.parametrize("cell,kept", [
    ('<th scope="col">推薦度</th>', True),
    ('<th scope="col">什麼時候再用</th>', True),
    ('<th scope="row">本機模型</th>', True),
    ("<tr><td>研究人員</td>", True),
    ("<tr><td>Environment</td>", True),
    ("<tr><td>Prompt 範本</td>", True),
    # Later cells, cells with markup and longer labels without a listed word wrap as usual.
    ('<th scope="col">在這一頁會怎麼用</th>', False),
    ('<th scope="row">查資料和記偏好</th>', False),
    ("<tr><td><strong>研究</strong></td>", False),
    ("<td>推薦度</td>", False),
    # The cells after a label: a few words, or one short link.
    ("<tr><td><strong>目標</strong></td>\n<td>想完成什麼？</td>", True),
    ('<th scope="row"><b>Claude</b></th><td><a href="x">Stage 3 記憶</a></td>', True),
    ("<tr><td><strong>目標</strong></td>\n<td>規劃東京五天四夜的行程。</td>", False),
])
def test_a_short_table_label_stays_on_one_line(cell, kept):
    result = hooks.keep_short_labels_whole(cell)
    assert (result != cell) is kept
    assert re.sub(r'<span class="aaz-whole">|</span>', "", result) == cell


def test_no_heading_line_starts_with_a_dash_or_a_slash():
    tidy = hooks.keep_heading_marks_on_their_line
    assert tidy('<h1 id="a — b">Cookbook — 15 個範例</h1>') == '<h1 id="a — b">Cookbook\u00a0— 15 個範例</h1>'
    assert '<span class="aaz-whole">Approval／</span>Recovery' in tidy("<h3>Eval → Approval／Recovery</h3>")
    assert tidy("<p>先看 — 再做</p>") == "<p>先看 — 再做</p>"
    # A product name stays whole too, until the screen is too small for it.
    assert tidy("<h3>問 Claude Code 的功能</h3>") == '<h3>問 <span class="aaz-name">Claude Code</span> 的功能</h3>'
    # An icon or a command in front does not switch this off. Code stays as written.
    assert tidy("<h1><span></span>路線 A：用 Personal Agent，把小事交給它</h1>") == (
        '<h1><span></span>路線 A：<span class="aaz-name">用 Personal Agent</span>，把小事交給它</h1>'
    )
    # 使用 is one word, so only the name after it is kept whole.
    assert '使用 <span class="aaz-name">Claude Code</span>' in tidy("<h3>使用 Claude Code</h3>")
    assert tidy("<h3><code>a — b</code> — 說明</h3>") == "<h3><code>a — b</code>\u00a0— 說明</h3>"


def test_a_long_chinese_title_breaks_between_phrases():
    def phrases(title, tag="h2"):
        html = hooks.break_titles_between_phrases(f"<{tag}>{title}</{tag}>")
        assert html.replace("<wbr>", "") == f"<{tag}>{title}</{tag}>"
        return re.sub(r"</?(?:h2|summary|p)>", "", html).split("<wbr>")

    assert phrases("深讀時才需要的證據與失敗案例") == ["深讀時才需要的", "證據", "與失敗案例"]
    assert phrases("模型训练与调整选修指南") == ["模型训练", "与调整选修指南"]
    assert phrases("怎麼放心讓助手自己做？") == ["怎麼放心", "讓助手自己做？"]
    assert phrases("把會議紀錄整理成待辦清單") == ["把會議紀錄", "整理成待辦清單"]
    assert phrases("接上家人的食譜，只能讀（練習）") == ["接上家人的食譜，", "只能讀", "（練習）"]
    assert phrases("先讓另一個檢查者照規則挑錯") == ["先讓另一個檢查者", "照規則挑錯"]
    assert phrases("替角色頁補更多真實例子") == ["替角色頁補更多", "真實例子"]
    # A closing bracket never starts a line. After … in running words, a line may still end.
    assert phrases("Dev collaboration (GitHub / Slack…)") == ["Dev collaboration (GitHub / Slack…)"]
    assert phrases("先試一次…再說") == ["先試一次…", "再說"]
    assert phrases("先準備一封信和一列資料") == ["先準備一封信", "和一列資料"]
    assert phrases("讓助手操作網頁和電腦") == ["讓助手操作網頁", "和電腦"]
    assert phrases("先確認你有哪些子助手可用") == ["先確認你有", "哪些子助手可用"]
    # 和 and 寫成 inside a longer word stay whole: 和平, 溫和, 改寫成.
    assert phrases("讓團隊和平共處的規則") == ["讓團隊和平共處的規則"]
    assert phrases("讓語氣保持溫和的三個方法") == ["讓語氣保持溫和的", "三個方法"]
    assert phrases("把這段話改寫成三點") == ["把這段話改寫成三點"]
    assert phrases("哪些步驟能交給助手幫忙？", "summary") == ["哪些步驟能交給", "助手幫忙？"]
    # Short titles, 目的, code and running text stay as they are.
    for title, tag in (
        ("你的助手", "h2"),
        ("先說清楚目的是什麼", "h2"),
        ("<code>深讀時才需要的證據</code>", "h2"),
        ("深讀時才需要的證據與失敗案例", "p"),
    ):
        assert phrases(title, tag) == [title]


def test_a_longer_table_label_only_breaks_between_words():
    def words(label):
        html = hooks.keep_short_labels_whole(f'<th scope="rowgroup">{label}</th>')
        return re.sub("<[^>]+>", "", re.sub(r'<span class="aaz-whole">(.*?)</span>', r"[\1]", html))

    assert words("官方模型生態") == "[官方][模型][生態]"
    assert words("知识工作空间") == "[知识][工作][空间]"
    # The slash stays at the end of the line above.
    assert words("為什麼推薦／備註") == "為什麼[推薦／]備註"
    # A long English pair must not push the last column off the page.
    assert "Framework/<wbr>Workflow" in hooks.keep_short_labels_whole("<th>Framework/Workflow</th>")


@pytest.mark.parametrize("text,kept", [
    ("先讀 Stage 0–3 再選", "Stage 0–3"),
    ("Finish Stages 0–3 first", "Stages 0–3"),
    ("看 B1–B5 各章", "B1–B5"),
    ("打開 5.1–5.8 的入口", "5.1–5.8"),
    ("約 19:00–20:00 吃飯", "19:00–20:00"),
    ("回到 Stage 3，再做一次", "Stage 3"),
    ("想改專案，走路線 B、C", "路線 B"),
    ("Try Track A first", "Track A"),
    ("回到 C1 練習 2。", "練習 2"),
    ("回到 C1 练习 2。", "练习 2"),
    ("Go back to Exercise 2.", "Exercise 2"),
    ("Run core exercise 3 first", "exercise 3"),
    # A version, a longer number and the big chapter number above a title are left alone.
    ("v1.2–3 的說明", None),
    ("Stage 30", None),
    ('<span class="aaz-chapter-number">Stage 2</span>', None),
])
def test_a_station_a_track_or_a_range_of_hours_stays_on_one_line(text, kept):
    html = hooks.keep_numbers_with_units(f"<p>{text}</p>").replace("\u00a0", " ")
    assert re.findall(r'<span class="aaz-name">(.*?)</span>', html) == ([kept] if kept else [])
    assert re.sub("<[^>]+>", "", html) == re.sub("<[^>]+>", "", text)


def test_the_last_line_of_a_chinese_paragraph_never_holds_one_character():
    whole = '<span class="aaz-whole">{}</span>'.format
    keep = hooks.keep_last_two_characters_together
    for source, *last in (
        ("<p>看看 Agent Loop 怎麼停止。</p>", "停止。"),
        ("<li><strong>先看錯題</strong>。</li>", "錯題"),
        ("<li>先做這三件事\n<ul><li>a</li></ul></li>", "件事"),
        ('<td>看<a href="x">下一頁</a></td>', "一頁"),
        ("<p>第一句。<br>第二句</p>", "一句。", "二句"),
        ("<p>回到「練習一」的</p>", "一」的"),
        ("<td>Haiku（便宜）</td>", "便宜）"),
        ('<li><a href="x">一條會換行的長連結名在這裡</a></li>', "這裡"),
        ('<td>OpenAI<br /><a href="x">規則檔當目錄</a></td>', "目錄"),
        ('<td style="text-align: left;"><a href="x">B1 — 改一行，再還原</a></td>', "還原"),
    ):
        html = keep(source)
        assert re.findall(r'<span class="aaz-whole">(.*?)</span>', html) == last
        assert re.sub(r"</?span[^>]*>", "", html) == source
    # One character after a command or an English word goes to the next line together with it.
    assert keep("<li>你可能不在 <code>shopping-list</code> 裡。</li>") == (
        "<li>你可能不在 <code>shopping-list</code>\u00a0裡。</li>"
    )
    # Labels that already stay whole, buttons, code, headings and English are left alone.
    for untouched in (
        "<th>" + whole("推薦度") + "</th>",
        '<li><a href="#six">六步練習</a></li>',
        '<p><a href="map/">看地圖</a>\n<a href="plan/">請 AI 陪你練</a></p>',
        '<figcaption><span>左右滑動</span><a href="x.png">開啟原圖（新分頁）</a></figcaption>',
        "<p>執行 <code>停止</code></p>",
        "<pre><code># 停止</code></pre>",
        "<h2>怎麼停止</h2>",
        "<p>How the loop stops.</p>",
        "<p>第一句，後面還有 <em>stop</em></p>",
    ):
        assert keep(untouched) == untouched


def test_every_page_goes_through_the_last_line_rule():
    page = SimpleNamespace(url="resources/glossary/", file=SimpleNamespace(src_path="resources/glossary.md"))
    html = hooks.on_page_content("<p>看看 Agent Loop 怎麼停止。</p>", page=page, config=None, files=None)
    assert html == '<p>看看 Agent Loop 怎麼<span class="aaz-whole">停止。</span></p>'


def test_a_link_keeps_its_underline_when_its_words_are_held_together():
    # A navigation card is a link with a span inside and has no underline. These spans only stop a line break.
    page = SimpleNamespace(url="resources/glossary/", file=SimpleNamespace(src_path="resources/glossary.md"))
    html = hooks.on_page_content('<p>先查<a href="x">核心名詞表</a></p>', page=page, config=None, files=None)
    assert '<a href="x">核心名<span class="aaz-whole">詞表</span></a>' in html
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf-8")
    rule = re.search(r":where\(a:not\(\[class\], :has\(([^{]*)\{\s*text-decoration: underline;", css)
    assert rule and "> span:not(.aaz-whole, .aaz-name, .aaz-code-word, .aaz-date)" in rule[1]


def _lesson(*titles, step="", paragraphs=12):
    """A page long enough to fold: an opening, then sections of plain paragraphs."""
    sections = [f'<h2 id="s{n}">{title}</h2>\n' + step + "<p>內容</p>\n" * paragraphs
                for n, title in enumerate(titles)]
    return "<h1>課名</h1>\n<p>一句開場。</p>\n" + "".join(sections)


def _titles(html):
    """Each foldable title, and whether the page shows its section at first."""
    rows = re.findall(r'<details class="aaz-fold aaz-fold--(\d)"( open)?>\n<summary>(.*?)</summary>', html, re.S)
    titles = [(level, state, title.partition('<span class="aaz-fold__hint')[0]) for level, state, title in rows]
    return [(int(level), re.sub("<[^>]+>", "", title), bool(state)) for level, state, title in titles]


def test_track_a_short_links_clear_the_fixed_header():
    # Material can ignore scroll-margin on zero-height legacy targets.
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf-8")
    # A1 and the nested Skill exercise in Stage 3 use the same empty targets
    # as other lessons. A selector limited to a single ID misses old bookmarks.
    rule = re.search(
        r"^\.md-typeset \.aaz-fold > summary > a\[id\]:empty \{([^}]+)",
        css,
        re.MULTILINE,
    )
    assert rule and "position: relative" in rule[1] and "inset-block-start: -4.6rem" in rule[1]
    assert "display: block" in rule[1] and "scroll-margin-block-start: 0" in rule[1]


@pytest.mark.parametrize(
    ("locale", "fragment"),
    [("zh-TW", "如果卡住"), ("zh-Hans", "-卡住了先看是哪一种"), ("en", "if-you-get-stuck")],
)
def test_old_help_links_move_with_their_fold_titles(locale, fragment):
    alias = f'<a id="{fragment}"></a>'
    page = _lesson("Intro", "Practice", "Help").replace(
        '<h2 id="s2">', f'<p>{alias}</p>\n<h2 id="s2">'
    )
    html = hooks.fold_sections(page, locale=locale)
    assert f'<summary>{alias}<h2 id="s2">Help</h2></summary>' in html
    assert html.count(alias) == 1


@pytest.mark.parametrize("suffix", ["", ".zh-Hans", ".en"])
def test_track_a_keeps_the_entire_email_visible_without_opening_optional_examples(suffix):
    parts = "".join(f"<h3>Step {n}</h3>" + "<p>Practice</p>" * 5 for n in range(3))
    optional = "<details><summary>Optional</summary><p>Try this later</p></details>"
    html = _lesson("Start", "A1", "A2", "A3", "A4", "Reading", step=parts) + optional
    page = SimpleNamespace(file=SimpleNamespace(src_path=f"tracks/personal/A1-read-messages{suffix}.md"),
                           url="tracks/personal/A1-read-messages/", content=html)
    hooks.on_page_context({}, page=page, config=None, nav=None)
    assert _titles(page.content) == [(2, title, True) for title in ("Start", "A1", "A2", "A3", "A4", "Reading")]
    assert page.content.count(parts) == 6 and optional in page.content
    assert "aaz-fold--3" in hooks.fold_sections(html, locale="en")


@pytest.mark.parametrize("locale,heading", [
    ("zh-TW", "接下來走哪一條？"), ("zh-Hans", "接下来走哪一条？"), ("en", "Which track is next?"),
])
def test_shared_chapters_show_the_route_choice_before_the_footer(locale, heading):
    page = _lesson("Start", "More", "Examples", "Extra", "🧭 " + heading)
    assert _titles(hooks.fold_sections(page, locale=locale, foundation=True))[-1] == (2, "🧭 " + heading, True)


@pytest.mark.parametrize("locale,heading", [
    ("zh-TW", "往下走之前的自我檢查"), ("zh-Hans", "往下走之前的自我检查"),
    ("en", "Self-check before you move on"), ("en", "Self-check before your next stop"),
])
def test_routes_after_the_self_check_are_visible_without_expanding(locale, heading):
    page = _lesson("Start", "More", "Examples", "Extra", "✅ " + heading)
    assert _titles(hooks.fold_sections(page, locale=locale))[-1] == (2, "✅ " + heading, True)

    # On the site long Chinese headings acquire word breaks before the folds are built.
    suffix = "" if locale == "zh-TW" else "." + locale
    src = f"stages/05-claude-code-ecosystem{suffix}.md"
    lesson = SimpleNamespace(url="stages/05-claude-code-ecosystem/", file=SimpleNamespace(src_path=src))
    lesson.content = hooks.on_page_content(page, page=lesson, config=None, files=None)
    hooks.on_page_context({}, page=lesson, config=None, nav=None)
    assert _titles(lesson.content)[-1] == (2, "✅ " + heading, True)


def test_a_long_lesson_opens_with_its_first_section_and_one_line_for_the_others():
    page = _lesson("📌 目標", "🧪 練習", "🛡 安全提醒", "🛑 先停下來", "✅ 檢查")
    html = hooks.fold_sections(page, locale="zh-TW")
    # A safety section never hides behind its title.
    assert _titles(html) == [
        (2, "📌 目標", True), (2, "🧪 練習", False), (2, "🛡 安全提醒", True), (2, "🛑 先停下來", True), (2, "✅ 檢查", False),
    ]
    assert html.index("一句開場") < html.index("展開全部段落") < html.index("<details")
    # Without JavaScript the button cannot work, so it stays out of sight until the script shows it.
    assert re.search(r'<button type="button"[^>]*\shidden>', html)
    assert html.count("<p>內容</p>") == page.count("<p>內容</p>")
    assert "Open every section" in hooks.fold_sections(page, locale="en")
    # A line above each title would double the line that the site draws there. One inside a section stays.
    ruled = page.replace("\n<h2", "\n<hr />\n<h2")
    assert hooks.fold_sections(ruled, locale="zh-TW") == html
    assert "<hr />" in hooks.fold_sections(page.replace("<p>內容</p>", "<hr />\n<p>內容</p>", 1), locale="zh-TW")
    # Two sections or a page that takes a minute stay whole. Old link targets do not make it longer.
    anchored = _lesson("一", "二", "三", paragraphs=10).replace("<h2", '<p><a id="old" name="older"></a></p>\n<h2')
    for short in (_lesson("一", "二", paragraphs=30), _lesson("一", "二", "三", paragraphs=3), anchored):
        assert hooks.fold_sections(short, locale="zh-TW") == short


def test_the_shared_chapters_open_their_core_terms_and_exercises(tmp_path):
    # B3 opens both too. Its last exercise, connecting a server yourself, is optional and stays closed.
    import markdown
    from mkdocs.config import load_config

    config = load_config(str(ROOT / "mkdocs.yml"), docs_dir=str(tmp_path))
    needed = {"": ("核心|哪一種工具", "動手練習"), ".zh-Hans": ("核心|哪一种工具", "动手练习"),
              ".en": ("core terms|which kind of tool", "hands-on exercises|^practice:")}
    optional = {"": "選做", ".zh-Hans": "选做", ".en": "optional"}
    for suffix, words in needed.items():
        for name in ("00-foundations", "01-llm-basics", "02-prompt-engineering", "tools-and-skills", "05-claude-code-ecosystem"):
            src = f"stages/{name}{suffix}.md"
            raw = markdown.markdown(
                (ROOT / src).read_text(encoding="utf-8"),
                extensions=config["markdown_extensions"], extension_configs=config["mdx_configs"],
            )
            page = SimpleNamespace(url=f"stages/{name}/", file=SimpleNamespace(src_path=src))
            page.content = hooks.on_page_content(raw, page=page, config=None, files=None)
            hooks.on_page_context({}, page=page, config=None, nav=None)
            sections = [(title.replace("\xb6", "").strip(), opened) for level, title, opened in _titles(page.content) if level == 2]
            assert any(not opened for _, opened in sections[1:]), src
            for word in words:
                found = [opened for title, opened in sections if re.search(word, title, re.I)]
                assert found == [True], (src, word, sections)
            if name == "05-claude-code-ecosystem":
                assert [opened for title, opened in sections if optional[suffix] in title.lower()] == [False], sections


@pytest.mark.parametrize("suffix", ["", ".zh-Hans", ".en"])
@pytest.mark.parametrize("name", ["03-tool-use-and-hello-agent", "06-memory-rag", "04-agent-frameworks", "07-multi-agent-production"])
def test_track_c_opens_everything_but_the_extra_exercises(name, suffix, tmp_path):
    import markdown
    from mkdocs.config import load_config

    config = load_config(str(ROOT / "mkdocs.yml"), docs_dir=str(tmp_path))
    src = f"stages/{name}{suffix}.md"
    raw = markdown.markdown(
        (ROOT / src).read_text(encoding="utf-8"),
        extensions=config["markdown_extensions"], extension_configs=config["mdx_configs"],
    )
    page = SimpleNamespace(url=f"stages/{name}/", content=raw, file=SimpleNamespace(src_path=src))
    hooks.on_page_context({}, page=page, config=None, nav=None)
    titles = _titles(page.content)
    sections = [(title, opened) for level, title, opened in titles if level == 2]
    assert [title for title, opened in sections if not opened] == [title for title, _ in sections if "🔎" in title]
    assert all(sum(mark in title for title, _ in sections) == 1 for mark in "📌🚪🧩📚🛠🔎🎯✅")
    # Exercise 1 is ready to read. The others show what they are about.
    start = next(index for index, (_, title, _) in enumerate(titles) if "🛠" in title)
    assert [opened for level, _, opened in titles[start + 1:start + 4]] == [True, False, False]


@pytest.mark.parametrize("body,opened", [
    ("<p>到 Stage 1 看模型怎麼回答。</p>", True),
    ('<p><a id="old"></a></p>\n<details><summary>怎麼進去，怎麼出來？</summary>\n' + "<p>內容</p>\n" * 9 + "</details>", True),
    ("<p>" + "這一段比較長。" * 20 + "</p>", False),
    ("<p>先看圖。</p><p><img src='map.png' alt='地圖'></p>", False),
    ("<p><img src='map.png' alt='地圖'></p>", False),
    ("<p>先選一個。</p>" + "<details><summary>說明</summary><p>內容</p></details>" * 2, False),
])
def test_a_section_with_one_sentence_or_one_box_needs_no_extra_tap(body, opened):
    page = _lesson("目標", "這一段", "檢查", paragraphs=20).replace(
        '<h2 id="s1">這一段</h2>\n' + "<p>內容</p>\n" * 20, f'<h2 id="s1">這一段</h2>\n{body}\n')
    assert _titles(hooks.fold_sections(page, locale="zh-TW"))[1] == (2, "這一段", opened)


def test_an_old_link_opens_the_section_it_names():
    first, second = '<a id="old-name"></a>', '<a id="older" name="user-content-older"></a>'
    for anchors in (first, second, f"{second}\n{first}"):
        page = _lesson("一", "二", "三").replace('<h2 id="s1">', f'<p>{anchors}</p>\n<h2 id="s1">')
        html = hooks.fold_sections(page, locale="zh-TW")
        moved = anchors.replace("\n", "")
        assert f'<summary>{moved}<h2 id="s1">二</h2></summary>' in html
        assert html.count("<a id=") == anchors.count("<a id=")
    # An anchor at the end of a sentence stays in that sentence.
    page = _lesson("一", "二", "三").replace('</p>\n<h2 id="s1">', f'{first}</p>\n<h2 id="s1">')
    assert f"<p>內容{first}</p>" in hooks.fold_sections(page, locale="zh-TW")


def test_an_anchor_only_github_needs_is_not_repeated_on_the_site():
    # GitHub names "## <icon> License" -license, so its source has <a id="license"></a> above the title.
    page = SimpleNamespace(url="about/", file=SimpleNamespace(src_path="about.md"))
    title = '<h2 id="license">License</h2>'
    for above, kept in (('<p><a id="license"></a></p>', ""),
                        ('<p><a id="old"></a>\n<a id="license"></a></p>', '<p><a id="old"></a></p>'),
                        ('<p><a id="old"></a></p>', '<p><a id="old"></a></p>')):
        html = hooks.on_page_content(f"{above}\n{title}", page=page, config=None, files=None)
        assert re.sub(r"\s*\n\s*", "", html) == kept + title


def test_a_long_exercise_section_shows_its_first_step_and_the_other_titles():
    steps = "".join(f"<h3>第 {n} 題</h3>\n" + "<p>步驟</p>\n" * 5 for n in (1, 2, 3))
    html = hooks.fold_sections(_lesson("目標", "練習").replace(
        '<h2 id="s1">練習</h2>\n', '<h2 id="s1">練習</h2>\n<p>先選一題。</p>\n' + steps
    ) + "<h2>檢查</h2>\n<p>好了</p>\n", locale="zh-TW")
    assert _titles(html) == [
        (2, "目標", True), (2, "練習", False),
        (3, "第 1 題", True), (3, "第 2 題", False), (3, "第 3 題", False), (2, "檢查", True),
    ]
    assert html.index("先選一題") < html.index("<h3>第 1 題")
    # A reference with eleven long parts opens the same way, so nobody meets eight screens of text at once.
    parts = "".join(f"<h3>5.{n}</h3>\n" + "<p>說明</p>\n" * 5 for n in range(11))
    html = hooks.fold_sections(_lesson("甲", "乙", "丙", step=parts), locale="zh-TW")
    assert [state for level, _, state in _titles(html) if level == 3] == ([True] + [False] * 10) * 3
    # Reference pages with many short entries keep them in view.
    entries = "".join(f"<h3>詞 {n}</h3>\n<p>說明</p>\n" for n in range(12))
    assert "aaz-fold--3" not in hooks.fold_sections(_lesson("甲", "乙", "丙", step=entries), locale="zh-TW")
    # The README brings its own rows, so nothing is folded twice.
    rows = '<details class="readme-fold"><summary>看各章</summary></details>\n'
    assert "aaz-fold--3" not in hooks.fold_sections(_lesson("甲", "乙", "丙", step=rows + steps), locale="zh-TW")


def test_the_home_page_says_what_a_section_is_for_before_it_opens():
    lesson = _lesson("一", "二", "三").replace("<p>內容</p>", '<p>這裡有 <span class="aaz-name">Stage 3</span>。</p>')
    page = '<div class="aaz-landing">\n' + lesson + "</div>"
    html = hooks.fold_sections(page, locale="zh-TW")
    hint = '<span class="aaz-fold__hint">這裡有 <span class="aaz-name">Stage 3</span>。</span></summary>'
    assert html.count(hint) == 3
    assert html.startswith('<div class="aaz-landing">') and html.endswith("</div>")
    assert "aaz-fold__hint" not in hooks.fold_sections(lesson, locale="zh-TW")


@pytest.mark.parametrize("suffix,url", [("", ""), (".zh-Hans", "zh-Hans/"), (".en", "en/")])
def test_every_closed_section_of_the_home_page_says_what_it_holds(tmp_path, suffix, url):
    # The whole way a page takes. A mark for Safari after ， once hid the sentence on both Chinese pages.
    import markdown
    from mkdocs.config import load_config

    config = load_config(str(ROOT / "mkdocs.yml"), docs_dir=str(tmp_path))
    raw = markdown.markdown(
        (ROOT / f"index{suffix}.md").read_text(encoding="utf-8"),
        extensions=config["markdown_extensions"], extension_configs=config["mdx_configs"],
    )
    page = SimpleNamespace(url=url, file=SimpleNamespace(src_path=f"index{suffix}.md"))
    page.content = hooks.on_page_content(raw, page=page, config=None, files=None)
    hooks.on_page_context({}, page=page, config=None, nav=None)
    closed = re.findall(r'<details class="aaz-fold aaz-fold--2">\n<summary>(.*?)</summary>', page.content, re.S)
    assert len(closed) == 5
    assert all(re.search(r'<span class="aaz-fold__hint">[^<]', title) for title in closed)


@pytest.mark.parametrize("steps,names", [
    # Safari may end a line after the comma or between two phrases, as in the title itself.
    (["練習 1：先看，不改", "練習 2：把會議紀錄整理成待辦清單"], ["先看，<wbr>不改", "把會議紀錄<wbr>整理成待辦清單"]),
    (["A1 · 交代事情", "A2 · 連接", "A3 · 做成 Skill", "A4 · 串起來"], ["交代事情", "連接", "做成 Skill", "串起來"]),
    # Four names at most. With more steps, the fourth line counts the rest.
    ([f"練習 {n}：第 {n} 題" for n in range(1, 6)], ["第 1 題", "第 2 題", "第 3 題", "還有 2 個"]),
    (["Core exercise 1: open one page", "Option B: Show &amp; tell"], ["Open one page", "Show &amp; tell"]),
    (['🪞 反思 ⭐ 選讀<a class="headerlink" href="#x">¶</a>', "<code>pytest</code> 怎麼看"], ["反思", "pytest 怎麼看"]),
    # A number that belongs to the name stays.
    (["100 句話找 5 句", "練習 2：3 個人分工"], ["100 句話找 5 句", "3 個人分工"]),
    (["只有一題"], None),
])
def test_a_closed_section_names_its_first_exercises(steps, names):
    step = "".join(f"<h3>{title}</h3>\n<p>步驟</p>\n" for title in steps)
    html = hooks.fold_sections(_lesson("目標", "練習", "再練習", step=step), locale="zh-TW")
    hints = re.findall(r'<span class="aaz-fold__hint aaz-fold__hint--steps">(.*?)</span></summary>', html)
    # The first section is open already, so it needs no preview.
    assert hints == (["".join(f"<span>{name}</span>" for name in names)] * 2 if names else [])
    # The questions inside a list of terms are not exercises.
    html = hooks.fold_sections(_lesson("目標", "🧩 六個核心詞", "🧩 詞", step=step), locale="zh-TW")
    assert "aaz-fold__hint--steps" not in html


@pytest.mark.parametrize("locale,rest", [("zh-Hans", "还有 3 个"), ("en", "3 more")])
def test_a_closed_section_counts_the_other_steps_in_its_own_language(locale, rest):
    step = "".join(f"<h3>Step {n}</h3>\n<p>…</p>\n" for n in range(1, 7))
    assert f"<span>{rest}</span>" in hooks.fold_sections(_lesson("a", "b", "c", step=step), locale=locale)


@pytest.mark.parametrize("broken", ("<div><p>內容</p>", "<p>內容</p></div>", "<ul><li>內容</ul>"))
def test_a_page_with_broken_html_stops_the_build(broken):
    with pytest.raises(ValueError, match="unclosed|unexpected"):
        hooks.fold_sections(_lesson("一", "二", "三", step=broken), locale="zh-TW")


def test_a_page_the_build_cannot_fold_is_named_in_the_error():
    page = SimpleNamespace(
        file=SimpleNamespace(src_path="stages/x.md"), url="stages/x/",
        content=_lesson("一", "二", "三") + "<table>\n<tr><td>蛋<td>12\n</table>\n",
    )
    with pytest.raises(ValueError, match=r"stages/x\.md: unexpected </table>"):
        hooks.on_page_context({}, page=page, config=None, nav=None)


@pytest.mark.parametrize("locale", ["en", "zh-Hans"])
def test_the_examples_page_links_the_kit_in_its_own_language(locale):
    # MkDocs has already turned shopping-list.en.zip into this page's own shopping-list.zip.
    link = '<a href="shopping-list/shopping-list.zip">kit</a>'
    html = hooks.rewrite_local_html_links(
        link, src_path=f"examples/README.{locale}.md", page_url=f"{locale}/examples/")
    assert 'href="shopping-list/shopping-list.zip"' in html
    assert f'download="shopping-list.{locale}.zip"' in hooks.name_kit_downloads(html, locale=locale)


@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
def test_a_back_link_opens_the_home_page_of_the_site(suffix):
    # On GitHub the way back is the README. The site has its own front page, with the course map.
    page = SimpleNamespace(file=SimpleNamespace(src_path=f"branches/for-teacher{suffix}.md"))
    source = f"[← Back](../README{suffix}.md) · [License](../README{suffix}.md#license)"
    assert hooks.on_page_markdown(source, page=page, config=None, files=None) == (
        f"[← Back](../index{suffix}.md) · [License](../about{suffix}.md#license)"
    )


@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
def test_nested_examples_keep_their_own_readme_and_link_to_the_root(suffix):
    source = f"examples/capstone/quotation-review/builder/README{suffix}.md"
    page = SimpleNamespace(file=SimpleNamespace(src_path=source))
    guide = f"README{suffix}.md"
    local = f"[Key](../../../{guide}#cloud-key) [← Examples](../../../{guide}) [Here]({guide})"
    main = f"[← Home](../../../../{guide}) [License](../../../../{guide}#license)"
    assert hooks.on_page_markdown(f"{local} {main}", page=page, config=None, files=None) == (
        f"{local} [← Home](../../../../index{suffix}.md) [License](../../../../about{suffix}.md#license)"
    )


@pytest.mark.parametrize("src,url", [
    ("examples/README.md", "examples/"),
    ("examples/README.en.md", "en/examples/"),
    ("examples/README.zh-Hans.md", "zh-Hans/examples/"),
])
def test_the_back_link_on_the_examples_page_stays_on_the_home_page(src, url):
    # From examples/, the link MkDocs writes is ../, which is also the repository root.
    link = '<a href="../">← Back</a>'
    assert hooks.rewrite_local_html_links(link, src_path=src, page_url=url) == link


@pytest.mark.parametrize("label,parts", [
    # Safari breaks these at a space or a <wbr> only, so punctuation gets one too.
    # A name with neither breaks before its last four characters.
    ("推薦小專案比較兩種模型摘要", "推薦小專案比較兩種[模型摘要]"),
    ("要讓助手讀取我的檔案嗎？", "要讓助手讀取我的<wbr>檔案嗎？"),
    ("練習 6：請本機模型解釋一個新名詞", "[練習 6]：<wbr>請本機模型解釋<wbr>一個新名詞"),
    ("4. 重新證明每個外加步驟是否還值得", "4.~重新證明每個外加步驟<wbr>是否還值得"),
    ("練習 1：從 100 句話找出意思最接近的 5 句", "[練習 1]：<wbr>從 100~句話找出<wbr>意思最接近的 5~句"),
    ("練習 2：Few-Shot（給例子）", "[練習 2]：<wbr>[Few-Shot]<wbr>（給例子）"),
    ("Exercise 2 (Track C): Check first", "[Exercise 2] ([Track C]): Check first"),
    ("B3 — 接工具", "B3~— 接工具"),
    ("路線 A — 用 Personal Agent", "[路線 A]~— [用 Personal Agent]"),
    ("路線 A：用 Personal Agent", "[路線 A]：<wbr>[用 Personal Agent]"),
    ("反思（Reflexion / Self-Refine）", "反思<wbr>（Reflexion~/ [Self-Refine]）"),
    ("上線：Approval／Recovery", "上線：<wbr>Approval^／<wbr>Recovery"),
    ("Don’t stop: “read” it", "Don’t stop: “read” it"),
    ("先看 5.1–5.8 怎麼接在一起", "先看 [5.1–5.8]~怎麼接在一起"),
    ("TauricResearch/TradingAgents ⭐⭐⭐", "TauricResearch/<wbr>TradingAgents ⭐⭐⭐"),
    ("GongRzhe/Office-PowerPoint-MCP-Server", "GongRzhe/<wbr>Office-<wbr>PowerPoint-<wbr>MCP-<wbr>Server"),
])
def test_a_long_menu_entry_breaks_between_words(label, parts):
    html = hooks.break_menu_labels_between_phrases(f'<span class="md-ellipsis">\n  {label}\n</span>')
    text = re.search(r'<span class="md-ellipsis">\n(.*)</span>', html, re.S)[1]
    shown = re.sub(r'<span class="aaz-menu-word">(.*?)\s*</span>', r"[\1]", text, flags=re.S)
    assert shown.replace("\u00a0", "~").replace("\u2060", "^").strip() == parts


def test_the_built_page_gets_the_menu_breaks():
    page = SimpleNamespace(url="stages/x/", file=SimpleNamespace(src_path="stages/x.md"))
    config = SimpleNamespace(site_url="https://example.org/site/")
    # A menu entry, and the title of the next page at the foot of this one.
    for tag in ("span", "div"):
        html = f'<html lang="zh"><head></head><body><{tag} class="md-ellipsis">\n  要讓助手讀取我的檔案嗎？\n</{tag}></body></html>'
        assert "要讓助手讀取我的<wbr>" in hooks.on_post_page(html, page=page, config=config)
    # The title of the open phone menu stays one piece, because that box is a flex box.
    title = '<label class="md-nav__title" for="__nav_4">\n<span class="md-nav__icon md-icon"></span>\n路線 A — 用 Personal Agent\n</label>'
    html = hooks.break_menu_labels_between_phrases(title)
    assert re.search(r'</span><span>\s*<span class="aaz-menu-word">路線 A</span>.*用 Personal Agent</span>\s*</span></label>', html)


def test_safari_can_break_the_home_page_and_the_line_under_a_title_after_a_comma():
    def built(html, src):
        page = SimpleNamespace(url="x/", file=SimpleNamespace(src_path=src))
        return hooks.on_page_content(html, page=page, config=None, files=None)

    card = '<span class="aaz-choice-task">把一則訊息變成提醒，免寫程式。</span>'
    assert built(card, "index.md") == card.replace("變成", "<wbr>變成").replace("，", "，<wbr>")
    # On a tablet this card ended with 待辦清 / 單.
    card = '<span class="aaz-role-task">把會議紀錄整理成待辦清單</span>'
    assert built(card, "index.md") == card.replace("整理", "<wbr>整理")
    line = "<h1>接工具</h1>\n<blockquote><strong>存規則，做 Skill</strong></blockquote>\n<blockquote>先看，再做 A</blockquote>"
    assert built(line, "stages/x.md") == line.replace("規則，", "規則，<wbr>")
    # The name in a table of core words, and a long repository name in a title.
    cell = "<td><strong>Workflow（流程）／Workflow Graph（圖）</strong></td>"
    assert built(cell, "stages/x.md") == (
        "<td><strong>Workflow<wbr>（流程）／<wbr>Workflow Graph<wbr>（圖）</strong></td>"
    )
    title = built("<h3>langchain-chinese-getting-started-guide</h3>", "stages/x.md")
    assert title == "<h3>langchain-<wbr>chinese-<wbr>getting-<wbr>started-<wbr>guide</h3>"


def test_a_role_page_keeps_the_english_name_on_its_own_line():
    page = SimpleNamespace(url="branches/for-teacher/", file=SimpleNamespace(src_path="branches/for-teacher.md"))
    title = '<h1 id="x">教師延伸路線（For Teachers / Educators）<a class="headerlink" href="#x">¶</a></h1>'
    html = hooks.on_page_content(title, page=page, config=None, files=None)
    assert '<span class="aaz-chapter-subtitle">For Teachers\u00a0/ Educators</span>' in html
    # Search results and copied text still read as before.
    assert re.sub("<[^>]+>", "", html).replace("\u00a0", " ") == re.sub("<[^>]+>", "", title)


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
    jump = '<a href="#user-content-model-reference">Models</a><a href="#user-content-practice-1-local">Exercise 1</a>'
    next_link = '<a href="../02-prompt-engineering/">Next</a>'
    rendered = hooks.on_page_content(jump + next_link, page=page, config=None, files=None)
    rendered = re.sub("</?span[^>]*>", "", rendered)
    assert '<a href="#user-content-model-reference" target="_self">Models</a>' in rendered
    # Exercise 1 sits in a closed section, so its link has to open that section too.
    assert '<a href="#user-content-practice-1-local" target="_self">Exercise 1</a>' in rendered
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
def test_tracks_b_and_c_pass_through_the_shared_pages(prefix: str) -> None:
    def page(path):
        return SimpleNamespace(url=prefix + path + "/", title=path, is_link=False,
                               file=SimpleNamespace(src_uri=path + ".md"),
                               previous_page=None, next_page=None)

    b3, b4, b5 = (page(path) for path in (
        "stages/05-claude-code-ecosystem", "tracks/cli/code-and-test", "tracks/cli/A3-cli-production"))
    c3, c4 = page("stages/04-agent-frameworks"), page("stages/07-multi-agent-production")
    shared, second, security, project = (page(path) for path in (
        "stages/harness-and-loop", "stages/review-and-trim", "resources/agent-security", "CAPSTONE"))
    track_b, track_c = SimpleNamespace(children=[b3, b4, b5]), SimpleNamespace(children=[c3, c4])
    for item in track_b.children:
        item.parent = track_b
    for item in track_c.children:
        item.parent = track_c
    nav = SimpleNamespace(pages=[b3, b4, b5, c3, c4, shared, second, security, project])
    for current, following in zip(nav.pages, nav.pages[1:]):
        current.next_page, following.previous_page = following, current
    for _ in range(2):
        hooks.on_nav(nav, config={}, files=[])
    assert b3.next_page is b4 and b4.previous_page is b3
    for before, after, track in ((b4, b5, track_b), (c3, c4, track_c)):
        assert before.next_page is shared and after.previous_page is second
        urls = [item.url for item in track.children]
        assert urls[urls.index(before.url):] == [before.url, shared.url, second.url, after.url]
    assert b5.next_page.url == project.url + "#track-a-project"
    assert c4.next_page.url == project.url + "#track-b-project"
    assert b5.next_page.title == c4.next_page.title == {
        "": "結業專題", "en/": "Capstone", "zh-Hans/": "结业专题"}[prefix]
    # The two shared pages follow each other. The way in and the way out depend on the track,
    # so the text links to both.
    assert shared.next_page is second and second.previous_page is shared
    assert shared.previous_page is None and second.next_page is None
    assert len(nav.pages) == 9


@pytest.mark.parametrize("prefix", ("", "en/", "zh-Hans/"))
def test_core_footers_keep_optional_lessons_in_the_sidebar(prefix: str) -> None:
    paths = [
        "stages/01-llm-basics", "resources/model-training-guide", "stages/02-prompt-engineering",
        "stages/tools-and-skills", "branches/for-everyday-users", "tracks/personal/A1-read-messages",
        "tracks/personal/A4-every-sunday", "resources/personal-assistant-reference", "tracks/cli/A1-cli-intro",
        "stages/03-tool-use-and-hello-agent", "stages/06-memory-rag", "resources/advanced-rag",
        "resources/agent-memory", "stages/04-agent-frameworks", "stages/07-multi-agent-production",
        "stages/08-agent-interfaces", "stages/07.5-advanced-agentic-concepts",
        "branches/for-researcher", "CAPSTONE",
    ]
    paths.insert(0, "stages/00-foundations")
    paths.insert(0, "ROADMAP")
    pages = [SimpleNamespace(url=prefix + path + "/", file=SimpleNamespace(src_uri=path + ".md"),
                             previous_page=None, next_page=None)
             for path in paths]
    for current, following in zip(pages, pages[1:]):
        current.next_page = following
        following.previous_page = current
    home = SimpleNamespace(url=prefix, next_page=SimpleNamespace(url=prefix + "docs/HOW_TO_USE/"))
    pages.insert(0, home)
    # A translated index is present in nav.pages even when nav.homepage is unset.
    nav = SimpleNamespace(pages=pages.copy(), homepage=None if prefix else home)
    hooks.on_nav(nav, config={}, files=[])
    (_, _, zero, one, training, two, skills, track_a, a1, a4, settings, b1, c1, c2, rag, memory, c3, c4,
     web, advanced, researcher, project) = pages
    assert nav.pages == pages
    # The course opens at Stage 0, so the roadmap in front of it is not a previous step.
    assert home.next_page is zero
    assert zero.previous_page is None and zero.next_page is one
    assert one.next_page is two and two.previous_page is one
    assert two.next_page is skills
    assert track_a.previous_page is skills and track_a.next_page is a1
    assert skills.next_page is None  # The lesson offers three choices. The footer must not pick one.
    # Track A ends at the capstone, not at the first lesson of the coding track.
    assert a1.previous_page is skills and a4.next_page.url == project.url + "#track-a-project"
    assert settings.previous_page is None and settings.next_page is None  # A look-up page, not a step.
    assert b1.previous_page is skills and c1.previous_page is skills
    assert c1.next_page is c2 and c2.next_page is c3 and c3.previous_page is c2
    # Every track ends at the capstone. Operating web pages stays an elective in the menu.
    assert c4.next_page.url == project.url + "#track-b-project"
    assert web.previous_page is c4 and web.next_page is project
    assert advanced.next_page is None
    assert training.next_page is two and rag.next_page is memory and memory.next_page is c3
    assert researcher.next_page is project


@pytest.mark.parametrize("folder,lang", [("", "zh-TW"), ("en", "en"), ("zh-Hans", "zh-Hans")])
def test_every_page_tells_the_search_its_language(tmp_path: Path, folder: str, lang: str) -> None:
    site = _good_site(tmp_path)
    page = site / folder / "index.html"
    good = page.read_text(encoding="utf-8")
    ours = f"search-one-language.js?language={lang}&theme={THEME_SEARCH}"
    assert ours in good

    def problems(html: str) -> str:
        page.write_text(html, encoding="utf-8")
        return "\n".join(audit.audit_site(site, base_path="/docs/", site_url=SITE_URL))

    assert problems(good) == ""
    assert f"search is not set to {lang}" in problems(good.replace(ours, THEME_SEARCH))
    assert f"search is not set to {lang}" in problems(good.replace(f"language={lang}&", "language=fr&"))
    assert "settings of the theme are missing" in problems(good.replace('id="__config"', 'id="other"'))
    (site / "assets/javascripts/workers" / THEME_SEARCH).unlink()
    assert "search cannot start" in problems(good)


@pytest.mark.parametrize("locale", ["en", "zh-Hans"])
def test_ledger_guide_download_keeps_the_locale_on_the_readers_computer(locale):
    link = '<a href="ledger.zip">Download</a>'
    html = hooks.rewrite_local_html_links(
        link, src_path=f"examples/ledger/README.{locale}.md",
        page_url=f"{locale}/examples/ledger/")
    assert 'href="ledger.zip"' in html
    assert f'download="ledger.{locale}.zip"' in hooks.name_kit_downloads(html, locale=locale)


@pytest.mark.parametrize("locale", ["zh-TW", "zh-Hans", "en"])
def test_ledger_opens_the_project_not_the_optional_programming_labs(locale):
    blocks = "<p>Instructions.</p>" * 14
    html = (
        "<h2>Goals</h2><p>Start here.</p><h2>Open a folder</h2>" + blocks
        + '<h3>Warm-up</h3>' + blocks + '<a id="ledger-b1"></a><h3>Build</h3>' + blocks
        + '<a id="ledger-options"></a><h2>Other project</h2>' + blocks
        + '<h2>🎯 Projects</h2>' + blocks + '<h2>✅ Check</h2>' + blocks
    )
    result = hooks.fold_sections(html, locale=locale)
    assert 'class="aaz-fold aaz-fold--3"' not in result
    states = re.findall(r'<details class="aaz-fold aaz-fold--2"( open)?>', result)
    assert states == [" open", " open", "", " open", " open"]


def test_a_lesson_tool_needs_no_theme_but_its_links_must_work(tmp_path: Path) -> None:
    site = _good_site(tmp_path)
    tool = site / "examples" / "dinner" / "B1" / "index.html"
    tool.parent.mkdir(parents=True)
    tool.write_text('<html lang="zh-TW"><body><a href="#top">Top</a></body></html>', encoding="utf-8")
    assert audit.audit_site(site, base_path="/docs/", site_url=SITE_URL) == []
    tool.write_text('<html lang="en"><body><a href="missing.html">Missing</a></body></html>', encoding="utf-8")
    problems = "\n".join(audit.audit_site(site, base_path="/docs/", site_url=SITE_URL))
    assert "html lang='en'" in problems and "broken rendered target 'missing.html'" in problems
