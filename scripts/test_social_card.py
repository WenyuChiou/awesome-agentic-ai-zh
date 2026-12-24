"""The share card, the README and the docs site must tell a reader the same thing."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
CARDS = json.loads((ROOT / "scripts" / "social-card.json").read_text(encoding="utf-8"))
SUFFIX = {"zh-TW": "", "zh-Hans": ".zh-Hans", "en": ".en"}
NUMBER = re.compile(r"\d+(?:–\d+)?")


@pytest.mark.parametrize("locale", SUFFIX)
def test_card_shows_the_study_time_and_readers_of_the_readme(locale: str) -> None:
    card = CARDS[locale]
    readme = (ROOT / f"README{SUFFIX[locale]}.md").read_text(encoding="utf-8")
    time = re.search(r"\*\*(?:要花多久？|How long\?)\*\*([^*]+\*\*[^*]+)\*\*", readme)[1]
    on_card = " ".join([card["hours"], *(weeks for _, weeks in card["routes"])])
    assert NUMBER.findall(on_card) == NUMBER.findall(time)
    assert card["readers"] == re.findall(r'<td(?: nowrap)?>([^<]+)</td><td><a href="branches/', readme)


@pytest.mark.parametrize("locale", SUFFIX)
def test_text_for_screen_readers_names_the_tracks_on_the_card(locale: str) -> None:
    page = (ROOT / "docs" / "overrides" / "main.html").read_text(encoding="utf-8")
    names = [name for name, _ in CARDS[locale]["routes"]]
    assert (", " if locale == "en" else "、").join(names) in page


@pytest.mark.parametrize("locale", SUFFIX)
def test_card_is_a_size_github_accepts(locale: str) -> None:
    path = ROOT / "resources" / "ui" / "social" / CARDS[locale]["file"]
    assert path.stat().st_size < 1_000_000
    with Image.open(path) as card:
        assert card.size == (2560, 1280)


@pytest.mark.parametrize("locale", SUFFIX)
def test_shared_links_open_with_the_first_sentence_of_the_home_page(tmp_path: Path, locale: str) -> None:
    from mkdocs.config import load_config

    config = load_config(str(ROOT / "mkdocs.yml"), docs_dir=str(tmp_path))
    languages = {item["locale"]: item for item in config.plugins["i18n"].config.languages}
    home = (ROOT / f"index{SUFFIX[locale]}.md").read_text(encoding="utf-8")
    sentence = re.search(r"^# .+\n\n(.+)$", home, re.MULTILINE)[1]
    assert languages[locale]["site_description"] == sentence.replace("**", "")
