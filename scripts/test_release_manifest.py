from __future__ import annotations

import importlib.util
import re
import shutil
import subprocess
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from types import SimpleNamespace

import pytest


SCRIPT = Path(__file__).with_name("release_manifest.py")
SPEC = importlib.util.spec_from_file_location("release_manifest", SCRIPT)
rm = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(rm)


def test_calendar_version_contract() -> None:
    assert rm.validate_version("v2026.08.31", today=date(2026, 8, 31)) == date(2026, 8, 31)
    assert rm.validate_version("v2026.08.31-2", today=date(2026, 9, 1)) == date(2026, 8, 31)
    for bad in ("2026.08.31", "v2026.08.31-1", "v2026.02.30", "v2026.09.01"):
        with pytest.raises(rm.ReleaseManifestError):
            rm.validate_version(bad, today=date(2026, 8, 31))


def test_page_manifest_has_one_ordered_trilingual_source() -> None:
    manifest = rm.validate_pages_manifest(strict_urls=True)
    assert len(manifest["pages"]) == 41
    ids = [row["id"] for row in manifest["pages"]]
    # Every track builds on the shared foundation, so the PDF opens with all of it.
    assert ids[:5] == ["readme", "stage-00", "stage-01", "stage-02", "stage-tools-and-skills"]
    assert {"cli-code-and-test", "harness-and-loop", "review-and-trim"} <= set(ids)
    # The two pages that Track B sends readers to come right after its last station.
    last = ids.index("cli-a3")
    assert ids[last + 1:last + 3] == ["cli-github-lab", "coding-agent-reference"]
    assert set(manifest["pages"][-1]["localized"]) == set(rm.LOCALES)
    assert rm.REQUIRED_PAGE_IDS <= set(ids)
    for locale in rm.LOCALES:
        markers = [page["body_markers"][locale] for page in manifest["pages"]]
        assert len(markers) == len(set(markers)) == 41
        for page in manifest["pages"]:
            marker = page["body_markers"][locale]
            other_sources = [
                (rm.ROOT / other["localized"][locale]).read_text(encoding="utf-8")
                for other in manifest["pages"]
                if other["id"] != page["id"]
            ]
            assert all(marker not in rm._heading_key(source) for source in other_sources)


def test_release_notes_are_trilingual_mirrors() -> None:
    manifest = rm.validate_notes_manifest()
    rendered = rm.render_notes(
        manifest["release_version"], sha="0123456789abcdef0123456789abcdef01234567"
    )
    assert rendered.index("## 繁體中文") < rendered.index("## 简体中文") < rendered.index("## English")
    assert rendered.count("- `") == len(manifest["changes"]) * 3
    for change in manifest["changes"]:
        for locale in rm.LOCALES:
            assert change[locale] in rendered
    sections = rendered.partition("\n---\n")[0].split("\n## ")[1:]
    for section, label in zip(sections, ("來源", "来源", "source"), strict=True):
        expected = [
            (f"{label} {index}", url)
            for change in manifest["changes"]
            for index, url in enumerate(change["links"], start=1)
        ]
        assert re.findall(r"\[([^\]]+)\]\((https://[^)]+)\)", section) == expected
    link_counts = Counter(link for change in manifest["changes"] for link in change["links"])
    for link, count in link_counts.items():
        assert rendered.count(f"]({link})") == count * len(rm.LOCALES)


@pytest.mark.parametrize("locale", rm.LOCALES)
def test_current_model_reference_keeps_public_api_ids(locale: str) -> None:
    """Keep established API facts without requiring old changes in every release."""
    from model_reference_test_helpers import family_cells

    page = rm.ROOT / f"stages/01-llm-basics{rm.LOCALE_SUFFIX[locale]}.md"
    source = page.read_text(encoding="utf-8")
    for family, model_id in (("Claude", "claude-haiku-5-5"), ("Gemini", "gemini-4-carbon")):
        assert model_id in family_cells(source, family)[1]


