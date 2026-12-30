"""Regression checks for runnable B3 snippets and the hook moved to the shared page."""

from __future__ import annotations

import io
import hashlib
import json
import re
import runpy
import shlex
import sys
import types
from datetime import datetime
from pathlib import Path

import pytest
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
PAGES = (
    ROOT / "stages/05-claude-code-ecosystem.md",
    ROOT / "stages/05-claude-code-ecosystem.en.md",
    ROOT / "stages/05-claude-code-ecosystem.zh-Hans.md",
)

# The hook exercise lives on the page shared by Tracks B and C.
HOOK_PAGES = tuple(
    page.with_name(page.name.replace("05-claude-code-ecosystem", "harness-and-loop"))
    for page in PAGES
)

SYSTEM_FLOW_IMAGES = {
    PAGES[0]: ROOT / "resources/diagrams/coding-agent-parts.png",
    PAGES[1]: ROOT / "resources/diagrams/coding-agent-parts.en.png",
    PAGES[2]: ROOT / "resources/diagrams/coding-agent-parts.zh-Hans.png",
}

SYSTEM_FLOW_HEADINGS = {
    PAGES[0]: "### 先看 5.1–5.8 怎麼接在一起",
    PAGES[1]: "### See how 5.1–5.8 fit together",
    PAGES[2]: "### 先看 5.1–5.8 怎么接在一起",
}

REQUIRED_READING_HEADINGS = {
    PAGES[0]: "## 📚 必修閱讀",
    PAGES[1]: "## 📚 Required reading",
    PAGES[2]: "## 📚 必读",
}

PROJECT_HEADINGS = {
    PAGES[0]: "## 🎯 精選 Projects 與學習資源",
    PAGES[1]: "## 🎯 Curated projects and learning resources",
    PAGES[2]: "## 🎯 精选项目与学习资源",
}

DIAGRAM_PROMPT_RECORD = ROOT / "resources/diagrams/locale-variant-prompts.md"
DESIGN_CONTRACT = ROOT / "stages/DESIGN.md"
TESTING_CONTRACT = ROOT / "docs/TESTING_PLAN.md"


def _fence_after(text: str, marker: str, language: str) -> str:
    start = text.index(marker)
    match = re.search(
        rf"```{re.escape(language)}\r?\n(?P<body>.*?)\r?\n```",
        text[start:],
        flags=re.DOTALL,
    )
    assert match, f"missing {language} fence after {marker!r}"
    return match.group("body")


def _fence_containing(text: str, marker: str, language: str) -> str:
    blocks = re.findall(
        rf"```{re.escape(language)}\r?\n(.*?)\r?\n```",
        text,
        flags=re.DOTALL,
    )
    matches = [block for block in blocks if marker in block]
    assert len(matches) == 1, (
        f"expected one {language} fence containing {marker!r}; got {len(matches)}"
    )
    return matches[0]


def _hook_source(path: Path) -> str:
    return _fence_after(path.read_text(encoding="utf-8"), "log-tool.py", "python")


