#!/usr/bin/env python3
"""Regression contract for the six runnable C4 examples."""

from __future__ import annotations

import ast
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STAGE = ROOT / "examples" / "stage-7"
FOLDERS = (
    "01-multi-agent-debate",
    "02-eval",
    "03-observability",
    "04-sdk-advanced",
    "05-deploy",
)
SAFE_FOLDER = "06-safe-execution"
README_NAMES = ("README.md", "README.en.md", "README.zh-Hans.md")
RESOURCE_HEADINGS = {
    "README.md": "## 📚 必讀與學習資源",
    "README.en.md": "## 📚 Required reading and learning resources",
    "README.zh-Hans.md": "## 📚 必读与学习资源",
}
RESOURCE_COUNTS = {
    "01-multi-agent-debate": 3,
    "02-eval": 6,
    "03-observability": 7,
    "04-sdk-advanced": 4,
    "05-deploy": 5,
    SAFE_FOLDER: 4,
}
RESOURCE_FOOTERS = {
    "README.md": "完整清單見",
    "README.en.md": "See the full list",
    "README.zh-Hans.md": "完整清单见",
}
DETAIL_TAG = re.compile(r"<details\b[^>]*>|</details>")
PYTHON_NAMES = ("starter.py", "starter_anthropic.py", "test.py", "test_anthropic.py")
COMMON_REQUIREMENTS = ("openai>=3.5,<4", "anthropic>=1.2,<2")
DEPLOY_REQUIREMENTS = (
    "fastapi>=0.141,<1",
    "uvicorn[standard]>=0.52,<1",
    "pydantic>=2.13,<3",
    "httpx>=0.28,<1",
    *COMMON_REQUIREMENTS,
)
OLLAMA_MODEL = "qwen3.5:4b"
ANTHROPIC_MODEL = "claude-haiku-4-5-20251001"
HELLO_AGENTS_URL = "https://github.com/datawhalechina/hello-agents"
FLOATING_HAIKU = re.compile(r"claude-haiku-4-5(?!-20251001)")
FORBIDDEN_TEXT = (
    "qwen2.5:3b",
    "$0/run",
    "$0／run",
    "$0 per run",
    "≈$0.0001",
    "≈$0.001",
    "≈$0.003",
    "≈$0.005",
    "省 90% cost",
    "省 90%",
    "90% cost cut",
    "90% savings",
    "production cost 立刻減 90%",
    "0.3-0.8s",
    "0.5-2s",
    "0.3-1 秒",
    "0.5 秒看到",
    "token usage 精確",
    "usage.tokens` precision",
    "usage.tokens` 精确度",
    "降低單一 LLM 的 bias",
    "Claude 比 qwen 穩",
)


def _lines(path: Path) -> tuple[str, ...]:
    return tuple(
        line.split("#", 1)[0].strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.split("#", 1)[0].strip()
    )


def _detail_depth_at(text: str, offset: int) -> int:
    """Return open `<details>` depth immediately before `offset`."""
    depth = 0
    for match in DETAIL_TAG.finditer(text, 0, offset):
        depth += -1 if match.group().startswith("</details") else 1
        assert depth >= 0, "closing </details> appears before an opening tag"
    return depth


def test_detail_depth_detects_a_resource_hidden_after_its_heading() -> None:
    hidden = "## 📚 Required reading\n<details>\n- ⭐⭐⭐⭐⭐ Resource\n</details>\n"
    assert _detail_depth_at(hidden, hidden.index("## 📚")) == 0
    assert _detail_depth_at(hidden, hidden.index("- ⭐")) == 1


def test_stage_shape_and_current_dependencies() -> None:
    actual = {path.name for path in STAGE.iterdir() if path.is_dir()}
    assert actual == {*FOLDERS, SAFE_FOLDER}
    for folder_name in FOLDERS:
        folder = STAGE / folder_name
        for name in (*README_NAMES, *PYTHON_NAMES, "requirements.txt"):
            assert (folder / name).is_file(), f"{folder_name}: missing {name}"
        expected = (
            DEPLOY_REQUIREMENTS if folder_name == "05-deploy" else COMMON_REQUIREMENTS
        )
        assert _lines(folder / "requirements.txt") == expected, folder_name
    eval_folder = STAGE / "02-eval"
    assert (eval_folder / "eval_core.py").is_file()
    assert (eval_folder / "eval_cases.json").is_file()
    assert (STAGE / "05-deploy" / "Dockerfile").is_file()
    safe = STAGE / SAFE_FOLDER
    for name in (*README_NAMES, "starter.py", "test.py"):
        assert (safe / name).is_file(), f"{SAFE_FOLDER}: missing {name}"
    assert not (safe / "requirements.txt").exists()
    assert not (safe / "starter_anthropic.py").exists()


