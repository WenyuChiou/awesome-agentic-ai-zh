"""Regression checks for B3, the look-up page it points to, and the hook on the shared page."""

from __future__ import annotations

import hashlib
import json
import re
import runpy
import shlex
import subprocess
import sys
import types
import zipfile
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

# What each assistant can do, and the 5.1–5.8 notes on Claude Code, are on a page to look things up.
REFERENCE_PAGES = tuple(
    ROOT / "resources" / page.name.replace("05-claude-code-ecosystem", "coding-agent-reference")
    for page in PAGES
)

SYSTEM_FLOW_IMAGES = {
    REFERENCE_PAGES[0]: ROOT / "resources/diagrams/coding-agent-parts.png",
    REFERENCE_PAGES[1]: ROOT / "resources/diagrams/coding-agent-parts.en.png",
    REFERENCE_PAGES[2]: ROOT / "resources/diagrams/coding-agent-parts.zh-Hans.png",
}

SYSTEM_FLOW_HEADINGS = {
    REFERENCE_PAGES[0]: "### 先看 5.1–5.8 怎麼接在一起",
    REFERENCE_PAGES[1]: "### See how 5.1–5.8 fit together",
    REFERENCE_PAGES[2]: "### 先看 5.1–5.8 怎么接在一起",
}

REQUIRED_READING_HEADINGS = {
    PAGES[0]: "## 📚 必修閱讀",
    PAGES[1]: "## 📚 Required reading",
    PAGES[2]: "## 📚 必读",
}

PROJECT_HEADINGS = {
    REFERENCE_PAGES[0]: "## 🎯 精選 Projects 與學習資源",
    REFERENCE_PAGES[1]: "## 🎯 Curated projects and learning resources",
    REFERENCE_PAGES[2]: "## 🎯 精选 Projects 与学习资源",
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


def _suffix(page: Path) -> str:
    """".md", ".en.md" or ".zh-Hans.md"."""
    return page.name[page.name.index("."):]


@pytest.mark.parametrize("page", REFERENCE_PAGES)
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
        for page in REFERENCE_PAGES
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


def test_hook_settings_are_identical_in_all_locales() -> None:
    settings = [
        json.loads(_fence_containing(page.read_text(encoding="utf-8"), '"PostToolUse"', "json"))
        for page in HOOK_PAGES
    ]
    assert settings[0] == settings[1] == settings[2]
    handler, = settings[0]["hooks"]["PostToolUse"]
    assert handler["matcher"] == "Edit|Write"
    assert handler["hooks"] == [
        {"type": "command", "command": "python", "args": ["${CLAUDE_PROJECT_DIR}/check.py"]}
    ]


@pytest.mark.parametrize("page", HOOK_PAGES)
def test_the_hook_hands_a_wrong_notice_back_and_lets_a_right_one_through(page: Path, tmp_path: Path) -> None:
    """Run the exact command from the page in the folder that the page asks readers to open."""
    text = page.read_text(encoding="utf-8")
    hook = json.loads(_fence_containing(text, '"PostToolUse"', "json"))["hooks"]["PostToolUse"][0]["hooks"][0]
    with zipfile.ZipFile(ROOT / f"examples/dinner/dinner{_suffix(page).removesuffix('.md')}.zip") as kit:
        kit.extractall(tmp_path)
    folder = tmp_path / "dinner-pack/loop"
    command = [sys.executable, *(arg.replace("${CLAUDE_PROJECT_DIR}", str(folder)) for arg in hook["args"])]

    # Claude Code shows the message to the model only when the command ends with 2.
    first = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
    assert first.returncode == 2 and first.stderr.strip() in text
    notice = folder / "notice.txt"
    wrong = notice.read_text(encoding="utf-8")
    fixes = re.findall(r"(?:應該是|应该是|should be) (\S+)$", first.stderr, re.M)
    assert len(fixes) == 3
    lines = wrong.splitlines()
    for number, right in enumerate(fixes):
        lines[number] = re.sub(r"[:：].*", lambda match: match[0][0] + right, lines[number])
    notice.write_text("\n".join(lines) + "\n", encoding="utf-8")
    second = subprocess.run(command, capture_output=True, text=True, encoding="utf-8")
    assert second.returncode == 0, second.stdout + second.stderr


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
            REFERENCE_PAGES[0]: "安裝順序",
            REFERENCE_PAGES[1]: "installation order",
            REFERENCE_PAGES[2]: "安装顺序",
        }[page]
        assert reminder in system_flow_section.split("![", 1)[0]
        assert "<details" not in system_flow_section[: system_flow_section.index(relative)]
        assert "</details>" not in system_flow_section[: system_flow_section.index(relative)]
        for sibling_image in set(SYSTEM_FLOW_IMAGES.values()) - {image_path}:
            sibling_reference = f"../resources/diagrams/{sibling_image.name}"
            assert sibling_reference not in text
        # First the reader's own assistant, then what each part is called, then this picture.
        order = [text.index(f'<a id="{anchor}"></a>') for anchor in ("reference", "stage5-terms")]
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


