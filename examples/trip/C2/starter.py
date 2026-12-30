"""
C2 週末出遊小助手：會翻公告，也記得你的偏好（本機版，用 Ollama）

跑法：
    ollama pull qwen2.5:3b
    ollama pull qwen3-embedding:0.6b
    python starter.py
    python starter.py "請記住，我都搭捷運。"

還沒裝 Ollama？先跑 python demo.py，不用模型也看得到每一步。
公告每次都先找好（search.py）。天氣和記偏好，用 C1 學過的工具。
"""

import json
import os
import sys

import memory
from search import RULES, search, source

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = os.environ.get("MODEL", "qwen2.5:3b")
MAX_STEPS = 5  # 最多問模型幾次，到了就停
QUESTION = "星光館週日幾點開門？"
TOOL_RULES = "天氣用工具查。使用者說到自己的習慣或喜好，先用工具記下來。"

# === 1. 工具：天氣跟 C1 一樣，多了記偏好 ===

WEATHER = {  # 練習用的台北天氣
    "週六": {"氣溫": 26, "降雨機率": 80},
    "週日": {"氣溫": 29, "降雨機率": 10},
}


def get_weather(day):
    if day not in WEATHER:
        raise ValueError(f"沒有{day}的天氣，只有{'和'.join(WEATHER)}")
    return {"日子": day, **WEATHER[day]}


def one_text(name, description):
    """工具只要填一格文字時，用這個寫工具說明。"""
    return {
        "type": "object",
        "properties": {name: {"type": "string", "description": description}},
        "required": [name],
        "additionalProperties": False,
    }


TOOLS = {
    "get_weather": {
        "run": get_weather,
        "description": "查台北某一天的氣溫和降雨機率，一次查一天",
        "schema": one_text("day", "想查星期幾，例如 週六"),
    },
    "remember": {
        "run": memory.remember,
        "description": "使用者說到自己的習慣或喜好時，用這個記下來，下次才記得",
        "schema": one_text("note", "使用者的習慣或喜好，例如 不吃辣"),
    },
}


def use_tool(name, args):
    """回傳（結果文字, 有沒有擋下）。跟 C1 一樣，先檢查再動手。"""
    if name not in TOOLS:
        return f"沒有 {name} 這個工具", True
    fields = TOOLS[name]["schema"]["required"]
    if not isinstance(args, dict) or set(args) != set(fields) or not all(isinstance(v, str) for v in args.values()):
        return f"要填的欄位是 {'、'.join(fields)}，都填文字", True
    try:
        return json.dumps(TOOLS[name]["run"](**args), ensure_ascii=False), False
    except ValueError as problem:
        return str(problem), True


# === 2. 這次要給模型看什麼：規則、找到的公告、你的偏好 ===

def prepare(question, find=search):
    found, notes = find(question), memory.load()
    for chunk in found:
        print(f"翻到：{source(chunk)}")
    text = "\n\n".join([RULES, *found, TOOL_RULES])
    if notes:
        print(f"記得：{'、'.join(notes)}")
        text += f"\n\n使用者的偏好：{'、'.join(notes)}。照偏好回答，其他的不用說。"
    return text


# === 3. 迴圈：跟 C1 一樣 ===

def ask(question, client, find=search):
    messages = [{"role": "system", "content": prepare(question, find)}, {"role": "user", "content": question}]
    tools = [
        {"type": "function", "function": {
            "name": name, "description": tool["description"], "parameters": tool["schema"]}}
        for name, tool in TOOLS.items()
    ]
    for step in range(1, MAX_STEPS + 1):
        reply = client.chat.completions.create(
            model=MODEL, messages=messages, tools=tools, temperature=0,
        ).choices[0].message
        if not reply.tool_calls:
            print(f"第 {step} 輪　回答：{reply.content}")
            return reply.content
        messages.append(reply.model_dump(exclude_none=True))
        for call in reply.tool_calls:
            try:
                args = json.loads(call.function.arguments)
            except json.JSONDecodeError:
                args = None
            print(f"第 {step} 輪　請求：{call.function.name} {call.function.arguments}")
            result, blocked = use_tool(call.function.name, args)
            print(f"　　　　{'擋下' if blocked else '結果'}：{result}")
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    print(f"停：問了 {MAX_STEPS} 次還沒有答案，先停下來。")
    return None


if __name__ == "__main__":
    from search import connect

    question = " ".join(sys.argv[1:]) or QUESTION
    print(f"你問：{question}")
    answer = ask(question, connect())

    # === 自我驗證 ===
    assert answer, "還沒有答案。再跑一次，或看看停在哪一輪"
    if question == QUESTION:
        assert "開放時間" in source(search(QUESTION)[0]), "問幾點開門，第一段應該是開放時間"
    assert use_tool("send_email", {})[1], "清單上沒有的工具，應該擋下"
