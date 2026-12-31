from __future__ import annotations

import importlib.util
import re
from pathlib import Path

import pytest
import yaml

from mkdocs_hooks import _quick_guide, _theme_roadmap_link, enhance_diagram_html


SPEC = importlib.util.spec_from_file_location(
    "book_links", Path(__file__).with_name("build-mdbook-links.py")
)
assert SPEC is not None and SPEC.loader is not None
book_links = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(book_links)


def test_book_keeps_chapters_and_assets_working(tmp_path: Path) -> None:
    repo, output = (tmp_path / name for name in ("source", "rendered"))
    for root in (repo, output):
        (root / "stages").mkdir(parents=True)
    for name in ("ex1.md", "ex1.en.md"):
        (repo / "stages" / name).write_text("# Practice\n", encoding="utf-8")
    (repo / ".github").mkdir()
    (repo / ".github" / "checks.md").write_text("# Checks\n", encoding="utf-8")
    (repo / "resources").mkdir()
    (repo / "resources" / "diagram.png").write_bytes(b"image")
    (output / "stages" / "ex1.html").write_text(
        '<h1 id="exercise">Practice</h1>', encoding="utf-8"
    )
    page = output / "index.html"
    page.write_text(
        '<a href="stages/ex1.md#exercise">Chapter</a>'
        '<a href="stages/ex1.en.html#exercise">English</a>'
        '<a href="stages/ex1.html#site-only">Site anchor</a>'
        '<a href=".github/checks.html#checks">Checks</a>'
        '<img src="resources/diagram.png">',
        encoding="utf-8",
    )

    book_links.finish_book(output, repo)

    assert (output / "resources" / "diagram.png").read_bytes() == b"image"
    result = page.read_text(encoding="utf-8")
    assert 'href="stages/ex1.html#exercise"' in result
    assert f'href="{book_links.SITE}en/stages/ex1/#exercise"' in result
    assert f'href="{book_links.SITE}stages/ex1/#site-only"' in result
    assert f'href="{book_links._GITHUB_BLOB_ROOT}.github/checks.md#checks"' in result


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_book_links_the_practice_download_to_the_repository(tmp_path: Path, suffix: str) -> None:
    repo = Path(__file__).resolve().parents[1]
    chapter = Path(f"tracks/cli/shopping-list-lab{suffix}.md")
    kit = f"examples/shopping-list/shopping-list{suffix}.zip"
    assert f"](../../{kit})" in (repo / chapter).read_text(encoding="utf-8")
    assert (repo / kit).is_file()

    page = tmp_path / chapter.with_suffix(".html")
    page.parent.mkdir(parents=True)
    page.write_text(
        f'<a href="../../{kit}">Practice folder</a><a href="../../mkdocs.yml">Config</a>',
        encoding="utf-8",
    )
    book_links.finish_book(tmp_path, repo)
    rendered = page.read_text(encoding="utf-8")
    # The optional Git project and repository config still open on GitHub.
    for relative in (kit, "mkdocs.yml"):
        assert not (tmp_path / relative).exists()
        assert f'href="{book_links._GITHUB_BLOB_ROOT}{relative}"' in rendered


def test_book_arrows_follow_each_track() -> None:
    def arrows(page: str) -> dict[str, str]:
        up = "../" * page.count("/")
        content = "".join(
            f'<a rel="{rel}" href="{up}{where}.html" class="{kind}" title="x">\n<i></i>\n</a>'
            for kind in ("mobile-nav-chapters", "nav-chapters")
            for rel, where in (("prev", "before"), ("next prefetch", "after"))
        )
        found = book_links.ARROW.findall(book_links.point_arrows(content, page=page + ".html"))
        assert len(found) in (0, 4) and len(set(found)) in (0, 2), page
        return dict(found)

    project = "CAPSTONE.html#track-a-project"
    assert arrows("tracks/personal/A1-read-messages")["prev"] == "../../stages/tools-and-skills.html"
    assert arrows("tracks/personal/A2-check-calendar") == {"prev": "../../before.html", "next": "../../after.html"}
    assert arrows("tracks/personal/A4-every-sunday")["next"] == f"../../{project}"
    assert arrows("resources/personal-assistant-reference") == {}
    assert arrows("tracks/cli/A1-cli-intro")["prev"] == "../../stages/tools-and-skills.html"
    assert arrows("tracks/cli/A3-cli-production")["next"] == f"../../{project}"
    assert arrows("stages/03-tool-use-and-hello-agent")["prev"] == "tools-and-skills.html"
    assert arrows("stages/04-agent-frameworks")["next"] == "harness-and-loop.html"
    assert arrows("stages/07-multi-agent-production")["prev"] == "review-and-trim.html"
    assert arrows("stages/06-memory-rag") == {"prev": "../before.html", "next": "../after.html"}

    summary = Path(__file__).with_name("build-mdbook.sh").read_text(encoding="utf-8")
    chapters = {name.replace(".md", ".html") for name in book_links.CHAPTER_LINK.findall(summary)}
    targets = {target.split("#")[0] for target in book_links.ARROWS.values() if target}
    assert {page for page, _ in book_links.ARROWS} | targets <= chapters


