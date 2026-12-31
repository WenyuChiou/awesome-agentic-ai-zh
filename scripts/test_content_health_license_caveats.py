"""Keep manually verified license boundaries visible in all three locales."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALES = ("", ".en", ".zh-Hans")


def text(stem, locale):
    return (ROOT / f"{stem}{locale}.md").read_text(encoding="utf-8")


def entry(content, repository):
    heading = f"### [{repository}]"
    start = content.index(heading)
    end = content.find("\n### ", start + len(heading))
    return content[start:end if end >= 0 else None]


def row(content, repository):
    return next(line for line in content.splitlines() if f'github.com/{repository}"' in line)


def test_three_locale_license_boundaries():
    for locale in LOCALES:
        weaviate = row(text("stages/06-memory-rag", locale), "weaviate/weaviate")
        assert "BSD-3-Clause" in weaviate and "wl/" in weaviate
        assert any(term in weaviate for term in ("enterprise", "企業", "企业"))
        stage7 = text("stages/07-multi-agent-production", locale)
        assert "ELv2" in row(stage7, "Arize-ai/phoenix")
        assert "ee/" in row(stage7, "langfuse/langfuse")
        example = text("examples/stage-7/03-observability/README", locale)
        phoenix = next(line for line in example.splitlines() if "github.com/Arize-ai/phoenix" in line)
        assert "ELv2" in phoenix
        assert not any(term in phoenix for term in ("open-source", "開源", "开源"))
        cli = text("tracks/cli/A3-cli-production", locale)
        phoenix_cli = next(line for line in cli.splitlines() if "github.com/Arize-ai/phoenix" in line and "<tr>" in line)
        assert not any(term in phoenix_cli for term in ("open source", "開放原始碼", "开放源代码"))
        assert any(term in phoenix_cli for term in ("locally", "本機", "本机"))
        for stem, repository in (("stages/02-prompt-engineering", "NirDiamant/Prompt_Engineering"), ("resources/advanced-rag", "NirDiamant/RAG_Techniques")):
            content = row(text(stem, locale), repository)
            assert any(term in content for term in ("non-commercial", "非商業", "非商业"))
            assert any(term in content for term in ("written permission", "書面許可", "书面许可"))
        catalog = text("resources/mcp-skills-catalog", locale)
        skills = entry(catalog, "anthropics/skills")
        assert all(term in skills for term in ("Apache-2.0", "LICENSE.txt", "docx", "pdf", "pptx", "xlsx"))
        assert "2026-12-16 UTC" in skills
        assert not any(term in skills for term in ("source-available", "No license file", "無 license 檔", "无 license 文件"))
        sentry = entry(catalog, "getsentry/toolkit")
        assert "FSL-1.1-Apache-2.0" in sentry and "Competing Use" in sentry


def test_evidence_has_specific_sources_without_overriding_metadata():
    evidence = json.loads((ROOT / "scripts/license-review-evidence.json").read_text())
    expected = {
        "ai-boost/awesome-harness-engineering", "ankitects/anki", "anthropics/courses", "anthropics/skills",
        "arize-ai/phoenix", "berriai/litellm", "cloudflare/sandbox-sdk",
        "datawhalechina/hello-agents", "datawhalechina/how-agentic", "excalidraw/excalidraw-mcp", "f/prompts.chat",
        "getsentry/toolkit", "heymrun/heym", "humanlayer/12-factor-agents", "kaixindelele/chatpaper", "langfuse/langfuse",
        "langgenius/dify", "moonshotai/kimi-k2", "n8n-io/n8n", "nirdiamant/prompt_engineering",
        "nirdiamant/rag_techniques", "onyx-dot-app/onyx", "ryaker/outlook-mcp",
        "tencentcloud/tencentdb-agent-memory", "weaviate/weaviate",
    }
    repositories = [item["repository"] for item in evidence]
    assert len(repositories) == len(set(repositories))
    assert set(repositories) == expected
    for item in evidence:
        assert re.fullmatch(r"20\d{2}-\d{2}-\d{2}", item["reviewed_on"])
        assert item["source_url"].startswith("https://github.com/")
        # Shape validation only; the upstream documents were reviewed separately.
        assert re.fullmatch(r"[0-9a-f]{40}", item["source_blob_sha"])
        assert "metadata remains unchanged" in item["scope"]


def test_a_license_named_on_a_page_is_what_github_reports_or_was_read_upstream():
    """GitHub answers NOASSERTION for some repositories, so someone has to read their license.

    A failure means: read the license upstream, correct the page, then record the file you read
    in license-review-evidence.json. If the word is not about a license, reword the row.
    """
    snapshot = json.loads((ROOT / "scripts/repository-freshness-snapshot.json").read_text(encoding="utf-8"))
    evidence = json.loads((ROOT / "scripts/license-review-evidence.json").read_text(encoding="utf-8"))
    reported = {name: str(item["license"]) for name, item in snapshot["repositories"].items()}
    reviewed = {item["repository"] for item in evidence}
    license_name = re.compile(r"(?<![\w-])(?:MIT|Apache|BSD|[AL]?GPL|MPL|CC0|CC[ -]BY|ISC)(?![A-Za-z])")
    checked, unsupported = 0, set()
    for folder in ("", "branches", "resources", "stages", "tracks"):
        pages = (ROOT / folder).rglob("*.md") if folder else ROOT.glob("*.md")
        for page in pages:
            content = page.read_text(encoding="utf-8")
            # One table row, or one catalog entry with its License line.
            blocks = re.findall(r"<tr\b(?:(?!<tr\b).)*?</tr>", content, re.S)
            blocks += re.findall(r"^### \[[^\n]*(?:\n(?!#)[^\n]*)*?\n\| License \|[^\n]*", content, re.M)
            for block in blocks:
                names = re.findall(r"github\.com/([\w.-]+/[\w.-]+)", block.lower())
                claims = license_name.findall(re.sub(r"<[^>]+>", " ", block.rsplit("| License |", 1)[-1]))
                if not names or not claims or names[0] not in reported:
                    continue
                checked += 1
                family = reported[names[0]].replace("-", " ")
                if names[0] not in reviewed and not any(family.startswith(c.replace("-", " ")) for c in claims):
                    unsupported.add(f"{page.relative_to(ROOT)}: {names[0]}")
    assert checked > 300
    assert not unsupported, "\n".join(sorted(unsupported))


if __name__ == "__main__":
    test_three_locale_license_boundaries()
    test_evidence_has_specific_sources_without_overriding_metadata()
    test_a_license_named_on_a_page_is_what_github_reports_or_was_read_upstream()
    print("Three-locale license boundary checks passed.")
