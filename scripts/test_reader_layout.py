"""Keep compact catalogs complete and mobile field labels readable."""

from html import unescape
from pathlib import Path
import re
import string
import unicodedata

import pytest

import mkdocs_hooks
from md_fences import code_line_flags
from own_language_pages import without_own_language


ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("entry", "identity", "use", "status", "limits")
ROLE_LAYOUTS = {
    "student": ((2, 2, 2), ("entry", "use", "status", "limits")),
    "developer": ((5, 6, 2, 1), ("entry", "identity", "surface", "use", "status")),
    "researcher": ((3, 4, 5, 2, 1), ("entry", "use", "status", "limits")),
    "teacher": ((3, 3, 3, 3), ("entry", "use", "status", "limits")),
    "knowledge-worker": ((4, 4, 2, 3, 2), ("entry", "use", "status", "limits")),
}


def compact_catalog(
    text: str,
    group_sizes: tuple[int, ...] = (4, 8, 4, 1),
    field_names: tuple[str, ...] = FIELDS,
) -> str:
    match = re.search(
        r'<div class="reader-resource-catalog" role="region" tabindex="0" '
        r'aria-label="[^"]+">\s*(<table align="center">.*?</table>)\s*</div>', text, re.S,
    )
    assert match, "Missing named, keyboard-focusable catalog region"
    table = match[1]
    assert len(re.findall(r'<th scope="col"(?: width="300")?>', table)) == 5
    assert "<details" not in table, "Resource facts must stay visible"
    groups = re.findall(r"<tbody>(.*?)</tbody>", table, re.S)
    assert len(groups) == len(group_sizes)
    for group, count in zip(groups, group_sizes):
        assert f'scope="rowgroup" rowspan="{count}"' in group
        rows = re.findall(r"<tr>(.*?)</tr>", group, re.S)
        assert len(rows) == count
        for row in rows:
            assert len(re.findall(r"<td\b[^>]*>", row)) == 4
            fields = re.findall(r'<div data-field="([^"]+)">(.*?)</div>', row, re.S)
            assert tuple(name for name, _ in fields) == field_names
            for name, value in fields:
                if name != "entry":
                    assert "⭐" not in value, "Rating duplicated into resource facts"
                if name in ("identity", "surface") and "surface" in field_names:
                    assert re.match(r"<strong>[^<]+</strong>", value)
                    value = re.sub(r"^<strong>[^<]+</strong>\s*", "", value)
                assert re.sub(r"<[^>]+>", "", value).strip(), f"Empty {name}"
            entry = fields[0][1]
            assert "<strong><a href=" in entry
            assert re.search(r'<td\b[^>]*><span data-field="rating">⭐{3,5}</span></td>', row)
            label = re.search(r'<a href="https://github.com/[^"]+">(.*?)</a>', entry)
            if label and ("surface" in field_names or "identity" not in field_names):
                assert "/" not in label[1], "Repository labels must omit the owner prefix"
                assert "<br>" not in label[1], "Repository labels must not force a line break"
    return table


@pytest.mark.parametrize("role", ROLE_LAYOUTS)
@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_role_catalogs_are_complete_grouped_and_visible(role: str, suffix: str) -> None:
    group_sizes, field_names = ROLE_LAYOUTS[role]
    text = (ROOT / f"branches/for-{role}{suffix}.md").read_text(encoding="utf-8")
    table = compact_catalog(text, group_sizes, field_names)
    assert len(re.findall(r'<div data-field="entry">', table)) == sum(group_sizes)
    assert len(re.findall(r'<a href="', table)) == sum(group_sizes)
    prefix = text[:text.index(table)]
    assert prefix.count("<details") == prefix.count("</details>")
    assert "## ⭐" in prefix
    visible = re.sub(r"<details\b.*?</details>", "", text, flags=re.S)
    assert table in visible, "Important resource fields were collapsed"


@pytest.mark.parametrize(
    ("role", "field"),
    [(role, field) for role, (_, fields) in ROLE_LAYOUTS.items() for field in fields[1:]],
)
def test_role_catalog_rejects_a_dropped_field(role: str, field: str) -> None:
    group_sizes, field_names = ROLE_LAYOUTS[role]
    text = (ROOT / f"branches/for-{role}.md").read_text(encoding="utf-8")
    changed, count = re.subn(rf'<div data-field="{field}">.*?</div>', "", text, count=1, flags=re.S)
    assert count == 1
    with pytest.raises(AssertionError):
        compact_catalog(changed, group_sizes, field_names)


@pytest.mark.parametrize("role", ROLE_LAYOUTS)
def test_role_catalog_rejects_a_rating_copied_into_status(role: str) -> None:
    group_sizes, field_names = ROLE_LAYOUTS[role]
    text = (ROOT / f"branches/for-{role}.md").read_text(encoding="utf-8")
    changed, count = re.subn(
        r'(<div data-field="status">.*?)</div>', r'\1 ⭐⭐⭐⭐⭐</div>', text, count=1, flags=re.S,
    )
    assert count == 1
    with pytest.raises(AssertionError, match="Rating duplicated"):
        compact_catalog(changed, group_sizes, field_names)


@pytest.mark.parametrize("role", ROLE_LAYOUTS)
@pytest.mark.parametrize("mutation", ("owner", "break"))
def test_role_catalog_rejects_owner_prefixes_and_forced_breaks(role: str, mutation: str) -> None:
    group_sizes, field_names = ROLE_LAYOUTS[role]
    text = (ROOT / f"branches/for-{role}.md").read_text(encoding="utf-8")
    pattern = r'(<div data-field="entry"><strong><a href="https://github.com/([^"/]+)/([^"/]+)">)([^<]+)(</a>)'
    def inject(match: re.Match[str]) -> str:
        label = f"{match[2]}/{match[4]}" if mutation == "owner" else f"{match[4]}<br>"
        return f"{match[1]}{label}{match[5]}"
    changed, count = re.subn(pattern, inject, text, count=1)
    assert count == 1
    error = "omit the owner prefix" if mutation == "owner" else "force a line break"
    with pytest.raises(AssertionError, match=error):
        compact_catalog(changed, group_sizes, field_names)


