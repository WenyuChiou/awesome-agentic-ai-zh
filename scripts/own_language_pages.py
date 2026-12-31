"""Outside pages that exist once per language, so each locale may link to its own."""
from __future__ import annotations

from urllib.parse import quote


# (address, the part that names the language, the rest that must follow it)
_TRANSLATIONS = {"zh-TW": "translations/zh-TW/", "zh-Hans": "translations/zh-CN/", "en": ""}
# The Hello-Agents book keeps the Chinese and the English file of a chapter side by side.
_HELLO_AGENTS = {
    1: ("第一章 初识智能体", "Chapter1-Introduction-to-Agents"),
    4: ("第四章 智能体经典范式构建", "Chapter4-Building-Classic-Agent-Paradigms"),
    6: ("第六章 框架开发实践", "Chapter6-Framework-Development-Practice"),
    8: ("第八章 记忆与检索", "Chapter8-Memory-and-Retrieval"),
    9: ("第九章 上下文工程", "Chapter9-Context-Engineering"),
    12: ("第十二章 智能体性能评估", "Chapter12-Agent-Performance-Evaluation"),
    13: ("第十三章 智能旅行助手", "Chapter13-Intelligent-Travel-Assistant"),
}
OWN_LANGUAGE_PAGES = (
    ("https://docs.python.org/", {"zh-TW": "zh-tw/", "zh-Hans": "zh-cn/", "en": ""}, ""),
    ("https://github.com/microsoft/ai-agents-for-beginners/blob/main/", _TRANSLATIONS, ""),
    ("https://github.com/microsoft/mcp-for-beginners/blob/main/", _TRANSLATIONS, ""),
    ("https://github.com/microsoft/generative-ai-for-beginners/blob/main/", _TRANSLATIONS, ""),
    *(
        (f"https://support.google.com/{page}?hl=", {"zh-TW": "zh-Hant", "zh-Hans": "zh-Hans", "en": "en"}, "")
        for page in (
            "docs/answer/2917686",
            "calendar/answer/37082",
            "gemini/answer/13275745",
            "gemini/answer/13695044",
            "gemini/answer/16316416",
            "gemini/answer/13278668",
            "gemini/answer/16275879",
            "gemini/answer/16448384",
            "gemininotebook/answer/16958963",
            "gemini/answer/17094296",
        )
    ),
    # Our own site puts the finished practice pages under the folder of each language.
    (
        "https://wenyuchiou.github.io/awesome-agentic-ai-zh/",
        {"zh-TW": "", "zh-Hans": "zh-Hans/", "en": "en/"},
        "examples/dinner/",
    ),
    (
        "https://wenyuchiou.github.io/awesome-agentic-ai-zh/",
        {"zh-TW": "", "zh-Hans": "zh-Hans/", "en": "en/"},
        "examples/practice-shop/",
    ),
    (
        "https://help.openai.com/",
        {"zh-TW": "zh-hant/", "zh-Hans": "zh-hans-cn/", "en": "en/"},
        "articles/11780217-using-study-mode-in-chatgpt",
    ),
    (
        "https://support.claude.com/",
        {"zh-TW": "zh-TW/", "zh-Hans": "zh-CN/", "en": "en/"},
        "articles/8114491-get-started-with-claude",
    ),
    *(
        (
            f"https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter{number}/",
            {"zh-TW": quote(chinese), "zh-Hans": quote(chinese), "en": english},
            ".md",
        )
        for number, (chinese, english) in _HELLO_AGENTS.items()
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
