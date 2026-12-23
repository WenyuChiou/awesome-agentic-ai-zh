"""Offline contract for the source-backed Haiku 5.5 documentation update."""
from __future__ import annotations

import ast
import contextlib
import io
from pathlib import Path
import re
import sys
import textwrap
from types import SimpleNamespace

import pytest

from model_reference_test_helpers import family_cells

ROOT = Path(__file__).resolve().parents[1]
LOCALES = ('', '.en', '.zh-Hans')


def snippets(locale):
    text = (ROOT / f'stages/01-llm-basics{locale}.md').read_text(encoding='utf-8')
    return text, re.findall(r'```python\n(.*?)\n```', text, re.S)


@pytest.mark.parametrize('locale', LOCALES)
def test_current_haiku_facts_and_historical_boundary(locale):
    text, code = snippets(locale)
    row = ' '.join(family_cells(text, 'Claude'))
    assert 'Haiku 5.5 (`claude-haiku-5-5`)' in row
    assert 'Haiku 4.5' not in row
    assert '1M' in row and '128K' in row and '200K' not in row
    assert 'US$0.10/$0.50' in row and 'US$0.50/$2.50' in row
    assert '≤100K' in row and '>100K' in row
    assert 'Sonnet cache read US$0.10' in row
    assert '2026-10-07' in text and '2026-10-08 UTC' in text
    assert 'verified_on=2026-12-20' in text
    assert 'https://www.anthropic.com/claude-haiku-5-5' in text
    assert 'https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide' in text
    assert 'Haiku 4.5' in text and 'temperature' in text
    assert any('model="claude-haiku-4-5", max_tokens=80,' in c for c in code)


def test_no_anthropic_call_uses_a_setting_the_sdk_dropped():
    """The offline fakes accept any keyword, so only a reader with a key would see the TypeError."""
    pages = [p for p in ROOT.glob('*/**/*') if p.suffix in ('.py', '.md') and '.venv' not in p.parts]
    calls = 0
    for path in pages:
        if path.relative_to(ROOT).parts[0] not in ('examples', 'resources', 'stages', 'tracks', 'walkthroughs'):
            continue
        text = path.read_text(encoding='utf-8')
        blocks = [text] if path.suffix == '.py' else [
            textwrap.dedent(body) for _, body in re.findall(r'^( *)```python\n(.*?)^\1```', text, re.S | re.M)]
        for block in blocks:
            if not re.search(r'\bmessages\.(?:create|stream)\(', block):
                continue
            for call in ast.walk(ast.parse(block)):
                if isinstance(call, ast.Call) and re.search(r'\bmessages\.(create|stream)$', ast.unparse(call.func)):
                    calls += 1
                    names = {keyword.arg for keyword in call.keywords}
                    assert not {'temperature', 'top_p', 'top_k'} & names, path
    assert calls > 50


@pytest.mark.parametrize('locale', LOCALES)
def test_haiku_first_call_accepts_thinking_before_text(locale, monkeypatch):
    _, code = snippets(locale)
    first = next(c for c in code if 'model="claude-haiku-5-5"' in c)
    calls = []

    def create(**kwargs):
        calls.append(kwargs)
        return SimpleNamespace(
            content=[SimpleNamespace(type='thinking', thinking='', signature='opaque'),
                     SimpleNamespace(type='text', text='Hello'),
                     SimpleNamespace(type='text', text=' world')],
            usage=SimpleNamespace(input_tokens=15, output_tokens=20), stop_reason='end_turn')

    monkeypatch.setitem(sys.modules, 'anthropic', SimpleNamespace(
        Anthropic=lambda: SimpleNamespace(messages=SimpleNamespace(create=create))))
    namespace = {}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(first, f'first-call{locale}', 'exec'), namespace)
    assert namespace['text'] == 'Hello world'
    assert len(calls) == 1
    assert calls[0]['model'] == 'claude-haiku-5-5'
    assert calls[0]['max_tokens'] == 4096
    assert calls[0]['output_config'] == {'effort': 'low'}
    assert not {'temperature', 'top_p', 'top_k'} & calls[0].keys()
    assert calls[0]['messages'][-1]['role'] == 'user'


