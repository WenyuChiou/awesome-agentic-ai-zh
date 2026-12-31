"""What you have after exercises 2 and 3. Compare when you are stuck: python by_hand.py"""

import json

WEATHER = {
    "Saturday": {"temperature": 26, "rain_chance": 80},
    "Sunday": {"temperature": 29, "rain_chance": 10},
}


def get_weather(day):
    return {"day": day, **WEATHER[day]}


TOOLS = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get the temperature and rain chance in Taipei for one day",
        "parameters": {
            "type": "object",
            "properties": {
                "day": {"type": "string", "description": "The day to check, for example Saturday"},
            },
            "required": ["day"],
        },
    },
}]

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
messages = [
    {"role": "system", "content": "You are a trip assistant. Use only the weather you looked up. Answer briefly."},
    {"role": "user", "content": "Saturday or Sunday, which is better for a walk?"},
]


def ask_model():
    reply = client.chat.completions.create(model="qwen2.5:3b", messages=messages, tools=TOOLS, temperature=0)
    return reply.choices[0].message


def use_tool(name, args):
    if not isinstance(args, dict):
        return "Wrong format"
    if name != "get_weather":
        return f"There is no tool called {name}"
    if args.get("day") not in list(WEATHER):
        return "No weather for that day, only Saturday and Sunday"
    return get_weather(args["day"])


for step in range(5):
    reply = ask_model()
    if not reply.tool_calls:
        print("Answer:", reply.content)
        break
    messages.append(reply.model_dump(exclude_none=True))
    for call in reply.tool_calls:
        args = json.loads(call.function.arguments)
        result = use_tool(call.function.name, args)
        print("Found:", result)
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": json.dumps(result, ensure_ascii=False),
        })
else:
    print("Asked 5 times and still no answer, so it stops.")
