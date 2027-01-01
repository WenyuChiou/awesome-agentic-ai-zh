"""Commands readers copy must work as printed, including from a ZIP without .git."""
from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("", ".en", ".zh-Hans")
BASH = shutil.which("bash")
needs_bash = pytest.mark.skipif(BASH is None, reason="bash is required to run the printed command")


def _page(stem: str, suffix: str) -> str:
    return (ROOT / f"{stem}{suffix}.md").read_text(encoding="utf-8")


@needs_bash
@pytest.mark.parametrize("suffix", LOCALES)
def test_walkthrough_gitignore_command_really_ignores_the_key_file(suffix: str, tmp_path: Path) -> None:
    text = _page("walkthroughs/build-first-agent-in-7-steps", suffix)
    command = next(line for line in text.splitlines() if line.endswith("> .gitignore"))
    # bash's echo keeps "\n" as two characters, which left .env tracked by Git.
    subprocess.run([BASH, "-c", command], cwd=tmp_path, check=True)
    assert (tmp_path / ".gitignore").read_text().splitlines() == [".env", ".venv/", "__pycache__/"]
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    checked = subprocess.run(["git", "check-ignore", ".env"], cwd=tmp_path, capture_output=True, text=True)
    assert checked.stdout.strip() == ".env"
    assert "`git check-ignore .env`" in text


# The four stations of Track C and the folder each one works in.
TRACK_C = {
    "stages/03-tool-use-and-hello-agent": "C1",
    "stages/06-memory-rag": "C2",
    "stages/04-agent-frameworks": "C3",
    "stages/07-multi-agent-production": "C4",
}
KIT = {"": "examples/trip", ".en": "examples/trip/en", ".zh-Hans": "examples/trip/zh-Hans"}


def _printed_lines(stem: str, suffix: str) -> list[str]:
    blocks = re.findall(r"```(?:powershell|bash)\n(.*?)```", _page(stem, suffix), re.S)
    return [line for block in blocks for line in block.splitlines()]


@pytest.mark.parametrize("stem", TRACK_C)
@pytest.mark.parametrize("suffix", LOCALES)
def test_each_station_opens_its_own_folder_once(stem: str, suffix: str) -> None:
    lines = _printed_lines(stem, suffix)
    folder = f"{KIT[suffix]}/{TRACK_C[stem]}"
    assert [line for line in lines if line.startswith("cd ")] == [f"cd {folder}"]
    assert lines[lines.index(f"cd {folder}") + 1] == "python -m pip install -r requirements.txt"
    assert (ROOT / folder / "requirements.txt").is_file()
    # A script is either in the folder, or one the reader has just written.
    text = _page(stem, suffix)
    for script in {name for line in lines for name in re.findall(r"^python ([\w.]+\.py)", line)}:
        assert (ROOT / folder / script).is_file() or f"`{script}`" in text.split(f"python {script}", 1)[0], script


@needs_bash
@pytest.mark.parametrize("suffix", LOCALES)
def test_files_carried_to_the_next_station_really_arrive(suffix: str, tmp_path: Path) -> None:
    trip = tmp_path / "trip"
    shutil.copytree(ROOT / KIT[suffix], trip, ignore=shutil.ignore_patterns("en", "zh-Hans", "__pycache__"))
    for stem, station in list(TRACK_C.items())[1:]:
        text = _page(stem, suffix)
        copies = [line for line in _printed_lines(stem, suffix) if line.startswith("cp ")]
        assert copies, station
        # A reader who kept nothing copies the finished file, or runs the finished script.
        fallbacks = re.findall(r"`(cp \.\./(C\d)/([\w.]+) (my_\w+\.py))`", text)
        assert fallbacks, station
        for command, previous, finished, name in fallbacks:
            subprocess.run([BASH, "-c", command], cwd=trip / station, check=True)
            assert (trip / station / name).read_bytes() == (trip / previous / finished).read_bytes()
        # A reader who kept their work has the same file, under the name the page told them.
        for name, written in {"my_agent.py": "C1/by_hand.py", "my_search.py": "C2/search.py", "my_plan.py": "C3/plan.py"}.items():
            shutil.copy(trip / written, trip / written.split("/")[0] / name)
        for command in copies:
            subprocess.run([BASH, "-c", command], cwd=trip / station, check=True)
            assert (trip / station / command.split()[-2].rsplit("/", 1)[1]).exists(), command


@pytest.mark.parametrize("stem", TRACK_C)
@pytest.mark.parametrize("suffix", LOCALES)
def test_exercise_commands_only_use_tools_the_setup_guide_installs(stem: str, suffix: str) -> None:
    text = _page(stem, suffix)
    # The setup guide installs uv, which gives no `py` launcher and no Git Bash.
    assert not re.search(r"^\s*py -|^\s*python3|Test-Path|Set-Location|Git Bash", text, re.M)
    # These lines mean the same thing in PowerShell, bash and zsh.
    allowed = re.compile(
        r"cd examples/trip/|python -m pip install (?:-r requirements\.txt|\"mcp>=)|python [\w.]+\.py(?: |$)"
        r"|python -c \"|ollama pull |cp (?:-r )?\.\./C\d/\S+ \S+$|claude mcp add "
    )
    for line in _printed_lines(stem, suffix):
        assert allowed.match(line), line
    assert re.search(r"setup-guide\S*#(?:install-python|stage-3)", text)


@pytest.mark.parametrize("stem", TRACK_C)
@pytest.mark.parametrize("suffix", LOCALES)
def test_exercises_do_not_need_a_git_checkout(stem: str, suffix: str) -> None:
    text = _page(stem, suffix)
    assert "git rev-parse" not in text
    practice = text.split("## 🛠", 1)[1].split("###", 1)[0]
    assert "`examples`" in practice  # Tells ZIP readers which folder to open.


