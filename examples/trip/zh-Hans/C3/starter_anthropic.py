"""
C3 周末出游小助手：云端版（Anthropic）

跑法：先设置 ANTHROPIC_API_KEY，再运行 python starter_anthropic.py
费用：一次问模型 2 次，先预留 $0.01。

翻公告还是用你电脑上的 Ollama，不用钱。问题和找到的公告会送到 Anthropic。
计划、流程图、停下来等你，都直接用 starter.py 的，这里只换了问模型的方式。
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
        if reply.stop_reason != "end_turn":  # 被拒绝，或写到一半就满了
            raise RuntimeError(f"模型没有正常答完（{reply.stop_reason}），先停下来。")
        return "".join(block.text for block in reply.content if block.type == "text")

    return ask


if __name__ == "__main__":
    import anthropic

    main(make_ask(anthropic.Anthropic()))  # 自我验证在 starter.py 的 main() 最后，两个版本共用
