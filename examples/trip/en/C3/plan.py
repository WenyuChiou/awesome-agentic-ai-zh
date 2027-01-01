"""
List the steps, follow them, then ask you before sending

Run it:
    ollama pull qwen2.5:3b
    ollama pull qwen3-embedding:0.6b
    python plan.py

Your my_plan.py looks like this after exercise 2. Compare when you are stuck.
"""

import os
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "C2"))  # looking things up reuses search.py from C2
from search import connect, search, source

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = os.environ.get("MODEL", "qwen2.5:3b")
QUESTION = "I want to go stargazing at Starlight Hall. Saturday or Sunday?"
OUTBOX = Path(__file__).parent / "outbox.txt"
RAIN = {"Saturday": 80, "Sunday": 10}  # made-up chance of rain
STEPS = ("Look up: ", "Check weather: ")  # the only two kinds of step it knows
PLANNER = """You write the plan. Do not answer yet. One step per line, and only these two kinds of step:
Look up: a short question about one hall
Check weather: Saturday or Sunday

For example, the plan for "Is Saturday or Sunday better for photos at Moonriver Hall?" is:
Look up: When can I take photos at Moonriver Hall?
Check weather: Saturday
Check weather: Sunday"""
WRITER = "Write a message inviting a friend, three sentences at most. Pick the better day from what was found. Say which day, where, and why that day. Only write what is in the findings."


def ask(rules, text):
    """Ask the model once: rules first, then this time's text."""
    reply = connect().chat.completions.create(
        model=MODEL, temperature=0,
        messages=[{"role": "system", "content": rules}, {"role": "user", "content": text}],
    )
    return reply.choices[0].message.content


def make_plan(question, ask=ask):
    """Ask the model for the steps. Drops lines it does not know and keeps 5 at most."""
    lines = [line.strip() for line in ask(PLANNER, question).splitlines()]
    return [line for line in lines if line.startswith(STEPS)][:5]


def do(step, search=search):
    """Do one step. The program does it, without asking the model."""
    kind, what = step.split(": ", 1)
    if kind == "Look up":
        return search(what, top=1)[0]
    if what not in RAIN:
        return f"{what}: no weather for this day"
    return f"{what}: rain is {'likely' if RAIN[what] >= 50 else 'unlikely'}, {RAIN[what]}% chance"


def write(question, notes, ask=ask):
    """Once every step is done, ask the model to write the message."""
    return ask(WRITER, f"Question: {question}\n\nWhat was found:\n" + "\n".join(notes)).strip()


def send(draft):
    """Nothing is really sent here. Saving to outbox.txt counts as sending."""
    with OUTBOX.open("a", encoding="utf-8") as file:
        file.write(draft + "\n---\n")


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or QUESTION
    print("You asked:", question)
    plan = make_plan(question)
    for step in plan:
        print("Plan:", step)
    notes = []
    for step in plan:
        notes.append(do(step))
        print("Found:", source(notes[-1]))
    draft = write(question, notes)
    print("Draft:", draft)
    if input("Send it? (y/n) ").strip().lower() == "y":
        send(draft)
        print("Sent, saved in outbox.txt")
    else:
        print("OK, not sent")
