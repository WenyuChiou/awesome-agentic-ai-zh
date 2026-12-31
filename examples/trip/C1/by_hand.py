"""練習 2、3 寫完的樣子。卡住時拿來對照：python by_hand.py"""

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
    if name != "get_weather":
        return f"沒有 {name} 這個工具"
    if args.get("day") not in list(WEATHER):
        return "沒有這天的天氣，只有週六和週日"
    return get_weather(args["day"])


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
