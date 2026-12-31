"""
C2 周末出游小助手：云端版（Anthropic）

跑法：先设置 ANTHROPIC_API_KEY，再运行 python starter_anthropic.py
费用：一次约问模型 1 到 2 次，先预留 $0.01。

翻公告还是用你电脑上的 Ollama，不用钱。找到的公告和你的偏好会送到 Anthropic。
工具、检查、要给模型看的内容，都直接用 starter.py 的，这里只换了问模型的方式。
"""

import os
import sys

from search import search
from starter import MAX_STEPS, QUESTION, TOOLS, prepare, use_tool

MODEL = os.environ.get("MODEL", "claude-haiku-5-5")


def ask(question, client, find=search):
    system = prepare(question, find)
    messages = [{"role": "user", "content": question}]
    tools = [
        {"name": name, "description": tool["description"], "input_schema": tool["schema"]}
        for name, tool in TOOLS.items()
    ]
    for step in range(1, MAX_STEPS + 1):
        reply = client.messages.create(
            model=MODEL, max_tokens=2000, system=system, messages=messages, tools=tools,
        )
        if reply.stop_reason == "end_turn":
            answer = "".join(block.text for block in reply.content if block.type == "text")
            print(f"第 {step} 轮　回答：{answer}")
            return answer
        if reply.stop_reason != "tool_use":  # 被拒绝，或写到一半就满了
            print(f"停：模型没有正常答完（{reply.stop_reason}）。")
            return None
        messages.append({"role": "assistant", "content": reply.content})  # 整份放回去，别挑
        results = []
        for block in reply.content:
            if block.type != "tool_use":
                continue
            print(f"第 {step} 轮　请求：{block.name} {block.input}")
            result, blocked = use_tool(block.name, block.input)
            print(f"　　　　{'拦下' if blocked else '结果'}：{result}")
            results.append({
                "type": "tool_result", "tool_use_id": block.id, "content": result, "is_error": blocked,
            })
        messages.append({"role": "user", "content": results})
    print(f"停：问了 {MAX_STEPS} 次还没有答案，先停下来。")
    return None


if __name__ == "__main__":
    import anthropic

    question = " ".join(sys.argv[1:]) or QUESTION
    print(f"你问：{question}")
    answer = ask(question, anthropic.Anthropic())

    # === 自我验证 ===
    assert answer, "还没有答案。看看停在哪一轮、原因是什么"
    assert use_tool("send_email", {})[1], "清单上没有的工具，应该拦下"
