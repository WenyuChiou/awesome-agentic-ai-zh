"""Course-map reader path, source, grouping, and locale-mirror contracts."""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "zh-TW": ROOT / "resources/courses.md",
    "en": ROOT / "resources/courses.en.md",
    "zh-Hans": ROOT / "resources/courses.zh-Hans.md",
}
READMES = {
    "zh-TW": ROOT / "README.md",
    "en": ROOT / "README.en.md",
    "zh-Hans": ROOT / "README.zh-Hans.md",
}
FRESHNESS = (
    "<!-- freshness: canonical=resources/courses.md; "
    "verified_on=2026-12-16; "
    "scope=course-availability,cost,certificate,assessment,repository-status; "
    "max_age_days=90 -->"
)
COURSE_PAIRS = (
    ("https://huggingface.co/learn/agents-course", "⭐⭐⭐⭐⭐"),
    ("https://github.com/microsoft/ai-agents-for-beginners", "⭐⭐⭐⭐"),
    ("https://github.com/datawhalechina/hello-agents", "⭐⭐⭐⭐⭐"),
    ("https://www.deeplearning.ai/courses/agentic-ai", "⭐⭐⭐⭐⭐"),
    ("https://academy.claude.com/", "⭐⭐⭐⭐"),
    ("https://huggingface.co/learn/context-course/unit0/introduction", "⭐⭐⭐⭐"),
    ("https://academy.langchain.com/courses/intro-to-langgraph", "⭐⭐⭐⭐"),
    ("https://academy.langchain.com/courses/deep-agents-with-langgraph", "⭐⭐⭐⭐"),
    ("https://www.kaggle.com/learn-guide/5-day-agents", "⭐⭐⭐⭐"),
    (
        "https://www.coursera.org/professional-certificates/ibm-rag-and-agentic-ai",
        "⭐⭐⭐⭐",
    ),
    ("https://www.coursera.org/specializations/ai-agents", "⭐⭐⭐⭐"),
    (
        "https://www.nvidia.cn/training/certification/generative-ai-llm-learning-path/",
        "⭐⭐⭐⭐",
    ),
    ("https://edu.aliyun.com/certification/cldm02", "⭐⭐⭐"),
)
EXTERNAL_URLS = (
    "https://academy.claude.com/courses/ai-fluency-framework-foundations",
    "https://huggingface.co/learn/agents-course",
    "https://github.com/microsoft/ai-agents-for-beginners",
    "https://github.com/datawhalechina/hello-agents",
    "https://www.deeplearning.ai/courses/agentic-ai",
    "https://academy.claude.com/",
    "https://academy.langchain.com/courses/intro-to-langgraph",
    "https://huggingface.co/learn/context-course/unit0/introduction",
    "https://academy.langchain.com/courses/deep-agents-with-langgraph",
    "https://www.coursera.org/professional-certificates/ibm-rag-and-agentic-ai",
    "https://www.coursera.org/specializations/ai-agents",
    "https://huggingface.co/learn/agents-course/unit1/tools",
    "https://huggingface.co/learn/context-course/en/unit1/introduction",
    "https://huggingface.co/learn/context-course/en/unit2/introduction",
    "https://huggingface.co/learn/context-course/en/unit5/introduction",
    "https://huggingface.co/learn/agents-course/en/unit3/agentic-rag/agentic-rag",
    "https://huggingface.co/learn/agents-course/en/bonus-unit2/introduction",
    *(url for url, _ in COURSE_PAIRS),
    "https://github.com/datawhalechina/agentic-ai",
)
CORE_LABELS = {
    "zh-TW": (
        "Course（課程）",
        "Certificate of Completion（完成證書）",
        "Skill Badge（技能徽章）",
        "Professional Certificate（專業課程證書）",
        "Certification Exam（認證考試）",
    ),
    "en": (
        "Course",
        "Certificate of Completion",
        "Skill Badge",
        "Professional Certificate",
        "Certification Exam",
    ),
    "zh-Hans": (
        "Course（课程）",
        "Certificate of Completion（完成证书）",
        "Skill Badge（技能徽章）",
        "Professional Certificate（专业课程证书）",
        "Certification Exam（认证考试）",
    ),
}
PRACTICE_LINES = {
    "zh-TW": (
        "請整理待辦清單。",
        "誰負責什麼？何時完成？",
        "沒給期限就填「未定」。",
        "小安週五前交海報草稿。",
        "小林負責訂會議室。",
    ),
    "en": (
        "Make a task list.",
        "Who, what and when?",
        "No date? Write “TBD”.",
        "An’s poster draft is",
        "due Friday.",
        "Lin will book a room.",
    ),
    "zh-Hans": (
        "请整理待办清单。",
        "谁负责什么？何时完成？",
        "没给期限就填「未定」。",
        "小安周五前交海报草稿。",
        "小林负责预订会议室。",
    ),
}


