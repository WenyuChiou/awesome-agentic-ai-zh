"""不用金鑰的測試（雲端版）：python test_anthropic.py"""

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
    answer, screen, model = run([wants("週六", "週日"), says("週日。")])
    assert answer == "週日。" and screen.count("結果：") == 2
    results = model.asked[-1][-1]["content"]
    assert [r["tool_use_id"] for r in results] == ["toolu_0", "toolu_1"]
    assert not any(r["is_error"] for r in results)


def test_the_whole_reply_goes_back_including_thinking():
    first = wants("週六", "週日")
    _, _, model = run([first, says("週日。")])
    assert model.asked[-1][1] == {"role": "assistant", "content": first.content}


def test_blocked_requests_are_marked_as_errors():
    _, screen, model = run([wants("週五"), says("沒有週五的天氣。")])
    assert "擋下：" in screen
    assert model.asked[-1][-1]["content"][0]["is_error"] is True


def test_it_stops_when_the_model_never_answers():
    answer, _, model = run([wants("週六")] * 99)
    assert answer is None and len(model.asked) == MAX_STEPS


def test_unfinished_replies_are_not_answers():
    for reason in ("max_tokens", "refusal"):
        answer, screen, _ = run([says("週日比", stop_reason=reason)])
        assert answer is None and reason in screen


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
    print("all pass")
