"""
Check its own draft and rewrite if it falls short, three tries at most

Run it: python loop.py

This is what you have after the exercise on the page shared by Tracks B and C. The plan is fixed, so it is easier to see what changed in the draft.
"""

from plan import QUESTION, ask, do, write

PLAN = ["Look up: When is stargazing at Starlight Hall?", "Check weather: Saturday", "Check weather: Sunday"]
MUST = ["Sunday at 7 pm", "Starlight Hall"]  # what the message has to say
MAX_TRIES = 3


def check(draft):
    """The program checks. It never asks the model "is this right?". Returns what is still missing."""
    text = draft.replace(" ", "").lower()
    return [words for words in MUST if words.replace(" ", "").lower() not in text]


def write_until_ok(notes, ask=ask):
    """Stops when it passes, or after three tries. Returns (draft, passed or not)."""
    extra = []
    for number in range(1, MAX_TRIES + 1):
        draft = write(QUESTION, notes + extra, ask)
        print(f"Try {number}: {draft}")
        missing = check(draft)
        if not missing:
            print("Passed, stop")
            return draft, True
        print("Missing:", ", ".join(missing))
        extra = [f"\nLast draft: {draft}\nIt does not say “{'” or “'.join(missing)}”. Rewrite the whole message with those exact words."]
    print("Out of tries, so it stops and shows you")
    return draft, False


if __name__ == "__main__":
    notes = [do(step) for step in PLAN]
    print("Found:\n" + "\n".join(notes))
    write_until_ok(notes)