def _without_details(text: str) -> str:
    return re.sub(r"<details\b[^>]*>.*?</details>", "", text, flags=re.DOTALL)


def _course_table(text: str) -> str:
    text = text.split("## 🎯", 1)[1]
    tables = re.findall(r"<table align=\"center\">.*?</table>", text, flags=re.DOTALL)
    assert len(tables) == 1
    return tables[0]


@pytest.mark.parametrize("locale", PAGES)
def test_visible_path_keeps_terms_chooser_courses_portfolio_and_return_route(
    locale: str,
) -> None:
    text = PAGES[locale].read_text(encoding="utf-8")
    visible = _without_details(text)
    chooser = visible.index("## ⚡")
    import xml.etree.ElementTree as ET

    terms = visible.index('<div class="reader-core-terms">')
    courses = visible.index("## 🎯")
    table = visible.index('<table align="center">', courses)
    portfolio = visible.index("## 🧪")
    assert chooser < terms < courses < table < portfolio
    matrix = ET.fromstring(visible[terms:courses].split("</div>", 1)[0] + "</div>")
    headings = matrix.findall("./table/thead/tr/th")
    assert len(headings) == 4
    # GitHub preserves nowrap. Give the table room to scroll on narrow screens.
    assert all(h.get("nowrap") == "nowrap" for h in headings)
    groups = matrix.findall("./table/tbody")
    assert len(groups) == 2
    for group, count in zip(groups, (3, 2)):
        rows = group.findall("tr")
        assert len(rows) == count
        (label,) = group.findall("tr/th")
        assert label.get("scope") == "rowgroup" and label.get("rowspan") == str(count)
        for row in rows:
            assert len(row.findall("td")) == 3
            assert all("".join(cell.itertext()).strip() for cell in row.findall("td"))
    assert [node.text for node in matrix.findall("./table/tbody/tr/td/strong")] == list(
        CORE_LABELS[locale]
    )
    assert tuple(
        line.strip()
        for line in re.search(r"```text\n(.*?)\n```", visible, re.DOTALL).group(1).splitlines()
    ) == PRACTICE_LINES[locale]

    suffix = {"zh-TW": "", "en": ".en", "zh-Hans": ".zh-Hans"}[locale]
    assert f'href="../index{suffix}.md#course-map"' in visible
    # Keep each verification date with the material it covers.
    units = visible[visible.index("### ", chooser):visible.index("## 🧩")]
    after_table = visible[visible.index("</table>", table):portfolio]
    assert re.search(r"<small>Hugging Face · \d{4}-\d{2}-\d{2} UTC</small>", units)
    verified_on = re.search(r"verified_on=(\d{4}-\d{2}-\d{2});", text).group(1)
    assert re.search(rf"<small>[^<]*{verified_on} UTC", after_table)
    assert re.search(r"<br>\s*[^<]*\d{4}-\d{2}-\d{2} UTC[^<]*</small>", after_table)
    assert visible.index(f"](../branches/for-everyday-users{suffix}.md#reminder-practice)") < chooser
    for stage in (
        f"../branches/for-everyday-users{suffix}.md#make-a-skill",
        f"../stages/03-tool-use-and-hello-agent{suffix}.md",
        f"../stages/04-agent-frameworks{suffix}.md",
        f"../stages/07-multi-agent-production{suffix}.md",
    ):
        assert f"({stage})" in visible


