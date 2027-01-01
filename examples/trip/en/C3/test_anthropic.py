"""Checks without a key: python test_anthropic.py"""

from types import SimpleNamespace as Obj

from plan import PLANNER, make_plan
from starter_anthropic import MODEL, make_ask


def fake(reason, *blocks):
    """Stands in for Anthropic and keeps what it was sent."""
    seen = {}

    def create(**request):
        seen.update(request)
        return Obj(stop_reason=reason, content=list(blocks))

    return Obj(messages=Obj(create=create)), seen


def test_plan_comes_from_the_text_and_skips_thinking():
    client, seen = fake("end_turn", Obj(type="thinking", thinking=""), Obj(type="text", text="Check weather: Sunday"))
    assert make_plan("Is Sunday good?", make_ask(client)) == ["Check weather: Sunday"]
    assert seen["model"] == MODEL and seen["system"] == PLANNER
    assert seen["messages"] == [{"role": "user", "content": "Is Sunday good?"}]
    assert not {"temperature", "top_p", "top_k"} & set(seen), "Haiku 5.5 does not accept these settings"


def test_an_unfinished_reply_stops_instead_of_becoming_a_draft():
    for reason in ("max_tokens", "refusal"):
        client, _ = fake(reason, Obj(type="text", text="Halfway"))
        try:
            make_ask(client)("rules", "text")
        except RuntimeError as problem:
            assert reason in str(problem)
        else:
            raise AssertionError("It must stop when the answer was not finished")


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            test()
    print("all pass")
