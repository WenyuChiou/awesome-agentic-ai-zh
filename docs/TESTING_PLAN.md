# Testing Plan — T3+ Verification Log

> Updated 2026-12-22 for the three-track curriculum. The opening table is the historical T3+ baseline; later
> sections record the current chapter-by-chapter modernization layers separately.
> The old branch `t3-stage-4-6-7-unverified` was merged into `main` and deleted,
> but a newer layer is not called shipped until its own branch reaches `main`.

## Current automated inventory

On 2026-12-30, the repository contained 94 `scripts/test_*.py` modules and
`python -m pytest scripts --collect-only -q` collected 2,875 tests. This is a dated
inventory, not a permanent badge. The required PR gate and a fresh collection run are
the source of truth after any later change; historical exercise counts below must not
be quoted as the current whole-repository total.

## Audited first-use terminology

The first-use layer covers 50 manually checked term/page pairs in nine chapter
families, with 150 locale cases. It does not detect every all-capital token or
claim every abbreviation in the site has been audited. Each first encounter
shows its verified full name and a short learner meaning. Existing heading
anchors, code, source links, product names, original images and resource facts
remain stable. For example, LoRA is Low-Rank Adaptation: small trainable matrices
adapt a frozen model. RL remains the broader reward-based learning method;
RLHF specifically uses human feedback or preferences.

`scripts/test_first_use_acronyms.py` renders the finite enrolled inputs with the
existing pinned Markdown dependency and a test-only standard-library HTML parser.
It rejects later definitions and names found only in code, comments, closed
content, hidden elements, attributes or image alt text. An unchanged short heading
may use its immediately adjacent visible definition. The model-lifecycle training
fixtures reuse this same helper. Separate image-position cases require visible
legends before the manually inspected training diagrams. Original-image hashes
keep the reviewed training and banner artwork stable but do not prove semantics.
Human review still checks the meanings and the actual displayed image labels.

The README navigation header is a narrow exception for CLI and MCP: it starts
with the banner and project title, without detached terminology paragraphs.
`scripts/test_main_readme_content.py` protects that clean header and its visible
locale-correct routes to B1 and the glossary, including mutation cases that
put either definition back before or after the banner. CLI in B1 and MCP
in the glossary remain enrolled in the unchanged first-use checks above. The
other README terms and all teaching-page/image checks keep their prior rules.

The existing reader-UX character counter is unchanged. Stage 1 limits are refreshed
only from 8197 / 12475 / 8222 to 8569 / 13193 / 8599 (zh-TW / en / zh-Hans),
and glossary limits from 14161 / 24446 / 14471 to 14380 / 24657 / 14690.
These six caps equal the final measured proxy lengths, with no spare allowance.
The separate English README source-length ceiling moves from 14000 to its exact
measured 14277 characters; its base source used 13979, so the net addition is 298.
Only newly added names/meanings were compressed before that refresh. Chinese
README source ceilings remain 14000. Every other page cap and the existing
disclosure/resource/heading ratchets stay unchanged.
This is a bounded contract refresh for the newly required visible definitions,
not a claim that the old size metric is unchanged or a measure of reading quality.
Releases publish Traditional Chinese, Simplified Chinese, and English notes without
generating or attaching PDFs. The PDF checks below apply only to standalone manual exports.

## Standalone PDF export layout checks (outside releases)

`scripts/build-pdf.sh` marks generated tables with eight or more header columns for
A4 landscape pages. Curriculum text, URLs, natural column widths, and the existing
8.5pt table font remain unchanged. `scripts/test_release_manifest.py` checks the
classification and fail-closed geometry rules. `release_manifest.py validate-pdfs`
uses `pdftotext -bbox-layout` to check text bounds on every physical page in all
three editions, including landscape pages. This detects off-page text, not cell
overlap, image cropping, or readable typography. Inspect representative rendered
wide tables, covers, and ordinary pages before publishing rebuilt assets.

## Visible required-reading and resource contract

Important reading, featured projects, and complete rated learning-resource tables are part of the
learner's path, so a closed `<details>` block cannot be their only landing place. The global
`forbidden_closed_summary_terms` list blocks disclosure summaries such as “Required reading” or
“Learning resources” in every enrolled locale. Each page also configures
`visible_section_minimums` in `scripts/reader-ux-pages.yml` with `min_links` and `min_ratings` for
the relevant visible section. The checker renders the visible Markdown, then counts real text links
and visible rating text. It accepts inline, reference-style, autolink, and HTML `<a href>` entries,
but ignores closed disclosures, code examples, image-only links, image alt text, link destinations,
fragment-only navigation, hidden HTML, and attributes that only look like entries. Long setup notes,
alternatives, cost, and troubleshooting may remain collapsed. A dedicated very large catalog is the
one deliberate exception: its category choices and safety boundaries remain visible while hundreds
of individual entries may open by category on demand.

The closed-summary gate applies to all 35 enrolled pages. Exact section minimums protect the
shared foundation, the stops on Tracks A, B and C, the part shared by B and C, the electives
and the role paths. This keeps the rule measurable: removing or re-hiding one rated row now fails
before review instead of relying on memory.
Install its pinned local dependencies with
`pip install --require-hashes -r scripts/requirements-reader-ux.txt`.

## Public entry-route contract

`scripts/test_site_route_coherence.py` treats the README and docs landing page as part of the
curriculum, not decoration. The trilingual README must start with the shared foundation (Stages 0–3),
link every chapter on Tracks A, B and C, mark what B and C share, and show one visible line with the
total time for each track. The test blocks the old stage-count shorthand, fixed frontier year
windows, approximate code-line claims, and the old blank-file rewrite exercise.

Each landing page must show the same stops in the same order as the README. The README banner uses
three self-contained animated SVGs and three matching static PNGs on one `1672×1012` canvas; existing
image budgets are not raised. The reproducibility contract records four routes:

- Shared foundation: Stage 0 → 1 → 2 → 3
- Track A: A1 → A2 → A3 → A4
- Track B: B1 → B2 → B3 → B4 → shared by B and C → B5
- Track C: C1 → C2 → C3 → shared by B and C → C4

