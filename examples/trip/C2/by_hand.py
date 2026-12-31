"""練習 3 寫完的樣子：C1 的 my_agent.py，接上公告和偏好。卡住時拿來對照：python by_hand.py"""

import json

WEATHER = {
    "週六": {"氣溫": 26, "降雨機率": 80},
    "週日": {"氣溫": 29, "降雨機率": 10},
}


def get_weather(day):
    return {"日子": day, **WEATHER[day]}


TOOLS = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "查台北某一天的氣溫和降雨機率，一次查一天",
        "parameters": {
            "type": "object",
            "properties": {
                "day": {"type": "string", "description": "想查星期幾，例如 週六"},
            },
            "required": ["day"],
        },
    },
}]

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
messages = [
    {"role": "system", "content": "你是出遊小助手。只根據查到的天氣，用繁體中文簡短回答。"},
    {"role": "user", "content": "週六和週日，哪天比較適合出門走走？"},
]


def ask_model():
    reply = client.chat.completions.create(model="qwen2.5:3b", messages=messages, tools=TOOLS, temperature=0)
    return reply.choices[0].message


def use_tool(name, args):
    if not isinstance(args, dict):
        return "格式不對"
    if name == "remember" and args.get("note"):
        return remember(str(args["note"]))
    if name != "get_weather":
        return f"沒有 {name} 這個工具"
    if args.get("day") not in list(WEATHER):
        return "沒有這天的天氣，只有週六和週日"
    return get_weather(args["day"])


from search import prepare  # 你自己寫的是 from my_search import prepare

messages = prepare(input("想問什麼？ "))
messages[0]["content"] += "\n\n天氣用工具查。使用者說到自己的習慣或喜好，先用工具記下來。"


from pathlib import Path

MEMORY = Path("my_memory.json")
notes = json.loads(MEMORY.read_text(encoding="utf-8")) if MEMORY.exists() else []
if notes:
    print("記得：", notes)
    messages[0]["content"] += "\n\n使用者的偏好：" + "、".join(notes) + "。照偏好回答，其他的不用說。"


def remember(note):
    if input(f"要記住「{note}」嗎？(y/n) ").strip().lower() != "y":
        return "使用者不同意，沒有記"
    notes.append(note)
    MEMORY.write_text(json.dumps(notes, ensure_ascii=False), encoding="utf-8")
    return "記好了"


TOOLS.append({
    "type": "function",
    "function": {
        "name": "remember",
        "description": "使用者說到自己的習慣或喜好時，用這個記下來，下次才記得",
        "parameters": {
            "type": "object",
            "properties": {
                "note": {"type": "string", "description": "使用者的習慣或喜好，例如 不吃辣"},
            },
            "required": ["note"],
        },
    },
})


for step in range(5):
    reply = ask_model()
    if not reply.tool_calls:
        print("回答：", reply.content)
        break
    messages.append(reply.model_dump(exclude_none=True))
    for call in reply.tool_calls:
        args = json.loads(call.function.arguments)
        result = use_tool(call.function.name, args)
        print("查到：", result)
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": json.dumps(result, ensure_ascii=False),
        })
else:
    print("問了 5 次還沒有答案，先停。")
