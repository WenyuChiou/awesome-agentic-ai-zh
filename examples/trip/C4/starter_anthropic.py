"""
C4 考考你的助手：雲端版（Anthropic）

跑法：先設定 ANTHROPIC_API_KEY，再執行 python starter_anthropic.py
費用：6 題各問一次，先預留 $0.01。

翻公告還是用你電腦上的 Ollama，不用錢。考題和找到的公告會送到 Anthropic。
考題和批改都跟 starter.py 一樣，所以能直接比兩個模型。
"""

import os

from starter import main

MODEL = os.environ.get("MODEL", "claude-haiku-5-5")


def make_answer(client):
    def answer(rules, found, question):
        reply = client.messages.create(
            model=MODEL, max_tokens=2000, system="\n\n".join([rules, *found]),
            messages=[{"role": "user", "content": question}],
        )
        if reply.stop_reason != "end_turn":  # 被拒絕，或寫到一半就滿了
            return f"（沒有答完：{reply.stop_reason}）"
        return "".join(block.text for block in reply.content if block.type == "text").strip()

    return answer


if __name__ == "__main__":
    import anthropic

    main(make_answer(anthropic.Anthropic()))  # 自我驗證在 starter.py 的 main() 最後，兩個版本共用