The banner forbids mutable duration, price, version, year, and stars metrics. The separate social
preview cards (`scripts/build-social-card.cjs`) may show study time, because they appear only as link
previews. `scripts/test_social_card.py` keeps their weeks, hours, and readers equal to the README, and
the rendered-site audit requires a share picture on every page. Human review still checks text
rendering, alignment, and arrow／icon overlap.

`scripts/test_banner_svg.py` locks the original embedded artwork hashes, shared route topology,
18-second timeline, safe SVG surface, exact regeneration, matching PNG pixels,
and localized static links. Overlay coordinates follow each localized illustration. The site/PDF
support tests cover PNG substitution, eager loading, and localized controls. Browser acceptance
checks 320 / 375 / 768 / 1440 px, light/dark mode, reduced motion, no JavaScript, stop/play,
instant navigation, and frames from all three tracks and loop boundaries. GitHub README playback is
verified separately from its raw SVG/file preview; unsupported animation remains a complete map.

Icon motion reuses crops of the pinned artwork. Tests restrict SVG `use` references to that single
image, verify crop bounds and shared motion windows, keep every crop clear of the circle outlines,
and keep the end of the loop still. Browser checks inspect crop edges and text clearance, compare
resting frames, and confirm reduced motion disables both the icon motion and its backing.

`scripts/test_main_readme_content.py` protects the README's progressive reading path. What an AI
Agent is, the three-way choice, the study time, and every title with its one-line summary stay
visible. Chapter tables, role choices, and the ten rated resources open from the row under their
title. The resource table must keep three real
row groups (`3／3／4`), and the three locales must keep the same links, order, ratings, and meaning.
One size limit covers the whole file. A stricter one covers what readers see before opening anything,
so the entrance cannot slowly become crowded again. Every track and stop uses the picture it has on
the roadmap. These checks protect the shape; final human review still confirms that simple wording
has not removed an important idea.

Long pages on the site show one line per section. `scripts/test_rendered_site.py` checks what
`fold_sections` opens, leaves closed, and leaves alone. `scripts/test_sections_dom.py` runs the
shipped script in Chrome: a link opens the right section, the button opens and closes all of them,
and a page a reader comes back to keeps the sections they opened.

## Historical T3+ baseline (on `main`)

| Batch | What | How verified | Bugs fixed |
|---|---|---|---|
| Phase 3 — Stage 1 + 3 folder renames (6 folders) | `starter.py` (Ollama) / `starter_anthropic.py` / both test suites | `python test.py` + `python test_anthropic.py` per folder | 0 |
| Phase A — `stages/03-tool-use-and-hello-agent.md` inline `<details>` (練習 2-6) | 5 simplified inline blocks + zh-Hans drift | `wc -l` parity, `grep` no residual Trad chars | 0 |
| Phase B — `examples/stage-5/tool-calling-tutor/` skill | SKILL.md + 3 trilingual references + executable offline contracts + trilingual READMEs | frontmatter, install-safe references, relative links, five routes, safety wording, PowerShell-first install, and offline checker are regression-tested | 0 (live model quality is intentionally not claimed) |
| Phase C — cross-references | stages/03 + stages/05 + CLAUDE.md links | `grep -c` confirms 10 references across 7 files | 0 |
| **Stage 4 (5 ex)** | LangGraph + CrewAI + LangGraph workflow + Smolagents + Pydantic AI | 8/8 test suites verified green; ex2 CrewAI install-blocked on Python 3.14 (tiktoken/regex wheels) — code shipped unmodified | 3 (i18n key mismatch in ex3 + Smolagents docstring `Args:` requirement in ex4 + Pydantic AI version fallback in ex5 test) |
| **Stage 6 (5 ex)** | embeddings + ChromaDB + chunking + full RAG + long-term memory | 10/10 test suites verified green | 2 (ChromaDB `kb` collection name too short for Chroma 1.0+; `EphemeralClient` state leak across test fixtures) |
| **Stage 7 (5 ex)** | multi-agent debate + eval + observability + streaming/caching + FastAPI deploy | 10/10 test suites verified green | 1 (operator precedence: `and` binds tighter than `or` in fake_agent dispatcher) |

**Historical result for this table only:** 28/30 test files ran green, with one
CrewAI-on-Python-3.14 install caveat and one then-pending live skill auto-load check.
This number predates the current required gate and is not the current repository test total.

**Total bugs fixed**: 6 — all in commit [`50c3bf8`](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commit/50c3bf8).

## ✅ Stage 2 prompt-eval example (2026-08-27)

`examples/stage-2/01-prompt-eval-loop/` now gives beginners one small, repeatable loop: run the same six support messages, add three examples to the prompt, rerun, and compare the two scores.

- `python starter.py` and `python starter_anthropic.py` both run a deterministic fixture without a model or API key. The visible `3/6 → 6/6` result explains the mechanics; it is **not** a model benchmark or a promise that few-shot examples always improve a result.
- `python test.py`: **4/4 passed** for prompt construction, strict label scoring, all six cases, and the Ollama/OpenAI-compatible response shape.
- `python test_anthropic.py`: **2/2 passed** for Anthropic text-block handling and request construction.
- Live Ollama and Anthropic quality are optional learner checks. CI does not depend on a nondeterministic model score or spend API money.

## 🟢 Pedagogy v1 also shipped (2026-05-13)

Recognized late in the session: every `starter.py` is a **complete solution**, not a TODO skeleton. A learner who clones and runs `python test.py` passes without writing any code.

v1 fix (doc-only, no code rename):

- `docs/HOW_TO_USE.md` — run it, change one thing, test again (about 110 lines; `.en.md` and `.zh-Hans.md` mirrors added 2026-12-22)
- 22 exercise READMEs — 🎓 callout once taught a rename-and-rewrite shortcut and linked to HOW_TO_USE; the 2026-08-30 reader-UX layer replaced that shortcut with run → change one thing → retest
- Main README × 3 langs — surface the meta-instruction at the top-level

Shipped in commits [`d598e37`](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commit/d598e37) + [`2cf99fe`](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commit/2cf99fe).

## ⚠ Known caveats still on `main`

