"""Reader, fact, resource, and mirror contracts for role-path migrations."""

from __future__ import annotations

import re
from datetime import date
from html import unescape
from pathlib import Path

import markdown
import pytest

from own_language_pages import without_own_language


ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "researcher": {
        "zh-TW": ROOT / "branches/for-researcher.md",
        "en": ROOT / "branches/for-researcher.en.md",
        "zh-Hans": ROOT / "branches/for-researcher.zh-Hans.md",
    },
    "developer": {
        "zh-TW": ROOT / "branches/for-developer.md",
        "en": ROOT / "branches/for-developer.en.md",
        "zh-Hans": ROOT / "branches/for-developer.zh-Hans.md",
    },
    "student": {
        "zh-TW": ROOT / "branches/for-student.md",
        "en": ROOT / "branches/for-student.en.md",
        "zh-Hans": ROOT / "branches/for-student.zh-Hans.md",
    },
    "teacher": {
        "zh-TW": ROOT / "branches/for-teacher.md",
        "en": ROOT / "branches/for-teacher.en.md",
        "zh-Hans": ROOT / "branches/for-teacher.zh-Hans.md",
    },
    "knowledge-worker": {
        "zh-TW": ROOT / "branches/for-knowledge-worker.md",
        "en": ROOT / "branches/for-knowledge-worker.en.md",
        "zh-Hans": ROOT / "branches/for-knowledge-worker.zh-Hans.md",
    },
    # Track A keeps its settings, plans and full resource table on one look-up page.
    "everyday-user": {
        "zh-TW": ROOT / "resources/personal-assistant-reference.md",
        "en": ROOT / "resources/personal-assistant-reference.en.md",
        "zh-Hans": ROOT / "resources/personal-assistant-reference.zh-Hans.md",
    },
}
TRACK_A_ENTRY = {
    "zh-TW": ROOT / "branches/for-everyday-users.md",
    "en": ROOT / "branches/for-everyday-users.en.md",
    "zh-Hans": ROOT / "branches/for-everyday-users.zh-Hans.md",
}

CORE_TERMS = {
    "student": (
        "Retrieval Practice",
        "Hint",
        "Follow-up Question",
        "Study Mode",
        "Hallucination",
        "Academic Integrity",
    ),
    "researcher": (
        "Source",
        "Claim",
        "Citation",
        "Source Verification",
        "Literature RAG",
        "Reproducibility",
        "Private Data",
        "Human Review",
    ),
    "developer": (
        "IDE／Surface",
        "Coding Agent／Harness",
        "Provider／Router",
        "Model／Runtime",
        "Sandbox",
        "Approval",
        "Diff／Rollback",
        "Eval／Observability",
    ),
    "teacher": (
        "Learning Objective",
        "Scaffolding",
        "Rubric",
        "Formative Assessment",
        "AI Literacy",
        "Student Data",
        "Human Review",
        "Academic Integrity",
    ),
    "knowledge-worker": (
        "Source",
        "Action Item",
        "Knowledge Base",
        "Private Data",
        "Human Review",
        "App／Connector",
        "MCP Server",
        "Workflow Automation",
        "Approval Gate",
    ),
}
TRACK_A_TERMS = (
    ("Personal Agent", "Action Item", "Output Format", "Source"),
    ("Connector", "Permission", "Approval Gate", "Revoke"),
    ("Skill", "Style Example", "Description", "Test Case"),
    ("Schedule", "Workflow", "Run History", "Prompt Injection"),
)

# A page that exists once per language is compared under one shared address.
RESOURCE_PAIRS = {
    "student": (
        ("https://own-language.support.google.com/gemininotebook/answer/16958963?hl=", "⭐⭐⭐⭐⭐"),
        ("https://own-language.support.google.com/gemini/answer/16275879?hl=", "⭐⭐⭐⭐"),
        ("https://github.com/ankitects/anki", "⭐⭐⭐⭐⭐"),
        ("https://github.com/freeCodeCamp/freeCodeCamp", "⭐⭐⭐⭐"),
        ("https://github.com/HKUDS/DeepTutor", "⭐⭐⭐⭐"),
        ("https://github.com/THU-MAIC/OpenMAIC", "⭐⭐⭐⭐"),
    ),
    "researcher": (
        ("https://notebooklm.google.com/", "⭐⭐⭐⭐⭐"),
        ("https://www.zotero.org/", "⭐⭐⭐⭐⭐"),
        ("https://github.com/Future-House/paper-qa", "⭐⭐⭐⭐⭐"),
        ("https://github.com/assafelovic/gpt-researcher", "⭐⭐⭐⭐"),
        ("https://github.com/stanford-oval/storm", "⭐⭐⭐⭐"),
        ("https://github.com/kaixindelele/ChatPaper", "⭐⭐⭐⭐⭐"),
        ("https://github.com/MuiseDestiny/zotero-gpt", "⭐⭐⭐⭐"),
        ("https://github.com/asreview/asreview", "⭐⭐⭐⭐"),
        ("https://github.com/treeverse/dvc", "⭐⭐⭐⭐⭐"),
        ("https://github.com/mlflow/mlflow", "⭐⭐⭐⭐⭐"),
        ("https://zenodo.org/", "⭐⭐⭐⭐⭐"),
        ("https://github.com/jupyterhub/repo2docker", "⭐⭐⭐⭐"),
        ("https://github.com/flonat/flonat-research", "⭐⭐⭐"),
        ("https://github.com/SakanaAI/AI-Scientist-v2", "⭐⭐⭐⭐"),
        ("https://github.com/langchain-ai/open_deep_research", "⭐⭐⭐"),
    ),
    "developer": (
        ("https://code.claude.com/docs/en/overview", "⭐⭐⭐⭐⭐"),
        ("https://github.com/openai/codex", "⭐⭐⭐⭐⭐"),
        ("https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github", "⭐⭐⭐⭐⭐"),
        ("https://docs.grok.com/build", "⭐⭐⭐⭐⭐"),
        ("https://antigravity.google/docs/getting-started/", "⭐⭐⭐⭐"),
        ("https://github.com/anomalyco/opencode", "⭐⭐⭐⭐⭐"),
        ("https://github.com/earendil-works/pi", "⭐⭐⭐⭐"),
        ("https://github.com/Aider-AI/aider", "⭐⭐⭐⭐⭐"),
        ("https://github.com/aaif-goose/goose", "⭐⭐⭐⭐"),
        ("https://github.com/cline/cline", "⭐⭐⭐⭐⭐"),
        ("https://github.com/OpenHands/OpenHands", "⭐⭐⭐⭐"),
        ("https://github.com/obra/superpowers", "⭐⭐⭐⭐"),
        ("https://github.com/yamadashy/repomix", "⭐⭐⭐⭐⭐"),
        ("https://github.com/continuedev/continue", "⭐⭐⭐⭐"),
    ),
    "teacher": (
        ("https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research?hub=387", "⭐⭐⭐⭐⭐"),
        ("https://education.ec.europa.eu/focus-topics/digital-education/actions/plan/ethical-guidelines-for-educators-on-using-artificial-intelligence", "⭐⭐⭐⭐⭐"),
        ("https://www.teachai.org/toolkit", "⭐⭐⭐⭐⭐"),
        ("https://www.anthropic.com/news/claude-for-teachers", "⭐⭐⭐⭐"),
        ("https://openai.com/index/chatgpt-for-teachers/", "⭐⭐⭐⭐"),
        ("https://support.google.com/gemininotebook/answer/16337734", "⭐⭐⭐⭐⭐"),
        ("https://github.com/huggingface/agents-course", "⭐⭐⭐⭐⭐"),
        ("https://github.com/datawhalechina/hello-agents", "⭐⭐⭐⭐⭐"),
        ("https://github.com/microsoft/ai-agents-for-beginners", "⭐⭐⭐⭐"),
        ("https://github.com/anthropics/skills", "⭐⭐⭐⭐⭐"),
        ("https://github.com/obra/superpowers", "⭐⭐⭐⭐"),
        ("https://github.com/f/prompts.chat", "⭐⭐⭐"),
    ),
    "knowledge-worker": (
        ("https://help.openai.com/en/articles/11487775-connectors-in", "⭐⭐⭐⭐⭐"),
        ("https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory", "⭐⭐⭐⭐⭐"),
        ("https://support.google.com/gemini/answer/14959807?co=GENIE.Platform%3DDesktop", "⭐⭐⭐⭐⭐"),
        ("https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-connectors", "⭐⭐⭐⭐⭐"),
        ("https://github.com/n8n-io/n8n", "⭐⭐⭐⭐⭐"),
        ("https://academy.make.com/courses/FoundationC01?pc=workflow", "⭐⭐⭐⭐"),
        ("https://learn.microsoft.com/en-us/training/powerplatform/power-automate", "⭐⭐⭐⭐"),
        ("https://help.zapier.com/hc/en-us/articles/22234847450893-Zap-workflows-quick-start-guide", "⭐⭐⭐⭐"),
        ("https://github.com/langflow-ai/langflow", "⭐⭐⭐⭐"),
        ("https://github.com/langgenius/dify", "⭐⭐⭐⭐"),
        ("https://github.com/khoj-ai/khoj", "⭐⭐⭐⭐"),
        ("https://github.com/lobehub/lobehub", "⭐⭐⭐⭐⭐"),
        ("https://github.com/Mintplex-Labs/anything-llm", "⭐⭐⭐⭐⭐"),
        ("https://github.com/obra/superpowers", "⭐⭐⭐⭐"),
        ("https://modelcontextprotocol.io/registry/about", "⭐⭐⭐⭐"),
    ),
    "everyday-user": (
        ("https://claude.ai", "⭐⭐⭐⭐⭐"),
        ("https://chatgpt.com", "⭐⭐⭐⭐⭐"),
        ("https://gemini.google.com", "⭐⭐⭐⭐"),
        ("https://perplexity.ai", "⭐⭐⭐⭐"),
        ("https://learn.chatgpt.com/docs/dots", "⭐⭐⭐"),
        ("https://support.claude.com/en/articles/17631495-get-started-with-claude-duet", "⭐⭐⭐"),
        ("https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/", "⭐⭐⭐"),
        ("https://docs.grok.com/grok-bot/overview", "⭐⭐⭐"),
        ("https://instinct.com/", "⭐⭐⭐"),
        ("https://tab.bot/", "⭐⭐⭐"),
        ("https://www.tomo.ai/about", "⭐⭐⭐"),
        ("https://poke.com/", "⭐⭐⭐"),
        ("https://help.openai.com/en/articles/10032626-how-do-i-prompt-chatgpt-effectively", "⭐⭐⭐⭐⭐"),
        ("https://own-language.support.claude.com/articles/8114491-get-started-with-claude", "⭐⭐⭐⭐⭐"),
        ("https://help.openai.com/en/articles/11487775-connectors-in", "⭐⭐⭐⭐⭐"),
        ("https://support.google.com/gemini/answer/13594961", "⭐⭐⭐⭐⭐"),
        ("https://github.com/f/prompts.chat", "⭐⭐⭐⭐"),
    ),
}

ROWGROUPS = {
    "student": (2, 2, 2),
    "researcher": (3, 4, 5, 2, 1),
    "developer": (5, 6, 2, 1),
    "teacher": (3, 3, 3, 3),
    "knowledge-worker": (4, 4, 2, 3, 2),
    "everyday-user": (4, 8, 4, 1),
}

VISIBLE_STARTING_URLS = {
    "student": tuple(url for url, _rating in RESOURCE_PAIRS["student"]),
    "researcher": (
        *(url for url, _rating in RESOURCE_PAIRS["researcher"]),
    ),
    "developer": (
        *(url for url, _rating in RESOURCE_PAIRS["developer"]),
    ),
    "teacher": tuple(url for url, _rating in RESOURCE_PAIRS["teacher"]),
    "knowledge-worker": tuple(url for url, _rating in RESOURCE_PAIRS["knowledge-worker"]),
    "everyday-user": tuple(url for url, _rating in RESOURCE_PAIRS["everyday-user"]),
}

VISIBLE_FIVE_STAR_COUNTS = {
    "student": 5,
    "researcher": 10,
    "developer": 8,
    "teacher": 10,
    "knowledge-worker": 7,
    "everyday-user": 6,
}

DETAIL_COUNTS = {
    "student": 2,
    "researcher": 4,
    "developer": 3,
    "teacher": 5,
    "knowledge-worker": 3,
    "everyday-user": 3,
}

RESEARCHER_REQUIRED_READING_URLS = (
    "https://support.google.com/gemininotebook/answer/16179559",
    "https://support.google.com/gemininotebook/answer/17004255",
    "https://www.zotero.org/support/quick_start_guide",
    "https://github.com/Future-House/paper-qa",
    "https://doc.dvc.org/command-reference",
    "https://help.zenodo.org/docs/get-started/quickstart/",
)

DEVELOPER_REQUIRED_READING_URLS = (
    "https://code.claude.com/docs/en/permissions",
    "https://learn.chatgpt.com/docs/agent-approvals-security",
    "https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github",
    "https://github.com/earendil-works/pi#permissions--containerization",
    "https://openrouter.ai/docs/guides/routing/provider-selection",
    "https://docs.ollama.com/",
)

KNOWLEDGE_WORKER_REQUIRED_READING_URLS = (
    "https://help.openai.com/en/articles/11487775-connectors-in",
    "https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory",
    "https://support.google.com/gemini/answer/14959807?co=GENIE.Platform%3DDesktop",
    "https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-connectors",
    "https://modelcontextprotocol.io/registry/about",
    "https://help.zapier.com/hc/en-us/articles/22234847450893-Zap-workflows-quick-start-guide",
)

EVERYDAY_USER_REQUIRED_READING_URLS = (
    "https://help.openai.com/en/articles/10032626-how-do-i-prompt-chatgpt-effectively",
    "https://own-language.support.claude.com/articles/8114491-get-started-with-claude",
    "https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt",
    "https://support.google.com/gemini/answer/13594961",
    "https://support.claude.com/en/articles/12512198-how-to-create-custom-skills",
    "https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt",
)

DEVELOPER_EXERCISE_SAFETY = {
    "zh-TW": (
        "等我明確同意才能寫檔。",
        "不要 push、merge 或 deploy。",
        "不要用會清掉整個工作區的指令。",
    ),
    "en": (
        "Wait for my explicit approval to write.",
        "Do not push, merge, or deploy.",
        "never clear the whole worktree.",
    ),
    "zh-Hans": (
        "等我明确同意才能写文件。",
        "不要 push、merge 或 deploy。",
        "不要清空整个工作区。",
    ),
}

DEVELOPER_EXERCISE_BOUNDS = {
    "zh-TW": ("## 🛠 第一個練習", "## 📚 先選一個入口"),
    "en": ("## 🛠 First exercise", "## 📚 Choose an entry point"),
    "zh-Hans": ("## 🛠 第一个练习", "## 📚 先选一个入口"),
}

DEVELOPER_NON_SYNONYM_TEXT = {
    "zh-TW": (
        "不代表它只能在 IDE 裡工作",
        "兩者常放在同一產品裡，但不是同一個意思",
    ),
    "en": (
        "does not mean it only works in an IDE",
        "They may be in one product but are not the same thing",
    ),
    "zh-Hans": (
        "不代表它只能在 IDE 中工作",
        "两者常在同一产品中，但含义不同",
    ),
}

PI_NO_BUILT_IN_SANDBOX = {
    "zh-TW": "沒有內建 sandbox，要自行隔離",
    "en": "no built-in Sandbox, so isolate it yourself",
    "zh-Hans": "没有内置 sandbox，需自行隔离",
}

TRACK_A_PAGES = ("A1-read-messages", "A2-check-calendar", "A3-save-the-method", "A4-every-sunday")
# Old addresses of the four stops. They now land on the matching row of the entry page.
TRACK_A_STOPS = ("reminder-practice", "agent-permissions", "make-a-skill", "build-a-workflow")


def _track_a(number: int, locale: str) -> Path:
    suffix = "" if locale == "zh-TW" else f".{locale}"
    return ROOT / f"tracks/personal/{TRACK_A_PAGES[number - 1]}{suffix}.md"


VISIBLE_LANDMARKS = {
    "student": ("## 📌", "## 🎯", "## 🧩", "## 🛡", "## 🛠", "## 🌱", "## 📚", "## ⭐", "## 🙋", "## ✅"),
    "researcher": ("## 📌", "## 🎯", "## 🧩", "## 🛠", "## 📚", "## 📖", "## ⭐", "## ✅"),
    "developer": ("## 📌", "## 🎯", "## 🧩", "## 🛠", "## 📚", "## 📖", "## ⭐", "## ✅"),
    "teacher": ("## 📌", "## 🎯", "## 🧩", "## 🛡", "## 🛠", "## 📚", "## ⭐", "## ✅"),
    "knowledge-worker": ("## 📌", "## 🎯", "## 🧩", "## 🛠", "## 📚", "## 📖", "## ⭐", "## ✅"),
    "everyday-user": ('id="product-settings"', "## 🗺", "## 📖", "## ⭐", "## 🙋"),
}

