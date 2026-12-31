"""不用金鑰的檢查：python test_anthropic.py"""

import contextlib
import io
from types import SimpleNamespace as Obj

from demo import SAID, pages
from starter import CASES, exam
from starter_anthropic import MODEL, make_answer


def fake(reason, text):
    """假裝是 Anthropic，記下每次收到的內容。"""
    asked = []

    def create(**request):
        asked.append(request)
        return Obj(stop_reason=reason, content=[Obj(type="thinking", thinking=""), Obj(type="text", text=text)])

    return Obj(messages=Obj(create=create)), asked


def test_every_question_is_asked_with_its_notice():
    client, asked = fake("end_turn", "公告沒寫")
    known = [case for case in CASES if case["問題"] in SAID]  # 你自己加的題目不算
    results = exam(answer=make_answer(client), search=pages, cases=known)
    assert len(asked) == len(known) and list(results.values()).count("") == 2
    assert asked[0]["model"] == MODEL and "上午 9 點" in asked[0]["system"]
    assert asked[0]["messages"] == [{"role": "user", "content": CASES[0]["問題"]}]
    assert not {"temperature", "top_p", "top_k"} & set(asked[0]), "Haiku 5.5 不收這些設定"


def test_an_unfinished_reply_never_passes():
    client, _ = fake("max_tokens", "上午 9 點")
    assert exam(answer=make_answer(client), search=pages, cases=CASES[:1]) == {CASES[0]["問題"]: "答錯"}


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            with contextlib.redirect_stdout(io.StringIO()):
                test()
    print("all pass")
