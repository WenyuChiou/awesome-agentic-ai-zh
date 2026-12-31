"""不用模型的测试（本地版）：python test.py"""

import contextlib
import io

from demo import QUESTION, SCRIPTS, FakeModel, says, wants
from starter import MAX_STEPS, ask, use_tool


def run(question, script):
    """跑一次，返回（回答, 画面上打印的字, 假模型）。"""
    model, screen = FakeModel(script), io.StringIO()
    with contextlib.redirect_stdout(screen):
        answer = ask(question, model)
    return answer, screen.getvalue(), model


def test_two_days_are_looked_up_and_then_it_stops():
    answer, screen, model = run(*SCRIPTS["1"])
    assert "周日" in answer
    assert screen.count("结果：") == 2
    assert len(model.asked) == 2


def test_each_result_goes_back_with_its_own_request_number():
    _, _, model = run(*SCRIPTS["1"])
    results = [m for m in model.asked[-1] if m["role"] == "tool"]
    assert [m["tool_call_id"] for m in results] == ["call_0", "call_1"]
    assert "80" in results[0]["content"] and "10" in results[1]["content"]


def test_unknown_day_is_blocked_and_the_reason_goes_back():
    answer, screen, model = run(*SCRIPTS["2"])
    assert "拦下：" in screen and "结果：" not in screen
    assert "只有周六和周日" in model.asked[-1][-1]["content"]
    assert answer


def test_it_stops_when_the_model_never_answers():
    answer, screen, model = run(*SCRIPTS["3"])
    assert answer is None
    assert len(model.asked) == MAX_STEPS
    assert "先停下来" in screen


def test_only_listed_tools_and_fields_are_accepted():
    for name, args in [
        ("send_email", {"to": "小雨"}),
        ("get_weather", None),
        ("get_weather", {}),
        ("get_weather", {"day": "周六", "city": "台北"}),
        ("get_weather", {"day": ["周六"]}),
    ]:
        assert use_tool(name, args)[1], (name, args)
    assert not use_tool("get_weather", {"day": "周日"})[1]


def test_broken_request_text_does_not_crash():
    broken = wants("周六")
    broken.tool_calls[0].function.arguments = "{坏掉的内容"
    answer, screen, _ = run(QUESTION, [broken, says("请再说一次。")])
    assert "拦下：" in screen and answer == "请再说一次。"


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
    print("all pass")
