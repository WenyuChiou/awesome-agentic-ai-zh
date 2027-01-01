"""The Track B practice project must break, and be fixable, exactly as the lessons say."""
from pathlib import Path
import importlib.util
import os
import re
import subprocess
import sys
import zipfile

import pytest

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "examples/shopping-list"
SPEC = importlib.util.spec_from_file_location("build_shopping_list", Path(__file__).with_name("build-shopping-list.py"))
build = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(build)

BUG = '            have = fridge[food]["count"]\n'
FIX = '            if fridge[food]["expires"] >= today:\n                have = fridge[food]["count"]\n'
# What each language's lesson quotes: the wrong line, the output before the fix, and the output after it.
QUOTES = {
    "zh-TW": ("第 4 行", "它說「{}」", "都夠了，不用買", "應該看到「{}」", "要買：蛋 3 顆"),
    "en": ("line 4", "It says “{}”", "You have enough. Nothing to buy.", "You should see `{}`", "Buy: egg x 3"),
    "zh-Hans": ("第 4 行", "它说“{}”", "都够了，不用买", "应该看到“{}”", "要买：蛋 3 颗"),
}
every_kit = pytest.mark.parametrize("language", QUOTES)


def lesson(stem, language):
    suffix = "" if language == "zh-TW" else f".{language}"
    return (ROOT / f"{stem}{suffix}.md").read_text(encoding="utf-8")


def quoted_output(text, anchor):
    """The first plain-text block after an exercise anchor."""
    return text.split(f'<a id="{anchor}"></a>', 1)[1].split("```text\n", 1)[1].split("```", 1)[0]


def unpack(tmp_path, language):
    with zipfile.ZipFile(FOLDER / build.KITS[language]) as kit:
        kit.extractall(tmp_path)
    return tmp_path / "shopping-list"


