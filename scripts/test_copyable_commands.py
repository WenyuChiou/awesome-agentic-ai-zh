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


@needs_bash
@pytest.mark.parametrize("suffix", LOCALES)
def test_stage7_blocks_open_each_exercise_in_turn_without_git(suffix: str, tmp_path: Path) -> None:
    blocks = re.findall(r"```bash\n(\[ -d .*?)```", _page("stages/07-multi-agent-production", suffix), re.S)
    assert len(blocks) == 4
    folders = [re.search(r"^cd (examples/\S+)$", block, re.M).group(1) for block in blocks]
    for folder in folders:
        assert (ROOT / folder).is_dir()
        (tmp_path / folder).mkdir(parents=True)
        (tmp_path / folder / "here.txt").write_text(f"{folder}\n", encoding="utf-8", newline="\n")
    # Keep the two navigation lines of every block, and run them in one shell.
    script = "\n".join("\n".join([*block.splitlines()[:2], "cat here.txt"]) for block in blocks)
    run = subprocess.run([BASH, "-c", script], cwd=tmp_path, capture_output=True, text=True, check=True)
    # A marker file, because Git Bash and Python spell the same Windows path differently.
    assert run.stdout.splitlines() == folders
    assert run.stderr == ""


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
# Codex asks to leave its sandbox, not once per edit, so the page has to say so.
ASK_FIRST = {
    "": ("**改之前先問你。**", "同意一次可能改好幾處"),
    ".en": ("**Asks before it edits.**", "one yes can cover several edits"),
    ".zh-Hans": ("**改之前先问你。**", "同意一次可能改好几处"),
}


@pytest.mark.parametrize("suffix", LOCALES)
def test_b1_shows_how_to_start_read_only_and_ask_first(suffix: str) -> None:
    page = _page("tracks/cli/A1-cli-intro", suffix)
    look, edit = page.split('<a id="permission-modes"></a>', 1)[1].split('<a id="cli-1"></a>', 1)
    _heading, *rows = re.findall(r"^\| ([^|]+) \| ([^|]+) \|$", look.split("```", 1)[0], re.M)
    assert len(rows) == 8
    rows = [(re.sub(r"<img\b[^>]*> ", "", tool), how) for tool, how in rows]
    commands = {tool: how.strip("`") for tool, how in rows if how.startswith("`")}
    assert commands == READ_ONLY_COMMANDS
    # The other tools switch inside the app, so their row names the mode to pick.
    for tool, how in rows:
        assert tool in commands or re.search(r"\*\*(?:Ask|Plan)\*\*|plan mode", how), tool

    label, covers_several = ASK_FIRST[suffix]
    ask_first = next(line for line in edit.splitlines() if line.startswith(f"- {label}"))
    assert re.findall(r"`([^`]+)`", ask_first) == [
        "claude --permission-mode manual",
        "codex --sandbox read-only --ask-for-approval on-request",
        "/config",
        "default",
    ]
    # Antigravity CLI starts in auto mode where it can, so it needs a setting before it asks.
    assert ask_first.index("Antigravity CLI") > ask_first.index("Gemini CLI")
    # Later lessons send readers back here for both modes instead of repeating the commands.
    for lesson in ("code-and-test", "A3-cli-production"):
        for anchor in ("permission-modes", "cli-1"):
            assert f"A1-cli-intro{suffix}.md#{anchor}" in _page(f"tracks/cli/{lesson}", suffix)
    assert f"A1-cli-intro{suffix}.md#cli-1" in _page("tracks/cli/A2-cli-workflow", suffix)
    assert covers_several in ask_first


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