@pytest.mark.parametrize('locale', LOCALES)
def test_haiku_price_boundary_and_other_model_rates(locale):
    _, code = snippets(locale)
    cost = next(c for c in code if 'def rates_for(' in c)
    tree = ast.parse(cost)
    definitions = [node for node in tree.body
                   if isinstance(node, ast.FunctionDef)
                   or (isinstance(node, ast.Assign)
                       and any(isinstance(t, ast.Name) and t.id == 'PRICING' for t in node.targets))]
    namespace = {}
    exec(compile(ast.Module(body=definitions, type_ignores=[]), 'pricing', 'exec'), namespace)
    rates_for = namespace['rates_for']
    assert rates_for('claude-haiku-5-5', 100_000) == {'input': .10, 'output': .50}
    assert rates_for('claude-haiku-5-5', 100_001) == {'input': .50, 'output': 2.50}
    assert rates_for('claude-sonnet-5-6', 100_001) == {'input': 2., 'output': 10.}
    assert rates_for('claude-opus-5-6', 100_001) == {'input': 4., 'output': 20.}
    assert 'rates = rates_for(MODEL, in_tok)' in cost
    assert 'r = rates_for(name, in_tok)' in cost
    assert 'not measured cross-model costs' in cost


def test_fact_pack_tracks_only_anthropic_reverification():
    import yaml
    pack = yaml.safe_load((ROOT / 'scripts/freshness-models.yml').read_text())
    assert pack['stage01_fact_pack']['provider_updates']['anthropic'] == '2026-10-08'
    assert pack['stage01_fact_pack']['verified_on'] == '2026-12-20'
    assert pack['stage01_fact_pack']['official_sources']['claude_haiku'].endswith('/haiku-5-5/overview')
    assert 'Haiku 5.5' in pack['current_frontier_models']['anthropic']


@pytest.mark.parametrize('locale', LOCALES)
@pytest.mark.parametrize('runs', [2, 20])
def test_cloud_usage_adds_both_languages_without_rounding(locale, runs, monkeypatch):
    _, code = snippets(locale)
    sample = next(c for c in code if 'range(20)' in c and 'anthropic' in c)
    calls = []

    def create(**kwargs):
        calls.append(kwargs)
        n = len(calls)
        return SimpleNamespace(usage=SimpleNamespace(input_tokens=n, output_tokens=n + 1))

    client = SimpleNamespace(messages=SimpleNamespace(create=create))
    monkeypatch.setitem(sys.modules, 'anthropic', SimpleNamespace(Anthropic=lambda: client))
    with contextlib.redirect_stdout(io.StringIO()) as output:
        exec(sample.replace('range(20)', f'range({runs})'), {})
    assert len(calls) == runs * 2
    assert all(call['model'] == 'claude-haiku-4-5' for call in calls)
    labels = ('Chinese' if locale == '.en' else '中文', 'English')
    for i, label in enumerate(labels):
        subtotal = sum(range(i * runs + 1, (i + 1) * runs + 1))
        assert f'[{label}] input_total={subtotal} input_mean={subtotal / runs:.1f}' in output.getvalue()
    total_in = sum(range(1, 2 * runs + 1))
    total_out = total_in + 2 * runs
    assert f'input_total={total_in} output_total={total_out}' in output.getvalue()
    assert f'{(total_in + 5 * total_out) / 1_000_000:.6f}' in output.getvalue()


@pytest.mark.parametrize('locale', LOCALES)
def test_exercise_six_compares_one_prompt_on_the_two_chat_models(locale, monkeypatch):
    _, code = snippets(locale)
    local, cloud = (sample for sample in code if 'ReAct' in sample)
    for sample in (local, cloud):
        assert 'sys.stdout.reconfigure(encoding="utf-8"' in sample
    calls = []

    def create(**kwargs):
        calls.append(kwargs)
        return SimpleNamespace(content=[SimpleNamespace(type='text', text='A. B. C.')],
                               stop_reason='end_turn', usage=SimpleNamespace(input_tokens=8, output_tokens=6))

    client = SimpleNamespace(messages=SimpleNamespace(create=create))
    monkeypatch.setitem(sys.modules, 'anthropic', SimpleNamespace(Anthropic=lambda: client))
    with contextlib.redirect_stdout(io.StringIO()) as output:
        exec(cloud, {})
    messages = next(node.value for node in ast.walk(ast.parse(local))
                    if isinstance(node, ast.keyword) and node.arg == 'messages')
    assert len(calls) == 1
    assert calls[0]['model'] == 'claude-haiku-4-5'
    assert calls[0]['messages'] == ast.literal_eval(messages)
    assert 'A. B. C.' in output.getvalue()
