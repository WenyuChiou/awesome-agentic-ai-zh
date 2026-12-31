#!/usr/bin/env python3
"""The code readers paste from C1–C4 must parse, and the C1 agent must run and stop."""

from __future__ import annotations

import ast
import json
import re
import sys
import textwrap
from pathlib import Path
from types import SimpleNamespace

import pytest


ROOT = Path(__file__).parent.parent
STAGE_FILES = (
    ROOT / "stages" / "03-tool-use-and-hello-agent.md",
    ROOT / "stages" / "03-tool-use-and-hello-agent.en.md",
    ROOT / "stages" / "03-tool-use-and-hello-agent.zh-Hans.md",
)
PYTHON_FENCE_RE = re.compile(r"```python\n(.*?)```", re.DOTALL)


EXERCISE_READMES = sorted((ROOT / "examples").glob("stage-*/*/README*.md"))


@pytest.mark.parametrize("path", [*STAGE_FILES, *EXERCISE_READMES])
def test_ollama_server_cannot_block_the_next_setup_command(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    for snippet in re.findall(r"```(?:powershell|bash)\n(.*?)```", text, re.DOTALL):
        commands = [line.strip() for line in snippet.splitlines() if line.strip()]
        if "ollama serve" in commands:
            assert commands[-1] == "ollama serve", path


TRIP_PAGES = [
    ROOT / f"stages/{stem}{suffix}.md"
    for stem in ("03-tool-use-and-hello-agent", "06-memory-rag", "04-agent-frameworks", "harness-and-loop", "07-multi-agent-production")
    for suffix in ("", ".en", ".zh-Hans")
]


@pytest.mark.parametrize("path", TRIP_PAGES, ids=lambda path: path.name)
def test_every_piece_the_reader_pastes_is_valid_python(path: Path) -> None:
    blocks = PYTHON_FENCE_RE.findall(path.read_text(encoding="utf-8"))
    assert blocks
    for block in blocks:
        ast.parse(textwrap.dedent(block))


def _reader_file(path: Path) -> tuple[str, dict[str, str]]:
    """Follow exercises 2 and 3 of C1 and return the finished my_agent.py."""
    page = path.read_text(encoding="utf-8")
    blocks = PYTHON_FENCE_RE.findall(page.split('<a id="trip-run"></a>', 1)[1].split("## 🎒", 1)[0])
    function, schema, first_call, loop, guard, two_lines = blocks
    parts = {"function": function, "schema": schema, "first_call": first_call, "loop": loop, "guard": guard}
    # Step 1 deletes the last print, step 4 replaces everything from the first reply on.
    function = function[: function.rindex("\nprint(")]
    first_call = first_call[: first_call.rindex("\nreply = ask_model()")]
    old_lines = re.search(r"        day = json\.loads.*\n        result = get_weather\(day\)\n", loop)
    assert old_lines, "exercise 3 replaces these two lines"
    loop = loop.replace(old_lines[0], two_lines)
    return "\n".join((function, schema, first_call, guard, loop)), parts


class _Message:
    def __init__(self, content: str, calls: list[tuple[str, str]]) -> None:
        self.content = content
        self.tool_calls = [
            SimpleNamespace(id=f"call-{n}", function=SimpleNamespace(name=name, arguments=arguments))
            for n, (name, arguments) in enumerate(calls)
        ]

    def model_dump(self, exclude_none: bool) -> dict[str, object]:
        return {"role": "assistant", "content": self.content}


def _run(source: str, replies: list[_Message], monkeypatch: pytest.MonkeyPatch) -> tuple[list[dict], int]:
    asked = []

    def create(**request: object) -> SimpleNamespace:
        asked.append(request)
        return SimpleNamespace(choices=[SimpleNamespace(message=replies[min(len(asked), len(replies)) - 1])])

    client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    monkeypatch.setitem(sys.modules, "openai", SimpleNamespace(OpenAI=lambda **_: client))
    names: dict[str, object] = {}
    exec(compile(source, "my_agent.py", "exec"), names)
    return [m for m in names["messages"] if m["role"] == "tool"], len(asked)


@pytest.mark.parametrize("path", STAGE_FILES, ids=lambda path: path.name)
def test_the_agent_written_from_the_page_checks_before_it_acts(
    path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    source, parts = _reader_file(path)
    names: dict[str, object] = {}
    exec(parts["function"].replace("\nprint(", "\nstr("), names)
    saturday, sunday = names["WEATHER"]
    bad = ({}, {"day": "Friday"}, {"day": ""}, {"day": 6}, {"city": saturday}, {"day": None})
    wrong_shapes = ([], None, "Saturday", [saturday], {"day": []}, {"day": [saturday]}, {"day": {"name": saturday}})
    calls = [("get_weather", json.dumps(args)) for args in bad + wrong_shapes]
    calls += [("send_email", json.dumps({"day": saturday})), ("get_weather", json.dumps({"day": sunday}))]
    results, asked = _run(source, [_Message("", calls), _Message("done", [])], monkeypatch)
    # Every form gets an answer, and only the last one is real weather.
    assert asked == 2 and len(results) == len(calls)
    assert [str(names["WEATHER"][sunday][key]) in results[-1]["content"] for key in names["WEATHER"][sunday]] == [True, True]
    refused = [json.loads(result["content"]) for result in results[:-1]]
    assert all(isinstance(reason, str) for reason in refused)
    assert "send_email" in refused[-1]
    assert saturday in refused[0] and sunday in refused[0]  # Says which days it does know.
    assert "done" in capsys.readouterr().out


@pytest.mark.parametrize("path", STAGE_FILES, ids=lambda path: path.name)
def test_the_agent_written_from_the_page_stops_after_five_tries(
    path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    source, _parts = _reader_file(path)
    forever = _Message("", [("get_weather", "{}")])
    _results, asked = _run(source, [forever], monkeypatch)
    assert asked == 5
    assert "5" in capsys.readouterr().out.splitlines()[-1]


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__]))
