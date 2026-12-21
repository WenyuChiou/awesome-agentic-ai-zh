"""Model-lifecycle teaching, locale, and progressive-disclosure contracts."""

from __future__ import annotations

import hashlib
import re
from pathlib import Path

import pytest

from test_first_use_acronyms import assert_first_reader_expansion, training_reader_view


ROOT = Path(__file__).resolve().parents[1]
STAGE1 = {
    "zh-TW": ROOT / "stages/01-llm-basics.md",
    "en": ROOT / "stages/01-llm-basics.en.md",
    "zh-Hans": ROOT / "stages/01-llm-basics.zh-Hans.md",
}
GUIDES = {
    "zh-TW": ROOT / "resources/model-training-guide.md",
    "en": ROOT / "resources/model-training-guide.en.md",
    "zh-Hans": ROOT / "resources/model-training-guide.zh-Hans.md",
}
STAGE6 = {
    "zh-TW": ROOT / "stages/06-memory-rag.md",
    "en": ROOT / "stages/06-memory-rag.en.md",
    "zh-Hans": ROOT / "stages/06-memory-rag.zh-Hans.md",
}
IMAGE_NAMES = {
    "zh-TW": "model-lifecycle-to-agent.png",
    "en": "model-lifecycle-to-agent.en.png",
    "zh-Hans": "model-lifecycle-to-agent.zh-Hans.png",
}
LIFECYCLE_TERMS = (
    "Pre-training",
    "Base Model",
    "Post-training",
    "Instruct Model",
    "Inference",
)
ADAPTATION_TERMS = (
    "SFT",
    "DPO",
    "RLHF",
    "GRPO",
    "PEFT",
    "LoRA",
    "Distillation",
    "Quantization",
)
TRAINING_FULL_NAMES = {
    "SFT": "Supervised Fine-Tuning",
    "DPO": "Direct Preference Optimization",
    "RLHF": "Reinforcement Learning from Human Feedback",
    "RL": "Reinforcement Learning",
    "GRPO": "Group Relative Policy Optimization",
    "PEFT": "Parameter-Efficient Fine-Tuning",
    "LoRA": "Low-Rank Adaptation",
}
OFFICIAL_URLS = (
    "https://openai.com/policies/how-chatgpt-and-our-foundation-models-are-developed/",
    "https://developers.google.com/machine-learning/crash-course/llm/tuning",
    "https://openai.com/index/introducing-gpt-oss/",
    "https://huggingface.co/docs/trl/quickstart",
    "https://huggingface.co/docs/peft/main/methods/overview",
    "https://huggingface.co/docs/peft/main/conceptual_guides/lora",
    "https://huggingface.co/docs/transformers/main_classes/quantization",
)


def _without_details(text: str) -> str:
    return re.sub(r"<details\b[^>]*>.*?</details>", "", text, flags=re.DOTALL)


@pytest.mark.parametrize("locale,page", STAGE1.items())
def test_stage1_keeps_the_model_lifecycle_visible(locale: str, page: Path) -> None:
    visible = _without_details(page.read_text(encoding="utf-8"))
    assert "Pre-training → Base Model → Post-training → Instruct Model" in visible
    assert "Inference → Agent" not in visible
    agent, result, speaker, same_chat, context = {
        "zh-TW": ("## Agent 怎麼幫我做事？", "週二下午", "小文：", "**同一個對話**", "**上下文（Context）**"),
        "en": ("## How does an agent do work?", "Tuesday afternoon", "Wen:", "**same chat**", "**context**"),
        "zh-Hans": ("## Agent 怎样帮我做事？", "周二下午", "小文：", "**同一个对话**", "**上下文（Context）**"),
    }[locale]
    opening, concepts = visible.split("### 1. **Token", 1)
    question, follow_up, reply = re.findall(r"```text\n(.*?)\n```", opening, re.S)
    name = speaker[:-1]  # Drop the colon after the sender’s name.
    assert name in question and speaker not in question
    assert name in follow_up
    assert speaker in reply and result in " ".join(reply.split())
    assert opening.index(follow_up) < opening.index(same_chat) < opening.index(reply) < opening.index(context)
    assert concepts.index("**Pre-training") < concepts.index(agent)
    before_agent, after_agent = visible.split(agent, 1)
    assert result in before_agent and result in after_agent
    assert "**Inference" in before_agent
    assert after_agent.index("**Model + Harness**") < after_agent.index(IMAGE_NAMES[locale])
    for term in ("Pre-training", "Post-training", "Fine-tuning", "Inference"):
        assert f"**{term}" in visible
    assert IMAGE_NAMES[locale] in visible
    assert "model-training-guide" in visible
    assert OFFICIAL_URLS[0] in visible and OFFICIAL_URLS[1] in visible


