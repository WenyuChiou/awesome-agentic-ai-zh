"""Reader-visible first-use fixtures for explicitly audited terminology.

This is a bounded content regression suite, not a site-wide acronym detector or
an authority for interpreting product names, schema identifiers, or all caps.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

import markdown
import pytest
from dataclasses import dataclass, field
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
FULL_NAMES = {
    "SFT": "Supervised Fine-Tuning",
    "DPO": "Direct Preference Optimization",
    "RLHF": "Reinforcement Learning from Human Feedback",
    "RL": "Reinforcement Learning",
    "GRPO": "Group Relative Policy Optimization",
    "PEFT": "Parameter-Efficient Fine-Tuning",
    "LoRA": "Low-Rank Adaptation",
    "RAG": "Retrieval-Augmented Generation",
    "GPU": "Graphics Processing Unit",
    "LLM": "Large Language Model",
    "SDK": "Software Development Kit",
    "MCP": "Model Context Protocol",
    "API": "Application Programming Interface",
    "CRAG": "Corrective Retrieval Augmented Generation",
    "JSON": "JavaScript Object Notation",
    "CLI": "Command-Line Interface",
    "CoT": "Chain-of-Thought",
    "MRR": "Mean Reciprocal Rank",
    "nDCG": "Normalized Discounted Cumulative Gain",
    "HyDE": "Hypothetical Document Embeddings",
    "RAPTOR": "Recursive Abstractive Processing for Tree-Organized Retrieval",
}
# One standalone chapter is one context. Later glossary definitions cannot
# satisfy an earlier label; no automatic all-caps or product-name expansion.
AUDITED_PAGES = {
    "resources/model-training-guide.md": ("SFT", "DPO", "RLHF", "RL", "GRPO", "PEFT", "LoRA", "RAG", "GPU"),
    "stages/01-llm-basics.md": ("SFT", "DPO", "RLHF", "RL", "GRPO", "PEFT", "LoRA", "LLM", "RAG", "API", "SDK"),
    "resources/glossary.md": ("RLHF", "RL", "GRPO", "PEFT", "LoRA", "RAG", "MCP", "LLM", "API"),
    "stages/06-memory-rag.md": ("RAG",),
    "resources/advanced-rag.md": ("RAG", "CRAG", "LLM", "MRR", "nDCG", "HyDE", "RAPTOR"),
    "resources/first-python.md": ("API", "JSON"),
    "tracks/cli/A1-cli-intro.md": ("CLI", "API"),
    "stages/tools-and-skills.md": ("MCP",),
    "stages/05-claude-code-ecosystem.md": ("MCP",),
    "stages/03-tool-use-and-hello-agent.md": ("JSON",),
    # README is a navigation page: CLI/MCP teaching definitions remain in B1,
    # Stage 3 and the glossary. Its banner no longer carries detached term paragraphs.
    "README.md": ("JSON", "CoT", "RAG"),
}
LOCALES = ("zh-TW", "en", "zh-Hans")
HEADING_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
BLOCK_TAGS = HEADING_TAGS | {"p", "li", "td", "th", "summary"}
LANGUAGE_LINKS = re.compile(r"\s*繁體中文\s*\|\s*简体中文\s*\|\s*English\s*")


def locale_path(canonical: str, locale: str) -> Path:
    suffix = "" if locale == "zh-TW" else f".{locale}"
    return ROOT / (canonical[:-3] + suffix + ".md")


@dataclass
class _Block:
    kind: str
    parts: list[str] = field(default_factory=list)
    links: list[str] = field(default_factory=list)


class _ReaderText(HTMLParser):
    """Test-only source-order blocks; no acronym recognition or production hook."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[dict] = []
        self.blocks: list[_Block] = []
        self.nodes: list[tuple[str, int, bool]] = []
        self.in_alt = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        before_hidden = bool(self.stack and self.stack[-1]["hidden"])
        hidden = before_hidden
        if tag == "summary" and self.stack and self.stack[-1]["closed_details"]:
            hidden = self.stack[-1]["before_hidden"]
        closed_details = tag == "details" and "open" not in attributes
        hidden = hidden or closed_details or tag in {"pre", "code", "script", "style"}
        hidden = hidden or "hidden" in attributes or attributes.get("aria-hidden") == "true"
        style = str(attributes.get("style", ""))
        hidden = hidden or bool(re.search(r"(?:display\s*:\s*none|visibility\s*:\s*hidden)", style, re.I))
        block_id = None
        if tag in BLOCK_TAGS and not hidden:
            block_id = len(self.blocks)
            self.blocks.append(_Block(tag))
        if tag == "a" and not hidden:
            for frame in reversed(self.stack):
                if frame["block_id"] is not None:
                    self.blocks[frame["block_id"]].links.append(attributes.get("href") or "")
                    break
        if tag == "img":
            if not hidden:
                self.in_alt = True
                self.handle_data(str(attributes.get("alt", "")))
                self.in_alt = False
            return
        if tag in {"br", "hr", "input", "meta", "link", "source", "wbr"}:
            return
        self.stack.append({"tag": tag, "hidden": hidden, "before_hidden": before_hidden,
                           "closed_details": closed_details, "block_id": block_id})

    def handle_endtag(self, tag: str) -> None:
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index]["tag"] == tag:
                del self.stack[index:]
                break

    def handle_data(self, data: str) -> None:
        if not self.stack or self.stack[-1]["hidden"] or not data.strip():
            return
        # Attribute URLs are not data; literal URL labels are also excluded.
        if re.match(r"\s*https?://", data):
            return
        ids = [item["block_id"] for item in self.stack if item["block_id"] is not None]
        if ids:
            self.nodes.append((data, ids[-1], self.in_alt))
            for block_id in ids:
                self.blocks[block_id].parts.append(data)


