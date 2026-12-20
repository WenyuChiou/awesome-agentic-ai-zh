"""Guard the controlled comparisons in the copyable Stage 2 prompts."""
from __future__ import annotations

import re
from pathlib import Path

import pytest

STAGES = Path(__file__).resolve().parents[1] / "stages"


@pytest.mark.parametrize("suffix", ("", ".zh-Hans", ".en"))
def test_same_six_messages_and_one_change_per_round(suffix):
    page = (STAGES / f"02-prompt-engineering{suffix}.md").read_text(encoding="utf-8")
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