1. **CrewAI exercise (Stage 4 ex2)** not tested on Python 3.14 — tiktoken + regex don't have wheels yet. Code shipped unchanged; users on Python 3.11/3.12/3.13 should be fine. Document at top of `examples/stage-4/02-multi-agent-roles/README.md` if needed for future learners.

2. ~~**tool-calling-tutor skill only had structural validation**~~ — **RESOLVED 2026-08-28**. The 05B layer fixes the copy command, makes every bundled reference resolve through `${CLAUDE_SKILL_DIR}`, replaces the invalid promptfoo-config claim with `python evals/check_evals.py`, and executes five offline behavior contracts. The regression also checks three-locale frontmatter, reference paths, relative links, safety boundaries, unsupported benchmark removal, and PowerShell-first installation. It does not call a live model or claim a model-quality score; direct `/tool-calling-tutor` invocation remains the honest manual product check.

3. ~~**Walkthrough Python never executed**~~ — **RESOLVED 2026-08-10**. All 9 python blocks (304 lines) of `walkthroughs/build-first-agent-in-7-steps.md` were extracted to the filenames the doc names and executed in a clean venv on Python 3.14, with `Anthropic` and `requests` mocked (no API key, no spend): Stage 1-6 (6 blocks) plus the Stage 7 provider, observability wrapper, and FastAPI service. **Four** real defects were found and fixed in all three locales, plus two zh-Hans blocks that did not even parse (`
` expanded into real newlines, so Stage 1 and `reflect` raised `unterminated f-string literal` — a Simplified-Chinese reader's very first script crashed): Stage 6's vector memory stored nothing at all (empty-DB early return meant `store_paper` was never reached, compounded by a hardcoded `"..."` id that `collection.add()` silently ignores); `compare_with_memory`'s `comparison` was dropped because `State` never declared it; and `import step2_paper_summary` issued a billed API call at module level, which every later stage inherited. Post-fix, measured: memory count goes 1→2→3, `comparison` survives in state, and the four imported modules make 0 API calls; and Stage 6 now stores each paper's own summary rather than three byte-identical `[Reviewer verdict: PASS]` strings — the `compare` node read `messages[-1]`, which is `reflect`'s verdict, not the summary. Completed 2026-08-10: the observability import was corrected to the package-level `observe`, and the FastAPI endpoint was checked for HTTP 200 and missing-field HTTP 422 behavior. **Still open**: end-to-end output quality against a live API key is untested — every run so far has mocked the model.

The 2026-08-31 coherence layer adds `scripts/test_walkthrough_coherence.py`. It locks the three locale pages to the same current official sources and freshness marker; removes deprecated LangGraph `create_react_agent`, insecure arXiv HTTP／no-timeout fetches, global Promptfoo installation, and version-history prose from the learner path; and requires the visible 20-case Eval seed, current Langfuse LangChain callback／base URL／flush contract, Human Approval／Checkpoint／Resume／Idempotency／Recovery contract, non-root read-only local container, locale-correct Safe Execution link, Stage 8 smallest-interface table, and `needs_review` safety exit. The regression executes the pure current-agent wrapper with a fake graph to prove Memory summary／comparison survive, callback and recursion budgets reach the graph, disallowed sources fail closed, and graph-budget exhaustion returns a typed safe exit. Structural and fake-boundary tests still do not claim live model quality, hosted trace delivery, provider token／cost reporting, prompt-injection resistance, or production isolation.

4. ~~**Complete-solution pedagogy gap**~~ — **RESOLVED 2026-08-30**. `docs/HOW_TO_USE.md` and 39 trilingual Stage 1–4 exercise READMEs now teach one small loop: run the provided starter, change exactly one thing, rerun the existing tests, then fix or undo that one change if it fails. The maintained examples stay directly runnable; learners are not asked to rename files or rebuild the whole solution before they can start.

5. ~~**Trilingual mirror of 🎓 callout incomplete**~~ — **RESOLVED 2026-08-02**. The 🎓 callout and the 📚 deeper-material block are now in the `.en.md` + `.zh-Hans.md` mirrors of **21 of the 22** exercise READMEs (202 blockquote lines). The 22nd, `examples/stage-1/04-cross-provider`, is **not a callout gap** — it is the only example folder with **no mirror files at all**, so it needs a full trilingual translation first, not a callout port. A blocking CI gate (`scripts/check-mirror-parity.py`) now stops this class of gap reappearing.

   The softer `scripts/check-mirror-sync.py` reminder also treats `/` and `\` as the same repository path. `scripts/test_mirror_sync.py` feeds it both POSIX and Windows path spellings, so a synchronized trio cannot be reported as missing only because the contributor ran the gate on Windows. The Mirror Sync workflow watches both the detector and its regression file, then runs the dependency-free test before detecting a PR gap.

6. ~~**Pilot exercise drift**~~ — **RESOLVED 2026-08-02**. `examples/stage-3/03-react-from-scratch/README.en.md` + `.zh-Hans.md` were missing the entire free local Path A (Ollama) and ran the Ollama script under the Anthropic heading; both now match the dual-path canonical.

## 🔵 Tracks A and B — current coverage

### Track A — four stops on one page

`branches/for-everyday-users*` is the whole of Track A. One dinner invitation runs through A1 (hand over
a task), A2 (connections and permissions), A3 (make a Skill), and A4 (build a workflow). Every exercise
uses fictional text and works on a phone. `scripts/test_role_paths.py` checks the four anchors, the
prompts, the settings table for six assistants, and the rule that the real-calendar step stays optional
and read-only.

### Track B — one dinner page, five checkpoints

| Stop | File | Exercise |
|---|---|---|
| B1 | `tracks/cli/A1-cli-intro.md` | Let the assistant ask questions, save `plan.txt`, make a draft page, count the replies by hand, and note what is missing. |
| B2 | `tracks/cli/A2-cli-workflow.md` | Save rules, change one thing at a time with a copy to go back to, and turn the checks into a Skill. |
| B3 | `stages/05-claude-code-ecosystem.md` | Import ten made-up replies, let a read-only connector read a sheet, spot a planted instruction, and choose between rules, Skill and tools. |
| B4 | `tracks/cli/code-and-test.md` | Write the steps into `flow.md`, run three reply files, ask a second helper, and stop before sending. |
| Shared by B and C | `stages/harness-and-loop.md` | Set a boundary, add `check.py` as an automatic check, and loop with a limit. |
| Shared by B and C | `stages/review-and-trim.md` | Ask a second assistant to find mistakes, and shorten the rules. |
| B5 | `tracks/cli/A3-cli-production.md` | Turn six tricky cases into tests, loop until they pass, and let a friend use the page. |

`scripts/test_dinner.py` runs the check program from each language's kit against right and wrong notices, and
compares the copyable text in the lessons with the kit. `scripts/build-dinner.py --check` compares the pages and
the three ZIP files with `examples/dinner/src/`.
Three pages are optional: the expense tracker (`examples/ledger/`), the shopping list with Git and Python
(`tracks/cli/shopping-list-lab.md`), and GitHub (`tracks/cli/github-lab.md`). `scripts/test_ledger.py` and
`scripts/test_shopping_list.py` check their kits. Run `python scripts/smoke-ledger.py` with Playwright and
Chromium to exercise the ledger pages at five widths.
B1 lists several coding agents. Readers only need one.

**What is not tested:** no check runs a real coding agent, pushes to GitHub, or opens a PR. Whether each
agent follows the prompts still needs a person to try it.

**Core reference**: [`resources/cli-agents-guide.md`](../resources/cli-agents-guide.md) — CLI identity,
provider, sign-in, and safety reference; the full comparison is collapsed by default.

### C1 and C3 (files `03` and `04`) — Agent Loop to Workflow Graph bridge covered

C1 is the first **Agent Loop** chapter. Its three localized titles, opening definition, and visible core terms use the exact sequence `model → tool call → execute → tool result → model`. Three required readings, all six exercise outcomes and first actions, and the complete 21-row rated resource map remain visible. Thirteen closed disclosures hold setup, budget, long code, provider-specific detail, troubleshooting, and optional depth.

C3 is titled “Arrange the workflow” and teaches **Workflow Graphs** before **Agent Frameworks**; it is not renamed to Graph Engineering. A five-row visible bridge separates Agent Loop, Agent Framework, Workflow Graph, Loop Engineering, and Production orchestration. The contract treats a framework as a toolbox, a Workflow Graph as the node／edge／branch／state map built with those tools, and Production orchestration as the C4 work that makes the route observable, recoverable, and safe to operate. Graph Engineering remains an emerging alternate label rather than a cross-vendor standard. The contract also rejects the old implication that an Agent framework requires multiple Agents. Four required-reading steps with five official links, five exercise entries, and the complete 18-row rated project map remain visible; six disclosures hold setup and secondary detail.

`scripts/test_stage04_content.py` locks the three localized H1s, the exact visible loop sequence in both stages, the five-row bridge, old and new framework-heading anchors, Agent-framework boundary, required-reading URLs, 21／18 resource counts and ratings, mdBook summary labels, and the localized Stage 3／4 return labels in the directly affected example READMEs. `scripts/test_agent_engineering_route.py` locks the C1 → C3 → C4 terminology route. `scripts/test_site_route_coherence.py` additionally locks the same localized titles in README, index, PROGRESS, the examples overview and the example folders, and scans non-historical Markdown for legacy full-title strings. `scripts/check-reader-ux.py` requires exactly `13／6` closed disclosures, zero default-open disclosures, the visible resource minimums, and the localized section order. These title changes do not alter executable behavior, filenames, or legacy anchors.

### B3 (file `05`) and the part shared by B and C

B3 adds three optional exercises about connecting a tool, then a clearly marked “look it up when you need it” section
with the eight references (5.1–5.8). All 36 rated learning resources stay visible. Expandable sections hold
syntax, optional depth, and troubleshooting. The Hook example moved to `stages/harness-and-loop*`, where it is
optional and follows a Git check that works with any agent.

| Area | Current evidence |
|---|---|
| B3 exercises | Read A.csv and B.csv in `demo/inbox` and check that `demo/private.txt` is denied. Review five questions before connecting. Choose an extension by task. |
| 5.1–5.8 references | `CLAUDE.md`, MCP, Skills, Plugins, Subagents, Worktree, Agent loop, and Agent SDK, with current official links |
| 5.3 Skills | [`examples/stage-5/tool-calling-tutor/`](../examples/stage-5/tool-calling-tutor/); the example keeps its own 05B hardening layer |
| Commit check (shared page) | A two-line Git `pre-commit` file runs the tests; the reader breaks the program on purpose to see the commit refused |
| Optional Hook (shared page) | A Claude Code logger, run offline against a synthetic event, that records only time and tool name |
| Loop limit (shared page) | The loop stops after three tries and hands back to the reader |

`scripts/test_stage05_content.py` runs the Hook example from the shared page against a synthetic event, locks the three locale code blocks together, and compiles the current Python Agent SDK `AssistantMessage.content`／`TextBlock` example. It also requires the full reading and project sections to remain outside `<details>`, locks the three distinct `1672×941` `coding-agent-parts` diagrams, their visible position before 5.1, locale-correct references, and a linked first mention of the official `modelcontextprotocol/servers` repository. The diagrams show when each part helps: before work, while working, to split work, to share it. They do not turn Worktree into a complete sandbox, Plugin into a runtime step, or Plugin packaging into a connection with Worktree. These checks do not call a live model or claim live output quality. `scripts/test_lesson_diagrams.py` checks every picture made by `scripts/build-lesson-diagrams.cjs`: the same layout data in three languages, the right size, and a page that uses it.

The 05B layer validates the `tool-calling-tutor` frontmatter, installed and repository-relative links, translations, eval contract, model／SDK wording, and offline behavior. It stays separate from 05A so the reader rewrite and executable-example migration can be reviewed and rolled back independently.

### C2 (file `06`) — reader path and executable hardening covered in separate layers

Stage 6 (`stages/06-memory-rag.md`) now keeps seven core terms, four required readings, five cumulative exercise outcomes, the first copyable PowerShell action, one RAG + Memory mini-project, the 18-row rated resource table, and the Stage 7 check visible. Time, setup, advanced RAG patterns, memory taxonomy, chunking, reflection, and evaluation depth stay closed by default.

`scripts/test_stage06_content.py` locks the three locales to the same freshness marker, concepts, five exercise headings, 109 legacy heading aliases, four visible required-reading URLs, 18 visible resource URLs and ratings, five accessible rowgroups (`4／5／4／3／2`), distinct `1672×941` localized images, current project owners/statuses, the honest temporary-storage boundary in Exercise 5, and the absence of stale or mixed-language text. `scripts/check-reader-ux.py` excludes empty compatibility anchors because they render no reader-visible text, measures the first-view path at `7,482／11,546／7,530` non-whitespace characters, permits only 50 characters of growth per locale, and blocks any attempt to hide the four readings or 18 rated resources in a disclosure.

`scripts/test_stage06_rag_pipeline.py` separately locks the detailed closed-disclosure diagram: three distinct high-resolution locale images, exact locale references, two-lane wording, optional-step language, vector-database-independent retrieval, 2-step／Agentic／Hybrid RAG distinctions, current Qdrant／Weaviate URLs, and Microsoft GraphRAG's maintenance-mode caveat. The diagram's arrow geometry and localized glyphs still require visual inspection; the prompt log records the corrected retrieve landing point and the Simplified-Chinese cleanup.

`scripts/test_stage06_examples.py` locks the five example folders after their separate hardening layer: model-backed folders preserve Ollama／Anthropic paths, Chroma collections are isolated, `overlap >= chunk_size` is rejected, long-term memory uses disk persistence, and the teaching tests run offline against behavior rather than live model quality. A cross-process check proves saved memory survives a fresh Python process. Live end-to-end answer quality remains unverified and must not be inferred from these offline checks.

### C4 (file `07`) — reader path and executable hardening covered in separate stacked layers

The synchronized Stage 7 title is **Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable** (with localized equivalents). It is the learning map's umbrella for production responsibilities, not a claim that every vendor uses one formal standard name. Nineteen terms remain visible in one grouped table and follow the teaching order: Agent Harness, Agent Loop, Workflow Graph, Orchestration, Multi-Agent, Handoff, Evaluation／Eval, Outcome, Trajectory, Grader, Evaluation Harness, Trace, Observability, Guardrail, Human Approval, Checkpoint, Resume, Recovery, and Idempotency.

Stage 7 (`stages/07-multi-agent-production.md`) keeps the single-Agent／Multi-Agent decision, 19 bold core terms in a visible `6／7／6` grouped table, six required readings, a visible Harness／Loop／Graph／Eval relationship diagram, the eight-part Harness checklist, separate Harness, Loop, Graph, Eval, Observability, and Approval／Recovery sections, the OpenRouter／Pi／OpenCode／Orca／QM role split, four core exercises in Eval → Observability → Approval／Recovery → Deploy order, two visible advanced-option entrances, the research-assistant-with-receipt mini-project, benchmark-reading discipline, the 21-row rated resource map, and self-check visible. It uses one three-source research-helper story throughout, distinguishes a program loop, an Agent Loop, and Loop Engineering, and says that Eval can affect the Loop, Graph, and Harness without becoming only one Graph node or making `Harness + Eval` equal a Loop. Seven closed disclosures hold setup, further reading, recovery／cost details, Graph／Multi-Agent depth, full exercise steps, and benchmark links. Required reading, the project, rated resources, core terms, and completion checks stay visible.

`scripts/test_stage07_content.py` locks the three locales to the same 19 production terms in one accessible `6／7／6` table, including Grader before Evaluation Harness and no duplicated bold bullet glossary; it also locks the full Eval Case fields, Outcome → Eval Case → Eval Suite → Reviewed Eval Set → Golden／Reference label order, three Loop scopes, the four Harness／Loop／Graph／Eval responsibilities, six visible required-reading URLs, 21 resource URLs, four accessible resource rowgroups (`4／6／6／5`), 21 editorial ratings, seven closed disclosures, six real example directories, the four ordered core commands, two optional entrances without mainline commands, the matching Docker entry sentence, quiet `2026-09-13 UTC` verification date, current canonical project owners, and the absence of frozen SOTA scores, stale redirects, GitHub star counts, old “project teaching term” labels, or empty-quote artifacts. It verifies six distinct `1672×941` localized PNGs across the relationship and Eval Case triplets; the built-in generator does not expose a selectable model ID, so the provenance record does not claim an exact engine. English diagrams and prose must not contain untranslated CJK.

`scripts/test_agent_engineering_route.py` locks C1 as the Agent Loop entry, C3 as the Workflow Graph／Agent Framework entry, and C4 as the Agent Production Engineering chapter that integrates Harness, Loop, Graph, and Eval. It also locks the glossary boundary: Loop Engineering can happen in one long run or across sessions, Graph means an execution／workflow graph rather than GraphRAG, and the responsibility names are not misrepresented as one formal cross-vendor standard. The glossary must keep the course order separate from the overlapping responsibilities and must not fall back to either the old Harness-only or Loop／Graph-only Stage 7 label.

`scripts/check-reader-ux.py` ratchets each locale's visible mainline with a narrow measured ceiling, requires at least six visible required-reading links plus 21 visible resource links and ratings, and locks all 19 core-term definitions before Core Exercise 1. `scripts/check-image-locale.py` ensures the English and Simplified Chinese pages use their own bright image variants. The localized relationship diagrams show Harness as the work environment, Loop as the repeat-and-check rhythm, Graph as the branching route, and Eval using a Grader to check Outcome and Trajectory across the system without implying a product-generation sequence. The localized Eval Case diagrams show input as one field inside a complete case rather than the whole Golden／Reference Set.

The example-hardening layer keeps six folders separate and uses `scripts/test_stage07_examples.py`. It locks 18 trilingual READMEs, each model-backed folder's rated `hello-agents` route to chapter-length material, five current-major requirements files, `qwen3.5:4b`, the pinned `claude-haiku-4-5-20251001` ID, PowerShell-first isolated setup, closed disclosures, ordered URL／price parity, and the absence of old fixed cost／latency／cache claims. The sixth folder is a no-model safe-execution exercise with checkpoint, approval, ledger reconciliation, recovery, and fail-closed tests. The shared examples guide and three setup guides separately keep `qwen2.5:3b`／`llama3.2:3b` for Stage 3–6 function-calling exercises and `qwen3.5:4b` for Stage 7 production mechanics, so “Stage 3+” cannot silently choose two defaults or preserve `$0/run` wording outside the example folders.

All 11 directly executable offline entrypoints pass in a clean `python:3.11-slim` container with the resolved current packages. Their behavior tests cover empty and whitespace-only output rejection, exact Debate／Eval Judge contracts, sanitized exception categories that do not retain a secret-bearing raw message, provider usage recording, a cache demo deliberately above Haiku 4.5's 4,096-token minimum, checkpoint／ledger disagreement, late rejection after a recorded side effect, FastAPI input bounds, secret-marker log regressions, and 200／422／429／502／503 behavior. Debate role separation is an example shape, not evidence that more agents reduce bias or improve correctness. The deploy image also builds from scratch, runs as UID `10001` (`appuser`), and returns `{"status":"ok"}` while mounted read-only with a temporary `/tmp` and a loopback-only host port. These checks do not call a live model, prove output quality, or turn the container into a sandbox.

### Stage 7.5 — progressive reading map covered; no example layer

Stage 7.5 now assumes the Stage 7 foundations instead of teaching them again. Its visible path keeps a Stage 7 return, four bold advanced concepts in one `2／2` grouped core-term table, four short boundary explanations, a five-pattern evidence selector, a directly copyable minimum decision record, a visible Model–Harness Fit keep／simplify／remove decision, five priority readings, the complete 24-entry rated resource table, and a short completion check. Four closed disclosures hold the Bitter Lesson／human division, Dynamic Workflows details, failure cases, and benchmark discipline.

`scripts/test_stage075_content.py` locks the three locales to four featured concepts in one visible core-term table with two true `rowspan="2"` groups, the same localized headers and legacy heading anchors, and five optional patterns in the same order. It requires the first decision map to appear only after all nine terms are explained, preserves the visible evidence-based Model–Harness Fit table, 25 visible resource URL/rating pairs, five resource rowgroups (`6／5／5／5／4`), one matching freshness marker, four closed disclosures, and the legacy Dynamic Workflows anchors. A nesting-depth regression requires the resource heading, table, every URL, and document end to remain outside `<details>`. It also rejects the old Replit/Voyager years, fixed context/code-size/throughput claims, empty-quote artifacts, untranslated English fragments, and current-status drift for AutoGen, Microsoft Agent Framework, Sandbox Agents, and Dynamic Workflows.

Six distinct locale PNGs cover the four parallel advanced choices and the keep／simplify／remove Model–Harness Fit decision. The test requires six distinct hashes, `1672×941` dimensions, and exact locale references; `scripts/check-image-locale.py` provides the whole-repository mirror check. `scripts/check-reader-ux.py` ratchets the progressive mainline, keeps all four concepts defined before the decision record, and counts the visible resource table instead of hiding it from the reading budget. Stage 7.5 is a reading-map, so there is deliberately no runnable example-hardening layer.

### Stage 8 — interface choice and safety map covered

Stage 8 keeps eight bold core terms, the four parallel interface choices, four safety checks,
two immediately copyable first actions, all four exercise titles and outcomes, five featured entries,
the complete 22-entry rated resource table, and a short self-check visible. Nine closed disclosures
hold current Computer Use contracts, OSWorld benchmark discipline, Browser Use signals, Sandbox
terminology, Track A／B depth, security cases, and future interfaces. The four choice
cards are alternatives chosen by task need; the test rejects wording that turns them into a ladder.

`scripts/test_stage08_content.py` locks the three locales to the same eight terms, nine closed
disclosures, 22 visible resource URL/rating pairs, scoped content-check dates, the Cortex typed-MCP
description and gRPC schema-only limitation, five accessible rowgroups (`5／6／4／5／2`), one matching
freshness marker, all legacy H2／H3 anchors, safe `example.com` exercises, current tool and license
facts, and identical official-source order. It rejects the old Computer Use preview contract,
unsupported model rankings, volatile GitHub stars, fixed line/startup claims, blanket Gemini
availability, OmniParser Apache claims, unsafe credential tasks, and empty-quote artifacts. The test
also executes the copyable policy example: only explicit low-impact actions over HTTPS to the exact
allowlisted host pass; mixed-case high-impact actions ask, while unknown actions, userinfo, non-HTTPS
schemes, and look-alike hosts fail closed. Resource checks distinguish Cloudflare Sandbox SDK 1.0
from the Durable Object scheduling policy, which is still in Beta.
A nesting-depth regression requires the resource heading, check date, table, every URL, and document end
to remain outside `<details>`.

Six locale-specific PNGs cover interface selection and the four safety checks. The test requires
readable dimensions, six distinct hashes, and exact locale references; `scripts/check-image-locale.py`
provides the whole-repository mirror check. `scripts/check-reader-ux.py` locks the progressive mainline,
including the visible resource table, at `8,931／12,471／9,016` non-whitespace characters with only a
50-character allowance per locale,
and requires all eight core terms before Exercise 1. The freshness gate separately enforces
the 90-day fact pack for Computer Use, Browser Use, sandboxes, availability, benchmarks, and security.

### Role paths — progressive entry, current identities, and safe first tasks

All five enrolled role paths keep the next safe action visible before optional detail. The researcher
path starts with a public-paper citation check. The developer path starts with a one-sentence README
edit, then a copyable `read-only plan → small change → diff → test → human approval → rollback` exercise
that explicitly withholds push, merge, and deploy authority. The teacher path starts with a 15-minute
shadow experiment, the knowledge-worker path with a fictional meeting-to-action table, and the
everyday-user page is Track A itself. The other four pages end with a short table that points to
Track A, B or C.

The current structural contract is:

| Path | Core terms | Closed disclosures | Rated resources | Accessible rowgroups |
|---|---:|---:|---:|---|
| Researcher | 8 | 4 | 15 | `3／4／5／2／1` |
| Developer | 8 | 3 | 14 | `5／6／2／1` |
| Teacher | 8 | 5 | 12 | `3／3／3／3` |
| Knowledge worker | 9 | 3 | 15 | `4／4／2／3／2` |
| Everyday user (Track A) | 4 | 6 | 17 | `4／8／4／1` |

`scripts/test_role_paths.py` compares the five role paths and three locales structurally rather than by keyword count.
It locks each resource row's identity, surface, status, license or service type, safety limitation,
URL, and rating; the five rowgroup shapes and disclosure counts in the table above; freshness
markers; copy-block steps; and semantic legacy-anchor landings. A mutation
test proves that a row cannot borrow a surface or safety fact from the row above it. It also
rejects volatile GitHub stars, maintainer self-promotion, fixed line-count safety rules, current use
of archived `open_deep_research`, any mention of Roo Code on the developer page, and the old NotebookLM name without Gemini Notebook.
Developer checks keep core identity separate from multi-valued surface: Grok Build, Cline, and Continue
remain coding-agent products even when they expose IDE, CLI, cloud, SDK, or CI surfaces; OpenRouter
remains a router and Ollama remains a local model runtime.

The everyday-user contract keeps the 17-row rated resource table with `4／8／4／1` accessible rowgroups and
the four stops A1–A4. Terminal tools moved to B1 and the setup guide. It rejects volatile stars and
setup times, unsupported product rankings, stale prompt links, high-risk medical／legal／financial
starter workflows, and blanket local-privacy claims. Ollama cloud models and LM Studio cloud
features must remain distinct from local execution in the setup guide; write actions keep an
Approval Gate and human confirmation.

This gate covers the researcher, developer, teacher, knowledge-worker, and everyday-user pages
enrolled in `scripts/reader-ux-pages.yml`, across all three locales. Package and repository
identifiers keep their published names. Cookbook, glossary, README, and other site-wide surfaces
have separate contracts and release layers; passing the role-path gate does not claim those surfaces
are already migrated.

### Public resource entry and MCP／Skills catalog

`scripts/test_public_entry_resources.py` covers `RESOURCES`, the resource index, and the MCP／Skills
catalog in all three locales. It keeps the task choices, core definitions, safe starts, and curated
resources visible; requires all 16 highlight links and ratings to remain outside closed disclosures,
and verifies the accessible `4／3／4／4／1` rowgroups;
requires current Notion, Google Workspace, GitHub, Atlassian, Linear, Slack, Canva, MCP Registry,
reference-server, and Anthropic Skills entry points; and rejects the replaced Linear and Slack
community defaults. A per-locale fact matrix locks Developer Preview, dedicated product servers,
OAuth 2.0／2.1, least-privilege tokens, Streamable HTTP, read-only options, signed-in-user permissions,
and human approval instead of checking URLs and ratings alone. The resource index mirrors canonical,
official-source, unknown-value, rating, and next-step rules across all three locales. Gemini Notebook
is the display name unless NotebookLM is part of an exact package, URL, or historical identifier.

The catalog contract requires 17 visible category landings, 17 closed disclosures, zero default-open
disclosures, and matching entry URL／editorial-rating order across all locales. It rejects volatile
GitHub stars, advertised catalog totals, popularity rankings, fixed integration or context counts,
stale last-commit claims, free-plan promises, and permanent model job assignments. Targeted semantic
assertions keep least privilege, source-version checks, bounded delegation, financial disclaimers, and
human review of freshness warnings in every locale. `scripts/check-catalog-counts.py` may report the
machine count but blocks reader-facing totals and per-category count labels. Its repository-wide
scan also rejects `NN+` and approximate project／resource／integration totals, exact use-case category
counts, and stale Stage 7／8 route claims in current READMEs, site cards, outreach copy, and repository
contracts. Outreach additionally rejects cached stars, stargazers, forks, clone counts, views, visitors,
and other traffic snapshots through the same shared gate functions used by the file-level regression;
changelog history, implementation plans, and test fixtures remain evidence rather than current advertising.

Repository health is a separate fact layer. `Required / pr-gate` checks changed lines on PRs, while
`content-health.yml` performs a scheduled full scan of every unique GitHub repository. It records canonical owner,
redirect, archive／disabled status, license metadata, release and push signals. Hard contradictions can
block; missing release metadata or older activity remains a human-review warning and never deletes an
entry automatically. The ordinary URL checker continues to cover non-GitHub documentation and hosted
service links.

### Setup guide — choose one door and finish one result

`resources/setup-guide*` keeps the five parallel entry choices, seven bold core terms, five rated
required starting points, Steps 1–3 and two optional headings, first actions, safety rules, completion check, and locale-correct
next routes visible. Seven closed disclosures hold time and prerequisites, the full product catalog,
Provider alternatives, platform-specific installation fallbacks, troubleshooting, `CLAUDE.md`, and the
complete Skill example. The three HTML tables use accessible rowgroups `4／4／5／7`, `2／1／1／1`, and
`7／1`; required reading remains visible even though the complete catalogs are secondary.

`scripts/test_setup_guide_content.py` locks the exact freshness marker, external URL order, native Claude
Code installers, Python 3.12／`uv`, `claude-sonnet-5-6`, copyable secret setup, real rowgroups, editorial
ratings, and README routing. It rejects the old Node 18／npm-first path, fixed setup times, frozen prices,
promotional credits, stale desktop availability, volatile GitHub stars, and empty-quote artifacts.
Reader UX, strict anchors, mirror／locale checks, freshness, and the trilingual site build run beside it.

### Resource hub index — task-first navigation covered

`resources/README*` opens with five tasks. Trying an assistant in A1 comes first.
Python and GitHub have their own entry points. Five definitions lead into the visible
directory. Readers can return to Stage 0, A1, Stage 3 or their language’s course map.

`scripts/test_resource_index_content.py` checks both tables, five accessible rowgroups
(`4／4／3／4／1`), localized files and links, the tool comparison and two closed disclosures.
The reader UX gate checks term placement, groups, navigation and visible length.

### Course map — learn first, certificate second

`resources/courses*` puts nine choices before five credential terms and 13 rated
courses. Keep the meeting notes, expected result and links to A2 and Stages 3／4／7
visible. The two disclosures hold certificate caveats and maintainer rules. Four
rowgroups (`3／6／2／2`) each have one category heading. Keep one primary URL per row
and the Datawhale companion outside the table.

`scripts/test_courses_content.py` locks the 13 URL／rating pairs, external URL order, exact freshness
marker, closed disclosure count, copyable task, locale-correct stage links, and current facts such
as the Hugging Face 80% Unit 1 threshold, Microsoft／Datawhale no-certificate status, DeepLearning.AI
Pro boundary, Claude quiz badge, and Alibaba identity
condition. It rejects the former tier labels, Skilljar entrance, Edureka／Huawei rows, frozen prices,
volatile stars, empty-quote artifacts, and generic verification-date filler. The freshness config
separately enrolls course availability, cost, certificate, assessment, and repository status on a
90-day review cycle. The temporary W&B removal preserves the access qualification without
claiming permanent discontinuation; inactive URLs are absent from the chooser, table, and fact pack.

### Glossary — visible definitions and stable facts

`scripts/test_glossary_content.py` keeps all 71 term headings and their shortest definitions visible,
including the legacy Subagent deep-link target. It locks a 12-term quick map, the five-way distinction
among Provider API／Router／Model Runtime／Coding Agent or Harness／Agent Framework, exactly two closed
maintainer disclosures, and the accessible terminology rowgroups `2／17／9／5／4`. The three locales
must use the same external URLs and freshness marker.

The glossary rejects fixed token conversions, frozen frontier-model rosters, stale A2A organization
counts, a fixed Claude Hook event count, and a replacement ladder that says Context Engineering
supersedes Prompt Engineering. Volatile prices, model context, availability, and protocol status route
to a freshness-gated chapter or first-party source instead of being copied into a timeless definition.
`scripts/check-reader-ux.py`, strict anchors, mirror checks, locale-link checks, and the freshness gate
run beside the dedicated content test.

### Whole-site learner-route coherence

`scripts/test_site_route_coherence.py` treats text navigation as the source of truth before diagrams
are redrawn. All tracks start from Stages 0–3. Track A follows `A1 → A2 → A3 → A4`. Track B follows
`B1 → B2 → B3 → B4 → shared by B and C → B5`. Track C follows `C1 → C2 → C3 → shared by B and C → C4`.
The test requires B4 and C3 to hand off to the shared page, and the shared page to send readers on to
B5 or C4. Operating web pages (Stage 8) and advanced design (Stage 7.5) stay optional and are not
Capstone entry requirements. The test also rejects retired station names and stale ROADMAP gap claims
in any locale.

## v2 path (deferred)

The project-wide learner workflow is: run the provided starter first, change exactly one small thing, rerun the existing test command(s), and undo or fix that one change if the tests fail. Learner-facing exercise READMEs must not instruct renaming files or rewriting the whole solution. Keep the current runnable starter and test files as the maintained examples.

## Historical: what was on the unverified branch

Before verification, Stage 4 + 6 + 7 commits sat on branch `t3-stage-4-6-7-unverified` (rationale: framework deps not pip-installed at write time, API drift risk). After actual verification on 2026-05-13:

```
50c3bf8 fix(examples): 6 bugs found while verifying Stage 4/6/7 tests
9f60759 Stage 7 練習 5 (FastAPI deploy)
1a8ba16 Stage 7 練習 4 (streaming + caching)
128ca7a Stage 7 練習 3 (observability)
8119de0 Stage 7 練習 2 (eval)
5ff3ce3 Stage 7 練習 1 (multi-agent debate)
8150881 Stage 6 練習 5 (long-term memory)
7633874 Stage 6 練習 4 (full RAG pipeline)
7a8af9b Stage 6 練習 3 (chunking comparison)
b83a5e5 Stage 6 練習 2 (vector DB)
7d2c1b7 Stage 6 練習 1 (embeddings)
ab6d358 Stage 4 練習 5 (Pydantic AI)
6316d83 Stage 4 練習 4 (Smolagents CodeAct)
ea9c14a Stage 4 練習 3 (LangGraph branching)
dbe7c91 Stage 4 練習 2 (CrewAI multi-agent)
8051861 Stage 4 練習 1 (LangGraph + CrewAI)
```

All merged into `main` via [`cdb0ae3`](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commit/cdb0ae3). Branch deleted from origin after merge.


### Haiku 5.5 current guidance (2026-10-08)

`scripts/test_haiku55_content.py` locks the trilingual current-model row, October 7
release versus October 8 verification, fixed ID, 1M/128K limits, both prompt-length
price tiers, Sonnet cache-read correction, and unchanged full-table verification date.
It executes the Stage 1 first-call snippets with thinking-first mock content and
checks request settings, text selection, the 100,000/100,001-token pricing boundary,
and rate-only cross-model cost labels. No paid API calls or live quality claims.
`scripts/test_haiku_compatibility_notes.py` checks the nine shared examples/Stage 2/3
notices and existing runnable model defaults. Older Haiku 4.5 examples remain a
compatibility baseline; a later migration needs framework, token-budget, signed
thinking replay, append-only conversation, and refusal handling tests.

### Stage 1 — Ollama Path A response guard (issue #314, 2026-10-12)

`scripts/test_stage01_ollama_path.py` executes Exercises 1 and 2 from all three locale pages with a fake OpenAI-compatible client. It checks that each request sets `reasoning_effort="none"`, and that only `finish_reason="stop"` with nonblank content can pass before an output-token sample is recorded. Mocked `length`, empty, and whitespace-only responses must fail closed. The test makes no Ollama or paid API call and establishes no compatibility beyond the reported `gemma4:e4b` + Ollama 0.34.2 setup.

The Stage 1 visible-character ceilings in `scripts/reader-ux-pages.yml` increase by the measured open-code deltas (zh-TW/en/zh-Hans: 212/169/208). The counter is a source-level reading proxy, not a rendered-page measurement.
