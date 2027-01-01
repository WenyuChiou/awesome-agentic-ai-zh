"""Checks without a model: python test.py"""

import contextlib
import io
import json
import tempfile
from pathlib import Path

import record
import send_once
import starter
import web
from demo import SAID, pages, said
from starter import CASES, compare, exam, grade


@contextlib.contextmanager
def empty_folder():
    """Each test uses temporary files, so yours stay untouched."""
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        send_once.OUTBOX, send_once.PROGRESS = folder / "outbox.txt", folder / "progress.json"
        record.FILE = folder / "record.jsonl"
        yield folder


def failed(number):
    known = [case for case in CASES if case["question"] in SAID]
    return [question for question, wrong in exam(answer=said(number), search=pages, cases=known).items() if wrong]


def test_the_same_score_can_hide_a_different_mistake():
    assert failed(0) == ["Does Starlight Hall have guided tours on Sunday?"]
    assert "Can I bring my dog to Starlight Hall?" in failed(1)
    assert failed(2) == []
    assert set(SAID) <= {case["question"] for case in CASES}


def test_a_lucky_guess_without_the_right_page_does_not_pass():
    case = {**CASES[0], "must say": ["9 am"]}
    assert grade(case, [], "9 am") == "wrong notice"
    assert grade(case, pages(case["question"]), "10 am") == "wrong answer"
    assert grade(case, pages(case["question"]), "9am") == "", "A missing space is not a mistake"


def test_every_question_points_to_a_real_notice():
    titles = {starter.source(chunk) for chunk in starter.search.__globals__["CHUNKS"]}
    assert all(case["found in"] in titles | {""} and case["must say"] for case in CASES)


def test_it_says_which_question_got_worse():
    with empty_folder() as folder:
        screen = io.StringIO()
        with contextlib.redirect_stdout(screen):
            compare({"Tours": "wrong answer", "Lost property": ""}, folder / "last.json")
            assert "Since last time" not in screen.getvalue()
            compare({"Tours": "", "Lost property": "wrong answer"}, folder / "last.json")
        assert "better: Tours" in screen.getvalue() and "worse: Lost property" in screen.getvalue()


def test_a_failed_step_is_recorded_too():
    with empty_folder():
        assert record.record("one", "Add one", lambda number: number + 1, 1) == 2
        try:
            record.record("one", "Check weather", lambda: 1 / 0)
        except ZeroDivisionError:
            pass
        else:
            raise AssertionError("You should see the error, it must not be hidden")
        first, second = map(json.loads, record.FILE.read_text(encoding="utf-8").splitlines())
        assert first["result"] == 2 and first["seconds"] >= 0
        assert "ZeroDivisionError" in second["error"] and second["step"] == "Check weather"
        record.show()


def test_everyone_gets_one_message_even_after_a_crash():
    for crash_at in send_once.FRIENDS:
        with empty_folder():
            try:
                send_once.send_all(crash_at=crash_at)
            except SystemExit:
                pass
            else:
                raise AssertionError("It should stop halfway")
            send_once.send_all()
            send_once.send_all()
            sent = send_once.OUTBOX.read_text(encoding="utf-8").splitlines()
            assert [line.split(" | ")[1] for line in sent] == send_once.FRIENDS


def test_a_new_trip_is_sent_again():
    with empty_folder():
        send_once.send_all("stars")
        send_once.send_all("exhibition")
        assert len(send_once.OUTBOX.read_text(encoding="utf-8").splitlines()) == 6


def test_a_longer_trip_name_does_not_hide_a_shorter_one():
    with empty_folder() as folder:
        send_once.send_all("see stars")
        send_once.send_all("stars")
        assert len(send_once.OUTBOX.read_text(encoding="utf-8").splitlines()) == 6
        assert not (folder / "progress.tmp").exists(), "No half-written file is left behind"


def test_the_chat_page_answers_from_the_notices_and_shows_where():
    seen = []

    def reply(rules, found, question):
        seen.append((rules, found, question))
        return "From 9 am to 5 pm."

    text = web.chat(CASES[0]["question"], [], answer=reply, search=pages)
    assert text.startswith("From 9 am to 5 pm.") and CASES[0]["found in"] in text
    assert seen == [(starter.RULES, pages(CASES[0]["question"]), CASES[0]["question"])]


def test_the_paid_model_never_gets_a_public_link():
    assert web.pick_answer(["web.py", "share"]) is starter.answer
    try:
        web.pick_answer(["web.py", "cloud", "share"])
    except SystemExit:
        return
    raise AssertionError("a paid model must not be opened to other people")


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            with contextlib.redirect_stdout(io.StringIO()):
                test()
    print("all pass")
