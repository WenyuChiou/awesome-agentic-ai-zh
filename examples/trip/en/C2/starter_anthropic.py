"""
C2 weekend trip assistant: cloud version (Anthropic)

Run it: set ANTHROPIC_API_KEY, then python starter_anthropic.py
Cost: 1 or 2 model calls per run, set aside $0.01.

Looking up the notices still uses Ollama on your computer, for free. The notices found and your preferences are sent to Anthropic.
The tools, checks and what the model sees come straight from starter.py. Only the way it asks the model is different.
"""

import os
import sys

from search import search
from starter import MAX_STEPS, QUESTION, TOOLS, prepare, use_tool

MODEL = os.environ.get("MODEL", "claude-haiku-5-5")


def ask(question, client, find=search):
    system = prepare(question, find)
    messages = [{"role": "user", "content": question}]
    tools = [
        {"name": name, "description": tool["description"], "input_schema": tool["schema"]}
        for name, tool in TOOLS.items()
    ]
    for step in range(1, MAX_STEPS + 1):
        reply = client.messages.create(
            model=MODEL, max_tokens=2000, system=system, messages=messages, tools=tools,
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
            print(f"Round {step}  request: {block.name} {block.input}")
            result, blocked = use_tool(block.name, block.input)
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
    assert use_tool("send_email", {})[1], "A tool that is not on the list should be blocked"
