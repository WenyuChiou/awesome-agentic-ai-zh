"""不用金鑰的測試（雲端版）：python test_anthropic.py"""

import contextlib
import io
from types import SimpleNamespace as Obj

import memory
from demo import SCRIPTS
from starter import MAX_STEPS
from starter_anthropic import ask
from test import my_answer


def wants(name, **args):
    return Obj(stop_reason="tool_use", content=[
        Obj(type="thinking", thinking="", signature="sig"),
        Obj(type="tool_use", id="toolu_0", name=name, input=args),
    ])


def says(text, stop_reason="end_turn"):
    return Obj(stop_reason=stop_reason, content=[Obj(type="thinking", thinking="", signature="sig"), Obj(type="text", text=text)])


class FakeModel:
    def __init__(self, script):
        self.lines, self.asked, self.messages = iter(script), [], self

    def create(self, messages, system, **_):
        self.asked.append((system, list(messages)))
        return next(self.lines)


def run(script, pick="1"):
    question, find, _ = SCRIPTS[pick]
    model, screen = FakeModel(script), io.StringIO()
    with contextlib.redirect_stdout(screen):
        answer = ask(question, model, find)
    return answer, screen.getvalue(), model


def test_the_model_sees_only_the_pieces_we_found():
    with my_answer("n"):
        answer, screen, model = run([says("上午 9 點。")])
    system, _ = model.asked[0]
    assert "上午 9 點" in system and "置物櫃" not in system
    assert "翻到：" in screen and answer == "上午 9 點。"


def test_a_preference_is_saved_only_after_yes():
    for reply, saved in [("y", ["都搭捷運"]), ("n", [])]:
        with my_answer(reply):
            first = wants("remember", note="都搭捷運")
            _, _, model = run([first, says("好。")], pick="3")
            assert memory.load() == saved
            _, messages = model.asked[-1]
            assert messages[1] == {"role": "assistant", "content": first.content}  # 整份放回去
            assert messages[2]["content"][0]["is_error"] is False


def test_blocked_requests_are_marked_as_errors():
    with my_answer("n"):
        _, screen, model = run([wants("get_weather", day="週五"), says("沒有週五的天氣。")])
    assert "擋下：" in screen and model.asked[-1][1][-1]["content"][0]["is_error"] is True


def test_it_stops_when_there_is_no_proper_answer():
    with my_answer("n"):
        answer, _, model = run([wants("get_weather", day="週六")] * 99)
        assert answer is None and len(model.asked) == MAX_STEPS
        for reason in ("max_tokens", "refusal"):
            answer, screen, _ = run([says("上午", stop_reason=reason)])
            assert answer is None and reason in screen


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
    print("all pass")
