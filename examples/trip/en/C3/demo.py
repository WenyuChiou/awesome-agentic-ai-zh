"""
See every step without a model

    python demo.py      follows the plan and sends only when you agree
    python demo.py 2    the plan has an extra step, "Book tickets", which the program does not know and skips

The plan, the draft and the notice are written in advance. The graph, the weather check and the stop are real.
Progress and messages from this demo go to a temporary folder and are deleted at the end.
"""

import sqlite3
import sys
import tempfile
from pathlib import Path

from langgraph.checkpoint.sqlite import SqliteSaver

import plan
from starter import build, run

STARS = "Starlight Hall visitor notice | Rooftop stargazing\n\nStargazing is on the roof at 7 pm on Saturday and Sunday. Closed when it rains."
DRAFT = "Let's go stargazing at Starlight Hall on Sunday at 7 pm! Rain is unlikely that day, so the rooftop should be open."
PLANS = {
    "1": "Look up: When is stargazing at Starlight Hall?\nCheck weather: Saturday\nCheck weather: Sunday",
    "2": "Look up: When is stargazing at Starlight Hall?\nCheck weather: Saturday\nBook tickets: Sunday\nCheck weather: Sunday",
}


def script(pick="1"):
    """Reads its replies from a script. It stands in for the real model."""
    lines = iter([PLANS[pick], DRAFT])
    return lambda rules, text: next(lines)


if __name__ == "__main__":
    pick = sys.argv[1] if len(sys.argv) > 1 else "1"
    if pick not in PLANS:
        sys.exit("Pick 1 or 2, for example python demo.py 2")
    print("(No model this time. The plan and the draft were written in advance.)")
    print("The model listed:", ", ".join(PLANS[pick].splitlines()))
    with tempfile.TemporaryDirectory() as folder:
        plan.OUTBOX = Path(folder) / "outbox.txt"
        db = sqlite3.connect(":memory:", check_same_thread=False)
        app = build(SqliteSaver(db), script(pick), lambda what, top: [STARS])
        run(app)
        run(app, reply=input("(In this demo, just answer here. No file is kept.) Send it? (y/n) ").strip().lower())
        db.close()
        print("(End of the demo. Its outbox.txt is deleted too)")
