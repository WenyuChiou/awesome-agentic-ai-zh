"""
C1 週六出遊小助手：會查天氣，查完就停（本機版，用 Ollama）

跑法：
    ollama pull qwen2.5:3b
    python starter.py
    python starter.py "台北週六幾度？"

還沒裝 Ollama？先跑 python demo.py，不用模型也看得到每一步。
雲端版在 starter_anthropic.py，每次先預留 $0.05。
"""

import json
import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = os.environ.get("MODEL", "qwen2.5:3b")
MAX_STEPS = 5  # 最多問模型幾次，到了就停
QUESTION = "週六想在台北走走，去哪好？"
RULES = "你是出遊小助手。先查天氣再找地點，下雨機率 50% 以上選室內。只根據查到的資料，用繁體中文簡短回答。"

# === 1. 工具：兩個一般的函式，只讀資料 ===

WEATHER = {  # 練習用的天氣，改數字試試看
    "週六": {"氣溫": 26, "降雨機率": 80},
    "週日": {"氣溫": 29, "降雨機率": 10},
}
PLACES = {"室內": "星光館", "戶外": "河濱公園"}


def get_weather(city, day):
    return {"城市": city, "日子": day, **WEATHER[day]}


def find_places(kind):
    return {"類型": kind, "地點": PLACES[kind]}


# === 2. 工具說明：告訴模型有哪些工具、每一格要填什麼 ===

TOOLS = {
    "get_weather": {
        "run": get_weather,
        "about": "查台北某一天的氣溫和降雨機率",
        "fields": {"city": ["台北"], "day": ["週六", "週日"]},
    },
    "find_places": {
        "run": find_places,
        "about": "找適合走走的地點。先查過天氣，才知道要室內還是戶外",
        "fields": {"kind": ["室內", "戶外"]},
    },
}


def schema(tool):
    return {
        "type": "object",
        "properties": {name: {"type": "string", "enum": ok} for name, ok in tool["fields"].items()},
        "required": list(tool["fields"]),
        "additionalProperties": False,
    }


# === 3. 先檢查，再動手 ===

def use_tool(name, args):
    """回傳（結果文字, 有沒有出錯）。模型填錯時，把原因寫清楚還給它。"""
    if name not in TOOLS:
        return f"沒有 {name} 這個工具", True
    fields = TOOLS[name]["fields"]
    if not isinstance(args, dict) or set(args) != set(fields):
        return f"要填的欄位是 {'、'.join(fields)}", True
    for field, ok in fields.items():
        if args[field] not in ok:
            return f"{field} 只能填 {'、'.join(ok)}", True
    return json.dumps(TOOLS[name]["run"](**args), ensure_ascii=False), False


# === 4. 迴圈：問模型 → 用工具 → 把結果交回去，直到它回答 ===

def ask(question, client):
    messages = [{"role": "system", "content": RULES}, {"role": "user", "content": question}]
    tools = [
        {"type": "function", "function": {"name": n, "description": t["about"], "parameters": schema(t)}}
        for n, t in TOOLS.items()
    ]
    for step in range(1, MAX_STEPS + 1):
        reply = client.chat.completions.create(model=MODEL, messages=messages, tools=tools).choices[0].message
        if not reply.tool_calls:
            print(f"第 {step} 輪　回答：{reply.content}")
            return reply.content
        messages.append(reply.model_dump(exclude_none=True))
        for call in reply.tool_calls:
            try:
                args = json.loads(call.function.arguments)
            except json.JSONDecodeError:
                args = None
            result, failed = use_tool(call.function.name, args)
            print(f"第 {step} 輪　請求：{call.function.name} {call.function.arguments}")
            print(f"　　　　{'擋下' if failed else '結果'}：{result}")
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    print(f"停：問了 {MAX_STEPS} 次還沒有答案，先停下來。")
    return None


if __name__ == "__main__":
    from openai import OpenAI

    question = " ".join(sys.argv[1:]) or QUESTION
    print(f"你問：{question}")
    ask(question, OpenAI(base_url="http://localhost:11434/v1", api_key="ollama"))
