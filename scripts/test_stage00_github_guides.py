"""Keep the document-upload story and numbered screenshot routes usable."""
from __future__ import annotations

import json
from pathlib import Path
import re
import runpy
import struct
import unicodedata

import pytest


ROOT = Path(__file__).resolve().parents[1]
DIAGRAMS = ROOT / "resources/diagrams"
GUIDES = json.loads((DIAGRAMS / "github-screenshot-guides.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
def test_document_workflow_keeps_local_and_remote_steps_visible(suffix: str) -> None:
    source = (ROOT / f"resources/github-guide{suffix}.md").read_text(encoding="utf-8")
    start = source.index("### Put your edited" if suffix == ".en" else "### 把改好的文件")
    end = source.index('id="learning-resources"', start)
    guide = source[start:end]
    visible = guide[:guide.index("<details")]
    assert len(re.findall(r"^\d\. <strong>", visible, re.MULTILINE)) == 7
    for term in ("Branch", "Staging Area", "Commit", "Push", "PR", "Review", "Merge", "Pull"):
        assert term in visible
    commands = [
        "git switch -c docs/my-first-update", "git status", "git diff",
        "git add README.md", 'git commit -m "docs: clarify the introduction"',
        "git push -u origin docs/my-first-update", "git switch main", "git pull --ff-only",
    ]
    positions = [guide.index(command) for command in commands]
    assert positions == sorted(positions)
    assert '<details markdown="1">' in guide
    assert not re.search(r"<details\b[^>]*\bopen(?:\s|=|>)", guide)
    labels = re.findall(r"<strong>(.*?)</strong>", guide)
    for term in ("Branch", "Staging Area", "origin", "Review", "Pull", "Fork", "Committer"):
        assert any(term in label for label in labels), term



@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
def test_each_screenshot_has_a_visible_source_and_numbered_explanation(suffix: str) -> None:
    source = (ROOT / f"resources/github-guide{suffix}.md").read_text(encoding="utf-8")
    for guide in GUIDES["guides"]:
        image = f"diagrams/{guide['stem']}{suffix}.png"
        assert source.count(image) == 1
        position = source.index(image)
        assert guide["source"] in source[:position]
        next_image = source.find("![", position)
        end = next_image if next_image != -1 else source.index('id="learning-resources"', position)
        explanation = source[position:end]
        for number in "①②③④⑤⑥"[:len(guide["annotations"])]:
            assert number in explanation


@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
def test_commit_and_issue_link_to_the_page_and_explain_each_part(suffix: str) -> None:
    source = (ROOT / f"resources/github-guide{suffix}.md").read_text(encoding="utf-8")
    commit, rest = source.split("**1. Commit", 1)[1].split("**2. PR", 1)
    issue = rest.split("**3. Issue", 1)[1].split("<details", 1)[0]
    for part, url, count in ((commit, "/commit/2956dc0b", 6), (issue, "/issues/314", 4)):
        assert url in part.splitlines()[0]
        assert len(re.findall(r"^- <strong>", part, re.MULTILINE)) == count


def test_screenshot_keeps_same_targets_and_real_localized_images() -> None:
    assert [len(guide["annotations"]) for guide in GUIDES["guides"]] == [5]
    for guide in GUIDES["guides"]:
        x, y, width, height = guide["crop"]
        assert len(guide["titles"]) == 3
        pixels = []
        for suffix in ("", ".en", ".zh-Hans"):
            image = (DIAGRAMS / f"{guide['stem']}{suffix}.png").read_bytes()
            assert image[:8] == b"\x89PNG\r\n\x1a\n"
            rendered_width, rendered_height = struct.unpack(">II", image[16:24])
            assert rendered_width == 1440
            assert 700 <= rendered_height <= 1100
            pixels.append(image)
        assert len(set(pixels)) == 3  # Localized annotations must not reuse one PNG.
        for annotation in guide["annotations"]:
            rx, ry, rw, rh = annotation["rect"]
            assert x <= rx < rx + rw <= x + width
            assert y <= ry < ry + rh <= y + height
            for key in ("labels", "notes"):
                assert len(annotation[key]) == 3
                assert all(value.strip() for value in annotation[key])


@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
def test_first_commit_recovery_stays_in_the_practice_repository(suffix: str) -> None:
    text = (ROOT / f"resources/first-python{suffix}.md").read_text(encoding="utf-8")
    before, after = text.split('<a id="first-commit-author"></a>')
    assert 'git commit -m "Add GitHub profile checker"' in before
    guide = (ROOT / f"resources/github-guide{suffix}.md").read_text(encoding="utf-8")
    commit = guide.index('git commit -m "docs: clarify the introduction"\n```')
    recovery = guide.index(f"](first-python{suffix}.md#first-commit-author)")
    assert commit < recovery < guide.index("```bash\ngit push -u origin")
    tip, completion = after.split("</details>", 1)
    assert "Author identity unknown" in tip
    assert "`noreply`" in tip
    assert '```bash\ngit config --local user.name "Lin"\ngit config --local user.email "lin@example.com"\n```' in tip
    assert "--global" not in tip
    assert "git log -1 --oneline" in completion.split("## ", 1)[0]


@pytest.mark.parametrize(
    "suffix,city,rain,closed,price,buy,approval,meals,pending",
    [
        ("", "東京", "下雨", "休館", "票價", "買票", "同意", ("早餐", "午餐", "晚餐"), "待確認"),
        (".zh-Hans", "东京", "下雨", "闭馆", "票价", "买票", "同意", ("早餐", "午餐", "晚餐"), "待确认"),
        (".en", "Tokyo", "rain", "closed", "price", "buy", "approval", ("breakfast", "lunch", "dinner"), "unconfirmed"),
    ],
)
def test_stage0_trip_and_expense_rules(suffix, city, rain, closed, price, buy, approval, meals, pending):
    source = (ROOT / f"stages/00-foundations{suffix}.md").read_text(encoding="utf-8")
    opening, rest = source.split('id="agent-types"')
    assert city in opening and rain in opening
    example, rest = rest.split("key.webp")
    assert example.index(closed) < example.index(price)
    assert buy in example and approval in example
    practice = rest.split('id="expense-practice"')[1].split("check.webp")[0]
    _, correction = re.findall(r"`{3}text\n(.*?)\n`{3}", practice, re.S)
    assert all(meal in correction.lower() for meal in meals)
    assert pending in practice


@pytest.mark.parametrize("suffix", ["", ".zh-Hans", ".en"])
def test_agent_examples_pair_roles_with_products_before_model_details(suffix):
    source = (ROOT / f"stages/00-foundations{suffix}.md").read_text(encoding="utf-8")
    examples = source.split('id="agent-types"', 1)[1].split("key.webp", 1)[0]
    assert 'class="reader-table-picker agent-examples"' in examples
    intro, table = examples.split('<div class="reader-table-picker', 1)
    assert "Meta Muse" in intro and "Grok Bot" in intro
    assert "agentic-tools-in-chatgpt" in table.split("</div>", 1)[0]
    research = table.split("</div>", 1)[1].split("1. ", 1)[0]
    assert "Research Agent" in research and "introducing-deep-research/" in research
    for role, products in {
        "Personal Agent": ("Meta Muse", "Grok Bot"),
        "Coding Agent": ("Google Antigravity", "Codex"),
        "Conversational Agent": ("ChatGPT",),
        "Business Workflow Agent": ("Salesforce Agentforce",),
    }.items():
        row = next(line for line in examples.splitlines() if line.startswith("|") and role in line)
        # GitHub strips site CSS. Two columns pushed the logo away from its
        # label at a 320 px viewport. Keep each complete example in one cell.
        assert row.count("|") == 2
        assert 'class="agent-role"' in row and 'class="agent-task"' in row
        for product in products:
            icon = {
                "Meta Muse": "muse.webp", "Grok Bot": "grok-bot.png",
                "Google Antigravity": "antigravity.svg", "Codex": "codex.svg",
                "ChatGPT": "openai.svg", "Salesforce Agentforce": "salesforce.svg",
            }[product]
            link = next(a for a in re.findall(r"<a .*?</a>", row) if f">{product}</strong>" in a)
            assert f'src="../resources/ui/brands/{icon}" alt=""' in link
            assert (ROOT / "resources/ui/brands" / icon).is_file()
        assert row.count("<img ") == len(products)
        assert row.count('class="product-break"') == len(products) - 1

    models = (ROOT / f"stages/01-llm-basics{suffix}.md").read_text(encoding="utf-8")
    intro = models.split("## ", 1)[0]
    assert "Meta Muse" in intro and "Large Language Model" in intro
    assert "Grok Bot" in models.split('id="model-reference"', 1)[1]


@pytest.mark.parametrize(
    "suffix,terms,bank,report",
    [
        ("", ("提示詞", "語言模型", "工具", "記憶", "權限"), "銀行帳戶", "報帳"),
        (".zh-Hans", ("提示词", "语言模型", "工具", "记忆", "权限"), "银行账户", "报销"),
        (".en", ("prompt", "language model", "tool", "memory", "permissions"), "bank account", "claim"),
    ],
)
def test_stage0_explains_agents_then_checks_meal_costs(suffix, terms, bank, report):
    analyze = runpy.run_path(str(ROOT / "scripts/check-reader-ux.py"))["analyze_markdown"]
    source = (ROOT / f"stages/00-foundations{suffix}.md").read_text(encoding="utf-8")
    metrics, errors = analyze(source)
    assert not errors
    lesson, extras = metrics.visible_source.split('<a id="find-a-project">')
    assert not any(word in lesson for word in ("GitHub", "Python", "git init", "CLI", "JSON"))
    goals = lesson.split("goal.webp", 1)[1].split('id="agent-types"', 1)[0]
    checks = [line for line in lesson.splitlines() if line.startswith("- [ ] ")]
    assert bank in lesson.split('<a id="expense-practice">')[1]
    assert len(checks) == sum(line.startswith("- ") for line in goals.splitlines()) == 4
    assert any("Harness" in line for line in checks)
    assert lesson.index("goal.webp") < lesson.index('id="agent-types"') < lesson.index("key.webp")
    types, terms_section = lesson.split("key.webp")
    for role in ("Personal Agent", "Coding Agent", "Research Agent", "Business Workflow Agent"):
        assert role in types
    definitions, harness = terms_section.split('<a id="agent-harness">')
    table = definitions.split('<div class="reader-core-terms"', 1)[1].split("</div>", 1)[0]
    assert table.count('<th scope="col"') == 4
    assert re.findall(r'scope="rowgroup" rowspan="(\d+)"', table) == ["2", "3"]
    labels = re.findall(r"<td><strong>([^<]+)</strong></td>", table)
    assert tuple(re.split(r"[（(]", label)[0].strip() for label in labels) == terms
    explanation, exercise = harness.split('<a id="expense-practice">')
    assert "Harness**" in explanation and "≈" in explanation
    assert f'href="01-llm-basics{suffix}.md" target="_self"' in explanation
    assert f'href="tools-and-skills{suffix}.md" target="_self"' in explanation
    # Material instant navigation sometimes changes the fragment without scrolling.
    tools = (ROOT / f"stages/tools-and-skills{suffix}.md").read_text(encoding="utf-8")
    for anchor in ("tool-or-ask", "remember-and-forget"):
        assert f'href="tools-and-skills{suffix}.md#{anchor}" target="_self"' in explanation
        assert tools.count(f'<a id="{anchor}"></a>') == 1
    next_lesson = (ROOT / f"stages/01-llm-basics{suffix}.md").read_text(encoding="utf-8")
    assert f'00-foundations{suffix}.md#agent-types" target="_self"' in next_lesson
    first, correction = re.findall(r"`{3}text\n(.*?)\n`{3}", exercise, re.S)
    # At 320px, GitHub leaves 178px for text beside the copy button.
    # The English monospace font fits 23 characters. CJK glyphs use a different font.
    max_columns = 23 if suffix == ".en" else 28
    for line in (first + "\n" + correction).splitlines():
        columns = sum(2 if unicodedata.east_asian_width(c) in ("F", "W") else 1 for c in line)
        assert columns <= max_columns, line
    original = [int(n) for n in re.findall(r"\d+", first)]
    assert original == [80, 120, 150]
    assert str(sum(original)) in exercise.split(first)[1].split(correction)[0]
    assert re.findall(r"\d+", correction) == ["130"] and report in correction
    breakfast, _, dinner = original
    allowed = breakfast + 130
    amount = r"TWD (\d+)" if suffix == ".en" else r"(\d+) 元"
    assert re.findall(rf"\*\*{amount}\*\*", exercise)[:3] == [
        "350", str(allowed + dinner), str(allowed),
    ]
    assert f'href="01-llm-basics{suffix}.md" target="_self"' in exercise
    assert f'href="01-llm-basics{suffix}.md" target="_self"' in extras
    for guide, resources in (("github-guide", 4), ("first-python", 14)):
        target = f"resources/{guide}{suffix}.md"
        assert f'href="../{target}" target="_self"' in extras
        catalog = (ROOT / target).read_text(encoding="utf-8").split('id="learning-resources"')[1]
        assert catalog.count('href="https://') == resources
    for stem in ("index", "README"):
        home = (ROOT / f"{stem}{suffix}.md").read_text(encoding="utf-8")
        assert f"stages/00-foundations{suffix}.md#expense-practice" in home
        assert f"resources/first-python{suffix}.md#first-local-exercise" in home


@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
def test_cli_lessons_send_development_questions_to_the_right_guides(suffix: str) -> None:
    folder = ROOT / "tracks/cli"
    first = (folder / f"A1-cli-intro{suffix}.md").read_text(encoding="utf-8")
    lab = (folder / f"github-lab{suffix}.md").read_text(encoding="utf-8")
    # Terminal users must enter the practice folder before they start an assistant.
    step = first.split('<a id="permission-modes"></a>', 1)[1].split("```", 1)[0]
    assert step.index("`cd`") < step.index("`claude --permission-mode plan`")
    link = f"](../../resources/github-guide{suffix}.md)"
    assert lab.index(link) < lab.index("git push -u origin main")


def test_book_and_contributor_list_match_the_stage_zero_title() -> None:
    title = (ROOT / "stages/00-foundations.md").read_text(encoding="utf-8").splitlines()[0][2:]
    book = (ROOT / "scripts/build-mdbook.sh").read_text(encoding="utf-8")
    assert f"[{title}](stages/00-foundations.md)" in book
    assert f"| {title} |" in (ROOT / "CONTRIBUTORS.md").read_text(encoding="utf-8")


def test_intro_term_checks_follow_the_pages_that_teach_them() -> None:
    import yaml

    pages = yaml.safe_load((ROOT / "scripts/reader-ux-pages.yml").read_text(encoding="utf-8"))["pages"]
    terms = {p["id"]: p["core_terms"]["terms"] for p in pages if "core_terms" in p}
    assert len(terms["stage-00"]) == 5
    assert [str(row["id"]) for row in terms["first-python"] + terms["github-guide"]] == [
        str(i) for i in range(1, 20)
    ]
    for locale in ("zh-TW", "en", "zh-Hans"):
        assert [row[locale]["term"] for row in terms["github-guide"]] == [
            "README", "License", "Issue", "Branch", "Commit", "Push", "Pull Request", "Merge"
        ]


@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
def test_harness_table_keeps_each_role_in_a_row(suffix: str) -> None:
    source = (ROOT / f"stages/00-foundations{suffix}.md").read_text(encoding="utf-8")
    table = source.split('<div class="agent-parts"', 1)[1].split("</table>", 1)[0]
    body = table.split("<tbody>", 1)[1].split("</tbody>", 1)[0]
    rows = re.findall(r"<tr>(.*?)</tr>", body, re.S)
    assert len(rows) == 3
    assert not re.sub(r"<tr>.*?</tr>", "", body, flags=re.S).strip()
    lessons = (("01-llm-basics", ""), ("tools-and-skills", ""), ("tools-and-skills", "#tool-or-ask"))
    for row, (stem, anchor) in zip(rows, lessons):
        cells = re.findall(r"<td>(.*?)</td>", row, re.S)
        assert len(cells) == 2
        assert f'href="{stem}{suffix}.md{anchor}"' in cells[1]
