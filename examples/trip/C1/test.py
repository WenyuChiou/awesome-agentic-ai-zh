"""不用模型的測試（本機版）：python test.py"""

import contextlib
import io

from demo import QUESTION, SCRIPTS, FakeModel, says, wants
from starter import MAX_STEPS, ask, use_tool


def run(question, script):
    """跑一次，回傳（回答, 畫面上印的字, 假模型）。"""
    model, screen = FakeModel(script), io.StringIO()
    with contextlib.redirect_stdout(screen):
        answer = ask(question, model)
    return answer, screen.getvalue(), model


def test_two_days_are_looked_up_and_then_it_stops():
    answer, screen, model = run(*SCRIPTS["1"])
    assert "週日" in answer
    assert screen.count("結果：") == 2
    assert len(model.asked) == 2


def test_each_result_goes_back_with_its_own_request_number():
    _, _, model = run(*SCRIPTS["1"])
    results = [m for m in model.asked[-1] if m["role"] == "tool"]
    assert [m["tool_call_id"] for m in results] == ["call_0", "call_1"]
    assert "80" in results[0]["content"] and "10" in results[1]["content"]


def test_unknown_day_is_blocked_and_the_reason_goes_back():
    answer, screen, model = run(*SCRIPTS["2"])
    assert "擋下：" in screen and "結果：" not in screen
    assert "只有週六和週日" in model.asked[-1][-1]["content"]
    assert answer


def test_it_stops_when_the_model_never_answers():
    answer, screen, model = run(*SCRIPTS["3"])
    assert answer is None
    assert len(model.asked) == MAX_STEPS
    assert "先停下來" in screen


def test_only_listed_tools_and_fields_are_accepted():
    for name, args in [
        ("send_email", {"to": "小雨"}),
        ("get_weather", None),
        ("get_weather", {}),
        ("get_weather", {"day": "週六", "city": "台北"}),
        ("get_weather", {"day": ["週六"]}),
    ]:
        assert use_tool(name, args)[1], (name, args)
    assert not use_tool("get_weather", {"day": "週日"})[1]


def test_broken_request_text_does_not_crash():
    broken = wants("週六")
    broken.tool_calls[0].function.arguments = "{壞掉的內容"
    answer, screen, _ = run(QUESTION, [broken, says("請再說一次。")])
    assert "擋下：" in screen and answer == "請再說一次。"


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
    print("all pass")
