"""
C2 weekend trip assistant: reads the notices and remembers your preferences (local version, Ollama)

Run it:
    ollama pull qwen2.5:3b
    ollama pull qwen3-embedding:0.6b
    python starter.py
    python starter.py "Please remember, I always take the metro."

No Ollama yet? Run python demo.py first. It shows every step without a model.
The notices are found first every time (search.py). Weather and preferences use tools, as in C1.
"""

import json
import os
import sys

import memory
from search import RULES, search, source

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = os.environ.get("MODEL", "qwen2.5:3b")
MAX_STEPS = 5  # ask the model at most this many times, then stop
QUESTION = "What time does Starlight Hall open on Sunday?"
TOOL_RULES = "Use the tool for weather. When the user mentions a habit or preference of their own, save it with the tool first."

# === 1. Tools: the weather one from C1, plus one that saves a preference ===

WEATHER = {  # made-up Taipei weather
    "Saturday": {"temperature": 26, "rain_chance": 80},
    "Sunday": {"temperature": 29, "rain_chance": 10},
}


def get_weather(day):
    if day not in WEATHER:
        raise ValueError(f"No weather for {day}, only {' and '.join(WEATHER)}")
    return {"day": day, **WEATHER[day]}


def one_text(name, description):
    """Writes the description of a tool that takes one text field."""
    return {
        "type": "object",
        "properties": {name: {"type": "string", "description": description}},
        "required": [name],
        "additionalProperties": False,
    }


TOOLS = {
    "get_weather": {
        "run": get_weather,
        "description": "Get the temperature and rain chance in Taipei for one day",
        "schema": one_text("day", "The day to check, for example Saturday"),
    },
    "remember": {
        "run": memory.remember,
        "description": "Save a habit or preference the user mentions, so it is remembered next time",
        "schema": one_text("note", "The habit or preference, for example: no spicy food"),
    },
}


def use_tool(name, args):
    """Returns (result text, blocked or not). Checks first, then acts, as in C1."""
    if name not in TOOLS:
        return f"There is no tool called {name}", True
    fields = TOOLS[name]["schema"]["required"]
    if not isinstance(args, dict) or set(args) != set(fields) or not all(isinstance(v, str) for v in args.values()):
        return f"Fill in {', '.join(fields)} as text", True
    try:
        return json.dumps(TOOLS[name]["run"](**args), ensure_ascii=False), False
    except ValueError as problem:
        return str(problem), True


# === 2. What the model gets to see: the rules, the notices found, your preferences ===

def prepare(question, find=search):
    found, notes = find(question), memory.load()
    for chunk in found:
        print(f"Found in: {source(chunk)}")
    text = "\n\n".join([RULES, *found, TOOL_RULES])
    if notes:
        print(f"Remembers: {', '.join(notes)}")
        text += f"\n\nThe user's preferences: {', '.join(notes)}. Answer to fit them and leave the rest out."
    return text


# === 3. The loop: same as C1 ===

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
            print(f"Round {step}  answer: {reply.content}")
            return reply.content
        messages.append(reply.model_dump(exclude_none=True))
        for call in reply.tool_calls:
            try:
                args = json.loads(call.function.arguments)
            except json.JSONDecodeError:
                args = None
            print(f"Round {step}  request: {call.function.name} {call.function.arguments}")
            result, blocked = use_tool(call.function.name, args)
            print(f"         {'blocked' if blocked else 'result'}: {result}")
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    print(f"Stop: asked {MAX_STEPS} times and still no answer.")
    return None


if __name__ == "__main__":
    from search import connect

    question = " ".join(sys.argv[1:]) or QUESTION
    print(f"You asked: {question}")
    answer = ask(question, connect())

    # === Self-check ===
    assert answer, "No answer yet. Run it again, or see which round it stopped at"
    if question == QUESTION:
        assert "Opening hours" in source(search(QUESTION)[0]), "When you ask about opening time, the first piece should be the opening hours"
    assert use_tool("send_email", {})[1], "A tool that is not on the list should be blocked"
