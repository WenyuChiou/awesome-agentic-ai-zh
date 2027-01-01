"""
C1 weekend trip assistant: checks the weather, then stops (local version, Ollama)

Run it:
    ollama pull qwen2.5:3b
    python starter.py
    python starter.py "How warm is Taipei on Saturday?"

No Ollama yet? Run python demo.py first. It shows every step without a model.
The cloud version is starter_anthropic.py. Same tools, only the way it asks the model is different.
"""

import json
import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = os.environ.get("MODEL", "qwen2.5:3b")
MAX_STEPS = 5  # ask the model at most this many times, then stop
QUESTION = "Saturday or Sunday, which is better for a walk?"
RULES = "You are a trip assistant. Use only the weather you looked up. Answer briefly."

# === 1. The tool: a plain function that only reads data ===

WEATHER = {  # made-up Taipei weather, try other numbers
    "Saturday": {"temperature": 26, "rain_chance": 80},
    "Sunday": {"temperature": 29, "rain_chance": 10},
}


def get_weather(day):
    if day not in WEATHER:
        raise ValueError(f"No weather for {day}, only {' and '.join(WEATHER)}")
    return {"day": day, **WEATHER[day]}


# === 2. The tool description: what the model can use and what to fill in ===

TOOLS = {
    "get_weather": {
        "run": get_weather,
        "description": "Get the temperature and rain chance in Taipei for one day",
        "schema": {
            "type": "object",
            "properties": {"day": {"type": "string", "description": "The day to check, for example Saturday"}},
            "required": ["day"],
            "additionalProperties": False,
        },
    },
}


# === 3. Check first, then act ===

def use_tool(name, args):
    """Returns (result text, blocked or not). When blocked, the model gets a clear reason."""
    if name not in TOOLS:
        return f"There is no tool called {name}", True
    fields = TOOLS[name]["schema"]["required"]
    if not isinstance(args, dict) or set(args) != set(fields) or not all(isinstance(v, str) for v in args.values()):
        return f"Fill in {', '.join(fields)} as text", True
    try:
        return json.dumps(TOOLS[name]["run"](**args), ensure_ascii=False), False
    except ValueError as problem:
        return str(problem), True


# === 4. The loop: ask the model → use the tool → hand the result back, until it answers ===

def ask(question, client):
    messages = [{"role": "system", "content": RULES}, {"role": "user", "content": question}]
    tools = [
        {"type": "function", "function": {
            "name": name, "description": tool["description"], "parameters": tool["schema"]}}
        for name, tool in TOOLS.items()
    ]
    for step in range(1, MAX_STEPS + 1):
        reply = client.chat.completions.create(
            model=MODEL, messages=messages, tools=tools, temperature=0,  # 0: steadier answers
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
            result, blocked = use_tool(call.function.name, args)
            print(f"Round {step}  request: {call.function.name} {call.function.arguments}")
            print(f"         {'blocked' if blocked else 'result'}: {result}")
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    print(f"Stop: asked {MAX_STEPS} times and still no answer.")
    return None


if __name__ == "__main__":
    from openai import OpenAI

    question = " ".join(sys.argv[1:]) or QUESTION
    print(f"You asked: {question}")
    answer = ask(question, OpenAI(base_url="http://localhost:11434/v1", api_key="ollama"))

    # === Self-check ===
    assert answer, "No answer yet. Run it again, or see which round it stopped at"
    assert use_tool("get_weather", {"day": "Friday"})[1], "There is no data for Friday, so it should be blocked"
    assert use_tool("send_email", {})[1], "A tool that is not on the list should be blocked"
