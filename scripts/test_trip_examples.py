#!/usr/bin/env python3
"""The trip assistant in examples/trip exists once per language: same program, other words."""
from __future__ import annotations

import ast
import importlib.util
import json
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
MADE_BY_READERS = re.compile(r"(^|/)(my_[^/]*|__pycache__/.*|outbox\.txt|last\.json|progress\.\w+|record\.jsonl)$")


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


def test_the_languages_do_not_share_their_words_by_mistake() -> None:
    """Break one string and one step of the program: only the second may count as a difference."""
    source = 'def hello(name):\n    return f"Hi {name}" + "!"\n'

    def program(text: str) -> str:
        return ast.dump(_WithoutWords().visit(ast.parse(text)))

    assert program(source) == program(source.replace("Hi ", "").replace('"!"', '"。"'))
    assert program(source) != program(source.replace("{name}", "{name.upper()}"))