def _site_menu() -> tuple[list[tuple[str, object]], dict[str, dict[str, str]]]:
    """Return every menu entry and the translated labels, without running MkDocs tags."""
    text = (Path(__file__).resolve().parents[1] / "mkdocs.yml").read_text(encoding="utf-8")
    config = yaml.load(text, Loader=yaml.BaseLoader)

    def entries(items):
        for item in items:
            for label, target in item.items():
                yield label, target
                if isinstance(target, list):
                    yield from entries(target)

    i18n = next(plugin["i18n"] for plugin in config["plugins"] if "i18n" in plugin)
    labels = {lang["locale"]: lang.get("nav_translations", {}) for lang in i18n["languages"]}
    return list(entries(config["nav"])), labels


@pytest.mark.parametrize("locale", ["en", "zh-Hans"])
def test_every_menu_label_is_translated(locale: str) -> None:
    """A new menu entry must not show Traditional Chinese on the other two sites."""
    entries, labels = _site_menu()
    chinese = re.compile(r"[\u4e00-\u9fff]")
    needed = {label for label, _ in entries if chinese.search(label)}
    assert needed and not needed - labels[locale].keys()
    if locale == "en":
        assert not [text for text in labels[locale].values() if chinese.search(text)]


def test_every_lesson_in_the_menu_has_three_languages() -> None:
    root = Path(__file__).resolve().parents[1]
    # Maintenance pages stay in one language. The build stages the README as about.md.
    single = {"CONTRIBUTORS.md", "branches/DESIGN.md", "CHANGELOG.md"}
    entries, _ = _site_menu()
    pages = {str(target) for _, target in entries if str(target).endswith(".md")}
    assert single < pages
    missing = [
        stem + suffix
        for stem in sorted(page.removesuffix(".md").replace("about", "README") for page in pages - single)
        for suffix in (".md", ".en.md", ".zh-Hans.md")
        if not (root / (stem + suffix)).is_file()
    ]
    assert missing == []


def test_quick_guide_keeps_locale_and_existing_fragments() -> None:
    html = (
        '<h1 id="guide">Guide</h1><p>Introduction.</p>'
        '<h2 id="where-should-i-start">Choose a track</h2>'
        '<h2 id="whats-for-dinner">Try it</h2>'
        '<h2 id="optional-practice-for-track-c">Code</h2>'
    )
    english = _quick_guide(html, locale="en", page_url="en/docs/HOW_TO_USE/")
    assert '<h1 id="guide">Guide</h1>' in english
    assert 'href="#whats-for-dinner">Try the dinner example</a>' in english
    assert 'href="../../PROGRESS/">Progress checklist</a>' in english
    missing_section = html.replace("optional-practice-for-track-c", "other")
    assert _quick_guide(missing_section, locale="en", page_url="en/docs/HOW_TO_USE/") == missing_section


def test_role_diagram_starts_closed() -> None:
    original = '<p><img src="../resources/diagrams/branch-decision-tree.en.svg" alt="Role diagram"></p>'
    result = enhance_diagram_html(original, locale="en")
    assert result.startswith("<details><summary>Open the diagram of role exercises</summary>")
    assert 'loading="lazy"' in result
    assert result.endswith("</figure></details>")

def test_book_summary_preserves_existing_reference_chapters() -> None:
    script = Path(__file__).with_name("build-mdbook.sh").read_text(encoding="utf-8")
    assert {"CONTRIBUTING.md", "resources/style-guide.md"} <= set(book_links.CHAPTER_LINK.findall(script))

def test_cover_and_home_link_keep_their_locale_for_dark_mode() -> None:
    original = '<p><img src="../resources/diagrams/banner.en.svg" alt="Roadmap"></p>'
    cover = enhance_diagram_html(original, locale="en")
    assert 'data-dark-src="../resources/ui/roadmaps/roadmap-dark.en.png"' in cover
    assert 'data-static-src="../resources/diagrams/banner.en.png"' in cover
    assert 'loading="eager"' in cover

    link = _theme_roadmap_link('<a href="../resources/diagrams/banner.zh-Hans.png">View</a>')
    assert 'data-aaz-light-href="resources/diagrams/banner.png"' in link
    assert 'data-aaz-dark-href="resources/ui/roadmaps/roadmap-dark.png"' in link


