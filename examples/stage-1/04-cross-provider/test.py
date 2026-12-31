"""
Stage 1 練習 4 的離線測試。模擬供應商回覆，不會送出 API 請求。

驗證沒設金鑰時會略過該服務、回覆欄位與比較結果正確，
以及 OpenAI 的長度限制和 Gemini 的思考用量。
"""

from __future__ import annotations

import os
import runpy
import sys
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from starter import Reply, call_claude, call_openai, call_gemini, compare


def test_skip_when_no_key():
    """沒設任何 key 時、三個 call_xxx 都該回 None。"""
    with patch.dict(os.environ, {}, clear=True):
        assert call_claude("hi") is None
        assert call_openai("hi") is None
        assert call_gemini("hi") is None
    print("✅ test_skip_when_no_key")


def test_compare_returns_only_valid_replies():
    """compare() 跳過沒 key 的 provider、不會 raise。"""
    with patch.dict(os.environ, {}, clear=True):
        replies = compare("hi")
        assert replies == [], "沒任何 key 時、replies 應為空 list"
    print("✅ test_compare_returns_only_valid_replies")


def test_reply_dataclass_shape():
    """Reply 結構 ok。"""
    r = Reply(
        provider="X", model="x-1", text="hello",
        in_tokens=10, out_tokens=20, latency_ms=500,
    )
    assert r.provider == "X"
    assert r.in_tokens + r.out_tokens == 30
    print("✅ test_reply_dataclass_shape")


def test_compare_one_provider_set():
    """模擬：只設 ANTHROPIC_API_KEY、call_claude 被 mock 成回固定 Reply。"""
    fake_reply = Reply(
        provider="Anthropic", model="claude-haiku-4-5",
        text="AGI 跟 narrow AI 的差別…",
        in_tokens=20, out_tokens=50, latency_ms=800,
    )

    with patch.dict(os.environ, {"ANTHROPIC_API_KEY": "sk-fake"}, clear=True), \
         patch("starter.call_claude", return_value=fake_reply):
        replies = compare("test prompt")

    assert len(replies) == 1
    assert replies[0].provider == "Anthropic"
    assert replies[0].in_tokens == 20
    print("✅ test_compare_one_provider_set")


def test_openai_request_uses_reasoning_model_limit():
    """推理模型會拒絕 max_tokens，要改送 max_completion_tokens。"""
    sent = {}

    def create(**kwargs):
        sent.update(kwargs)
        return SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content="AGI 能做很多種事。"))],
            usage=SimpleNamespace(prompt_tokens=20, completion_tokens=50),
        )

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    module = SimpleNamespace(OpenAI=lambda: client)
    with patch.dict(os.environ, {"OPENAI_API_KEY": "sk-fake"}, clear=True), \
         patch.dict(sys.modules, {"openai": module}):
        reply = call_openai("test prompt")
        output = StringIO()
        with redirect_stdout(output):
            runpy.run_path(str(Path(__file__).with_name("starter.py")), run_name="__main__")

    transcript = output.getvalue()
    assert "latency=" in transcript and "in=20 out=50" in transcript
    summary = transcript.strip().splitlines()[-1]
    assert "等待時間" in summary and "用量" in summary
    assert "費用" not in summary

    assert "max_tokens" not in sent
    assert sent["max_completion_tokens"] >= 1000
    assert reply.text and reply.out_tokens == 50
    print("✅ test_openai_request_uses_reasoning_model_limit")


def test_gemini_output_includes_thinking_once():
    """Google 另列思考用量，輸出費用要算進去。"""
    usage = SimpleNamespace(prompt_token_count=20, candidates_token_count=50, thoughts_token_count=30)
    response = SimpleNamespace(text="這是一份測試回答。", usage_metadata=usage)
    sent = {}

    def generate_content(**kwargs):
        sent.update(kwargs)
        return response

    client = SimpleNamespace(models=SimpleNamespace(generate_content=generate_content))
    google = SimpleNamespace(genai=SimpleNamespace(Client=lambda: client))
    with patch.dict(os.environ, {"GOOGLE_API_KEY": "test-only"}, clear=True), \
         patch.dict(sys.modules, {"google": google}):
        output = StringIO()
        with redirect_stdout(output):
            runpy.run_path(str(Path(__file__).with_name("starter.py")), run_name="__main__")
        assert "in=20 out=80" in output.getvalue()
        assert sent["model"] == "gemini-3.6-flash"
        assert sent["model"] in output.getvalue()
        usage.thoughts_token_count = None
        assert call_gemini("test").out_tokens == 50
        del usage.thoughts_token_count
        assert call_gemini("test").out_tokens == 50
        usage.candidates_token_count = None
        assert call_gemini("test").out_tokens is None
        output = StringIO()
        with redirect_stdout(output):
            runpy.run_path(str(Path(__file__).with_name("starter.py")), run_name="__main__")
        assert "in=20 out=?" in output.getvalue()
    print("✅ test_gemini_output_includes_thinking_once")


if __name__ == "__main__":
    test_skip_when_no_key()
    test_compare_returns_only_valid_replies()
    test_reply_dataclass_shape()
    test_compare_one_provider_set()
    test_openai_request_uses_reasoning_model_limit()
    test_gemini_output_includes_thinking_once()
    print("\n🎉 all pass — 沒設金鑰的那家會跳過，其他家照樣比較")