@pytest.mark.parametrize("role", ROLE_LAYOUTS)
def test_role_catalog_mirrors_keep_urls_ratings_and_group_order(role: str) -> None:
    group_sizes, field_names = ROLE_LAYOUTS[role]
    observations = []
    for suffix, locale in (("", "zh-TW"), (".en", "en"), (".zh-Hans", "zh-Hans")):
        text = (ROOT / f"branches/for-{role}{suffix}.md").read_text(encoding="utf-8")
        table = compact_catalog(without_own_language(text, locale), group_sizes, field_names)
        observations.append((
            re.findall(r'<a href="([^"]+)"', table),
            re.findall(r'<span data-field="rating">(⭐+)</span>', table),
            re.findall(r'rowspan="(\d+)"', table),
        ))
    assert observations[0] == observations[1] == observations[2]


@pytest.mark.parametrize(
    ("suffix", "identity", "surface"),
    (("", "核心身分：", "主要 Surface："),
     (".en", "Core identity:", "Main Surface:"),
     (".zh-Hans", "核心身份：", "主要 Surface：")),
)
def test_developer_identity_and_surface_are_visibly_distinct(
    suffix: str, identity: str, surface: str,
) -> None:
    text = (ROOT / f"branches/for-developer{suffix}.md").read_text(encoding="utf-8")
    assert text.count(f'<div data-field="identity"><strong>{identity}</strong>') == 14
    assert text.count(f'<div data-field="surface"><strong>{surface}</strong>') == 14


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_reply_examples_stress_prose_without_changing_copyable_prompts(suffix):
    text = (ROOT / f"tracks/personal/A3-save-the-method{suffix}.md").read_text(encoding="utf-8")
    flags = code_line_flags(text)
    for line, in_code in zip(text.split("\n"), flags, strict=True):
        if in_code:
            assert "**" not in line and not re.search(r"</?\w+>", line)

    # The first reply gives away what the learner is busy with. That part is in bold, so readers spot it.
    tone = text.split('id="skill-tone"', 1)[1].split('id="skill-write"', 1)[0]
    leak, = re.findall(r"^> [^\n]*?\*\*([^*\n]+)\*\*", tone, re.M)
    busy = {"": ("接小孩", "客戶簡報"), ".en": ("pick up my kid", "client presentation"), ".zh-Hans": ("接孩子", "客户汇报")}[suffix]
    assert all(reason in leak for reason in busy)
    # The reply that sounds like the learner keeps the greeting and drops the reasons.
    final = re.findall(r"^> [^\n]+", tone, re.M)[-1]
    assert not any(reason in final for reason in busy)


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_everyday_catalog_is_compact_complete_and_visible(suffix: str) -> None:
    text = (ROOT / f"resources/personal-assistant-reference{suffix}.md").read_text(encoding="utf-8")
    table = compact_catalog(text)
    assert len(re.findall(r'<div data-field="entry">', table)) == 17
    assert len(re.findall(r'<a href="', table)) == 17
    assert text.index("## ⭐") < text.index(table) < text.index("<details", text.index(table))
    # Track A stays in apps. Terminal assistants and Ollama are in B1, LM Studio in the setup guide.
    b1 = (ROOT / f"tracks/cli/A1-cli-intro{suffix}.md").read_text(encoding="utf-8")
    projects = b1.split('data-stage-projects="true"', 1)[1].split("</table>", 1)[0]
    for repo in ("anthropics/claude-code", "openai/codex", "anomalyco/opencode", "google-gemini/gemini-cli"):
        assert f'<a href="https://github.com/{repo}">' in projects
    setup = (ROOT / f"resources/setup-guide{suffix}.md").read_text(encoding="utf-8")
    assert '<a href="https://ollama.com/">Ollama</a>' in b1
    assert '<a href="https://lmstudio.ai/download">LM Studio</a>' in setup


@pytest.mark.parametrize("field", ("identity", "use", "status", "limits"))
def test_compact_catalog_rejects_losing_an_original_field(field: str) -> None:
    text = (ROOT / "resources/personal-assistant-reference.md").read_text(encoding="utf-8")
    changed, count = re.subn(rf'<div data-field="{field}">.*?</div>', "", text, count=1, flags=re.S)
    assert count == 1
    with pytest.raises(AssertionError):
        compact_catalog(changed)


def test_english_researcher_category_keeps_short_equivalent_words() -> None:
    text = (ROOT / "branches/for-researcher.en.md").read_text(encoding="utf-8")
    table = compact_catalog(text, *ROLE_LAYOUTS["researcher"])
    assert 'rowspan="5" align="center" valign="middle" width="80">Repeatable research and evidence</th>' in table
    assert ">Reproducibility and evidence</th>" not in table


def test_english_model_labels_keep_short_equivalent_names() -> None:
    text = (ROOT / "stages/01-llm-basics.en.md").read_text(encoding="utf-8")
    tables = re.findall(r'<table data-model-family="[^"]+" align="center">(.*?)</table>', text, re.S)
    assert len(tables) == 18
    for table in tables:
        for field, label in (("models", "Models"), ("limits", "Limits")):
            body = re.search(rf'<tbody data-field="{field}">(.*?)</tbody>', table, re.S)
            assert body
            header = re.search(r"<th[^>]*>(.*?)</th>", body[1], re.S)
            assert header and unescape(header[1]) == label


