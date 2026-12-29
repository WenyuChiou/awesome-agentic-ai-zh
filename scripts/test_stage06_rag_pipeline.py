"""Contracts for the Stage 06 detailed RAG pipeline and localized diagrams."""

from __future__ import annotations

import hashlib
import re
import struct
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "zh-TW": ROOT / "stages/06-memory-rag.md",
    "en": ROOT / "stages/06-memory-rag.en.md",
    "zh-Hans": ROOT / "stages/06-memory-rag.zh-Hans.md",
}
ADVANCED_PAGES = {
    "zh-TW": ROOT / "resources/advanced-rag.md",
    "en": ROOT / "resources/advanced-rag.en.md",
    "zh-Hans": ROOT / "resources/advanced-rag.zh-Hans.md",
}
DIAGRAMS = {
    "zh-TW": ROOT / "resources/diagrams/rag-pipeline-overview.png",
    "en": ROOT / "resources/diagrams/rag-pipeline-overview.en.png",
    "zh-Hans": ROOT / "resources/diagrams/rag-pipeline-overview.zh-Hans.png",
}
PIPELINE_HEADINGS = {
    "zh-TW": "## 🌐 RAG 怎麼從文件找到答案？",
    "en": "## 🌐 How RAG finds answers",
    "zh-Hans": "## 🌐 RAG 怎么从文档找到答案？",
}


def _basic_pipeline_detail(text: str) -> str:
    matches = re.findall(r'<details markdown="1">(.*?)</details>', text, flags=re.DOTALL)
    candidates = [block for block in matches if "2-step RAG" in block]
    assert len(candidates) == 1
    return candidates[0]


def test_each_locale_uses_its_own_readable_distinct_pipeline_diagram() -> None:
    hashes: set[str] = set()
    for locale, diagram in DIAGRAMS.items():
        data = diagram.read_bytes()
        assert data.startswith(b"\x89PNG\r\n\x1a\n")
        width, height = struct.unpack(">II", data[16:24])
        assert width >= 1600 and height >= 900
        hashes.add(hashlib.sha256(data).hexdigest())

        text = PAGES[locale].read_text(encoding="utf-8")
        detail = _basic_pipeline_detail(text)
        assert f"../resources/diagrams/{diagram.name}" in detail
    assert len(hashes) == 3


def test_pipeline_keeps_two_lanes_and_optional_steps_clear() -> None:
    expected = {
        "zh-TW": ("先整理資料", "問題來", "可選", "證據", "來源"),
        "en": ("prepares the data", "question arrives", "optional", "evidence", "citations"),
        "zh-Hans": ("先整理数据", "问题来", "可选", "证据", "来源"),
    }
    for locale, page in PAGES.items():
        detail = _basic_pipeline_detail(page.read_text(encoding="utf-8"))
        for term in expected[locale]:
            assert term.casefold() in detail.casefold()
        assert "2-step RAG" in detail
        assert "Agentic RAG" in detail
        assert "Hybrid RAG" in detail
        assert "Hybrid Search" in detail


def test_retrieval_is_not_reduced_to_vector_database() -> None:
    web_terms = {"zh-TW": "網站", "en": "web", "zh-Hans": "网站"}
    for locale, page in PAGES.items():
        text = page.read_text(encoding="utf-8")
        detail = _basic_pipeline_detail(text)
        for term in ("BM25", "SQL", web_terms[locale], "vector database"):
            assert term.casefold() in detail.casefold()


def test_bm25_has_a_plain_meaning_at_the_stage6_encounter() -> None:
    meanings = {"zh-TW": "關鍵字", "en": "keyword", "zh-Hans": "关键词"}
    for locale, page in PAGES.items():
        text = page.read_text(encoding="utf-8")
        # The same explanation is visible before the catalog and inside the optional diagram.
        for part in (_basic_pipeline_detail(text), re.sub(r"<details.*?</details>", "", text, flags=re.S)):
            first = next(line for line in part.splitlines() if "BM25" in line)
            assert "Best Matching 25" in first
            assert meanings[locale] in first.lower()


