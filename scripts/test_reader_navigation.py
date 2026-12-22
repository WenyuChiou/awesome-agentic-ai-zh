from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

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
    chapter = Path(f"tracks/cli/A1-cli-intro{suffix}.md")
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
    # The book carries images only, so any other file has to open from the repository.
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
    assert arrows("branches/for-everyday-users") == {"prev": "../before.html", "next": f"../{project}"}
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


def test_quick_guide_keeps_locale_and_existing_fragments() -> None:
    html = (
        '<h1 id="guide">Guide</h1><p>Introduction.</p>'
        '<h2 id="meet-starterpy">Starter</h2>'
        '<h2 id="six-steps-to-learn">Steps</h2>'
        '<h2 id="if-you-get-stuck">Troubleshooting</h2>'
    )
    english = _quick_guide(html, locale="en", page_url="en/docs/HOW_TO_USE/")
    assert '<h1 id="guide">How to use this curriculum</h1>' in english
    assert 'href="#six-steps-to-learn">Six steps</a>' in english
    assert 'href="../../PROGRESS/">Personal checklist</a>' in english
    missing_section = html.replace("if-you-get-stuck", "other")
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
    assert page[page.index("<pre>"):] == src[src.index("<pre>"):]
    assert '<h2 id="-advanced"><span class="aaz-glyph aaz-section-glyph aaz-glyph--tools"' in page
    assert '<span class="md-ellipsis">Advanced extensions</span>' in page
    assert illustrate_sections(page) == page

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