def test_enhanced_palette_hides_material_label_even_after_radio_change() -> None:
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf-8")
    # Material uses .md-option:checked + label:not([hidden]) after a theme switch.
    # Only the enhanced palette should suppress that fallback button.
    assert re.search(
        r"\.md-header \[data-aaz-palette\] \.md-option \+ label\.md-header__button\s*"
        r"\{\s*display:\s*none;",
        css,
    )


def test_layout_rules_do_not_shrink_or_hide_important_content() -> None:
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf-8")
    assert '.md-typeset .reader-resource-catalog' in css
    assert 'table-layout: fixed' in css
    assert 'outline: 2px solid var(--md-accent-fg-color)' in css
    labels = re.findall(
        r'\.md-typeset details\.model-family table\[data-model-family\] th \{([^}]+)\}', css,
    )
    assert labels and "overflow-wrap: normal" in labels[-1]
    assert "word-break: normal" in labels[-1]
    assert ".reader-resource-catalog .md-typeset__scrollwrap" in css
    assert ".reader-resource-catalog .md-typeset__table" in css
    catalog_rules = css[css.index("/* Resource facts stay visible"):css.index("/* Stage 0: grouped definitions")]
    assert "display: none" not in catalog_rules
    assert catalog_rules.count("white-space: nowrap") == 1
    assert ".reader-resource-catalog td:nth-of-type(2)" in catalog_rules


def test_phone_catalogs_use_full_width_instead_of_a_category_column() -> None:
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf-8")
    start = css.index("/* Phone catalogs: category heading, then full-width resources. */")
    phone = css[start:css.index("\n}", start)]
    assert "@media (max-width: 900px)" in phone
    for selector in ("table:not([class])", "tbody", "tr", 'th[scope="rowgroup"]', "td"):
        assert f".reader-resource-catalog {selector}" in phone
    assert "display: block" in phone and "inline-size: 100%" in phone
    assert "box-sizing: border-box" in phone
    assert "clip-path: inset(50%)" in phone  # column labels remain accessible
    assert 'div[data-field="identity"]' in phone and "font-size: inherit" in phone
    assert "width: 29%" not in css[start:]
    assert "display: none" not in phone
    # Check later overrides too, without matching unrelated GitHub-only hints.
    assert not re.search(
        r"\.reader-resource-catalog\b[^{}]*\{[^{}]*\bdisplay\s*:\s*none\b", css,
    )


def test_centered_markdown_table_renders_cells_links_and_alignment() -> None:
    """The docs renderer must parse wrapped Markdown and keep its content."""
    import xml.etree.ElementTree as ET

    import markdown

    source = (
        '<div align="center" markdown="1">\n\n'
        '| Description | Resource | Rating |\n'
        '|:---|---:|:---:|\n'
        '| Plain explanation | [Project](https://example.org/project) | ⭐⭐⭐⭐ |\n'
        '| Another explanation | Source | ⭐⭐⭐⭐⭐ |\n\n'
        '</div>\n'
    )
    rendered = markdown.markdown(source, extensions=["tables", "md_in_html"])
    root = ET.fromstring(rendered)
    assert root.tag == "div" and root.attrib["align"] == "center"
    table = root.find("table")
    assert table is not None and "| Description |" not in rendered
    headers = table.findall("./thead/tr/th")
    assert [h.text for h in headers] == ["Description", "Resource", "Rating"]
    assert [h.attrib.get("style") for h in headers] == [
        "text-align: left;", "text-align: right;", "text-align: center;",
    ]
    rows = table.findall("./tbody/tr")
    assert [["".join(c.itertext()) for c in row.findall("td")] for row in rows] == [
        ["Plain explanation", "Project", "⭐⭐⭐⭐"],
        ["Another explanation", "Source", "⭐⭐⭐⭐⭐"],
    ]
    assert rows[0].find("./td/a").attrib["href"] == "https://example.org/project"


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_stage07_explanations_are_left_aligned_and_deploy_is_bold(suffix: str) -> None:
    import markdown

    text = (ROOT / f"stages/07-multi-agent-production{suffix}.md").read_text(encoding="utf-8")
    # Preserve the reported Chinese flanking regression without guessing bold pairs.
    assert "**Deploy（部署）**是" not in text
    rendered = markdown.markdown(text, extensions=["extra"])
    assert re.search(r"<strong>Deploy(?:（部署）)?</strong>", rendered)
    assert "|---:|" not in text  # the stage order is explanatory text, not a numeric measure


# How many core terms each group of a page with a term list holds.
# Track A has only four terms a page, so its tables have no group column. Neither does the student
# page, which is also read on phones: a fourth column leaves two or three characters a line.
TERM_LISTS = {
    "branches/for-student": (6,),
    "tracks/personal/A1-read-messages": (4,),
    "tracks/personal/A2-check-calendar": (4,),
    "tracks/personal/A3-save-the-method": (4,),
    "tracks/personal/A4-every-sunday": (4,),
    "tracks/cli/A1-cli-intro": (4, 1),
    "tracks/cli/A2-cli-workflow": (3, 1),
    "stages/05-claude-code-ecosystem": (1, 2, 1),
    "tracks/cli/code-and-test": (2, 2),
    "stages/harness-and-loop": (2, 2, 2),
    "stages/review-and-trim": (2, 2, 2),
    "tracks/cli/A3-cli-production": (2, 2),
    "tracks/cli/shopping-list-lab": (3, 2),
    "tracks/cli/github-lab": (2, 2),
    "stages/03-tool-use-and-hello-agent": (4, 2),
    "stages/06-memory-rag": (3, 2, 2),
    "stages/04-agent-frameworks": (2, 3, 2),
    "stages/07-multi-agent-production": (3, 1, 2, 1),
}


