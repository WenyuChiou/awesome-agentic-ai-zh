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
    # The card and the main picture still show five readers. The README also has a page for students.
    student = {"zh-TW": "學生、自學的人", "zh-Hans": "学生、自学的人", "en": "Students"}[locale]
    roles = re.findall(r'<td(?: nowrap)?>([^<]+)</td><td><a href="(?:branches|tracks/personal)/', readme)
    assert roles.count(student) == 1 and card["readers"] == [role for role in roles if role != student]


@pytest.mark.parametrize("locale", SUFFIX)
def test_both_pictures_and_the_readme_use_the_same_track_names(locale: str) -> None:
    names = [name for name, _ in CARDS[locale]["routes"]]
    home_map = json.loads((ROOT / "scripts" / "roadmap-labels.json").read_text(encoding="utf-8"))[locale]
    assert [home_map["cards"][track][0].split(" — ")[1] for track in "abc"] == names
    assert home_map["bc"]["rows"] == CARDS[locale]["parts"]
    assert home_map["hub"]["title"] == CARDS[locale]["extra"]
    assert home_map["base"]["note"] == CARDS[locale]["stages"]
    assert home_map["roles"] == CARDS[locale]["roles"]
    readme = (ROOT / f"README{SUFFIX[locale]}.md").read_text(encoding="utf-8")
    assert re.findall(r"^### <img[^>]+> (?:路線|路线|Track) [ABC](?:：|: )(.+)$", readme, re.M) == names
    assert re.findall(r"<strong>[ABC]<br>([^<]+)</strong>", readme) == names


@pytest.mark.parametrize("locale", SUFFIX)
def test_text_for_screen_readers_gives_each_track_and_its_weeks(locale: str) -> None:
    page = (ROOT / "docs" / "overrides" / "main.html").read_text(encoding="utf-8")
    for name, weeks in CARDS[locale]["routes"]:
        assert f"{name}{', ' if locale == 'en' else '，'}{weeks}" in page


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
