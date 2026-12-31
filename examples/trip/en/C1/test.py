"""Tests without a model (local version): python test.py"""

import contextlib
import io

from demo import QUESTION, SCRIPTS, FakeModel, says, wants
from starter import MAX_STEPS, ask, use_tool


def run(question, script):
    """Run once. Returns (answer, text on screen, fake model)."""
    model, screen = FakeModel(script), io.StringIO()
    with contextlib.redirect_stdout(screen):
        answer = ask(question, model)
    return answer, screen.getvalue(), model


def test_two_days_are_looked_up_and_then_it_stops():
    answer, screen, model = run(*SCRIPTS["1"])
    assert "Sunday" in answer
    assert screen.count("result:") == 2
    assert len(model.asked) == 2


def test_each_result_goes_back_with_its_own_request_number():
    _, _, model = run(*SCRIPTS["1"])
    results = [m for m in model.asked[-1] if m["role"] == "tool"]
    assert [m["tool_call_id"] for m in results] == ["call_0", "call_1"]
    assert "80" in results[0]["content"] and "10" in results[1]["content"]


def test_unknown_day_is_blocked_and_the_reason_goes_back():
    answer, screen, model = run(*SCRIPTS["2"])
    assert "blocked:" in screen and "result:" not in screen
    assert "only Saturday and Sunday" in model.asked[-1][-1]["content"]
    assert answer


def test_it_stops_when_the_model_never_answers():
    answer, screen, model = run(*SCRIPTS["3"])
    assert answer is None
    assert len(model.asked) == MAX_STEPS
    assert "still no answer" in screen


def test_only_listed_tools_and_fields_are_accepted():
    for name, args in [
        ("send_email", {"to": "Lily"}),
        ("get_weather", None),
        ("get_weather", {}),
        ("get_weather", {"day": "Saturday", "city": "Taipei"}),
        ("get_weather", {"day": ["Saturday"]}),
    ]:
        assert use_tool(name, args)[1], (name, args)
    assert not use_tool("get_weather", {"day": "Sunday"})[1]


def test_broken_request_text_does_not_crash():
    broken = wants("Saturday")
    broken.tool_calls[0].function.arguments = "{broken text"
    answer, screen, _ = run(QUESTION, [broken, says("Please say that again.")])
    assert "blocked:" in screen and answer == "Please say that again."


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
    print("all pass")
