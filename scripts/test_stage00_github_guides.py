"""Keep the document-upload story and numbered screenshot routes usable."""
from __future__ import annotations

import json
from pathlib import Path
import re
import runpy
import struct

import pytest


ROOT = Path(__file__).resolve().parents[1]
DIAGRAMS = ROOT / "resources/diagrams"
GUIDES = json.loads((DIAGRAMS / "github-screenshot-guides.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("suffix", ["", ".en", ".zh-Hans"])
def test_document_workflow_keeps_local_and_remote_steps_visible(suffix: str) -> None:
    source = (ROOT / f"stages/00-foundations{suffix}.md").read_text(encoding="utf-8")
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
    source = (ROOT / f"stages/00-foundations{suffix}.md").read_text(encoding="utf-8")
    for guide in GUIDES["guides"]:
        image = f"../resources/diagrams/{guide['stem']}{suffix}.png"
        assert source.count(image) == 1
        position = source.index(image)
        assert guide["source"] in source[:position]
        next_image = source.find("![", position)
        end = next_image if next_image != -1 else source.index('id="learning-resources"', position)
        explanation = source[position:end]
        for number in "①②③④⑤⑥"[:len(guide["annotations"])]:
            assert number in explanation


def test_three_guides_keep_same_targets_and_real_localized_images() -> None:
    assert [len(guide["annotations"]) for guide in GUIDES["guides"]] == [6, 5, 4]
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
    text = (ROOT / f"stages/00-foundations{suffix}.md").read_text(encoding="utf-8")
    before, after = text.split('<a id="first-commit-author"></a>')
    assert 'git commit -m "Add GitHub profile checker"' in before
    commit = after.index('git commit -m "docs: clarify the introduction"\n```')
    recovery = after.index("](#first-commit-author)")
    assert commit < recovery < after.index("```bash\ngit push -u origin")
    tip, completion = after.split("</details>", 1)
    assert "Author identity unknown" in tip
    assert "`noreply`" in tip
    assert '```bash\ngit config --local user.name "Lin"\ngit config --local user.email "lin@example.com"\n```' in tip
    assert "--global" not in tip
    assert "git log -1 --oneline" in completion.split("## ", 1)[0]


@pytest.mark.parametrize(
    "suffix,limit,terms,table,bank",
    [
        ("", 1750, ("提示詞（Prompt）", "測試資料", "權限", "備份"), "表格", "銀行帳戶"),
        (".zh-Hans", 1800, ("提示词（Prompt）", "测试数据", "权限", "备份"), "表格", "银行账户"),
        (".en", 3400, ("prompt", "Test data", "Permissions", "backup"), "table", "bank account"),
    ],
)
def test_expense_practice_works_in_chat_before_programming(suffix, limit, terms, table, bank):
    analyze = runpy.run_path(str(ROOT / "scripts/check-reader-ux.py"))["analyze_markdown"]
    source = (ROOT / f"stages/00-foundations{suffix}.md").read_text(encoding="utf-8")
    intro, coding = source.split('<a id="developer-tools"></a>')
    metrics, errors = analyze(intro)
    assert not errors and metrics.visible_chars <= limit
    visible = metrics.visible_source
    before, task = visible.split('<a id="expense-practice"></a>')
    for term in terms:
        assert f"**{term}**" in before
    assert len(re.findall(r"^- (?:A )?\*\*", before.split("key.webp", 1)[1], re.M)) == 4
    assert "Python" not in visible and "git init" in coding
    prompt = re.search(r"```text\n(.*?)\n```", intro, re.S).group(1)
    assert table in prompt
    assert re.findall(r"\d+", prompt) == ["80", "120", "150"]
    backup = {"": "備份", ".zh-Hans": "备份", ".en": "backup"}[suffix]
    before_edits = task.split('<div align="center"', 1)[0]
    assert backup in before_edits and "350" in before_edits
    core, project = task.split('<a id="find-a-project"></a>')
    assert bank in core and core.count("- [ ] ") == 3
    assert f"](01-llm-basics{suffix}.md)" in core
    assert not any(word in core for word in ("GitHub", "README", "License"))
    assert all(word in project for word in ("GitHub", "README", "License"))
    assert "](#share-changes)" in core
    program, collaboration = coding.split('<a id="share-changes"></a>')
    for word in ("Branch", "Push", "Pull Request", "Merge"):
        assert f"<strong>{word}" not in program.split('id="first-local-exercise"')[0]
        assert f"<strong>{word}" in collaboration
    assert re.findall(r"\|\s*(?:NT\$)?(\d+)(?: 元)?\s*\|$", task, re.M) == ["350", "360", "210"]
    rows = [line.split("|")[1].strip() for line in task.splitlines() if line.startswith("| ")]
    lunch, delete_dinner = {
        "": ("午餐", "刪掉晚餐"),
        ".zh-Hans": ("午餐", "删掉晚餐"),
        ".en": ("lunch", "Delete dinner"),
    }[suffix]
    assert lunch in rows[-2] and re.findall(r"\d+", rows[-2]) == ["120", "130"]
    assert delete_dinner in rows[-1]
    assert "](#learning-resources)" in task
    assert 'id="program-check"' in coding
    for stem in ("index", "README"):
        home = (ROOT / f"{stem}{suffix}.md").read_text(encoding="utf-8")
        for anchor in ("expense-practice", "first-local-exercise"):
            assert f"stages/00-foundations{suffix}.md#{anchor}" in home
