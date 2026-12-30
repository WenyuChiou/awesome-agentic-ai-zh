"""Offline contracts for deliberately retained Haiku 4.5 examples."""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
BASES = ("examples/README", "stages/02-prompt-engineering")
LOCALES = ("", ".en", ".zh-Hans")
CLOUD = {"": "雲端版", ".en": "cloud version", ".zh-Hans": "云端版"}
GUIDE = "https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide"
EXPECTED_MODELS = {'examples/stage-1/04-cross-provider/starter.py': ['claude-haiku-4-5'],
 'examples/stage-1/05-error-handling/starter_anthropic.py': ['claude-haiku-4-5'],
 'examples/stage-2/01-prompt-eval-loop/starter_anthropic.py': ['claude-haiku-4-5'],
 'examples/stage-3/01-function-calling/starter_anthropic.py': ['claude-haiku-4-5-20251001'],
 'examples/stage-3/02-multi-tool-selection/starter_anthropic.py': ['claude-haiku-4-5-20251001'],
 'examples/stage-3/03-react-from-scratch/starter_anthropic.py': ['claude-haiku-4-5-20251001'],
 'examples/stage-3/04-multi-step-reasoning/starter_anthropic.py': ['claude-haiku-4-5-20251001'],
 'examples/stage-3/05-error-handling/starter_anthropic.py': ['claude-haiku-4-5-20251001'],
 'examples/stage-3/06-schema-design/starter_bad_anthropic.py': ['claude-haiku-4-5-20251001'],
 'examples/stage-3/06-schema-design/starter_good_anthropic.py': ['claude-haiku-4-5-20251001'],
 'examples/stage-4/01-same-agent-two-frameworks/starter_anthropic.py': ['claude-haiku-4-5-20251001'],
 'examples/stage-4/02-multi-agent-roles/starter_anthropic.py': ['anthropic/claude-haiku-4-5-20251001'],
 'examples/stage-4/03-graph-workflow/starter_anthropic.py': ['claude-haiku-4-5-20251001'],
 'examples/stage-4/04-codeact-vs-json-tool/starter_anthropic.py': ['anthropic/claude-haiku-4-5-20251001'],
 'examples/stage-4/05-typed-agent/starter_anthropic.py': ['claude-haiku-4-5-20251001'],
 'examples/stage-6/04-full-rag-pipeline/starter_anthropic.py': ['claude-haiku-4-5'],
 'examples/stage-6/05-long-term-memory/starter_anthropic.py': ['claude-haiku-4-5'],
 'examples/stage-7/01-multi-agent-debate/starter_anthropic.py': ['claude-haiku-4-5-20251001'],
 'examples/stage-7/02-eval/starter_anthropic.py': ['claude-haiku-4-5-20251001'],
 'examples/stage-7/03-observability/starter_anthropic.py': ['claude-haiku-4-5-20251001'],
 'examples/stage-7/04-sdk-advanced/starter_anthropic.py': ['claude-haiku-4-5-20251001'],
 'examples/stage-7/05-deploy/starter_anthropic.py': ['claude-haiku-4-5-20251001']}


