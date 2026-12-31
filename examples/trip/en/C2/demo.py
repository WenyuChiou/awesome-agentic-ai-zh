"""
See every step without a model

    python demo.py      finds the notice and answers from it
    python demo.py 2    the notices do not mention the ticket price
    python demo.py 3    saves a preference, but asks you first

Which pieces it finds and what the model says are written in advance. The notices, the checks and the question to you are real.
The preference saved here goes to a temporary folder and is deleted at the end.
"""

import json
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace as Obj

import memory
from search import CHUNKS
from starter import QUESTION, ask


def pages(*titles):
    """Pretends it found these pieces."""
    return lambda question: [chunk for title in titles for chunk in CHUNKS if chunk.startswith(title)]


def wants(name, **args):
    """The model says: please use this tool."""
    call = Obj(id="call_0", function=Obj(name=name, arguments=json.dumps(args, ensure_ascii=False)))
    return Obj(content="", tool_calls=[call], model_dump=lambda **_: {"role": "assistant", "content": ""})


def says(text):
    """The model says: this is my answer."""
    return Obj(content=text, tool_calls=None)


def after_you_answer():
    """Did you say yes? It answers truthfully."""
    return says("OK, next time I will only give metro directions." if memory.load() else "OK, I will not save it.")


HOURS, STARS = "Starlight Hall visitor notice | Opening hours", "Starlight Hall visitor notice | Rooftop stargazing"
WAY, FOOD = "Starlight Hall visitor notice | Getting there", "Starlight Hall visitor notice | Food"
SCRIPTS = {
    "1": (QUESTION, pages(HOURS, STARS), [says("Starlight Hall is open from 9 am to 5 pm on Sunday.")]),
    "2": ("How much is a ticket to Starlight Hall?", pages(HOURS, FOOD), [says("The notices do not mention it.")]),
    "3": ("Please remember, I always take the metro.", pages(WAY), [wants("remember", note="Always takes the metro"), after_you_answer]),
}


class FakeModel:
    """Reads its replies from a script. It stands in for the real model."""

    def __init__(self, script):
        self.lines = iter(script)
        self.asked = []  # every conversation it was sent, used by the tests
        self.chat = Obj(completions=self)

    def create(self, messages, **_):
        self.asked.append(list(messages))
        line = next(self.lines)
        return Obj(choices=[Obj(message=line() if callable(line) else line)])


if __name__ == "__main__":
    pick = sys.argv[1] if len(sys.argv) > 1 else "1"
    if pick not in SCRIPTS:
        sys.exit("Pick 1, 2 or 3, for example python demo.py 2")
    question, find, script = SCRIPTS[pick]
    print("(No model this time. Its replies were written in advance.)")
    print(f"You asked: {question}")
    with tempfile.TemporaryDirectory() as folder:
        memory.FILE = Path(folder) / "demo.json"
        ask(question, FakeModel(script), find)
        if pick == "3":
            print(f"Saved so far: {memory.load()}")
