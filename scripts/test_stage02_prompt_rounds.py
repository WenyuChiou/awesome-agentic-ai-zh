"""Guard the controlled comparisons in the copyable Stage 2 prompts."""
from __future__ import annotations

import re
from pathlib import Path

import pytest

STAGES = Path(__file__).resolve().parents[1] / "stages"


def exercise_sections(suffix):
    page = (STAGES / f"02-prompt-engineering{suffix}.md").read_text(encoding="utf-8")
    exercises = page.split("## 🛠", 1)[1].split("## 🎒", 1)[0]
    _, trip, examples, refinement = exercises.split("\n### ")
    return trip, examples + refinement


@pytest.mark.parametrize(
    "suffix, requirements, original, revised, unchanged",
    [
        (
            "",
            ("東京", "兩個人", "五天四夜", "每人", "新台幣三萬元", "不含機票",
             "下午", "一小時", "第三天", "下雨", "只排室內", "表格", "行程",
             "休息時間", "每人預估費用", "日期", "要查"),
            "每天最多兩個景點", "每天最多一個景點", "其他條件照舊",
        ),
        (
            ".zh-Hans",
            ("东京", "两个人", "五天四夜", "每人", "新台币三万元", "不含机票",
             "下午", "一小时", "第三天", "下雨", "只安排室内", "表格", "行程",
             "休息时间", "每人预计费用", "日期", "要查"),
            "每天最多两个景点", "每天最多一个景点", "其他条件不变",
        ),
        (
            ".en",
            ("Tokyo", "two people", "five days", "four nights", "TWD 30,000 per person",
             "excluding flights", "afternoon", "one hour", "day 3", "rain", "indoors",
             "table", "itinerary", "break", "estimated cost per person", "dates", "verify"),
            "at most two sights a day", "at most one sight a day", "everything else the same",
        ),
    ],
)
def test_tokyo_prompt_stands_alone_and_changes_one_limit(suffix, requirements, original, revised, unchanged):
    trip, _ = exercise_sections(suffix)
    visible = trip.split("<details", 1)[0]
    # Only the contents of this single block go into the first, empty chat.
    prompt, = re.findall(r"^```text\n(.*?)\n```$", visible, re.M | re.S)
    check = visible.split(prompt, 1)[1]
    prompt = " ".join(prompt.splitlines()) if suffix == ".en" else prompt.replace("\n", "")
    for requirement in (*requirements, original):
        assert requirement in prompt
    assert revised not in prompt
    assert check.index(original) < check.index(revised) < check.index(unchanged)
    assert "](#next-steps)" in check
    page = (STAGES / f"02-prompt-engineering{suffix}.md").read_text(encoding="utf-8")
    assert f"](tools-and-skills{suffix}.md)" in page.split('<a id="next-steps"></a>')[1]


@pytest.mark.parametrize("suffix", ("", ".zh-Hans", ".en"))
def test_same_six_messages_and_one_change_per_round(suffix):
    _, page = exercise_sections(suffix)
    blocks = re.findall(r"^```text\n(.*?)\n```$", page, re.M | re.S)
    pattern = r"^([1-6])\. (.+)$"
    baseline, demo, rule = [p for p in blocks if re.search(pattern, p, re.M)]

    cases = re.findall(pattern, baseline, re.M)
    assert [item[0] for item in cases] == list("123456")
    assert len({item[1] for item in cases}) == 6
    assert all(re.findall(pattern, p, re.M) == cases for p in (demo, rule))

    # A fresh chat can use any one block. Round two inserts one example
    # for each label. Round three returns to the baseline and adds one rule.
    parts = baseline.split("\n\n")
    examples = demo.split("\n\n")
    assert examples[:1] + examples[2:] == parts
    assert sorted(re.findall(r"→ (\w+)$", examples[1], re.M)) == ["billing", "bug", "other"]
    assert all(message not in examples[1] for _, message in cases)
    lines = rule.splitlines()
    added = [line for line in lines if line not in baseline.splitlines()]
    expected_rule = {
        "": "發票金額有誤也算帳務。",
        ".zh-Hans": "发票金额有误也算账务。",
        ".en": "Invoice errors are billing.",
    }
    assert added == [expected_rule[suffix]]
    lines.remove(added[0])
    assert lines == baseline.splitlines()

    # The answer table groups by label. Match the question numbers, not the row positions.
    answer_key = {}
    for group in re.findall(r"<tbody>(.*?)</tbody>", page, re.S):
        rows = re.findall(r"<td>([1-6])\. ([^<]+)</td>", group)
        if rows:
            label, = re.findall(r'<td rowspan="2"><code>(\w+)</code></td>', group)
            assert len(rows) == 2
            for number, message in rows:
                assert number not in answer_key
                answer_key[number] = message, label
    assert {n: m for n, (m, _) in answer_key.items()} == dict(cases)
    assert [answer_key[n][1] for n in "123456"] == ["billing", "bug", "other"] * 2


@pytest.mark.parametrize("suffix", ("", ".zh-Hans", ".en"))
def test_offline_demo_starts_at_repo_root(suffix):
    page = (STAGES / f"02-prompt-engineering{suffix}.md").read_text(encoding="utf-8")
    commands, = re.findall(r"^```bash\n([^`]*python starter\.py)\n```$", page, re.M)
    directory = STAGES.parent
    *steps, run = commands.splitlines()
    for step in steps:
        assert step.startswith("cd ")
        directory /= step.removeprefix("cd ")
    assert run == "python starter.py"
    assert (directory / "starter.py").samefile(
        STAGES.parent / "examples/stage-2/01-prompt-eval-loop/starter.py"
    )


@pytest.mark.parametrize("suffix", ["", ".zh-Hans", ".en"])
def test_cloud_cost_explains_when_the_model_is_called(suffix):
    folder = STAGES.parent / "examples/stage-2/01-prompt-eval-loop"
    page = (folder / f"README{suffix}.md").read_text(encoding="utf-8")
    before, command, _ = page.partition("python starter_anthropic.py --live")
    assert command
    cloud = before.rsplit("</summary>", 1)[1]
    assert all(term in cloud for term in ("`--live`", "12", "claude-haiku-4-5", "US$0.0066"))
    assert "https://platform.claude.com/docs/en/about-claude/pricing" in cloud