@pytest.mark.parametrize("locale", rm.LOCALES)
def test_current_notes_cover_the_release_window(locale: str) -> None:
    notes = rm.validate_notes_manifest()
    assert notes["release_version"] == "v2027.01.01"
    expected_changes = [
        ("find-your-first-exercise", (550, 547, 553), ("Stage 0", "C1")),
        ("sort-a-busy-week", (549,), ("A1", "A4")),
        ("pick-a-dinner-date", (546, 545, 553), ("B1", "B5", "Coding Agent")),
        ("plan-a-weekend-trip", (548,), ("C1", "C4", "Python")),
        ("explain-it-yourself-first", (552,), ({"zh-TW": "芒果", "zh-Hans": "芒果", "en": "mango"},)),
        ("stop-before-paying", (551, 552), ({"zh-TW": "付款前", "zh-Hans": "付款前", "en": "before paying"},)),
        ("try-it-with-a-friend", (553,), ("C2", "C4", "500")),
        ("claim-a-lunch", (543, 544, 545), ("360", "GitHub")),
        ("look-it-up-later", (545, 548, 549, 553), ("C3", "Claude Agent SDK", "Google ADK")),
        ("stop-after-three-tries", (550,), ("/goal", "CLAUDE.md", "AGENTS.md")),
    ]
    assert [change["id"] for change in notes["changes"]] == [row[0] for row in expected_changes]
    for change, (_, prs, terms) in zip(notes["changes"], expected_changes, strict=True):
        for term in terms:
            needle = term[locale] if isinstance(term, dict) else term
            assert needle.lower() in change[locale].lower(), (locale, change["id"], term)
        assert change["links"] == [
            f"https://github.com/WenyuChiou/awesome-agentic-ai-zh/pull/{pr}" for pr in prs
        ]


def test_validate_version_uses_utc_date(monkeypatch: pytest.MonkeyPatch) -> None:
    calls: list[object] = []

    class FixedUtcDateTime:
        @staticmethod
        def now(tz: object) -> object:
            calls.append(tz)
            return datetime(2026, 9, 8, 0, 5, tzinfo=rm.UTC)

    monkeypatch.setattr(rm, "datetime", FixedUtcDateTime)
    assert rm.validate_version("v2026.09.08") == date(2026, 9, 8)
    assert calls == [rm.UTC]


def test_release_notes_reject_a_different_dispatch_version() -> None:
    with pytest.raises(rm.ReleaseManifestError, match="not requested version"):
        rm.validate_notes_manifest(expected_version="v2026.08.31-2")


def test_assembled_pdf_source_expands_secondary_details() -> None:
    assembled = rm.assemble_markdown("zh-TW", "v2026.08.31")
    assert assembled.count("<!-- release-page:") == 41
    assert "<details" not in assembled.lower()
    assert "<summary" not in assembled.lower()
    assert '<div class="release-cover">' in assembled
    assert 'pagetitle: "awesome-agentic-ai-zh — AI Agent 學習地圖 — v2026.08.31"' in assembled
    assert '<div class="release-page-break" id="release-personal-a1"></div>' in assembled
    assert "https://img.shields.io/" not in assembled
    assert "https://contrib.rocks/image" not in assembled


@pytest.mark.parametrize("locale", rm.LOCALES)
def test_pdf_links_stay_in_the_pdf_or_go_online(locale: str) -> None:
    """Whoever downloads the PDF has no source files, so no link may point at one."""
    assembled = rm.assemble_markdown(locale, "v2026.08.31")
    entry = assembled.split('id="release-role-everyday-user"')[1].split("release-page-break")[0]
    for station in range(1, 5):
        assert f'href="#release-personal-a{station}"' in entry
    assert re.search(r"!\[[^\]]*\]\([^:)]*week-roadmap[^)]*\.png\)|<img\b[^>]*\bsrc=\"[^:\"]*week-roadmap", assembled)
    # A fragment is kept only when its id sits in the chapter that the link names.
    pages = {"a.md": "release-a", "b.md": "release-b"}
    owners = {"only-b": ["b.md"], "both": ["a.md", "b.md"]}
    for link, target in (("b.md#only-b", "#only-b"), ("b.md#both", "#release-b"), ("a.md#only-b", "#release-a"),
                         ("b.md#heading", "#release-b"), ("c.md#x", f"{rm.SOURCE_ROOT}c.md#x")):
        assert rm._link_inside_pdf(f"[x]({link})", "a.md", pages, owners) == f"[x]({target})"
    prose = rm.strip_code_blocks(assembled)
    links = re.findall(r'(?<!`)\]\(([^)\s]+)|<a\b[^>]*\bhref="([^"]+)"', prose)
    local = {url for pair in links for url in pair if url and not re.match(r"#|https?:|mailto:", url)}
    assert not {url for url in local if not re.search(r"\.(?:png|svg|webp|jpg|gif)$", url)}


