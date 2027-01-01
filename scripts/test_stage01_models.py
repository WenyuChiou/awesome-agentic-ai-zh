from __future__ import annotations

import re
from pathlib import Path
from xml.etree import ElementTree

import pytest

from model_reference_test_helpers import FIELDS, ModelReferenceParser, family_cells, family_rows


ROOT = Path(__file__).resolve().parents[1]
PAGES = (
    (ROOT / "stages" / "01-llm-basics.md", "Fable／Opus／Sonnet／Haiku：正式可用", "Mythos：限核准使用者"),
    (ROOT / "stages" / "01-llm-basics.zh-Hans.md", "Fable／Opus／Sonnet／Haiku：正式可用", "Mythos：限批准用户"),
    (ROOT / "stages" / "01-llm-basics.en.md", "Fable/Opus/Sonnet/Haiku: generally available", "Mythos: vetted access only"),
)


@pytest.mark.parametrize(("page", "fable_status", "mythos_status"), PAGES)
def test_stage01_uses_current_fable_and_mythos_models(
    page: Path, fable_status: str, mythos_status: str
) -> None:
    text = page.read_text(encoding="utf-8")
    cells = family_cells(text, "Claude")

    assert len(cells) == 8
    assert "Fable 5.2" in cells[1]
    assert "Mythos 5.2" in cells[1]
    assert "claude-fable-5-2" in cells[1]
    assert "claude-mythos-5-2" in cells[1]
    assert fable_status in cells[2]
    assert mythos_status in cells[2]
    assert "1M" in cells[3]
    assert "128K" in cells[3]
    assert "$8/$40" in cells[4]
    assert "$16/$80" in cells[4]
    assert "30" in cells[6] and "ZDR" in cells[6]
    assert "$10/$50" not in cells[4]
    assert "2026-11-09" in text
    for suffix in ("fable-5-2/overview", "mythos-5-2/overview", "fable-5-2/migration-guide"):
        assert "https://platform.claude.com/docs/en/models/" + suffix in cells[7]
    assert '"claude-fable-5-2":   {"input": 8.00, "output": 40.00}' in text
    assert "$0.20" in cells[4]
    assert "claude-opus-5-6" in cells[1]
    assert "Opus 5.6" in cells[6] and "30" in cells[6]
    for parameter in ("tool_choice", "temperature", "top_p", "top_k"):
        assert parameter in cells[6]
    assert "https://platform.claude.com/docs/en/models/opus-5-6/migration-guide" in cells[7]
    assert "Opus / Sonnet 5.6 · 2026-12-22 UTC" in text
    assert not re.search(r"claude-(?:opus|sonnet)-5-5", text)
    assert "claude-sonnet-5-6" in cells[1]
    assert "$4/$20" in cells[4]
    assert "$2/$10" in cells[4]
    assert "$0.20" in cells[4]
    assert "https://platform.claude.com/docs/en/models/opus-5-6/overview" in cells[7]
    assert "https://platform.claude.com/docs/en/models/sonnet-5-6/overview" in cells[7]
    assert "https://platform.claude.com/docs/en/models/sonnet-5-6/migration-guide" in cells[7]
    assert "claude-fable-5-2" in text
    assert "claude-mythos-5-2" in text
    assert not re.search(r"claude-(?:fable|mythos)-5(?!-2)", text)
    assert "verified_on=2026-12-20" in text


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_stage01_qwen4_max_does_not_replace_local_models(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    cells = family_cells(text, "Qwen")

    assert len(cells) == 8
    assert "qwen4-max" in cells[1]
    assert "qwen3.8-max" not in cells[1]
    assert "qwen4-max-preview" not in cells[1]
    assert "Alibaba Cloud Model Studio" in cells[2]
    assert "1M tokens" in cells[3]
    assert all(term in cells[4] for term in ("Virginia", "1.50", "4.50"))
    assert "https://www.alibabacloud.com/help/en/model-studio/qwen4-max" in cells[7]
    outside_reference = re.split(r"<summary>[^\n]* Qwen</strong></summary>", text, maxsplit=1)
    note = outside_reference[1].split("</table>", 1)[1].split("</details>", 1)[0]
    for item in ("qwen4-max-preview", "2026-11-25", "2026-11-30 UTC",
                 "https://help.aliyun.com/en/model-studio/newly-released-models"):
        assert item in note
    assert "qwen4-max" not in outside_reference[0]
    assert "qwen4-max" not in outside_reference[1].split("</details>", 1)[1]
    assert 'model="qwen2.5:3b"' not in text
    assert any('C1' in line and 'qwen2.5:3b' in line for line in text.splitlines())
    assert "ollama pull gemma4:e4b" in text


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_stage01_distinguishes_current_agent_apis_and_downloads(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    glm = family_cells(text, "GLM")
    assert "glm-5.4" in glm[1] and "128K" in glm[3]
    assert all(price in glm[4] for price in ("$1.40", "$0.26", "$4.40"))
    assert "https://docs.z.ai/guides/llm/glm-5.4" in glm[7]
    assert "https://huggingface.co/zai-org/GLM-5.3" in glm[7]
    assert "glm-5.4[1m]" in text

    minimax = family_cells(text, "MiniMax")
    assert "MiniMax-M4" in minimax[1] and "MiniMax-M3.1-Flash" in minimax[1]
    assert "US$0.80/$0.05/$3.10" in minimax[4]
    assert "US$0.15/$0.015/$0.60" in minimax[4]
    assert "MiniMax Community License" in minimax[4]

    muse = family_cells(text, "Muse")
    assert "muse-ember-1.1" in muse[1] and "Muse Glimmer 1.5 (30B)" in muse[1]
    assert "US$0.07/$0.002/$0.35" in muse[4]
    assert "https://dev.meta.ai/docs/muse-ember" in muse[7]
    glimmer = "https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B"
    assert glimmer in muse[7].split()
    facts = (ROOT / "scripts/freshness-models.yml").read_text(encoding="utf-8")
    assert f"muse: '{glimmer}'" in facts
    assert "Stage 01 recommends GLM-5.3" not in facts

    qwen = re.split(r"<summary>[^\n]* Qwen</strong></summary>", text, maxsplit=1)[1]
    qwen = qwen.split("</table>", 1)[1].split("</details>", 1)[0]
    for term in ("https://huggingface.co/Qwen/Qwen4-35B-A3B", "Apache 2.0", "36–37 GB", "2026-12-11 UTC"):
        assert term in qwen


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_stage01_uses_current_gpt_family(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    cells = family_cells(text, "GPT")

    assert len(cells) == 8
    for model in ("gpt-6.3-astra", "gpt-6.2-sol", "gpt-6.1-terra", "gpt-6-luna"):
        assert model in cells[1]
        assert f"https://developers.openai.com/api/docs/models/{model}" in cells[7]
    assert "GPT-5.6" not in cells[1]
    assert "1.05M" in cells[3]
    assert "128K" in cells[3]
    assert "Standard" in cells[4]
    assert "$8/$0.40/$10/$40" in cells[4]
    assert "$16/$0.80/$20/$60" in cells[4]
    assert "922K" in cells[3]
    assert "2026-12-19 UTC · Astra 6.3" in text
    assert "$2/$0.10/$2.50/$10" in cells[4]
    assert "$1/$0.05/$1.25/$5" in cells[4]
    assert "$0.10/$0.01/$0.125/$0.50" in cells[4]
    assert "272K" in cells[6]
    assert "1.5" in cells[6]
    assert "https://developers.openai.com/api/docs/pricing" in cells[7]
    index = text.split('<a id="model-reference"', 1)[1].split('<h3 id="model-access-local">', 1)[0]
    assert "GPT-6.2 Sol" in cells[1] and "GPT-6.3 Astra" in cells[1]
    assert "GPT-6.3 Astra" not in index
    dates = text.split('id="model-family-gpt"', 1)[1].split("</details>", 1)[0]
    assert re.search(r"<small>.*2026-10-26.*2026-11-19 UTC</small>", dates)
    assert "verified_on=2026-12-20" in text


def test_stage01_fact_pack_separates_full_table_and_gpt_update_dates() -> None:
    fact_pack = (ROOT / "scripts" / "freshness-models.yml").read_text(encoding="utf-8")
    assert "verified_on: '2026-12-20'" in fact_pack
    assert "gpt: '2026-11-19'" in fact_pack
    assert "gpt_astra63: '2026-12-19'" in fact_pack
    for provider in ("muse", "gemma4", "llama", "phi", "yi"):
        assert f"{provider}: '2026-12-21'" in fact_pack
    for provider in ("kimi", "grok", "typesafe_jev", "gemini_flash38", "tokenhub_api"):
        assert f"{provider}: '2027-01-01'" in fact_pack
    for provider in ("mistral", "glm54_public_api", "minimax"):
        assert f"{provider}: '2026-12-26'" in fact_pack
    assert "gemini: '2026-10-29'" in fact_pack
    assert "gpt_features: '2026-12-21'" in fact_pack
    assert "hunyuan: '2026-12-20'" in fact_pack
    assert "anthropic: '2026-10-08'" in fact_pack
    assert "claude_opus_sonnet_56: '2026-12-22'" in fact_pack
    assert "claude_opus: 'https://platform.claude.com/docs/en/models/opus-5-6/overview'" in fact_pack
    assert "claude_sonnet: 'https://platform.claude.com/docs/en/models/sonnet-5-6/overview'" in fact_pack
    assert "gpt: 'https://developers.openai.com/api/docs/pricing'" in fact_pack


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_stage01_explains_typesafe_jev_without_treating_it_as_a_chat_llm(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    cells = family_cells(text, "Jev")

    assert len(cells) == 8
    assert "Preview" in cells[2]
    assert "jev-1.14.0" in cells[1] and "jev-1.16.0" in cells[1]
    assert "jev-latest" in cells[1]
    assert "TypeSafe direct" in cells[1]
    assert "Cloudflare route" in cells[1]
    assert "64K" in cells[3] and "32K" in cells[3]
    assert "TypeSafe direct" in cells[3] and "Cloudflare route" in cells[3]
    assert "$0.042" in cells[4]
    assert "TypeSafe direct" in cells[4] and "Cloudflare route" in cells[4]
    assert "unmetered" in cells[4] or "不計費" in cells[4] or "不计费" in cells[4]
    assert "free-form text" in cells[6] or "自由文字" in cells[6] or "自由文本" in cells[6]
    assert "https://docs.typesafe.ai/models" in cells[7]
    assert "https://docs.typesafe.ai/introduction" in cells[7]
    assert "https://typesafe.ai/blog/introducing-system-one-models-and-jev" in cells[7]
    assert "https://developers.cloudflare.com/ai/models/typesafe/jev/" in cells[7]
    assert "Jev" in text
    jev = text.split('id="model-family-jev"', 1)[1].split("</details>", 1)[0]
    assert all(term in jev for term in ("Typed Decision Model", "Choice", "Score", "Noul"))


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_stage01_current_model_table_corrections(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    rows = family_rows(text)

    assert "Gemini 3.8 Flash" in rows["Gemini"][1]
    assert "Gemini 3.7 Flash" not in rows["Gemini"][1]
    deepseek = rows["DeepSeek"]
    assert deepseek[3] in {
        "1M context／384K 最大輸出",
        "1M context／384K 最大输出",
        "1M context / 384K max output",
    }
    assert "deepseek-flash" in deepseek[1]
    assert "$0.30/$0.15" in deepseek[4]
    assert "$1.20/$0.60" in deepseek[4]
    assert "$1.32/$0.66" in deepseek[4]
    assert "$3.96/$1.98" in deepseek[4]

    hunyuan = rows["Hunyuan"]
    assert all(v in hunyuan[3] for v in ("256K", "1M", "960K", "64K"))
    assert "2026-08-31" in hunyuan[6]
    assert "https://cloud.tencent.com/document/product/1823/130051" in hunyuan[7]

    minimax = rows["MiniMax"]
    assert "permanent 50% off" not in minimax[4]
    assert "永久 50% 折扣" not in minimax[4]
    assert "MiniMax Community License" in minimax[4]
    assert "https://huggingface.co/MiniMaxAI/MiniMax-M3" in minimax[7]


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_stage01_has_eighteen_sourced_families_and_distinguishes_muse_products(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    rows = family_rows(text)
    families = {"Claude", "GPT", "Jev（TypeSafe AI）", "Jev (TypeSafe AI)", "Gemini", "DeepSeek", "Kimi", "Hunyuan", "MiniMax", "Qwen", "GLM", "Yi", "Llama", "Muse", "Grok", "MiMo", "Gemma", "Mistral", "Phi"}
    assert len(set(rows) & families) == 18
    assert "muse-spark-1.3" in rows["Muse"][1]
    assert "muse-spark-1.3-contributor" not in rows["Muse"][1]
    assert "muse-spark-1.3-contributor" in rows["Muse"][6] and "2026-12-16" in rows["Muse"][6]
    assert "US$1.25/$0.15/$4.25" in rows["Muse"][4]
    assert "US$0.10/$0.002/$0.20" not in rows["Muse"][4]
    assert "https://dev.meta.ai/docs/pricing-rate-limits" in rows["Muse"][7]
    assert "grok-4.7" in rows["Grok"][1]
    assert "US$2/$0.50/$6" in rows["Grok"][4]
    assert "https://docs.grok.com/developers/models/grok-4.7" in rows["Grok"][7]
    assert "mimo-v2.6-pro" in rows["MiMo"][1]
    assert "US$0.435/$0.0036/$0.87" in rows["MiMo"][4]
    assert "https://mimo.mi.com/models/en-US/mimo-v2.6-pro" in rows["MiMo"][7]
    assert "https://aistudio.google.com/docs/models/gemini-4-live" in text
    assert all(len(cells) == 8 and all(cells) for cells in rows.values())


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_stage01_gpt63_has_exact_id_and_responses_tool_boundary(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    cells = family_cells(text, "GPT")
    assert "gpt-6.2-sol" in cells[1]
    assert "`gpt-6-sol`" not in cells[1]
    required_boundary = {
        "01-llm-basics.md": ("工具，先用 Responses API", "不支援 Flex 或 Ultrafast"),
        "01-llm-basics.en.md": ("Use the Responses API for Agent tool calls", "supports neither Flex nor Ultrafast"),
        "01-llm-basics.zh-Hans.md": ("工具，先用 Responses API", "不支持 Flex 或 Ultrafast"),
    }[page.name]
    assert all(token in cells[6] for token in required_boundary)
    assert "Sora" not in " ".join(cells)
    assert "https://developers.openai.com/api/docs/models/gpt-6.2-sol" in cells[7]


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_stage01_argon_deprecation_is_separate_from_current_models(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    cells = family_cells(text, "Gemini")
    assert "Gemini 3.8 Flash" in cells[1] and "gemini-4-carbon" in cells[1]
    assert "gemini-4-argon" not in cells[1]
    assert "gemini-4-argon" in cells[2]
    deprecation = next(line for line in text.splitlines() if "gemini-4-argon" in line)
    assert "2026-12-15" in deprecation and "Gemini 4 Carbon" in deprecation
    assert "https://aistudio.google.com/docs/changelog#12-15-2026" in deprecation
    assert "1,048,576" in cells[3] and "65,536" in cells[3]
    assert "$4/$0.20/$20" in cells[4] and "$2/$0.10/$10" not in cells[4]
    assert "https://aistudio.google.com/docs/models/gemini-4-live" in text
    assert "https://aistudio.google.com/docs/models/gemini-4-live-translate" in text
    index = text.split('<a id="model-reference"', 1)[1].split('<h3 id="model-access-local">', 1)[0]
    assert "Gemini Helium" in cells[1] and "Gemini 4 Hydrogen" in cells[1]
    assert "Gemini 4 Argon" not in index


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_october_preview_and_product_boundaries(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    rows = family_rows(text)
    jev = next(cells for key, cells in rows.items() if key.startswith("Jev"))
    assert "jev-1.16.0" in jev[1] and "jev-preview" in jev[1]
    assert "jev-1.14.0" in jev[1] and "jev-latest" in jev[1]
    assert "Preview" in jev[2]
    assert "262K" not in jev[3] and "262K" in jev[6]
    assert "experimental" in jev[6]
    assert "muse-wonder-1.0" in rows["Muse"][1]
    assert "US$4/$0.20/$20" in rows["Muse"][4]
    assert "Wonder Full" in rows["Muse"][6] and "Muse Code" in rows["Muse"][6]
    mistral = rows["Mistral"]
    assert all(f"`{model}`" in mistral[1] for model in (
        "mistral-large-4-0", "mistral-small-4-0-26-03",
    ))
    assert any(label in mistral[2] for label in ("已棄用", "已弃用", "deprecated"))
    assert "$1.50/$7.50" not in mistral[4]
    note = re.split(r"<summary>[^\n]* Mistral</strong></summary>", text, maxsplit=1)[1].split("</table>", 1)[1].split("</details>", 1)[0]
    assert "2026-12-26 UTC" in note
    for suffix in ("models/mistral-large-4", "resources/release-notes"):
        assert f"https://docs.mistral.ai/{suffix}" in mistral[7].split()
    assert "2026-10-29" in mistral[2]
    assert "US$0.70/$0.07/$2.10" in mistral[4]
    assert "US$0.68/$0.07/$2.09" not in mistral[4]
    assert "US$1.36/$0.14/$4.18" not in mistral[4]
    assert "Mistral Ecosystem Open-Weight License" in mistral[4]
    assert "Modified MIT" in mistral[4]  # Medium 3.5 retains its own license.
    assert "Model-as-a-Service" in mistral[6]
    assert not any(token in mistral[6] for token in ("權重尚未釋出", "权重尚未发布", "weights not yet released"))
    assert "https://mistral.ai/news/mistral-large-4-oss/" in mistral[7]
    assert "https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B" in mistral[7]
    assert "https://developers.openai.com/api/docs/guides/ultrafast-mode" in text
    assert "https://developers.openai.com/api/docs/guides/decisions" in text
    decisions = re.search(r"<!-- decision-electives:start -->(.*?)<!-- decision-electives:end -->", text, re.S)
    assert decisions is not None and "gpt-6-luna" in decisions[1]
    assert "public beta" not in decisions[1].lower()


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_model_examples_keep_product_names_and_legacy_ids_out_of_recommendations(page):
    text = page.read_text(encoding="utf-8")
    rows = family_rows(text)
    for family, product in (("Grok", "Grok Bot"), ("Muse", "Meta Muse")):
        assert product not in rows[family][1]
        assert product in rows[family][6]
    assert "https://dev.meta.ai/docs/muse-spark-open" in rows["Muse"][7]
    assert any(word in rows["Muse"][2] for word in ("第三方", "third-party"))
    for older in ("Medium 3.5", "Large 3"):
        assert older not in rows["Mistral"][1]
        assert older in rows["Mistral"][2]
    assert "2026-10-31" in rows["Mistral"][2]
    assert "`mistral-medium-3-5-26-04`" in rows["Mistral"][2]
    assert "Apache 2.0" in rows["Yi"][4]
    for family, variants in (
        ("Gemma", ("E4B", "31B", "128K", "256K")),
        ("Llama", ("Scout", "Maverick", "10M", "1M", "128K")),
        ("Phi", ("14B", "mini", "16K", "128K")),
    ):
        assert all(term in rows[family][3] for term in variants)


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_mistral_sources_use_versioned_model_pages(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    sources = family_cells(text, "Mistral")[7].split()
    fact_pack = (ROOT / "scripts" / "freshness-models.yml").read_text(encoding="utf-8")
    for key, slug in (
        ("mistral_large3", "mistral-large-3-25-12"),
        ("mistral_medium35", "mistral-medium-3-5-26-04"),
        ("mistral_small4", "mistral-small-4-0-26-03"),
    ):
        url = f"https://docs.mistral.ai/models/{slug}"
        assert url in sources
        assert f"{key}: '{url}'" in fact_pack


def test_october_model_rows_keep_identical_urls_and_numbers_across_locales() -> None:
    for family in ("Jev", "Gemini", "Muse", "Mistral", "DeepSeek", "Hunyuan", "Gemma", "MiniMax"):
        signatures = []
        for page, *_ in PAGES:
            row = " ".join(family_cells(page.read_text(encoding="utf-8"), family))
            signatures.append((re.findall(r"https://\S+", row), sorted(re.findall(r"\d+(?:[.,]\d+)*", row))))
        assert signatures[0] == signatures[1] == signatures[2], family


@pytest.mark.parametrize("page", [item[0] for item in PAGES if item[0].suffix == ".md" and ".en." not in item[0].name])
def test_refreshed_model_row_sentences_fit_written_chinese_style(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    for family in ("GPT", "Gemini"):
        # Exclude model-name lists and official-link lists. For descriptive,
        # specification, and pricing cells count rendered text, not link URLs.
        for cell in family_cells(text, family)[2:7]:
            visible = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", cell)
            visible = visible.replace("**", "").replace("`", "")
            for sentence in re.split(r"(?<=[。！？])", visible):
                if sentence.strip():
                    assert len(sentence.strip()) <= 60, sentence


@pytest.mark.parametrize("page", [item[0] for item in PAGES if ".en." not in item[0].name])
def test_refreshed_model_review_date_sentences_fit_written_style(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    kimi = text.split('id="model-family-kimi"', 1)[1].split("</details>", 1)[0]
    summary = next(line for line in kimi.splitlines() if line.startswith("<small>"))
    assert "2027-01-01 UTC" in summary
    visible = re.sub(r"<[^>]+>", "", summary)
    for sentence in re.split(r"(?<=[。！？])", visible):
        if sentence.strip():
            assert len(sentence.strip()) <= 60, sentence


def test_current_model_refresh_changelog_sentences_fit_written_style() -> None:
    text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    current = text.split("## 2026-10-02\n", 1)[1].split("\n## ", 1)[0]
    entry = next(line for line in current.splitlines() if "content / Stage 1 / model update" in line)
    prose = entry.split(" · ", 1)[1].replace("`", "")
    for sentence in re.split(r"(?<=[。！？])", prose):
        if sentence.strip():
            assert len(sentence.strip()) <= 60, sentence


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_model_reference_uses_closed_family_disclosures_and_two_columns(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    blocks = re.findall(
        r'<details class="model-family" markdown="1">\s*<summary>(.*?)</summary>\s*'
        r'<a id="model-family-[a-z]+" name="user-content-model-family-[a-z]+"></a>\s*'
        r'(<table data-model-family=".*?</table>)(?:(?!<details).)*?</details>', text, re.S,
    )
    assert len(blocks) == 18
    assert len(re.findall(r'<details\b[^>]*class="model-family"[^>]*>', text)) == 18
    for summary, markup in blocks:
        title = ElementTree.fromstring(f"<summary>{summary}</summary>")
        family = "".join(title.itertext()).strip()
        table = ElementTree.fromstring(markup)
        assert table.attrib["data-model-family"] == family
        expected_asset = {
            "Claude": "claude.svg",
            "Gemini": "gemini.svg",
            "Gemma": "gemma.svg",
            "Kimi": "kimi.svg",
            "Hunyuan": "hunyuan.svg",
            "MiniMax": "minimax.svg",
            "Qwen": "qwen.svg",
            "GLM": "glm.svg",
            "Yi": "yi.svg",
            "Llama": "llama.svg",
            "Mistral": "mistral.svg",
            "Phi": "phi.svg",
            "Jev (TypeSafe AI)": "jev.svg",
            "Jev（TypeSafe AI）": "jev.svg",
            "MiMo": "mimo.svg",
            "GPT": "openai.svg",
            "DeepSeek": "deepseek.svg",
            "Muse": "muse.webp",
            "Grok": "grok.png",
        }[family]
        icons = title.findall(".//img")
        assert [icon.get("src") for icon in icons] == [f"../resources/ui/brands/{expected_asset}"]
        icon = icons[0]
        assert [icon.get(key) for key in ("width", "height", "alt")] == ["18", "18", ""]
        assert "align" not in icon.attrib
        assert title.find("strong") is not None
        for source in title.findall(".//source"):
            assert (ROOT / "stages" / source.attrib["srcset"]).is_file()
        assert all((ROOT / "stages" / icon.attrib["src"]).is_file() for icon in icons)
        assert len(table.findall("./thead/tr/th")) == 2
        groups = table.findall("tbody")
        assert [group.attrib["data-field"] for group in groups] == list(FIELDS)
        models = groups[0].findall("tr")
        label = models[0].find("th")
        assert int(label.attrib.get("rowspan", "1")) == len(models)
        assert label.attrib["scope"] == ("rowgroup" if len(models) > 1 else "row")
        assert len(models[0]) == 2
        assert all(len(row) == 1 and row.find("td") is not None for row in models[1:])
        if family == "MiniMax":
            assert len(models) == 4
            pricing = table.find("./tbody[@data-field='pricing']")
            assert pricing is not None and len(pricing.findall("tr")) == 5
            assert not models[0].findall(".//br") and not pricing.findall(".//br")
        for group in groups[1:]:
            field_rows = group.findall("tr")
            assert field_rows and len(field_rows[0]) == 2
            field_label = field_rows[0].find("th")
            assert int(field_label.attrib.get("rowspan", "1")) == len(field_rows)
            assert field_label.attrib["scope"] == ("rowgroup" if len(field_rows) > 1 else "row")
            assert all(len(row) == 1 and row.find("td") is not None for row in field_rows[1:])
        assert all("".join(cell.itertext()).strip() for cell in table.iter("td"))
        assert not re.search(r"\[[^\]]+\]\(|`|\*\*", markup)
        assert all(link.attrib.get("href", "").startswith("https://") for link in table.iter("a"))
        if family == "Claude":
            assert len(models) == 5
            assert [node.text for node in groups[0].findall(".//code")] == [
                "claude-fable-5-2", "claude-mythos-5-2", "claude-opus-5-6",
                "claude-sonnet-5-6", "claude-haiku-5-5",
            ]


def test_all_model_reference_links_and_variant_ids_match_across_locales() -> None:
    signatures = []
    for page, *_ in PAGES:
        parser = ModelReferenceParser()
        parser.feed(page.read_text(encoding="utf-8"))
        signatures.append([
            (re.findall(r"`([^`]+)`", "; ".join(fields["models"])), parser.links[family])
            for family, fields in parser.records.items()
        ])
    assert signatures[0] == signatures[1] == signatures[2]


def test_reference_parser_rejects_missing_fields_and_duplicate_families() -> None:
    table = '<table data-model-family="Claude"><tbody data-field="models"><tr><td>Fable</td></tr></tbody></table>'
    with pytest.raises(AssertionError, match="missing or reordered fields"):
        family_rows(table)
    with pytest.raises(AssertionError, match="duplicate family table"):
        family_rows(table + table)


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_stage01_hydrogen_is_scoped_and_not_an_exercise_migration(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    cells = family_cells(text, "Gemini")
    assert "gemini-4-hydrogen" in cells[1]
    assert "stable" in cells[2]
    assert_hydrogen_context(text)
    assert all(value in cells[4] for value in ("Hydrogen Standard", "$1.50/$7.50", "$0.075", "thinking"))
    assert "function calling" in cells[5] and "structured outputs" in cells[5]
    assert all(value in cells[6] for value in ("Hydrogen", "implicit caching", "explicit caching", "Live API", "Standard"))
    for suffix in ("models/gemini-4-hydrogen", "pricing#gemini-4-hydrogen", "whats-new-gemini-4-hydrogen", "terms"):
        assert "https://aistudio.google.com/docs/" + suffix in cells[7]
    assert "2026-12-20 UTC" in text
    assert 'model="gemma4:e4b"' in text
    assert 'model="gemini-4-hydrogen"' not in text


def test_hydrogen_freshness_does_not_revalidate_older_gemini_rows() -> None:
    text = (ROOT / "scripts/freshness-models.yml").read_text(encoding="utf-8")
    assert "gemini_hydrogen: '2026-11-15'" in text
    assert "gemini: '2026-10-29'" in text
    assert "verified_on: '2026-12-20'" in text
    assert "gemini_hydrogen_pricing: 'https://aistudio.google.com/docs/pricing#gemini-4-hydrogen'" in text


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_gemini_reference_keeps_review_dates_below_its_table(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    assert "<small>Hydrogen" not in text
    section = text.split('<a id="model-family-gemini" name="user-content-model-family-gemini"></a>', 1)[1].split("</details>", 1)[0]
    table, notes = section.split("</table>", 1)
    assert "<small>" not in table
    assert "Hydrogen 2026-11-15 UTC" in notes
    assert re.search(r"Neon[/／]Carbon 2026-11-19 UTC", notes)
    assert re.search(r"<small>[^\n]*3\.8 Flash[^\n]*2027-01-01 UTC</small>", notes)


def assert_hydrogen_context(text: str) -> None:
    parser = ModelReferenceParser()
    parser.feed(text)
    rows = [row for row in parser.records["Gemini"]["context"]
            if re.match(r"^Hydrogen[:：]", row)]
    assert len(rows) == 1, "expected exactly one Hydrogen context row"
    context = rows[0]
    numbers = re.findall(r"\d[\d,]*", context)
    assert "1,048,576" in numbers and "65,536" in numbers
    assert all(value in context for value in (
        "thinking", "Long decode", "max_output_tokens",
        "background execution", "client-side continuation",
    ))


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
@pytest.mark.parametrize(("correct", "incorrect"), (
    ("1,048,576", "524,288"),
    ("65,536", "32,768"),
    ("1,048,576", "11,048,576"),
))
def test_hydrogen_context_rejects_wrong_numbers_despite_other_models(
    page: Path, correct: str, incorrect: str
) -> None:
    text = page.read_text(encoding="utf-8")
    table = re.search(r'<table data-model-family="Gemini".*?</table>', text, flags=re.S)
    assert table is not None
    context = re.search(r'<tbody data-field="context">.*?</tbody>', table.group(), flags=re.S)
    assert context is not None
    row = re.search(r"<td>Hydrogen[:：].*?</td>", context.group(), flags=re.S)
    assert row is not None and correct in row.group()
    changed = text.replace(row.group(), row.group().replace(correct, incorrect), 1)
    # Flash and Argon still make the old family-wide numeric checks pass.
    cells = family_cells(changed, "Gemini")
    assert "1,048,576" in cells[3] and "65,536" in cells[3]
    with pytest.raises(AssertionError):
        assert_hydrogen_context(changed)


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_stage01_open_weights_and_hosted_kimi_are_not_starter_defaults(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    kimi = re.split(r"<summary>[^\n]* Kimi</strong></summary>", text, maxsplit=1)[1].split("</details>", 1)[0]
    cells = family_cells(text, "Kimi")
    assert "kimi-k3.1-pro-prime" in kimi
    assert "kimi-k3.1-pro-prime" not in cells[1]
    assert "https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/main" in kimi
    assert "2026-11-04" not in cells[2]
    local = re.search(
        r"^### (?:Exercise 6: Ask a local model|練習 6：請本機模型|练习 6：请本地模型)[^\n]*\n"
        r"(?P<body>.*?)(?=^#{2,3} |\Z)",
        text,
        flags=re.M | re.S,
    )
    assert local is not None
    body = local.group("body")
    visible = body.split("<details", 1)[0]
    note = next(
        line for line in visible.splitlines()
        if "https://thinkingmachines.ai/model-card/inkling-2-mini/" in line
    )
    assert "Apache 2.0" in note and "2026-12-01 UTC" in note
    path_a = re.search(
        r"^\*\*(?:本機版|本地版|Local version)[^\n]*\n(?P<body>.*?)"
        r"(?=^\*\*(?:雲端版|云端版|Cloud version)|</details>|\Z)",
        body,
        flags=re.M | re.S,
    )
    assert path_a is not None
    assert "ollama pull gemma4:e4b" in path_a.group("body")



@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_model_access_overview_and_family_groups(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    groups = re.split(r'<h3 id="model-access-([a-z]+)">.*?</h3>', text)
    assert groups[1::2] == ["local", "cloud", "both", "archive"]
    expected = [
        {"Gemma", "Llama", "Phi"},
        {"Claude", "GPT", "Gemini", "Grok", "Jev"},
        {"Qwen", "DeepSeek", "Kimi", "MiniMax", "Muse", "Mistral", "Hunyuan", "GLM", "MiMo"},
        {"Yi"},
    ]
    for body, families in zip(groups[2::2], expected, strict=True):
        actual = re.findall(r'<table data-model-family="([^"]+)"', body)
        assert set(name.split("（")[0].split(" (")[0] for name in actual) == families

    assert "https://huggingface.co/Qwen/Qwen3-4B" in groups[6]



@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_model_index_links_point_inside_family_disclosures(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    start = text.index('<a id="model-reference"')
    index = text[start:text.index('<h3 id="model-access-local">', start)]
    sections = re.findall(r'<div class="reader-model-picker"[^>]*>(.*?)</div>', index, re.S)
    assert len(sections) == 1
    # A single directory points to the specs. A second version list goes stale.
    rows = [row for row in sections[0].splitlines() if row.startswith("|")][2:]
    local, cloud, both, archive = rows
    assert not re.search(r"\d|\$|<code>|<br", sections[0])
    pattern = r'href="#user-content-model-family-([a-z]+)"'
    assert re.findall(pattern, local) == ["gemma", "llama", "phi"]
    assert re.findall(pattern, cloud) == ["claude", "gpt", "gemini", "grok", "jev"]
    assert re.findall(pattern, both) == [
        "qwen", "deepseek", "kimi", "minimax", "muse", "mistral", "hunyuan", "glm", "mimo",
    ]
    assert re.findall(pattern, archive) == ["yi"]
    qwen = text.split('id="model-family-qwen"', 1)[1].split("</details>", 1)[0]
    assert "Qwen3-4B" in qwen and "Qwen4-Max" in qwen and "Qwen4-35B-A3B" in qwen
    deepseek = family_cells(text, "DeepSeek")
    assert "V4.1 Flash 1214" in deepseek[1] and "V4 Pro" in deepseek[1]
    assert "DeepSeek-V4.1-Flash-1214" in deepseek[7]
    # Every family, including the historical one, has exactly one direct link.
    destinations = [f"model-family-{family}" for family in re.findall(pattern, index)]
    assert destinations == re.findall(r'<a id="(model-family-[a-z]+)"', text)
    assert len(set(destinations)) == len(family_rows(text))
    for target in set(destinations):
        anchor = f'<a id="{target}" name="user-content-{target}"></a>'
        assert text.count(anchor) == 1
        before, after = text.split(anchor)
        assert before.rsplit("<details", 1)[1].startswith(' class="model-family"')
        assert after.lstrip().startswith("<table")


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_beginner_entry_sends_both_choices_to_the_first_exercise(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    # The training elective precedes the two choices. Its body cannot supply a link.
    intro = re.sub(
        r'<details markdown="1" class="model-training-options">.*?</details>',
        "", text, count=1, flags=re.S,
    )
    visible_intro = intro.split("<details", 1)[0]
    # The tools and the command to run come before the code, so no link skips past them.
    exercise = {
        "01-llm-basics.md": "#練習-1用程式問模型一句話",
        "01-llm-basics.en.md": "#exercise-1-ask-a-model-from-code",
        "01-llm-basics.zh-Hans.md": "#练习-1用程序问模型一句话",
    }[page.name]
    assert visible_intro.count(f"]({exercise})") == 1
    assert "practice-1-local" not in visible_intro and "practice-1-cloud" not in visible_intro
    tools = visible_intro[visible_intro.index(exercise):]
    assert tools.index("#install-python") < tools.index("https://ollama.com")
    assert visible_intro.count("](#user-content-model-reference)") == 1
    assert "reader-model-picker" not in visible_intro
    for route, disclosure in (
        ("local", '<details markdown="1" open>'),
        ("cloud", '<details markdown="1">'),
    ):
        ident = f"practice-1-{route}"
        marker = f'<a id="{ident}" name="user-content-{ident}"></a>'
        before = text.split(marker, 1)[0]
        assert text.count(marker) == 1
        assert "<details" + before.rsplit("<details", 1)[1].splitlines()[0] == disclosure
        assert before.rstrip().endswith("</summary>")


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_previous_stage1_heading_links_still_have_targets(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    prefix = text.split("<details", 1)[0]
    start = text.index('<a id="model-reference"')
    disclosure = text.rindex('<details markdown="1">', 0, start)
    gateway = text[text.rindex("</details>", 0, disclosure):disclosure]
    # Its own title lets a reader find the model table without opening the optional exercises.
    old_title = {
        "01-llm-basics.md": "查模型規格",
        "01-llm-basics.en.md": "look-up-model-specifications",
        "01-llm-basics.zh-Hans.md": "查模型规格",
    }[page.name]
    assert f'<a id="{old_title}"></a>\n## 📖 ' in gateway
    expected = {
        "01-llm-basics.md": ("模型怎麼從資料走到-agent", "場景式模型選擇器", "模型在哪裡跑"),
        "01-llm-basics.en.md": ("how-a-model-moves-from-data-to-an-agent", "scene-based-model-picker", "where-does-the-model-run"),
        "01-llm-basics.zh-Hans.md": ("模型如何从数据走到-agent", "场景式模型选择器", "模型在哪里运行"),
    }[page.name]
    lifecycle, picker, location = expected
    assert f'<a id="{lifecycle}" name="user-content-{lifecycle}"></a>' in prefix
    for anchor in (picker, location):
        marker = f'<a id="{anchor}" name="user-content-{anchor}"></a>'
        assert marker in gateway and text.count(marker) == 1


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_helium_does_not_mix_the_api_with_the_antigravity_picker(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    cells = family_cells(text, "Gemini")
    assert 'href="#user-content-model-family-gemini"><strong>Gemini</strong></a>' in text
    assert "gemini-helium" in cells[1] and "2026-12-18" in cells[2]
    for term in ("Helium", "1M", "64K", "512K", "Antigravity"):
        assert term in cells[3]
    pricing = next(row for row in text.splitlines() if "Helium Standard" in row)
    assert all(term in pricing for term in ("$1.50", "$7.50", "$0.075", "thinking"))
    assert "pricing#gemini-helium" in cells[7] and "changelog#12-18-2026" in cells[7]
    assert "https://antigravity.google/docs/models/" in cells[7]
    assert "https://aistudio.google.com/docs/latest-model" in cells[7]
    assert any(part in cells[3] for part in ("預設最多輸出 64K", "默认最多输出 64K", "Output defaults to a maximum of 64K"))
    gemini = text.split('id="model-family-gemini"', 1)[1].split("</details>", 1)[0]
    assert "gemini-live-1" in gemini and "gemini-live-duplex-1" in gemini
    assert "gemini-3.5-flash-lite" in cells[1]
    assert all(price in cells[4] for price in ("$0.30", "$0.03", "$2.50"))
    assert "pricing#gemini-3.5-flash-lite" in cells[7]
    duplex = next(line for line in text.splitlines() if "pricing#gemini-live-duplex-1" in line)
    assert all(value in duplex for value in ("v1beta", "$0.09", "$0.105"))
    suffix = page.name.removeprefix("01-llm-basics")
    intro = (ROOT / "tracks/cli" / f"A1-cli-intro{suffix}").read_text(encoding="utf-8")
    assert "2026-12-20 UTC" in intro
    assert "Gemini Helium" in intro and "https://antigravity.google/docs/models/" in intro
    facts = (ROOT / "scripts/freshness-models.yml").read_text(encoding="utf-8")
    assert "gemini_helium: '2026-12-19'" in facts
    assert "api_model_id: 'gemini-helium'" in facts


@pytest.mark.parametrize("page", [item[0] for item in PAGES])
def test_december_prices_and_limited_offers_stay_with_their_models(page: Path) -> None:
    parser = ModelReferenceParser()
    parser.feed(page.read_text(encoding="utf-8"))
    for family, label, price in [
        ("MiniMax", "M4 Highspeed", "US$1.60/$0.10/$6.20"),
        ("Mistral", "5 Nano", "US$0.105/$0.0125/$0.30"),
        ("Mistral", "5 Flash", "US$0.21/$0.025/$0.60"),
        ("Hunyuan", "Hy4.1 Flash", "0.50/0.02/2"),
        ("Gemma", "Gemma 4", "Apache 2.0"),
        ("Gemini", "3.8 Flash", "$1.50/$7.50"),
        ("Muse", "Ember", "US$0.07/$0.002/$0.35"),
    ]:
        assert any(label in row and price in row for row in parser.records[family]["pricing"])
    flash = next(r for r in parser.records["Gemini"]["pricing"] if "3.8 Flash" in r)
    assert "$0.75" not in flash and "2026-12-31" not in flash
    assert any("2027-03-31" in r and "50%" in r for r in parser.records["Hunyuan"]["pricing"])
    assert any("2027-01-12" in r and "1.25" in r for r in parser.records["Gemini"]["pricing"])
    jev_price = family_cells(page.read_text(encoding="utf-8"), "Jev")[4]
    assert "1.16" in jev_price and "US$0.042" in jev_price and "$0.021" not in jev_price
    assert any("Hy4.1 Flash" in row and "hy4-flash" in row for row in parser.records["Hunyuan"]["models"])
    assert "TokenHub API 2027-01-01 UTC" in page.read_text(encoding="utf-8")
    assert "tokenhub_api: '2027-01-01'" in (ROOT / "scripts/freshness-models.yml").read_text(encoding="utf-8")
    jev = next(fields for name, fields in parser.records.items() if name.startswith("Jev"))
    rate = next(row for row in jev["pricing"] if "$0.042" in row)
    assert any(unit in rate for unit in ("每百萬輸入 token", "每百万输入 token", "per million input tokens"))
    assert "Glimmer 1.5" in " ".join(parser.records["Muse"]["models"])