def run(folder, *args):
    result = subprocess.run([sys.executable, "-B", *args], cwd=folder, capture_output=True, text=True, encoding="utf-8",
                            env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    return result.returncode, result.stdout + result.stderr


def test_every_language_has_one_kit():
    assert set(build.KITS) == set(QUOTES) == {path.name for path in FOLDER.iterdir() if path.is_dir()}
    assert set(build.KITS.values()) == {path.name for path in FOLDER.glob("*.zip")}


@every_kit
def test_download_matches_the_folder_in_the_repository(tmp_path, language):
    folder = unpack(tmp_path, language)
    names = sorted(path.name for path in folder.iterdir())
    assert names == sorted(build.FILES)
    assert names == sorted(path.name for path in (FOLDER / language).iterdir() if path.name != "__pycache__")
    for name in names:
        assert (folder / name).read_bytes() == (FOLDER / language / name).read_bytes()
    assert f"`{len(names)} files changed`" in lesson("tracks/cli/shopping-list-lab", language)


@every_kit
def test_the_lab_fixes_the_only_wrong_line_before_the_first_save(tmp_path, language):
    folder = unpack(tmp_path, language)
    opening = lesson("tracks/cli/shopping-list-lab", language).split('id="recipe-run"', 1)[1].split("## 🧩", 1)[0]
    lines = (folder / "README.txt").read_text(encoding="utf-8").splitlines()
    wrong = [number for number, line in enumerate(lines, 1)
             for name in re.findall(r"\w+\.py", line) if not (folder / name).is_file()]
    assert wrong == [4] and QUOTES[language][0] in opening
    assert lines[3] == "python shoping.py" and "`python shopping.py`" in opening
    assert f"](../../examples/shopping-list/{build.KITS[language]})" in opening


@every_kit
def test_b4_starts_red_and_turns_green_after_the_described_fix(tmp_path, language):
    folder = unpack(tmp_path, language)
    b4 = lesson("tracks/cli/shopping-list-lab", language)
    _line, before, enough, after, buy_eggs = QUOTES[language]
    assert run(folder, "shopping.py") == (0, enough + "\n") and before.format(enough) in b4
    code, output = run(folder, "-m", "unittest")
    assert code == 1 and "Ran 4 tests" in output
    shown = quoted_output(b4, "red-light").splitlines()
    assert shown[-1] == "FAILED (failures=1)"
    for line in shown:
        assert line in output.splitlines() or f"{line} (" in output, line

    program = folder / "shopping.py"
    source = program.read_text(encoding="utf-8")
    assert source.count(BUG) == 1
    program.write_text(source.replace(BUG, FIX), encoding="utf-8")
    code, output = run(folder, "-m", "unittest")
    assert code == 0 and "Ran 4 tests" in output and output.rstrip().endswith("OK")
    assert run(folder, "shopping.py")[1] == buy_eggs + "\n" and after.format(buy_eggs) in b4

    # Exercise 6 changes only the tomato's date.
    assert source.count("2026-10-12") == 1 and "`2026-10-01`" in b4
    program.write_text(program.read_text(encoding="utf-8").replace("2026-10-12", "2026-10-01"), encoding="utf-8")
    assert run(folder, "shopping.py")[1] == quoted_output(b4, "try-another")


# The trip assistant needs a model. This one leaves the time out until the note tells it what is missing.
FAKE_PLAN = """
def do(step):
    return step

def write(notes):
    text = "".join(notes)
    return {full!r} if {time!r} in text else {short!r}
"""


@every_kit
def test_track_c_runs_the_same_loop_as_a_program(tmp_path, language):
    shared = lesson("stages/harness-and-loop", language).split('id="for-track-c"', 1)[1]
    program = re.search(r"```python\n(.*?)```", shared, re.S)[1]
    shown = re.search(r"```text\n(.*?)```", shared, re.S)[1].splitlines()
    time, place = re.search(r'^MUST = \["(.+?)", "(.+?)"\]', program, re.M).groups()
    (tmp_path / "my_plan.py").write_text(
        FAKE_PLAN.format(full=f"{time} {place}", time=time, short=place), encoding="utf-8")
    script = tmp_path / "my_loop.py"
    script.write_text(program, encoding="utf-8")

    # One draft without the time, one with it, then it stops. The page shows the same four steps.
    code, output = run(tmp_path, script.name)
    lines = output.splitlines()
    assert code == 0 and lines[-1] == shown[-1]
    found, first, missing = shown[0].rstrip(".…"), shown[1].split("1", 1)[0], f" {time}"
    assert lines[0].startswith(found.rstrip()) and any(line in lines for line in shown if line.endswith(missing))
    tries = [line for line in lines if re.match(rf"{first}\d", line)]
    assert len(tries) == 2 and time not in tries[0] and time in tries[1]

    # With one try it gives up and shows a person, as the page says.
    assert program.count("MAX_TRIES = 3") == 1 and "`MAX_TRIES`" in shared
    script.write_text(program.replace("MAX_TRIES = 3", "MAX_TRIES = 1"), encoding="utf-8")
    code, output = run(tmp_path, script.name)
    gave_up = re.search(r'^else:\n    print\("(.+?)"\)', program, re.M)[1]
    assert code == 0 and output.splitlines()[-1] == gave_up


@every_kit
def test_review_exercise_hides_one_mistake_that_the_four_tests_miss(tmp_path, language):
    folder = unpack(tmp_path, language)
    page = lesson("stages/review-and-trim", language)
    assert f"](../examples/shopping-list/{build.KITS[language]})" in page
    exercise = page.split('<a id="review"></a>', 1)[1].split('<a id="trim"></a>', 1)[0]
    change, recipe, question, fix = re.findall(r"```python\n(.*?)```", exercise, re.S)
    buy_eggs = QUOTES[language][-1]
    program, tests = folder / "shopping.py", folder / "test_shopping.py"
    source = program.read_text(encoding="utf-8")
    end = "return result\n"
    before, after = source.split("def to_buy", 1)
    program.write_text(before + change + after.split(end, 1)[1], encoding="utf-8")

    # It looks finished: every test passes and the list is right.
    code, output = run(folder, "-m", "unittest")
    assert code == 0 and "Ran 4 tests" in output and output.rstrip().endswith("OK")
    assert run(folder, "shopping.py")[1] == buy_eggs + "\n" and buy_eggs in exercise

    # The reader's own example: a third food that is not at home never reaches the list.
    old = re.search(r"^RECIPE = .*\n", source, re.M)[0]
    wrong = program.read_text(encoding="utf-8").replace(old, recipe)
    program.write_text(wrong, encoding="utf-8")
    food = re.findall(r'"([^"]+)": \d', recipe)[-1]
    assert food not in run(folder, "shopping.py")[1]

    # The new question fails first, then the printed fix turns all five green.
    existing = tests.read_text(encoding="utf-8")
    assert existing.count("\n\n\nif __name__") == 1
    tests.write_text(existing.replace("\n\n\nif __name__", f"\n\n{question}\n\nif __name__"), encoding="utf-8")
    code, output = run(folder, "-m", "unittest")
    assert code == 1 and "Ran 5 tests" in output and "failures=1" in output and "Ran 5 tests" in exercise
    first, last = "        if food not in fridge:\n", "            have = 0\n"
    head, rest = wrong.split(first, 1)
    middle, tail = rest.split(last, 1)
    assert (first + middle + last).count("\n") == 5
    program.write_text(head + fix + tail, encoding="utf-8")
    code, output = run(folder, "-m", "unittest")
    assert code == 0 and "Ran 5 tests" in output and output.rstrip().endswith("OK")
    assert food in run(folder, "shopping.py")[1]

@every_kit
def test_github_lab_compares_grandmas_recipe_across_two_dates(tmp_path, language):
    """Use the printed code with each real practice archive, before and after the fix."""
    import ast

    folder = unpack(tmp_path, language)
    lab = lesson("tracks/cli/github-lab", language)
    example = lab.split('<a id="verify-list"></a>', 1)[1].split('<a id="projects"></a>', 1)[0]
    snippet, = re.findall(r"```python\n(.*?)```", example, re.S)
    (folder / "check_recipe.py").write_text(snippet, encoding="utf-8")
    tomato, egg = ("tomato", "egg") if language == "en" else ("番茄", "蛋")
    program = folder / "shopping.py"
    original = program.read_text(encoding="utf-8")
    code, output = run(folder, "check_recipe.py")
    assert code == 0
    assert [ast.literal_eval(line) for line in output.splitlines()] == [{tomato: 1}] * 2
    fixed = original.replace(BUG, FIX)
    program.write_text(fixed, encoding="utf-8")
    code, output = run(folder, "check_recipe.py")
    assert code == 0
    assert [ast.literal_eval(line) for line in output.splitlines()] == [
        {tomato: 1, egg: 4}, {tomato: 3, egg: 4},
    ]
    assert program.read_text(encoding="utf-8") == fixed
    assert run(folder, "shopping.py")[1] == QUOTES[language][-1] + "\n"