RESOURCE_STATUS = {
    "https://own-language.support.google.com/gemininotebook/answer/16958963?hl=": "available",
    "https://own-language.support.google.com/gemini/answer/16275879?hl=": "available",
    "https://github.com/ankitects/anki": "active",
    "https://github.com/freeCodeCamp/freeCodeCamp": "active",
    "https://github.com/HKUDS/DeepTutor": "active",
    "https://github.com/THU-MAIC/OpenMAIC": "active",
    "https://support.claude.com/en/articles/17631495-get-started-with-claude-duet": "commercial",
    "https://instinct.com/": "commercial",
    "https://tab.bot/": "commercial",
    "https://www.tomo.ai/about": "commercial",
    "https://poke.com/": "free-paid-plans",
    "https://learn.chatgpt.com/docs/dots": "commercial",
    "https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/": "limited",
    "https://docs.grok.com/grok-bot/overview": "commercial",
    "https://notebooklm.google.com/": "available",
    "https://www.zotero.org/": "available",
    "https://github.com/Future-House/paper-qa": "active",
    "https://github.com/assafelovic/gpt-researcher": "active",
    "https://github.com/stanford-oval/storm": "usable",
    "https://github.com/kaixindelele/ChatPaper": "usable",
    "https://github.com/MuiseDestiny/zotero-gpt": "usable",
    "https://github.com/asreview/asreview": "active",
    "https://github.com/treeverse/dvc": "active",
    "https://github.com/mlflow/mlflow": "active",
    "https://zenodo.org/": "available",
    "https://github.com/jupyterhub/repo2docker": "active",
    "https://github.com/flonat/flonat-research": "active",
    "https://github.com/SakanaAI/AI-Scientist-v2": "research",
    "https://github.com/langchain-ai/open_deep_research": "archived",
    "https://code.claude.com/docs/en/overview": "commercial",
    "https://github.com/openai/codex": "active",
    "https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github": "commercial",
    "https://github.com/anomalyco/opencode": "active",
    "https://github.com/earendil-works/pi": "active",
    "https://github.com/Aider-AI/aider": "usable",
    "https://github.com/aaif-goose/goose": "active",
    "https://docs.grok.com/build": "commercial",
    "https://antigravity.google/docs/getting-started/": "commercial",
    "https://github.com/cline/cline": "active",
    "https://github.com/continuedev/continue": "read-only",
    "https://github.com/OpenHands/OpenHands": "active",
    "https://github.com/obra/superpowers": "active",
    "https://github.com/yamadashy/repomix": "active",
    "https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research?hub=387": "current",
    "https://education.ec.europa.eu/focus-topics/digital-education/actions/plan/ethical-guidelines-for-educators-on-using-artificial-intelligence": "current",
    "https://www.teachai.org/toolkit": "current",
    "https://www.anthropic.com/news/claude-for-teachers": "limited",
    "https://openai.com/index/chatgpt-for-teachers/": "limited",
    "https://support.google.com/gemininotebook/answer/16337734": "available",
    "https://github.com/huggingface/agents-course": "active",
    "https://github.com/datawhalechina/hello-agents": "active",
    "https://github.com/microsoft/ai-agents-for-beginners": "active",
    "https://github.com/anthropics/skills": "active",
    "https://github.com/f/prompts.chat": "active",
    "https://help.openai.com/en/articles/11487775-connectors-in": "commercial",
    "https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory": "commercial",
    "https://support.google.com/gemini/answer/14959807?co=GENIE.Platform%3DDesktop": "commercial",
    "https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-connectors": "commercial",
    "https://github.com/n8n-io/n8n": "active",
    "https://academy.make.com/courses/FoundationC01?pc=workflow": "commercial",
    "https://learn.microsoft.com/en-us/training/powerplatform/power-automate": "commercial",
    "https://help.zapier.com/hc/en-us/articles/22234847450893-Zap-workflows-quick-start-guide": "commercial",
    "https://github.com/langflow-ai/langflow": "active",
    "https://github.com/langgenius/dify": "active",
    "https://github.com/khoj-ai/khoj": "active",
    "https://github.com/lobehub/lobehub": "active",
    "https://github.com/Mintplex-Labs/anything-llm": "active",
    "https://modelcontextprotocol.io/registry/about": "preview",
    "https://claude.ai": "available",
    "https://chatgpt.com": "available",
    "https://gemini.google.com": "available",
    "https://perplexity.ai": "available",
    "https://help.openai.com/en/articles/10032626-how-do-i-prompt-chatgpt-effectively": "current",
    "https://own-language.support.claude.com/articles/8114491-get-started-with-claude": "current",
    "https://support.google.com/gemini/answer/13594961": "current",
}

STATUS_TOKENS = {
    "free-paid-plans": {"zh-TW": "免費／付費方案", "en": "Free/paid plans", "zh-Hans": "免费／付费方案"},
    "available": {"zh-TW": "正式可用", "en": "Available", "zh-Hans": "正式可用"},
    "active": {"zh-TW": "活躍", "en": "Active", "zh-Hans": "活跃"},
    "usable": {"zh-TW": "可用", "en": "Usable", "zh-Hans": "可用"},
    "research": {"zh-TW": "研究參考", "en": "Research reference", "zh-Hans": "研究参考"},
    "archived": {"zh-TW": "已封存", "en": "archived", "zh-Hans": "已归档"},
    "commercial": {"zh-TW": "商業", "en": "Commercial", "zh-Hans": "商业"},
    "read-only": {"zh-TW": "read-only", "en": "Read-only", "zh-Hans": "read-only"},
    "current": {"zh-TW": "現行", "en": "Current", "zh-Hans": "现行"},
    "limited": {"zh-TW": "限區可用", "en": "Region-limited", "zh-Hans": "限区可用"},
    "preview": {"zh-TW": "Preview", "en": "Preview", "zh-Hans": "Preview"},
    "research-preview": {"zh-TW": "研究預覽", "en": "research preview", "zh-Hans": "研究预览"},
}

RESOURCE_LICENSE_OR_SERVICE = {
    "https://own-language.support.google.com/gemininotebook/answer/16958963?hl=": {"zh-TW": "雲端服務", "en": "cloud service", "zh-Hans": "云服务"},
    "https://own-language.support.google.com/gemini/answer/16275879?hl=": {"zh-TW": "雲端服務", "en": "cloud service", "zh-Hans": "云服务"},
    "https://github.com/ankitects/anki": "AGPL-3.0",
    "https://github.com/freeCodeCamp/freeCodeCamp": "BSD-3-Clause",
    "https://github.com/HKUDS/DeepTutor": "Apache-2.0",
    "https://github.com/THU-MAIC/OpenMAIC": "MIT",
    "https://support.claude.com/en/articles/17631495-get-started-with-claude-duet": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://instinct.com/": {"zh-TW": "商業服務", "en": "commercial service", "zh-Hans": "商业服务"},
    "https://tab.bot/": {"zh-TW": "商業服務", "en": "commercial service", "zh-Hans": "商业服务"},
    "https://www.tomo.ai/about": {"zh-TW": "商業服務", "en": "commercial service", "zh-Hans": "商业服务"},
    "https://poke.com/": {"zh-TW": "訊息式個人助手", "en": "messaging personal agent", "zh-Hans": "消息式个人助手"},
    "https://learn.chatgpt.com/docs/dots": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://docs.grok.com/grok-bot/overview": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://notebooklm.google.com/": {"zh-TW": "雲端服務", "en": "cloud service", "zh-Hans": "云服务"},
    "https://www.zotero.org/": {"zh-TW": "桌面", "en": "desktop", "zh-Hans": "桌面"},
    "https://github.com/Future-House/paper-qa": "Apache-2.0",
    "https://github.com/assafelovic/gpt-researcher": "Apache-2.0",
    "https://github.com/stanford-oval/storm": "MIT",
    "https://github.com/kaixindelele/ChatPaper": "MITNC-1.0",
    "https://github.com/MuiseDestiny/zotero-gpt": "AGPL-3.0",
    "https://github.com/asreview/asreview": "Apache-2.0",
    "https://github.com/treeverse/dvc": "Apache-2.0",
    "https://github.com/mlflow/mlflow": "Apache-2.0",
    "https://zenodo.org/": {"zh-TW": "雲端服務", "en": "cloud service", "zh-Hans": "云服务"},
    "https://github.com/jupyterhub/repo2docker": "BSD-3-Clause",
    "https://github.com/flonat/flonat-research": "MIT",
    "https://github.com/SakanaAI/AI-Scientist-v2": "source-code license",
    "https://github.com/langchain-ai/open_deep_research": "MIT",
    "https://code.claude.com/docs/en/overview": {"zh-TW": "商業", "en": "Commercial", "zh-Hans": "商业"},
    "https://github.com/openai/codex": {
        "zh-TW": "repo 程式碼為 Apache-2.0，app／cloud 依服務條款",
        "en": "repository code is Apache-2.0, while app/cloud follow their service terms",
        "zh-Hans": "repo 代码为 Apache-2.0，app／cloud 依服务条款",
    },
    "https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github": {"zh-TW": "商業", "en": "Commercial", "zh-Hans": "商业"},
    "https://github.com/anomalyco/opencode": "MIT",
    "https://github.com/earendil-works/pi": "MIT",
    "https://github.com/Aider-AI/aider": "Apache-2.0",
    "https://github.com/aaif-goose/goose": "Apache-2.0",
    "https://docs.grok.com/build": {"zh-TW": "商業", "en": "Commercial", "zh-Hans": "商业"},
    "https://antigravity.google/docs/getting-started/": {"zh-TW": "商業", "en": "Commercial", "zh-Hans": "商业"},
    "https://github.com/cline/cline": "Apache-2.0",
    "https://github.com/continuedev/continue": "Apache-2.0",
    "https://github.com/OpenHands/OpenHands": "MIT",
    "https://github.com/obra/superpowers": "MIT",
    "https://github.com/yamadashy/repomix": "MIT",
    "https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research?hub=387": {"zh-TW": "官方指引", "en": "official guidance", "zh-Hans": "官方指南"},
    "https://education.ec.europa.eu/focus-topics/digital-education/actions/plan/ethical-guidelines-for-educators-on-using-artificial-intelligence": {"zh-TW": "官方指引", "en": "official guidance", "zh-Hans": "官方指南"},
    "https://www.teachai.org/toolkit": {"zh-TW": "教育工具包", "en": "education toolkit", "zh-Hans": "教育工具包"},
    "https://www.anthropic.com/news/claude-for-teachers": {"zh-TW": "雲端服務", "en": "cloud service", "zh-Hans": "云服务"},
    "https://openai.com/index/chatgpt-for-teachers/": {"zh-TW": "雲端服務", "en": "cloud service", "zh-Hans": "云服务"},
    "https://support.google.com/gemininotebook/answer/16337734": {"zh-TW": "雲端服務", "en": "cloud service", "zh-Hans": "云服务"},
    "https://github.com/huggingface/agents-course": "Apache-2.0",
    "https://github.com/datawhalechina/hello-agents": "CC BY-NC-SA 4.0",
    "https://github.com/microsoft/ai-agents-for-beginners": "MIT",
    "https://github.com/anthropics/skills": {"zh-TW": "各資料夾授權", "en": "per-folder licenses", "zh-Hans": "各文件夹授权"},
    "https://github.com/f/prompts.chat": {"zh-TW": "MIT／CC0", "en": "MIT / CC0", "zh-Hans": "MIT／CC0"},
    "https://help.openai.com/en/articles/11487775-connectors-in": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://support.google.com/gemini/answer/14959807?co=GENIE.Platform%3DDesktop": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-connectors": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://github.com/n8n-io/n8n": "Sustainable Use License",
    "https://academy.make.com/courses/FoundationC01?pc=workflow": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://learn.microsoft.com/en-us/training/powerplatform/power-automate": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://help.zapier.com/hc/en-us/articles/22234847450893-Zap-workflows-quick-start-guide": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://github.com/langflow-ai/langflow": "MIT",
    "https://github.com/langgenius/dify": {"zh-TW": "修改版 Apache-2.0", "en": "modified Apache-2.0", "zh-Hans": "修改版 Apache-2.0"},
    "https://github.com/khoj-ai/khoj": "AGPL-3.0",
    "https://github.com/lobehub/lobehub": "LobeHub Community License",
    "https://github.com/Mintplex-Labs/anything-llm": "MIT",
    "https://modelcontextprotocol.io/registry/about": {"zh-TW": "官方目錄", "en": "official list", "zh-Hans": "官方目录"},
    "https://claude.ai": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://chatgpt.com": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://gemini.google.com": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://perplexity.ai": {"zh-TW": "商業雲端服務", "en": "commercial cloud service", "zh-Hans": "商业云服务"},
    "https://help.openai.com/en/articles/10032626-how-do-i-prompt-chatgpt-effectively": {"zh-TW": "官方指引", "en": "official guidance", "zh-Hans": "官方指南"},
    "https://own-language.support.claude.com/articles/8114491-get-started-with-claude": {"zh-TW": "官方指引", "en": "official guidance", "zh-Hans": "官方指南"},
    "https://support.google.com/gemini/answer/13594961": {"zh-TW": "官方隱私指引", "en": "official privacy guidance", "zh-Hans": "官方隐私指南"},
}