@pytest.mark.parametrize("base", BASES)
@pytest.mark.parametrize("locale", LOCALES)
def test_compatibility_notice_is_visible_and_actionable(base: str, locale: str) -> None:
    text = (ROOT / f"{base}{locale}.md").read_text(encoding="utf-8")
    visible = re.sub(r"<details\b[^>]*>.*?</details>", "", text, flags=re.S)
    if base == "examples/README":
        # A short visible warning must lead to the detailed migration checklist.
        warning = next(line for line in visible.splitlines() if line.startswith("> **") and "Haiku 4.5" in line)
        required = {
            "": ("相容性基準", "預算", "不能只改型號", "離線測試不代表真實模型品質"),
            ".en": ("compatibility baseline", "budget", "more than a new ID", "Offline tests do not validate live model quality"),
            ".zh-Hans": ("兼容性基准", "预算", "不能只改型号", "离线测试不代表真实模型质量"),
        }
        assert all(term in warning for term in required[locale])
        blocks = re.findall(r"<details\b[^>]*>.*?</details>", text, flags=re.S)
        migration = next(block for block in blocks if GUIDE in block)
        assert not re.search(r"<details[^>]*\sopen(?:\s|>)", migration)
        notice = migration
    else:
        # Stage 2 opens with a single copyable itinerary before the support cases.
        # The visible cost reminder leads directly to the optional Python examples.
        practice = text[text.index("### "):]
        start = practice.index('<details markdown="1">')
        before = practice[:start]
        assert before.count("```text") == 1 and "tokyo-practice" in text[:text.index("### ")]
        reminder = before.rstrip().splitlines()[-1]
        assert all(term in reminder for term in ("`$0`", "`$0.05`", "Haiku 4.5", "Haiku 5.5"))
        assert CLOUD[locale] in reminder.lower()
        code = practice[start:].split("</details>", 1)[0]
        cloud = re.split(rf"\*\*{CLOUD[locale]} — Anthropic\*\*", code, maxsplit=1, flags=re.I)[1]
        assert "```python" in cloud and GUIDE not in cloud
        after_code = practice[start:].split("</details>", 1)[1].lstrip()
        assert after_code.startswith('<details markdown="1">')
        migration = after_code.split("</details>", 1)[0]
        notice = migration
        assert GUIDE in notice and GUIDE not in visible
    for term in ("Haiku 4.5", "claude-haiku-5-5", "adaptive thinking", 'type == "text"',
                 "temperature", "top_p", "top_k", "tokens"):
        assert term in notice
    semantic_terms = {
        "": ("相容性基準", "不代表最新或最低價", "不能只換 ID", "重新計算", "原樣保留", "歷史只往後加", "離線測試"),
        ".en": ("compatibility baseline", "not the latest or the cheapest", "changing only the ID is not enough", "Recount", "unchanged", "only add to the history", "offline tests"),
        ".zh-Hans": ("兼容性基准", "不代表最新或最低价", "不能只换 ID", "重新计算", "原样保留", "历史只往后加", "离线测试"),
    }
    assert all(term in notice for term in semantic_terms[locale])
    assert text.count(GUIDE) == 1


@pytest.mark.parametrize("base", BASES)
def test_migration_link_order_matches_across_locales(base: str) -> None:
    links = []
    for locale in LOCALES:
        text = (ROOT / f"{base}{locale}.md").read_text(encoding="utf-8")
        links.append(re.findall(r"https://platform\.claude\.com/docs/en/models/[^)\s]+", text))
    assert links[0] == links[1] == links[2]


@pytest.mark.parametrize("path,expected", EXPECTED_MODELS.items())
def test_runnable_compatibility_model_ids_are_unchanged(path: str, expected: list[str]) -> None:
    tree = ast.parse((ROOT / path).read_text(encoding="utf-8"))
    actual = sorted({
        node.value for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
        and node.value.startswith(("claude-haiku-", "anthropic/claude-haiku-"))
    })
    assert actual == expected


@pytest.mark.parametrize("locale", LOCALES)
def test_stage_snippets_keep_their_compatibility_ids(locale: str) -> None:
    stage2 = (ROOT / f"stages/02-prompt-engineering{locale}.md").read_text(encoding="utf-8")
    assert 'model="claude-haiku-4-5"' in stage2


@pytest.mark.parametrize("locale", LOCALES)
def test_c1_says_which_model_each_exercise_uses(locale: str) -> None:
    text = (ROOT / f"stages/03-tool-use-and-hello-agent{locale}.md").read_text(encoding="utf-8")
    trip = next(line for line in text.splitlines() if "Haiku 5.5" in line and "$0.10 / $0.50" in line)
    older = next(line for line in text.splitlines() if "Haiku 4.5" in line)
    assert "`$0.01`" in trip and "Haiku 4.5" not in trip
    assert "`$1 / $5`" in older and f"](../examples/README{locale}.md#newer-model)" in older
    folder = ROOT / "examples/trip" / {"": "C1", ".en": "en/C1", ".zh-Hans": "zh-Hans/C1"}[locale]
    assert '"claude-haiku-5-5"' in (folder / "starter_anthropic.py").read_text(encoding="utf-8")
    guide = (ROOT / f"examples/README{locale}.md").read_text(encoding="utf-8")
    assert GUIDE in guide.split('<a id="newer-model"></a>', 1)[1].split("</details>", 1)[0]