@pytest.mark.parametrize("locale,page", STAGE1.items())
def test_temperature_prompt_stands_alone_in_a_new_chat(locale: str, page: Path) -> None:
    senders, common_time, other_time, question_mark = {
        "zh-TW": (("小安：", "小美：", "小文："), "週二下午", "週三上午", "？"),
        "zh-Hans": (("小安：", "小美：", "小文："), "周二下午", "周三上午", "？"),
        "en": (("An:", "Mei:", "Wen:"), "Tuesday afternoon", "Wednesday morning", "?"),
    }[locale]
    visible = _without_details(page.read_text(encoding="utf-8"))
    section = visible.split("### 3. **Temperature", 1)[1].split("\n## ", 1)[0]
    prompts = re.findall(r"^```text\n(.*?)\n```$", section, re.M | re.S)
    assert len(prompts) == 1, "Keep the three messages and question in one visible copy block"
    messages, question = prompts[0].split("\n\n", 1)
    assert question_mark in question
    instruction = {"zh-TW": "一句話", "zh-Hans": "一句话", "en": "one sentence"}[locale]
    assert instruction in question
    for sender in senders:
        assert sender in messages
    an, mei, wen = (messages.index(sender) for sender in senders)
    assert an < mei < wen
    assert other_time in " ".join(messages[mei:wen].split())
    for message in (messages[an:mei], messages[mei:wen], messages[wen:]):
        assert common_time in " ".join(message.split())


@pytest.mark.parametrize("locale,page", STAGE1.items())
def test_inference_changes_only_wens_message(locale: str, page: Path) -> None:
    sender, busy, wed, follow_up = {
        "zh-TW": ("小文：", "有課", "週三上午", "小安"),
        "zh-Hans": ("小文：", "有课", "周三上午", "小安"),
        "en": ("Wen:", "class", "Wednesday morning", "An"),
    }[locale]
    text = _without_details(page.read_text(encoding="utf-8"))
    temperature, lesson = text.split("### 3. **Temperature", 1)[1].split("\n## ", 1)
    lesson = lesson.split("\n## ", 1)[0]
    assert re.findall(r"<!-- model-view:(.*?) -->", lesson) == ["1-3", "4-5", "6"]
    original = re.search(r"```text\n(.*?)\n```", temperature, re.S).group(1)
    (prompt,) = re.findall(r"```text\n(.*?)\n```", lesson, re.S)
    messages, question = prompt.split("\n\n", 1)
    assert question == original.split("\n\n", 1)[1]
    assert messages.count(sender) == 1
    assert messages.split(sender)[0] == original.split(sender)[0]
    reply = " ".join(messages.split(sender)[1].split())
    tuesday = {"zh-TW": "週二下午", "zh-Hans": "周二下午", "en": "Tuesday afternoon"}[locale]
    assert all(term in reply for term in (tuesday, busy, wed))
    assert "?" in question or "？" in question
    assert lesson.index("**Inference") < lesson.index(prompt)
    answer = re.search(r"^> (.+)$", lesson.split(prompt)[1], re.M).group(1)
    assert wed in answer and follow_up in answer
    for term in ("SFT", "DPO", "RL", "RLHF"):
        assert re.search(rf"\b{term}\b", lesson)
    assert lesson.count("model-training-guide") == 1
    assert page.read_text(encoding="utf-8").count('class="model-training-options"') == 1


