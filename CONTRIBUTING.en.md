# Contributing

> [繁體中文](./CONTRIBUTING.md) | [简体中文](./CONTRIBUTING.zh-Hans.md) | **English**


Thanks for considering a contribution. **This is a curated learning roadmap, not an exhaustive catalog. Quality > quantity.**

This repo is **designed for community-driven improvement** — one person can't keep pace with the AI agent ecosystem alone. The maintainer's quarterly review isn't enough; more eyes are needed.

After the shared foundation (Stages 0–3), the catalog is split into **three tracks**: **Track A** (Use a personal agent, `branches/for-everyday-users`), **Track B** (Use a coding agent, `tracks/cli/` and `stages/05`), and **Track C** (Build your own agent, `stages/03`, `04`, `06` and `07`). When contributing, please say which track you're changing — each one has a different audience.

## 🚪 First-time contribution: 5 easy starting points

Not sure where to start? Pick one you can finish in 30 minutes:

1. **🐛 Report a stale entry**: run `python scripts/check-repository-freshness.py full`, then put evidence of archival, disabling, relocation, or license mismatch in an issue
2. **🔗 Fix one broken link**: hit a 404 in a chapter? Just PR the fix
3. **✍️ Add an install tip**: if you've run a project from a resource table, note where people may get stuck in its limits column
4. **🌏 Fix a locale mirror**: compare Traditional Chinese, Simplified Chinese, and English, then fix mismatched meaning, links, or awkward wording
5. **💬 Add a personal note to an entry**: stuck on `Exercise 3`? Add a "Note: xxx" line

None of these require reading the full style guide first. Their small, checkable scope makes them good first contributions.

> 🧪 **Running the walkthrough / build script / CI workflow for the first time?** See [`.github/TESTING-STATUS.md`](.github/TESTING-STATUS.md) — an **honest disclosure** of what the maintainer has actually executed vs only syntax-checked vs not tested at all. Being the first to hit a bug and open an issue + PR is the highest-value contribution.

## What we accept

### High-value PRs
- **Adding a project** to a chapter, with a reason it belongs there
- **Completing or correcting trilingual content**: finalize Traditional Chinese first, then make English and Simplified Chinese say the same thing
- **Flagging stale / unmaintained projects** (open an issue first)
- **Improving curation notes** on existing projects (clearer "what it teaches" explanations)
- **Reorganizing** within a chapter if the current ordering doesn't match learning progression

### Lower priority (still welcome)
- Typo fixes
- Link fixes (verify with `curl -I` first)
- Polishing chapter introductions

### Not accepted
- Bulk additions of repos without curation reasoning
- Self-promotion without educational value
- Projects with no documentation
- Projects without clear license

## How to add a project

Chapter pages list their resources in a table. Add one row and fill in the columns already there: category, project/document, rating, best use and limits.

Tools in the [MCP / Skills catalog](resources/mcp-skills-catalog.en.md) use this format:

```markdown
### [Project Name](url)

| Field | Value |
|---|---|
| Language | Python / TS / etc. |
| License | MIT / Apache 2 / ... |
| Recommendation | ⭐⭐⭐⭐ |

**What it teaches**: 1-sentence summary of the core learning.

**Best for**: who should study this and why.

**Notes**: 1-3 sentence personal evaluation. What's strong, what's weak, what to skip.

**Run it**:
\`\`\`bash
# minimal install / first-run command
\`\`\`
```

## Curation criteria

A project worth listing must have:

1. **Active maintenance**: commits within last 6 months OR explicit "stable, no longer maintained" notice
2. **Documented hello-world**: a reader should be able to run something within 30 minutes
3. **Clear license**: MIT, Apache 2, BSD, or comparable. Avoid no-license repos.
4. **Trustworthy maintainer**: well-known org, company, or individual with track record
5. **Enough people using it**: a third-party GitHub repo needs at least 1,000 stars when reviewed. Official docs, standards, model cards and irreplaceable original sources are exempt. Reaching 1,000 doesn’t guarantee a listing; what it teaches still decides.

**Official AI tools from major vendors**: Official tools and documentation from established major vendors are exempt only from the 30-minute onboarding threshold above.
Examples include official sources from OpenAI, Anthropic, Google, Meta, and xAI. This does not cover third-party wrappers or community repositories.

Teaching purpose, current official sources, status, and access limits still need verification. If not tested hands-on, label them as official news / untested reference, not a verified hands-on recommendation.
All other curation, licensing, safety, trilingual, and testing requirements still apply.

The automated check merges duplicate links to the same repo, then checks whether it moved, was archived or disabled, and which SPDX license GitHub reports. No push in six months is only a prompt to look again: a stable project with teaching value may stay when its status is clear. If the GitHub API cannot answer, the result says “unverified”; it never pretends everything is healthy.

## Trilingual style

- **Traditional Chinese (zh-TW) is canonical**; English (`*.en.md`) and Simplified Chinese (`*.zh-Hans.md`) are formal mirrors.
- A change to public learning material that already has three locales must update all three in the same PR. If you write only one language, open an issue with the evidence and proposed wording so a maintainer can arrange the complete sync.
- Concepts, URLs, numbers, ratings, safety limits, and completion criteria must match across all three locales.
- **Natural translation**, not word-for-word. Technical terms can stay in English where natural ("使用 LangGraph 建 multi-agent 系統").
- **Full style rules: see [`resources/style-guide.md`](resources/style-guide.md)** (zh) or [`resources/style-guide.en.md`](resources/style-guide.en.md) (en) — banned words, entry schema, license conventions, writing style, recommendation star definitions all live there. Read before PR.

## Process

1. Open an issue first for new projects or bigger restructuring
2. PR with focused scope (one chapter at a time)
3. Wait for review (typically 7 days)
4. The reviewer may ask, "Why does this project belong in this chapter?"

## Anti-patterns to avoid

- ❌ "leverage", "delve", "comprehensive", "robust" (LLM-tells)
- ❌ Hype framing ("revolutionary", "game-changing")
- ❌ Listing a project just because it's popular
- ❌ Long quotes from the project's own marketing copy

## Becoming a stage / branch maintainer

Beyond one-shot PRs, **long-term maintainers** are welcome for a chapter or a role
page: check the content now and then, triage its issues and review its PRs.

Self-nomination process:

1. Open an issue with the chapter code in the title, such as `[maintainer] C4 — your-handle`. For a role page, use `[maintainer] for-X branch — your-handle`
2. State your time commitment (suggested: at least one quarter = 3 months)
3. Briefly describe your background in this area

Chapter codes and current maintainers are in [`CONTRIBUTORS.md`](CONTRIBUTORS.md).

## License

By contributing, you agree your work is licensed under MIT.
