"""Checks without a model: python test.py"""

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
    """Each test uses its own progress file and outbox.txt, so yours stay untouched."""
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
    assert make_plan("question", lambda *_: PLANS["2"]) == PLANS["1"].splitlines()
    assert make_plan("question", lambda *_: "I cannot write plans") == []
    assert len(make_plan("question", lambda *_: "Check weather: Saturday\n" * 9)) == 5


def test_weather_says_whether_it_will_rain():
    assert "rain is likely" in do("Check weather: Saturday")
    assert "rain is unlikely" in do("Check weather: Sunday")
    assert "no weather" in do("Check weather: Friday")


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
            assert run(app, reply=reply) is None, "It was already answered, so it must not send again"
            assert sent() == times


def test_the_draft_is_still_there_after_closing_the_program():
    with trip(script()) as (app, folder):
        run(app)
        again = sqlite3.connect(folder / "progress.db", check_same_thread=False)

        def no_model(*_):
            raise AssertionError("Carrying on should not ask the model again")

        assert run(build(SqliteSaver(again), no_model, find), reply="y")["draft"] == DRAFT
        again.close()
        assert sent() == 1


def test_an_empty_plan_writes_no_draft():
    with trip(lambda *_: "I cannot write plans") as (app, _):
        assert run(app)["draft"] == "", "No facts, no draft"
        assert run(app, reply="y") is None and sent() == 0


def test_a_new_question_does_not_replace_the_waiting_draft():
    with trip(script()) as (app, _):
        run(app)
        assert run(app, "Where is Moonriver Hall?") is None, "Answer first, then ask the next question"
        assert run(app, reply="y")["draft"] == DRAFT and sent() == 1


def test_loop_stops_when_it_passes_or_after_three_tries():
    saturday = "Let's go to Starlight Hall on Saturday, it starts at 7 pm, and rain is less likely on Sunday."
    assert check(saturday) == [MUST[0]], "The day and the time have to be read together"
    asked = []

    def fixes_it(rules, text):
        asked.append(text)
        return DRAFT if len(asked) == 2 else saturday

    assert write_until_ok(["findings"], fixes_it) == (DRAFT, True)
    assert len(asked) == 2 and MUST[0] in asked[1], "The second try should tell the model what was missing"
    asked.clear()
    assert write_until_ok(["findings"], lambda *_: asked.append(1) or saturday) == (saturday, False)
    assert len(asked) == 3


if __name__ == "__main__":
    import contextlib
    import io

    for name, test in list(globals().items()):
        if name.startswith("test_"):
            with contextlib.redirect_stdout(io.StringIO()):
                test()
    print("all pass")