@pytest.mark.parametrize("suffix", ("", ".zh-Hans", ".en"))
@pytest.mark.parametrize("stem", TERM_LISTS)
def test_core_terms_are_a_table_on_github_and_a_list_on_the_site(stem: str, suffix: str) -> None:
    text = (ROOT / f"{stem}{suffix}.md").read_text(encoding="utf-8")
    terms = text.split("## 🧩", 1)[1].split("\n## ", 1)[0]
    # The list itself is never folded. A short comparison after it may be.
    assert "<details" not in terms.split("</table>", 1)[0] and terms.count('class="reader-core-terms reader-terms-list"') == 1
    table = terms.split('<div class="reader-core-terms', 1)[1].split("</div>", 1)[0]
    # On GitHub, `nowrap` keeps a short group name such as 動手前 on one line.
    grouped = not stem.startswith(("tracks/personal/", "branches/for-student"))
    head = (
        r'<th scope="col" nowrap>[^<]+</th>(?:<th scope="col">[^<]+</th>){3}' if grouped
        # Without widths, a phone squeezes the plain-words column to two or three characters a line.
        else r'<th scope="col">[^<]+</th>(?:<th scope="col" width="32%">[^<]+</th>){2}'
    )
    assert re.search(rf"<tr>{head}</tr>", table)
    rows = []
    for group, size in zip(re.findall(r"<tbody>(.*?)</tbody>", table, re.S), TERM_LISTS[stem], strict=True):
        assert grouped == (f'<th scope="rowgroup" rowspan="{size}" align="center" valign="middle" nowrap>' in group)
        found = [re.findall(r"<td(?: nowrap)?>(.*?)</td>", row, re.S) for row in re.findall(r"<tr>(.*?)</tr>", group, re.S)]
        assert len(found) == size
        rows += found
    # Name, plain words and how this page uses it: none may go missing.
    assert all(len(row) == 3 and re.sub(r'<a id="[^"]+"></a>', "", row[0]).startswith("<strong>") and all(map(str.strip, row)) for row in rows)

    site = mkdocs_hooks.list_short_terms(text, locale={"": "zh-TW", ".en": "en", ".zh-Hans": "zh-Hans"}[suffix])
    items = re.findall(r"<li>(.*?)</li>", site, re.S)
    assert "reader-terms-list" not in site and len(items) == len(rows)
    dash, gap = (" — ", " ") if suffix == ".en" else (" ", "")
    assert items == [f"{term}{dash}{meaning}{gap}{use}" for term, meaning, use in rows]


def test_every_page_with_a_term_list_is_checked_here() -> None:
    marked = {
        path.relative_to(ROOT).as_posix()
        for folder in ("stages", "tracks", "branches", "resources", "examples")
        for path in (ROOT / folder).rglob("*.md")
        if 'class="reader-core-terms reader-terms-list"' in path.read_text(encoding="utf-8")
    }
    assert marked == {f"{stem}{suffix}.md" for stem in TERM_LISTS for suffix in ("", ".en", ".zh-Hans")}


@pytest.mark.parametrize("broken", (
    lambda text: text.replace("<tr><td><strong>", '<tr class="x"><td><strong>', 1),
    lambda text: re.sub(r"<thead>.*?</thead>\n", "", text, count=1, flags=re.S),
    lambda text: re.sub(r"<tbody>.*?</tbody>\n", "", text, flags=re.S),
    lambda text: re.sub(r"(<td><strong>[^<]+</strong></td>)<td>.*?</td>", r"\1", text, count=1),
), ids=("row it cannot read", "no header", "no terms", "missing cell"))
def test_a_broken_term_table_stops_the_build(broken) -> None:
    text = (ROOT / "tracks/cli/A1-cli-intro.md").read_text(encoding="utf-8")
    terms = '<div class="reader-core-terms' + text.split('<div class="reader-core-terms', 1)[1].split("</div>", 1)[0] + "</div>"
    assert "<ul>" in mkdocs_hooks.list_short_terms(terms, locale="zh-TW")
    assert broken(terms) != terms
    with pytest.raises(ValueError):
        mkdocs_hooks.list_short_terms(broken(terms), locale="zh-TW")


def test_only_marked_term_tables_become_a_list() -> None:
    text = (ROOT / "stages/00-foundations.md").read_text(encoding="utf-8")
    assert 'class="reader-core-terms"' in text
    assert mkdocs_hooks.list_short_terms(text, locale="zh-TW") == text


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_b1_groups_the_five_visible_terms(suffix: str) -> None:
    text = (ROOT / f"tracks/cli/A1-cli-intro{suffix}.md").read_text(encoding="utf-8")
    terms = text.split("## 🧩", 1)[1].split("\n## ", 1)[0]
    assert not re.search(r"^\|", terms, re.M)
    labels = ("Coding agent" if suffix == ".en" else "Coding Agent", "Requirement", "Workspace", "Permission", "Prototype")
    for name, label in zip(re.findall(r"<td><strong>(.*?)</strong></td>", terms), labels, strict=True):
        assert label in name
    # The guide linked from B1 now separates the assistant from the model behind it.
    assert f"resources/cli-agents-guide{suffix}.md" in text
    guide = (ROOT / f"resources/cli-agents-guide{suffix}.md").read_text(encoding="utf-8")
    for label in ("LLM", "Provider API", "Router", "Local runtime"):
        row = re.search(rf'<tr><th scope="row">{label}</th>(.*?)</tr>', guide)
        assert row and all(cell.strip() for cell in re.findall(r"<td>(.*?)</td>", row[1]))
        assert len(re.findall(r"<td>", row[1])) == 3


