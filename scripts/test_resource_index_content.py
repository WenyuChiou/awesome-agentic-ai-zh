"""Resource-hub reader path, grouping, and locale-mirror contracts."""

from __future__ import annotations

import re
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "zh-TW": ROOT / "resources/README.md",
    "en": ROOT / "resources/README.en.md",
    "zh-Hans": ROOT / "resources/README.zh-Hans.md",
}
PUBLIC_PAGES = {
    "zh-TW": ROOT / "RESOURCES.md",
    "en": ROOT / "RESOURCES.en.md",
    "zh-Hans": ROOT / "RESOURCES.zh-Hans.md",
}
REFERENCE_STEMS = (
    "study-plan", "glossary", "courses", "setup-guide",
    "cli-agents-guide", "cookbook", "mcp-skills-catalog", "agent-security",
    "model-training-guide", "advanced-rag", "agent-memory",
    "agent-paradigms", "schema-design-cheatsheet", "subagent-cookbook", "subagent-advanced",
    "style-guide",
)
SUFFIXES = {"zh-TW": "", "en": ".en", "zh-Hans": ".zh-Hans"}
CORE_LABELS = {
    "zh-TW": (
        "Reference（參考資料）",
        "Guide（指南）",
        "Cookbook（實作範例集）",
        "Catalog（目錄）",
        "Glossary（詞典）",
    ),
    "en": ("Reference", "Guide", "Cookbook", "Catalog", "Glossary"),
    "zh-Hans": (
        "Reference（参考资料）",
        "Guide（指南）",
        "Cookbook（实战示例集）",
        "Catalog（目录）",
        "Glossary（词典）",
    ),
}
QUICK_START = (
    "../branches/for-everyday-users.md#reminder-practice",
    "../stages/00-foundations.md",
    "study-plan.md",
    "courses.md",
    "../resources/first-python.md",
    "../resources/github-guide.md",
)


def _without_details(text: str) -> str:
    return re.sub(r"<details\b[^>]*>.*?</details>", "", text, flags=re.DOTALL)


def _locale_neutral_href(href: str) -> str:
    return re.sub(r"\.(?:en|zh-Hans)(?=\.md(?:#.*)?$)", "", href)


@pytest.mark.parametrize("locale", PAGES)
def test_task_router_and_all_grouped_reference_entrances_stay_visible(locale: str) -> None:
    text = PAGES[locale].read_text(encoding="utf-8")
    visible = _without_details(text)
    suffix = SUFFIXES[locale]

    assert visible.count('data-guide-index="true"') == 2
    directory = visible.split("## 📚", 1)[1].split("## 🔁", 1)[0]
    assert re.findall(r'href="([^"]+)"', directory) == [
        f"{stem}{suffix}.md" for stem in REFERENCE_STEMS
    ]
    assert f'href="../index{suffix}.md#course-map"' in visible

    for label in CORE_LABELS[locale]:
        assert f"**{label}**" in visible

    assert visible.index("## 🧭") < visible.index("## 🧩") < visible.index("## 📚")
    assert visible.index("## 📚") < visible.index("## 🔁") < visible.index("## ✅")


@pytest.mark.parametrize("locale", PAGES)
def test_tool_guide_names_the_tools_in_the_correct_row(locale: str) -> None:
    visible = _without_details(PAGES[locale].read_text(encoding="utf-8"))
    target = f'cli-agents-guide{SUFFIXES[locale]}.md'
    rows = [row for row in re.findall(r"<tr>(.*?)</tr>", visible, re.DOTALL)
            if f'href="{target}"' in row]
    assert len(rows) == 1
    assert all(name in rows[0] for name in ("OpenRouter", "Ollama", "OpenCode", "Pi"))
    choice, risk = {
        "zh-TW": ("開哪些權限、要不要付費", "先查風險和可用狀態"),
        "zh-Hans": ("开哪些权限、要不要付费", "先查风险和可用状态"),
        "en": ("choose permissions and whether to pay", "Check risks and availability"),
    }[locale]
    assert choice in rows[0]
    catalog = f'mcp-skills-catalog{SUFFIXES[locale]}.md'
    matches = [
        row for row in re.findall(r"<tr>(.*?)</tr>", visible, re.DOTALL)
        if f'href="{catalog}"' in row
    ]
    assert len(matches) == 1 and risk in matches[0]