def reader_blocks(text: str) -> _ReaderText:
    parser = _ReaderText()
    parser.feed(markdown.markdown(text, extensions=["extra"]))
    parser.close()
    return parser


def _token(term: str) -> re.Pattern[str]:
    return re.compile(rf"(?<![A-Za-z0-9_]){re.escape(term)}(?![A-Za-z0-9_])")


def _adjacent_name(context: str, term: str, full_name: str) -> bool:
    text = re.sub(r"\s+", " ", context).strip()
    first = _token(term).search(text)
    if first is None:
        return False
    name = re.escape(full_name)
    following = text[first.end() :]
    # Chinese teaching copy can put both names in one pair of parentheses.
    if re.search(rf"[（(]\s*{name}\s*[,，]\s*$", text[: first.start()], re.I):
        return bool(re.match(r"\s*[）)]", following))
    if re.match(rf"\s*[（(]\s*{name}(?:\s*[,，:：;；]|\s*[）)])", following, re.I):
        return True
    return bool(re.search(rf"{name}\s*[（(]\s*$", text[: first.start()], re.I))


def test_chinese_name_pair_must_be_complete_and_at_first_use() -> None:
    name = FULL_NAMES["LLM"]
    assert _adjacent_name(f"大型語言模型（{name}，LLM）", "LLM", name)
    assert not _adjacent_name(f"模型（{name}，LLM 文件）", "LLM", name)
    assert not _adjacent_name(f"LLM 和模型（{name}，LLM）", "LLM", name)


def readme_rows_open(text: str) -> str:
    """Read the README with its titled rows open. Background details stay closed."""
    return text.replace('<details class="readme-fold" markdown="1">', '<details markdown="1" open>')


def training_reader_view(text: str, term: str) -> str:
    """Open the elective for the terms taught in it, keeping other details closed."""
    marker = '<details markdown="1" class="model-training-options">'
    if term not in {"SFT", "DPO", "RL", "RLHF", "RAG", "GRPO", "PEFT", "LoRA"} or marker not in text:
        return text
    before, optional = text.split(marker, 1)
    body, after = optional.split("</details>", 1)
    if term in {"GRPO", "PEFT", "LoRA"}:
        assert not _token(term).search(before + after), f"{term} belongs in the elective only"
    return before + '<details markdown="1" open>' + body + "</details>" + after


