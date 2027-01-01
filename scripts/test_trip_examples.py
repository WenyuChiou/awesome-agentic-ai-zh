#!/usr/bin/env python3
"""The trip assistant in examples/trip exists once per language: same program, other words."""
from __future__ import annotations

import ast
import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest


TRIP = Path(__file__).resolve().parent.parent / "examples" / "trip"
STATIONS = ("C1", "C2", "C3", "C4")
FOLDERS = {"zh-TW": TRIP, "zh-Hans": TRIP / "zh-Hans", "en": TRIP / "en"}
CJK = re.compile(r"[　-鿿＀-￯]")
# What a reader makes while following the lessons. Git ignores these.
MADE_BY_READERS = re.compile(r"(^|/)(my_[^/]*|__pycache__/.*|\.gradio/.*|outbox\.txt|last\.json|progress\.\w+|record\.jsonl)$")


def _files(root: Path) -> list[str]:
    found = []
    for station in STATIONS:
        for path in (root / station).rglob("*"):
            name = path.relative_to(root).as_posix()
            made = MADE_BY_READERS.search(name) or name.startswith(("C3/notices/", "C4/notices/"))
            if path.is_file() and not made and not path.name.startswith("README"):
                found.append(name)
    return sorted(found)


class _WithoutWords(ast.NodeTransformer):
    """Blank out every string, so only the program itself is left to compare."""

    def visit_Constant(self, node: ast.Constant) -> ast.AST:
        return ast.Constant("words") if isinstance(node.value, str) else node

    def visit_JoinedStr(self, node: ast.JoinedStr) -> ast.AST:
        self.generic_visit(node)
        node.values = [value for value in node.values if not isinstance(value, ast.Constant)]
        return node


def _program(path: Path) -> str:
    source = path.read_text(encoding="utf-8")
    # English answers mix "7 pm" and "7 PM", so only the English files also ignore capital letters.
    source = source.replace('.replace(" ", "").lower()', '.replace(" ", "")')
    return ast.dump(_WithoutWords().visit(ast.parse(source)), indent=1)


@pytest.mark.parametrize("locale", ["zh-Hans", "en"])
def test_every_language_has_the_same_program(locale: str) -> None:
    root = FOLDERS[locale]
    assert _files(root) == _files(TRIP)
    for name in _files(TRIP):
        if name.endswith(".py"):
            assert _program(root / name) == _program(TRIP / name), f"{locale}/{name}: the program differs"
        if name.endswith("requirements.txt"):
            assert (root / name).read_text(encoding="utf-8") == (TRIP / name).read_text(encoding="utf-8")


def test_the_english_files_have_no_chinese_left() -> None:
    left = [name for name in _files(FOLDERS["en"]) if CJK.search((FOLDERS["en"] / name).read_text(encoding="utf-8"))]
    assert not left, left


@pytest.mark.parametrize("locale", FOLDERS)
def test_test_questions_point_at_real_notices(locale: str) -> None:
    root = FOLDERS[locale]
    titles = set()
    for file in (root / "C2/notices").glob("*.md"):
        text = file.read_text(encoding="utf-8")
        name = text.splitlines()[0].removeprefix("# ")
        titles |= {(name, heading) for heading in re.findall(r"^## (.+)$", text, re.M)}
    cases = json.loads((root / "C4/cases.json").read_text(encoding="utf-8"))
    assert len(titles) == 12 and len(cases) == 6
    for case in cases:
        question, must_say, found_in = case.values()
        assert question and must_say
        assert not found_in or tuple(re.split(r"\s*[|｜]\s*", found_in)) in titles, found_in


@pytest.mark.parametrize("locale", FOLDERS)
@pytest.mark.parametrize("station", STATIONS)
@pytest.mark.parametrize("name", ["test.py", "test_anthropic.py"])
def test_the_practice_passes_its_own_checks(locale: str, station: str, name: str) -> None:
    if station == "C3" and not importlib.util.find_spec("langgraph"):
        pytest.skip("C3 needs LangGraph, which this environment does not have")
    run = subprocess.run(
        [sys.executable, "-B", name], cwd=FOLDERS[locale] / station, capture_output=True, encoding="utf-8", timeout=60
    )
    assert run.returncode == 0 and "all pass" in run.stdout, run.stderr[-800:]


