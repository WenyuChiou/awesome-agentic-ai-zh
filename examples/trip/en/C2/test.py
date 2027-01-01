"""Tests without a model (local version): python test.py"""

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
    """Uses a temporary memory file. When the program asks whether to remember, it answers with text."""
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
    """Run once. Returns (answer, text on screen, fake model)."""
    model, screen = FakeModel(script), io.StringIO()
    with contextlib.redirect_stdout(screen):
        answer = ask(question, model, find)
    return answer, screen.getvalue(), model


def test_every_piece_keeps_the_name_of_its_notice():
    assert len(CHUNKS) == 12
    assert all("Hall" in source(chunk) and " | " in source(chunk) for chunk in CHUNKS)
    assert not any("#" in chunk for chunk in CHUNKS)


def test_the_closest_piece_comes_first():
    # a fake embedding that only looks for these two words, enough to check the order
    def look_for_two_words(texts):
        return [[float(word in text) for word in ("Moonriver Hall", "parking")] for text in texts]

    found = search("If I drive to Moonriver Hall, is there parking nearby?", embed=look_for_two_words)
    assert source(found[0]) == "Moonriver Hall visitor notice | Getting there" and len(found) == 2


def test_the_model_sees_only_the_pieces_we_found():
    with my_answer("n"):
        answer, screen, model = run(*SCRIPTS["1"])
    seen = model.asked[0][0]["content"]
    assert "9 am" in seen and "locker" not in seen
    assert "Found in: Starlight Hall visitor notice | Opening hours" in screen and "9 am" in answer


def test_a_preference_is_saved_only_after_yes():
    for reply, saved in [("y", ["Always takes the metro"]), ("n", []), ("", [])]:
        with my_answer(reply):
            _, _, model = run(*SCRIPTS["3"])
            assert memory.load() == saved, reply
            result = model.asked[-1][-1]["content"]
            assert ("Saved" in result) == (reply == "y")


def test_two_preferences_are_both_kept_and_an_empty_file_is_fine():
    with my_answer(" Y "):
        for note in ("Always takes the metro", "No spicy food"):
            use_tool("remember", {"note": note})
        assert memory.load() == ["Always takes the metro", "No spicy food"]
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
                raise AssertionError("An unreadable file is not an empty one")


def test_the_next_question_uses_the_preference_and_forget_removes_it():
    question, find, _ = SCRIPTS["1"]
    with my_answer("n", notes=["Always takes the metro"]):
        _, screen, model = run(question, find, [says("OK.")])
        assert "Remembers: Always takes the metro" in screen and "Always takes the metro" in model.asked[0][0]["content"]
        assert memory.forget(1) == "Always takes the metro"
        _, _, model = run(question, find, [says("OK.")])
        assert "Always takes the metro" not in model.asked[0][0]["content"]
        assert use_tool("remember", {"note": "Always takes the metro"})[0] == '"The user said no, so nothing was saved"'


def test_only_listed_tools_and_fields_are_accepted():
    for name, args in [("send_email", {}), ("remember", None), ("remember", {"note": 3}), ("get_weather", {"day": "Friday"})]:
        assert use_tool(name, args)[1], (name, args)


def test_it_stops_when_the_model_never_answers():
    question, find, _ = SCRIPTS["1"]
    with my_answer("n"):
        answer, screen, model = run(question, find, [wants("get_weather", day="Saturday")] * 99)
    assert answer is None and len(model.asked) == MAX_STEPS and "still no answer" in screen


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
    print("all pass")
