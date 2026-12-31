"""
C3 週末出遊小助手：雲端版（Anthropic）

跑法：先設定 ANTHROPIC_API_KEY，再執行 python starter_anthropic.py
費用：一次問模型 2 次，先預留 $0.01。

翻公告還是用你電腦上的 Ollama，不用錢。問題和找到的公告會送到 Anthropic。
計畫、流程圖、停下來等你，都直接用 starter.py 的，這裡只換了問模型的方式。
"""

import os

from starter import main

MODEL = os.environ.get("MODEL", "claude-haiku-5-5")


def make_ask(client):
    def ask(rules, text):
        reply = client.messages.create(
            model=MODEL, max_tokens=2000, system=rules,
            messages=[{"role": "user", "content": text}],
        )
        if reply.stop_reason != "end_turn":  # 被拒絕，或寫到一半就滿了
            raise RuntimeError(f"模型沒有正常答完（{reply.stop_reason}），先停下來。")
        return "".join(block.text for block in reply.content if block.type == "text")

    return ask


if __name__ == "__main__":
    import anthropic

    main(make_ask(anthropic.Anthropic()))  # 自我驗證在 starter.py 的 main() 最後，兩個版本共用