@pytest.mark.parametrize("page", PAGES)
def test_agent_sdk_message_handling_matches_current_python_types(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    assert "message.message.content" not in text
    source = _fence_containing(text, "from claude_agent_sdk import", "python")
    compile(source, f"{page.name}:agent-sdk", "exec")
    assert (
        "from claude_agent_sdk import AssistantMessage, "
        "ClaudeAgentOptions, TextBlock, query"
    ) in source
    assert "for block in message.content:" in source
    assert "if isinstance(block, TextBlock):" in source
    assert "print(block.text)" in source


def test_agent_sdk_snippet_prints_text_from_current_message_shape(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    sources = [
        _fence_containing(
            page.read_text(encoding="utf-8"),
            "from claude_agent_sdk import",
            "python",
        )
        for page in PAGES
    ]
    assert sources[0] == sources[1] == sources[2]

    class TextBlock:
        def __init__(self, text: str) -> None:
            self.text = text

    class AssistantMessage:
        def __init__(self, content: list[TextBlock]) -> None:
            self.content = content

    class ClaudeAgentOptions:
        def __init__(self, **kwargs: object) -> None:
            self.kwargs = kwargs

    async def query(**kwargs: object):
        assert kwargs["prompt"] == "Summarize this project without editing files."
        options = kwargs["options"]
        assert isinstance(options, ClaudeAgentOptions)
        assert options.kwargs == {"allowed_tools": ["Read", "Glob"]}
        yield AssistantMessage([TextBlock("ok")])

    fake_sdk = types.ModuleType("claude_agent_sdk")
    fake_sdk.AssistantMessage = AssistantMessage
    fake_sdk.ClaudeAgentOptions = ClaudeAgentOptions
    fake_sdk.TextBlock = TextBlock
    fake_sdk.query = query
    monkeypatch.setitem(sys.modules, "claude_agent_sdk", fake_sdk)

    script = tmp_path / "agent-sdk-snippet.py"
    script.write_text(sources[0], encoding="utf-8")
    runpy.run_path(str(script), run_name="__main__")

    assert capsys.readouterr().out == "ok\n"


def test_hook_code_and_settings_are_identical_in_all_locales() -> None:
    hook_sources = []
    settings = []
    for page in HOOK_PAGES:
        text = page.read_text(encoding="utf-8")
        hook_sources.append(_hook_source(page))
        settings.append(json.loads(_fence_containing(text, '"PreToolUse"', "json")))

    assert len(set(hook_sources)) == 1
    assert settings[0] == settings[1] == settings[2]
    handler = settings[0]["hooks"]["PreToolUse"][0]
    assert handler["matcher"] == "Edit|Write"
    assert handler["hooks"] == [
        {
            "type": "command",
            "command": "python",
            "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/log-tool.py"],
        }
    ]


def test_hook_logger_runs_and_records_only_safe_metadata(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    script = tmp_path / "log-tool.py"
    script.write_text(_hook_source(HOOK_PAGES[0]), encoding="utf-8")
    monkeypatch.setattr(
        sys,
        "stdin",
        io.StringIO(
            json.dumps(
                {
                    "hook_event_name": "PreToolUse",
                    "tool_name": "Write",
                    "tool_input": {
                        "file_path": "secret.txt",
                        "content": "do-not-log-this",
                    },
                    "prompt": "do-not-log-this-either",
                }
            )
        ),
    )

    runpy.run_path(str(script), run_name="__main__")

    rows = (tmp_path / "events.jsonl").read_text(encoding="utf-8").splitlines()
    assert len(rows) == 1
    record = json.loads(rows[0])
    assert set(record) == {"checked_at", "hook_event_name", "tool_name"}
    assert record["hook_event_name"] == "PreToolUse"
    assert record["tool_name"] == "Write"
    assert datetime.fromisoformat(record["checked_at"]).tzinfo is not None
    assert "secret.txt" not in rows[0]
    assert "do-not-log-this" not in rows[0]


def test_stage05_system_flow_images_are_large_localized_and_visible() -> None:
    hashes = set()
    for page, image_path in SYSTEM_FLOW_IMAGES.items():
        text = page.read_text(encoding="utf-8")
        relative = f"../resources/diagrams/{image_path.name}"
        heading_start = text.index(SYSTEM_FLOW_HEADINGS[page])
        section_end = text.index("### 5.1", heading_start)
        system_flow_section = text[heading_start:section_end]
        assert relative in system_flow_section
        reminder = {
            PAGES[0]: "安裝順序",
            PAGES[1]: "installation order",
            PAGES[2]: "安装顺序",
        }[page]
        assert reminder in system_flow_section.split("![", 1)[0]
        assert "<details" not in system_flow_section[: system_flow_section.index(relative)]
        assert "</details>" not in system_flow_section[: system_flow_section.index(relative)]
        for sibling_image in set(SYSTEM_FLOW_IMAGES.values()) - {image_path}:
            sibling_reference = f"../resources/diagrams/{sibling_image.name}"
            assert sibling_reference not in text
        # Readers finish the exercises and the self-check before this reference diagram.
        order = [text.index(f'<a id="{anchor}"></a>') for anchor in ("choose-extension", "track-a-check", "reference")]
        assert order == sorted(order) and order[-1] < heading_start
        with Image.open(image_path) as image:
            assert image.size == (1672, 941)
        hashes.add(hashlib.sha256(image_path.read_bytes()).hexdigest())
    assert len(hashes) == 3


def test_system_flow_contract_keeps_plugin_separate_from_worktree() -> None:
    prompt_record = DIAGRAM_PROMPT_RECORD.read_text(encoding="utf-8")
    design = DESIGN_CONTRACT.read_text(encoding="utf-8")
    testing_plan = TESTING_CONTRACT.read_text(encoding="utf-8")

    assert "**Plugin 不連到 Worktree**" in prompt_record
    pictures = json.loads((ROOT / "scripts/lesson-diagrams.json").read_text(encoding="utf-8"))
    for words in pictures["coding-agent-parts"].values():
        plugin = next(note for row in words["rows"] for name, note in row[1:] if name == "Plugin")
        assert "Skill" in plugin and "Hook" in plugin and "Worktree" not in plugin
    assert "**Plugin 不連到 Worktree**" in design
    assert "Plugin packaging into a connection with Worktree" in testing_plan


@pytest.mark.parametrize("page", PAGES)
def test_modelcontextprotocol_servers_first_mention_is_linked(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    linked = (
        "[`modelcontextprotocol/servers`]"
        "(https://github.com/modelcontextprotocol/servers)"
    )
    assert linked in text
    # A link target is not a mention. The first time the name is read, it is a link.
    read = re.sub(r"\]\([^)]*\)", "]", text)
    read = re.sub(r"<[^>]+>|```.*?```", "", read, flags=re.S)
    name = "modelcontextprotocol/servers"
    assert read.index(f"[`{name}`]") + 2 == read.index(name)


@pytest.mark.parametrize("page,shared", zip(PAGES, HOOK_PAGES))
def test_any_agent_exercise_comes_before_the_claude_code_reference(page: Path, shared: Path) -> None:
    text = page.read_text(encoding="utf-8")
    visible = re.sub(r"<details\b.*?</details>", "", text, flags=re.S)
    entry, practice = visible.split('<a id="track-a-practice"></a>')
    terms = re.findall(r"^- \*\*([^*]+)\*\*", entry.split('<a id="mcpmodel-context-protocol"></a>')[1], re.M)
    assert len(terms) == 3
    for label, term in zip(terms, ("model context protocol", "mcp server", "connector")):
        assert term in label.lower()
    labs, reference = practice.split('<a id="reference"></a>')
    steps = [labs.index(f'<a id="{anchor}"></a>') for anchor in ("connect-recipes", "before-you-connect", "choose-extension", "track-a-check")]
    assert steps == sorted(steps)
    assert f"](../tracks/cli/code-and-test{page.name.removeprefix('05-claude-code-ecosystem')})" in labs.split('<a id="track-a-check"></a>')[1]
    basics, advanced = reference.split('<a id="track-b-start"></a>')
    assert basics.count('class="reader-core-terms"') == 1
    assert '<a id="stage5-terms"></a>' in basics
    assert f"]({shared.name}#harness)" in basics
    assert "(#connect-recipes)" in basics and "(#before-you-connect)" in basics
    assert "(#stage5-terms)" in advanced.split("### 5.6")[0]
    assert "docs-finder" in advanced.split("### 5.6")[0]
    assert advanced.count('data-field="rating"') == 36


@pytest.mark.parametrize("page", PAGES)
def test_reference_compares_mainstream_assistants_before_the_claude_code_detail(page: Path) -> None:
    reference = page.read_text(encoding="utf-8").split('<a id="reference"></a>', 1)[1]
    section = reference.split('<a id="ecosystems"></a>', 1)[1].split('<a id="stage5-terms"></a>', 1)[0]
    assert "<details" not in section
    rows = re.findall(
        r'<tr><td><strong><img class="aaz-brand-icon" [^>]*> (.*?)</strong></td>(.*?)</tr>', section
    )
    hosts = {
        "Claude Code": {"code.claude.com"},
        "Codex": {"developers.openai.com", "learn.chatgpt.com"},
        "Antigravity": {"antigravity.google"},
        "Grok Build": {"docs.grok.com"},
        "GitHub Copilot": {"docs.github.com"},
    }
    assert len(rows) == len(hosts)
    for (name, cells), (label, official) in zip(rows, hosts.items()):
        assert name.startswith(label)
        links = re.findall(r'href="https://([^/"]+)/', cells)
        # Helpers, the standout feature, plugins and hooks each go to the vendor's own docs.
        assert len(links) == 4 and set(links) <= official
    for feature in ("Skydive", "/swarm", "/multitask", "/fleet", "Dynamic workflows"):
        assert feature in section
    # Say what is still a preview, what sees the whole desktop, and how this was checked.
    preview, desktop, untested = {
        "": ("`/swarm` 是預覽版", "看得到整個桌面", "沒有實測"),
        ".en": ("`/swarm` is a preview", "sees your whole desktop", "not tested"),
        ".zh-Hans": ("`/swarm` 是预览版", "看得到整个桌面", "没有实测"),
    }[page.name.removeprefix("05-claude-code-ecosystem").removesuffix(".md")]
    assert preview in section and desktop in section
    assert "2026-12-22 UTC" in section and untested in section


@pytest.mark.parametrize("page", PAGES)
def test_first_reading_and_recommended_project_stay_visible(page: Path) -> None:
    text = page.read_text(encoding="utf-8")

    reading = text[text.index(REQUIRED_READING_HEADINGS[page]) : text.index("## 🛠")]
    assert "https://modelcontextprotocol.io/docs/develop/connect-local-servers" in reading
    suffix = page.name.removeprefix("05-claude-code-ecosystem")
    assert f"](../resources/agent-security{suffix})" in reading
    # B3 sends Track B readers there. They skip the C4 exercise, so what it checks is marked.
    parts = (ROOT / f"resources/agent-security{suffix}").read_text(encoding="utf-8").strip().split("\n## ")
    track = {".md": "路線 C", ".en.md": "Track C", ".zh-Hans.md": "路线 C"}[suffix]
    for goals_or_checklist in (parts[1], parts[-1]):
        assert f"**{track}**" in goals_or_checklist.strip().splitlines()[-1]
    reference = text.split('<a id="reference"></a>', 1)[1]
    assert "[Claude Code quickstart](https://code.claude.com/docs/en/quickstart)" in reference
    assert "[How Claude remembers your project](https://code.claude.com/docs/en/memory)" in reference

    projects = reference[reference.index(PROJECT_HEADINGS[page]) :]
    assert "tool-calling-tutor" in projects
    assert "anthropics/claude-code" in projects


@pytest.mark.parametrize("page", PAGES)
def test_ledger_connection_is_pinned_read_only_and_proven_by_a_refusal(page: Path) -> None:
    labs = page.read_text(encoding="utf-8").split('<a id="connect-recipes"></a>', 1)[1]
    labs, questions = labs.split('<a id="before-you-connect"></a>', 1)
    server, claude = re.findall(r"```bash\n(.*?)\n```", labs, re.S)
    command = shlex.split(server)
    assert command[:2] == ["npx", "-y"] and command[3:5] == ["--read-only", "--confine-roots"]
    assert re.fullmatch(r"@modelcontextprotocol/server-filesystem@\d+\.\d+\.\d+", command[2])
    assert len(command) == 6
    # Every way to add the server must carry the same limits.
    assert claude == f"claude mcp add ledger-bills -- {server}"
    config = json.loads(_fence_containing(labs, '"mcpServers"', "json"))["mcpServers"]["ledger-bills"]
    assert [config["command"], *config["args"]] == command
    for cli in ("claude", "codex", "copilot", "agy"):
        assert f"`{cli} mcp add ledger-bills -- …` | `{cli} mcp remove ledger-bills`" in labs
    assert "`gemini mcp add ledger-bills …` | `gemini mcp remove ledger-bills`" in labs

    visible = re.sub(r"<details\b.*?</details>", "", labs, flags=re.S)
    headers, prompt, tree, tools, read, refused = re.findall(r"```text\n(.*?)\n```", visible, re.S)
    assert "│   ├── A.csv" in tree and "│   └── B.csv" in tree and "\n└── private.txt" in tree
    assert prompt.strip() and prompt != headers
    assert headers.splitlines() == ["A: id,date,name,amount", "B: date,name,amount,id"]
    result, = re.findall(r"```text\n(.*?)\n```", labs.split("`Access denied`", 1)[1], re.S)
    assert re.findall(r"\d+", result) == ["01", "60", "02", "120", "180"]
    assert all(name in read for name in ("A.csv", "B.csv")) and "demo/private.txt" in refused
    assert all("ledger-bills" in text for text in (tools, read, refused))
    assert "git restore" not in labs
    steps = [labs.index(step) for step in (claude, tools, read, refused, "`Access denied`")]
    assert steps == sorted(steps)

    card, warning = questions.split("```text\n", 1)[1].split("\n```", 1)
    assert re.findall(r"^(\d)\. ", card, re.M) == list("12345")
    data_only = {PAGES[0]: "只是資料。**", PAGES[1]: "is only data.**", PAGES[2]: "只是资料。**"}[page]
    assert data_only in warning.split('<a id="choose-extension"></a>', 1)[0]


@pytest.mark.parametrize("page", PAGES)
def test_b3_builds_on_the_skill_saved_in_b2(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    suffix = page.name.removeprefix("05-claude-code-ecosystem")
    entry = text.split("## 🚪", 1)[1].split("<details", 1)[0]
    assert f"](../tracks/cli/A2-cli-workflow{suffix})" in entry and "Skill" in entry and "check-ledger" in entry
    lesson = (ROOT / f"tracks/cli/A2-cli-workflow{suffix}").read_text(encoding="utf-8")
    skill = lesson.split('<a id="cli-6"></a>', 1)[1].split('<a id="cli-8"></a>', 1)[0]
    card = _fence_containing(skill, "name: share-check", "markdown")
    assert "README.txt" in card and "git status --short" in card
    # A new chat has to find the Skill from its description, not from its name.
    question = _fence_after(skill, "**③", "text")
    assert "share-check" not in question and "menu.txt" not in question


@pytest.mark.parametrize("page", HOOK_PAGES)
def test_hook_log_is_distinct_from_a_real_write(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    lab = text.split("`.claude/hooks/log-tool.py`", 1)[1].split("</details>", 1)[0]
    assert '`"python3"`' in lab.split("```json", 1)[0]
    assert lab.index('"PreToolUse"') < lab.index("`/hooks`") < lab.index("`hook-demo.txt`")
    # A logged request does not prove that the file was written.
    result = next(line for line in lab.splitlines() if line.startswith("- ") and "`events.jsonl`" in line)
    assert "`Write`" in result
    assert result.index("`events.jsonl`") < result.index("`hook-demo.txt`") < result.index("`OK`")
    assert "`2`" in lab and "https://code.claude.com/docs/en/hooks" in lab


@pytest.mark.parametrize("page", HOOK_PAGES)
def test_commit_check_is_proven_by_breaking_the_program(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    lab = text.split('<a id="harness"></a>', 1)[1].split("<details", 1)[0]
    assert _fence_after(lab, "`pre-commit`", "sh") == "#!/bin/sh\npython -m unittest"
    steps = (
        "git config core.hooksPath hooks", "chmod +x hooks/pre-commit", "`oops`",
        'git commit -am "Break it"', "`FAILED (errors=1)`", "git restore shopping.py", "git add hooks",
    )
    positions = [lab.index(step) for step in steps]
    assert positions == sorted(positions)