def test_asset_names_are_exact_and_locale_specific() -> None:
    assert rm.asset_name("v2026.08.31", "zh-TW") == "awesome-agentic-ai-zh-v2026.08.31-zh-TW.pdf"
    assert rm.asset_name("v2026.08.31-2", "zh-Hans") == "awesome-agentic-ai-zh-v2026.08.31-2-zh-Hans.pdf"
    assert rm.asset_name("v2026.08.31", "en") == "awesome-agentic-ai-zh-v2026.08.31-en.pdf"


@pytest.mark.parametrize("term", ["**快取（cache）**像便條", "**缓存（cache）**像便条", "**Cache** is a note"])
def test_pdf_html_rejects_visible_unparsed_emphasis(term: str) -> None:
    with pytest.raises(rm.ReleaseManifestError, match="unparsed Markdown emphasis"):
        rm.prepare_pdf_html(f"<html><body><p>{term}</p></body></html>")


def test_pdf_html_preserves_literal_emphasis_in_code_and_styles() -> None:
    source = '<style>/* **literal** */</style><pre><code>**example**</code></pre><p><code>**inline**</code></p>'
    assert rm.prepare_pdf_html(source) == source


@pytest.mark.parametrize("term", ["快取（cache）", "缓存（cache）", "Cache"])
def test_pdf_reader_renders_core_terms_without_rewriting_code(term: str) -> None:
    pandoc = shutil.which("pandoc")
    if pandoc is None:
        pytest.skip("Pandoc runtime required; production prepare-html gate also checks visible emphasis")
    script = (rm.ROOT / "scripts/build-pdf.sh").read_text(encoding="utf-8")
    reader = re.search(r"--from=([^\s\\]+)", script)
    assert reader is not None
    source = (f'**{term}**像便條。\n\n`**literal**`\n\n```python\npattern = "**literal**"\n```\n'
              '\n<a id="legacy"></a>\n## Resources\n\n| Kind | URL |\n|---|---|\n'
              '| Official | https://example.com/ |\n\n- [ ] Task\n\n~~old~~\n'
              '\n<table><tr><th rowspan="2">Shared</th><td>First</td></tr>'
              '<tr><td>Second</td></tr></table>\n')
    result = subprocess.run([pandoc, "--from=" + reader.group(1), "--to=html5"],
                            input=source, text=True, encoding="utf-8", capture_output=True, check=True)
    assert f"<strong>{term}</strong>" in result.stdout
    assert '<code>**literal**</code>' in result.stdout
    assert '&quot;**literal**&quot;' in result.stdout
    assert '<h2 id="resources">Resources</h2>' in result.stdout
    assert result.stdout.count('<table>') == 2
    assert 'rowspan="2"' in result.stdout
    assert '<a href="https://example.com/"' in result.stdout
    assert '<del>old</del>' in result.stdout
    assert 'type="checkbox"' in result.stdout
    assert rm.prepare_pdf_html(result.stdout) == result.stdout


def test_pdf_table_text_keeps_whole_words() -> None:
    css = (rm.ROOT / "release" / "pdf.css").read_text(encoding="utf-8")
    header_rule = re.search(r"(?sm)^th \{(.*?)^\}", css)
    cell_rule = re.search(r"(?sm)^td \{(.*?)^\}", css)
    assert header_rule is not None
    assert "hyphens: none" in header_rule.group(1)
    assert "overflow-wrap: normal" in header_rule.group(1)
    assert "word-break: normal" in header_rule.group(1)
    assert cell_rule is not None
    assert "hyphens: none" in cell_rule.group(1)
    assert "overflow-wrap: normal" in cell_rule.group(1)
    assert "word-break: normal" in cell_rule.group(1)


def test_heading_normalization_never_swallows_across_pdf_lines() -> None:
    text = "unmatched [ and < symbols\nStage 5 — Claude Code Ecosystem\nlater ](text) and >"
    assert "stage5claudecodeecosystem" in rm._heading_key(text)


