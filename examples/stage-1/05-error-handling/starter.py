"""
Stage 1 練習 5：錯誤處理與自動重試 — Path A（本機 Ollama，免費）。

先分清楚哪些錯誤值得重試：
    1. 金鑰錯誤（401 AuthenticationError）→ 不重試，直接停
    2. 請求太頻繁（429 RateLimitError）→ 等一下再試，每次等久一點
    3. 網路中斷（APIConnectionError）→ 等一下再試，每次等久一點

跑法：
    pip install -r requirements.txt
    ollama pull gemma4:e4b   # Stage 1+2 預設、CPU-friendly
    ollama serve             # 預設 port 11434
    python starter.py

驗證：
    python test.py   （用假錯誤，不用真的斷網）

想看 Anthropic 版本：
    python starter_anthropic.py   （需 ANTHROPIC_API_KEY）

本機的 Ollama 沒有用量限制，所以看不到真的 429 錯誤。
`python test.py` 改用假錯誤，照樣能把重試的每一步跑過一遍。
"""

from __future__ import annotations

import os
import random
import sys
import time
from typing import Any, Callable

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import (
    APIConnectionError,
    APIStatusError,
    AuthenticationError,
    OpenAI,
    RateLimitError,
)

MODEL = os.environ.get("MODEL", "gemma4:e4b")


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
                break
            delay = base_delay * (2 ** attempt) + random.uniform(0, 0.3)
            print(f"  ⚠ attempt {attempt+1}/{max_attempts} fail ({type(e).__name__}); retry in {delay:.1f}s")
            sleep_fn(delay)
    raise last_exc  # type: ignore[misc]


# === 三種情境 ===

def demo_bad_key() -> None:
    """情境 1：故意連到一個沒人回應的連接埠，看 APIConnectionError。"""
    print("\n[情境 1] 故意連到一個沒人回應的連接埠")
    client = OpenAI(base_url="http://localhost:65535/v1", api_key="ollama")
    try:
        client.chat.completions.create(
            model=MODEL,
            max_tokens=10,
            messages=[{"role": "user", "content": "hi"}],
        )
    except APIConnectionError:
        print("  ✅ 抓到 APIConnectionError")
        print("  💡 上線時：等一下再試。網路中斷通常是暫時的")


def demo_with_retry() -> bool:
    """情境 2：外面包著 with_retry，正常問一次。連得上就回傳 True。"""
    print("\n[情境 2] 正常問一次，失敗會自動重試（要先打開 Ollama）")
    client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

    def call():
        return client.chat.completions.create(
            model=MODEL,
            max_tokens=30,
            reasoning_effort="none",  # 先關掉思考，不然 30 個 token 可能在回答前就用完
            messages=[{"role": "user", "content": "用一個 emoji 回答。"}],
        )

    try:
        msg = with_retry(call)
        print(f"  ✅ 成功，收到回答：{msg.choices[0].message.content}")
        return True
    except APIConnectionError:
        print("  ⚠ 連不上 Ollama。先打開它，或在另一個終端機執行 `ollama serve`")
        return False


def demo_too_long_prompt() -> None:
    """情境 3：故意丟一段超長的內容，看超過模型讀得下的量會怎樣。"""
    print("\n[情境 3] 內容太長，超過模型一次讀得下的量")
    client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    huge_prompt = "重複很多次的 token。" * 200_000  # 約 100 萬個詞元

    try:
        client.chat.completions.create(
            model=MODEL,
            max_tokens=10,
            messages=[{"role": "user", "content": huge_prompt}],
        )
        print("  ⚠ Ollama 沒有報錯，可能直接切掉了一部分。雲端通常會回 400")
    except APIStatusError as e:
        print(f"  ✅ 抓到 APIStatusError：{e.status_code}")
        print("  💡 上線時：先算有多少詞元，太長就別送出")
    except APIConnectionError:
        print("  ⚠ 連不上 Ollama，這一題先跳過")


if __name__ == "__main__":
    demo_bad_key()
    connected = demo_with_retry()
    demo_too_long_prompt()

    # === 自我驗證 ===
    assert APIConnectionError in RETRIABLE, "網路中斷應該再試一次"
    assert AuthenticationError not in RETRIABLE, "金鑰錯了，重試也沒用"
    if connected:
        print("\n✅ 練習 5 完成：連線中斷可以重試，金鑰錯誤要先修正。費用 $0")
    else:
        print("\n⚠ 情境 2、3 還沒跑到。打開 Ollama 後，再執行一次。")