@pytest.mark.parametrize("locale,page", STAGE1.items())
def test_agent_and_summary_can_be_tried_without_an_account_key(locale: str, page: Path) -> None:
    wed, an, confirmed, simulated, tools, cue, old_id = {
        "zh-TW": ("週三上午", "小安", "答應", "模擬", "不要使用工具", "第 4 格", "第一次練習怎麼開始"),
        "zh-Hans": ("周三上午", "小安", "答应", "模拟", "不要使用工具", "第 4 格", "第一次练习怎样开始"),
        "en": ("Wednesday morning", "An", "agreed", "mock", "no tools", "panel 4", "how-do-i-start-the-first-exercise"),
    }[locale]
    visible = _without_details(page.read_text(encoding="utf-8"))
    intro, body = visible.split("## 📌", 1)
    chat_prompts = re.findall(r"```text\n(.*?)\n```", body.split("## 🚪", 1)[0], re.S)
    assert len(chat_prompts) == 6
    for prompt in chat_prompts:
        # Stage 1 checks the evidence. Asking the assistant to write a message belongs in Stage 2.
        assert not re.search(r"草稿|寫句話|写句话|draft|write a question", prompt, re.I)
        # GitHub's code blocks leave about 23 Latin or 13 CJK characters at 320 px.
        assert all(len(line) <= (23 if locale == "en" else 13) for line in prompt.splitlines())
    brain = {"zh-TW": "大腦", "zh-Hans": "大脑", "en": "brain"}[locale]
    assert "Stage 0" in intro and brain in intro
    explanation, rest = body.split("**Model + Harness**", 1)[1].split(IMAGE_NAMES[locale], 1)
    guide, image_alt = explanation.rsplit("\n\n", 1)
    assert image_alt.startswith("![") and cue in guide.rsplit("\n\n", 1)[-1]
    assert "RAG" in explanation
    chat, code = rest.split(f'<a id="{old_id}"', 1)
    (calendar,) = re.findall(r"```text\n(.*?)\n```", chat, re.S)
    calendar = " ".join(calendar.split())
    for term in (wed, an, "10", "11", confirmed, simulated, tools):
        assert term.casefold() in calendar.casefold()
    assert "02-prompt-engineering" in chat
    assert "practice-1-local" in code and "practice-1-cloud" in code
    project = rest.split("### ", 1)[1].split("Capstone", 1)[1].split("\n### ", 1)[0]
    (summary,) = re.findall(r"```text\n(.*?)\n```", project, re.S)
    assert an in summary and wed in " ".join(summary.split())
    assert project.count('rowspan="') == 5
    assert project.count("<tr>") == 18  # Header plus 17 resources.