@pytest.mark.parametrize("page", PAGES.values())
def test_two_secondary_disclosures_are_closed_and_render_markdown(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    openings = re.findall(r"^<details\b[^>]*>", text, flags=re.MULTILINE)
    assert openings == ['<details markdown="1">'] * 2
    assert not re.search(r"<details\b[^>]*\bopen\b", text)


def test_course_table_has_thirteen_rated_rows_and_four_real_rowgroups() -> None:
    for locale, page in PAGES.items():
        table = _course_table(page.read_text(encoding="utf-8"))
        title = {"zh-TW": "課程", "zh-Hans": "课程", "en": "Course"}[locale]
        assert f'<th scope="col">{title}</th>' in table
        groups = re.findall(r"<tbody>(.*?)</tbody>", table, flags=re.DOTALL)
        assert len(groups) == 4
        for group, row_count in zip(groups, (3, 6, 2, 2)):
            assert len(re.findall(r"<tr>", group)) == row_count
            assert group.count('scope="rowgroup"') == 1
            assert f'rowspan="{row_count}"' in group
            assert '<th scope="rowgroup"></th>' not in group

        pairs = re.findall(
            r'<a href="(https?://[^"]+)">.*?</a>.*?(⭐{3,5})',
            table,
            flags=re.DOTALL,
        )
        assert tuple(pairs) == COURSE_PAIRS


def test_three_locales_share_the_exact_source_order_and_freshness_marker() -> None:
    for page in PAGES.values():
        text = page.read_text(encoding="utf-8")
        assert text.count(FRESHNESS) == 1
        assert tuple(re.findall(r"https://[^)\s<>\"']+", text)) == EXTERNAL_URLS


@pytest.mark.parametrize("locale", PAGES)
def test_course_certificate_and_availability_facts_remain_honest(locale: str) -> None:
    text = PAGES[locale].read_text(encoding="utf-8")
    limits = {
        "zh-TW": ("不能單憑它判斷你能否讓系統上線", "通常不等於學位或執照"),
        "zh-Hans": ("不能单凭它判断你能否让系统上线", "通常不等于学位或执照"),
        "en": ("not a degree or proof you can deploy", "rarely counts as a degree or a license"),
    }[locale]
    visible = text.split("<details", 1)[0]
    terms = visible[visible.index("## 🧩"):visible.index("## 🎯")]
    for term, limit in zip(("Certificate of Completion", "Professional Certificate"), limits):
        row = next(r for r in re.findall(r"<tr>(.*?)</tr>", terms, re.S) if f"<strong>{term}" in r)
        assert limit in re.findall(r"<td>(.*?)</td>", row, re.S)[-1]
    markers = {
        "zh-TW": (
            "Unit 1 測驗達 80%",
            "沒有完成證書；現行範例偏 Microsoft Agent Framework",
            "測驗、graded assignments 與證書需要 Pro",
            "通過課程 quiz 可取得免費完成徽章",
            "目前可免費啟用",
            "需符合官方列出的身分文件條件",
            "部分課程授予 DLI 培訓證書",
            "不等於學位",
        ),
        "en": (
            "A score of 80% on the Unit 1 quiz",
            "No Certificate of Completion; the current examples lean toward Microsoft Agent Framework",
            "the certificate require Pro",
            "Passing the course quiz can earn a free completion badge",
            "currently available to activate for free",
            "identity-document conditions listed by the official site",
            "Some courses award DLI training certificates",
            "not a degree",
        ),
        "zh-Hans": (
            "Unit 1 测验达到 80%",
            "没有 Certificate of Completion；现行示例偏向 Microsoft Agent Framework",
            "测验、graded assignments 和证书需要 Pro",
            "通过课程 quiz 可以取得免费完成徽章",
            "目前可以免费启用",
            "需符合官方网站列出的身份证明文件条件",
            "部分课程授予 DLI 培训证书",
            "不等于学位",
        ),
    }
    for marker in markers[locale]:
        assert marker in text


@pytest.mark.parametrize("page", PAGES.values())
def test_stale_rankings_prices_and_display_artifacts_do_not_return(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    forbidden = (
        "tier-1",
        "tier-2",
        "anthropic.skilljar.com",
        "agentic-ai-engineering",
        "HCIA-AI",
        "Edureka",
        "17 self-paced",
        "17 門自學",
        "17 门自学",
        "5 learning tracks",
        "5 條學習軌",
        "5 条学习轨",
        "$25–30",
        "¥3500",
        '""',
        "“”",
    )
    assert not any(term in text for term in forbidden)
    assert not re.search(r"\b\d+(?:\.\d+)?[kKmM]\+?\s+(?:GitHub\s+)?stars\b", text)
    assert "verification date means only" not in text
    assert "查核日期只代表" not in text


def test_freshness_config_enrolls_the_course_fact_pack_and_page() -> None:
    config = yaml.safe_load((ROOT / "scripts/freshness-models.yml").read_text(encoding="utf-8"))
    pack = config["courses_fact_pack"]
    assert pack["canonical"] == "resources/courses.md"
    assert pack["verified_on"] == "2026-12-16"
    assert pack["scope"] == [
        "course-availability",
        "cost",
        "certificate",
        "assessment",
        "repository-status",
    ]
    page = next(
        item for item in config["verified_pages"] if item["canonical"] == "resources/courses.md"
    )
    assert page["required_scopes"] == pack["scope"]
    assert page["max_age_days"] == 90


def test_readme_router_and_maintainer_docs_describe_the_new_course_shape() -> None:
    expected = {
        "zh-TW": "分清完成證書、技能徽章與認證考試",
        "en": "Tell certificates, badges and exams apart",
        "zh-Hans": "分清完成证书、技能徽章和认证考试",
    }
    for locale, page in READMES.items():
        text = page.read_text(encoding="utf-8")
        assert "resources/courses" in _without_details(text)
        # The list of ten entries opens from its title, and this row says what the page is for.
        row = next(line for line in text.splitlines() if "<tr>" in line and "resources/courses" in line)
        assert expected[locale].casefold() in row.casefold()
        assert "10 門 credible" not in text
        assert "10 credible cert-granting" not in text
        assert "10 门 credible" not in text
        assert "12 current courses" not in text
        assert "12 條現行課程" not in text
        assert "12 条现行课程" not in text

    design = (ROOT / "stages/DESIGN.md").read_text(encoding="utf-8")
    assert "### 課程地圖固定結構" in design
    assert "`3／6／2／2`" in design
    assert "一列只放一個主課程 URL" in design
    assert "不做證書排行榜" in design

    testing_plan = (ROOT / "docs/TESTING_PLAN.md").read_text(encoding="utf-8")
    assert "### Course map — learn first, certificate second" in testing_plan
    assert "`scripts/test_courses_content.py`" in testing_plan


@pytest.mark.parametrize("locale", PAGES)
def test_unavailable_wandb_course_is_not_an_active_recommendation(locale: str) -> None:
    text = PAGES[locale].read_text(encoding="utf-8")
    visible = _without_details(text)
    assert "W&B AI Engineering: Agents" not in visible
    assert "Weights &amp; Biases — AI Engineering: Agents" not in visible
    assert "https://wandb.ai/site/courses/agents/" not in text
    assert "https://www.wandb.courses/courses/agents" not in text
    # Retain the temporary access qualification in the existing maintenance disclosure.
    note = {
        "zh-TW": "這不代表永久停課",
        "en": "This does not establish permanent discontinuation",
        "zh-Hans": "这不代表永久停课",
    }[locale]
    assert "2026-10-02" in text and note in text
    assert "W&B AI Engineering: Agents" in text


def test_course_fact_pack_does_not_recommend_unavailable_wandb_portal() -> None:
    config = yaml.safe_load(
        (ROOT / "scripts/freshness-models.yml").read_text(encoding="utf-8"))
    pack = config["courses_fact_pack"]
    assert "wandb_agents" not in pack["official_sources"]
    assert pack["verified_on"] == "2026-12-16"

    ux = yaml.safe_load((ROOT / "scripts/reader-ux-pages.yml").read_text(encoding="utf-8"))
    page = next(page for page in ux["pages"] if page["canonical"] == "resources/courses.md")
    assert page["visible_section_minimums"]["chooser"] == {"min_links": 11}
    assert page["visible_section_minimums"]["courses"] == {"min_links": 14, "min_ratings": 13}
    assert page["resource_group_rowspans"] == [3, 6, 2, 2]


@pytest.mark.parametrize("locale", PAGES)
def test_course_picker_renders_all_nine_choices_outside_disclosures(locale: str) -> None:
    """The phone layout must retain each complete choice and its original links."""
    import markdown
    import xml.etree.ElementTree as ET

    source = PAGES[locale].read_text(encoding="utf-8")
    pickers = re.findall(
        r'<div class="reader-course-picker" markdown="1">.*?</div>',
        source,
        flags=re.DOTALL,
    )
    assert len(pickers) == 1, "Course chooser needs its own responsive layout"
    assert pickers[0] in _without_details(source)
    rendered = markdown.markdown(
        pickers[0], extensions=["md_in_html", "tables", "fenced_code"]
    )
    picker = ET.fromstring(rendered)
    assert len(picker.findall("./div[@align='center']/table/thead/tr/th")) == 2
    rows = picker.findall("./div[@align='center']/table/tbody/tr")
    assert len(rows) == 9
    assert "AI Fluency" in "".join(rows[0].itertext())
    prerequisites = "".join(rows[1].findall("td")[0].itertext())
    assert "Python" in prerequisites
    assert {"zh-TW": "語言模型", "zh-Hans": "语言模型", "en": "language models"}[locale] in prerequisites
    assert "Hugging Face" in "".join(rows[1].itertext())
    for row in rows[2:]:
        assert "Python" in "".join(row.itertext())
    assert ".NET" in "".join(rows[2].itertext())
    for row in rows:
        cells = row.findall("td")
        assert len(cells) == 2
        assert all("".join(cell.itertext()).strip() for cell in cells)
        assert cells[1].find(".//a[@href]") is not None
        # Keep the first task with its course, never in an offscreen third column.
        assert cells[0].find(".//br") is None
        (separator,) = cells[1].findall("br")
        assert (separator.tail or "").strip()
        assert row.find(".//details") is None
    assert [link.attrib["href"] for link in picker.findall(".//a[@href]")] == list(
        EXTERNAL_URLS[:11]
    )


@pytest.mark.parametrize("locale", PAGES)
def test_github_prompt_fits_a_narrow_code_block(locale: str) -> None:
    # GitHub keeps code on a single line. Allow roughly 11 full-width characters.
    text = PAGES[locale].read_text(encoding="utf-8")
    prompt = re.search(r"`{3}text\n(.*?)\n`{3}", _without_details(text), re.S)
    assert prompt is not None
    for line in prompt.group(1).splitlines():
        width = sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in line)
        assert width <= 22, line


def test_narrow_course_table_has_room_for_course_names_and_the_prompt() -> None:
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf-8")
    narrow = "\n".join(re.findall(r"@media \(max-width: 440px\) \{(.*?)\n\}", css, re.S))
    assert '.reader-resource-catalog tr:has(> td:nth-of-type(2) > [data-field="rating"])' in narrow
    assert 'grid-template-columns: minmax(0, 1fr)' in narrow
    assert re.search(
        r":has\(\.reader-course-picker\) \.highlight pre > code\s*\{[^}]*white-space: pre-wrap",
        css,
    )


def test_swipe_hint_is_github_only_and_empty_sidebar_has_no_frame() -> None:
    for page in PAGES.values():
        for source in (page, page.with_name(page.name.replace("courses", "README"))):
            visible = _without_details(source.read_text(encoding="utf-8"))
            assert visible.count('<div class="github-table-hint">') == 1
            assert visible.index('class="github-table-hint"') < visible.index(
                'scope="rowgroup"'
            )
    css = (ROOT / "docs/stylesheets/extra.css").read_text(encoding="utf-8")
    assert ".md-typeset .github-table-hint { display: none; }" in css
    assert ".md-nav__list:not(:has(.md-nav__item--active))" in css
