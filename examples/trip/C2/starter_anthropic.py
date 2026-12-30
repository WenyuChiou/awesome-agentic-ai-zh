"""
C2 週末出遊小助手：雲端版（Anthropic）

跑法：先設定 ANTHROPIC_API_KEY，再執行 python starter_anthropic.py
費用：一次約問模型 1 到 2 次，先預留 $0.01。

翻公告還是用你電腦上的 Ollama，不用錢。找到的公告和你的偏好會送到 Anthropic。
工具、檢查、要給模型看的內容，都直接用 starter.py 的，這裡只換了問模型的方式。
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
            print(f"第 {step} 輪　回答：{answer}")
            return answer
        if reply.stop_reason != "tool_use":  # 被拒絕，或寫到一半就滿了
            print(f"停：模型沒有正常答完（{reply.stop_reason}）。")
            return None
        messages.append({"role": "assistant", "content": reply.content})  # 整份放回去，別挑
        results = []
        for block in reply.content:
            if block.type != "tool_use":
                continue
            print(f"第 {step} 輪　請求：{block.name} {block.input}")
            result, blocked = use_tool(block.name, block.input)
            print(f"　　　　{'擋下' if blocked else '結果'}：{result}")
            results.append({
                "type": "tool_result", "tool_use_id": block.id, "content": result, "is_error": blocked,
            })
        messages.append({"role": "user", "content": results})
    print(f"停：問了 {MAX_STEPS} 次還沒有答案，先停下來。")
    return None


if __name__ == "__main__":
    import anthropic

    question = " ".join(sys.argv[1:]) or QUESTION
    print(f"你問：{question}")
    answer = ask(question, anthropic.Anthropic())

    # === 自我驗證 ===
    assert answer, "還沒有答案。看看停在哪一輪、原因是什麼"
    assert use_tool("send_email", {})[1], "清單上沒有的工具，應該擋下"
