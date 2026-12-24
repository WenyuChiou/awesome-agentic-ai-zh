"""Pictures made by build-lesson-diagrams.cjs: same shape in three languages, right size, in use."""
from __future__ import annotations

import json
from pathlib import Path
import re
import struct

import pytest

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "scripts/lesson-diagrams.json").read_text(encoding="utf-8"))
BUILDER = (ROOT / "scripts/build-lesson-diagrams.cjs").read_text(encoding="utf-8")
ART = (ROOT / "scripts/lesson-art.cjs").read_text(encoding="utf-8")
SUFFIX = {"zh-TW": "", "en": ".en", "zh-Hans": ".zh-Hans"}
PAGE_SUFFIX = {"zh-TW": ".md", "en": ".en.md", "zh-Hans": ".zh-Hans.md"}


def shape(value):
    # Numbers are widths and text sizes. They follow the longest word, so each language may set its own.
    if isinstance(value, dict):
        return {key: shape(item) for key, item in value.items() if not isinstance(item, (int, float))}
    if isinstance(value, list):
        return [shape(item) for item in value]
    return "text"


def pages(language: str) -> str:
    suffix = PAGE_SUFFIX[language]
    folders = ("stages", "branches", "tracks", "resources")
    found = [path for folder in folders for path in (ROOT / folder).rglob("*.md")]
    found += [*ROOT.glob("CAPSTONE*.md"), *ROOT.glob("README*.md")]
    if language == "zh-TW":
        found = [path for path in found if not path.name.endswith((".en.md", ".zh-Hans.md"))]
    else:
        found = [path for path in found if path.name.endswith(suffix)]
    return "\n".join(path.read_text(encoding="utf-8") for path in found)


PAGES = {language: pages(language) for language in SUFFIX}


@pytest.mark.parametrize("name", DATA)
def test_three_languages_share_one_layout(name: str) -> None:
    languages = DATA[name]
    assert list(languages) == list(SUFFIX)
    assert shape(languages["en"]) == shape(languages["zh-TW"]) == shape(languages["zh-Hans"])
    assert f'"{name}": (b, t) =>' in BUILDER


@pytest.mark.parametrize("name", DATA)
def test_every_picture_is_built_and_used_in_its_own_language(name: str) -> None:
    for language, suffix in SUFFIX.items():
        picture = ROOT / f"resources/diagrams/{name}{suffix}.png"
        data = picture.read_bytes()
        assert struct.unpack(">II", data[16:24]) == (1672, 941), picture.name
        # The homepage shows the moving SVG built from the same picture.
        file = rf"{re.escape(picture.stem)}\.(?:png|svg)"
        alt = re.search(rf"!\[([^\]]+)\]\([./]*(?:resources/)?diagrams/{file}\)", PAGES[language])
        assert alt, f"no {language} page shows {picture.name}"
        # The alt text has to say what the picture says, not only name it.
        assert len(alt[1]) >= (60 if language == "en" else 30), picture.name


def test_english_words_have_no_cjk() -> None:
    for name, languages in DATA.items():
        assert not re.search(r"[\u3400-\u9fff\u201c\u201d\u2019]", json.dumps(languages["en"], ensure_ascii=False)), name


def test_every_layout_has_words_and_every_icon_exists() -> None:
    assert set(re.findall(r'^  "([a-z-]+)": \(b, t\) =>', BUILDER, re.M)) == set(DATA)
    drawn = set(re.findall(r'"([a-z][a-z-]*)": ', ART.split("const art = {", 1)[1]))
    painted = {path.stem for path in (ROOT / "resources/ui/course").glob("*.webp")}
    quoted = set(re.findall(r'"([a-z]+(?:-[a-z]+)*)"', BUILDER))
    # Every hand-drawn icon is used, and every painted one the builder names is on disk.
    assert drawn and drawn <= quoted, sorted(drawn - quoted)
    assert {name for name in quoted if "-" in name} - drawn - set(DATA) <= painted