def test_shared_environment_examples_use_the_same_sdk_majors() -> None:
    # Stage 4 is separate: each framework there has its own environment.
    seen: dict[str, set[str]] = {"openai": set(), "anthropic": set()}
    for stage in (1, 2, 3, 6, 7):
        for path in (ROOT / f"examples/stage-{stage}").glob("*/requirements.txt"):
            for line in path.read_text(encoding="utf-8").splitlines():
                if line.startswith(("openai", "anthropic")):
                    match = re.match(r"(openai|anthropic)>=(\d+)\.\d+,<(\d+)(?:\.0)?(?:\s|$)", line)
                    assert match, f"{path}: unexpected SDK range {line!r}"
                    seen[match.group(1)].add(f"{match.group(2)}-{match.group(3)}")
    assert seen == {"openai": {"3-4"}, "anthropic": {"1-2"}}


READ_ONLY_COMMANDS = {
    "Claude Code": "claude --permission-mode plan",
    "Codex CLI": "codex --sandbox read-only --ask-for-approval never",
    "Antigravity CLI": "agy --mode=plan",
    "Gemini CLI": "gemini --approval-mode=plan",
}
# These ask before each edit once the reader switches back. The others edit first.
ASKS_BEFORE_EDITING = ["Claude Code", "Codex CLI", "Copilot CLI", "Antigravity CLI", "Gemini CLI"]
# Codex asks to leave its sandbox, not once per edit, so the page has to say so.
ASK_FIRST = {
    "": ("會", "不會", "一次可能改好幾處"),
    ".en": ("Yes", "No", "one yes can cover several edits"),
    ".zh-Hans": ("会", "不会", "一次可能改好几处"),
}


def _table_rows(text: str, columns: int) -> list[tuple[str, ...]]:
    _heading, *rows = re.findall(r"^\| " + r" \| ".join([r"([^|]+)"] * columns) + r" \|$", text, re.M)
    return [(re.sub(r"<img\b[^>]*> ", "", tool), *cells) for tool, *cells in rows]


@pytest.mark.parametrize("suffix", LOCALES)
def test_b1_shows_how_to_start_read_only_and_ask_first(suffix: str) -> None:
    page = _page("tracks/cli/A1-cli-intro", suffix)
    look, edit = page.split('<a id="permission-modes"></a>', 1)[1].split('<a id="switch-mode"></a>', 1)
    rows = _table_rows(look.split("```", 1)[0], 2)
    assert len(rows) == 10
    commands = {tool: how.strip("`") for tool, how in rows if re.fullmatch(r"`[a-z]+ [^`]+`", how)}
    assert commands == READ_ONLY_COMMANDS
    # The other tools switch inside the app, so their row names the mode or what to type.
    for tool, how in rows:
        assert tool in commands or re.search(r"\*\*(?:Ask|Plan)\*\*|plan mode|`/plan`", how), tool

    # Reading and editing happen in one chat, so every tool also says how to switch back.
    switch = edit.split("\n## ", 1)[0]
    switches = _table_rows(switch, 3)
    assert [tool for tool, *_ in switches] == [tool for tool, _ in rows]
    yes, no, covers_several = ASK_FIRST[suffix]
    for tool, how, asks in switches:
        assert "`" in how or "**" in how, tool
        assert asks.startswith(yes if tool in ASKS_BEFORE_EDITING else no), tool
        if tool == "Codex CLI":
            assert covers_several in asks
        if tool == "Claude Code":
            # Shift+Tab on the plan screen would accept the plan, so Esc comes first.
            assert how.index("`Esc`") < how.index("`Shift+Tab`") and "`manual mode on`" in how

    # Antigravity CLI starts in auto mode where it can, so it needs a setting before it asks.
    settings, restart = re.findall(r'<details markdown="1">(.*?)</details>', switch, re.S)
    assert _table_rows(settings, 3) == switches
    assert re.findall(r"`([^`]+)`", restart) == [
        "claude --permission-mode manual",
        "codex --sandbox read-only --ask-for-approval on-request",
        "codex --help",
        "/config",
        "default",
    ]
    # Later lessons send readers back here for both modes instead of repeating the commands.
    for lesson in ("tracks/cli/shopping-list-lab", "tracks/cli/github-lab", "stages/review-and-trim"):
        for anchor in ("permission-modes", "switch-mode"):
            assert f"A1-cli-intro{suffix}.md#{anchor}" in _page(lesson, suffix), lesson
    for lesson in ("tracks/cli/A2-cli-workflow", "stages/harness-and-loop"):
        assert f"A1-cli-intro{suffix}.md#switch-mode" in _page(lesson, suffix), lesson


@pytest.mark.parametrize("suffix", LOCALES)
def test_cookbook_only_names_subagents_the_reader_can_dispatch(suffix: str) -> None:
    text = _page("resources/subagent-cookbook", suffix)
    names = set(re.findall(r"^\*\*Subagent\*\*[:：]\s*`([^`]+)`", text, re.M))
    assert names == {"Explore", "Plan", "general-purpose", "claude-code-guide", "code-reviewer"}
    # code-reviewer is not built in: the page has to create it before the first recipe.
    setup = text.split("### Recipe 1", 1)[0]
    assert "`.claude/agents/code-reviewer.md`" in setup
    assert "name: code-reviewer" in setup and "description:" in setup
    # /agents stopped listing subagents, so no page may tell readers to run it for that.
    assert "/agents" not in _page("resources/subagent-advanced", suffix).splitlines()