@pytest.mark.parametrize("suffix", ("", ".zh-Hans", ".en"))
def test_b1_uses_the_responsive_project_table_for_each_rating(suffix):
    text = (ROOT / f"tracks/cli/A1-cli-intro{suffix}.md").read_text(encoding="utf8")
    projects = text.split("## 🎯", 1)[1].split("## ✅", 1)[0]
    assert 'class="reader-resource-catalog"' in projects and 'data-stage-projects="true"' in projects
    rows = re.findall(r"<tr>(.*?)</tr>", projects, re.S)[1:]
    assert len(rows) == 11
    for row in rows:
        cells = re.findall(r"<td\b[^>]*>(.*?)</td>", row, re.S)
        assert re.fullmatch(r'<span data-field="rating">⭐{3,5}</span>', cells[1])


def test_mobile_table_enhancement_ships_with_the_site():
    asset = "docs/javascripts/reading-tables.js"
    for manifest in ("mkdocs.yml", "scripts/build-docs-tree.py"):
        assert asset in (ROOT / manifest).read_text(encoding="utf8")
    assert (ROOT / asset).is_file()
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf8")
    assert "[data-reading-table]" in css and "[data-reading-label]" in css
    # Without tablesort, the theme's sort arrow only looks clickable.
    assert "th[role=columnheader]::after { content: none; }" in css
    # Only a phone drops the column names of the core terms; a small tablet keeps them.
    before = css[:css.index(".md-typeset .reader-core-terms thead {")]
    assert before[before.rindex("@media"):].startswith("@media (max-width: 600px) {")


def test_sections_that_open_on_demand_ship_with_their_script_and_print_in_full():
    asset = "docs/javascripts/sections.js"
    config = (ROOT / "mkdocs.yml").read_text(encoding="utf8")
    for manifest in (config, (ROOT / "scripts/build-docs-tree.py").read_text(encoding="utf8")):
        assert asset in manifest
    # That feature rewrites the address while scrolling and fights with links into closed sections.
    assert "navigation.tracking" not in config
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf8")
    printed = css[css.index("@media print", css.index("details.aaz-fold")):]
    assert "details.aaz-fold::details-content { block-size: auto; content-visibility: visible; }" in printed


@pytest.mark.parametrize("suffix", ("", ".zh-Hans", ".en"))
def test_google_cli_guide_and_first_lesson_distinguish_accounts(suffix):
    for stem in ("tracks/cli/A1-cli-intro", "resources/cli-agents-guide"):
        text = (ROOT / f"{stem}{suffix}.md").read_text(encoding="utf8")
        assert "google-gemini.github.io/gemini-cli" not in text
        assert "https://antigravity.google/product/antigravity-cli" in text
        assert "Google AI Pro" in text and "Ultra" in text
        checked = "2026-12-16"
        if stem == "tracks/cli/A1-cli-intro":
            marker = re.search(r"verified_on=(\d{4}-\d{2}-\d{2});", text)
            assert marker
            checked = marker[1]
        assert f"{checked} UTC" in text.split("Google AI Pro", 1)[1].split("\n##", 1)[0]
        assert "Code Assist" in text and "Vertex AI" in text
        assert "https://geminicli.com/docs/" in text


def test_resource_table_columns_add_up_to_the_table_width():
    """Above 100%, the browser takes the extra from the last column, which holds the most text."""
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf-8")
    table = ".md-typeset .reader-resource-catalog"

    def width(selector: str) -> float:
        rule = re.search(re.escape(selector) + r"(?:,[^{}]*)?\s*\{\s*width: ([\d.]+)%", css)
        assert rule, selector
        return float(rule[1])

    first, second, third, fourth, fifth = (
        width(f"{table} thead th:{place}")
        for place in ("first-child", "nth-child(2)", "nth-child(3)", "nth-child(4)", "nth-child(5)")
    )
    assert first + second + third + fourth + fifth == 100
    # Four columns, without a rating.
    assert first + second + 2 * width(f"{table} table:has(thead th:nth-child(4):last-child) thead th:nth-child(n+3)") == 100
    # Long document names.
    named = f'{table} table:has(thead th:nth-child(2)[width="300"]) thead th:nth-child'
    assert first + width(f"{named}(2)") + third + width(f"{named}(4)") + width(f"{named}(5)") == 100
    # Stage 3 and 4 projects.
    staged = f"{table}[data-stage-projects] thead th"
    assert width(f"{staged}:first-child") + sum(width(f"{staged}:nth-child({n})") for n in (2, 3, 4, 5)) == 100


def test_phone_comparisons_leave_room_for_both_column_headings():
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf8")
    rule = re.search(r'table\[data-reading-table="2"\]:not\(\[class\]\) :is\(th, td\) \{([^}]+)\}', css)
    assert rule and "min-inline-size: 6em" in rule[1]


def test_code_colours_stay_readable_in_both_schemes():
    def luminance(colour):
        parts = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        red, green, blue = (c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4 for c in parts)
        return .2126 * red + .7152 * green + .0722 * blue

    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf8")
    light, dark = css.split('body[data-md-color-scheme="slate"][data-md-color-primary] {', 1)
    for scheme in (light, dark.split("}", 1)[0]):
        paper = luminance(re.search(r"--aaz-code: (#\w{6});", scheme)[1])
        colours = re.findall(r"--md-code-hl-\w+-color: (#\w{6});", scheme)
        assert len(colours) == 6
        for colour in colours:
            low, high = sorted((luminance(colour), paper))
            assert (high + .05) / (low + .05) >= 4.5, colour


