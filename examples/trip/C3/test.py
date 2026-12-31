"""不用模型的檢查：python test.py"""

import sqlite3
import tempfile
from contextlib import contextmanager
from pathlib import Path

from langgraph.checkpoint.sqlite import SqliteSaver

import plan
from demo import DRAFT, PLANS, STARS, script
from loop import MUST, check, write_until_ok
from plan import do, make_plan
from starter import build, run


def find(what, top):
    return [STARS]


@contextmanager
def trip(ask):
    """每題都用自己的進度檔和 outbox.txt，不會動到你的。"""
    with tempfile.TemporaryDirectory() as folder:
        plan.OUTBOX = Path(folder) / "outbox.txt"
        db = sqlite3.connect(Path(folder) / "progress.db", check_same_thread=False)
        try:
            yield build(SqliteSaver(db), ask, find), Path(folder)
        finally:
            db.close()


def sent():
    return plan.OUTBOX.read_text(encoding="utf-8").count("---") if plan.OUTBOX.exists() else 0


def test_steps_the_program_does_not_know_are_dropped():
    assert make_plan("問題", lambda *_: PLANS["2"]) == PLANS["1"].splitlines()
    assert make_plan("問題", lambda *_: "我不會列計畫") == []
    assert len(make_plan("問題", lambda *_: "查天氣：週六\n" * 9)) == 5


def test_weather_says_whether_it_will_rain():
    assert "很可能下雨" in do("查天氣：週六")
    assert "不太會下雨" in do("查天氣：週日")
    assert "查不到" in do("查天氣：週五")


def test_every_step_is_done_and_nothing_is_sent_before_you_answer():
    with trip(script()) as (app, _):
        state = run(app)
        assert len(state["notes"]) == len(state["plan"]) == 3
        assert state["draft"] == DRAFT and not state["sent"] and sent() == 0


def test_yes_sends_once_and_no_sends_nothing():
    for reply, times in (("y", 1), ("n", 0)):
        with trip(script()) as (app, _):
            run(app)
            assert run(app, reply=reply)["sent"] is (reply == "y")
            assert sent() == times
            assert run(app, reply=reply) is None, "已經回答過，不能再送一次"
            assert sent() == times


def test_the_draft_is_still_there_after_closing_the_program():
    with trip(script()) as (app, folder):
        run(app)
        again = sqlite3.connect(folder / "progress.db", check_same_thread=False)

        def no_model(*_):
            raise AssertionError("接著做的時候，不應該再問模型")

        assert run(build(SqliteSaver(again), no_model, find), reply="y")["draft"] == DRAFT
        again.close()
        assert sent() == 1


def test_an_empty_plan_writes_no_draft():
    with trip(lambda *_: "我不會列計畫") as (app, _):
        assert run(app)["draft"] == "", "沒有資料，就不要寫草稿"
        assert run(app, reply="y") is None and sent() == 0


def test_a_new_question_does_not_replace_the_waiting_draft():
    with trip(script()) as (app, _):
        run(app)
        assert run(app, "月河館在哪裡？") is None, "先回答完，才能問下一題"
        assert run(app, reply="y")["draft"] == DRAFT and sent() == 1


def test_loop_stops_when_it_passes_or_after_three_tries():
    saturday = "週六去星光館吧，7 點開始，週日比較不會下雨。"
    assert check(saturday) == [MUST[0]], "日子和時間要連在一起看"
    asked = []

    def fixes_it(rules, text):
        asked.append(text)
        return DRAFT if len(asked) == 2 else saturday

    assert write_until_ok(["資料"], fixes_it) == (DRAFT, True)
    assert len(asked) == 2 and MUST[0] in asked[1], "第二次要告訴模型少了什麼"
    asked.clear()
    assert write_until_ok(["資料"], lambda *_: asked.append(1) or saturday) == (saturday, False)
    assert len(asked) == 3


if __name__ == "__main__":
    import contextlib
    import io

    for name, test in list(globals().items()):
        if name.startswith("test_"):
            with contextlib.redirect_stdout(io.StringIO()):
                test()
    print("all pass")
