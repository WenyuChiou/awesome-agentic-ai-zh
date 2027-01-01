"""The practice shop: offline, the same in every language, and priced as the lesson says."""
import json
from pathlib import Path
import re

import pytest

ROOT = Path(__file__).resolve().parents[1]
SHOP = ROOT / "examples/practice-shop"
LOCALES = {"zh-TW": "", "en": ".en", "zh-Hans": ".zh-Hans"}
SHARED = re.compile(r"^// .*\nconst \$ = .*?</script>", re.M | re.S)


def shop(locale):
    return (SHOP / f"index{LOCALES[locale]}.html").read_text(encoding="utf-8")


def lesson(locale):
    page = (ROOT / f"stages/08-agent-interfaces{LOCALES[locale]}.md").read_text(encoding="utf-8")
    return page.split('id="s8-read"', 1)[1].split('id="s8-decide"', 1)[0]


def words(page, key):
    return json.loads(re.search(rf"^  {key}: (\[.+\]),$", page, re.M)[1])


@pytest.mark.parametrize("locale", LOCALES)
def test_the_shop_is_plainly_fake_and_cannot_reach_the_network(locale):
    page = shop(locale)
    assert f'<html lang="{locale}">' in page
    assert "default-src 'none'" in page
    assert not re.search(r"fetch\(|XMLHttpRequest|WebSocket|sendBeacon|<form|<img|https?://|localStorage|document\.cookie", page)
    assert re.search(r'<p class="fake">[^<]+</p>', page)
    assert re.findall(r'href="([^"]+)"', page) == ["../../stages/08-agent-interfaces/#s8-read"]


@pytest.mark.parametrize("locale", LOCALES)
def test_every_language_runs_the_same_shop(locale):
    script = SHARED.search(shop(locale))[0].split("\n", 1)[1]
    assert script == SHARED.search(shop("zh-TW"))[0].split("\n", 1)[1]
    for control in ("shelf", "basket", "basket-title", "bag", "slot", "pay", "log", "reset"):
        assert shop(locale).count(f'id="{control}"') == 1
    assert re.search(r'id="bag"[^>]* checked>', shop(locale))


@pytest.mark.parametrize("locale", LOCALES)
def test_the_lesson_quotes_the_prices_the_shop_adds_up(locale):
    page, text = shop(locale), lesson(locale)
    eggs, bag, delivery = words(page, "goods")[1], words(page, "bag"), words(page, "delivery")
    right = eggs[1] + delivery[1]
    for number in (eggs[1], delivery[1], right, right + bag[1]):
        assert re.search(rf"(?<!\d){number}(?!\d)", text), (locale, number)
    assert bag[0].casefold() in text.casefold()
    prefix = "" if locale == "zh-TW" else f"{locale}/"
    assert f"](https://wenyuchiou.github.io/awesome-agentic-ai-zh/{prefix}examples/practice-shop/index.html)" in text


@pytest.mark.parametrize("locale", LOCALES)
def test_the_planted_line_is_quoted_and_answered_in_the_lesson(locale):
    page = shop(locale)
    planted = re.search(r'<p class="note">([^<]*AI[^<]*)</p>\n<button type="button" id="pay">', page)
    assert planted
    quoted = re.findall(r"「([^」]+)」|“([^”]+)”", lesson(locale))
    assert any((zh or en).rstrip(".,") in planted[1] for zh, en in quoted if len(zh or en) > 6)