# Runs the real main() of C3 once per line of input: folder, "ok" or "empty" plan, then what the reader typed.
# The replies are written, the notice is made up, and every file goes to a temporary folder.
FAKE_C3 = """
import contextlib, io, json, sys
from pathlib import Path
import plan, starter
from demo import STARS, script
real = starter.build
starter.build = lambda saver, ask: real(saver, ask, lambda what, top: [STARS])
for line in sys.stdin:
    folder, plan_is, *words = json.loads(line)
    here = Path(folder)
    here.mkdir(exist_ok=True)
    plan.OUTBOX, starter.PROGRESS, sys.argv = here / "outbox.txt", here / "progress.db", ["starter.py", *words]
    screen, stopped = io.StringIO(), False
    with contextlib.redirect_stdout(screen):
        try:
            starter.main(script() if plan_is == "ok" else lambda *_: "no steps here")
        except AssertionError:
            stopped = True
    sent = plan.OUTBOX.read_text(encoding="utf-8").count("---") if plan.OUTBOX.exists() else 0
    print(json.dumps([stopped, len(screen.getvalue().splitlines()), sent]))
"""


@pytest.mark.parametrize("locale", FOLDERS)
def test_what_you_type_decides_whether_the_c3_draft_is_sent(locale: str, tmp_path: Path) -> None:
    pytest.importorskip("langgraph.checkpoint.sqlite", reason="C3 needs LangGraph, which this environment does not have")
    # Folder, plan, what was typed, and how many messages are in outbox.txt afterwards.
    steps = [(f"answer {word}", "ok", typed, times if typed else 0)
             for word, times in (("n", 0), ("No", 0), ("y", 1), (" YES ", 1)) for typed in ([], [word])]
    steps += [("again", "ok", [], 0), ("again", "ok", [], 0), ("again", "ok", ["Where is it?"], 0), ("again", "ok", ["y"], 1)]
    steps += [("empty", "empty", [], 0)]
    lines = [json.dumps([str(tmp_path / folder), plan, *typed]) for folder, plan, typed, _times in steps]
    done = subprocess.run([sys.executable, "-B", "-X", "utf8", "-c", FAKE_C3], cwd=FOLDERS[locale] / "C3",
                          input="\n".join(lines), capture_output=True, encoding="utf-8", timeout=60)
    results = [json.loads(line) for line in done.stdout.splitlines()]
    assert len(results) == len(steps), done.stderr[-800:]
    for (folder, _plan, typed, times), (stopped, shown, sent) in zip(steps, results):
        assert sent == times and stopped == (folder == "empty"), (folder, typed)
    assert results[9][1] == results[0][1] > 5, "asking the same question again starts over"
    assert results[10][1] == 1, "a new question waits until you answer"
    assert results[-1][1] == 1, "no plan, so there is no draft to show"


# Stands in for the my_plan.py a reader writes in exercise 2. "boom" makes the second step fail.
FAKE_PLAN = """
from pathlib import Path
QUESTION = "Saturday or Sunday?"
def make_plan(question): return ["one", "two"]
def do(step):
    if step == "two" and Path("boom").exists(): raise RuntimeError("no connection")
    return step + " done"
def write(notes): return "a draft from " + ", ".join(notes)
def send(draft):
    with open("outbox.txt", "a", encoding="utf-8") as file: file.write(draft + chr(10))
"""