def test_stage6_copyable_commands_only_run_the_local_path() -> None:
    folders = ("01-embeddings", "02-vector-db", "03-chunking-comparison",
               "04-full-rag-pipeline", "05-long-term-memory")
    versions = {"zh-TW": ("本機版", "選用版", "雲端版"), "zh-Hans": ("本地版", "选用版", "云端版"),
                "en": ("local version", "optional version", "cloud version")}
    for locale, page in PAGES.items():
        local, optional, cloud = versions[locale]
        text = page.read_text(encoding="utf-8")
        commands = re.findall(r"```bash\n(cd examples/stage-6/.*?)```", text, flags=re.DOTALL)
        assert len(commands) == len(folders)
        for folder, command in zip(folders, commands):
            assert command.startswith(f"cd examples/stage-6/{folder}\n")
            assert command.endswith("\ncd ../../..\n")
            assert "python starter.py" in command
            assert "starter_anthropic.py" not in command
            install = "python -m pip install -r requirements.txt"
            assert command.index(f"cd examples/stage-6/{folder}") < command.index(install)
            assert command.index(install) < command.index("python starter.py")
            assert (ROOT / "examples/stage-6" / folder / "requirements.txt").is_file()
            # Both versions remain available in each linked exercise guide.
            suffix = page.name.removeprefix("06-memory-rag")
            guide = ROOT / "examples/stage-6" / folder / f"README{suffix}"
            assert f"../examples/stage-6/{folder}/{guide.name}" in text
            details = guide.read_text(encoding="utf-8").lower()
            assert local in details and (optional in details or cloud in details)
        assert local in text.lower() and optional in text.lower()


def test_advanced_experiment_compares_three_cumulative_runs() -> None:
    for page in ADVANCED_PAGES.values():
        text = page.read_text(encoding="utf-8")
        experiment = text.split("## 🛠", 1)[1].split("<details", 1)[0]
        assert re.search(r"2\. \*\*A[：:]", experiment)
        assert re.search(r"3\. \*\*B[：:]", experiment)
        assert re.search(r"4\. \*\*C[：:]", experiment)
        assert all(term in experiment for term in ("BM25", "Recall@5"))


def test_current_hybrid_search_sources_and_graphrag_status_are_locked() -> None:
    langchain = "https://docs.langchain.com/oss/python/deepagents/retrieval"
    old_langchain = "https://docs.langchain.com/oss/python/langchain/retrieval"
    qdrant = "https://qdrant.tech/documentation/search/hybrid-queries/"
    weaviate = "https://docs.weaviate.io/weaviate/concepts/search/hybrid-search"
    old_urls = (
        "https://qdrant.tech/documentation/concepts/hybrid-queries/",
        "https://docs.weaviate.io/weaviate/search/hybrid",
    )
    maintenance_terms = {
        "zh-TW": "維護模式",
        "en": "maintenance mode",
        "zh-Hans": "维护模式",
    }
    for locale, page in PAGES.items():
        gateway = page.read_text(encoding="utf-8")
        advanced = ADVANCED_PAGES[locale].read_text(encoding="utf-8")
        combined = gateway + advanced
        assert langchain in combined
        assert old_langchain not in combined
        assert "2026-12-16" in gateway
        assert "2026-12-16" in advanced
        assert qdrant in advanced
        assert weaviate in advanced
        assert not any(url in combined for url in old_urls)
        assert "https://github.com/microsoft/graphrag" in advanced
        assert re.search(
            rf"GraphRAG.{{0,500}}{maintenance_terms[locale]}", advanced, flags=re.DOTALL
        )


def test_pipeline_diagram_stays_inside_a_closed_disclosure() -> None:
    for page in PAGES.values():
        text = page.read_text(encoding="utf-8")
        detail = _basic_pipeline_detail(text)
        assert "rag-pipeline-overview" in detail
        opening = text[: text.index(detail)].rsplit("<details", 1)[-1].split(">", 1)[0]
        assert " open" not in opening


def test_pipeline_heading_stays_visible_and_adjacent_to_its_disclosure() -> None:
    for locale, page in PAGES.items():
        text = page.read_text(encoding="utf-8")
        heading = PIPELINE_HEADINGS[locale]
        expected = (
            f'{heading}\n\n<details markdown="1">\n'
            "<summary>"
        )
        assert text.count(heading) == 1
        assert expected in text
        assert "\n## " not in _basic_pipeline_detail(text)
