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


TRACK_C_EXERCISES = {
    "stages/06-memory-rag": 5,
    "stages/04-agent-frameworks": 5,
    "stages/07-multi-agent-production": 5,
}


def _exercise_blocks(stem: str, suffix: str) -> list[list[str]]:
    blocks = re.findall(r"```(\w+)\n(cd examples/.*?)\n```", _page(stem, suffix), re.S)
    # One block for every system: PowerShell, bash and zsh all accept these lines.
    assert {language for language, _ in blocks} == {"bash"}
    return [block.splitlines() for _, block in blocks]


@needs_bash
@pytest.mark.parametrize("stem", TRACK_C_EXERCISES)
@pytest.mark.parametrize("suffix", LOCALES)
def test_exercise_blocks_can_be_pasted_one_after_another(stem: str, suffix: str, tmp_path: Path) -> None:
    blocks = _exercise_blocks(stem, suffix)
    assert len(blocks) == TRACK_C_EXERCISES[stem]
    folders = [line.removeprefix("cd ") for block in blocks for line in block if line.startswith("cd examples/")]
    for folder in folders:
        assert (ROOT / folder).is_dir()
        (tmp_path / folder).mkdir(parents=True)
        (tmp_path / folder / "here.txt").write_text(f"{folder}\n", encoding="utf-8", newline="\n")
    (tmp_path / "examples/stage-7/04-sdk-advanced").mkdir(parents=True, exist_ok=True)
    (tmp_path / "home.txt").write_text("project folder\n", encoding="utf-8", newline="\n")
    # Keep the navigation lines of every block, and run them in one shell.
    script = "\n".join(
        "\n".join([block[0], "cat here.txt", *(line for line in block[1:] if line.startswith("cd ")), "cat home.txt"])
        for block in blocks
    )
    run = subprocess.run([BASH, "-c", script], cwd=tmp_path, capture_output=True, text=True, check=True)
    # A marker file, because Git Bash and Python spell the same Windows path differently.
    assert run.stdout.splitlines() == [line for folder in folders for line in (folder, "project folder")]
    assert run.stderr == ""


@pytest.mark.parametrize("stem", TRACK_C_EXERCISES)
@pytest.mark.parametrize("suffix", LOCALES)
def test_exercise_commands_only_use_tools_the_setup_guide_installs(stem: str, suffix: str) -> None:
    text = _page(stem, suffix)
    # The setup guide installs uv, which gives no `py` launcher and no Git Bash.
    assert not re.search(r"^\s*py -|^\s*python3|Test-Path|Set-Location|Git Bash", text, re.M)
    for block in _exercise_blocks(stem, suffix):
        for line in block:
            assert re.match(r"cd |uv run --python 3\.11 |python -m pip install -r requirements\.txt$|python starter\.py$", line), line
    assert re.search(r"setup-guide\S*#(?:install-python|stage-3)", text)


@pytest.mark.parametrize("stem", ["stages/04-agent-frameworks", "stages/06-memory-rag", "stages/07-multi-agent-production"])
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
