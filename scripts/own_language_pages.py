"""Outside pages that exist once per language, so each locale may link to its own."""
from __future__ import annotations


# (address, the part that names the language, the rest that must follow it)
_TRANSLATIONS = {"zh-TW": "translations/zh-TW/", "zh-Hans": "translations/zh-CN/", "en": ""}
OWN_LANGUAGE_PAGES = (
    ("https://docs.python.org/", {"zh-TW": "zh-tw/", "zh-Hans": "zh-cn/", "en": ""}, ""),
    ("https://github.com/microsoft/ai-agents-for-beginners/blob/main/", _TRANSLATIONS, ""),
    ("https://github.com/microsoft/mcp-for-beginners/blob/main/", _TRANSLATIONS, ""),
    ("https://support.google.com/docs/answer/2917686?hl=", {"zh-TW": "zh-Hant", "zh-Hans": "zh-Hans", "en": "en"}, ""),
    # Our own site puts the finished practice pages under the folder of each language.
    (
        "https://wenyuchiou.github.io/awesome-agentic-ai-zh/",
        {"zh-TW": "", "zh-Hans": "zh-Hans/", "en": "en/"},
        "examples/dinner/",
    ),
)


def without_own_language(text: str, locale: str) -> str:
    """Give the pages in the reader's own language one shared address, so locales compare equal.

    A link to another locale's page keeps its real address, so a comparison still reports it.
    """
    for address, languages, rest in OWN_LANGUAGE_PAGES:
        shared = address.replace("https://", "https://own-language.", 1) + rest
        text = text.replace(address + languages[locale] + rest, shared)
    return text
