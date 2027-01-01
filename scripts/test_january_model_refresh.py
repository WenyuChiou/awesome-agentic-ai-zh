"""Model facts checked on 2027-01-01 stay the same in all three languages."""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from model_reference_test_helpers import family_cells

ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("", ".en", ".zh-Hans")


def read(page: str, locale: str) -> str:
    return (ROOT / f"{page}{locale}.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("locale", LOCALES)
def test_kimi_flash_is_open_and_keeps_its_folder_warning(locale: str) -> None:
    kimi = family_cells(read("stages/01-llm-basics", locale), "Kimi")
    assert "`kimi-k3.2-flash`" in kimi[1]
    assert "$0.30/$0.006/$0.30/$1.20" in kimi[4]
    assert all(f"`{level}`" in kimi[6] for level in ("medium", "xhigh"))
    # Kimi's own guide says this model may look outside the folder it was given.
    assert any(word in kimi[6] for word in ("資料夾", "文件夹", "folders"))
    assert "https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart" in kimi[7].split()


@pytest.mark.parametrize("locale", LOCALES)
def test_exercise_four_calls_a_model_that_still_exists(locale: str) -> None:
    folder = "examples/stage-1/04-cross-provider"
    starter = (ROOT / folder / "starter.py").read_text(encoding="utf-8")
    assert "gpt-5-mini" not in starter and starter.count("gpt-6-luna") == 2
    readme = read(f"{folder}/README", locale)
    assert "[OpenAI / gpt-6-luna]" in readme
    # The retired name appears once, where the page explains why it was replaced.
    assert readme.count("gpt-5-mini") == 1 and "2026-12-11" in readme
    # OpenAI names a different replacement, so the page says why this one was picked.
    assert "gpt-6.1-terra" in readme and "https://developers.openai.com/api/docs/deprecations" in readme


def test_new_speech_and_image_models_match_across_languages() -> None:
    signatures = []
    for locale in LOCALES:
        text = read("stages/01-llm-basics", locale)
        qwen = text.split('id="model-family-qwen"', 1)[1].split("</details>", 1)[0]
        note = next(line for line in qwen.splitlines() if "qwen-audio-4-asr" in line)
        voice = next(line for line in read("stages/08-agent-interfaces", locale).splitlines() if "MiniCPM-o 5.5" in line)
        signatures.append((re.findall(r"<code>([^<]+)</code>", note), re.findall(r"\d{4}-\d\d-\d\d", note + voice), "Apache 2.0" in voice, "35B" in voice))
    assert signatures[0] == signatures[1] == signatures[2]
    assert signatures[0] == (["qwen-audio-4-asr", "qwen-audio-4-tts", "qwen-audio-4-live", "qwen-image-3.5"], ["2026-12-30", "2027-01-01"], True, True)
