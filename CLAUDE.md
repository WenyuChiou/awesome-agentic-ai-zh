# Project Memory — awesome-agentic-ai-zh

> Standing instructions for any AI agent (Claude, Codex, Gemini) working on this repo. Read this **first** before touching exercises or model recommendations.

## 📍 Repo positioning — read before adding anything

**This repo's role**: **learning roadmap + curated resources + simple illustrative cases.**

**Benchmark for "what we are NOT"**: [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents) is the canonical chapter-length depth tutorial (16 chapters, in Simplified Chinese and English). **We don't compete with it; we route to it.**

**Implications when contributing**:

| Decision | Rule |
|---|---|
| New stage-level exercise folder | OK if it adds **a roadmap node + local and cloud SDK demos + 1-line punchline**. 70-150 lines starter is the right size. |
| Expanding a starter beyond ~150 lines | **Push back**. If it's growing into chapter-length, add a 📚 callout pointing to hello-agents instead. |
| Adding a 5th `extension` to README | Diminishing return. Keep README tight (under ~200 lines); extra depth goes to the 📚 callout. |
| New resource (lib / paper / tool / framework) | Add it only when it has a clear teaching role, current documentation, a verified license or official source, and enough real adoption for the relevant section. A new third-party GitHub repository must have at least 1,000 stars at review time; official provider docs, standards, model cards, and irreplaceable canonical sources are exempt. Curation is the primary value. |
| New chapter-length tutorial inside this repo | **Push back**. If the topic deserves chapter-length, the right move is: write a 1-page summary + simple illustrative case + 📚 callout to a canonical source (hello-agents / Anthropic Cookbook / framework's own docs). |
| Trilingual mirror priority | Freeze zh-TW first, then ship matching en + zh-Hans mirrors in the same public-content PR. A partial mirror blocks shipping. |

**One-line summary**: **route → depth, not reinvent**. Every exercise folder includes a visible route back to its Stage resources or to suitable deeper material.

**Existing examples of this pattern** (verified 2026-12-30):

- C1–C4 build one weekend trip assistant (`examples/trip/C1`–`C4`), by hand first and then with a framework. The older folders (`examples/stage-3`, `4`, `6`, `7`) are optional. Every README has visible learning resources and a route back to its chapter
- Main README and both locale mirrors state the roadmap position near the purpose section
- Track B (`tracks/cli/`, `stages/05`) has no local/cloud SDK starter on purpose: its exercises use the model-free `examples/dinner/` kit with any coding agent. `examples/ledger/` and `examples/shopping-list/` are optional second projects

## Canonical Ollama models (verified against the user's `ollama list` and the official Ollama library)

| Model tag | When to use | Notes |
|---|---|---|
| **`gemma4:e4b`** | Stage 1 + 2 (plain chat, prompt engineering) | Effective 4B params; the official Ollama tag page showed a 9.5 GB download on 2026-12-16. **The `:e4b` tag matters** — NOT `gemma3n:e4b`, NOT `gemma3:4b`, NOT `gemma4:latest`. |
| **`gemma4:e2b`** | Smaller Stage 1+2 alternative | The official Ollama tag page showed a 7.2 GB download on 2026-08-30; actual memory needs vary by runtime and hardware, so do not promise it runs on every 4 GB machine. |
| **`qwen2.5:3b`** | The C1–C4 trip assistant (`examples/trip`), plus the optional tool-use exercises in `examples/stage-3`, `4`, `6` | 1.9 GB, **reliable tool-use support** (OpenAI function-calling format), default for the current function-calling exercises |
| **`qwen3-embedding:0.6b`** | C2–C4: find the right notice by meaning | About 639 MB. The cloud versions of C2–C4 use it too, because Anthropic has no embedding API. |
| **`qwen3.5:4b`** | Optional C4 exercises (`examples/stage-7`): debate / eval / observability / streaming / deploy mechanics | The official Ollama tag page showed a 4.0 GB download on 2026-12-16. These exercises do not depend on function calling; this row does not replace the tool-use default above. |
| **`llama3.2:3b`** | `qwen2.5:3b` alternative for tool use | 2.0 GB, similar capability |
| **`mistral-nemo:12b`** | Higher-quality local fallback | 7.1 GB, closer-to-cloud quality |

**Wrong tags I've used in error before** (now fixed across 13 files via `.ai/.../rename_gemma.py`):

- ❌ `gemma3:4b` — older naming, replaced 2026-05-12
- ❌ `gemma3n:e4b` — wrong family, replaced 2026-05-12
- ✅ `gemma4:e4b` — correct (per user's Ollama installation screenshot)

If unsure, ask the user to run `ollama list` and verify.

## Canonical Anthropic models

| Model | Use case | Pricing (per 1M tokens) |
|---|---|---|
| **`claude-fable-5-2`** | Highest widely released Claude tier; 1M context, 128K max output, and stronger long-running agentic work | $8 input / $40 output; $0.20 cache read; fast mode $16 input / $80 output |
| **`claude-mythos-5-2`** | Same model as Fable 5.2, with access limited to vetted cybersecurity and life-science users | $8 input / $40 output; $0.20 cache read; fast mode $16 input / $80 output |
| **`claude-haiku-5-5`** | Current small-model tier for scoped tasks; 1M context / 128K output. Stage 1 exercises 1 and 3 and the C1–C4 trip assistant use 5.5; other exercises retain Haiku 4.5 compatibility defaults pending parameter, thinking-block, and token-budget migration | Prompts ≤100K: $0.10 input / $0.50 output; >100K: $0.50 / $2.50 |
| **`claude-haiku-4-5`** | Existing exercise compatibility baseline, not the latest or cheapest Haiku | $1 input / $5 output |
| **`claude-sonnet-5-6`** | Production default for new work; review the [Sonnet 5.6 migration guide](https://platform.claude.com/docs/en/models/sonnet-5-6/migration-guide) before changing existing tool-calling examples | $2 input / $10 output; $0.10 cache read |
| **`claude-opus-5-6`** | Current Opus-class default for most workloads; use Fable 5.2 when evals still fall short. [Opus 5.6](https://platform.claude.com/docs/en/models/opus-5-6/overview) requires 30-day retention unless the organization qualifies for zero data retention | $4 input / $20 output; $0.20 cache read |

## Framing rules (do not violate)

1. **Claude is the canonical / production reference** in documentation positioning.
2. **Ollama is the practice default** because of cost — students should not be blocked by API fees during learning.
3. **Every exercise must ship BOTH versions**:
   - Local version (本機版; Ollama, primary practice runnable): keep the exercise title, result,
     and first action visible. Use `<details markdown="1" open>` only when the local version
     is the single immediate action and its rendered body is short; otherwise use
     a closed `<details markdown="1">` block for code and troubleshooting.
   - Cloud version (雲端版; Anthropic, `<details markdown="1">`, optional cloud-quality comparison)
   - Never call the two versions A and B: readers mix them up with Track A and Track B
   - Track A (`branches/for-everyday-users`) uses ready-made apps, so it needs neither version
4. **Every exercise must mention budget explicitly** — single-run cost + total stage cost.
5. **Local LLMs must appear in any model recommendation list** — never list cloud-only options.

## Exercise file conventions

- `starter.py` = Ollama / OpenAI-compatible default (local version)
- `starter_anthropic.py` = Anthropic SDK (cloud version)
- `test.py` = mock-based tests for the Ollama starter (OpenAI-compat response shape)
- `test_anthropic.py` = mock-based tests for the Anthropic starter (content-block shape)
- `requirements.txt` = both `openai` and `anthropic` pinned
- `README.md` = trilingual switcher + 怎麼跑（本機版、雲端版）+ budget per version + walkthrough + common pitfalls
- Each starter ends with `# === 自我驗證 ===` block containing 2+ `assert` statements
- Each Python file headers Windows-cp950 UTF-8 reconfigure:
  ```python
  import sys
  if hasattr(sys.stdout, "reconfigure"):
      sys.stdout.reconfigure(encoding="utf-8", errors="replace")
  ```

## Translation rules

- **zh-TW canonical** (`.md` without language suffix). zh-Hans + en mirror.
- Freeze the Traditional Chinese meaning before translation. A bounded translation agent may produce en + zh-Hans only after its file scope, URLs, numbers, headings, and safety boundaries are fixed.
- Mechanical conversion is only a first pass. Run the Hans, mirror, anchor, and locale-link gates, then do a human-readable semantic comparison.

## Codex delegation rules

- The primary agent owns scope, architecture, governance, final integration, Git, and user communication.
- Delegated executors receive bounded file ownership, acceptance commands, a return contract, and a stop condition. They must not revert concurrent work.
- A separate reviewer reads the final stable staged diff. Any later edit invalidates that review fingerprint.
- Agent boundaries do not create commit boundaries. Stage explicit paths only, run the required gates, and commit the accepted integrated result.

## Current curriculum contract (verified 2026-12-30)

| Component | Status |
|---|---|
| Public curriculum | Shared foundation (Stage 0–3), Track A (A1–A4), Track B (B1–B5), Track C (C1–C4), the two pages B and C share (`stages/harness-and-loop`, `stages/review-and-trim`), electives, four role pages, walkthrough, Capstone, Glossary, and core resource pages have Traditional Chinese, Simplified Chinese, and English routes. File names predate the station names; `stages/DESIGN.md` maps them. |
| Reader path | In the Markdown, enrolled pages keep goals, bold core terms, required reading, rated projects/resources, exercise outcomes, and completion checks outside closed `<details>`; setup, long code, alternatives, and troubleshooting may go inside. The site build then opens the first section and shows one row for each later title, with the names of its first exercises. In Stages 0–3, which every track shares, core terms and hands-on exercises start open too. The README keeps every title, its one-line summary, and the table of shared chapters outside the `readme-fold` rows. |
| Examples | Model-backed teaching folders keep a free local version (Ollama), an optional cloud version (Anthropic), budget guidance, and offline behavior tests unless the exercise is deliberately model-free. |
| Track B (`tracks/cli`, `stages/05`) | One dinner page runs through B1–B5: plan, rules, tools, workflow, then the shared chapter and the finish. B3 (`stages/05`) separates tools that read from tools that act. The comparison of five mainstream assistants and the 5.1–5.8 reference entrances moved to `resources/coding-agent-reference`; the tool-calling tutor remains the installable meta-example. Git, pull requests and CI are optional in `tracks/cli/shopping-list-lab` and `tracks/cli/github-lab`. |
| Track C (`stages/03`, `06`, `04`, `07`) | One weekend trip assistant runs through C1–C4: check the weather, look things up and remember preferences, plan first and ask before sending, then test it and survive an interruption. Each page has three exercises. English and Simplified Chinese have their own copy of the kit. Live model output quality is not claimed. |
| Track C look-up page (`resources/agent-build-reference`) | Framework and coordination choices, hosted services, the full release checklist, Eval Case fields, how to read leaderboards, and easily confused terms. The four pages link to it instead of teaching them again. |
| Automated checks | On 2026-12-31, 95 `scripts/test_*.py` modules collect 2,996 tests. Counts are a dated observation; CI and `pytest --collect-only` are the current source of truth. |
| Merge gate | `Required / pr-gate` is the stable required check. A green machine gate does not replace maintainer review. |
