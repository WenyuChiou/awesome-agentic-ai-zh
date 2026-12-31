"""What you have after exercise 3: my_agent.py from C1, plus notices and preferences. Compare when you are stuck: python by_hand.py"""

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
    if name == "remember" and args.get("note"):
        return remember(str(args["note"]))
    if name != "get_weather":
        return f"There is no tool called {name}"
    if args.get("day") not in list(WEATHER):
        return "No weather for that day, only Saturday and Sunday"
    return get_weather(args["day"])


from search import prepare  # in your own file this is from my_search import prepare

messages = prepare(input("What do you want to ask? "))
messages[0]["content"] += "\n\nUse the tool for weather. When the user mentions a habit or preference of their own, save it with the tool first."


from pathlib import Path

MEMORY = Path("my_memory.json")
notes = json.loads(MEMORY.read_text(encoding="utf-8")) if MEMORY.exists() else []
if notes:
    print("Remembers:", notes)
    messages[0]["content"] += "\n\nThe user's preferences: " + ", ".join(notes) + ". Answer to fit them and leave the rest out."


def remember(note):
    if input(f'Remember "{note}"? (y/n) ').strip().lower() != "y":
        return "The user said no, so nothing was saved"
    notes.append(note)
    MEMORY.write_text(json.dumps(notes, ensure_ascii=False), encoding="utf-8")
    return "Saved"


TOOLS.append({
    "type": "function",
    "function": {
        "name": "remember",
        "description": "Save a habit or preference the user mentions, so it is remembered next time",
        "parameters": {
            "type": "object",
            "properties": {
                "note": {"type": "string", "description": "The habit or preference, for example: no spicy food"},
            },
            "required": ["note"],
        },
    },
})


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