def test_illustrated_sections_keep_anchors_and_plain_navigation() -> None:
    from mkdocs_hooks import illustrate_sections

    src = (
        '<h2 id="-practice">🛠 Practice</h2><summary>📚 阅读</summary>'
        '<span class="md-ellipsis">\n  🧑 個人助手</span>'
        '<nav class="md-nav" aria-label="🧑 個人助手"></nav>'
        '<h2 id="-advanced">🚧 Advanced extensions</h2>'
        '<span class="md-ellipsis">🚧 Advanced extensions</span>'
        '<pre><code>🛠 Practice</code></pre><p>⭐⭐⭐⭐⭐</p>'
        '<h3>⚠️ Warning</h3><h3>🛑 Stop</h3><h3>⭐⭐ Rating</h3>'
    )
    page = illustrate_sections(src)
    assert '<h2 id="-practice"><span class="aaz-glyph aaz-section-glyph aaz-glyph--tools"' in page
    assert 'aaz-glyph--reading" aria-hidden="true"></span> 阅读' in page
    assert '<span class="md-ellipsis">\n  個人助手</span>' in page
    assert 'aria-label="個人助手"' in page
    code_and_stars = src[src.index("<pre>"):src.index("<h3>⚠️")]
    assert code_and_stars in page
    # A warning keeps its own sign. A second line of the title starts below the words, not below the sign.
    assert page.endswith(
        '<h3><span class="aaz-section-mark">⚠️</span> Warning</h3>'
        '<h3><span class="aaz-section-mark">🛑</span> Stop</h3><h3>⭐⭐ Rating</h3>'
    )
    assert '<h2 id="-advanced"><span class="aaz-glyph aaz-section-glyph aaz-glyph--tools"' in page
    assert '<span class="md-ellipsis">Advanced extensions</span>' in page
    assert illustrate_sections(page) == page
    # In a list of closed titles, the goal and the curated projects must not look alike.
    for title in ("精選 Projects", "精选 Projects", "Curated projects", "Featured projects"):
        assert "aaz-glyph--knowledge-worker" in illustrate_sections(f"<h2>🎯 {title}</h2>")
    assert "aaz-glyph--goal" in illustrate_sections("<h2>🎯 學習目標</h2>")


ROOT = Path(__file__).resolve().parent.parent
READER_PAGES = yaml.safe_load((ROOT / "scripts/reader-ux-pages.yml").read_text(encoding="utf-8"))["pages"]


@pytest.mark.parametrize("page", READER_PAGES, ids=lambda page: page["id"])
def test_two_sections_in_a_row_never_show_the_same_picture(page: dict) -> None:
    """A closed lesson is a list of titles, so equal pictures look like one section shown twice."""
    from mkdocs_hooks import illustrate_sections

    for name in (page["canonical"], *page["mirrors"].values()):
        text = re.sub(r"^(\s*)(`{3,}|~{3,}).*?^\1\2", "", (ROOT / name).read_text(encoding="utf-8"), flags=re.M | re.S)
        previous = None
        for title in re.findall(r"^## (.+)$", text, re.M):
            shown = illustrate_sections(f"<h2>{title}</h2>")
            picture = re.search(r"aaz-glyph--([\w-]+)|/course/([\w-]+)\.webp", shown)
            picture = picture and (picture[1] or picture[2])
            assert not picture or picture != previous, f"{name}: “{title}” repeats the picture above it"
            previous = picture


def test_illustrated_notes_preserve_code_status_and_ratings() -> None:
    from mkdocs_hooks import illustrate_sections

    status = '<p>✅ Done</p><li>⭐ Rating</li><code>📚 Learn</code><pre>💡 Tip</pre>'
    result = illustrate_sections(
        '<p>🎓 Practice</p><li><strong>🔗 Link</strong></li><p>📍 Reference</p>' + status
    )
    assert 'aaz-glyph--teacher"' in result
    assert 'aaz-glyph--integrate"' in result
    assert 'aaz-glyph--goal"' in result
    assert result.endswith(status)
    assert illustrate_sections(result) == result


def test_book_and_contributor_list_follow_the_same_track_b_as_the_site() -> None:
    root = Path(__file__).resolve().parents[1]
    source = (root / "scripts/build-mdbook.sh").read_text(encoding="utf-8")
    book = source.split("# 路線 B", 1)[1].split("# 路線 C", 1)[0]
    site = (root / "mkdocs.yml").read_text(encoding="utf-8")
    expected = re.findall(r"^      - (B[1-5] — .+?): (.+?\.md)$", site, re.M)
    assert len(expected) == 5
    assert re.findall(r"^- \[(B[1-5] — [^]]+)\]\(([^)]+)\)", book, re.M) == expected
    contributors = (root / "CONTRIBUTORS.md").read_text(encoding="utf-8")
    assert re.findall(r"^\| (B[1-5] — [^|]+) \|", contributors, re.M) == [k for k, _ in expected]
    assert book.index("B4 —") < book.index("harness-and-loop.md") < book.index("review-and-trim.md") < book.index("B5 —")


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_book_serves_the_practice_kits_and_images_as_files(tmp_path: Path, suffix: str) -> None:
    repo = Path(__file__).resolve().parents[1]
    assets = [
        f"dinner/dinner{suffix}.zip", *(f"dinner/screens/B{i}{suffix}.png" for i in (1, 2, 3, 5)),
        f"ledger/ledger{suffix}.zip", *(f"ledger/screens/B{i}{suffix}.png" for i in range(1, 6)),
    ]
    for item in assets:
        url = f"../../examples/{item}"
        result = book_links.resolve_url(
            url, page="tracks/cli/A1-cli-intro.html", output=tmp_path, repo=repo, ids={})
        assert result == url
        asset = Path("examples") / item
        assert (tmp_path / asset).read_bytes() == (repo / asset).read_bytes()