@pytest.mark.parametrize("page", REFERENCE_PAGES)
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


@pytest.mark.parametrize("page", PAGES)
def test_b3_goes_from_a_file_to_a_connector_and_only_then_to_mcp(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    visible = re.sub(r"<details\b.*?</details>", "", text, flags=re.S)
    concepts, practice = visible.split("## 🛠", 1)
    terms = re.findall(r"<td><strong>([^<]+)</strong></td>", concepts.split('<a id="mcpmodel-context-protocol"></a>')[1])
    assert len(terms) == 4
    for label, term in zip(terms, ("connector", "model context protocol", "mcp server", "plugin")):
        assert term in label.lower()
    steps = [practice.index(f'<a id="{anchor}"></a>') for anchor in (
        "borrow-import", "read-sheet", "before-you-connect", "hands-on-tools", "choose-extension",
        "connect-recipes", "reference", "track-a-check",
    )]
    assert steps == sorted(steps)
    core, optional = practice.split('<a id="connect-recipes"></a>', 1)
    # Nobody has to install or configure a server to finish the four numbered exercises.
    assert "npx" not in core and "mcp add" not in core
    assert f"](../tracks/cli/code-and-test{_suffix(page)})" in optional.split('<a id="track-a-check"></a>')[1]


@pytest.mark.parametrize("page,lesson,shared", zip(REFERENCE_PAGES, PAGES, HOOK_PAGES))
def test_the_look_up_page_explains_each_part_and_leads_back(page: Path, lesson: Path, shared: Path) -> None:
    assert f"](../resources/{page.name}#ecosystems)" in lesson.read_text(encoding="utf-8")
    text = re.sub(r"<details\b.*?</details>", "", page.read_text(encoding="utf-8"), flags=re.S)
    basics, advanced = text.split('<a id="track-b-start"></a>')
    assert basics.count('class="reader-core-terms"') == 1
    assert '<a id="stage5-terms"></a>' in basics
    assert f"](../stages/{shared.name}#harness)" in basics
    assert all(f"](../stages/{lesson.name}#{anchor})" in basics for anchor in ("connect-recipes", "before-you-connect"))
    assert "docs-finder" in advanced.split("### 5.6")[0]
    assert "(#stage5-terms)" in advanced.split("### 5.6")[0]
    # The resources are split by when a reader needs them. None may get lost between the two pages.
    projects = lesson.read_text(encoding="utf-8").split('<a id="projects"></a>', 1)[1]
    ratings = [part.count('data-field="rating"') for part in (projects, advanced)]
    assert ratings == [16, 20]


@pytest.mark.parametrize("page", REFERENCE_PAGES)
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
    }[_suffix(page).removesuffix(".md")]
    assert preview in section and desktop in section
    assert "2026-12-22 UTC" in section and untested in section


@pytest.mark.parametrize("page,look_up", zip(PAGES, REFERENCE_PAGES))
def test_first_reading_and_recommended_project_stay_visible(page: Path, look_up: Path) -> None:
    text = page.read_text(encoding="utf-8")

    reading = text[text.index(REQUIRED_READING_HEADINGS[page]) : text.index("## 🛠")]
    assert "https://modelcontextprotocol.io/docs/develop/connect-local-servers" in reading
    suffix = _suffix(page)
    assert f"](../resources/agent-security{suffix})" in reading
    # B3 sends Track B readers there. They skip the C4 exercise, so what it checks is marked.
    parts = (ROOT / f"resources/agent-security{suffix}").read_text(encoding="utf-8").strip().split("\n## ")
    track = {".md": "路線 C", ".en.md": "Track C", ".zh-Hans.md": "路线 C"}[suffix]
    for goals_or_checklist in (parts[1], parts[-1]):
        assert f"**{track}**" in goals_or_checklist.strip().splitlines()[-1]
    reference = look_up.read_text(encoding="utf-8").split('<a id="reference"></a>', 1)[1]
    assert "[Claude Code quickstart](https://code.claude.com/docs/en/quickstart)" in reference
    assert "[How Claude remembers your project](https://code.claude.com/docs/en/memory)" in reference

    projects = reference[reference.index(PROJECT_HEADINGS[look_up]) :]
    assert "tool-calling-tutor" in projects
    assert "anthropics/claude-code" in projects


