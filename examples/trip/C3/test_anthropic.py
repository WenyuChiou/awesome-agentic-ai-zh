"""不用金鑰的檢查：python test_anthropic.py"""

from types import SimpleNamespace as Obj

from plan import PLANNER, make_plan
from starter_anthropic import MODEL, make_ask


def fake(reason, *blocks):
    """假裝是 Anthropic，記下收到的內容。"""
    seen = {}

    def create(**request):
        seen.update(request)
        return Obj(stop_reason=reason, content=list(blocks))

    return Obj(messages=Obj(create=create)), seen


def test_plan_comes_from_the_text_and_skips_thinking():
    client, seen = fake("end_turn", Obj(type="thinking", thinking=""), Obj(type="text", text="查天氣：週日"))
    assert make_plan("週日好嗎？", make_ask(client)) == ["查天氣：週日"]
    assert seen["model"] == MODEL and seen["system"] == PLANNER
    assert seen["messages"] == [{"role": "user", "content": "週日好嗎？"}]
    assert not {"temperature", "top_p", "top_k"} & set(seen), "Haiku 5.5 不收這些設定"


def test_an_unfinished_reply_stops_instead_of_becoming_a_draft():
    for reason in ("max_tokens", "refusal"):
        client, _ = fake(reason, Obj(type="text", text="寫到一半"))
        try:
            make_ask(client)("規則", "內容")
        except RuntimeError as problem:
            assert reason in str(problem)
        else:
            raise AssertionError("沒有正常答完，要停下來")


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            test()
    print("all pass")
