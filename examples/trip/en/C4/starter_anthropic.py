"""
C4 test your assistant: cloud version (Anthropic)

Run it: set ANTHROPIC_API_KEY, then python starter_anthropic.py
Cost: 6 questions, one call each, set aside $0.01.

Looking up the notices still uses Ollama on your computer, for free. The questions and the notices found are sent to Anthropic.
The questions and the grading are the same as in starter.py, so you can compare the two models directly.
"""

import os

from starter import main

MODEL = os.environ.get("MODEL", "claude-haiku-5-5")


def make_answer(client):
    def answer(rules, found, question):
        reply = client.messages.create(
            model=MODEL, max_tokens=2000, system="\n\n".join([rules, *found]),
            messages=[{"role": "user", "content": question}],
        )
        if reply.stop_reason != "end_turn":  # refused, or cut off halfway
            return f"(not finished: {reply.stop_reason})"
        return "".join(block.text for block in reply.content if block.type == "text").strip()

    return answer


if __name__ == "__main__":
    import anthropic

    main(make_answer(anthropic.Anthropic()))  # The self-check is at the end of main() in starter.py. Both versions use it
