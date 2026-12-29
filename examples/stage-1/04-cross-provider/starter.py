"""
Stage 1 練習 4：同一題，問不同的模型 — starter.py

同一題各問 Claude、GPT 和 Gemini，再印成對照表。
哪一家沒設金鑰就跳過，程式照樣跑完。

跑法：
    pip install -r requirements.txt
    export ANTHROPIC_API_KEY=...   # 至少設一個
    export OPENAI_API_KEY=...      # （可選）
    export GOOGLE_API_KEY=...      # （可選）
    python starter.py

驗證：
    python test.py  （用假的回應，不會連到雲端）
"""

from __future__ import annotations

import os
import sys
import time
from dataclasses import dataclass

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


PROMPT = "用 1-2 句話解釋 AGI 跟 narrow AI 的差別。"


@dataclass
class Reply:
    provider: str
    model: str
    text: str
    in_tokens: int
    out_tokens: int | None
    latency_ms: int


def call_claude(prompt: str) -> Reply | None:
    if not os.environ.get("ANTHROPIC_API_KEY"):
        return None
    import anthropic

    client = anthropic.Anthropic()
    t0 = time.time()
    msg = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=200,
        messages=[{"role": "user", "content": prompt}],
    )
    return Reply(
        provider="Anthropic",
        model="claude-haiku-4-5",
        text=msg.content[0].text,
        in_tokens=msg.usage.input_tokens,
        out_tokens=msg.usage.output_tokens,
        latency_ms=int((time.time() - t0) * 1000),
    )


def call_openai(prompt: str) -> Reply | None:
    if not os.environ.get("OPENAI_API_KEY"):
        return None
    from openai import OpenAI

    client = OpenAI()
    t0 = time.time()
    r = client.chat.completions.create(
        model="gpt-5-mini",
        # 推理模型不收 max_tokens。這個上限也包含看不到的推理 token，所以留寬一點。
        max_completion_tokens=1000,
        reasoning_effort="low",
        messages=[{"role": "user", "content": prompt}],
    )
    return Reply(
        provider="OpenAI",
        model="gpt-5-mini",
        text=r.choices[0].message.content or "",
        in_tokens=r.usage.prompt_tokens,
        out_tokens=r.usage.completion_tokens,
        latency_ms=int((time.time() - t0) * 1000),
    )


def call_gemini(prompt: str) -> Reply | None:
    if not os.environ.get("GOOGLE_API_KEY"):
        return None
    from google import genai

    model = "gemini-3.6-flash"
    client = genai.Client()
    t0 = time.time()
    r = client.models.generate_content(
        model=model,
        contents=prompt,
    )
    usage = getattr(r, "usage_metadata", None)
    # Google 把回答和思考分開記錄，兩者都算輸出。缺少回答用量時不能當成零。
    answer_tokens = getattr(usage, "candidates_token_count", None)
    thinking_tokens = getattr(usage, "thoughts_token_count", None) or 0
    return Reply(
        provider="Google",
        model=model,
        text=r.text,
        in_tokens=getattr(usage, "prompt_token_count", 0) or 0,
        out_tokens=answer_tokens + thinking_tokens if answer_tokens is not None else None,
        latency_ms=int((time.time() - t0) * 1000),
    )


def compare(prompt: str) -> list[Reply]:
    replies = []
    for fn in (call_claude, call_openai, call_gemini):
        r = fn(prompt)
        if r is None:
            print(f"⚠ skip {fn.__name__}（沒有設定這一家的金鑰）")
        else:
            replies.append(r)
    return replies


if __name__ == "__main__":
    print(f"prompt: {PROMPT}\n" + "=" * 60)
    replies = compare(PROMPT)

    for r in replies:
        out = r.out_tokens if r.out_tokens is not None else "?"
        print(f"\n[{r.provider} / {r.model}]  latency={r.latency_ms}ms  in={r.in_tokens} out={out}")
        print(r.text)

    # === 自我驗證 ===
    assert len(replies) >= 1, "至少要有一家回答（請先設定一把 API 金鑰）"
    for r in replies:
        assert len(r.text) > 5, f"{r.provider} 的回答太短"
        assert r.in_tokens > 0, f"{r.provider} 沒有回報輸入詞元數"
    print(f"\n✅ 練習 4 完成：收到 {len(replies)} 份回答。可以看看回答內容、等待時間和用量。")