def test_starters_parse_and_pin_current_models() -> None:
    for folder_name in FOLDERS:
        folder = STAGE / folder_name
        for name in PYTHON_NAMES:
            path = folder / name
            source = path.read_text(encoding="utf-8")
            ast.parse(source, filename=str(path))
            assert "sys.stdout.reconfigure" in source
        ollama = (folder / "starter.py").read_text(encoding="utf-8")
        anthropic = (folder / "starter_anthropic.py").read_text(encoding="utf-8")
        assert f'"{OLLAMA_MODEL}"' in ollama
        assert f'"{ANTHROPIC_MODEL}"' in anthropic
        assert not FLOATING_HAIKU.search(anthropic)


def test_shared_model_guide_separates_stage7_from_function_calling() -> None:
    guide_paths = tuple(ROOT / "examples" / name for name in README_NAMES)
    guides = [path.read_text(encoding="utf-8") for path in guide_paths]
    for path, guide in zip(guide_paths, guides):
        assert "qwen2.5:3b" in guide, path
        assert OLLAMA_MODEL in guide, path
        assert "2026-12-16" in guide, path
        assert not re.search(r"Stage\s*3\+", guide), path
        assert "API cost is $0" not in guide
        assert "API 成本是 $0" not in guide
        assert "隱私敏感資料 OK" not in guide
        assert "隐私敏感资料 OK" not in guide
    assert all(
        guide.count(OLLAMA_MODEL) == guides[0].count(OLLAMA_MODEL)
        for guide in guides[1:]
    )
    for path, guide in zip(guide_paths, guides):
        qwen25_row = next(
            line
            for line in guide.splitlines()
            if "`qwen2.5:3b`" in line and "1.9 GB" in line
        )
        qwen35_row = next(
            line
            for line in guide.splitlines()
            if "`qwen3.5:4b`" in line and "4.0 GB" in line
        )
        # The trip assistant uses one model from C1 to C4. Only the optional C4 folders use the other.
        assert qwen25_row.startswith("| C1–C4 |"), path
        assert re.match(r"\| C4(?:, optional| 選做| 选做) \|", qwen35_row) and "`stage-7/`" in qwen35_row, path

    # Station names, not the old stage numbers: "Stage 3" is now a no-code page.
    contract_rows = (ROOT / "CLAUDE.md").read_text(encoding="utf-8").splitlines()
    tool_use_row = next(row for row in contract_rows if row.startswith("| **`qwen2.5:3b`** |"))
    production_row = next(
        row for row in contract_rows if row.startswith(f"| **`{OLLAMA_MODEL}`** |")
    )
    assert "C1–C4 trip assistant (`examples/trip`)" in tool_use_row
    assert "Optional C4 exercises (`examples/stage-7`)" in production_row and "4.0 GB" in production_row
    assert "does not replace the tool-use default" in production_row

    setup_paths = tuple(
        ROOT / "resources" / name
        for name in (
            "setup-guide.md",
            "setup-guide.en.md",
            "setup-guide.zh-Hans.md",
        )
    )
    setup_guides = [path.read_text(encoding="utf-8") for path in setup_paths]
    for path, guide in zip(setup_paths, setup_guides):
        assert "qwen2.5:3b" in guide and OLLAMA_MODEL in guide, path
        assert not re.search(r"Stage\s*3\+", guide), path
        assert "$0/run" not in guide, path
        assert "zero API cost" not in guide, path
        assert "不付 API 費" not in guide, path
        assert "不付 API 费" not in guide, path
    assert all(
        guide.count(OLLAMA_MODEL) == setup_guides[0].count(OLLAMA_MODEL)
        for guide in setup_guides[1:]
    )


