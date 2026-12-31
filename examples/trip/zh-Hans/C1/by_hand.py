"""练习 2、3 写完的样子。卡住时拿来对照：python by_hand.py"""

import json

WEATHER = {
    "周六": {"气温": 26, "降雨概率": 80},
    "周日": {"气温": 29, "降雨概率": 10},
}


def get_weather(day):
    return {"日子": day, **WEATHER[day]}


TOOLS = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "查台北某一天的气温和降雨概率，一次查一天",
        "parameters": {
            "type": "object",
            "properties": {
                "day": {"type": "string", "description": "想查星期几，例如 周六"},
            },
            "required": ["day"],
        },
    },
}]

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
messages = [
    {"role": "system", "content": "你是出游小助手。只根据查到的天气，用简体中文简短回答。"},
    {"role": "user", "content": "周六和周日，哪天比较适合出门走走？"},
]


def ask_model():
    reply = client.chat.completions.create(model="qwen2.5:3b", messages=messages, tools=TOOLS, temperature=0)
    return reply.choices[0].message


def use_tool(name, args):
    if not isinstance(args, dict):
        return "格式不对"
    if name != "get_weather":
        return f"没有 {name} 这个工具"
    if args.get("day") not in list(WEATHER):
        return "没有这天的天气，只有周六和周日"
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
    print("问了 5 次还没有答案，先停。")