@pytest.mark.parametrize("page", STAGE1.values())
def test_cloud_exercise_explains_the_request_count_before_the_code(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    exercise = re.split(r"^### (?:練習|练习|Exercise) 2[:：]", text, flags=re.M)[1].split("\n### ", 1)[0]
    before_code, code = exercise.split("<details", 1)
    assert "range(20)" in code
    assert "40" in before_code and "range(2)" in before_code
    comparison = re.split(r"^### (?:練習|练习|Exercise) 4[:：]", text, flags=re.M)[1].split("\n### ", 1)[0]
    assert "#user-content-practice-1-local" in comparison
    assert "04-cross-provider/" in comparison
    assert "starter.py" in comparison and "PROMPT" in comparison
    (question,) = re.findall(r"```text\n(.*?)\n```", comparison, re.S)
    assert "\n" not in question and '"' not in question  # Paste inside the Python string.


@pytest.mark.parametrize("locale,page", GUIDES.items())
def test_training_guide_keeps_terms_resources_and_completion_visible(
    locale: str, page: Path
) -> None:
    text = page.read_text(encoding="utf-8")
    visible = _without_details(text)
    for term in (
        "Pre-training",
        "Post-training",
        "Inference",
        "Agent",
        *ADAPTATION_TERMS,
    ):
        assert term in visible
    assert IMAGE_NAMES[locale] in visible
    assert all(url in visible for url in OFFICIAL_URLS)
    assert visible.count("⭐") == 29

    tables = re.findall(r"<table align=\"center\">.*?</table>", visible, flags=re.DOTALL)
    assert len(tables) == 2
    groups = re.findall(r"<tbody>(.*?)</tbody>", tables[1], flags=re.DOTALL)
    assert len(groups) == 3
    assert [len(re.findall(r"<tr>", group)) for group in groups] == [2, 2, 3]
    assert [int(value) for value in re.findall(r'rowspan="(\d+)"', tables[1])] == [2, 2, 3]

    openings = re.findall(r"^<details\b[^>]*>", text, flags=re.MULTILINE)
    assert openings == ['<details markdown="1">']
    assert not re.search(r"<details\b[^>]*\bopen\b", text)


@pytest.mark.parametrize("pages", [STAGE1, GUIDES], ids=["stage1", "training-guide"])
@pytest.mark.parametrize("locale", ["zh-TW", "en", "zh-Hans"])
@pytest.mark.parametrize("term,full_name", TRAINING_FULL_NAMES.items())
def test_audited_training_terms_expand_at_first_visible_source_mention(
    pages: dict[str, Path], locale: str, term: str, full_name: str
) -> None:
    """Guard seven manually audited terms; not a site-wide acronym recognizer."""
    text = pages[locale].read_text(encoding="utf-8")
    if pages is STAGE1:
        text = training_reader_view(text, term)
    assert_first_reader_expansion(text, term, full_name)


def test_model_lifecycle_images_are_real_distinct_locale_pngs() -> None:
    hashes = set()
    for name in IMAGE_NAMES.values():
        path = ROOT / "resources/diagrams" / name
        data = path.read_bytes()
        assert data.startswith(b"\x89PNG\r\n\x1a\n")
        assert len(data) > 100_000
        hashes.add(hashlib.sha256(data).hexdigest())
    assert len(hashes) == 3


@pytest.mark.parametrize("locale,page", STAGE6.items())
def test_stage6_routes_fine_tuning_to_the_locale_guide(locale: str, page: Path) -> None:
    suffix = {"zh-TW": "", "en": ".en", "zh-Hans": ".zh-Hans"}[locale]
    text = page.read_text(encoding="utf-8")
    assert f"../resources/model-training-guide{suffix}.md" in text


def test_freshness_markers_share_one_date_and_canonical_scope() -> None:
    stage_markers = []
    guide_markers = []
    for page in STAGE1.values():
        text = page.read_text(encoding="utf-8")
        stage_markers.extend(re.findall(r"<!-- freshness: .*? -->", text))
    for page in GUIDES.values():
        text = page.read_text(encoding="utf-8")
        guide_markers.extend(re.findall(r"<!-- freshness: .*? -->", text))

    assert len(set(stage_markers)) == 1
    assert len(set(guide_markers)) == 1
    assert "verified_on=2026-12-20" in stage_markers[0]
    assert "scope=models,pricing,availability,deprecations,model-lifecycle" in stage_markers[0]
    assert "canonical=resources/model-training-guide.md" in guide_markers[0]
    assert "verified_on=2026-12-16" in guide_markers[0]
    assert "scope=model-training,post-training,adaptation,compression,inference" in guide_markers[0]


@pytest.mark.parametrize("locale", GUIDES)
def test_guide_explains_the_journey_before_the_diagram(locale):
    text = GUIDES[locale].read_text(encoding="utf8")
    diagram = text.index(IMAGE_NAMES[locale])
    assert text.index("Pre-training") < text.index("Post-training") < text.index("Inference") < diagram
    for term in ("Base Model", "Instruct Model", "Harness", "SFT", "DPO", "RLHF", "RAG"):
        assert term in text[:diagram]
    assert text.rfind("<small>") > text.rfind("</table>")
