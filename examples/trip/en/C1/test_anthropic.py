"""Tests without a key (cloud version): python test_anthropic.py"""

import contextlib
import io
from types import SimpleNamespace as Obj

from starter import MAX_STEPS, QUESTION
from starter_anthropic import ask


def wants(*days):
    blocks = [Obj(type="thinking", thinking="", signature="sig")]
    blocks += [Obj(type="tool_use", id=f"toolu_{i}", name="get_weather", input={"day": d}) for i, d in enumerate(days)]
    return Obj(stop_reason="tool_use", content=blocks)


def says(text, stop_reason="end_turn"):
    return Obj(stop_reason=stop_reason, content=[Obj(type="thinking", thinking="", signature="sig"), Obj(type="text", text=text)])


class FakeModel:
    def __init__(self, script):
        self.lines, self.asked, self.messages = iter(script), [], self

    def create(self, messages, **_):
        self.asked.append(list(messages))
        return next(self.lines)


def run(script):
    model, screen = FakeModel(script), io.StringIO()
    with contextlib.redirect_stdout(screen):
        answer = ask(QUESTION, model)
    return answer, screen.getvalue(), model


def test_two_days_are_looked_up_and_then_it_stops():
    answer, screen, model = run([wants("Saturday", "Sunday"), says("Sunday.")])
    assert answer == "Sunday." and screen.count("result:") == 2
    results = model.asked[-1][-1]["content"]
    assert [r["tool_use_id"] for r in results] == ["toolu_0", "toolu_1"]
    assert not any(r["is_error"] for r in results)


def test_the_whole_reply_goes_back_including_thinking():
    first = wants("Saturday", "Sunday")
    _, _, model = run([first, says("Sunday.")])
    assert model.asked[-1][1] == {"role": "assistant", "content": first.content}


def test_blocked_requests_are_marked_as_errors():
    _, screen, model = run([wants("Friday"), says("There is no weather for Friday.")])
    assert "blocked:" in screen
    assert model.asked[-1][-1]["content"][0]["is_error"] is True


def test_it_stops_when_the_model_never_answers():
    answer, _, model = run([wants("Saturday")] * 99)
    assert answer is None and len(model.asked) == MAX_STEPS


def test_unfinished_replies_are_not_answers():
    for reason in ("max_tokens", "refusal"):
        answer, screen, _ = run([says("Sunday is", stop_reason=reason)])
        assert answer is None and reason in screen


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
    print("all pass")