RESOURCE_LIMIT_TOKENS = {
    "https://own-language.support.google.com/gemininotebook/answer/16958963?hl=": {"zh-TW": "資料錯了題目也會錯", "en": "wrong notes", "zh-Hans": "资料错了题目也会错"},
    "https://own-language.support.google.com/gemini/answer/16275879?hl=": {"zh-TW": "課本", "en": "textbook", "zh-Hans": "课本"},
    "https://github.com/ankitects/anki": {"zh-TW": "卡片要自己做", "en": "make the cards", "zh-Hans": "卡片要自己做"},
    "https://github.com/freeCodeCamp/freeCodeCamp": {"zh-TW": "另有版權", "en": "own copyright", "zh-Hans": "另有版权"},
    "https://github.com/HKUDS/DeepTutor": {"zh-TW": "模型", "en": "model", "zh-Hans": "模型"},
    "https://github.com/THU-MAIC/OpenMAIC": {"zh-TW": "終端機", "en": "terminal", "zh-Hans": "终端"},
    "https://support.claude.com/en/articles/17631495-get-started-with-claude-duet": {"zh-TW": "記憶", "en": "memory", "zh-Hans": "记忆"},
    "https://instinct.com/": {"zh-TW": "18 歲", "en": "18+", "zh-Hans": "18 岁"},
    "https://tab.bot/": {"zh-TW": "候補", "en": "waitlist", "zh-Hans": "候补"},
    "https://www.tomo.ai/about": {"zh-TW": "群聊", "en": "groups include others’ data", "zh-Hans": "群聊"},
    "https://poke.com/": {"zh-TW": "Maximum Privacy", "en": "Maximum Privacy", "zh-Hans": "Maximum Privacy"},
    "https://learn.chatgpt.com/docs/dots": {"zh-TW": "方案", "en": "plan", "zh-Hans": "方案"},
    "https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/": {"zh-TW": "核准", "en": "approval", "zh-Hans": "批准"},
    "https://docs.grok.com/grok-bot/overview": {"zh-TW": "共用", "en": "share", "zh-Hans": "共享"},
    "https://notebooklm.google.com/": {"zh-TW": "citation", "en": "citations", "zh-Hans": "引用"},
    "https://www.zotero.org/": {"zh-TW": "研究品質", "en": "research quality", "zh-Hans": "研究质量"},
    "https://github.com/Future-House/paper-qa": {"zh-TW": "評測", "en": "evaluate", "zh-Hans": "评测"},
    "https://github.com/assafelovic/gpt-researcher": {"zh-TW": "引用", "en": "citation", "zh-Hans": "引用"},
    "https://github.com/stanford-oval/storm": {"zh-TW": "依賴", "en": "dependencies", "zh-Hans": "依赖"},
    "https://github.com/kaixindelele/ChatPaper": {"zh-TW": "Anthropic", "en": "Anthropic", "zh-Hans": "Anthropic"},
    "https://github.com/MuiseDestiny/zotero-gpt": {"zh-TW": "模型", "en": "model", "zh-Hans": "模型"},
    "https://github.com/asreview/asreview": {"zh-TW": "人工篩選", "en": "human screening", "zh-Hans": "人工筛选"},
    "https://github.com/treeverse/dvc": {"zh-TW": "資料版本", "en": "data versions", "zh-Hans": "数据版本"},
    "https://github.com/mlflow/mlflow": {"zh-TW": "run", "en": "runs", "zh-Hans": "run"},
    "https://zenodo.org/": {"zh-TW": "私人資料", "en": "private data", "zh-Hans": "私人资料"},
    "https://github.com/jupyterhub/repo2docker": {"zh-TW": "container", "en": "container", "zh-Hans": "container"},
    "https://github.com/flonat/flonat-research": {"zh-TW": "領域", "en": "field", "zh-Hans": "领域"},
    "https://github.com/SakanaAI/AI-Scientist-v2": {"zh-TW": "作者", "en": "authors", "zh-Hans": "作者"},
    "https://github.com/langchain-ai/open_deep_research": {"zh-TW": "現行預設", "en": "current default", "zh-Hans": "现行默认"},
    "https://code.claude.com/docs/en/overview": {"zh-TW": "permission", "en": "permission", "zh-Hans": "permission"},
    "https://github.com/openai/codex": {"zh-TW": "approval", "en": "approval", "zh-Hans": "approval"},
    "https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github": {"zh-TW": "人工", "en": "human", "zh-Hans": "人工"},
    "https://github.com/anomalyco/opencode": {"zh-TW": "AGENTS.md", "en": "AGENTS.md", "zh-Hans": "AGENTS.md"},
    "https://github.com/earendil-works/pi": {"zh-TW": "sandbox", "en": "sandbox", "zh-Hans": "sandbox"},
    "https://github.com/Aider-AI/aider": {"zh-TW": "hook", "en": "hooks", "zh-Hans": "hook"},
    "https://github.com/aaif-goose/goose": {"zh-TW": "權限", "en": "privilege", "zh-Hans": "权限"},
    "https://docs.grok.com/build": {"zh-TW": "權限", "en": "permissions", "zh-Hans": "权限"},
    "https://antigravity.google/docs/getting-started/": {"zh-TW": "預設可能不問就改檔", "en": "may edit files without asking by default", "zh-Hans": "默认可能不问就改文件"},
    "https://github.com/cline/cline": {"zh-TW": "安全", "en": "safety", "zh-Hans": "安全"},
    "https://github.com/continuedev/continue": {"zh-TW": "2.0.0", "en": "2.0.0", "zh-Hans": "2.0.0"},
    "https://github.com/OpenHands/OpenHands": {"zh-TW": "人工", "en": "human", "zh-Hans": "人工"},
    "https://github.com/obra/superpowers": {"zh-TW": "關卡", "en": "gate", "zh-Hans": "关卡"},
    "https://github.com/yamadashy/repomix": {"zh-TW": "secret", "en": "secrets", "zh-Hans": "secrets"},
    "https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research?hub=387": {"zh-TW": "年齡", "en": "age", "zh-Hans": "年龄"},
    "https://education.ec.europa.eu/focus-topics/digital-education/actions/plan/ethical-guidelines-for-educators-on-using-artificial-intelligence": {"zh-TW": "AI Act", "en": "AI Act", "zh-Hans": "AI Act"},
    "https://www.teachai.org/toolkit": {"zh-TW": "校方政策", "en": "school policy", "zh-Hans": "校方政策"},
    "https://www.anthropic.com/news/claude-for-teachers": {"zh-TW": "美國 K-12", "en": "U.S. K-12", "zh-Hans": "美国 K-12"},
    "https://openai.com/index/chatgpt-for-teachers/": {"zh-TW": "美國 K-12", "en": "U.S. K-12", "zh-Hans": "美国 K-12"},
    "https://support.google.com/gemininotebook/answer/16337734": {"zh-TW": "學校政策", "en": "school policy", "zh-Hans": "学校政策"},
    "https://github.com/huggingface/agents-course": {"zh-TW": "日常工具", "en": "daily tool for teachers", "zh-Hans": "日常工具"},
    "https://github.com/datawhalechina/hello-agents": {"zh-TW": "非商業", "en": "noncommercial", "zh-Hans": "非商业"},
    "https://github.com/microsoft/ai-agents-for-beginners": {"zh-TW": "版本", "en": "versions", "zh-Hans": "版本"},
    "https://github.com/anthropics/skills": {"zh-TW": "授權", "en": "license", "zh-Hans": "授权"},
    "https://github.com/f/prompts.chat": {"zh-TW": "品質", "en": "quality", "zh-Hans": "质量"},
    "https://help.openai.com/en/articles/11487775-connectors-in": {"zh-TW": "人工確認", "en": "human confirmation", "zh-Hans": "人工确认"},
    "https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory": {"zh-TW": "管理員", "en": "administrator", "zh-Hans": "管理员"},
    "https://support.google.com/gemini/answer/14959807?co=GENIE.Platform%3DDesktop": {"zh-TW": "來源", "en": "sources", "zh-Hans": "来源"},
    "https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-connectors": {"zh-TW": "權限", "en": "permissions", "zh-Hans": "权限"},
    "https://github.com/n8n-io/n8n": {"zh-TW": "自架安全", "en": "self-hosting security", "zh-Hans": "自架安全"},
    "https://academy.make.com/courses/FoundationC01?pc=workflow": {"zh-TW": "費用", "en": "cost", "zh-Hans": "费用"},
    "https://learn.microsoft.com/en-us/training/powerplatform/power-automate": {"zh-TW": "管理員", "en": "administrator", "zh-Hans": "管理员"},
    "https://help.zapier.com/hc/en-us/articles/22234847450893-Zap-workflows-quick-start-guide": {"zh-TW": "無限迴圈", "en": "infinite loop", "zh-Hans": "无限循环"},
    "https://github.com/langflow-ai/langflow": {"zh-TW": "不代表能正式上線", "en": "isn’t ready to launch", "zh-Hans": "不代表能正式上线"},
    "https://github.com/langgenius/dify": {"zh-TW": "多租戶", "en": "multi-tenant", "zh-Hans": "多租户"},
    "https://github.com/khoj-ai/khoj": {"zh-TW": "資料設定", "en": "data configuration", "zh-Hans": "数据设置"},
    "https://github.com/lobehub/lobehub": {"zh-TW": "衍生作品", "en": "derivative work", "zh-Hans": "衍生作品"},
    "https://github.com/Mintplex-Labs/anything-llm": {"zh-TW": "模型供應商", "en": "model provider", "zh-Hans": "模型供应商"},
    "https://modelcontextprotocol.io/registry/about": {"zh-TW": "不是安全審查", "en": "not a security review", "zh-Hans": "不是安全审查"},
    "https://claude.ai": {"zh-TW": "方案與地區", "en": "plan and region", "zh-Hans": "方案与地区"},
    "https://chatgpt.com": {"zh-TW": "仍會出錯", "en": "can still be wrong", "zh-Hans": "仍会出错"},
    "https://gemini.google.com": {"zh-TW": "人工審查", "en": "human review", "zh-Hans": "人工审查"},
    "https://perplexity.ai": {"zh-TW": "逐一打開來源", "en": "open each source", "zh-Hans": "逐一打开来源"},
    "https://help.openai.com/en/articles/10032626-how-do-i-prompt-chatgpt-effectively": {"zh-TW": "仍要查證", "en": "still verify", "zh-Hans": "仍要查证"},
    "https://own-language.support.claude.com/articles/8114491-get-started-with-claude": {"zh-TW": "使用限制", "en": "usage limits", "zh-Hans": "使用限制"},
    "https://support.google.com/gemini/answer/13594961": {"zh-TW": "機密資料", "en": "confidential data", "zh-Hans": "机密数据"},
}

DEVELOPER_ROW_FACTS = {
    "https://code.claude.com/docs/en/overview": (("coding agent",), ("CLI", "IDE", "desktop", "cloud")),
    "https://github.com/openai/codex": (("coding agent",), ("app", "CLI", "IDE", "cloud")),
    "https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github": (("coding agent", "code assistant"), ("GitHub", "IDE", "CLI", "app")),
    "https://docs.grok.com/build": (("coding agent", "AI editor"), ("IDE", "CLI", "cloud", "SDK")),
    "https://antigravity.google/docs/getting-started/": (("coding agent",), ("app", "IDE", "CLI", "cloud")),
    "https://github.com/anomalyco/opencode": (("coding agent", "harness"), ("terminal", "desktop")),
    "https://github.com/earendil-works/pi": (("coding agent", "harness"), ("terminal", "SDK", "RPC")),
    "https://github.com/Aider-AI/aider": (("coding agent", "pair programmer"), ("CLI",)),
    "https://github.com/aaif-goose/goose": (("coding", "general agent"), ("CLI", "desktop", "API")),
    "https://github.com/cline/cline": (("coding agent",), ("IDE", "CLI", "SDK")),
    "https://github.com/continuedev/continue": (("coding agent",), ("CLI", "VS Code", "JetBrains")),
    "https://github.com/OpenHands/OpenHands": (("software-development agent platform",), ("web", "CLI", "SDK", "cloud")),
    "https://github.com/obra/superpowers": (("workflow collection",), ("agent plugin", "skills")),
    "https://github.com/yamadashy/repomix": (("repo context packer",), ("CLI", "MCP")),
}
FRESHNESS = {
    "student": (
        "<!-- freshness: canonical=branches/for-student.md; "
        "verified_on=2026-12-31; "
        "scope=study-modes,age-rules,free-plans,project-status; "
        "max_age_days=90 -->"
    ),
    "researcher": (
        "<!-- freshness: canonical=branches/for-researcher.md; "
        "verified_on=2026-12-16; "
        "scope=research-tools,citations,privacy,reproducibility,project-status; "
        "max_age_days=90 -->"
    ),
    "developer": (
        "<!-- freshness: canonical=branches/for-developer.md; "
        "verified_on=2026-12-16; "
        "scope=coding-agents,tool-identity,permissions,sandboxing,project-status; "
        "max_age_days=90 -->"
    ),
    "teacher": (
        "<!-- freshness: canonical=branches/for-teacher.md; "
        "verified_on=2026-12-22; "
        "scope=education-guidance,student-data,assessment,tool-availability,project-status; "
        "max_age_days=90 -->"
    ),
    "knowledge-worker": (
        "<!-- freshness: canonical=branches/for-knowledge-worker.md; "
        "verified_on=2026-12-22; "
        "scope=apps,connectors,mcp,workflow-automation,permissions,project-status; "
        "max_age_days=90 -->"
    ),
    "everyday-user": (
        "<!-- freshness: canonical=resources/personal-assistant-reference.md; "
        "verified_on=2026-12-22; "
        "scope=chat-apps,connectors,privacy,project-status; "
        "max_age_days=90 -->"
    ),
}

ENTRY_FRESHNESS = (
    "<!-- freshness: canonical=branches/for-everyday-users.md; "
    "verified_on=2026-12-31; scope=route-overview; max_age_days=90 -->"
)

LEGACY_ANCHORS = {
    "student": {"zh-TW": (), "en": (), "zh-Hans": ()},
    "researcher": {
        "zh-TW": (
            "使用情境研究階段-ai-怎麼幫",
            "精選-projects",
            "研究流程-marketplace",
            "文獻-rag--qa",
            "大綱與寫作",
            "文獻管理整合",
            "multi-llm-研究組合本-repo-維護者的研究-setup",
            "multi-agent-for-research",
            "必修閱讀",
            "必練流程按使用頻率",
            "層級建議",
        ),
        "en": (
            "use-cases",
            "curated-projects",
            "research-workflow-marketplaces",
            "literature-rag--qa",
            "outline--writing",
            "citation-manager-integrations",
            "multi-llm-research-stack-maintainer-setup",
            "multi-agent-for-research",
            "required-reading",
            "workflows-to-master",
            "tier-recommendations",
        ),
        "zh-Hans": (
            "使用场景研究阶段-ai-怎么帮",
            "精选-projects",
            "研究流程-marketplace",
            "文献-rag--qa",
            "大纲与写作",
            "文献管理集成",
            "multi-llm-研究组合本-repo-维护者的研究-setup",
            "multi-agent-for-research",
            "必修阅读",
            "必练流程按使用频率",
            "层级建议",
        ),
    },
    "developer": {
        "zh-TW": (
            "使用情境開發場景-ai-怎麼幫",
            "精選-projects",
            "coding-agents",
            "code-review",
            "推薦工具",
            "必練流程按使用頻率",
            "3-個具體-workflow-recipe",
            "常見踩坑anti-patterns",
            "tier-升級路徑",
            "也適用其他分支",
            "社群備註",
        ),
        "en": (
            "use-cases-developer-scenarios--how-ai-helps",
            "curated-projects",
            "coding-agents",
            "code-review",
            "recommended-tools",
            "workflows-to-master-by-frequency",
            "3-concrete-workflow-recipes",
            "common-pitfalls-anti-patterns",
            "tier-progression",
            "other-branches-also-apply",
            "community-note",
        ),
        "zh-Hans": (
            "使用场景开发场景-ai-怎么帮",
            "精选-projects",
            "coding-agents",
            "code-review",
            "推荐工具",
            "必练流程按使用频率",
            "3-个具体-workflow-recipe",
            "常见踩坑anti-patterns",
            "tier-升级路径",
            "也适用其他分支",
            "社群备注",
        ),
    },
    "teacher": {
        "zh-TW": (
            "使用情境",
            "教師使用-ai-輔助時要注意什麼",
            "備課與上課素材製作",
            "教學現場與學習輔助",
            "其他應用場景",
            "參考文獻",
            "精選-projects",
            "教學流程-skills",
            "可用的基礎元件",
            "教學課程素材給教師備課用",
            "prompt-素材庫",
            "閱讀材料",
            "可以建的流程按教學階段",
            "3-個可直接複製的-prompt-範本",
            "隱私--倫理重要",
            "給教師的層級建議",
            "也適用其他分支",
            "社群備註",
        ),
        "en": (
            "use-cases",
            "what-teachers-should-watch-for-when-using-ai",
            "lesson-prep-and-class-material-creation",
            "classroom-and-learning-support",
            "other-use-cases",
            "references",
            "curated-projects",
            "teaching-workflow-skills",
            "available-building-blocks",
            "course-materials-for-teaching",
            "prompt-libraries",
            "reading-materials",
            "workflows-you-can-build-by-teaching-stage",
            "3-copy-ready-prompt-templates",
            "privacy--ethics-important",
            "tier-recommendations-for-teachers",
            "other-branches-that-also-apply",
            "community-note",
        ),
        "zh-Hans": (
            "使用场景",
            "教师使用-ai-辅助时要注意什么",
            "备课与上课素材制作",
            "教学现场与学习辅助",
            "其他应用场景",
            "参考文献",
            "精选-projects",
            "教学流程-skills",
            "可用的基础组件",
            "教学课程素材给教师备课用",
            "prompt-素材库",
            "阅读材料",
            "可以构建的流程按教学阶段",
            "3-个可直接复制的-prompt-模板",
            "隐私--伦理重要",
            "给教师的层级建议",
            "也适用其他分支",
            "社群备注",
        ),
    },
    "knowledge-worker": {
        "zh-TW": (
            "使用情境辦公場景--ai-怎麼幫",
            "精選-projects",
            "工作流工具",
            "知識工作者-skills",
            "知識管理--個人-ai",
            "對知識工作者有用的-mcp-server",
            "可以建的流程按使用頻率",
            "層級建議",
            "閱讀",
        ),
        "en": (
            "use-cases-office-scenarios--how-ai-helps",
            "curated-projects",
            "workflow-tools",
            "knowledge-worker-skills",
            "knowledge-management--personal-ai",
            "mcp-servers-useful-for-knowledge-workers",
            "workflows-you-can-build-by-frequency",
            "tier-recommendations",
            "reading",
        ),
        "zh-Hans": (
            "使用场景办公场景--ai-怎么帮",
            "精选-projects",
            "工作流工具",
            "知识工作者-skills",
            "知识管理--个人-ai",
            "对知识工作者有用的-mcp-server",
            "可以建的流程按使用频率",
            "层级建议",
            "阅读",
        ),
    },
    "everyday-user": {
        "zh-TW": (
            "使用情境生活場景--ai-怎麼幫",
            "起步你應該從哪一層進來",
            "-精選-projects",
            "tier-2--cli-agent願意學命令列的進階使用者",
            "必修閱讀",
            "可以建的流程按使用頻率",
            "給日常使用者的層級建議",
            "社群備註",
        ),
        "en": (
            "use-cases-life-scenarios--how-ai-helps",
            "where-to-start-4-tiers-by-how-hands-on-are-you",
            "-curated-projects",
            "tier-2--cli-agents-advanced-users-willing-to-learn-the-command-line",
            "required-reading",
            "workflows-you-can-build-by-frequency",
            "tier-recommendations-for-everyday-users",
            "community-notes",
        ),
        "zh-Hans": (
            "使用场景生活场景--ai-怎么帮",
            "起步你应该从哪一层进入",
            "-精选-projects",
            "tier-2--cli-agent愿意学命令行的进阶用户",
            "必修阅读",
            "可以建的流程按使用频率",
            "给日常用户的层级建议",
            "社群备注",
        ),
    },
}


