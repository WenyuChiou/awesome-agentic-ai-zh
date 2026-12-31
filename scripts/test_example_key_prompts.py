"""Regression checks for copyable commands in the cloud exercises."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
KEY = r"(?:[A-Z_]+_API_KEY|LANGFUSE_(?:SECRET|PUBLIC)_KEY)"


def _guides():
    # Only inspect teaching files. Local virtual environments may live beside them.
    for pattern in (
        "stages/*.md",
        "walkthroughs/*.md",
        "examples/README*.md",
        "examples/stage-*/*/README*.md",
        "examples/stage-*/*/starter*.py",
        "examples/capstone/quotation-review/builder/README*.md",
    ):
        yield from ROOT.glob(pattern)


def test_no_key_values_in_shell_or_docker_commands():
    problems = []
    for page in _guides():
        for number, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
            literal = re.search(rf"(?:\bexport\s+|-e\s+|--env\s+){KEY}\s*=", line)
            assignment = re.search(rf"\$env:{KEY}\s*=(.*)", line, re.I)
            if literal or (assignment and not re.search(
                r"Read-Host\b.*-(?:AsSecureString|MaskInput)\b", assignment[1], re.I
            )):
                problems.append(f"{page.relative_to(ROOT)}:{number}")
    assert not problems, "Check key prompts in " + ", ".join(problems)


def test_cloud_exercises_show_matching_hidden_prompts_in_both_shells():
    for page in EXAMPLES.glob("stage-*/*/README*.md"):
        text = page.read_text(encoding="utf-8")
        keys = set(re.findall(rf"(?:\$env:|\bexport\s+)({KEY})\b", text))
        if page.parent.name == "04-cross-provider":
            assert keys == {"ANTHROPIC_API_KEY", "GOOGLE_API_KEY", "OPENAI_API_KEY"}, page
        elif page.parent.name == "01-embeddings":
            assert keys == {"OPENAI_API_KEY"}, page
        elif any(page.parent.glob("starter*anthropic.py")) and page.parent.name not in {
            "02-vector-db",
            "03-chunking-comparison",
        }:
            assert "ANTHROPIC_API_KEY" in keys, page
        for key in keys:
            assert re.search(rf"read -r -s .+ {key}\s*&& export {key}\b", text), page
            assert re.search(rf"\$env:{key}\s*=.*Read-Host.*-AsSecureString", text), page


def test_key_guide_keeps_setup_visible_and_links_localized():
    for suffix in (".md", ".zh-Hans.md", ".en.md"):
        guide = EXAMPLES / ("README" + suffix)
        before, marker, after = guide.read_text(encoding="utf-8").partition('<a id="cloud-key">')
        assert marker and before.count("<details") == before.count("</details>"), guide
        setup = after.split("<details", 1)[0]
        assert "Read-Host" in setup and "-AsSecureString" in setup, guide
        assert "read -r -s" in setup and "export ANTHROPIC_API_KEY" in setup, guide
        for stem in (
            "stages/01-llm-basics",
            "stages/03-tool-use-and-hello-agent",
            "examples/capstone/quotation-review/builder/README",
        ):
            source = ROOT / (stem + suffix)
            targets = re.findall(r"\]\(([^)\s]+)#cloud-key\)", source.read_text(encoding="utf-8"))
            assert targets and all((source.parent / t).resolve() == guide.resolve() for t in targets), source


def test_docker_uses_environment_names_including_the_selected_langfuse_url():
    for suffix in (".md", ".zh-Hans.md", ".en.md"):
        page = ROOT / "walkthroughs" / ("build-first-agent-in-7-steps" + suffix)
        guide = page.read_text(encoding="utf-8")
        for name in (
            "ANTHROPIC_API_KEY",
            "LANGFUSE_PUBLIC_KEY",
            "LANGFUSE_SECRET_KEY",
            "LANGFUSE_BASE_URL",
        ):
            assert re.search(rf"(?m)^[ \t]+-e {name}(?=\s)", guide), (page, name)
        for name in ("ANTHROPIC_API_KEY", "LANGFUSE_PUBLIC_KEY", "LANGFUSE_SECRET_KEY"):
            assert re.search(rf"read -r -s .+ {name}\s*&& export {name}\b", guide), page
            assert re.search(rf"\$env:{name}\s*=.*Read-Host.*-AsSecureString", guide), page
        example = EXAMPLES / "stage-7" / "05-deploy" / ("README" + suffix)
        commands = example.read_text(encoding="utf-8")
        assert re.findall(r"(?m)^[ \t]+-e ANTHROPIC_API_KEY(?=\s)", commands), example


def test_c1_cost_note_covers_the_optional_exercises_and_the_model_free_one():
    for suffix in (".md", ".zh-Hans.md", ".en.md"):
        guides = list((EXAMPLES / "stage-3").glob("*/README" + suffix))
        assert len(guides) == 6
        for page in guides:
            text = page.read_text(encoding="utf-8")
            note = next((line for line in text.splitlines() if "C1" in line and "US$0" in line), "")
            optional, no_model = {
                ".md": ("選做練習", "MCP 那一題，不會呼叫模型"),
                ".zh-Hans.md": ("选做练习", "MCP 那一题，不会调用模型"),
                ".en.md": ("optional C1 exercises", "MCP server doesn’t call a model"),
            }[suffix]
            assert optional in note and no_model in note, page
