"""
C1 週末出遊小助手：會自己查天氣，查完就停（本機版，用 Ollama）

跑法：
    ollama pull qwen2.5:3b
    python starter.py
    python starter.py "台北週六幾度？"

還沒裝 Ollama？先跑 python demo.py，不用模型也看得到每一步。
雲端版在 starter_anthropic.py，工具完全一樣，只換了問模型的方式。
"""

import json
import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = os.environ.get("MODEL", "qwen2.5:3b")
MAX_STEPS = 5  # 最多問模型幾次，到了就停
QUESTION = "週六和週日，哪天比較適合出門走走？"
RULES = "你是出遊小助手。只根據查到的天氣，用繁體中文簡短回答。"

# === 1. 工具：一個普通的函式，只讀資料 ===

WEATHER = {  # 練習用的台北天氣，改數字試試看
    "週六": {"氣溫": 26, "降雨機率": 80},
    "週日": {"氣溫": 29, "降雨機率": 10},
}


def get_weather(day):
    if day not in WEATHER:
        raise ValueError(f"沒有{day}的天氣，只有{'和'.join(WEATHER)}")
    return {"日子": day, **WEATHER[day]}


# === 2. 工具說明：告訴模型有什麼工具、要填什麼 ===

TOOLS = {
    "get_weather": {
        "run": get_weather,
        "description": "查台北某一天的氣溫和降雨機率，一次查一天",
        "schema": {
            "type": "object",
            "properties": {"day": {"type": "string", "description": "想查星期幾，例如 週六"}},
            "required": ["day"],
            "additionalProperties": False,
        },
    },
}


# === 3. 先檢查，再動手 ===

def use_tool(name, args):
    """回傳（結果文字, 有沒有擋下）。擋下時，把原因寫清楚還給模型。"""
    if name not in TOOLS:
        return f"沒有 {name} 這個工具", True
    fields = TOOLS[name]["schema"]["required"]
    if not isinstance(args, dict) or set(args) != set(fields) or not all(isinstance(v, str) for v in args.values()):
        return f"要填的欄位是 {'、'.join(fields)}，都填文字", True
    try:
        return json.dumps(TOOLS[name]["run"](**args), ensure_ascii=False), False
    except ValueError as problem:
        return str(problem), True


# === 4. 迴圈：問模型 → 用工具 → 把結果交回去，直到它回答 ===

def ask(question, client):
    messages = [{"role": "system", "content": RULES}, {"role": "user", "content": question}]
    tools = [
        {"type": "function", "function": {
            "name": name, "description": tool["description"], "parameters": tool["schema"]}}
        for name, tool in TOOLS.items()
    ]
    for step in range(1, MAX_STEPS + 1):
        reply = client.chat.completions.create(
            model=MODEL, messages=messages, tools=tools, temperature=0,  # 0：回答比較固定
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
            result, blocked = use_tool(call.function.name, args)
            print(f"第 {step} 輪　請求：{call.function.name} {call.function.arguments}")
            print(f"　　　　{'擋下' if blocked else '結果'}：{result}")
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    print(f"停：問了 {MAX_STEPS} 次還沒有答案，先停下來。")
    return None


if __name__ == "__main__":
    from openai import OpenAI

    question = " ".join(sys.argv[1:]) or QUESTION
    print(f"你問：{question}")
    answer = ask(question, OpenAI(base_url="http://localhost:11434/v1", api_key="ollama"))

    # === 自我驗證 ===
    assert answer, "還沒有答案。再跑一次，或看看停在哪一輪"
    assert use_tool("get_weather", {"day": "週五"})[1], "沒有週五的資料，應該擋下"
    assert use_tool("send_email", {})[1], "清單上沒有的工具，應該擋下"
