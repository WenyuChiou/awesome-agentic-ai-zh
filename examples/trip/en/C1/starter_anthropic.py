"""
C1 weekend trip assistant: cloud version (Anthropic)

Run it: set ANTHROPIC_API_KEY, then python starter_anthropic.py
Cost: about 2 model calls per run, set aside $0.01.

The tools, descriptions and checks come straight from starter.py. Only the way it asks the model is different.
"""

import os
import sys

from starter import MAX_STEPS, QUESTION, RULES, TOOLS, use_tool

MODEL = os.environ.get("MODEL", "claude-haiku-5-5")


def ask(question, client):
    messages = [{"role": "user", "content": question}]
    tools = [
        {"name": name, "description": tool["description"], "input_schema": tool["schema"]}
        for name, tool in TOOLS.items()
    ]
    for step in range(1, MAX_STEPS + 1):
        reply = client.messages.create(
            model=MODEL, max_tokens=2000, system=RULES, messages=messages, tools=tools,
        )
        if reply.stop_reason == "end_turn":
            answer = "".join(block.text for block in reply.content if block.type == "text")
            print(f"Round {step}  answer: {answer}")
            return answer
        if reply.stop_reason != "tool_use":  # refused, or cut off halfway
            print(f"Stop: the model did not finish its answer ({reply.stop_reason}).")
            return None
        messages.append({"role": "assistant", "content": reply.content})  # put the whole reply back, unchanged
        results = []
        for block in reply.content:
            if block.type != "tool_use":
                continue
            result, blocked = use_tool(block.name, block.input)
            print(f"Round {step}  request: {block.name} {block.input}")
            print(f"         {'blocked' if blocked else 'result'}: {result}")
            results.append({
                "type": "tool_result", "tool_use_id": block.id, "content": result, "is_error": blocked,
            })
        messages.append({"role": "user", "content": results})
    print(f"Stop: asked {MAX_STEPS} times and still no answer.")
    return None


if __name__ == "__main__":
    import anthropic

    question = " ".join(sys.argv[1:]) or QUESTION
    print(f"You asked: {question}")
    answer = ask(question, anthropic.Anthropic())

    # === Self-check ===
    assert answer, "No answer yet. See which round it stopped at, and why"
    assert use_tool("get_weather", {"day": "Friday"})[1], "There is no data for Friday, so it should be blocked"