def assert_first_reader_expansion(text: str, term: str, full_name: str) -> None:
    """Allow an unchanged heading with its immediately adjacent visible legend."""
    parsed = reader_blocks(text)
    first = next(((value, block_id, in_alt) for value, block_id, in_alt in parsed.nodes if _token(term).search(value)), None)
    assert first is not None, f"missing audited term {term}"
    _, block_id, in_alt = first
    assert not in_alt, f"{term} needs a visible learner legend, not alt alone"
    block = parsed.blocks[block_id]
    if _adjacent_name(" ".join(block.parts), term, full_name):
        return
    # A short old heading keeps its deep link. Only its immediate visible
    # paragraph can supply the name; an unrelated introduction cannot.
    if block.kind in HEADING_TAGS:
        following = parsed.blocks[block_id + 1 :]
        # Every page puts its language links under the title. They introduce nothing.
        if following and LANGUAGE_LINKS.fullmatch(" ".join(following[0].parts)):
            following = following[1:]
        if following and following[0].kind == "p" and _adjacent_name(" ".join(following[0].parts), term, full_name):
            return
    raise AssertionError(f"{term} needs its full name at its first reader encounter")


@pytest.mark.parametrize("locale", LOCALES)
@pytest.mark.parametrize("term,chapter", [
    ("API", "resources/first-python.md"),
    ("LLM", "stages/01-llm-basics.md"),
])
def test_readme_first_route_links_to_the_term_definition(locale: str, term: str, chapter: str) -> None:
    """Navigation can introduce a term only alongside its teaching chapter."""
    parsed = reader_blocks(readme_rows_open(locale_path("README.md", locale).read_text(encoding="utf-8")))
    token = re.compile(rf"(?<![A-Za-z0-9_]){term}s?(?![A-Za-z0-9_])")
    first = next(((i, alt) for value, i, alt in parsed.nodes if token.search(value)), None)
    target = locale_path(chapter, locale)
    # A page that manages without the term is easier to read. It still links to the chapter.
    links = [link for block in parsed.blocks for link in block.links]
    assert any(link.split("#")[0] == target.relative_to(ROOT).as_posix() for link in links)
    if first is not None:
        assert not first[1], f"missing visible route for {term}"
        block = parsed.blocks[first[0]]
        assert block.kind == "li" and target.relative_to(ROOT).as_posix() in block.links
    assert_first_reader_expansion(target.read_text(encoding="utf-8"), term, FULL_NAMES[term])


@pytest.mark.parametrize("locale", LOCALES)
@pytest.mark.parametrize("canonical,term", [(p, t) for p, terms in AUDITED_PAGES.items() for t in terms])
def test_audited_pages_define_first_reader_encounter(canonical: str, term: str, locale: str) -> None:
    text = locale_path(canonical, locale).read_text(encoding="utf-8")
    if canonical == "README.md":
        text = readme_rows_open(text)
    if canonical == "stages/01-llm-basics.md":
        text = training_reader_view(text, term)
    if canonical == "tracks/cli/A1-cli-intro.md":
        # Only readers without a tool open this fold. That is where API first appears.
        text = text.replace('<details markdown="1">', '<details markdown="1" open>')
        assert not any(_token("LLM").search(value) for value, *_ in reader_blocks(text).nodes)
    assert_first_reader_expansion(text, term, FULL_NAMES[term])
    if canonical == "stages/06-memory-rag.md":
        # The entry paragraph routes to depth; keep its full terminology there.
        advanced = locale_path("resources/advanced-rag.md", locale)
        stage = locale_path(canonical, locale).read_text(encoding="utf-8")
        assert f"../resources/{advanced.name}" in stage
        detail = advanced.read_text(encoding="utf-8")
        for name in ("Hybrid Search", "Reranking", "HyDE", "Multi-Query", "RAG Fusion",
                     "Contextual Retrieval", "GraphRAG", "Self-RAG", "CRAG",
                     "Adaptive RAG", "Agentic RAG", "RAPTOR", "DSPy"):
            assert name in detail, f"advanced route lost {name}"


