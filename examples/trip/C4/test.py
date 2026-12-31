"""不用模型的檢查：python test.py"""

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
    """每題都用暫存的檔案，不會動到你的。"""
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        send_once.OUTBOX, send_once.PROGRESS = folder / "outbox.txt", folder / "progress.json"
        record.FILE = folder / "record.jsonl"
        yield folder


def failed(number):
    known = [case for case in CASES if case["問題"] in SAID]
    return [question for question, wrong in exam(answer=said(number), search=pages, cases=known).items() if wrong]


def test_the_same_score_can_hide_a_different_mistake():
    assert failed(0) == ["星光館週日有導覽嗎？"]
    assert "在星光館弄丟東西，去哪裡找？" in failed(1)
    assert failed(2) == []
    assert set(SAID) <= {case["問題"] for case in CASES}


def test_a_lucky_guess_without_the_right_page_does_not_pass():
    case = {**CASES[0], "要有": ["9 點"]}
    assert grade(case, [], "上午 9 點") == "翻錯段"
    assert grade(case, pages(case["問題"]), "上午 10 點") == "答錯"
    assert grade(case, pages(case["問題"]), "上午9點") == "", "少一個空格，不算錯"


def test_every_question_points_to_a_real_notice():
    titles = {starter.source(chunk) for chunk in starter.search.__globals__["CHUNKS"]}
    assert all(case["翻到"] in titles | {""} and case["要有"] for case in CASES)


def test_it_says_which_question_got_worse():
    with empty_folder() as folder:
        screen = io.StringIO()
        with contextlib.redirect_stdout(screen):
            compare({"導覽": "答錯", "遺失物": ""}, folder / "last.json")
            assert "跟上次比" not in screen.getvalue()
            compare({"導覽": "", "遺失物": "答錯"}, folder / "last.json")
        assert "變好了：導覽" in screen.getvalue() and "變差了：遺失物" in screen.getvalue()


def test_a_failed_step_is_recorded_too():
    with empty_folder():
        assert record.record("一", "加一", lambda number: number + 1, 1) == 2
        try:
            record.record("一", "查天氣", lambda: 1 / 0)
        except ZeroDivisionError:
            pass
        else:
            raise AssertionError("錯誤要讓你知道，不能吞掉")
        first, second = map(json.loads, record.FILE.read_text(encoding="utf-8").splitlines())
        assert first["結果"] == 2 and first["秒"] >= 0
        assert "ZeroDivisionError" in second["錯誤"] and second["步驟"] == "查天氣"
        record.show()


def test_everyone_gets_one_message_even_after_a_crash():
    for crash_at in send_once.FRIENDS:
        with empty_folder():
            try:
                send_once.send_all(crash_at=crash_at)
            except SystemExit:
                pass
            else:
                raise AssertionError("應該斷在一半")
            send_once.send_all()
            send_once.send_all()
            sent = send_once.OUTBOX.read_text(encoding="utf-8").splitlines()
            assert [line.split("｜")[1] for line in sent] == send_once.FRIENDS


def test_a_new_trip_is_sent_again():
    with empty_folder():
        send_once.send_all("看星星")
        send_once.send_all("看特展")
        assert len(send_once.OUTBOX.read_text(encoding="utf-8").splitlines()) == 6


def test_a_longer_trip_name_does_not_hide_a_shorter_one():
    with empty_folder() as folder:
        send_once.send_all("看星星")
        send_once.send_all("星星")
        assert len(send_once.OUTBOX.read_text(encoding="utf-8").splitlines()) == 6
        assert not (folder / "progress.tmp").exists(), "寫到一半的檔案不能留著"


def test_the_chat_page_answers_from_the_notices_and_shows_where():
    seen = []

    def reply(rules, found, question):
        seen.append((rules, found, question))
        return "上午 9 點到下午 5 點。"

    text = web.chat(CASES[0]["問題"], [], answer=reply, search=pages)
    assert text.startswith("上午 9 點到下午 5 點。") and CASES[0]["翻到"] in text
    assert seen == [(starter.RULES, pages(CASES[0]["問題"]), CASES[0]["問題"])]


def test_the_paid_model_never_gets_a_public_link():
    assert web.pick_answer(["web.py", "share"]) is starter.answer
    try:
        web.pick_answer(["web.py", "cloud", "share"])
    except SystemExit:
        return
    raise AssertionError("付費的模型不能開給別人用")


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            with contextlib.redirect_stdout(io.StringIO()):
                test()
    print("all pass")