@pytest.mark.parametrize("locale", PAGES)
def test_reference_table_uses_five_real_rowgroups_without_empty_category_cells(
    locale: str,
) -> None:
    text = PAGES[locale].read_text(encoding="utf-8")
    tables = re.findall(
        r'<div class="reader-reference-table"[^>]*>\s*(<table align="center">.*?</table>)\s*</div>',
        text, flags=re.DOTALL,
    )
    assert len(tables) == 1
    table = tables[0]
    groups = re.findall(r"<tbody>(.*?)</tbody>", table, flags=re.DOTALL)
    assert len(groups) == 5
    style = ROOT / f"resources/style-guide{SUFFIXES[locale]}.md"
    slash = "/" if locale == "en" else "／"
    assert slash.join("44341") in style.read_text(encoding="utf-8")

    for group, rows in zip(groups, (4, 4, 3, 4, 1), strict=True):
        assert len(re.findall(r"<tr>", group)) == rows
        assert group.count(f'scope="rowgroup" rowspan="{rows}"') == 1
        assert "<td></td>" not in group and "<th></th>" not in group


@pytest.mark.parametrize("page", PAGES.values())
def test_only_maintenance_depth_is_collapsed_and_stale_inventory_copy_is_gone(
    page: Path,
) -> None:
    text = page.read_text(encoding="utf-8")
    openings = re.findall(r"^<details\b[^>]*>", text, flags=re.MULTILINE)
    assert openings == ['<details markdown="1">']
    assert "<details open" not in text
    assert "NotebookLM" not in text
    assert re.search(r"~\s*\d+", text) is None
    assert "7 份 reference" not in text
    assert "7 references" not in text
    assert not re.search(r"12 (?:份|references)", text)
    assert "7 份参考" not in text


def test_all_grouped_references_really_have_three_locale_files() -> None:
    for stem in REFERENCE_STEMS:
        for suffix in SUFFIXES.values():
            assert (ROOT / f"resources/{stem}{suffix}.md").is_file()


def test_public_router_keeps_ordered_destinations_and_ratings_in_locale_parity() -> None:
    signatures: dict[str, list[tuple[str, str]]] = {}
    for locale, page in PUBLIC_PAGES.items():
        visible = _without_details(page.read_text(encoding="utf-8"))
        router = visible.split("## 📌", 1)[1].split("<a id=", 1)[0]
        rows = re.findall(r"\[[^]]+\]\(([^)]+)\)\s*<br>\s*(⭐+)\s*\|", router)
        assert len(rows) == 6, "Every destination must retain its own visible rating"
        signatures[locale] = [(_locale_neutral_href(href), rating) for href, rating in rows]

    assert signatures["en"] == signatures["zh-TW"]
    assert signatures["zh-Hans"] == signatures["zh-TW"]


def test_resource_hub_keeps_router_and_table_order_in_locale_parity() -> None:
    router_signatures: dict[str, list[str]] = {}
    table_signatures: dict[str, list[str]] = {}
    for locale, page in PAGES.items():
        visible = _without_details(page.read_text(encoding="utf-8"))
        router = visible.split("## 🧭", 1)[1].split("## 🧩", 1)[0]
        table = visible.split("## 📚", 1)[1].split("## 🔁", 1)[0]
        router_signatures[locale] = [
            _locale_neutral_href(markdown_href or html_href)
            for markdown_href, html_href in re.findall(r'\]\(([^)]+\.md(?:#[^)]*)?)\)|href="([^"]+\.md(?:#[^"]*)?)"', router)
        ]
        guides = ["../resources/github-guide.md", "../resources/first-python.md"]
        assert tuple(router_signatures[locale]) == QUICK_START
        public = _without_details(PUBLIC_PAGES[locale].read_text(encoding="utf-8"))
        for guide in guides:
            localized = guide.removeprefix("../").replace(".md", f"{SUFFIXES[locale]}.md")
            assert f"]({localized})" in public
        table_signatures[locale] = [
            _locale_neutral_href(href)
            for href in re.findall(r'href="([^"]+\.md)"', table)
        ]

    assert router_signatures["en"] == router_signatures["zh-TW"]
    assert router_signatures["zh-Hans"] == router_signatures["zh-TW"]
    assert table_signatures["en"] == table_signatures["zh-TW"]
    assert table_signatures["zh-Hans"] == table_signatures["zh-TW"]
