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
def test_stage1_model_basics_before_optional_work(locale: str, page: Path) -> None:
    main, elective = page.read_text(encoding="utf-8").split(
        '<details markdown="1" class="model-training-options">'
    )
    brain, rain, umbrella, hallucination, previous_anchor = {
        "zh-TW": ("大腦", "下雨", "雨傘", "幻覺", "三個核心詞"),
        "zh-Hans": ("大脑", "下雨", "雨伞", "幻觉", "三个核心词"),
        "en": ("brain", "rain", "umbrella", "hallucination", "three-core-terms"),
    }[locale]
    assert brain in main and "Large Language Model" in main
    assert main.index(rain) < main.index(umbrella) < main.index('class="reader-core-terms"')
    assert f'id="{previous_anchor}"' in main
    assert "```" not in main and "<details" not in main
    terms = main.split('class="reader-core-terms"', 1)[1].split("</table>", 1)[0]
    assert terms.count('scope="col"') == 4
    assert re.findall(r'<th scope="rowgroup" rowspan="(\d+)"', terms) == ["3", "3"]
    labels = re.findall(r"<strong>([^<]+)</strong>", terms)
    assert [label.split("（")[0] for label in labels] == [
        "Token", "Context", "Context Window", "Temperature", "Top-K", "Top-P"
    ]
    assert "90%" in terms and "0.9" in terms
    assert main.index(hallucination) < main.index("#user-content-model-reference")
    next_page = page.name.replace("01-llm-basics", "02-prompt-engineering")
    assert next_page in main and next_page in elective.split("</details>", 1)[1]
    prose = re.sub(r"<[^>]+>", "", main)
    assert not any(name in prose for name in ("小安", "小文", "Wednesday morning"))


@pytest.mark.parametrize("locale,page", STAGE1.items())
def test_model_lifecycle_is_a_self_contained_elective(locale: str, page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    intro, rest = text.split('<details markdown="1" class="model-training-options">')
    lesson, after = rest.split("</details>", 1)
    assert IMAGE_NAMES[locale] not in intro + after
    assert lesson.index("**Model + Harness**") < lesson.index(IMAGE_NAMES[locale])
    assert re.findall(r"<!-- model-view:(.*?) -->", lesson) == ["1-3", "4-5", "6"]
    for term in (*LIFECYCLE_TERMS, "Fine-tuning", *ADAPTATION_TERMS, "RAG"):
        assert term in lesson
    assert "model-training-guide" in lesson
    assert OFFICIAL_URLS[0] in _without_details(text) and OFFICIAL_URLS[1] in _without_details(text)
    assert "practice-1-local" in after and "practice-1-cloud" in after


@pytest.mark.parametrize("locale,page", STAGE1.items())
def test_stage1_project_preserves_the_limit_of_the_evidence(locale: str, page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    project = text.split("## 🎯", 1)[1].split("\n### ", 2)[1]
    (summary,) = re.findall(r"```text\n(.*?)\n```", project, re.S)
    pending = {"zh-TW": "待確認", "zh-Hans": "待确认", "en": "unconfirmed"}[locale]
    assert pending in summary and pending in project.split(summary, 1)[1]
    assert project.count('rowspan="') == 5
    assert project.count("<tr>") == 19  # Header plus 18 resources.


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