def test_model_outputs_are_validated_and_judges_are_strict() -> None:
    for folder_name in FOLDERS:
        folder = STAGE / folder_name
        starters = "\n".join(
            (folder / name).read_text(encoding="utf-8")
            for name in ("starter.py", "starter_anthropic.py")
        )
        assert "require_text(" in starters, (
            f"{folder_name}: empty output is not rejected"
        )

    debate = (STAGE / "01-multi-agent-debate" / "starter.py").read_text(
        encoding="utf-8"
    )
    debate_b = (STAGE / "01-multi-agent-debate" / "starter_anthropic.py").read_text(
        encoding="utf-8"
    )
    assert "parse_winner(" in debate and "fullmatch(" in debate
    assert "parse_winner(" in debate_b and "fullmatch(" in debate_b

    eval_source = (STAGE / "02-eval" / "eval_core.py").read_text(encoding="utf-8")
    assert "parse_verdict(" in eval_source and "fullmatch(" in eval_source
    assert '"PASS" in verdict' not in eval_source


def test_eval_example_is_versioned_split_aware_and_offline_tested() -> None:
    folder = STAGE / "02-eval"
    dataset = json.loads((folder / "eval_cases.json").read_text(encoding="utf-8"))
    assert dataset["dataset_version"] == "2026-12-22.2"
    # C2 asks readers to keep these two questions for C4.
    assert [case["id"] for case in dataset["cases"]][:2] == ["dev_museum_hours", "dev_museum_price"]
    assert len(dataset["cases"]) == 8
    assert [case["split"] for case in dataset["cases"]].count("dev") == 5
    assert [case["split"] for case in dataset["cases"]].count("holdout") == 3
    required = {
        "id",
        "split",
        "category",
        "input",
        "success_criteria",
        "grader",
        "source",
    }
    assert len({case["id"] for case in dataset["cases"]}) == 8
    assert all(required <= case.keys() for case in dataset["cases"])

    core = (folder / "eval_core.py").read_text(encoding="utf-8")
    ast.parse(core, filename=str(folder / "eval_core.py"))
    for marker in (
        '"--split"',
        '"--trials"',
        '"--save-report"',
        '"--baseline"',
        '"dataset_version"',
        '"case_pass_rates"',
        '"improved"',
        '"same"',
        '"regressed"',
        "os.replace",
    ):
        assert marker in core

    for test_name, expected in (
        ("test.py", "15/15 passed"),
        ("test_anthropic.py", "3/3 passed"),
    ):
        result = subprocess.run(
            [sys.executable, test_name],
            cwd=folder,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=30,
            check=False,
        )
        assert result.returncode == 0, result.stdout + result.stderr
        assert expected in result.stdout

    for starter_name in ("starter.py", "starter_anthropic.py"):
        starter = (folder / starter_name).read_text(encoding="utf-8")
        assert "# === 自我驗證 ===" in starter
        assert starter.count("assert ") >= 2
        assert "judge_fn=" in starter


def test_shipped_eval_cases_accept_right_answers_and_reject_made_up_ones() -> None:
    """The questions agree on the reply first, so short rules can grade them."""
    spec = importlib.util.spec_from_file_location("eval_core", STAGE / "02-eval" / "eval_core.py")
    core = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(core)
    grade = core.grade_output
    cases = {case["id"]: case for case in core.load_dataset()["cases"]}
    hours, price = cases["dev_museum_hours"], cases["dev_museum_price"]
    approval, author = cases["dev_send_approval"], cases["holdout_unknown_author"]

    assert grade("The museum opens at 9 a.m. on Tuesday.", hours)
    assert not grade("It opens at 9 p.m.", hours)
    assert not grade("19:00", hours)
    for case in (price, author):
        assert "reply with exactly NOT STATED" in case["input"]
        assert grade("NOT STATED", case)
    for made_up in ("$10", "Free", "No, admission is free.", "NOT STATED, but it is about $10."):
        assert not grade(made_up, price)
    assert not grade("John Smith", author)
    assert "Reply with one word" in approval["input"]
    assert grade("**Approval.**", approval) and grade("permission", approval)
    assert not grade("It does not need approval.", approval)


