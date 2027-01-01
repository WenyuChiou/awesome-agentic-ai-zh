"""
Stage 1 練習 5：錯誤處理與自動重試 — 雲端版（Anthropic Claude）。

先分清楚哪些錯誤值得重試：
    1. 金鑰錯誤（401 AuthenticationError）→ 不重試，直接停
    2. 請求太頻繁（429 RateLimitError）→ 等一下再試，每次等久一點
    3. 網路中斷（APIConnectionError）→ 等一下再試，每次等久一點

跑法：
    pip install -r requirements.txt
    # 依同一個資料夾的 README 設定 ANTHROPIC_API_KEY。
    python starter_anthropic.py

費用請依實際用量和計費請求次數估算。這個資料夾的 README 有情境 2 的試算方式和官方價目。
本機免費的版本在 starter.py。
"""

from __future__ import annotations

import os
import random
import sys
import time
from typing import Any, Callable

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic
from anthropic import (
    APIConnectionError,
    APIStatusError,
    AuthenticationError,
    RateLimitError,
)


# === Retry wrapper ===

RETRIABLE = (APIConnectionError, RateLimitError)
MAX_ATTEMPTS = 4
BASE_DELAY = 1.0  # 秒


def with_retry(fn: Callable[[], Any], *, max_attempts: int = MAX_ATTEMPTS, base_delay: float = BASE_DELAY, sleep_fn=time.sleep) -> Any:
    """
    失敗就等一下再試，每次等的時間加倍（exponential backoff）。
    - 列在 RETRIABLE 的錯誤 → 等 base * 2^attempt 秒，再加一點隨機時間（jitter）
    - 其他錯誤（例如 AuthenticationError）→ 直接停，不浪費時間
    """
    last_exc = None
    for attempt in range(max_attempts):
        try:
            return fn()
        except RETRIABLE as e:  # noqa: PERF203
            last_exc = e
            if attempt == max_attempts - 1:
                break  # 最後一次也失敗，離開迴圈，把錯誤往外丟
            delay = base_delay * (2 ** attempt) + random.uniform(0, 0.3)
            print(f"  ⚠ attempt {attempt+1}/{max_attempts} fail ({type(e).__name__}); retry in {delay:.1f}s")
            sleep_fn(delay)
    raise last_exc  # type: ignore[misc]


# === 三種情境 ===

def demo_bad_key() -> None:
    """情境 1：故意用錯的金鑰，看 AuthenticationError。"""
    print("\n[情境 1] 故意用錯的金鑰")
    client = anthropic.Anthropic(api_key="sk-ant-FAKE-KEY-DO-NOT-USE")
    try:
        client.messages.create(
            model="claude-haiku-4-5",
            max_tokens=10,
            messages=[{"role": "user", "content": "hi"}],
        )
    except AuthenticationError as e:
        print(f"  ✅ 抓到 AuthenticationError：{e.status_code}")
        print("  💡 上線時：馬上通知負責的人，別再重試。金鑰不會自己變對")


def demo_with_retry() -> None:
    """情境 2：外面包著 with_retry，正常問一次。應該第一次就成功。"""
    print("\n[情境 2] 正常問一次，失敗會自動重試")
    client = anthropic.Anthropic()

    def call():
        return client.messages.create(
            model="claude-haiku-4-5",
            max_tokens=30,
            messages=[{"role": "user", "content": "用一個 emoji 回答。"}],
        )

    msg = with_retry(call)
    print(f"  ✅ 成功，收到回答：{msg.content[0].text}")


def demo_too_long_prompt() -> None:
    """情境 3：故意丟一段超長的內容，看超過模型讀得下的量會怎樣。"""
    print("\n[情境 3] 內容太長，超過模型一次讀得下的量")
    client = anthropic.Anthropic()
    huge_prompt = "重複很多次的 token。" * 300_000  # 約 150 萬個詞元，超過這個模型的上限

    try:
        client.messages.create(
            model="claude-haiku-4-5",
            max_tokens=10,
            messages=[{"role": "user", "content": huge_prompt}],
        )
    except APIStatusError as e:
        print(f"  ✅ 抓到 APIStatusError：{e.status_code}")
        print("  💡 上線時：先算有多少詞元，太長就別送出")


if __name__ == "__main__":
    demo_bad_key()
    demo_with_retry()
    demo_too_long_prompt()

    # === 自我驗證 ===
    assert APIConnectionError in RETRIABLE, "網路中斷應該再試一次"
    assert AuthenticationError not in RETRIABLE, "金鑰錯了，重試也沒用"
    print("\n✅ 練習 5 完成：連線中斷可以重試，金鑰錯誤要先修正")
