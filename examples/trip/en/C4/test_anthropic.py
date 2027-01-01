"""Checks without a key: python test_anthropic.py"""

import contextlib
import io
from types import SimpleNamespace as Obj

from demo import SAID, pages
from starter import CASES, exam
from starter_anthropic import MODEL, make_answer


def fake(reason, text):
    """Stands in for Anthropic and keeps everything it was sent."""
    asked = []

    def create(**request):
        asked.append(request)
        return Obj(stop_reason=reason, content=[Obj(type="thinking", thinking=""), Obj(type="text", text=text)])

    return Obj(messages=Obj(create=create)), asked


def test_every_question_is_asked_with_its_notice():
    client, asked = fake("end_turn", "The notices do not mention it.")
    known = [case for case in CASES if case["question"] in SAID]  # not the ones you added
    results = exam(answer=make_answer(client), search=pages, cases=known)
    assert len(asked) == len(known) and list(results.values()).count("") == 2
    assert asked[0]["model"] == MODEL and "9 am" in asked[0]["system"]
    assert asked[0]["messages"] == [{"role": "user", "content": CASES[0]["question"]}]
    assert not {"temperature", "top_p", "top_k"} & set(asked[0]), "Haiku 5.5 does not accept these settings"


def test_an_unfinished_reply_never_passes():
    client, _ = fake("max_tokens", "9 am")
    assert exam(answer=make_answer(client), search=pages, cases=CASES[:1]) == {CASES[0]["question"]: "wrong answer"}


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            with contextlib.redirect_stdout(io.StringIO()):
                test()
    print("all pass")
