"""
C3 weekend trip assistant: cloud version (Anthropic)

Run it: set ANTHROPIC_API_KEY, then python starter_anthropic.py
Cost: 2 model calls per run, set aside $0.01.

Looking up the notices still uses Ollama on your computer, for free. Your question and the notices found are sent to Anthropic.
The plan, the graph and the stop come straight from starter.py. Only the way it asks the model is different.
"""

import os

from starter import main

MODEL = os.environ.get("MODEL", "claude-haiku-5-5")


def make_ask(client):
    def ask(rules, text):
        reply = client.messages.create(
            model=MODEL, max_tokens=2000, system=rules,
            messages=[{"role": "user", "content": text}],
        )
        if reply.stop_reason != "end_turn":  # refused, or cut off halfway
            raise RuntimeError(f"The model did not finish its answer ({reply.stop_reason}), so it stops here.")
        return "".join(block.text for block in reply.content if block.type == "text")

    return ask


if __name__ == "__main__":
    import anthropic

    main(make_ask(anthropic.Anthropic()))  # The self-check is at the end of main() in starter.py. Both versions use it
