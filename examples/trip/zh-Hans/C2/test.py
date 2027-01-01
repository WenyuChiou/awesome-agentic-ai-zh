"""不用模型的测试（本地版）：python test.py"""

import builtins
import contextlib
import io
import tempfile
from pathlib import Path

import memory
from demo import SCRIPTS, FakeModel, says, wants
from search import CHUNKS, search, source
from starter import MAX_STEPS, ask, use_tool


@contextlib.contextmanager
def my_answer(text, notes=()):
    """用临时的记忆文件。程序问“要记住吗”时，就回答 text。"""
    real_input, real_file = builtins.input, memory.FILE
    with tempfile.TemporaryDirectory() as folder:
        memory.FILE = Path(folder) / "test.json"
        builtins.input = lambda _="": text
        if notes:
            memory.save(list(notes))
        try:
            yield
        finally:
            builtins.input, memory.FILE = real_input, real_file


def run(question, find, script):
    """跑一次，返回（回答, 画面上打印的字, 假模型）。"""
    model, screen = FakeModel(script), io.StringIO()
    with contextlib.redirect_stdout(screen):
        answer = ask(question, model, find)
    return answer, screen.getvalue(), model


def test_every_piece_keeps_the_name_of_its_notice():
    assert len(CHUNKS) == 12
    assert all("馆" in source(chunk) and "｜" in source(chunk) for chunk in CHUNKS)
    assert not any("#" in chunk for chunk in CHUNKS)


def test_the_closest_piece_comes_first():
    # 假的 embedding：只看有没有这两个词，用来检查排序
    def look_for_two_words(texts):
        return [[float(word in text) for word in ("月河馆", "停车场")] for text in texts]

    found = search("开车的话，月河馆附近有停车场吗？", embed=look_for_two_words)
    assert source(found[0]) == "月河馆参观公告｜怎么去" and len(found) == 2


def test_the_model_sees_only_the_pieces_we_found():
    with my_answer("n"):
        answer, screen, model = run(*SCRIPTS["1"])
    seen = model.asked[0][0]["content"]
    assert "上午 9 点" in seen and "储物柜" not in seen
    assert "翻到：星光馆参观公告｜开放时间" in screen and "9 点" in answer


def test_a_preference_is_saved_only_after_yes():
    for reply, saved in [("y", ["都坐地铁"]), ("n", []), ("", [])]:
        with my_answer(reply):
            _, _, model = run(*SCRIPTS["3"])
            assert memory.load() == saved, reply
            result = model.asked[-1][-1]["content"]
            assert ("记好了" in result) == (reply == "y")


def test_two_preferences_are_both_kept_and_an_empty_file_is_fine():
    with my_answer(" Y "):
        for note in ("都坐地铁", "不吃辣"):
            use_tool("remember", {"note": note})
        assert memory.load() == ["都坐地铁", "不吃辣"]
        memory.FILE.write_text("", encoding="utf-8")
        assert memory.load() == []


def test_a_broken_memory_file_says_so_in_plain_words():
    with my_answer("n"):
        for text in ('["1",]', '{"1": "2"}', "[1]"):
            memory.FILE.write_text(text, encoding="utf-8")
            try:
                memory.load()
            except SystemExit as problem:
                assert memory.FILE.name in str(problem)
            else:
                raise AssertionError("不能把看不懂的文件当成空的")


def test_the_next_question_uses_the_preference_and_forget_removes_it():
    question, find, _ = SCRIPTS["1"]
    with my_answer("n", notes=["都坐地铁"]):
        _, screen, model = run(question, find, [says("好。")])
        assert "记得：都坐地铁" in screen and "都坐地铁" in model.asked[0][0]["content"]
        assert memory.forget(1) == "都坐地铁"
        _, _, model = run(question, find, [says("好。")])
        assert "都坐地铁" not in model.asked[0][0]["content"]
        assert use_tool("remember", {"note": "都坐地铁"})[0] == '"用户不同意，没有记"'


def test_only_listed_tools_and_fields_are_accepted():
    for name, args in [("send_email", {}), ("remember", None), ("remember", {"note": 3}), ("get_weather", {"day": "周五"})]:
        assert use_tool(name, args)[1], (name, args)


def test_it_stops_when_the_model_never_answers():
    question, find, _ = SCRIPTS["1"]
    with my_answer("n"):
        answer, screen, model = run(question, find, [wants("get_weather", day="周六")] * 99)
    assert answer is None and len(model.asked) == MAX_STEPS and "先停下来" in screen


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
    print("all pass")