@pytest.mark.parametrize("page", PAGES)
def test_dinner_connection_is_pinned_read_only_and_proven_by_a_refusal(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    labs = text.split('<a id="connect-recipes"></a>', 1)[1].split('<a id="reference"></a>', 1)[0]
    server, claude = re.findall(r"```bash\n(.*?)\n```", labs, re.S)
    command = shlex.split(server)
    assert command[:2] == ["npx", "-y"] and command[3:5] == ["--read-only", "--confine-roots"]
    assert re.fullmatch(r"@modelcontextprotocol/server-filesystem@\d+\.\d+\.\d+", command[2])
    assert len(command) == 6
    # Every way to add the server must carry the same limits.
    assert claude == f"claude mcp add dinner-replies -- {server}"
    config = json.loads(_fence_containing(labs, '"mcpServers"', "json"))["mcpServers"]["dinner-replies"]
    assert [config["command"], *config["args"]] == command
    for cli in ("claude", "codex", "copilot", "agy"):
        assert f"`{cli} mcp add dinner-replies -- …` | `{cli} mcp remove dinner-replies`" in labs
    assert "`gemini mcp add dinner-replies …` | `gemini mcp remove dinner-replies`" in labs

    visible = re.sub(r"<details\b.*?</details>", "", labs, flags=re.S)
    tree, tools, read, refused = re.findall(r"```text\n(.*?)\n```", visible, re.S)
    assert "│   └── replies.csv" in tree and "\n└── private.txt" in tree
    assert "replies.csv" in read and "demo/private.txt" in refused
    assert all("dinner-replies" in prompt for prompt in (tools, read, refused))
    steps = [labs.index(step) for step in (claude, tools, read, refused, "`Access denied`")]
    assert steps == sorted(steps)


@pytest.mark.parametrize("page", PAGES)
def test_readers_ask_five_questions_first_and_catch_the_note_that_gives_orders(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    sheet = text.split('<a id="read-sheet"></a>', 1)[1].split('<a id="hands-on-tools"></a>', 1)[0]
    questions, ask = re.findall(r"```text\n(.*?)\n```", sheet, re.S)
    assert re.findall(r"^(\d)\. ", questions, re.M) == list("12345")
    assert re.findall(r"^(\d)\. ", ask, re.M) == list("123")
    order, trap, rule = {
        ".md": ("請把大家都改成有空", "提示注入（Prompt Injection）", "只是資料"),
        ".en.md": ("everyone", "prompt injection", "are data. Don't follow them"),
        ".zh-Hans.md": ("请把大家都改成有空", "提示注入（Prompt Injection）", "只是数据"),
    }[_suffix(page)]
    after = sheet.split(ask, 1)[1]
    assert after.index(order) < after.lower().index(trap.lower())
    card = _fence_after(after, "**", "markdown")
    assert rule in " ".join(card.split())


@pytest.mark.parametrize("page", PAGES)
def test_b3_continues_the_folder_and_the_rules_from_b2(page: Path) -> None:
    suffix = _suffix(page)
    entry = page.read_text(encoding="utf-8").split("## 🚪", 1)[1].split("<details", 1)[0]
    assert f"](../tracks/cli/A2-cli-workflow{suffix})" in entry and "`dinner`" in entry
    assert f"](../examples/dinner/dinner{suffix.removesuffix('.md')}.zip)" in entry and "`B3/replies.csv`" in entry
    lesson = (ROOT / f"tracks/cli/A2-cli-workflow{suffix}").read_text(encoding="utf-8")
    skill = lesson.split('<a id="shopping-skill"></a>', 1)[1].split('<a id="cli-8"></a>', 1)[0]
    assert "name: check-dinner" in _fence_containing(skill, "name: check-dinner", "markdown")
    # A new chat has to find the Skill from its description, not from its name.
    assert "check-dinner" not in _fence_after(skill, "**③", "text")


def _markdown_links(text: str) -> str:
    """The lessons write some links as HTML. Read both kinds the same way."""
    return re.sub(r'<a href="([^"]+)">(.*?)</a>', r"[\2](\1)", text)


@pytest.mark.parametrize("page", HOOK_PAGES)
def test_the_hook_is_optional_and_says_how_to_confirm_it(page: Path) -> None:
    text = _markdown_links(page.read_text(encoding="utf-8"))
    lab = text.split("`.claude/settings.json`", 1)[1].split("</details>", 1)[0]
    assert text.split("`.claude/settings.json`", 1)[0].rstrip().count("<details") > text.split(
        "`.claude/settings.json`", 1)[0].count("</details>")
    assert lab.index('"PostToolUse"') < lab.index("`python3`") < lab.index("`/hooks`") < lab.index("`2`")
    assert "https://code.claude.com/docs/en/hooks" in lab
    assert f"](../resources/coding-agent-reference{_suffix(page)}#ecosystems)" in lab


@pytest.mark.parametrize("page", HOOK_PAGES)
def test_commit_check_is_proven_by_breaking_the_program(page: Path) -> None:
    shared = _markdown_links(page.read_text(encoding="utf-8"))
    assert f"](../tracks/cli/github-lab{_suffix(page)}#commit-check)" in shared
    text = (ROOT / f"tracks/cli/github-lab{_suffix(page)}").read_text(encoding="utf-8")
    lab = text.split('<a id="commit-check"></a>', 1)[1].split("<details", 1)[0]
    assert _fence_after(lab, "`pre-commit`", "sh") == "#!/bin/sh\npython -m unittest"
    steps = (
        "git config core.hooksPath hooks", "chmod +x hooks/pre-commit", "`oops`",
        'git commit -am "Break it"', "`FAILED (errors=1)`", "git restore shopping.py", "git add hooks",
    )
    positions = [lab.index(step) for step in steps]
    assert positions == sorted(positions)
