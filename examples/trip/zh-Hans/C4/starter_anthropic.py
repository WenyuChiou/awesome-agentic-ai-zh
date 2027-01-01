"""
C4 考考你的助手：云端版（Anthropic）

跑法：先设置 ANTHROPIC_API_KEY，再运行 python starter_anthropic.py
费用：6 题各问一次，先预留 $0.01。

翻公告还是用你电脑上的 Ollama，不用钱。考题和找到的公告会送到 Anthropic。
考题和批改都跟 starter.py 一样，所以能直接比两个模型。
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
        if reply.stop_reason != "end_turn":  # 被拒绝，或写到一半就满了
            return f"（没有答完：{reply.stop_reason}）"
        return "".join(block.text for block in reply.content if block.type == "text").strip()

    return answer


if __name__ == "__main__":
    import anthropic

    main(make_answer(anthropic.Anthropic()))  # 自我验证在 starter.py 的 main() 最后，两个版本共用