def test_pdf_validator_checks_every_heading_and_all_three_assets(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    manifest = rm.validate_pages_manifest()
    extracted: dict[str, bytes] = {}
    for locale in rm.LOCALES:
        name = rm.asset_name("v2026.08.31", locale)
        (tmp_path / name).write_bytes(b"%PDF-1.7\n" + b"0" * 12_000)
        extracted[name] = "\n".join(
            value
            for page in manifest["pages"]
            for value in (page["headings"][locale], page["body_markers"][locale])
        ).encode("utf-8")

    monkeypatch.setattr(rm.shutil, "which", lambda _: "pdftotext")

    def fake_run(command: list[str], **_: object) -> SimpleNamespace:
        if command[1] == "-bbox-layout":
            return SimpleNamespace(stdout=b'<html><page width="595" height="842"><word xMin="10" yMin="10" xMax="20" yMax="20">OK</word></page></html>', stderr=b"")
        return SimpleNamespace(stdout=extracted[Path(command[2]).name], stderr=b"")

    monkeypatch.setattr(rm.subprocess, "run", fake_run)
    payload = rm.validate_pdfs("v2026.08.31", tmp_path)
    assert set(payload["assets"]) == set(rm.LOCALES)
    assert all(row["headings_verified"] == 41 for row in payload["assets"].values())
    assert all(row["body_markers_verified"] == 41 for row in payload["assets"].values())
    assert all(row["geometry_pages_verified"] == 1 for row in payload["assets"].values())


def test_pdf_validator_rejects_headings_that_only_appear_in_the_toc(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    manifest = rm.validate_pages_manifest()
    extracted: dict[str, bytes] = {}
    for locale in rm.LOCALES:
        name = rm.asset_name("v2026.08.31", locale)
        (tmp_path / name).write_bytes(b"%PDF-1.7\n" + b"0" * 12_000)
        extracted[name] = "\n".join(
            page["headings"][locale] for page in manifest["pages"]
        ).encode("utf-8")

    monkeypatch.setattr(rm.shutil, "which", lambda _: "pdftotext")
    monkeypatch.setattr(
        rm.subprocess,
        "run",
        lambda command, **_: SimpleNamespace(
            stdout=(b'<html><page width="595" height="842"><word xMin="10" yMin="10" xMax="20" yMax="20">OK</word></page></html>'
                    if command[1] == "-bbox-layout" else extracted[Path(command[2]).name]),
            stderr=b""),
    )
    with pytest.raises(rm.ReleaseManifestError, match="missing page headings"):
        rm.validate_pdfs("v2026.08.31", tmp_path)


def test_pdf_validator_rejects_an_english_body_that_is_mostly_cjk(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    manifest = rm.validate_pages_manifest()
    extracted: dict[str, bytes] = {}
    for locale in rm.LOCALES:
        name = rm.asset_name("v2026.08.31", locale)
        (tmp_path / name).write_bytes(b"%PDF-1.7\n" + b"0" * 12_000)
        text = "\n".join(
            value
            for page in manifest["pages"]
            for value in (page["headings"][locale], page["body_markers"][locale])
        )
        if locale == "en":
            text += "\n" + "未翻譯正文" * 100
        extracted[name] = text.encode("utf-8")

    monkeypatch.setattr(rm.shutil, "which", lambda _: "pdftotext")
    monkeypatch.setattr(
        rm.subprocess,
        "run",
        lambda command, **_: SimpleNamespace(
            stdout=(b'<html><page width="595" height="842"><word xMin="10" yMin="10" xMax="20" yMax="20">OK</word></page></html>'
                    if command[1] == "-bbox-layout" else extracted[Path(command[2]).name]),
            stderr=b""),
    )
    with pytest.raises(rm.ReleaseManifestError, match="too much CJK"):
        rm.validate_pdfs("v2026.08.31", tmp_path)


def test_pdf_validator_rejects_broken_english_table_labels(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    manifest = rm.validate_pages_manifest()
    extracted: dict[str, bytes] = {}
    for locale in rm.LOCALES:
        name = rm.asset_name("v2026.08.31", locale)
        (tmp_path / name).write_bytes(b"%PDF-1.7\n" + b"0" * 12_000)
        text = "\n".join(
            value
            for page in manifest["pages"]
            for value in (page["headings"][locale], page["body_markers"][locale])
        )
        if locale == "en":
            text += "\nDeskto\np\nRecommen\ndation\n"
        extracted[name] = text.encode("utf-8")

    monkeypatch.setattr(rm.shutil, "which", lambda _: "pdftotext")
    monkeypatch.setattr(
        rm.subprocess,
        "run",
        lambda command, **_: SimpleNamespace(
            stdout=(b'<html><page width="595" height="842"><word xMin="10" yMin="10" xMax="20" yMax="20">OK</word></page></html>'
                    if command[1] == "-bbox-layout" else extracted[Path(command[2]).name]),
            stderr=b""),
    )
    with pytest.raises(rm.ReleaseManifestError, match="splits an English table label"):
        rm.validate_pdfs("v2026.08.31", tmp_path)


def test_pdf_html_marks_only_wide_tables_without_changing_content() -> None:
    narrow = '<table><tr><th>One</th><th>Two</th></tr><tr><td>a</td><td>b</td></tr></table>'
    cells = ''.join(f'<th>Column {i}</th>' for i in range(8))
    wide = '<table class="existing"><thead><tr>' + cells + '</tr></thead><tbody><tr><td colspan="8">Unchanged text &amp; URL https://example.com</td></tr></tbody></table>'
    source = '<html><body>' + narrow + wide + '</body></html>'
    result = rm.prepare_pdf_html(source)
    assert narrow in result
    assert 'class="existing release-wide-table"' in result
    assert result.replace('class="existing release-wide-table"', 'class="existing"') == source
    assert rm.prepare_pdf_html(result) == result


def test_pdf_html_wide_detection_counts_header_colspan_and_nested_tables() -> None:
    source = '<table><tr><th colspan="8">Wide</th></tr><tr><td><table><tr><td>Nested narrow</td></tr></table></td></tr></table>'
    result = rm.prepare_pdf_html(source)
    assert result.count('release-wide-table') == 1
    assert '<table><tr><td>Nested narrow' in result


def test_pdf_geometry_accepts_portrait_and_landscape_bounds() -> None:
    xml = '<html><page width="595" height="842"><word xMin="10" yMin="10" xMax="590" yMax="20">portrait</word></page><page width="842" height="595"><word xMin="10" yMin="10" xMax="800" yMax="20">landscape</word></page></html>'
    assert rm.validate_pdf_geometry(xml, name='fixture.pdf') == {'pages': 2, 'words': 2}


@pytest.mark.parametrize('word', [
    'xMin="590" yMin="10" xMax="600" yMax="20"',
    'xMin="-2" yMin="10" xMax="20" yMax="20"',
    'xMin="10" yMin="840" xMax="20" yMax="850"',
    'xMin="20" yMin="10" xMax="10" yMax="20"',
    'xMin="nan" yMin="10" xMax="20" yMax="20"',
])
def test_pdf_geometry_rejects_clipped_or_invalid_word_boxes(word: str) -> None:
    xml = f'<html><page width="595" height="842"><word {word}>bad</word></page></html>'
    with pytest.raises(rm.ReleaseManifestError):
        rm.validate_pdf_geometry(xml, name='fixture.pdf')


@pytest.mark.parametrize('xml', ['broken XML', '<html/>', '<html><page width="nan" height="842"/></html>'])
def test_pdf_geometry_fails_closed_on_missing_or_invalid_page_data(xml: str) -> None:
    with pytest.raises(rm.ReleaseManifestError):
        rm.validate_pdf_geometry(xml, name='fixture.pdf')


def test_wide_pdf_tables_keep_readable_font_and_natural_columns() -> None:
    css = (rm.ROOT / 'release/pdf.css').read_text(encoding='utf-8')
    assert '@page release-wide' in css and 'size: A4 landscape' in css
    assert 'table.release-wide-table' in css and 'page: release-wide' in css
    assert 'font-size: 8.5pt' in css
    assert 'table-layout: fixed' not in css  # It fitted the page but overlapped price cells.


@pytest.mark.parametrize("opening,expected", [
    ('<table data-class="tracking">', '<table data-class="tracking" class="release-wide-table">'),
    ('<table data-class="tracking" class="existing">', '<table data-class="tracking" class="existing release-wide-table">'),
    ('<table class="existing" data-class="tracking">', '<table class="existing release-wide-table" data-class="tracking">'),
    ("<table title='class=\"decoy\"'>", "<table title='class=\"decoy\"' class=\"release-wide-table\">"),
    ("<table title='class=\"decoy\"' class=\"existing\">", "<table title='class=\"decoy\"' class=\"existing release-wide-table\">"),
    ("<table CLASS='existing' title=\" data-class='tracking'\">", "<table CLASS='existing release-wide-table' title=\" data-class='tracking'\">"),
])
def test_pdf_wide_class_changes_only_the_actual_attribute(opening: str, expected: str) -> None:
    body = '<tr>' + ''.join('<th>Column</th>' for _ in range(8)) + '</tr></table>'
    source = opening + body
    result = rm.prepare_pdf_html(source)
    assert result == expected + body
    assert rm.prepare_pdf_html(result) == result