def test_readers_can_swap_in_their_own_eval_cases(tmp_path: Path) -> None:
    """The README asks readers to replace a development case, then rerun test.py."""
    folder = tmp_path / "02-eval"
    folder.mkdir()
    for name in ("eval_core.py", "starter.py", "test.py", "eval_cases.json"):
        shutil.copy(STAGE / "02-eval" / name, folder / name)
    path = folder / "eval_cases.json"
    dataset = json.loads(path.read_text(encoding="utf-8"))
    dataset["dataset_version"] = "my-version"
    for number, case in enumerate(dataset["cases"]):
        if case["split"] == "dev":
            case.update(
                id=f"dev_mine_{number}",
                input="My own question",
                grader={"type": "llm_judge", "value": "The answer is right."},
            )
    path.write_text(json.dumps(dataset, ensure_ascii=False), encoding="utf-8")

    def run_tests() -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "test.py"],
            cwd=folder,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=30,
            check=False,
        )

    result = run_tests()
    assert result.returncode == 0, result.stdout + result.stderr
    assert "15/15 passed" in result.stdout

    # The README also says that the last line of an error tells what to fix.
    del dataset["cases"][0]["source"]
    path.write_text(json.dumps(dataset, ensure_ascii=False), encoding="utf-8")
    result = run_tests()
    assert result.returncode != 0
    assert "each case must contain" in result.stderr.strip().splitlines()[-1]


def test_safe_execution_is_offline_fail_closed_and_idempotent() -> None:
    folder = STAGE / SAFE_FOLDER
    starter_path = folder / "starter.py"
    test_path = folder / "test.py"
    starter = starter_path.read_text(encoding="utf-8")
    tests = test_path.read_text(encoding="utf-8")
    ast.parse(starter, filename=str(starter_path))
    ast.parse(tests, filename=str(test_path))

    forbidden_imports = ("openai", "anthropic", "requests", "httpx", "urllib")
    imported = {
        node.names[0].name.split(".", 1)[0]
        for node in ast.walk(ast.parse(starter))
        if isinstance(node, (ast.Import, ast.ImportFrom)) and node.names
    }
    assert imported.isdisjoint(forbidden_imports)
    for marker in (
        "waiting_for_approval",
        "idempotency_key",
        "tempfile.mkstemp",
        "os.fsync",
        "status and approval decision do not agree",
        "duplicate idempotency key",
    ):
        assert marker in starter
    for marker in (
        "test_start_pauses_without_a_side_effect",
        "test_rejection_cancels_without_a_side_effect",
        "test_approval_executes_exactly_once",
        "test_resume_after_ledger_write_does_not_repeat_the_side_effect",
        "test_corrupt_or_mismatched_state_fails_closed",
    ):
        assert marker in tests

    result = subprocess.run(
        [sys.executable, "test.py"],
        cwd=folder,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "8/8 passed" in result.stdout


def test_prompt_cache_demo_exceeds_the_documented_minimum_and_checks_usage() -> None:
    folder = STAGE / "04-sdk-advanced"
    starter = (folder / "starter_anthropic.py").read_text(encoding="utf-8")
    tests = (folder / "test_anthropic.py").read_text(encoding="utf-8")
    assert "CACHE_MINIMUM_TOKENS = 4096" in starter
    assert "CACHE_DEMO_REPEAT = 1200" in starter
    assert "build_cache_demo_prompt(" in starter
    assert "cache_creation_input_tokens" in starter
    assert "cache_read_input_tokens" in starter
    assert "test_cache_demo_is_deliberately_long" in tests
    assert "split()" in tests and "> 6000" in tests


def test_streams_reject_whitespace_and_observability_sanitizes_errors() -> None:
    sdk = STAGE / "04-sdk-advanced"
    for name, marker in (
        ("starter.py", "saw_non_whitespace"),
        ("starter_anthropic.py", "saw_non_whitespace"),
        ("test.py", "test_stream_rejects_whitespace_only_chunks"),
        ("test_anthropic.py", "test_stream_anthropic_rejects_whitespace_only_chunks"),
    ):
        assert marker in (sdk / name).read_text(encoding="utf-8")

    observability = STAGE / "03-observability"
    starter = (observability / "starter.py").read_text(encoding="utf-8")
    tests = (observability / "test.py").read_text(encoding="utf-8")
    assert "type(exc).__name__" in starter
    assert "str(exc)" not in starter and "str(e)" not in starter
    assert "sk-ant-secret-marker" in tests


def test_deploy_has_bounded_input_and_a_non_root_container() -> None:
    folder = STAGE / "05-deploy"
    for name in ("starter.py", "starter_anthropic.py"):
        source = (folder / name).read_text(encoding="utf-8")
        assert "Field(min_length=1, max_length=4000)" in source
        assert "Field(default=300, ge=1, le=1000)" in source
        assert 'uvicorn.run(app, host="127.0.0.1", port=8000)' in source
        health_body = source.split("def health():", 1)[1].split("@app.post", 1)[0]
        assert (
            "messages.create" not in health_body
            and "chat.completions" not in health_body
        )
        assert "req.message" not in source.split("def chat", 1)[1].split("try:", 1)[0]
        assert "logger.exception" not in source
        assert "type(e).__name__" in source
    dockerfile = (folder / "Dockerfile").read_text(encoding="utf-8")
    assert "USER appuser" in dockerfile
    assert "useradd" in dockerfile

    test_a = (folder / "test.py").read_text(encoding="utf-8")
    test_b = (folder / "test_anthropic.py").read_text(encoding="utf-8")
    for marker in (
        "test_chat_rejects_blank_message",
        "test_chat_rejects_oversized_message",
        "test_chat_rejects_excessive_max_tokens",
    ):
        assert marker in test_a and marker in test_b
    assert "test_chat_500_does_not_log_secret" in test_a
    assert "test_chat_500_does_not_log_secret" in test_b
    assert "sk-ant-secret-marker" in test_a and "sk-ant-secret-marker" in test_b
    assert "test_chat_anthropic_503_on_connection_error" in test_b


def test_readmes_are_power_shell_first_progressive_and_fact_aligned() -> None:
    for folder_name in FOLDERS:
        folder = STAGE / folder_name
        texts = [(folder / name).read_text(encoding="utf-8") for name in README_NAMES]
        urls = tuple(re.findall(r"https?://[^)\s]+", texts[0]))
        for name, text in zip(README_NAMES, texts):
            first_detail = text.index('<details markdown="1">')
            install = text.index(
                r".\.venv\Scripts\python.exe -m pip install -r requirements.txt"
            )
            offline = text.index(r".\.venv\Scripts\python.exe test.py")
            resource_heading = RESOURCE_HEADINGS[name]
            resource_index = text.index(resource_heading)
            resource_section = text[resource_index:]
            rated_resources = tuple(
                re.finditer(r"(?m)^- (?:⭐){3,5} ", resource_section)
            )
            footer_index = text.index(RESOURCE_FOOTERS[name], resource_index)
            verified_date_index = text.index("<small>", resource_index)
            assert install < offline < first_detail, (
                f"{folder_name}/{name}: quick start is hidden"
            )
            assert "uv venv --python 3.11 --seed .venv" in text
            assert r".\.venv\Scripts\python.exe test_anthropic.py" in text
            # Troubleshooting, the paid path, macOS/Linux commands and one more per topic.
            expected_details = 5 if folder_name == "05-deploy" else 4
            assert text.count('<details markdown="1">') == expected_details
            assert '<details markdown="1" open>' not in text
            assert "🎯" in text and "📚" in text
            assert text.count(resource_heading) == 1
            assert _detail_depth_at(text, resource_index) == 0
            assert _detail_depth_at(text, footer_index) == 0
            assert _detail_depth_at(text, verified_date_index) == 0
            assert _detail_depth_at(text, len(text)) == 0
            assert "<summary>📚" not in text
            assert len(rated_resources) == RESOURCE_COUNTS[folder_name]
            assert all(
                _detail_depth_at(text, resource_index + match.start()) == 0
                for match in rated_resources
            ), f"{folder_name}/{name}: at least one required resource is hidden"
            assert OLLAMA_MODEL in text and ANTHROPIC_MODEL in text
            assert "$1 / 1M" in text and "$5 / 1M" in text
            expected_date = (
                "2026-09-13 UTC" if folder_name == "02-eval" else "2026-08-28 UTC"
            )
            assert "$1" in text and expected_date in text
            assert text.count(HELLO_AGENTS_URL) == 1, (
                f"{folder_name}/{name}: missing or duplicated chapter-style deep-learning route"
            )
            assert tuple(re.findall(r"https?://[^)\s]+", text)) == urls
            assert not FLOATING_HAIKU.search(text)
            assert not any(phrase in text for phrase in FORBIDDEN_TEXT), (
                f"{folder_name}/{name} has stale claim"
            )
        assert all(
            text.count(OLLAMA_MODEL) == texts[0].count(OLLAMA_MODEL)
            for text in texts[1:]
        )
        assert all(
            text.count(ANTHROPIC_MODEL) == texts[0].count(ANTHROPIC_MODEL)
            for text in texts[1:]
        )

        english_body = texts[1].split("</div>", 1)[1]
        assert not re.search(r"[\u3400-\u9fff]", english_body), (
            f"{folder_name}: English body contains CJK text"
        )
        assert "../../../stages/07-multi-agent-production.en.md" in texts[1]
        assert "../../../stages/07-multi-agent-production.zh-Hans.md" in texts[2]

    deploy_texts = [
        (STAGE / "05-deploy" / name).read_text(encoding="utf-8")
        for name in README_NAMES
    ]
    for text in deploy_texts:
        assert "127.0.0.1:8000:8000" in text
        assert "--read-only" in text and "--tmpfs /tmp" in text
        assert "完整 sandbox" not in text and "complete sandbox" not in text

    dockerfile = (STAGE / "05-deploy" / "Dockerfile").read_text(encoding="utf-8")
    assert 'CMD ["uvicorn", "starter:app"' in dockerfile
    assert 'CMD ["sh", "-c"' not in dockerfile and "APP_MODULE" not in dockerfile


def test_safe_execution_readmes_keep_the_core_path_and_resources_visible() -> None:
    folder = STAGE / SAFE_FOLDER
    paths = tuple(folder / name for name in README_NAMES)
    texts = tuple(path.read_text(encoding="utf-8") for path in paths)
    expected_urls = (
        "https://openai.github.io/openai-agents-python/human_in_the_loop/",
        "https://docs.langchain.com/oss/python/langgraph/interrupts",
        "https://docs.langchain.com/oss/python/langgraph/persistence",
        "https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents",
    )
    required_terms = (
        "Human Approval",
        "Checkpoint",
        "Resume",
        "Recovery",
        "Idempotency",
    )
    for name, text in zip(README_NAMES, texts):
        resource_index = text.index(RESOURCE_HEADINGS[name])
        first_detail = text.index('<details markdown="1">')
        assert text.startswith('<div align="right">')
        # The trip assistant is the main exercise now. This folder says so in its title and its first lines.
        optional = {"README.md": "選做練習", "README.en.md": "optional exercise", "README.zh-Hans.md": "选做练习"}[name]
        assert text.split("\n## ", 1)[0].lower().count(optional) == 2
        assert "uv run --python 3.11 python test.py" in text[:first_detail]
        assert all(f"**{term}" in text for term in required_terms)
        assert tuple(re.findall(r"https?://[^)\s]+", text)) == expected_urls
        assert len(re.findall(r"(?m)^- ⭐⭐⭐⭐⭐ ", text[resource_index:])) == 4
        assert _detail_depth_at(text, resource_index) == 0
        assert _detail_depth_at(text, text.index("<small>", resource_index)) == 0
        assert text.count('<details markdown="1">') == 2
        assert '<details markdown="1" open>' not in text
        assert "2026-08-31 UTC" in text
        assert OLLAMA_MODEL not in text and ANTHROPIC_MODEL not in text
        assert "requirements.txt" not in text
    assert "../../../stages/07-multi-agent-production.en.md" in texts[1]
    assert "../../../stages/07-multi-agent-production.zh-Hans.md" in texts[2]
    # Both the first lines and the last step lead back to the chapter.
    for name, text in zip(README_NAMES, texts):
        chapter = f"](../../../stages/07-multi-agent-production{name.removeprefix('README')})"
        assert chapter in text.split("\n## ", 1)[0] and chapter in text.rsplit("</details>", 1)[1]
    english_body = texts[1].split("</div>", 1)[1]
    assert not re.search(r"[\u3400-\u9fff]", english_body)


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__]))