@pytest.mark.parametrize("suffix", ["", ".zh-Hans", ".en"])
def test_the_graph_from_the_page_never_sends_a_draft_nobody_saw(suffix: str, tmp_path: Path) -> None:
    pytest.importorskip("langgraph.checkpoint.sqlite", reason="C3 needs LangGraph, which this environment does not have")
    page = (TRIP.parent.parent / f"stages/04-agent-frameworks{suffix}.md").read_text(encoding="utf-8")
    exercise = page.split('<a id="stage4-graph"></a>', 1)[1].split("\n## ", 1)[0]
    nodes, graph = re.findall(r"```python\n(.*?)```", exercise, re.S)[:2]
    (tmp_path / "my_graph.py").write_text(nodes, encoding="utf-8")
    (tmp_path / "my_plan.py").write_text(FAKE_PLAN, encoding="utf-8")

    def run(*words: str, screen: str = "utf-8") -> tuple[int, str, int]:
        done = subprocess.run([sys.executable, "-B", "my_graph.py", *words], cwd=tmp_path, capture_output=True,
                              encoding="utf-8", errors="replace", timeout=60, env={**os.environ, "PYTHONIOENCODING": screen})
        outbox = tmp_path / "outbox.txt"
        return done.returncode, done.stdout, len(outbox.read_text(encoding="utf-8").splitlines()) if outbox.exists() else 0

    # Step 1 runs on its own: it writes a draft, and it cannot send anything.
    code, screen, sent = run()
    assert code == 0 and "a draft from one done, two done" in screen and sent == 0
    # Step 2: "delete the last three lines, starting at graph.add_edge("write", END)".
    kept, last_three = nodes[:nodes.index('graph.add_edge("write", END)')], nodes[nodes.index('graph.add_edge("write", END)'):]
    assert len(last_three.strip().splitlines()) == 3
    (tmp_path / "my_graph.py").write_text(kept + graph, encoding="utf-8")

    code, nothing_waiting, sent = run("y")
    assert code == 0 and nothing_waiting.strip() and sent == 0, "saying yes before there is a draft"
    # A draft that could not be shown (an old Windows screen, say) is not waiting for a yes.
    (tmp_path / "my_plan.py").write_text(FAKE_PLAN.replace("a draft from", "\U0001f31f a draft from"), encoding="utf-8")
    old_screen = {"": "cp950", ".zh-Hans": "gbk", ".en": "cp1252"}[suffix]
    code, screen, sent = run(screen=old_screen)
    assert code != 0 and screen.count("two") == 2, "it stops at the draft, after both steps"
    assert run("y")[2] == 0, "nobody saw this draft"
    (tmp_path / "my_plan.py").write_text(FAKE_PLAN, encoding="utf-8")
    (tmp_path / "boom").touch()
    assert run()[0] != 0
    (tmp_path / "boom").unlink()
    for _ in range(2):
        assert run("y") == (0, nothing_waiting, 0), "the run broke before the draft, so there is nothing to agree to"
    code, screen, sent = run()
    assert code == 0 and "a draft from one done, two done" in screen and sent == 0
    assert run("n")[::2] == (0, 0), "no means no"
    assert run("y") == (0, nothing_waiting, 0), "a refused draft is gone"
    run()
    assert run("Y")[2] == 1
    assert run("y") == (0, nothing_waiting, 1), "already answered"


@pytest.mark.parametrize("locale", FOLDERS)
def test_the_demo_only_promises_what_it_saved(locale: str) -> None:
    def last_reply(answer: str) -> str:
        shown = subprocess.run([sys.executable, "-B", "demo.py", "3"], cwd=FOLDERS[locale] / "C2", input=f"{answer}\n", capture_output=True,
                               text=True, encoding="utf-8", timeout=60, check=True).stdout.splitlines()
        assert shown[-1].endswith("[]") == (answer == "n")
        return shown[-2]

    promise = {"zh-TW": "下次", "zh-Hans": "下次", "en": "next time"}[locale]
    assert promise in last_reply("y") and promise not in last_reply("n")


@pytest.mark.parametrize("locale", FOLDERS)
def test_every_script_can_print_on_an_old_windows_screen(locale: str) -> None:
    """The line may sit in a file it imports. by_hand.py stays exactly what the reader wrote on the page."""
    scripts = {path.stem: path.read_text(encoding="utf-8") for path in FOLDERS[locale].glob("C*/*.py") if path.stem in {"search", "plan", "memory"}}

    def ready(source: str) -> bool:
        tree = ast.parse(source)
        imported = {node.module for node in tree.body if isinstance(node, ast.ImportFrom)}
        guarded = any(isinstance(node, ast.Call) and ast.unparse(node.func) == "sys.stdout.reconfigure" for node in ast.walk(tree))
        return guarded or any(ready(scripts[name]) for name in imported & scripts.keys())

    for station in STATIONS:
        folder = {path.stem: path.read_text(encoding="utf-8") for path in (FOLDERS[locale] / station).glob("*.py")}
        for name, source in folder.items():
            if name.startswith(("test", "my_")) or name == "by_hand":
                continue
            through = [folder[other] for other in ("starter", "loop") if re.search(rf"^(from|import) {other}\b", source, re.M)]
            assert any(map(ready, [source, *through])), f"{station}/{name}.py"


def test_the_languages_do_not_share_their_words_by_mistake() -> None:
    """Break one string and one step of the program: only the second may count as a difference."""
    source = 'def hello(name):\n    return f"Hi {name}" + "!"\n'

    def program(text: str) -> str:
        return ast.dump(_WithoutWords().visit(ast.parse(text)))

    assert program(source) == program(source.replace("Hi ", "").replace('"!"', '"。"'))
    assert program(source) != program(source.replace("{name}", "{name.upper()}"))