def test_stage_zero_prompts_wrap_clear_of_the_copy_button():
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf8")
    rule = re.search(r":has\(#expense-practice\) \.highlight pre > code \{([^}]+)\}", css)
    assert rule and "white-space: pre-wrap" in rule[1]
    assert "overflow-wrap: anywhere" in rule[1]
    assert "padding-inline-end: 2.5rem" in rule[1]


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_track_b_outcomes_and_copyable_rules(suffix: str) -> None:
    def lesson(stem):
        return (ROOT / f"{stem}{suffix}.md").read_text(encoding="utf-8")

    for stem in ("A1-cli-intro", "code-and-test", "A2-cli-workflow", "A3-cli-production"):
        goals = lesson(f"tracks/cli/{stem}").split("## 📌", 1)[1].split("<details", 1)[0].split("\n## ", 1)[0]
        assert 4 <= len(re.findall(r"^- ", goals, re.M)) <= 6

    # Each B1 exercise shows, outside every fold, what the reader should end up seeing.
    b1 = re.sub(r"<details\b.*?</details>", "", lesson("tracks/cli/A1-cli-intro"), flags=re.S)
    counts = {"": ("**1 人**", "**3 人**", "**2 人**"), ".zh-Hans": ("**1 人**", "**3 人**", "**2 人**"),
              ".en": ("**1**", "**3**", "**2**")}[suffix]
    outcomes = {"dinner-ask": ("`plan.txt`",), "dinner-first": ("`index.html`", *counts), "ledger-b1": (counts[1],)}
    for anchor, results in outcomes.items():
        exercise = b1.split(f'id="{anchor}"', 1)[1].split("### ", 1)[1].split("\n### ", 1)[0].split("\n## ", 1)[0]
        prose = re.sub(r"```.*?```", "", exercise, flags=re.S)
        assert all(result in prose for result in results), anchor
    # The optional Git lab must save a correct README, even when starting from a fresh kit.
    setup = lesson("tracks/cli/shopping-list-lab").split('id="recipe-run"', 1)[1].split("git init", 1)[0]
    assert "`README.txt`" in setup and "`python shopping.py`" in setup

    # The Track A steps never pick a time, tell others the learner's plans or send anything. The Track B requests say what to
    # leave alone, how many tries are allowed, and that saving or sharing waits for the reader.
    cards = {
        ("tracks/personal/A3-save-the-method", "skill-write", "text"): {
            "": ("一項寫一行", "標「待確認」", "還沒對行事曆", "時間讓我自己選", "不說我在忙什麼", "不要寄出"),
            ".zh-Hans": ("一项写一行", "标“待确认”", "还没对日历", "时间让我自己选", "不说我在忙什么", "不要发出去"),
            ".en": ("one line per item", 'write "to confirm"', "not checked yet", "Let me choose\n   the times",
                    "Don't say what\n   I'm busy with", "Don't send anything"),
        },
        ("tracks/cli/A2-cli-workflow", "cli-5", "markdown"): {
            "": ("沒回覆的人不算有空", "由我決定", "一次只改我說的那件事"),
            ".zh-Hans": ("没回复的人不算有空", "由我决定", "一次只改我说的那件事"),
            ".en": ("No reply doesn't\ncount as free", "let me\nchoose", "Change only the one\nthing I ask for"),
        },
        ("tracks/cli/A3-cli-production", "fix-until-pass", "text"): {
            "": ("只改 index.html", "不要改考題", "六題全部重跑", "最多改 3 次", "說明卡在哪一題"),
            ".zh-Hans": ("只改 index.html", "不要改考题", "六题全部重跑", "最多改 3 次", "说明卡在哪一题"),
            ".en": ("Only edit\n   index.html", "Don't\n   change the cases", "run all six again", "3 edits at\n   most", "say which\ncase is stuck"),
        },
        ("tracks/cli/shopping-list-lab", "fix-it", "text"): {
            "": ("只改 shopping.py", "不要改測試", "python -m unittest"),
            ".zh-Hans": ("只改 shopping.py", "不要改测试", "python -m unittest"),
            ".en": ("Edit only shopping.py", "Keep tests unchanged", "python -m unittest"),
        },
        ("tracks/cli/github-lab", "run-the-flow", "text"): {
            "": ("先寫測試", "最多改三次", "分享前檢查", "不要提交或上傳"),
            ".zh-Hans": ("先写测试", "最多改三次", "分享前检查", "不要提交或上传"),
            ".en": ("Write the\ntests first", "three edits\nat most", "share check", "Don't commit or push"),
        },
    }
    for (stem, anchor, language), fields in cards.items():
        section = lesson(stem).split(f'id="{anchor}"', 1)[1]
        card = section.split(f"```{language}\n", 1)[1].split("\n```", 1)[0]
        assert all(value in card for value in fields[suffix])


def all_pages() -> list[Path]:
    folders = ("branches", "examples", "resources", "stages", "tracks", "walkthroughs")
    return [*ROOT.glob("*.md"), *(page for folder in folders for page in (ROOT / folder).rglob("*.md"))]


def test_every_table_tells_a_screen_reader_which_cells_head_a_column() -> None:
    heads = [
        (page.relative_to(ROOT).as_posix(), re.findall(r"<th\b[^>]*>", head))
        for page in all_pages()
        for head in re.findall(r"<thead\b.*?</thead>", page.read_text(encoding="utf-8"), re.S)
    ]
    assert len(heads) > 100
    assert [page for page, cells in heads if not all('scope="col' in cell for cell in cells)] == []