def _role_page(role: str, locale: str) -> str:
    """A role page with each page in the reader's own language under one shared address."""
    return without_own_language(PAGES[role][locale].read_text(encoding="utf-8"), locale)


def _without_details(text: str) -> str:
    return re.sub(r"<details\b[^>]*>.*?</details>", "", text, flags=re.DOTALL)


def _between(page: Path, start: str, end: str) -> str:
    """Visible text from one anchor to the next."""
    visible = _without_details(page.read_text(encoding="utf-8"))
    return visible.split(f'<a id="{start}"></a>', 1)[1].split(f'<a id="{end}"></a>', 1)[0]


def _catalog_tables(text: str) -> list[str]:
    return re.findall(
        r'<div class="reader-resource-catalog"[^>]*>\s*(<table\b[^>]*>.*?</table>)\s*</div>',
        text, flags=re.DOTALL,
    )


def _resource_table(text: str, first_url: str) -> str:
    tables = _catalog_tables(text) or re.findall(r"<table\b[^>]*>.*?</table>", text, flags=re.DOTALL)
    matches = [table for table in tables if first_url in table]
    assert len(matches) == 1
    return matches[0]


def _resource_rows(table: str) -> list[str]:
    rows: list[str] = []
    for group in re.findall(r"<tbody>(.*?)</tbody>", table, flags=re.DOTALL):
        rows.extend(re.findall(r"<tr>(.*?)</tr>", group, flags=re.DOTALL))
    return rows


def _row_for_url(text: str, url: str) -> str:
    catalogs = _catalog_tables(text)
    scope = "\n".join(catalogs) if catalogs else text
    rows = [row for row in re.findall(r"<tr>(.*?)</tr>", scope, flags=re.DOTALL) if url in row]
    assert len(rows) == 1, (url, len(rows))
    return rows[0]


def _localized_token(value: str | dict[str, str], locale: str) -> str:
    return value[locale] if isinstance(value, dict) else value


@pytest.mark.parametrize("role", PAGES)
@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_visible_path_is_progressive_and_keeps_core_terms(role: str, locale: str) -> None:
    text = _role_page(role, locale)
    visible = _without_details(text)
    landmarks = VISIBLE_LANDMARKS[role]
    positions = [visible.index(icon) for icon in landmarks]
    assert positions == sorted(positions)
    terms = visible.split("## 🧩", 1)[1].split("\n## ", 1)[0] if role in CORE_TERMS else ""
    for term in CORE_TERMS.get(role, ()):
        # English pages use a plain slash, Chinese pages the full-width one.
        term = term.replace("／", "/") if locale == "en" else term
        cell = rf"<td><strong>(?:[\u4e00-\u9fff]+（{re.escape(term)}）|{re.escape(term)})</strong>"
        assert f"**{term}" in terms or re.search(cell + "</td>", terms), term
    for url in VISIBLE_STARTING_URLS[role]:
        assert url in visible
    assert visible.count("⭐⭐⭐⭐⭐") == VISIBLE_FIVE_STAR_COUNTS[role]

    openings = re.findall(r"^<details\b[^>]*>", text, flags=re.MULTILINE)
    assert len(openings) == DETAIL_COUNTS[role]
    assert openings == ['<details markdown="1">'] * len(openings)


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_research_copy_block_teaches_source_verification(locale: str) -> None:
    visible = _without_details(PAGES["researcher"][locale].read_text(encoding="utf-8"))
    exercise = visible.split("## 🛠", 1)[1].split("\n## ", 1)[0]
    assert "https://arxiv.org/abs/1706.03762" in exercise
    prompt = re.search(r"```text\n(.+?)\n```", exercise, re.DOTALL)
    assert prompt and re.findall(r"^([123])\. ", prompt[1], re.MULTILINE) == ["1", "2", "3"]
    keywords = {
        "zh-TW": ("引用", "原句", "未支持"),
        "en": ("citation", "original", "unsupported"),
        "zh-Hans": ("引用", "原句", "未支持"),
    }
    for token in keywords[locale]:
        assert token in prompt[1].casefold()


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_research_required_reading_and_complete_resource_table_are_visible(locale: str) -> None:
    text = PAGES["researcher"][locale].read_text(encoding="utf-8")
    visible = _without_details(text)
    for url in RESEARCHER_REQUIRED_READING_URLS:
        assert url in visible
    for url, _rating in RESOURCE_PAIRS["researcher"]:
        assert url in visible
    assert "open_deep_research" in visible
    assert re.search(r"open_deep_research.{0,300}(archived|封存|归档|历史|歷史)", visible, re.DOTALL | re.IGNORECASE)


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_developer_copy_block_is_small_reviewable_and_human_gated(locale: str) -> None:
    visible = _without_details(PAGES["developer"][locale].read_text(encoding="utf-8"))
    start, end = DEVELOPER_EXERCISE_BOUNDS[locale]
    exercise = visible[visible.index(start):visible.index(end)]
    for token in (
        "read-only plan",
        "README.md",
        "git diff -- README.md",
        "test",
        "rollback",
        "push",
        "merge",
        "deploy",
    ):
        assert token.casefold() in exercise.casefold()
    assert re.search(r"human|人工", exercise, flags=re.IGNORECASE)
    prompt = re.search(r"```text\n(.+?)\n```", exercise, re.DOTALL)
    assert prompt
    permission, no_publish, rollback = DEVELOPER_EXERCISE_SAFETY[locale]
    copied = " ".join(prompt[1].split()).casefold()
    for sentence in (permission, no_publish):
        assert sentence.casefold() in copied, (locale, sentence)
    assert rollback.casefold() in exercise.casefold()
    assert "git status --short" in exercise and "git diff --check" in exercise
    for sentence in DEVELOPER_NON_SYNONYM_TEXT[locale]:
        assert sentence.casefold() in visible.casefold(), (locale, sentence)
    assert PI_NO_BUILT_IN_SANDBOX[locale].casefold() in visible.casefold()
    for url in DEVELOPER_REQUIRED_READING_URLS:
        assert url in visible


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_teacher_copy_block_uses_fictional_data_and_teacher_review(locale: str) -> None:
    text = PAGES["teacher"][locale].read_text(encoding="utf-8")
    visible = _without_details(text)
    required = {
        "zh-TW": ("虛構", "不要放學生資料", "Learning Objective", "Exit Ticket", "Human Review"),
        "en": ("fictional", "no student data", "Learning Objective", "Exit Ticket", "Human Review"),
        "zh-Hans": ("虚构", "不要放学生数据", "Learning Objective", "Exit Ticket", "Human Review"),
    }[locale]
    for token in required:
        assert token.casefold() in visible.casefold(), (locale, token)
    assert "teacher-ai-review-loop" in visible
    assert "teacher-ai-classroom-use-cases" not in text


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_teacher_page_rejects_autonomous_grading_and_diagnosis_claims(locale: str) -> None:
    text = PAGES["teacher"][locale].read_text(encoding="utf-8")
    forbidden = (
        "即時批改",
        "即时批改",
        "instant grading",
        "推測近側發展區",
        "推测最近发展区",
        "infer the zone of proximal development",
        "AI 最終評分",
        "AI 最终评分",
        "AI makes the final grade",
        "AI diagnoses the student",
        "AI 診斷學生",
        "AI 诊断学生",
    )
    assert not any(token.casefold() in text.casefold() for token in forbidden)


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_knowledge_worker_first_exercise_is_copyable_grounded_and_human_gated(locale: str) -> None:
    visible = _without_details(PAGES["knowledge-worker"][locale].read_text(encoding="utf-8"))
    exercise = visible[visible.index("## 🛠"):visible.index("## 📚")]
    for token in (
        "fictional",
        "Decision",
        "Action Item",
        "Owner",
        "Due date",
        "Source sentence",
        "Needs confirmation",
        "Private Data",
        "Human Review",
    ):
        assert token.casefold() in exercise.casefold(), (locale, token)
    grounded_rules = {
        "zh-TW": ("不要猜名字或日期。", "姓名或職稱", "只在缺的欄位填「未知」", "Needs confirmation 填「是」"),
        "en": ("do not invent names or dates", "name or job title", "write “unknown” only in the missing field", "mark Needs confirmation “yes”"),
        "zh-Hans": ("不要猜名字或日期。", "姓名或职称", "只在缺的字段填“未知”", "Needs confirmation 填“是”"),
    }[locale]
    prompt = re.search(r"```text\n(.+?)\n```", exercise, re.DOTALL)
    assert prompt
    copied = " ".join(prompt[1].split()).casefold()
    for rule in grounded_rules:
        assert rule.casefold() in copied, (locale, rule)
    assert re.search(r"do not (send|post|write)|不要.{0,10}(寄出|發送|发送|寫回|写回)", prompt[1], re.IGNORECASE)


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_knowledge_worker_second_exercise_adds_up(locale: str) -> None:
    text = PAGES["knowledge-worker"][locale].read_text(encoding="utf-8")
    exercise = _without_details(text).split('<a id="second-exercise"></a>', 1)[1].split("\n<a id=", 1)[0]
    prompt = re.search(r"```text\n(.*?)\n```", exercise, re.DOTALL)[1]
    days = {"10": 31, "11": 30, "12": 15}
    months = [
        (int(orders), int(returns))
        for orders, returns in re.findall(r"^\S.*[|｜]\s*(\d+)\s*[|｜]\s*(\d+)$", prompt, re.MULTILINE)
    ]
    assert months == [(200, 10), (300, 30), (160, 4)]
    rows = re.findall(r"<tr><th scope=\"row\">.*?</tr>", exercise)
    assert len(rows) == 3
    for (orders, returns), length, row in zip(months, days.values(), rows, strict=True):
        cells = [re.sub(r"<[^>]+>", "", cell) for cell in re.findall(r"<td>(.*?)</td>", row)]
        assert cells[0] == str(orders - returns)
        assert cells[1] == f"{round(100 * returns / orders, 1):g}%"
        assert f"{orders} ÷ {length}" in cells[2] and cells[2].endswith(f"{round(orders / length, 1):g}")
    # The most orders and the most orders per day fall in different months, so the question has two answers.
    assert max(range(3), key=lambda i: months[i][0]) == 1
    assert max(range(3), key=lambda i: months[i][0] / list(days.values())[i]) == 2


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_student_practises_with_questions_before_answers(locale: str) -> None:
    visible = _without_details(PAGES["student"][locale].read_text(encoding="utf-8"))
    anchors = [visible.index(f'<a id="{name}"></a>') for name in ("before-you-start", "first-exercise", "your-subject")]
    assert anchors == sorted(anchors)
    before, exercise, own = (
        visible[start:end] for start, end in zip(anchors, (*anchors[1:], visible.index("## 📚")), strict=True)
    )
    # School rules, age limits and private details come before the first prompt, and the exercise points back.
    assert "13" in before and "18" in before and "```" not in before
    assert "](#before-you-start)" in exercise.split("```text", 1)[0]
    one_question, no_answer, hint = {
        "zh-TW": ("一次只問一題", "先不要告訴我答案", "給我一個提示"),
        "en": ("Ask one question at a time", "Don’t tell me the answer yet", "just give me a hint"),
        "zh-Hans": ("一次只问一题", "先不要告诉我答案", "给我一个提示"),
    }[locale]
    prompts = re.findall(r"```text\n(.*?)\n```", exercise, re.DOTALL)
    assert len(prompts) == 4
    reusable = re.findall(r"```text\n(.*?)\n```", own, re.DOTALL)
    assert len(reusable) == 1
    joined = [re.sub(r"\s+", " " if locale == "en" else "", prompt) for prompt in (prompts[0], reusable[0], prompts[2])]
    assert all(one_question in prompt and no_answer in prompt for prompt in joined[:2])
    assert hint in joined[2]
    textbook = {"zh-TW": "課本", "en": "Textbook", "zh-Hans": "课本"}[locale]
    assert textbook.casefold() in prompts[3].casefold()


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_knowledge_worker_distinguishes_apps_mcp_and_automation(locale: str) -> None:
    text = PAGES["knowledge-worker"][locale].read_text(encoding="utf-8")
    visible = _without_details(text)
    for url in KNOWLEDGE_WORKER_REQUIRED_READING_URLS:
        assert url in visible
    connector = "App/Connector" if locale == "en" else "App／Connector"
    for term in (connector, "MCP Server", "Workflow Automation", "Approval Gate"):
        assert f"**{term}" in visible
    assert re.search(r"App.{0,220}MCP Server.{0,220}Workflow Automation", visible, re.DOTALL | re.IGNORECASE)
    assert re.search(r"connector.{0,120}(app|renam)|連接器.{0,120}(App|改稱)|连接器.{0,120}(App|改称)", visible, re.DOTALL | re.IGNORECASE)
    non_interchangeable = {
        "zh-TW": "名稱不能互換",
        "en": "these three names mean different things",
        "zh-Hans": "名称不能互换",
    }[locale]
    assert non_interchangeable.casefold() in visible.casefold(), (locale, non_interchangeable)
    assert "https://modelcontextprotocol.io/registry/about" in visible


def test_knowledge_worker_page_drops_stale_counts_unsafe_defaults_and_archived_flowise() -> None:
    forbidden = (
        "81+",
        "36k+",
        "81k+",
        "147k+",
        "64k+",
        "on-device by default",
        "預設 on-device",
        "默认 on-device",
        "NotebookLM 的私有 self-hosted 替代方案",
        "A self-hosted alternative to NotebookLM",
        "Claude Desktop + Gmail MCP",
        "https://github.com/FlowiseAI/Flowise",
        "https://github.com/punkpeye/awesome-mcp-servers",
        "https://github.com/wong2/awesome-mcp-servers",
        "30-45",
        "30–45",
        "Half a day",
        "1 week of setup",
        "Several weeks",
        "半天裝好",
        "1 週 setup",
        "數週",
        "半天装好",
        "1 周 setup",
        "数周",
    )
    for page in PAGES["knowledge-worker"].values():
        text = page.read_text(encoding="utf-8")
        assert not any(token.casefold() in text.casefold() for token in forbidden)
        assert not re.search(r"★\s*[\d,.]+[kKmM]?\+?", text)