@pytest.mark.parametrize("locale,meaning", [
    ("zh-TW", "關鍵字排名方法"),
    ("en", "keyword ranking method"),
    ("zh-Hans", "关键词排名方法"),
])
def test_advanced_rag_explains_bm25_before_combining_searches(locale: str, meaning: str) -> None:
    """BM25 needs a useful meaning, not merely an acronym expansion or late glossary."""
    text = locale_path("resources/advanced-rag.md", locale).read_text(encoding="utf-8")
    parsed = reader_blocks(text)
    first = next(block for block in parsed.blocks if _token("BM25").search(" ".join(block.parts)))
    assert meaning in " ".join(first.parts)
    visible = "\n".join(" ".join(block.parts) for block in parsed.blocks)
    assert visible.index("Embedding") < visible.index("Vector Search") < visible.index("BM25")
    assert visible.index("BM25") < visible.index("Hybrid Search") < visible.index("Reranking")
    assert "AB-123" in visible


@pytest.mark.parametrize("locale,meanings", [
    ("zh-TW", ("預訓練", "指令", "任務", "資訊", "動作", "停止")),
    ("en", ("pretrained", "instructions", "task", "information", "actions", "stopping")),
    ("zh-Hans", ("预训练", "指令", "任务", "信息", "动作", "停止")),
])
def test_model_and_agent_parts_are_explained_before_the_lifecycle_image(locale: str, meanings: tuple[str, ...]) -> None:
    text = locale_path("stages/01-llm-basics.md", locale).read_text(encoding="utf-8")
    image = re.search(r"^!\[.*?\]\(.*model-lifecycle-to-agent.*\)", text, re.M)
    assert image is not None
    expanded = training_reader_view(text, "SFT")
    parsed = reader_blocks(expanded.split(image.group(0), 1)[0])
    terms = ("Base Model", "Instruct Model", "Prompt", "Memory", "Tools", "Harness")
    for term, meaning in zip(terms, meanings):
        first = next(block for block in parsed.blocks if _token(term).search(" ".join(block.parts)))
        assert meaning in " ".join(first.parts), f"{term} needs a plain meaning before the image"


@pytest.mark.parametrize("locale,unit,given,returned", [
    ("zh-TW", "每百萬 tokens", "輸入", "輸出"),
    ("en", "per million", "input", "output"),
    ("zh-Hans", "每百万 tokens", "输入", "输出"),
])
def test_cost_formula_declares_and_converts_both_price_units(locale: str, unit: str, given: str, returned: str) -> None:
    text = locale_path("stages/03-tool-use-and-hello-agent.md", locale).read_text(encoding="utf-8")
    # The rate right below the formula says what one unit of price covers.
    formula = re.search(r"```text\n([^`]*÷ 1,000,000[^`]*)```\n\n([^\n]+)", text)
    assert formula is not None
    assert unit in formula.group(2)
    assert f"{given} tokens ÷ 1,000,000 × input price" in formula.group(1)
    assert f"{returned} tokens ÷ 1,000,000 × output price" in formula.group(1)


@pytest.mark.parametrize("text", [
    "API is an interface.\n\nAPI (Application Programming Interface) requests data.",
    "API is an interface.\n\n```text\nAPI (Application Programming Interface)\n```",
    "API is an interface.\n\n<!-- API (Application Programming Interface) -->",
    "API is an interface.\n\n<details markdown=\"1\"><summary>More</summary>\n\nAPI (Application Programming Interface)\n\n</details>",
    '<p title="API (Application Programming Interface)">API is an interface.</p>',
    "# API\n\nAn unrelated introduction.\n\nAPI (Application Programming Interface) requests data.",
    "![API shown in an image](diagram.png)\n\nAPI (Application Programming Interface) requests data.",
    "![API (Application Programming Interface)](diagram.png)",
    '<p hidden>API (Application Programming Interface)</p> API is an interface.',
    '<p aria-hidden="true">API (Application Programming Interface)</p> API is an interface.',
    '<p style="display:none">API (Application Programming Interface)</p> API is an interface.',
    '<p style="visibility:hidden">API (Application Programming Interface)</p> API is an interface.',
    '<p><span hidden>API (Application Programming Interface)</span> API is an interface.</p>',
])
def test_late_or_nonprose_definition_cannot_satisfy_first_encounter(text: str) -> None:
    with pytest.raises(AssertionError):
        assert_first_reader_expansion(text, "API", FULL_NAMES["API"])