def headings_inside_a_box(text: str) -> list[str]:
    found, depth = [], 0
    for line, code in zip(text.split("\n"), code_line_flags(text)):
        if code:
            continue
        depth += bool(re.match(r"\s*<details\b", line)) - bool(re.match(r"\s*</details\s*>", line))
        if depth and re.match(r"#{1,6}\s", line):
            found.append(line)
    return found


def test_no_title_hides_inside_a_box() -> None:
    """A link to such a title may lead nowhere. Bold labels do the same job inside a box."""
    box = "<details markdown=\"1\">\n<summary>More</summary>\n\n{}\n\n</details>\n\n## Next\n"
    assert headings_inside_a_box(box.format("### Hidden")) == ["### Hidden"]
    assert headings_inside_a_box(box.format("```bash\n# A comment\n```\n\n**Label**")) == []
    # Maintainer notes keep old designs in boxes, and the large catalog opens one category at a time.
    exempt = ("CLAUDE", "CHANGELOG", "DESIGN", "mcp-skills-catalog")
    pages = [page for page in all_pages() if not page.name.startswith(exempt)]
    assert len(pages) > 200
    hidden = {page.relative_to(ROOT).as_posix(): headings_inside_a_box(page.read_text(encoding="utf-8")) for page in pages}
    assert {page: titles for page, titles in hidden.items() if titles} == {}


BLOCK = ("address|article|aside|blockquote|center|dd|details|dialog|div|dl|dt|fieldset|figcaption|figure|footer|form|"
         "h[1-6]|header|hr|li|main|nav|ol|p|section|summary|table|tbody|td|tfoot|th|thead|tr|ul")
STARTS_HTML = re.compile(rf" {{0,3}}</?(?:{BLOCK})(?:\s|/?>|$)", re.I)
LONE_TAG = re.compile(r" {0,3}(?:<[a-zA-Z][\w-]*(?:\s[^<>]*)?/?>|</[a-zA-Z][\w-]*\s*>)\s*$")


def shown_as_typed(text: str) -> list[str]:
    """Titles and bold words that the site formats but GitHub prints with their # or ** marks."""
    found, in_html, above = [], False, ""
    # GitHub counts ASCII marks and Unicode punctuation, not other symbols.
    punctuation = lambda mark: mark in string.punctuation or unicodedata.category(mark)[0] == "P"
    word = lambda mark: bool(mark) and not mark.isspace() and not punctuation(mark)
    for line, code in zip(text.split("\n"), code_line_flags(text)):
        # HTML runs on until a blank line, so a title anywhere below a tag is still HTML.
        if not line.strip():
            in_html = False
        elif not code and (STARTS_HTML.match(line) or (not above.strip() and LONE_TAG.match(line))):
            in_html = True
        if in_html and not code and (re.match(r" {0,3}#{1,6}\s", line) or re.search(r"\*\*\S|\]\(", re.sub(r"`[^`]*`", "", line))):
            found.append(line)
        above = line
        plain = "" if code else re.sub(r"`[^`]*`", "`code`", line)
        marks = [mark.start() for mark in re.finditer(r"\*\*", plain)]
        for start, end in zip(marks[::2], marks[1::2]):
            # Punctuation just inside the marks needs a space or punctuation just outside them.
            opens = punctuation(plain[start + 2]) and word(plain[max(start - 1, 0):start])
            closes = punctuation(plain[end - 1]) and word(plain[end + 2:end + 3])
            if opens or closes:
                found.append(line)
    return found


def test_github_formats_every_title_and_bold_word() -> None:
    assert shown_as_typed("**切分（Chunking）**是") and shown_as_typed("叫**「切分」**。")
    assert shown_as_typed("</details>\n## Next") == ["## Next"]
    assert shown_as_typed('</details>\n<a id="12"></a>\n## 12.') == shown_as_typed("</ul>\n## 12.") == ["## 12."]
    assert shown_as_typed("**切分**（Chunking）是 **`a`** 和**工具**。升到**26℃**時\n```text\n**（a）**b\n```") == []
    assert shown_as_typed('</details>\n\n<a id="next"></a>\n\n## Next') == []
    pages = [page for page in all_pages() if not page.name.startswith("CHANGELOG")]
    typed = {page.relative_to(ROOT).as_posix(): shown_as_typed(page.read_text(encoding="utf-8")) for page in pages}
    assert {page: lines for page, lines in typed.items() if lines} == {}
    # With "middle", GitHub draws an icon a few pixels below the words next to it.
    low = re.compile(r"""<img [^>]*\balign=["']?middle""")
    assert [page.relative_to(ROOT).as_posix() for page in pages if low.search(page.read_text(encoding="utf-8"))] == []


def test_a_practice_section_holds_only_exercises() -> None:
    """The site names the ### titles under a closed section, so a note there would look like one more exercise."""
    exercise = re.compile(r"(?:(?:核心)?(?:練習|练习) |(?:Core )?[Ee]xercise )\d+|A\d · ")
    found = 0
    for page in all_pages():
        text = page.read_text(encoding="utf-8")
        prose = "\n".join(line for line, code in zip(text.split("\n"), code_line_flags(text)) if not code)
        for section in re.split(r"^## ", prose, flags=re.M)[1:]:
            titles = re.findall(r"^### (.+)", section, re.M)
            exercises = [title for title in titles if exercise.match(title)]
            assert exercises in ([], titles), page.relative_to(ROOT).as_posix()
            found += bool(exercises)
    assert found > 30