@pytest.mark.parametrize("number", (1, 2, 3, 4))
@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_each_track_a_stop_teaches_four_terms_before_the_first_prompt(number: int, locale: str) -> None:
    visible = _without_details(_track_a(number, locale).read_text(encoding="utf-8"))
    order = ("## 📌", "## 🚪", "## 🧩", "## 📚", "## 🛠", "## 🌱", "## 🙋", "## 📖", "## 🎯", "## ✅")
    positions = [visible.index(icon) for icon in order]
    assert positions == sorted(positions)
    terms = visible.split("## 🧩", 1)[1].split("\n## ", 1)[0]
    found = re.findall(r"<tr><td><strong>([^<]+)</strong></td><td>[^<]+</td><td>.+?</td></tr>", terms)
    assert [re.sub(r".*（(.+)）", r"\1", name) for name in found] == list(TRACK_A_TERMS[number - 1])
    assert visible.index("## 🧩") < visible.index("```text")
    # One official page for each of the three assistants most readers have.
    reading = visible.split("## 📚", 1)[1].split("\n## ", 1)[0]
    assert [name for name in ("Gemini", "Claude", "ChatGPT") if f"**{name}" in reading] == ["Gemini", "Claude", "ChatGPT"]


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_everyday_user_first_exercise_is_copyable_grounded_and_does_not_act(locale: str) -> None:
    page = _track_a(1, locale)
    paste, ask = re.findall(r"```text\n(.+?)\n```", _between(page, "week-paste", "week-format"), re.S)
    layout, = re.findall(r"```text\n(.+?)\n```", _between(page, "week-format", "week-update"), re.S)
    # Copyable examples wrap at phrase boundaries on narrow screens.
    layout = " ".join(layout.split())
    made_up, today, unsure, rules = {
        "zh-TW": ("編的", "今天是 1 月 8 日（五）", "你怎麼知道", ("待確認", "先不要幫我選時間")),
        "en": ("made up", "Today is Friday, January 8.", "How do you know", ('write "to confirm"', "don't choose a time for me yet")),
        "zh-Hans": ("编的", "今天是 1 月 8 日（五）", "你怎么知道", ("待确认", "先不要帮我选时间")),
    }[locale]
    text = _without_details(page.read_text(encoding="utf-8"))
    assert text.index(made_up) < text.index(paste)
    assert today in " ".join(paste.split())
    assert len(re.findall(r"^[【\[]", paste, re.M)) == 5
    # The first prompt asks for nothing special, so the reader sees what the assistant guesses.
    assert unsure in ask and not any(rule in " ".join(paste.split()) for rule in rules)
    for rule in rules:
        assert rule in layout, (locale, rule)
    # Real messages go in only after the private parts are gone.
    own = text.split('id="week-yours"', 1)[1]
    assert own.index("- ") < own.index("```text")


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_the_same_week_runs_through_all_four_stops(locale: str) -> None:
    prompts = [
        " ".join("\n".join(re.findall(r"```text\n(.+?)\n```", _track_a(n, locale).read_text(encoding="utf-8"), re.S)).split())
        for n in (1, 2, 3, 4)
    ]
    dentist, meeting = {
        "zh-TW": ("牙醫", "客戶簡報"), "en": ("dentist", "client presentation"), "zh-Hans": ("牙医", "客户汇报"),
    }[locale]
    assert all(dentist in prompt.lower() for prompt in prompts)
    # A1 never says the learner is busy on Friday morning. A2's calendar does.
    assert meeting not in prompts[0].lower()
    assert all(meeting in prompt.lower() for prompt in prompts[1:])
    # The Sunday run reads the calendar and stops. It never sends or changes anything.
    sunday = " ".join(re.search(r"```text\n(.+?)\n```", _between(_track_a(4, locale), "sunday-weekly", "sunday-yours"), re.S)[1].split())
    for rule in {
        "zh-TW": ("每週日", "不要寄出任何訊息", "也不要改行事曆"),
        "en": ("every Sunday", "Don't send any messages.", "Don't change my calendar."),
        "zh-Hans": ("每周日", "不要发出任何消息", "也不要改日历"),
    }[locale]:
        assert rule in sunday, (locale, rule)


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_app_task_stands_alone_and_b1_plans_before_it_builds(locale: str) -> None:
    page = TRACK_A_ENTRY[locale]
    text = _without_details(page.read_text(encoding="utf-8"))
    suffix = "" if locale == "zh-TW" else f".{locale}"
    cli = ROOT / f"tracks/cli/A1-cli-intro{suffix}.md"
    visible = _without_details(cli.read_text(encoding="utf-8"))
    stops = text.split("## 🛠", 1)[1].split("\n## ", 1)[0]
    rows = re.findall(r'<tr><th scope="row" align="center">(.*?)</th><td><strong>(.*?)</strong>', stops)
    assert len(rows) == 4
    for i, (cell, question) in enumerate(rows, start=1):
        target = _track_a(i, locale)
        assert f'<a id="{TRACK_A_STOPS[i - 1]}"></a>' in cell
        assert f'<a href="../tracks/personal/{target.name}">' in cell and f"<br>A{i}<br>" in cell
        # The table asks the question that the page then answers.
        assert target.read_text(encoding="utf-8").splitlines()[0] == f"# A{i} — {question}"
    skill = _track_a(3, locale).read_text(encoding="utf-8")
    assert "reply-like-me" in skill
    assert f"](../tracks/cli/{cli.name})" in text.split("## ✅", 1)[1]
    for i in (1, 2, 3, 4):
        assert "tracks/cli" not in _track_a(i, locale).read_text(encoding="utf-8").split("## ✅", 1)[0]

    intro = visible.split("## 📌", 1)[0]
    assert "```text" not in intro
    assert "](#dinner-ask)" in intro and "](#choose-cli)" in intro
    entry = visible.split('id="choose-cli"', 1)[1].split("## 🧩", 1)[0]
    for tool in ("ChatGPT", "Antigravity", "GitHub Copilot", "Grok Build", "Codex CLI"):
        assert tool in entry
    assert entry.lower().index("command-line interface") < entry.index("Codex CLI")
    # Someone with only a phone is sent to Track A before choosing an assistant.
    assert visible.index("## 🚪") < visible.index('id="choose-cli"')
    needs = visible.split("## 🚪", 1)[1].split('id="choose-cli"', 1)[0]
    assert f"](../../branches/{page.name})" in needs

    # B1 plans first, then makes one draft, then finds what is missing without fixing it.
    plan = _between(cli, "dinner-ask", "dinner-first")
    draft = _between(cli, "dinner-first", "ledger-b1")
    missing = _between(cli, "ledger-b1", "permission-modes").split("\n## ", 1)[0]
    no_code, ask_first, no_install, keep_page, no_reply = {
        "zh-TW": ("先不要寫程式", "問我三個問題", "不用安裝", "先不要改網頁", "還沒回"),
        "zh-Hans": ("先不要写代码", "问我三个问题", "不用安装", "先不要改网页", "还没回"),
        "en": ("Don't write code yet", "Ask me 3 questions", "No installs", "Don't change the page", "no reply"),
    }[locale]
    ask, save, example = re.findall(r"```text\n(.*?)\n```", plan, re.S)
    assert no_code in ask and ask_first in ask and "index.html" not in ask + save
    assert "plan.txt" in save and plan.index(ask) < plan.index(save) < plan.index(example)
    make, wrong = re.findall(r"```text\n(.*?)\n```", draft, re.S)
    assert "plan.txt" in make and "index.html" in make and no_install in make
    # The learner counts first, so the prompt never gives the numbers away.
    assert not re.search(r"\d", make)
    counts = {"zh-TW": "**1 人**、週六 **3 人**、週日 **2 人**", "zh-Hans": "**1 人**、周六 **3 人**、周日 **2 人**",
              "en": "**1**, Saturday **3** and Sunday **2**"}[locale]
    assert draft.index(make) < draft.index(counts) < draft.index(wrong) and no_reply in draft
    note, = re.findall(r"```text\n(.*?)\n```", missing, re.S)
    assert keep_page in note and "plan.txt" in note
    assert re.findall(r"^(\d)\. ", note, re.M) == ["1", "2", "3"]
    assert f"](A2-cli-workflow{suffix}.md)" in visible.split("## ✅", 1)[1]
    for name in ("AGENTS.md", "CLAUDE.md", "GEMINI.md"):
        assert name not in cli.read_text(encoding="utf-8").split("## 🎯", 1)[0]


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_app_learner_can_practice_and_return_without_a_cli(locale: str) -> None:
    page = PAGES["everyday-user"][locale]
    suffix = "" if locale == "zh-TW" else f".{locale}"
    slot = r"(\d{1,2}:\d\d)–(\d{1,2}:\d\d)"
    # The Friday slot clashes in A2. In A4 the presentation moves, so the free time changes too.
    calendar = re.search(r"```text\n(.+?)\n```", _between(_track_a(2, locale), "calendar-paste", "calendar-connect"), re.S)[1]
    before = re.findall(slot, calendar)[-1]
    update = re.search(r"```text\n(.+?)\n```", _between(_track_a(4, locale), "sunday-messages", "sunday-weekly"), re.S)[1]
    *week, after = re.findall(slot, update)
    assert week == re.findall(slot, calendar)
    assert before == ("10:00", "11:30")
    assert after == (("2:00", "3:30") if locale == "en" else ("14:00", "15:30"))
    # Every stop still works for someone who only pastes text.
    for number, anchor in ((2, "calendar-paste"), (3, "skill-write"), (4, "sunday-messages")):
        assert f'<a id="{anchor}"></a>' in _track_a(number, locale).read_text(encoding="utf-8")

    lesson = page.read_text(encoding="utf-8").split('id="learn-from-source"', 1)[1]
    assert "https://github.com/f/prompts.chat" in lesson
    # The tone exercise shows two old messages. Only the way they sound may be reused.
    plain, toned = (" ".join(block.split()) for block in re.findall(
        r"```text\n(.+?)\n```", _between(_track_a(3, locale), "skill-tone", "skill-write"), re.S))
    greeting, old_fact, only_tone, no_send = {
        "zh-TW": ("您好，", "加班", "只學語氣", "不要寄出"),
        "en": ("Hi there,", "work late", "Copy only the way I write.", "Don't send it."),
        "zh-Hans": ("您好，", "加班", "只学语气", "不要发出"),
    }[locale]
    assert toned.count(greeting) == 2 and old_fact in toned and old_fact not in plain
    assert only_tone in toned and no_send in toned
    a2 = _without_details((ROOT / f"tracks/cli/A2-cli-workflow{suffix}.md").read_text(encoding="utf-8"))
    style = next(line for line in a2.splitlines() if 'id="style-practice"' in line)
    assert f"](../personal/A3-save-the-method{suffix}.md#skill-tone)" in style
    # The saved style needs an official page that says where to keep it.
    assert "https://learn.chatgpt.com/docs/personalize" in lesson


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_b2_saves_the_rules_so_the_request_names_only_the_change(suffix: str) -> None:
    b2 = ROOT / f"tracks/cli/A2-cli-workflow{suffix}.md"
    raw = b2.read_text(encoding="utf-8")
    text = _without_details(raw)
    order = [text.index(mark) for mark in ("## 📌", "## 🚪", "## 🧩", "## 📚", "## 🛠")]
    assert order == sorted(order)
    assert "```text" not in text.split('id="cli-5"')[0]
    rules = _between(b2, "cli-5", "one-change")
    card, = re.findall(r"```markdown\n(.+?)\n```", rules, re.S)
    quiz, = re.findall(r"```text\n(.+?)\n```", rules, re.S)
    assert len(card.splitlines()) >= 2 and "git " not in rules
    # The quiz asks what was saved without repeating the answer.
    assert re.findall(r"^(\d)\. ", quiz, re.M) == ["1", "2", "3"]
    you_choose = {"": "由我決定", ".zh-Hans": "由我决定", ".en": "let me\nchoose"}[suffix]
    assert you_choose in card and you_choose not in quiz
    assert not any(token in quiz for token in ("AGENTS.md", "CLAUDE.md"))
    changes = _between(b2, "one-change", "shopping-skill")
    requests = re.findall(r"```text\n(.+?)\n```", changes, re.S)
    one_thing = {"": "這次只做一件事", ".zh-Hans": "这次只做一件事", ".en": "Do just one thing"}[suffix]
    assert len(requests) == 3
    assert all("index.html" in request and one_thing in request for request in requests)
    assert changes.index("`index-1.html`") < changes.index(requests[0])
    skill = _between(b2, "shopping-skill", "cli-8")
    assert "dinner/.agents/skills/check-dinner/SKILL.md" in skill
    steps, = re.findall(r"```markdown\n(.+?)\n```", skill, re.S)
    assert steps.startswith("---\nname: check-dinner\ndescription: ")
    assert re.findall(r"^(\d)\. ", steps, re.M) == list("1234")
    look_only = {"": "只核對，不改檔", ".zh-Hans": "只核对，不改文件", ".en": "Check only. No edits"}[suffix]
    assert look_only in steps
    # The kit holds the same Skill, so a late starter does not need to type it.
    language = suffix.lstrip(".") or "zh-TW"
    saved = (ROOT / f"examples/dinner/src/{language}/SKILL.md").read_text(encoding="utf-8")
    assert saved.strip() == steps.strip()
    question, = re.findall(r"```text\n(.+?)\n```", skill, re.S)
    assert "check-dinner" not in question
    assert "check-dinner" in skill.split(question)[1]
    # The Git version of the same idea stays runnable without becoming a prerequisite.
    lab = (ROOT / f"tracks/cli/github-lab{suffix}.md").read_text(encoding="utf-8")
    share = lab.split('id="share-check"', 1)[1].split("\n## ", 1)[0]
    assert f"](github-lab{suffix}.md#share-check)" in text
    card, = re.findall(r"```markdown\n(.+?)\n```", share, re.S)
    read_only = {"": "只讀，不改檔、不上傳", ".zh-Hans": "只读，不改文件、不上传", ".en": "Read only. Don't edit"}[suffix]
    assert card.startswith("---\nname: share-check\ndescription: ")
    assert read_only in card and "README.txt" in card and "git status --short" in card
    broken, question = re.findall(r"```text\n(.+?)\n```", share, re.S)
    assert "menu.txt" in broken and "share-check" not in question and "menu.txt" not in question
    assert share.index(broken) < share.index(question) < share.index("git restore README.txt")
    again = _between(b2, "cli-8", "cli-7")
    same_questions = {"": "三個問題", ".zh-Hans": "三个问题", ".en": "three questions"}[suffix]
    assert same_questions in again and "@AGENTS.md" in raw
    b4 = f"](../../stages/05-claude-code-ecosystem{suffix}.md)"
    assert b4 in text.split("## ✅", 1)[1]
    assert f"](../../stages/harness-and-loop{suffix}.md#harness)" in text.split('id="cli-7"', 1)[1]


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_track_b_handoff_uses_real_files_and_a_check_that_has_failed(suffix: str) -> None:
    def visible(stem: str) -> str:
        return _without_details((ROOT / f"{stem}{suffix}.md").read_text(encoding="utf-8"))

    stage = visible("stages/05-claude-code-ecosystem")
    for target in ("track-a-practice", "track-a-start", "track-a-check"):
        assert stage.count(f'id="{target}"') == 1
    assert f"../examples/stage-5/tool-calling-tutor/README{suffix}.md" in visible("resources/coding-agent-reference")
    checks = stage.split('id="track-a-check"', 1)[1]
    assert f"](../tracks/cli/code-and-test{suffix}.md)" in checks and "replies.csv" in checks
    assert f"](review-and-trim{suffix}.md)" in visible("stages/harness-and-loop").split("## ✅", 1)[1]
    assert f"](../tracks/cli/A3-cli-production{suffix}.md)" in visible("stages/review-and-trim").split("## ✅", 1)[1]
    # One tool is confined to one folder, and a file outside it proves the limit.
    files = stage.split('id="connect-recipes"', 1)[1].split('id="reference"', 1)[0]
    assert all(item in files for item in ("--read-only", "--confine-roots", "private.txt", "replies.csv"))
    assert "mkdir -p" not in files and "-Force" not in files

    # B5 stays on the dinner page. The GitHub steps moved to a page of their own.
    b5 = visible("tracks/cli/A3-cli-production")
    assert f"](github-lab{suffix}.md)" in b5 and "```yaml" not in b5
    assert f"../../CAPSTONE{suffix}.md#track-a-project" in b5.split("## ✅", 1)[1]
    lab = visible("tracks/cli/github-lab")
    overview = lab.split('id="put-online"', 1)[0]
    ci_definition = next(
        line for line in overview.splitlines()
        if "<td><strong>" in line and "Continuous Integration".casefold() in line.casefold()
    )
    every_change = {"": "自動檢查一次", ".zh-Hans": "自动检查一次", ".en": "every submitted change automatically"}[suffix]
    assert "<strong>GitHub Actions</strong>" in ci_definition and every_change in ci_definition
    check = lab.split('id="cli-10"', 1)[1].split('id="plan-first"', 1)[0]
    assert "contents: read" in check and "pull_request_target" not in check
    assert "id-token: write" not in lab and "contents: write" not in lab
    # The learner sees the check fail before trusting a pass.
    red, proof = {
        "": ("**紅色叉叉**", "看過它亮紅燈"),
        ".zh-Hans": ("**红色叉叉**", "看过它亮红灯"),
        ".en": ("**red cross**", "turned red"),
    }[suffix]
    pr = lab.split('id="open-pr"', 1)[1].split('id="you-decide"', 1)[0]
    steps = [pr.index(step) for step in ("**Tests**", "`oops`", red, "`NameError`", proof)]
    assert steps == sorted(steps)
    decide = lab.split('id="you-decide"', 1)[1].split('id="cli-11"', 1)[0]
    assert decide.index("**Files changed**") < decide.index("- [ ]") < decide.index("**Merge pull request**")


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_capstone_links_back_to_the_track_b_flow(suffix: str) -> None:
    capstone = _without_details((ROOT / f"CAPSTONE{suffix}.md").read_text(encoding="utf-8"))
    project = capstone.split('id="track-a-project"', 1)[1].split('id="track-b-project"', 1)[0]
    assert f"](tracks/cli/A3-cli-production{suffix}.md" in project


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_everyday_user_finds_settings_and_chooses_the_next_stop_by_task(locale: str) -> None:
    page = PAGES["everyday-user"][locale]
    text = without_own_language(page.read_text(encoding="utf-8"), locale)
    visible = _without_details(text)
    suffix = "" if locale == "zh-TW" else f".{locale}"
    settings = text.split('id="product-settings"', 1)[1].split("## 📖", 1)[0]
    assert f"](../../resources/{page.name}#product-settings)" in _track_a(2, locale).read_text(encoding="utf-8")
    rows = re.findall(r"<tr><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td></tr>", settings)
    assert len(rows) == 6 and settings.count('<th scope="col">') == 5
    no_skill_page = {"zh-TW": "先貼步驟清單", "en": "Paste your steps instead", "zh-Hans": "先贴步骤清单"}[locale]
    for _name, permissions, skills, schedules, memory in rows:
        for cell in (permissions, schedules, memory):
            assert re.match(r'<a href="https://[^"]+">', cell), cell
        assert '<a href="https://' in skills or no_skill_page in skills, skills

    entry = _without_details(TRACK_A_ENTRY[locale].read_text(encoding="utf-8"))
    for anchor in ("product-settings", "official-guides", "compare-assistants", "accounts-and-cost"):
        assert f"](../resources/{page.name}#{anchor})" in entry and f'<a id="{anchor}"></a>' in text
    next_stop = entry.split("## ✅", 1)[1]
    for target in (
        f"../stages/08-agent-interfaces{suffix}.md", f"../CAPSTONE{suffix}.md#track-a-project",
        f"./for-knowledge-worker{suffix}.md", f"../tracks/cli/A1-cli-intro{suffix}.md",
        f"../stages/03-tool-use-and-hello-agent{suffix}.md",
    ):
        assert f"]({target})" in next_stop, target
    # Punctuation just inside ** next to a CJK letter outside leaves visible
    # asterisks in GitHub Markdown.
    pages = [visible, entry, *(_without_details(_track_a(n, locale).read_text(encoding="utf-8")) for n in (1, 2, 3, 4))]
    for line in "\n".join(pages).splitlines():
        for bold in re.finditer(r"\*\*([^*]+)\*\*", line):
            before, after = line[:bold.start()], line[bold.end():]
            assert not (re.search(r"[）」”。！？：，]$", bold[1]) and re.match(r"[\u4e00-\u9fff]", after)), line
            assert not (re.match(r"[（「“]", bold[1]) and re.search(r"[\u4e00-\u9fff]$", before)), line
    assert not re.search(r"Tier [0-3]", visible)
    reading = visible.split("## 📖", 1)[1].split("## ⭐", 1)[0]
    assert tuple(re.findall(r"\]\((https?://[^)]+)\)", reading)) == EVERYDAY_USER_REQUIRED_READING_URLS


def _personal_agent_section(locale: str) -> str:
    """What a reader sees before and while connecting a calendar."""
    return _between(_track_a(2, locale), "calendar-paste", "calendar-yours")


def _resource_intro(locale: str) -> str:
    visible = _without_details(PAGES["everyday-user"][locale].read_text(encoding="utf-8"))
    return visible.split("## ⭐", 1)[1].split('<table align="center">', 1)[0]


def _personal_agent_details(locale: str) -> str:
    text = PAGES["everyday-user"][locale].read_text(encoding="utf-8")
    summary = {
        "zh-TW": "🔐 帳號、資料、權限與費用",
        "en": "🔐 Accounts, data, permissions, and cost",
        "zh-Hans": "🔐 账号、数据、权限与费用",
    }[locale]
    matches = [block for block in re.findall(r"<details\b[^>]*>.*?</details>", text, re.DOTALL)
               if f"<summary>{summary}</summary>" in block]
    assert len(matches) == 1, locale
    assert matches[0].startswith('<details markdown="1">')
    return matches[0]


def _personal_agent_bullet(locale: str, provider_url: str) -> str:
    section = _personal_agent_details(locale)
    bullets = [line for line in section.splitlines() if line.startswith("- [") and f"]({provider_url})" in line]
    assert len(bullets) == 1, (locale, provider_url)
    return bullets[0]


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_everyday_user_personal_agents_are_visible_products_with_scoped_verification(locale: str) -> None:
    text = PAGES["everyday-user"][locale].read_text(encoding="utf-8")
    section = _personal_agent_section(locale)
    details = _personal_agent_details(locale)
    gate = {"zh-TW": "**人工核准關卡", "en": "**Approval Gate**", "zh-Hans": "**人工批准关卡"}[locale]
    assert gate in section
    for term in ("2026-10-02 UTC", "2026-10-16 UTC"):
        assert term in _resource_intro(locale), (locale, term)
    visible = _without_details(text)
    for url in PERSONAL_AGENT_RESOURCE_URLS:
        assert _row_for_url(visible, url), (locale, url)
    for term in ("dots", "Muse", "Muse Spark", "Muse Code", "Grok Bot", "Grok Build", "2026-10-16 UTC"):
        assert term in details, (locale, term)
    for url in (
        "https://learn.chatgpt.com/docs/dots",
        "https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/",
        "https://www.facebook.com/business/news/more-ways-to-grow-your-small-business-with-muse",
        "https://docs.grok.com/grok-bot/overview",
        "https://docs.grok.com/build/overview",
        "https://grok.com/news/grok-bot-1-0",
        "https://docs.grok.com/x-subscription/grok-bot",
    ):
        assert url in details, (locale, url)
    assert FRESHNESS["everyday-user"] in text
    assert "2026-09-22" not in text
    assert "GraphBOT" not in text and "GraphBot" not in text
    product, model, made_up, no_account = {
        "zh-TW": ("Muse 是個人助手", "Muse Spark 是模型", "編的", "練習 1 不用連帳號"),
        "en": ("Muse is the personal Agent", "Muse Spark is the model", "made up", "Exercise 1 doesn’t need an account"),
        "zh-Hans": ("Muse 是个人助手", "Muse Spark 是模型", "编的", "练习 1 不用连账号"),
    }[locale]
    assert product in details and model in details
    calendar = _without_details(_track_a(2, locale).read_text(encoding="utf-8"))
    assert made_up in calendar.split("## 🛠", 1)[1].split("```text", 1)[0]
    assert calendar.index(no_account) < calendar.index("```text")


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_everyday_user_dots_keeps_rollout_plan_age_region_and_admin_limits(locale: str) -> None:
    bullet = _personal_agent_bullet(locale, "https://learn.chatgpt.com/docs/dots")
    for term in ("Pro 100", "Pro 200", "Pro 500", "Plus", "18"):
        assert term in bullet, (locale, term)
    required = {
        "zh-TW": ("包含歐洲經濟區、英國與瑞士", "逐步開放", "管理員設定"),
        "en": ("including the European Economic Area, UK, and Switzerland", "rolling out", "admin requirements"),
        "zh-Hans": ("包括欧洲经济区、英国和瑞士", "逐步开放", "管理员设置"),
    }[locale]
    assert all(term in bullet for term in required), locale


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_everyday_user_muse_shows_taiwan_and_keeps_action_approval(locale: str) -> None:
    url = "https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/"
    bullet = _personal_agent_bullet(locale, url)
    visible = _without_details(PAGES["everyday-user"][locale].read_text(encoding="utf-8"))
    row = _row_for_url(visible, url)
    taiwan, approval = {
        "zh-TW": ("台灣", "發布、傳送與花費前須請你核准"),
        "en": ("Taiwan", "asks before publishing, sending, or spending"),
        "zh-Hans": ("台湾", "发布、发送与花费前须请你批准"),
    }[locale]
    assert taiwan in row and taiwan in bullet
    assert all(term in bullet for term in ("2026-12-10", "Muse Spark", "Muse Code", approval))


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_everyday_user_grok_bot_keeps_shared_workspace_and_plan_boundaries(locale: str) -> None:
    bullet = _personal_agent_bullet(locale, "https://docs.grok.com/grok-bot/overview")
    assert all(term in bullet for term in (
        "Grok Bot 1.0", "Slack", "Microsoft Teams", "Team", "Enterprise", "Premium", "Super", "Ultra",
        "Grok Build", "https://docs.grok.com/x-subscription/grok-bot",
    ))
    assert "Cursor" not in bullet
    assert {"zh-TW": "每週", "en": "weekly", "zh-Hans": "每周"}[locale] in bullet
    assert {
        "zh-TW": "共用檔案、瀏覽器工作階段與 App 登入",
        "en": "share files, browser sessions, and app logins",
        "zh-Hans": "共享文件、浏览器会话与 App 登录",
    }[locale] in bullet


OFFICIAL_PERSONAL_AGENT_RESOURCE_URLS = (
    "https://learn.chatgpt.com/docs/dots",
    "https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/",
    "https://docs.grok.com/grok-bot/overview",
)
PERSONAL_AGENT_RESOURCE_URLS = OFFICIAL_PERSONAL_AGENT_RESOURCE_URLS + (
    "https://instinct.com/",
    "https://tab.bot/",
    "https://www.tomo.ai/about",
    "https://poke.com/",
)


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
@pytest.mark.parametrize("url,vendor,sources,boundaries", (
    ("https://instinct.com/", "Spear Street Technology",
     ("https://instinct.com/terms", "https://instinct.com/privacy-policy"),
     {"zh-TW": ("18 歲", "模型訓練", "退出", "例外", "不要假設"),
      "en": ("18+", "model training", "opt-out", "exceptions", "Do not assume"),
      "zh-Hans": ("18 岁", "模型训练", "退出", "例外", "不要假设")}),
    ("https://tab.bot/", "Terrasoft",
     ("https://tab.bot/terms", "https://tab.bot/security"),
     {"zh-TW": ("private beta", "候補不保證", "交易與核准", "密碼及卡號"),
      "en": ("private beta", "guarantees neither", "transaction-specific approval", "passwords or card details"),
      "zh-Hans": ("private beta", "候补不保证", "交易与批准", "密码及卡号")}),
    ("https://www.tomo.ai/about", "Mapo Labs", ("https://www.tomo.ai/privacy",),
     {"zh-TW": ("授權人員可能審閱對話", "群聊", "其他參與者"),
      "en": ("authorized staff", "review conversations", "other group-chat participants"),
      "zh-Hans": ("授权人员可能审阅对话", "群聊", "其他参与者")}),
    ("https://poke.com/", "The Interaction Company",
     ("https://cognition.com/blog/interaction", "https://poke.com/pricing", "https://poke.com/privacy"),
     {"zh-TW": ("Cognition", "Maximum Privacy", "模型訓練排除", "額外費用"),
      "en": ("Cognition", "Maximum Privacy", "model training", "additional charges"),
      "zh-Hans": ("Cognition", "Maximum Privacy", "模型训练排除", "额外费用")}),
))
def test_added_personal_agents_keep_vendor_sources_and_safety_boundaries(
    locale: str, url: str, vendor: str, sources: tuple[str, ...],
    boundaries: dict[str, tuple[str, ...]],
) -> None:
    bullet = _personal_agent_bullet(locale, url)
    for term in (vendor, *sources, *boundaries[locale]):
        assert term in bullet, (locale, url, term)


def _visible_chinese_sentences(text: str) -> list[str]:
    """Count rendered prose, retaining code/identifier text and punctuation."""
    sentences: list[str] = []
    # A wrapped Markdown line is still one sentence. Paragraphs and list items
    # are separate blocks; a semicolon is not a sentence-ending punctuation mark.
    for block in re.split(r"\n\s*\n|\n(?=- \[)", text):
        code_spans: dict[str, str] = {}

        def protect_code(match: re.Match[str]) -> str:
            token = f"\x00CODE{len(code_spans)}\x00"
            code_spans[token] = match.group(2)
            return token

        visible = re.sub(r"(`+)(.*?)\1", protect_code, block, flags=re.DOTALL)
        visible = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", visible)
        visible = re.sub(r"<[^>]+>", "", visible)
        visible = re.sub(r"\*\*(.+?)\*\*", r"\1", visible, flags=re.DOTALL)
        visible = re.sub(r"^\s*(?:#{1,6}|[-*])\s+", "", visible, flags=re.MULTILINE)
        visible = re.sub(r"\s+", " ", unescape(visible)).strip()
        for token, literal in code_spans.items():
            visible = visible.replace(token, literal)
        sentences.extend(
            sentence.strip()
            for sentence in re.findall(r"[^。！？]+[。！？]?", visible)
            if sentence.strip()
        )
    return sentences


def test_personal_agent_sentence_counter_strips_markup_but_preserves_exact_identifiers() -> None:
    source = '<small>**請保留** [設定](https://example.com/' + 'x' * 100 + ') `OLLAMA_NO_CLOUD=1` 與 `Pro 100`。</small>'
    expected = "請保留 設定 OLLAMA_NO_CLOUD=1 與 Pro 100。"
    assert _visible_chinese_sentences(source) == [expected]
    assert len(_visible_chinese_sentences("甲" * 59 + "。" )[0]) == 60
    assert len(_visible_chinese_sentences("甲" * 60 + "。" )[0]) == 61


def test_personal_agent_sentence_counter_does_not_hide_wrapped_or_semicolon_clauses() -> None:
    assert _visible_chinese_sentences("甲" * 30 + "；\n" + "乙" * 30 + "。") == ["甲" * 30 + "； " + "乙" * 30 + "。"]
    assert len(_visible_chinese_sentences("甲" * 30 + "；\n" + "乙" * 30 + "。")[0]) > 60
    assert _visible_chinese_sentences("請保留 `A__B  C`。") == ["請保留 A__B  C。"]


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
@pytest.mark.parametrize("url", PERSONAL_AGENT_RESOURCE_URLS)
def test_personal_agent_resource_rows_name_an_audience_and_teaching_role(locale: str, url: str) -> None:
    row = _row_for_url(PAGES["everyday-user"][locale].read_text(encoding="utf-8"), url)
    audience, teaching, ordinary_users, official_form = {
        "zh-TW": ("適合誰：", "教什麼：", "日常使用者", "官方"),
        "en": ("For ", "Teaches ", "everyday users", "official"),
        "zh-Hans": ("适合谁：", "教什么：", "日常用户", "官方"),
    }[locale]
    for term in (audience, teaching, "⭐⭐⭐"):
        assert term in row, (locale, url, term)
    if url in OFFICIAL_PERSONAL_AGENT_RESOURCE_URLS:
        for term in (ordinary_users, official_form):
            assert term in row.casefold(), (locale, url, term)
    if "muse-personal" in url:
        assert {"zh-TW": "小商家", "en": "small-business owners", "zh-Hans": "小商家"}[locale] in row
    assert row.count("⭐") == 3


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_personal_agent_ratings_disclose_untested_comparisons_and_documented_teaching_value(locale: str) -> None:
    intro = _resource_intro(locale)
    required = {
        "zh-TW": ("三顆星是選讀，可以互相比著看", "產品沒有實測", "評分只看官方文件"),
        "en": ("Three stars mark optional examples to compare", "We haven’t tested these products",
               "Stars show teaching value, based on documentation"),
        "zh-Hans": ("三颗星是选读，可以互相比着看", "产品没有实测", "评分只看官方文档"),
    }[locale]
    for term in required:
        assert term in intro, (locale, term)