@pytest.mark.parametrize("text,term", [
    ("# API\n\n**API (Application Programming Interface)** lets programs request data.", "API"),
    ("# API\n\n> **繁體中文** | [简体中文](x.zh-Hans.md) | [English](x.en.md)\n\nAPI (Application Programming Interface) requests data.", "API"),
    ("**API (Application Programming Interface)** lets programs request data.\n\n![API](diagram.png)", "API"),
    ("<table><tr><td>Method</td><td>GRPO (Group Relative Policy Optimization)</td><td>Compare rewards.</td></tr></table>", "GRPO"),
    ("<table><tr><td>RLHF (Reinforcement Learning from Human Feedback) / RL (Reinforcement Learning)</td></tr></table>", "RL"),
    ("<table><tr><td>PEFT (Parameter-Efficient Fine-Tuning)</td><td>Train fewer parameters.</td></tr></table>", "PEFT"),
])
def test_heading_legend_and_real_table_token_boundaries(text: str, term: str) -> None:
    assert_first_reader_expansion(text, term, FULL_NAMES[term])


# Actual image pixels were manually reviewed separately from text extraction.
# These finite position cases bind the known labels to a preceding visible
# learner legend. They do not perform OCR or claim to detect every image term.
IMAGE_LEGENDS = {
    "resources/model-training-guide.md": ("model-lifecycle-to-agent", ("SFT", "DPO", "RLHF", "RL", "RAG")),
}


@pytest.mark.parametrize("locale", LOCALES)
@pytest.mark.parametrize("canonical,term", [(p, t) for p, (_, terms) in IMAGE_LEGENDS.items() for t in terms])
def test_manually_reviewed_image_terms_have_a_visible_prior_legend(canonical: str, term: str, locale: str) -> None:
    text = locale_path(canonical, locale).read_text(encoding="utf-8")
    stem, _ = IMAGE_LEGENDS[canonical]
    image = re.search(rf"^!\[[^\n]*?\]\([^\n]*{re.escape(stem)}[^\n]*\)", text, re.M)
    assert image is not None
    before_image = text[:image.start()]
    assert_first_reader_expansion(before_image, term, FULL_NAMES[term])


@pytest.mark.parametrize("locale", LOCALES)
def test_json_schema_standard_name_is_not_split_by_an_expansion(locale: str) -> None:
    text = locale_path("stages/03-tool-use-and-hello-agent.md", locale).read_text(encoding="utf-8")
    assert "JSON Schema" in text
    assert not re.search(r"JSON\s*[（(][^\n]*?[）)]\s*Schema", text)


# Hashes bind the six manually inspected originals; they are not semantic proof.
REVIEWED_IMAGE_HASHES = {'resources/diagrams/model-lifecycle-to-agent.png': '8be9cadeecd4a46efb36c6b8d1fb8531921a6a7431c48e7205b740343e28ef89', 'resources/diagrams/model-lifecycle-to-agent.en.png': 'a47564944482b3375a8a14a9cd710beb3dc743f1d57c097e27ecd67245ad6247', 'resources/diagrams/model-lifecycle-to-agent.zh-Hans.png': 'a78c9c58ec51575e39a8dfaad65a5e30f242b1490bf1986506b91718c6647d34', 'resources/diagrams/banner.png': 'bf998e3f92d9f2c8454db9d168a1c851db585eb5812a41a99ce900b23b6c448b', 'resources/diagrams/banner.en.png': '4890e9061a55c8956dea6dea39693528427caac08bb24c8e9364b7f80f2020d7', 'resources/diagrams/banner.zh-Hans.png': 'd8806269ff02daaba71666956c5f9a6e483b957fe3707971b6f4849da3aca61a'}

@pytest.mark.parametrize("path,expected", REVIEWED_IMAGE_HASHES.items())
def test_first_image_label_inventory_stays_bound_to_reviewed_pixels(path: str, expected: str) -> None:
    assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected
