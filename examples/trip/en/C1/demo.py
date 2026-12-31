"""
See every step without a model

    python demo.py      it looks things up and answers
    python demo.py 2    it asks for a day that is not there
    python demo.py 3    it keeps asking and never answers

The model's replies are written in advance. The checks, the look-up and the stop all run for real in starter.py.
"""

import json
import sys
from types import SimpleNamespace as Obj

from starter import QUESTION, ask


def wants(*days):
    """The model says: please look up these days."""
    calls = [
        Obj(id=f"call_{i}", function=Obj(name="get_weather", arguments=json.dumps({"day": day}, ensure_ascii=False)))
        for i, day in enumerate(days)
    ]
    return Obj(content="", tool_calls=calls, model_dump=lambda **_: {"role": "assistant", "content": ""})


def says(text):
    """The model says: this is my answer."""
    return Obj(content=text, tool_calls=None)


SCRIPTS = {
    "1": (QUESTION, [wants("Saturday", "Sunday"), says("Sunday. The chance of rain is only 10%, and Saturday has 80%.")]),
    "2": ("Is Friday good for a walk?", [wants("Friday"), says("I can only check Saturday and Sunday. There is no weather for Friday.")]),
    "3": (QUESTION, [wants("Saturday")] * 99),
}


class FakeModel:
    """Reads its replies from a script. It stands in for the real model."""

    def __init__(self, script):
        self.lines = iter(script)
        self.asked = []  # every conversation it was sent, used by the tests
        self.chat = Obj(completions=self)

    def create(self, messages, **_):
        self.asked.append(list(messages))
        return Obj(choices=[Obj(message=next(self.lines))])


if __name__ == "__main__":
    pick = sys.argv[1] if len(sys.argv) > 1 else "1"
    if pick not in SCRIPTS:
        sys.exit("Pick 1, 2 or 3, for example python demo.py 2")
    question, script = SCRIPTS[pick]
    print("(No model this time. Its replies were written in advance.)")
    print(f"You asked: {question}")
    ask(question, FakeModel(script))