@pytest.mark.parametrize("locale", ("zh-TW", "zh-Hans"))
def test_introduced_personal_agent_chinese_sentences_stay_within_sixty_visible_characters(locale: str) -> None:
    text = PAGES["everyday-user"][locale].read_text(encoding="utf-8")
    # Prompts are copied, and quoted replies show what a model wrote. Neither is our prose.
    lessons = [
        re.sub(r"```text\n(?:.|\n)*?\n```|^> .*$", "", _without_details(_track_a(number, locale).read_text(encoding="utf-8")), flags=re.M)
        for number in (1, 2, 3, 4)
    ]
    prose = [*lessons, _resource_intro(locale)]
    for url in PERSONAL_AGENT_RESOURCE_URLS:
        row = _row_for_url(text, url)
        prose.extend(re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", row, re.DOTALL))
    for source in prose:
        # Every table cell and list item is a block of its own.
        for sentence in _visible_chinese_sentences(re.sub(r"</t[dh]>|\n(?=\s*(?:[-*]|\d+\.) )", "\n\n", source)):
            assert len(sentence) <= 60, (locale, len(sentence), sentence)


@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_everyday_user_teaches_permission_and_local_cloud_boundaries(locale: str) -> None:
    text = PAGES["everyday-user"][locale].read_text(encoding="utf-8")
    required = {
        "zh-TW": ("方案、地區", "管理員有沒有開", "寄信、改行事曆、刪檔案、買東西", "一定要設成**等你按同意**"),
        "en": ("plan, region", "administrator", "Sending email, changing a calendar, deleting files and buying things", "must always **wait for your OK**"),
        "zh-Hans": ("套餐、地区", "管理员有没有开", "发邮件、改日历、删文件、买东西", "一定要设成**等你点同意**"),
    }[locale]
    for token in required:
        assert token.casefold() in text.casefold(), (locale, token)

    # Command-line assistants and local runtimes moved to the pages that install them.
    suffix = "" if locale == "zh-TW" else f".{locale}"
    b1 = (ROOT / f"tracks/cli/A1-cli-intro{suffix}.md").read_text(encoding="utf-8")
    approval, sandbox = {
        "zh-TW": ("開啟操作前確認", "沙箱"),
        "en": ("Turn on approval prompts", "sandbox"),
        "zh-Hans": ("启用操作前确认", "沙箱"),
    }[locale]
    assert approval in _row_for_url(b1, "https://github.com/anthropics/claude-code")
    assert sandbox in _row_for_url(b1, "https://github.com/google-gemini/gemini-cli")
    setup = (ROOT / f"resources/setup-guide{suffix}.md").read_text(encoding="utf-8")
    ollama = next(line for line in setup.splitlines() if "https://docs.ollama.com/cloud" in line)
    assert "https://docs.ollama.com/faq" in ollama
    assert "`disable_ollama_cloud`" in ollama and "`OLLAMA_NO_CLOUD=1`" in ollama
    studio = next(line for line in setup.splitlines() if "https://lmstudio.ai/app-privacy" in line)
    assert "https://lmstudio.ai/docs/app/offline" in studio


def test_everyday_user_drops_stale_rankings_counts_times_and_high_risk_starters() -> None:
    forbidden = (
        "runoob.com",
        "platform.openai.com/docs/guides/prompt-engineering",
        "docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview",
        "81+",
        "90%",
        "30 分鐘",
        "30 minutes",
        "半小時",
        "half an hour",
        "1-2 days",
        "1–2 days",
        "1-2 天",
        "1–2 天",
        "最容易上手",
        "easiest CLI",
        "最大生態",
        "largest ecosystem",
        "每個答案都附引用",
        "every answer includes citations",
        "較收斂、不太瞎掰",
        "less prone to hallucination",
        "本地醫療 / 法律 / 財務",
        "local medical / legal / financial",
        "本地医疗 / 法律 / 财务",
    )
    for page in (*PAGES["everyday-user"].values(), *TRACK_A_ENTRY.values()):
        text = page.read_text(encoding="utf-8")
        assert not any(token.casefold() in text.casefold() for token in forbidden)
        assert not re.search(r"★\s*[\d,.]+[kKmM]?\+?", text)
    # A1–A4 say how long the exercises take, as the other tracks do. Nothing else is allowed back.
    durations = {"30 分鐘", "30 minutes", "半小時", "half an hour"}
    for page in (_track_a(number, locale) for number in (1, 2, 3, 4) for locale in ("zh-TW", "en", "zh-Hans")):
        text = page.read_text(encoding="utf-8")
        assert not any(token.casefold() in text.casefold() for token in forbidden if token not in durations), page
        assert not re.search(r"★\s*[\d,.]+[kKmM]?\+?", text), page


@pytest.mark.parametrize("role", PAGES)
def test_resource_tables_have_structured_trilingual_parity(role: str) -> None:
    expected_pairs = RESOURCE_PAIRS[role]
    expected_groups = ROWGROUPS[role]
    observed_tables: list[tuple[tuple[str, str], ...]] = []

    for locale in PAGES[role]:
        text = _role_page(role, locale)
        table = _resource_table(text, expected_pairs[0][0])
        groups = re.findall(r"<tbody>(.*?)</tbody>", table, flags=re.DOTALL)
        assert len(groups) == len(expected_groups)
        for group, size in zip(groups, expected_groups):
            assert len(re.findall(r"<tr>", group)) == size
            assert f'scope="rowgroup" rowspan="{size}"' in group

        pairs = []
        for row in _resource_rows(table):
            url = re.search(r'<a href="(https?://[^"]+)">', row)
            rating = re.search(r"⭐{3,5}", row)
            assert url and rating
            pairs.append((url.group(1), rating.group()))
        assert tuple(pairs) == expected_pairs
        observed_tables.append(tuple(pairs))

    assert len(set(observed_tables)) == 1


@pytest.mark.parametrize("role", PAGES)
@pytest.mark.parametrize("locale", ("zh-TW", "en", "zh-Hans"))
def test_each_resource_row_keeps_status_license_and_limitation(role: str, locale: str) -> None:
    text = _role_page(role, locale)
    for url, _rating in RESOURCE_PAIRS[role]:
        row = _row_for_url(text, url)
        expected_status = STATUS_TOKENS[RESOURCE_STATUS[url]][locale]
        expected_license = _localized_token(RESOURCE_LICENSE_OR_SERVICE[url], locale)
        expected_limit = RESOURCE_LIMIT_TOKENS[url][locale]
        for token in (expected_status, expected_license, expected_limit):
            assert token.casefold() in row.casefold(), (url, locale, token)

        if role == "developer":
            identities, surfaces = DEVELOPER_ROW_FACTS[url]
            for token in identities + surfaces:
                assert token.casefold() in row.casefold(), (url, locale, token)


def test_row_lookup_does_not_borrow_facts_from_an_earlier_row() -> None:
    text = """
<table><tbody>
<tr><td>coding agent</td><td>CLI／cloud／SDK</td><td>permission gate</td></tr>
<tr><td><a href="https://example.com/target">Target</a></td><td>IDE only</td></tr>
</tbody></table>
"""
    row = _row_for_url(text, "https://example.com/target")
    for leaked_token in ("coding agent", "CLI", "cloud", "SDK", "permission gate"):
        assert leaked_token.casefold() not in row.casefold()


@pytest.mark.parametrize("role", PAGES)
def test_freshness_urls_and_legacy_landings_are_mirrored(role: str) -> None:
    expected_urls: list[str] | None = None
    if role == "everyday-user":
        for page in PAGES[role].values():
            assert page.read_text(encoding="utf-8").count(FRESHNESS[role]) == 1
    pages = TRACK_A_ENTRY if role == "everyday-user" else PAGES[role]
    for locale, page in pages.items():
        text = without_own_language(page.read_text(encoding="utf-8"), locale)
        assert text.count(ENTRY_FRESHNESS if role == "everyday-user" else FRESHNESS[role]) == 1
        landing_markers = {
            "student": (),  # A new page, so there is no old address to keep.
            "researcher": (
                "## 📌", "## ⭐", "## 🧪", "## 🛠", "## ⭐",
                "## ⭐", "## 🧪", "## 🧪", "## 📖",
                "## 🧪", "## 📚",
            ),
            "developer": (
                "## 📌", "## ⭐", "## 🧩", "## 🛠", "## 📚",
                "## 🧪", "## 🧪", "<summary>🧯", "## 📚",
                "## ✅", "## ⭐",
            ),
            "teacher": (
                "## 📌", "## 🛡", "## 🧪", "## 🧪", "## 🧪",
                "## 📚", "## ⭐", "## ⭐", "## ⭐", "## ⭐", "## ⭐",
                "## 📚", "<summary>", "<summary>", "## 🛡", "<summary>⏱",
                "## ✅", "<summary>🤝",
            ),
            "knowledge-worker": (
                "## 📌", "## ⭐", "<strong>工作流", "<strong>知識工作者",
                "<strong>知識管理", "<strong>MCP", "## 🧪", "## 📚", "## 📖",
            ) if locale == "zh-TW" else (
                "## 📌", "## ⭐", "<strong>Workflow", "<strong>Knowledge-worker",
                "<strong>Knowledge", "<strong>MCP", "## 🧪", "## 📚", "## 📖",
            ) if locale == "en" else (
                "## 📌", "## ⭐", "<strong>工作流", "<strong>知识工作者",
                "<strong>知识管理", "<strong>MCP", "## 🧪", "## 📚", "## 📖",
            ),
            # The parts that moved out land on the section that links to their new page.
            "everyday-user": ("## 📌", *("## 🗺",) * 6, "## ✅"),
        }[role]
        anchor_positions = []
        for anchor, marker in zip(LEGACY_ANCHORS[role][locale], landing_markers, strict=True):
            anchor_text = f'<a id="{anchor}"></a>'
            assert text.count(anchor_text) == 1
            anchor_at = text.index(anchor_text)
            marker_at = text.index(marker, anchor_at)
            # Responsive wrapper metadata adds source characters, not landing content.
            landing_gap = re.sub(
                r'<div class="reader-route-table" role="region" tabindex="0" aria-label="[^"]+">',
                '', text[anchor_at:marker_at],
            )
            # Neither do other old addresses stacked on the same heading.
            landing_gap = re.sub(r'(?<=</a>)\s*<a id="[^"]+"></a>', '', landing_gap)
            assert 0 < len(landing_gap) < 240, (anchor, marker, len(landing_gap))
            anchor_positions.append(anchor_at)
        if role != "student":
            assert min(anchor_positions) > text.index("<!-- freshness:")
            assert len(set(anchor_positions)) >= 8

        expected_return = {
            "zh-TW": "[← 回主路線](../README.md)",
            "en": "[← Back to the main route](../README.en.md)",
            "zh-Hans": "[← 回到主路线](../README.zh-Hans.md)",
        }[locale]
        if role == "everyday-user":  # Track A follows Stage 3, like the footer says.
            expected_return = {
                "zh-TW": '<a href="../stages/tools-and-skills.md">← Stage 3 工具與技能</a>',
                "en": '<a href="../stages/tools-and-skills.en.md">← Stage 3 Tools and skills</a>',
                "zh-Hans": '<a href="../stages/tools-and-skills.zh-Hans.md">← Stage 3 工具与技能</a>',
            }[locale]
        visible = _without_details(text)
        assert expected_return in visible
        assert visible.index(expected_return) < visible.index("## 📌")
        urls = re.findall(r"https?://[^)\s<>\"]+", text)
        if expected_urls is None:
            expected_urls = urls
        else:
            assert urls == expected_urls


def test_current_research_name_privacy_status_and_curation_rules() -> None:
    for page in PAGES["researcher"].values():
        text = page.read_text(encoding="utf-8")
        assert "Gemini Notebook" in text and "NotebookLM" in text
        assert "https://support.google.com/gemininotebook/answer/17004255" in text
        assert re.search(
            r"open_deep_research.{0,300}(archived|封存|归档|历史|歷史)",
            text,
            re.DOTALL | re.IGNORECASE,
        )
        assert "WenyuChiou/" not in text
        assert "1M context" not in text and "1M token" not in text
        assert not re.search(r"★\s*[\d,.]+[kKmM]?\+?", text)


def test_teacher_tools_require_school_approval_and_use_current_product_names() -> None:
    approval_labels = {
        "zh-TW": "需由學校核准的教師雲端工具",
        "en": "Teacher cloud tools requiring school approval",
        "zh-Hans": "需由学校批准的教师云工具",
    }
    misleading_labels = {
        "zh-TW": "學校核准工具",
        "en": "School-approved tools",
        "zh-Hans": "学校批准工具",
    }
    current_url = "https://support.google.com/gemininotebook/answer/16337734"
    for locale, page in PAGES["teacher"].items():
        text = page.read_text(encoding="utf-8")
        assert approval_labels[locale] in text
        assert misleading_labels[locale] not in text
        assert "Gemini Notebook" in text and "NotebookLM" in text
        assert "Gemini Notebooks" not in text
        assert current_url in text
        assert "support.google.com/notebooklm/" not in text


@pytest.mark.parametrize("locale", PAGES["researcher"])
def test_research_question_has_sources_a_comparison_and_a_copyable_prompt(locale: str) -> None:
    visible = _without_details(PAGES["researcher"][locale].read_text(encoding="utf-8"))
    anchor = '<a id="research-question"></a>'
    assert visible.count(anchor) == 1
    start, rest = visible.split(anchor)
    warmup, exercise = rest.split("## 🛠", 1)
    assert "## 📌" in start
    suffix = "" if locale == "zh-TW" else f".{locale}"
    assert f"../resources/diagrams/research-citation{suffix}.png" in start
    assert "51.5%" in start and "51.5%" in warmup
    for landing in ("research-notes", "research-check"):
        assert f"](#{landing})" in start
        assert warmup.count(f'id="{landing}"') == 1
    assert "10.18653/v1/2023.findings-emnlp.467" in warmup
    doi = "10.18653/v1/2023.findings-emnlp.467"
    assert "](https://aclanthology.org/2023.findings-emnlp.467/)" in warmup
    assert f"](https://api.crossref.org/works/{doi})" in warmup
    assert "https://search.crossref.org/" not in warmup
    assert "](https://scholar.google.com/)" in warmup
    definition, setup = {
        "zh-TW": ("**書目**會列出論文的篇名、作者和出版年", "安裝或載入"),
        "zh-Hans": ("**书目**会列出论文的标题、作者和出版年份", "安装或加载"),
        "en": ("**bibliographic record** lists a paper’s title, authors and year", "install or load"),
    }[locale]
    assert definition in warmup
    assert setup in warmup.split("`paper-summarize`", 1)[0]
    for field in ("title", "author", "given", "family", "published", "date-parts"):
        assert f"`{field}`" in warmup
    assert "2023.findings-emnlp.467.pdf#page=7" in warmup
    assert "2023.emnlp-main.398.pdf#page=4" in warmup
    assert "Citation Checker" in warmup
    assert any(line.startswith("- [ ]") and "51.5%" in line for line in exercise.splitlines())
    assert "](#research-question)" in start
    assert "](#research-question)" in exercise.split("\n## ", 1)[0]
    assert "https://arxiv.org/abs/1706.03762" in exercise

    rows = [line for line in warmup.splitlines() if line.startswith("| [")]
    assert len(rows) == 2
    for row, paper, section in zip(
        rows, ("2023.findings-emnlp.467", "2023.emnlp-main.398"), ("§2.3", "§3.3"), strict=True
    ):
        assert f"https://aclanthology.org/{paper}/" in row and section in row
    assert re.search(r"^> .*\b10\b.*[?？]$", warmup, re.MULTILINE)
    goal = {"zh-TW": "一句能驗證的研究問題", "en": "one testable question",
            "zh-Hans": "一句能验证的研究问题"}
    assert any(line.startswith("- [ ]") and goal[locale] in line for line in exercise.splitlines())

    for skill in ("gap-to-topic", "zotero-skills", "paper-summarize",
                  "literature-triage-matrix", "research-design-helper"):
        assert f"`{skill}`" in warmup
    assert "mcp-skills-catalog" in warmup
    prompt = re.search(r"```text\n(.+?)\n```", warmup, re.DOTALL)
    assert prompt and all(name in prompt[1] for name in ("Liu", "Gao"))
    terms = {"zh-TW": "工具條款", "en": "terms", "zh-Hans": "工具条款"}
    chat = {"zh-TW": "一般聊天工具", "en": "into a chat", "zh-Hans": "一般聊天工具"}
    for token in (terms[locale], chat[locale]):
        assert token in warmup[:prompt.start()]


def test_research_literature_plugin_has_a_shared_scoped_check_date() -> None:
    dates = set()
    for path in PAGES["researcher"].values():
        text = path.read_text(encoding="utf-8")
        setup = text.split("**Scientific Literature**", 1)[1].split("</details>", 1)[0]
        match = re.search(
            r"<small>[^<]*Scientific Literature[^<]*(\d{4}-\d{2}-\d{2}) UTC</small>", setup
        )
        assert match, path
        dates.add(date.fromisoformat(match[1]))
    assert len(dates) == 1


def test_research_english_prompts_fit_github_mobile_copy_blocks() -> None:
    visible = _without_details(PAGES["researcher"]["en"].read_text(encoding="utf-8"))
    section = visible.split('id="research-question"', 1)[1].split("## 📚", 1)[0]
    # Both the two visible tasks and the two optional helpers must fit.
    assert section.count("```text") == 2
    full = PAGES["researcher"]["en"].read_text(encoding="utf-8")
    section = full.split('id="research-question"', 1)[1].split("## 📚", 1)[0]
    prompts = re.findall(r"```text\n(.+?)\n```", section, re.DOTALL)
    assert len(prompts) == 4
    # GitHub at 320 px leaves 178 px for text beside the copy control.
    for prompt in prompts:
        assert max(len(line.expandtabs()) for line in prompt.splitlines()) <= 23


def test_public_access_is_not_treated_as_upload_permission() -> None:
    required = {
        "zh-TW": ("授權或著作權", "工具條款", "公開可讀，不等於"),
        "en": ("license or copyright", "tool's terms", "not permission to upload"),
        "zh-Hans": ("许可或版权", "工具条款", "公开可读，不代表"),
    }
    forbidden = {
        "zh-TW": "公開 paper 可以直接使用",
        "en": "A public paper is fine to use",
        "zh-Hans": "公开 paper 可以直接使用",
    }
    import_action = {
        "zh-TW": "把論文加進",
        "en": "Add the paper",
        "zh-Hans": "把论文加到",
    }
    for locale, page in PAGES["researcher"].items():
        text = page.read_text(encoding="utf-8")
        visible = _without_details(text)
        assert all(token in visible for token in required[locale])
        assert visible.index(required[locale][0]) < visible.index(import_action[locale])
        assert forbidden[locale] not in text


@pytest.mark.parametrize("page", PAGES["developer"].values(), ids=PAGES["developer"])
def test_developer_rollback_note_is_outside_the_table(page: Path) -> None:
    text = page.read_text(encoding="utf-8")
    section = text[text.rindex("<details"):]
    html = markdown.markdown(section, extensions=["tables", "md_in_html"])
    table, end, note = html.partition("</table>")
    assert end and "<tbody>" in table
    assert "<code>git status</code>" not in table
    assert re.search(r"<p>[^<]*<code>git status</code>", note)


def test_developer_identity_and_surface_are_separate_axes() -> None:
    for page in PAGES["developer"].values():
        text = page.read_text(encoding="utf-8")
        assert "OpenRouter" in text and "Ollama" in text
        assert re.search(r"OpenRouter.{0,250}(Router|router)", text, re.DOTALL)
        assert re.search(
            r"Ollama.{0,250}(runtime|執行環境|运行环境)",
            text,
            re.DOTALL | re.IGNORECASE,
        )
        assert "核心身分" in text or "Core identity" in text or "核心身份" in text
        assert "surface" in text.casefold()
        for url, surfaces in (
            ("https://docs.grok.com/build", ("IDE", "CLI", "cloud", "SDK")),
            ("https://github.com/cline/cline", ("IDE", "CLI", "SDK")),
            ("https://github.com/continuedev/continue", ("CLI", "VS Code", "JetBrains")),
        ):
            row = _row_for_url(text, url)
            assert "coding agent" in row.casefold()
            for surface in surfaces:
                assert surface.casefold() in row.casefold()
        # An archived tool gives a new reader nothing to pick. Its row went to a
        # maintained one, and the tool must not come back as a suggestion.
        assert "roo code" not in text.casefold() and "roocodeinc" not in text.casefold()
        entries = _without_details(text).split("## 📚", 1)[1].split("## 📖", 1)[0]
        for tool in ("Claude Code", "OpenAI Codex", "GitHub Copilot", "Google Antigravity", "OpenCode", "Cline"):
            assert f"/> {tool}" in entries, tool
        assert re.search(
            r"continuedev/continue.{0,500}(read-only|不再積極維護|不再积极维护)",
            text,
            re.DOTALL | re.IGNORECASE,
        )
        assert not re.search(r"★\s*[\d,.]+[kKmM]?\+?", text)


@pytest.mark.parametrize("page", tuple(path for role in PAGES.values() for path in role.values()))
def test_role_pages_drop_known_stale_or_unsafe_claims(page: Path) -> None:
    # A brand icon next to its name is decorative. Empty quotes anywhere else are a lost word.
    text = re.sub(r'(<img class="aaz-brand-icon"[^>]*?) alt=""', r"\1", page.read_text(encoding="utf-8"))
    forbidden = (
        "採用度最高",
        "highest adoption",
        "采用度最高",
        "< 50 LOC",
        "read:user",
        "classic PAT",
        "首選",
        "首选",
        '""',
        "“”",
    )
    assert not any(token in text for token in forbidden)


def _assert_new_personal_agent_english_sentences_fit_written_style(text: str) -> None:
    intro_start = text.index("Stars show teaching value")
    intro_end = text.index("\n\n", intro_start)
    lessons = [_track_a(number, "en").read_text(encoding="utf-8") for number in (1, 2, 3, 4)]
    for block in [text[intro_start:intro_end], *lessons]:
        visible = re.sub(r"```text\n.*?\n```", "", block, flags=re.DOTALL)
        visible = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", visible)
        visible = visible.replace("**", "").replace("`", "")
        # Every heading, table cell and list item is a block of its own.
        visible = re.sub(r"</t[dh]>|\||\n(?=#|- |\d\. )", "\n\n", visible)
        visible = re.sub(r"<[^>]+>", "", visible)
        # Markdown line wrapping does not start a new rendered sentence.
        for paragraph in re.split(r"\n\s*\n", visible):
            joined = " ".join(paragraph.split())
            for sentence in re.split(r"(?<=[.!?])\s+", joined):
                assert len(re.findall(r"\S+", sentence)) <= 30, sentence


def test_new_personal_agent_english_sentences_fit_written_style() -> None:
    text = PAGES["everyday-user"]["en"].read_text(encoding="utf-8")
    _assert_new_personal_agent_english_sentences_fit_written_style(text)


@pytest.mark.parametrize("separator", (" ", "\n"))
def test_personal_agent_english_length_guard_rejects_wrapped_review_sentence(separator: str) -> None:
    text = PAGES["everyday-user"]["en"].read_text(encoding="utf-8")
    fixed = "Personal Agents checked `2026-10-02 UTC` and `2026-10-16 UTC`, others `2026-12-22 UTC`."
    overlong = "Other resources retain their `2026-12-22 UTC` status check; Personal Agent entries were added or re-verified on `2026-10-16 UTC`" + separator + "and receive three stars as optional concrete product examples to compare, rather than required tools."
    assert fixed in text
    with pytest.raises(AssertionError):
        _assert_new_personal_agent_english_sentences_fit_written_style(text.replace(fixed, overlong))


def test_resource_lookup_does_not_confuse_a_chooser_with_its_catalog() -> None:
    target = "https://example.com/tool"
    chooser = f'<table><tr><td><a href="{target}">Pick this</a></td></tr></table>'
    catalog = f'<div class="reader-resource-catalog" role="region"><table align="center"><tbody><tr><td><a href="{target}">Tool</a></td><td>Real limits</td></tr></tbody></table></div>'
    text = chooser + catalog
    assert "Real limits" in _row_for_url(text, target)
    assert "Pick this" not in _resource_table(text, target)
    with pytest.raises(AssertionError):
        _row_for_url(chooser + catalog.replace(target, "https://example.com/other"), target)


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_track_b_project_has_a_fresh_start_and_a_safe_handover(suffix: str) -> None:
    def lesson(stem: str) -> str:
        return (ROOT / f"{stem}{suffix}.md").read_text(encoding="utf-8")

    recipe, when = {
        "": ("食譜", "需要時"),
        ".zh-Hans": ("食谱", "需要时"),
        ".en": ("recipe", "until you need them"),
    }[suffix]
    card = next(line for line in lesson("tracks/cli/A2-cli-workflow").splitlines()
                if "<strong>" in line and re.search(r"<strong>[^<]*Skill", line))
    assert recipe in card and when in card
    b2 = lesson("tracks/cli/shopping-list-lab")
    install = f"](../../resources/first-python{suffix}.md#first-local-exercise)"
    steps = [b2.index(step) for step in (install, "git init\n", "git add .gitignore README.txt shopping.py test_shopping.py\n", 'git commit -m "Start"')]
    assert steps == sorted(steps)
    assert "git --version" in lesson("resources/first-python").split('id="first-local-exercise"', 1)[1]
    # A reader may already have settings. The lesson adds one part and keeps the rest.
    keep = {"": "保留其他內容", ".zh-Hans": "保留其他内容", ".en": "keep"}[suffix]
    hook = next(line for line in lesson("stages/harness-and-loop").splitlines() if "`.claude/settings.json`" in line)
    assert "`PostToolUse`" in hook and keep in hook.split("`PostToolUse`", 1)[1]

    b3 = lesson("stages/05-claude-code-ecosystem")
    assert "`pwd`" in b3
    servers = [line for line in b3.splitlines() if "npx -y @modelcontextprotocol" in line]
    assert len(servers) == 2
    assert all("/server-filesystem@2.5.0 --read-only --confine-roots " in line for line in servers)

    # B5 finishes the page: one button, one loop with a limit, one guide for a friend.
    b5 = _without_details(lesson("tracks/cli/A3-cli-production"))
    button, loop, guide, own = re.findall(r"```text\n(.*?)\n```", b5.split("## 🛠", 1)[1], re.S)
    leave, stop = {
        "": ("不要動到我的回覆", "最多改 3 次"),
        ".zh-Hans": ("不要动到我的回复", "最多改 3 次"),
        ".en": ("Leave my replies", "Make 3 edits at most"),
    }[suffix]
    assert "cases.csv" in button and leave in " ".join(button.split())
    assert "cases.csv" in loop and stop in " ".join(loop.split())
    language = suffix.lstrip(".") or "zh-TW"
    assert guide.strip() == (ROOT / f"examples/dinner/src/{language}/guide.txt").read_text(encoding="utf-8").strip()
    # The mini-project starts the same way as B1: questions first, a plan, and no code yet.
    questions, no_code = {
        "": ("一次問我一個問題", "先不要寫程式"),
        ".zh-Hans": ("一次问我一个问题", "先不要写代码"),
        ".en": ("one question at a time", "Don't write code yet"),
    }[suffix]
    asked = own.replace("\n", " " if suffix == ".en" else "")
    assert questions in asked and no_code in asked and "plan.txt" in asked
    # Friends try it with made-up replies. The real file has everyone's names in it.
    hand_over = b5.split('id="hand-over"', 1)[1].split("\n## ", 1)[0]
    assert "`replies.csv`" in hand_over.split("```text", 1)[0]
    upgrade = {"": "助手升級後", ".zh-Hans": "助手升级后", ".en": "After an assistant upgrade"}[suffix]
    assert upgrade in b5.split("## 🔑", 1)[1].split("\n## ", 1)[0]

    # The GitHub steps are optional, in the same safe order as before.
    lab = lesson("tracks/cli/github-lab")
    visible = _without_details(lab)
    recipe_check = lab.split('id="verify-list"', 1)[1].split('id="projects"', 1)[0]
    assert "```text" in recipe_check and "2026-10-01" in recipe_check
    assert "check_recipe.py" in recipe_check and "shopping.py" in recipe_check
    first_step = visible.split('id="cli-10"', 1)[1].split('id="plan-first"', 1)[0]
    assert first_step.index("`.github/workflows/tests.yml`") < first_step.index("```yaml")
    assert "```text" not in first_step
    # A model joins the review only after the plain tests, and only as an option.
    assert lab.index("```yaml") < lab.index('id="ai-in-ci"') < lab.index("codex-action")
    finish = visible.split("## ✅", 1)[1]
    red, green = {"": ("紅燈", "綠燈"), ".zh-Hans": ("红灯", "绿灯"), ".en": ("red", "green")}[suffix]
    assert any(line.startswith("- [ ]") and red in line and green in line for line in finish.splitlines())

    handoff = visible.split('id="cli-12"', 1)[1].split("\n## ", 1)[0]
    look_only = {"": "只回答，不要改檔", ".zh-Hans": "只回答，不要改文件", ".en": "Don't edit files."}[suffix]
    steps = [handoff.index(step) for step in ("git clone", "git config core.hooksPath hooks", "```text", look_only)]
    assert steps == sorted(steps) and "git add" not in handoff
    for label in ("GitHub Actions", "**Tests**", "**Files changed**", "**Merge pull request**"):
        assert label in visible


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_github_lab_workflow_is_read_only_pinned_and_really_fails(suffix: str, tmp_path: Path) -> None:
    import os
    import shutil
    import subprocess
    import sys

    import yaml

    def embedded(page: str) -> str:
        block, = re.findall(r"```yaml\n(.*?)```", (ROOT / page).read_text(encoding="utf-8"), re.S)
        return block

    source = embedded(f"tracks/cli/github-lab{suffix}.md")
    assert source == embedded("tracks/cli/github-lab.md")
    workflow = yaml.load(source, Loader=yaml.BaseLoader)
    assert workflow["name"] == "Tests" and workflow["on"] == "pull_request"
    assert workflow["permissions"] == {"contents": "read"}
    assert list(workflow["jobs"]) == ["test"]
    job = workflow["jobs"]["test"]
    # A job may not widen the permissions or bring in secrets.
    assert set(job) == {"runs-on", "timeout-minutes", "steps"} and job["timeout-minutes"] == "5"
    checkout, check = job["steps"]
    assert re.fullmatch(r"actions/checkout@[0-9a-f]{40}", checkout["uses"])
    assert checkout == {"uses": checkout["uses"], "with": {"persist-credentials": "false"}}
    assert check == {"run": "python3 -m unittest"}

    # Run the same command on the practice project. The lesson adds one bad line, then removes it.
    project = tmp_path / "shopping-list"
    language = suffix.lstrip(".") or "zh-TW"
    shutil.copytree(ROOT / "examples/shopping-list" / language, project, ignore=shutil.ignore_patterns("__pycache__"))
    program = project / "shopping.py"
    broken = program.read_text(encoding="utf-8")
    fixed = broken.replace("if food in fridge:", 'if food in fridge and fridge[food]["expires"] >= today:')
    assert fixed != broken
    for content, passed, shown in ((fixed, True, "OK"), (fixed + "oops\n", False, "NameError"), (fixed, True, "OK")):
        program.write_text(content, encoding="utf-8")
        command = [sys.executable, "-B", *check["run"].split()[1:]]
        result = subprocess.run(
            command, cwd=project, capture_output=True, text=True, encoding="utf-8", timeout=30,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
        assert (result.returncode == 0) == passed and shown in result.stderr


@pytest.mark.parametrize("suffix", ("", ".en", ".zh-Hans"))
def test_track_role_and_capstone_prompts_fit_a_phone(suffix: str) -> None:
    from unicodedata import east_asian_width

    def prompts(page: str, end: str) -> list[str]:
        text = (ROOT / f"{page}{suffix}.md").read_text(encoding="utf-8")
        blocks = re.findall(r"```(?:text|markdown)\n(.*?)\n```", _without_details(text).split(end, 1)[0], re.DOTALL)
        assert blocks, page
        return blocks

    lessons = [
        *prompts("tracks/cli/A1-cli-intro", "## 🎯"),
        *prompts("tracks/cli/A2-cli-workflow", "## 🎯"),
        *prompts("stages/05-claude-code-ecosystem", 'id="reference"'),
        *prompts("tracks/cli/code-and-test", "## ✅"),
        *prompts("tracks/cli/A3-cli-production", "## 🎯"),
        *prompts("tracks/cli/github-lab", "## 🎯"),
    ]
    exercises = []
    for role in ("researcher", "developer", "student", "teacher", "knowledge-worker"):
        path = ROOT / f"branches/for-{role}{suffix}.md"
        visible = _without_details(path.read_text(encoding="utf-8"))
        sections = re.findall(r"^## (?:🛠|🌱|📋).*?(?=^## )", visible, re.DOTALL | re.MULTILINE)
        blocks = re.findall(r"```text\n(.*?)\n```", "\n".join(sections), re.DOTALL)
        assert len(blocks) >= {"student": 5, "knowledge-worker": 2}.get(role, 1), path
        exercises.extend(blocks)
    # Track A is made for phones, so its folded prompts count as well.
    for name, count in zip(("tracks/personal/" + page for page in TRACK_A_PAGES), (6, 4, 6, 5), strict=True):
        blocks = re.findall(r"^```text\n(.*?)\n```", (ROOT / f"{name}{suffix}.md").read_text(encoding="utf-8"), re.DOTALL | re.M)
        assert len(blocks) >= count, name
        exercises.extend(blocks)
    reference = (ROOT / f"resources/personal-assistant-reference{suffix}.md").read_text(encoding="utf-8")
    exercises.extend(re.findall(r"```text\n(.*?)\n```", reference, re.DOTALL))

    capstone = (ROOT / f"CAPSTONE{suffix}.md").read_text(encoding="utf-8")
    quotes = re.findall(r"~~~text\n(.*?)\n~~~", _without_details(capstone), re.DOTALL)
    assert len(quotes) >= 3
    for prompt in [*lessons, *exercises, *quotes]:
        for line in prompt.splitlines():
            # At 320 px GitHub leaves about 178 px after padding in a copyable block.
            # Estimate the observed CJK / Latin glyph widths with a little room to spare.
            width = sum(14 if east_asian_width(c) in "WF" else 7.5 for c in line)
            assert width <= 176, line


@pytest.mark.parametrize(
    "suffix,skip",
    [
        ("", "就跳過這一步"),
        (".zh-Hans", "就跳过这一步"),
        (".en", "Skip `python starter.py score --save` if you already ran it"),
    ],
)
def test_capstone_baseline_is_saved_once(suffix: str, skip: str) -> None:
    page = (ROOT / f"CAPSTONE{suffix}.md").read_text(encoding="utf-8")
    save, = (line for line in page.splitlines() if "score --save" in line)
    assert skip in save
    assert page.index(save) < page.index("score --compare")
