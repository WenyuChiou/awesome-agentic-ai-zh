"""Facts added on 2026-12-26 stay the same in all three languages."""
from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

from model_reference_test_helpers import family_cells

ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("", ".en", ".zh-Hans")


def read(page: str, locale: str) -> str:
    return (ROOT / f"{page}{locale}.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("locale", LOCALES)
def test_new_downloadable_weights_have_a_model_card_and_a_license(locale: str) -> None:
    text = read("stages/01-llm-basics", locale)
    hunyuan = family_cells(text, "Hunyuan")
    assert "Hy4.1 Flash" in hunyuan[1] and "2026-12-22" in hunyuan[2]
    assert "Tencent Hy License 1.0" in hunyuan[4] and "220B" in hunyuan[6]
    assert "https://huggingface.co/tencent/Hy4.1-flash" in hunyuan[7]
    glm = family_cells(text, "GLM")
    assert "GLM-5.4 License" in glm[6]
    assert "https://huggingface.co/zai-org/GLM-5.4" in glm[7].split()
    minimax = family_cells(text, "MiniMax")
    assert "M3.1 Flash" in minimax[2]
    assert "https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash" in minimax[7].split()
    assert "Mistral 5 Ecosystem Open-Weight License" in family_cells(text, "Mistral")[4]


@pytest.mark.parametrize("locale", LOCALES)
def test_models_the_reader_cannot_use_yet_are_not_recommended(locale: str) -> None:
    text = read("stages/01-llm-basics", locale)
    gpt = text.split('id="model-family-gpt"', 1)[1].split("</details>", 1)[0]
    assert "GPT-Ada" in gpt and "https://openai.com/index/voyager/" in gpt
    assert "GPT-Ada" not in family_cells(text, "GPT")[1]
    assert "GPT-6.3 Sol" not in text and "gpt-6.3-sol" not in text
    grok = family_cells(text, "Grok")
    assert "grok-5-beta" in grok[2] and "grok-5-beta" not in grok[1]


@pytest.mark.parametrize("locale", LOCALES)
def test_phone_section_stays_closed_and_links_each_official_guide(locale: str) -> None:
    text = read("resources/coding-agent-reference", locale)
    section = text.split('<a id="from-your-phone"></a>', 1)[1].split("</details>", 1)[0]
    assert section.lstrip().startswith('<details markdown="1">')
    for url in (
        "https://code.claude.com/docs/en/remote-control",
        "https://learn.chatgpt.com/docs/mobile",
        "https://antigravity.google/docs/remote-control/",
        "https://antigravity.google/docs/mobile/overview/",
    ):
        assert url in section
    # The approval warning stays visible; the steps are optional and stay folded.
    before = text.split('<a id="from-your-phone"></a>', 1)[0].rstrip().splitlines()[-1]
    assert any(word in before for word in ("不要按同意", "Don’t approve")), before
    # Claude Code and Antigravity both have to be turned on at the computer first.
    assert section.count("`/remote-control`") == 2 and "2026-12-26 UTC" in section


def test_december_reports_and_dates_match_across_languages() -> None:
    signatures = []
    for locale in LOCALES:
        text = read("stages/review-and-trim", locale)
        block = text.split("<summary>🆕", 1)[1].split("</details>", 1)[0]
        signatures.append((re.findall(r"https://[^)]+", block), re.findall(r"\d+%", block)))
    assert signatures[0] == signatures[1] == signatures[2]
    assert "51%" in signatures[0][1]
    pack = yaml.safe_load((ROOT / "scripts/freshness-models.yml").read_text(encoding="utf-8"))["stage01_fact_pack"]
    assert pack["model_price_recheck"]["verified_on"] == "2027-01-01"
    for key in ("hunyuan_hy41_flash", "gemini_decision_2", "openai_voyager"):
        assert pack["provider_updates"][key] == "2026-12-26" and pack["official_sources"][key].startswith("https://")