def test_every_stop_keeps_the_seven_signposts() -> None:
    # Stage 0 shows the same signposts as pictures, so its titles carry no symbols.
    stops = [page for folder in ("stages", "tracks/cli") for page in (ROOT / folder).glob("*.md")
             if not page.name.startswith(("00-", "DESIGN"))]
    assert len(stops) == 54
    missing = {}
    for page in stops:
        titles = set(re.findall(r"^## (.)", page.read_text(encoding="utf-8"), re.M))
        if lost := set("📌🚪🧩📚🛠🎯✅") - titles:
            missing[page.relative_to(ROOT).as_posix()] = lost
    assert missing == {}


def test_a_check_date_is_never_hidden_from_the_reader() -> None:
    # Only the machine marker at the top of a page may keep a date in a comment.
    hidden = [
        (page.relative_to(ROOT).as_posix(), comment)
        for page in all_pages()
        for comment in re.findall(r"<!--.*?-->", page.read_text(encoding="utf-8"), re.S)
        if re.search(r"\b20\d\d-\d\d-\d\d\b", comment) and not comment.startswith("<!-- freshness:")
    ]
    assert hidden == []


# These pages give fewer stars on purpose, and the same row says why.
FEWER_STARS = {
    "https://github.com/anthropics/skills": "resources/cookbook",
    "https://github.com/f/prompts.chat": "branches/for-teacher",
    "https://github.com/run-llama/llama_index": "resources/agent-build-reference",
    "https://platform.claude.com/docs/en/get-started": "stages/01-llm-basics",
}


def test_a_resource_has_the_same_stars_on_every_page() -> None:
    found: dict[str, dict[int, set[str]]] = {}
    for page in all_pages():
        if page.name.startswith(("CHANGELOG", "DESIGN", "style-guide")):
            continue
        text, rows = page.read_text(encoding="utf-8"), re.compile(r"<tr\b.*?</tr>", re.S)
        for row in rows.findall(text) + rows.sub("", text).splitlines():
            ratings, link = set(re.findall("⭐+", row)), re.search(r'https?://[^\s"<>)|]+', row)
            guide = re.search(r'(?:\]\(|href=")(?!\w+:)([^)"#\s]+?)(?:\.en|\.zh-Hans)?\.md\b', row)
            if (link or guide) and len(ratings) == 1:
                if link:
                    # A folder inside a repository belongs to that repository.
                    repository = re.match(r"https://github\.com/[\w.-]+/[\w.-]+", link[0])
                    url = (repository[0] if repository else re.sub(r"[#?].*", "", link[0])).rstrip("/").lower()
                else:  # one of our own guides, the same one in every language
                    url = (page.parent / guide[1]).resolve().relative_to(ROOT).as_posix()
                found.setdefault(url, {}).setdefault(len(ratings.pop()), set()).add(page.relative_to(ROOT).as_posix())
    assert len(found) > 200
    fewer = {url: [pages for _, pages in sorted(stars.items())[:-1]] for url, stars in found.items() if len(stars) > 1}
    locales = ("", ".en", ".zh-Hans")
    assert fewer == {url: [{f"{page}{locale}.md" for locale in locales}] for url, page in FEWER_STARS.items()}


BRAND_ICON_PAGES = {
    "tracks/cli/A1-cli-intro": 42,
    "tracks/cli/A2-cli-workflow": 23,
    "stages/05-claude-code-ecosystem": 14,
    "resources/coding-agent-reference": 5,
    "resources/cli-agents-guide": 17,
    "resources/setup-guide": 16,
    "branches/for-developer": 16,
    "resources/personal-assistant-reference": 13,
    "tracks/personal/A1-read-messages": 13,
    "tracks/personal/A2-check-calendar": 12,
    "tracks/personal/A3-save-the-method": 7,
    "tracks/personal/A4-every-sunday": 10,
}


@pytest.mark.parametrize(("stem", "count"), BRAND_ICON_PAGES.items())
def test_assistant_names_keep_the_same_brand_icons_in_every_locale(stem: str, count: int) -> None:
    sources = (ROOT / "resources/ui/brands/product-icon-sources.txt").read_text(encoding="utf-8")
    seen = []
    for suffix in ("", ".en", ".zh-Hans"):
        path = ROOT / f"{stem}{suffix}.md"
        tags = re.findall(r'<img class="aaz-brand-icon"[^>]*>', path.read_text(encoding="utf-8"))
        icons = [re.search(r'src="([^"]+)"', tag)[1] for tag in tags]
        # The name is right next to the icon, so a screen reader should not hear it twice.
        assert all(re.search(r"alt=(?:\"\"|'')", tag) for tag in tags)
        assert all('align="absmiddle"' in tag for tag in tags)
        assert all((path.parent / icon).resolve().is_file() for icon in icons)
        seen.append(icons)
    assert len(seen[0]) == count and seen[0] == seen[1] == seen[2]
    for icon in ("github-copilot", "opencode", "goose", "cline", "pi", "openhands"):
        assert f"{icon}.svg: " in sources


def test_menus_cards_and_the_footer_break_between_words() -> None:
    # Without it the phone menu read 路線 C — 自己建一 / 套 Agentic Workflow.
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf-8")
    rule = re.search(r"\.md-sidebar :is\(\.md-nav__link \.md-ellipsis, label\.md-nav__title\) \{([^}]*)\}", css)
    assert rule, "the menu entries and the phone menu title share one rule"
    assert "word-break: keep-all" in rule[1] and "text-wrap: balance" in rule[1]
    # Under keep-all, Safari breaks only at a space or a <wbr>. A card needs both rules to stay inside its box.
    task = re.search(r"\.md-typeset \.aaz-role-task \{([^}]*)\}", css)
    assert task and "word-break: keep-all" in task[1] and "overflow-wrap: anywhere" in task[1]
    assert ":is(.md-sidebar, .md-footer) .aaz-menu-word { white-space: nowrap; }" in css
