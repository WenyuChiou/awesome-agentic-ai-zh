"""The practice shop: offline, plainly fake, and the same in every language."""
from pathlib import Path
import re

import pytest

ROOT = Path(__file__).resolve().parents[1]
SHOP = ROOT / "examples/practice-shop"
LOCALES = {"zh-TW": "", "en": ".en", "zh-Hans": ".zh-Hans"}
SHARED = re.compile(r"^// .*\nconst \$ = .*?</script>", re.M | re.S)


def shop(locale):
    return (SHOP / f"index{LOCALES[locale]}.html").read_text(encoding="utf-8")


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
