> [繁體中文](./style-guide.md) | [简体中文](./style-guide.zh-Hans.md) | **English**

# `awesome-agentic-ai-zh` Style Guide

This is the **single source of truth** for the catalog: terminology, entry schema, license notation, writing style, banned words.

Read this before opening a PR. Maintainers will use this guide to review.

---

## 📋 Table of Contents

- [1. Project entry schema](#1-project-entry-schema)
- [2. Recommendation star definitions](#2-recommendation-star-definitions)
- [3. Banned words & alternatives](#3-banned-words--alternatives)
- [4. English nouns to keep](#4-english-nouns-to-keep)
- [5. License notation conventions](#5-license-notation-conventions)
- [6. Stage page template](#6-stage-page-template)
- [7. Branch page template](#7-branch-page-template)
- [8. Writing style](#8-writing-style)
- [9. Links and citations](#9-links-and-citations)

---

## 1. Project entry schema

Resources on chapter pages and role pages are rows in a table; see “Grouped resource tables” in section 6. Each project entry in the [MCP / Skills catalog](mcp-skills-catalog.en.md) uses this structure:

```markdown
### [Repo Name](https://github.com/owner/repo) ⭐⭐⭐⭐

| Field | Value |
|---|---|
| Language | Python |
| License | MIT |
| Recommendation | ⭐⭐⭐⭐ |

**What it teaches**: 1-2 sentences on what this project teaches at this stage.

**Best for**: 1 sentence on who should study this and why.

**Notes**: 1-3 sentences of personal evaluation. What's strong, what's weak, what to skip. (Optional.)

**Run it**:
\`\`\`bash
# minimal install / first-run command
\`\`\`
```

### Required fields (GitHub repo entry)
For entries that are real GitHub repos:

- `License` (SPDX ID or annotated exception, see 5)
- `Recommendation` (⭐ × N, see 2)
- `What it teaches`, `Best for`

### Required fields (non-repo entry: article / course / video / protocol / documentation)
Some entries are blogs, videos, official docs, or catalog hubs — not GitHub repos. For these:

- `Recommendation` (required)
- `What it teaches`, `Best for` (required)
- `Format` (required, e.g. `Article` / `Video` / `Course` / `Curated list` / `Specification`)

Example: an `Anthropic — Building Effective Agents` blog entry uses `Format = Article` + `Recommendation` and needs no repository License field.

### Project-wide resource-selection rule

Recommendation is a required editorial judgment for every entry.

- Use current official documentation, specifications, and model cards to verify facts.
- A newly added third-party GitHub repository must have at least **1,000 stars** when reviewed. Then prefer well-known or widely used practical repositories that give readers a hands-on path. Official provider docs, standards, model cards, and irreplaceable canonical sources are not third-party repositories and do not use this threshold.
- The 1,000-star rule is only an admission threshold, not a quality score. It never replaces checks for maintenance, license, safety, relevance, or teaching value, and pages still do not store a drifting star count.
- Every project entry must say what it teaches, who it is best for, and its status or limits.

### Optional fields
- `Language` — primary programming language (Python / TypeScript / Chinese)
- `Last update` / `Status` — flag if stale or maintenance slowed
- `Notes`, `Run it`

### Heading conventions
- Use `### [Repo](url)`, or `#### [Repo](url)` under a parent H3 category
- Suffix with stars allowed: `### [Repo](url) ⭐⭐⭐⭐⭐` or sub-label: `### [Repo](url) ⭐ Official`

---

## 2. Recommendation star definitions

<div align="center" markdown="1">

| Stars | Meaning | When to use |
|:---|:---|:---|
| ⭐⭐⭐⭐⭐ | Must-read / must-run | Skipping this will get you stuck in this stage |
| ⭐⭐⭐⭐ | Highly recommended | Strong material to deepen the topic |
| ⭐⭐⭐ | Solid example | Worth running for cross-reference |
| ⭐⭐ | Useful reference | Browse if interested |
| ⭐ | Niche / advanced / for completeness | Most readers can skip |

</div>

These are editorial ratings, not GitHub stars. Change a rating only when evidence about the resource’s purpose, quality, or maintenance changes.

**Rules:**

- A repo cited in different stages / branches **should have the same rating**, even when the link goes to a folder inside it (unless audience-specific reason, then note it explicitly)
- Don't inflate stars to "look encouraging." Honesty > politeness
- Commercial products (Grok Build, LangSmith, etc.) follow the same scale

---

## 3. Banned words & alternatives

The catalog's canonical text is **Traditional Chinese (zh-TW, Taiwan)**, so two of the three tables below are about Chinese wording and apply when you write or edit the zh-TW pages: the vocabulary swaps and the English-in-Chinese sentence patterns. Their terms stay in Chinese because the terms *are* the data. The **overclaim** table in between applies to every locale, including this English one.

> 📌 **Language tag convention (BCP 47 / W3C i18n)**: this repo uses `.zh-Hans.md` (not `.zh-CN.md`) for the Simplified Chinese mirror. `Hans` / `Hant` are [BCP 47 script subtags](https://www.w3.org/International/articles/language-tags/), decoupled from region — Simplified Chinese is also used in Singapore and Malaysia, not only mainland China, so `Hans` is more accurate than `CN`. The canonical `README.md` content is **zh-Hant-TW** (Traditional Chinese, Taiwan conventions), kept unsuffixed as GitHub's default landing page. Region distinctions can be added later as `zh-Hans-CN` / `zh-Hant-HK` etc. Thanks to [@xfq](https://github.com/xfq) (W3C i18n lead) for flagging this in [#9](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues/9).

### Simplified → Traditional vocabulary swaps

The terms are the data, so they stay in Chinese. Left column: the zh-Hans wording to avoid in canonical zh-TW pages. Right column: the zh-TW wording to use instead.

<div align="center" markdown="1">

| Avoid (zh-Hans) | Use instead (zh-TW) |
|:---|:---|
| 教程 | 教學 / 課程 / 導讀 |
| 視頻 | 影片 |
| 軟件 | 軟體 |
| 文件 (meaning *file*) | 檔案 |
| 文档 / 文件 (meaning *docs*) | 文件 / 文件 (this one stays) |
| 代碼 | 程式碼 / 原始碼 |
| 用戶 | 使用者 |
| 網絡 | 網路 |
| 接口 | 介面 |
| 默認 | 預設 |
| 函数 | 函式 |
| 算法 | 演算法 |
| 程序 (meaning *program*) | 程式 |
| 質量 (meaning *quality*) | 品質 |
| 信息 | 資訊 |
| 數據 | 資料 |
| 內存 | 記憶體 |

</div>

### Avoid overclaim phrases

<div align="center" markdown="1">

| Avoid | Use instead |
|:---|:---|
| "the best in the world" / "industry's strongest" | "comprehensive" / "well-known" / "widely-used" |
| "production-grade" (when describing teaching material) | "teaching-oriented" / "material to learn production patterns from" |
| "the only choice" / "definitive" | "a good option" / "an entry-level pick" |
| "the most urgent" / "the most important" | (just drop the modifier) |
| "authoritative reference" (unless truly the official spec) | "important reference implementation" / "official template" |
| "no problem" (re: legal/license) | "check the terms before use" / "verify the terms yourself" |

</div>

### Banned English-in-Chinese sentence patterns

Splicing an English verb or adjective into a Chinese sentence reads as untranslated draft text. Rewrite it in Chinese.

<div align="center" markdown="1">

| Avoid | Use instead |
|:---|:---|
| follow 條款 | 遵守條款 |
| ready-made 教材 | 現成可改的教材 |
| Gemini Notebook-like 工具 | 類 Gemini Notebook 的工具 / 類似 Gemini Notebook 的工具 |
| 視覺化 node-based | 視覺化節點式 |
| Anthropic host 的 server | Anthropic 維護的 server |
| coding 流程 | 開發流程 / 程式開發流程 |

</div>

---

## 4. English nouns to keep

Technical writing has terms that **read more naturally in English** than translated:

- `LLM`, `API`, `SDK`, `MCP`
- `agent`, `tool use`, `function calling`, `prompt`, `prompt caching`
- `framework`, `library`, `repo`, `commit`, `PR`, `branch`
- `RAG`, `embedding`, `vector DB`, `retrieval`, `chunk`, `token`
- `streaming`, `async`, `batch`, `webhook`
- `marketplace`, `plugin`, `skill`, `hook`
- `production` (when meaning "production environment") — but the catalog deliberately avoids it in many places (see Chinese 3)
- `hello-world`, `hands-on exercise` — keep (zh-TW canonical uses `動手練習`; en mirror translates as `hands-on exercise(s)`)

**Test**: Would a technical reader pause at the translated form? If yes, keep English.

---

## 5. License notation conventions

### Direct SPDX
- `MIT`
- `Apache-2.0`
- `BSD-3-Clause`
- `GPL-3.0`
- `LGPL-3.0`

### Annotated exceptions

<div align="center" markdown="1">

| Situation | Notation |
|:---|:---|
| No SPDX upstream | `NOASSERTION (no SPDX upstream; check LICENSE before use)` |
| AGPL (copyleft) | `AGPL-3.0` + Notes: `AGPL-3.0 license (copyleft) — derivative products that ship modifications must follow the terms.` |
| Custom non-commercial | `NOASSERTION (custom non-commercial)` + Notes: `License is a custom non-commercial term — read the original terms before use.` |
| Multiple per-plugin | `NOASSERTION (each plugin has its own license; check per plugin)` |
| Creative Commons | `CC-BY-4.0`, `CC-BY-NC-SA-4.0`, etc. |

</div>

**Rule**: **Never** read a license as legal advice. Don't say "fine for personal use." Say "read the original terms before use."

---

## 6. Stage page template

**What might readers not know to ask? (Unknown Unknowns)**

In each chapter, pick one assumption a beginner could miss. Use the example at hand. “Does deleting the chat erase a saved memory?” Try looking in memory settings. If the entry is still there, you can remove it there. Keep the question, check and next step visible beside the relevant action in all three languages. Offer options with “you can” or “try”. State costs, required permissions and safety limits directly.

> The same template applies to two locations:
>
> - `stages/` — shared foundation (`00`–`02`, `tools-and-skills`), B3 (`05`), Track C (`03`, `04`, `06`, `07`), the two pages shared by B and C (`harness-and-loop`, `review-and-trim`) and the optional chapters (`07.5`, `08`)
> - `tracks/cli/` — B1, B2, B4 and B5 follow the same template. B4 uses `code-and-test.md`. The other files keep their old `A1`–`A3` prefixes. Use the page titles for chapter numbers.

Every stage (except Stage 0) should have:

```markdown
# Stage N — Topic

> **English** | [繁體中文](./0N-slug.md)

[1-2 sentence description of the stage's core question]

## 📌 Learning goals
- bullet 1
- bullet 2

## 🧩 Core terms to know first

### **Correct term (add Chinese when useful)**
Give one plain-language definition. Then give an everyday analogy that does not distort the concept, and say which later exercise will use it.

## 🚪 Entry requirements (Stage 1+ only)
<details markdown="1">
<summary>⏱ Before you start: time, prerequisites, and budget</summary>

**Time estimate**: N-M weeks (~X-Y hours)

You should have:
- ...

</details>

## 📚 Required reading
List the 1–3 sources genuinely needed for the next exercise first. Keep these links visible instead of hiding them only inside a disclosure.

1. [Required link](url) — where the learner will use it
2. ...

<details markdown="1">
<summary>Show the full reading order and further sources</summary>

1. [Further link](url) — description
2. ...

</details>

## 🛠 Hands-on exercises (do them, not just read)

### Exercise N: Title
One sentence describing the observable result. Keep the heading outside details so deep links remain visible.

<details markdown="1">
<summary>Show detailed steps</summary>

Time, cost, code, expected output, and troubleshooting.

</details>

Every runnable folder must provide copy-ready PowerShell commands first, followed by a closed `<details>` block with the macOS/Linux alternative; it must also provide local and cloud scripts plus offline mock tests. Bound SDK dependencies to major versions and use a pinned cloud model ID; validate untrusted tool names and arguments before execution. Describe cloud cost as a token formula with a verification date, rather than assuming a fixed amount. Give examples for different frameworks separate Python 3.11 `.venv` environments; do not combine their requirements. Tests must exercise the core behavior—an import-only check does not pass.

[3-5 hands-on exercise items]

## 🎯 Curated projects

[Resource table; see “Grouped resource tables” in section 6]

## ✅ Self-check before Stage N+1
Can you:

- [ ] ...
- [ ] ...

If yes → proceed to Stage N+1.
If no → ...

## 💡 What's next (optional, mostly used in the last stage)
```

Keep the title, outcome, and first action visible. Secondary `<details>` blocks omit `open` by default. The Ollama local version remains the primary way to run an exercise, but do not expand it automatically every time: use `open` only when it is the reader's single immediate action and its content is short. Keep long code and troubleshooting collapsed by default; the Anthropic cloud version is also collapsed by default. Do not place a linkable heading inside `<details>`, and do not nest more than three levels. Each section and each exercise that the docs site folds by itself counts as one level. To divide the text inside a closed box, use bold labels. When an existing heading becomes a bold label, keep `<a id="old-heading-link"></a>` in front of it so old links still work. Large catalogs with a hundred or more entries are exempt.

Always call the two ways to run an exercise the “local version” and the “cloud version”. Don’t call them A and B, or readers mix them up with Track A and Track B. In C2 exercises 2 and 3 the second way also runs locally, so call it the “optional version”. Track A uses ready-made apps, so it needs none of these versions.

When an advanced topic has its own required reading, core terms, exercise, and rated resource table, use a standalone trilingual page. The overview must provide a visible entry point; the standalone page’s header and footer must link back to the same-locale Stage. Keep important terms, required reading, and rated resources visible; collapse only setup, cost, alternatives, and troubleshooting. Make legacy anchors land on a visible gateway with matching meaning.

### Titles first, details on demand

A page that shows everything at once looks hard. Show the titles first, and let readers open what they need.

- **README**: keep the title and one line outside. Put tables and lists in `<details class="readme-fold" markdown="1">`. Never put the title inside `<summary>`, or GitHub’s outline and links can’t find it. The AI Agent explanation, the three-way choice, the study time, and the table of shared chapters stay open, because every track needs them.
- **Lesson pages**: write normal Markdown and add no folding of your own. The site build opens the introduction and the first `##`, then leaves one line for each later title. Sections that start with `🛡`, `⚠`, or `🛑` always stay open, and so does a section with only a sentence or two. Stages 0–3 are the shared foundation, so their core terms and hands-on exercises start open too. A page with fewer than three `##` titles, or one that takes a minute or two to read, stays whole.
- **A title must make sense on its own**: before opening it, readers know what the section covers and whether they need it. If the title has a technical term, follow it with a plain phrase.
- **Give each exercise a clear name**: under a closed title, the site lists the `###` names (if there are more than four, the first three and how many are left) and drops “Exercise 1:”. Write “How long does it take, and what does it cost?”, not just “Latency”. Put reading that isn’t an exercise in another section, or it lands among those names.
- **Several `###` titles in one section**: when each holds a few paragraphs, the site opens the first and leaves only the titles of the others. When each holds a line or two, as in the glossary, it shows them all.
- **Put troubleshooting, costs, and safety notes where readers need them**: next to the step where they get stuck, or under a title of their own if there is a lot. Never after the self-check, because the site folds them away with it.
- **Start the exercises by saying where to work**: the site folds the entry requirements away, so readers may never open them. Before the first exercise, name the folder and say where to get missing files.
- **Give neighboring sections different icons**: closed titles form a list, and two identical icons look like one section shown twice. The site turns marks such as `📌` and `🚪` into pictures.
- **In English titles, capitalize only the first word and proper names**: “Three tools, pick the right one”, not “Three Tools, Pick the Right One”. Page titles and station names are names, so they may keep their capitals.
- A link, a search result, or the table of contents opens the right section by itself. Printing opens everything.

In this guide, “visible” means that the Markdown doesn’t place it in a `<details>` block that starts closed. On the site, readers reach it by opening the title.

### Site-wide plain-language rule (ELI5)

This rule applies to the entire learning map. The goal is for a five-year-old to understand “what to do now,” without losing technical accuracy or using a childish voice.

- When a technical term appears for the first time in visible teaching text, put it in **bold**; H1 chapter titles are the exception, but the first use in body text still follows this rule. Explain its plain-language purpose first, then keep the correct term. Example: “an entry that lets a program get data (**API**).”
- Put one idea in each sentence. Give each step one main action. Split long sentences, abbreviations, and jargon, or add a short definition.
- Keep commands, file names, error codes, model names, prices, numbers, and security warnings exact.
- Even with every `<details>` closed, the reader should know the next step and what they will see when it works.
- During review, sample the visible main path. If a first-time reader cannot say the next step in their own words, rewrite it. Move multi-paragraph theory into collapsed content.

### Core-term writing

- Every Stage/Track that has completed a retrospective must put a visible core-term section before the first exercise. Core-term names and their shortest explanations must not go inside `<details>`.
- Each core term must answer four questions on its own: **what it is**, **what it is like**, **what this chapter uses it for**, and **what the correct term is**. Put deeper theory in a collapsed section when needed.
- For a new page, or when a chapter reaches its reader-experience revision, do not stack a long series of mini-headings when there are four or more core terms or at least two meaningful groups. Use one visible HTML table with columns for “problem to handle / core term / plain-language picture / how this page uses it.” Give each group its own `<tbody>` and merge its label with a real `<th scope="rowgroup" rowspan="N">`. Detailed boundaries may follow the table, but do not copy the same content into a second quick-reference list. Four to nine terms that need no groups, each explained in a sentence or two, may be a bullet list instead, which is easier to read on a phone. Each bullet needs the bold official name, a plain explanation, and how this page uses it. Existing pages that have not reached their revision migrate in stacked-PR order instead of being rewritten all at once by this rule.
- Collect only key concepts used later in the text, exercises, or self-check. Do not pull out every ordinary noun just to fill a quota, and do not delete necessary terms such as Zero-Shot, Token, or MCP because they seem “too detailed.”
- Keep the concept, order, purpose, and limits consistent across the three languages. Keep English names, abbreviations, commands, and specification names exact.
- `scripts/reader-ux-pages.yml` uses `core_terms` to record the core section, first exercise, terms/labels in all three languages, their order, and the minimum explanation length. Once added, it may only be maintained or strengthened; it must not be silently removed.

### Concept-diagram writing

- Define core terms in plain text first, then use a diagram to organize their relationships. A diagram must not be the reader's first encounter with a term.
- Match the main picture in the README: white background, bold navy title, colored routes with solid arrowheads, white rounded stations, dark number tabs, colored cartoon icons, generous whitespace, and one primary reading direction. Each diagram answers one core question; split dense material instead of shrinking the text.
- Build lesson diagrams with `node scripts/build-lesson-diagrams.cjs NAME`. Words live in `scripts/lesson-diagrams.json`, and all three languages share one layout. Use the icon set in `resources/ui/course/`. A small robot stands for the assistant and a person stands for the reader; add only what the lesson needs. Put Chinese and English on separate lines, or leave a space between them. The script reports text that overlaps, leaves its box, is too small, or leaves a character alone on a line.
- **Top banner** keeps the original artwork and all three tracks. A uses a personal agent. B uses a coding agent. C builds its own agent. The 18-second loop follows the shared foundations, then A, B and C, and briefly highlights all five roles together. Keep text and connectors still, the SVG self-contained, and the PNG, playback controls, reduced motion and image budget intact. Define CLI and MCP in B1 and the glossary. The sharing card with study times is separate: `scripts/build-social-card.cjs`.
- Keep the same canvas ratio, layout, shared grid, order, numbers, and limits in all three locales. Provide a correctly localized image and alt text for each page. Card positions, margins, padding, and same-level heights stay aligned.
- Exact numbers inside a diagram need the same official evidence as prose. When no fixed rule exists, write “multiple” or “varies by model” instead of inventing a neat range.
- Route arrows only through whitespace. They must not cross text, icons, or other cards; arrowheads, icons, labels, and borders must not overlap. Cards on the same level share a grid, equal height, and consistent padding.
- Inspect every image at original size for safe margins, text, locale characters, arrow direction, shared-grid alignment, and contrast. Any overlap among text, icons, arrows, or borders fails review. Then run the image-locale gate and all three MkDocs builds.
- **Role map** `branch-decision-tree` uses the same five cards in each language. Give each card one task and link to the matching first exercise in that language. Move one icon at a time and keep the final two seconds still. Preserve lazy loading and the static PNG. Only this figure and the top banner use animated SVGs.
- The docs site automatically gives below-fold teaching diagrams lazy loading, async decoding, and a keyboard-accessible full-size link; the top README banner stays eager. Do not hand-code that HTML in each chapter. New or replaced images must pass `scripts/check-image-delivery.py` for single-image, per-page, total, and rendered-HTML budgets. Human review must also verify captions, tables, touch targets, and legible diagram text at 320, 375, 768, and 1440 px.

### Eval teaching style

- When first explaining Eval, clarify **Outcome** (the result to obtain), then introduce **Eval Case**, **Eval Suite**, and **Reviewed Eval Set**. Only after readers understand these three layers should you add common outside labels such as Golden Set/Reference Set.
- An **Eval Case** is more than input. At minimum, state input, initial state, success criteria, forbidden actions, an optional reference answer, a grader, and case metadata; without a reference answer, explicit criteria must still determine the result.
- **Reviewed Eval Set** is this project's primary teaching term for a reusable set of complete, human-checked cases. The meaning of **Golden Set/Reference Set** varies by team; explain what it means in the current source rather than treating it as a cross-vendor standard.
- Golden/Reference Set checks the system; it is not input alone, training data, or Few-shot examples. A diagram must show input as one part of a complete case.
- Add **Trial, Grader, Baseline, Regression, Development Set,** and **Holdout Set** as needed. Give each term a plain-language purpose before retaining the formal term; keep important definitions, diagrams, completion criteria, and learning resources visible.
- Development/reference cases support iteration; frozen holdout is used only for a release candidate or final validation. Reports must include at least dataset version, split, case ID, trial count, grader, Outcome/Trajectory, and baseline.
- Prefer deterministic graders when code can judge exactly. Model or human graders need a rubric and version. Decide Regression from multiple trials, predefined thresholds, and failure review—not one random change.

### Reader UX ratchet

- Add a chapter to `scripts/reader-ux-pages.yml` only after its three-language migration and human review are complete. This tightens the rules chapter by chapter; pages not yet organized do not need to pass all checks at once.
- `scripts/check-reader-ux.py` uses a conservative source-level proxy: non-whitespace Markdown visible on first load. Default-open content and visible fenced code count; HTML comments and collapsed bodies do not. This is a repeatable ratchet, not a browser DOM text-length claim.
- The configuration keeps per-language character limits, the number of blocks allowed open by default, exact headings/anchors that must remain visible, the core-term contract, and grouped row counts for resource tables. Do not raise limits or remove protections without re-review.
- An automated gate can only prevent known structural regressions. Human review must still confirm that, with every disclosure closed, readers know what to do and what success looks like.

### Grouped resource tables

- When the same category spans two or more consecutive resources, use an HTML `<table>` and merge the category with `<th scope="rowgroup" rowspan="N">`.
- Add `scope="col"` to every column-header `<th>` in `<thead>`.
- Give each category its own `<tbody>`; keep `<th scope="rowgroup" rowspan="N">` on the category's first row.
- Merge only a genuinely shared category. Do not merge unrelated groups merely because their status, context, or other text happens to match.
- Preserve the resource count, order, links, and three-locale correspondence, then verify the rendered result with MkDocs.
- Keep short tables without repeated categories in Markdown to avoid needless maintenance cost.
- Wrap two-column resource tables in `reader-resource-catalog`. Below 600 px, the documentation site places each category above full-width resource descriptions; desktop keeps merged categories. Do not shorten the phone layout by deleting fields, collapsing important information, truncating text, or shrinking type. Measure resource cells at no less than 90% of the table width. Native GitHub previews do not load site CSS and need separate verification.

Pages containing models, prices, context limits, licenses, or lifecycle states render the verification date as small text beside the affected table or section. Let it follow a disclosure only when that content is itself supplemental. Keep only the invisible machine marker near the page top:

```markdown
<small>Data checked: YYYY-MM-DD UTC</small>

<!-- freshness: canonical=stages/0N-slug.md; verified_on=YYYY-MM-DD; scope=models,pricing,availability,deprecations; max_age_days=90 -->
```

State only the checked scope and date; do not repeat generic permanence disclaimers. All three locale markers must be identical; `canonical` always points to the Traditional Chinese source page. If an official source does not publish a field, write “not published by the official source” instead of inferring it from a third-party leaderboard. Third-party benchmarks may only teach readers how to run their own evaluation.

**Stage 0 exception**. Introduce personal agents through a rainy day in Tokyo. A closure prompts a change of plans. Use ticket prices and purchases to distinguish tool capabilities, permissions and approval for a specific purchase. Keep four roles, five core terms, the harness, four goals and four checks. Readers can jump straight to the meal exercise. Keep all three entries, correct lunch and compare spending with the claim. Provide a direct route to Stage 1. The optional GitHub and Python guides keep the collaboration screenshots, coding exercise and 18 rated resources. Curated projects and entry requirements are optional.

---

## 7. Branch page template

```markdown
# For [audience] — Specialized Branch

> **English** | [繁體中文](./for-X.md)

> [← Back to the main route](../README.en.md) · Branching from end of Stage 7

## Use cases
- bullet 1
- bullet 2

## Curated projects

[Resource table; see “Grouped resource tables” in section 6]

## Required reading
1. ...

## Workflows to master
- bullet 1
- bullet 2
```

Role-page resources are table rows too. Each row needs at least a link, a star rating, and a 1–2 sentence description.

---

## 8. Writing style

### Who you are writing for
- Picture an adult who has never studied programming. Cover one point per paragraph, and speak to one kind of reader
- Join related sentences with “because”, “so” or “but”. A paragraph made only of short sentences feels choppy
- When you ask readers to do something, say why. Use everyday examples and a gentle tone, such as “Start with…” or “You can…”

### The GitHub page and the docs home have different readers

`README*` is the GitHub page. `index*` is the docs home.

| | GitHub page | Docs home |
|:---|:---|:---|
| **Who comes** | People who often read code. They want to know what the project has and whether they can use it now | People who came to learn, often on a phone. Many don’t write code |
| **What they see first** | Badges, one link for the lessons and one for the code, then the three-way choice | One sentence and three buttons. Each button opens a first exercise |
| **What stays here** | How to contribute, how to cite, the license, sponsorship and star history | The route map, role cards and chapter cards that readers can click |

- Keep the tracks, stop names, study time, first exercises and AI Agent explanation the same on both. Rewrite the other sentences for each reader.
- Syntax that only the docs site understands belongs in `index*`, not in lesson pages. People read lessons on GitHub too.
- After a layout change, look at the page on GitHub and on the docs site.

### What goes wrong on GitHub

These four work on the docs site but go wrong on GitHub. The tests name the page:

| Don't write | What GitHub shows | Write instead |
|:---|:---|:---|
| `**切分（Chunking）**是` | The `**` marks | `**切分**（Chunking）是` |
| `## Title` on the line right after `</details>` | The `##` marks | Leave a blank line between them |
| A link to a title that starts with an icon image or a symbol such as ⚠️ | A click that goes nowhere | Put `<a id="name"></a>` on its own line above the title, with a blank line before and after |
| An icon with `align="middle"` | The icon sits a little below the words | `align="absmiddle"` |

### Sentence length
- **Single sentence ≤ 25-30 words** for English
- Break long sentences into two
- Don't force English rhythm into translated Chinese (or vice versa)

### Voice
- Prefer active: "Claude calls the tool" ✓
- Avoid passive: "The tool is called by Claude" ✗

### "You" vs "we"
- **"You" first** — this is learner-facing material
- "I" for author opinion: "I recommend ..."
- Avoid "we" (unless real co-authors exist)

### Connectives
- Prefer simple: "but, so, because"
- Avoid: "however, therefore, hence"

---

## 9. Links and citations

### Role-path pages

A role page that has completed its retrospective and is enrolled in `scripts/reader-ux-pages.yml` keeps the visible path `📌 → 🎯 → 🧩 → 🛠 → 📚 → ✅` in every locale: explain the path, list learning goals, define bold core terms, give a copyable small task, offer entry points, and finish with a completion check. Define each term in plain language before keeping its exact technical name. Simplification must not delete a term used later.

The first task must be small, testable, and reversible. When it changes files, state the read-only plan, human approval, diff, test, rollback, and the boundary that the agent must not push, merge, or deploy alone. Keep required reading, curated projects, the complete rated learning-resource table, and safety warnings visible. Put alternatives, cost, advanced workflows, and troubleshooting in closed `<details markdown="1">` blocks. A dedicated very large catalog may keep every category and safety boundary visible while revealing hundreds of entries by category on demand. Put each empty legacy anchor beside its semantic replacement heading or summary, and keep a visible link back to the main route.

Separate core identity from surfaces. IDE, CLI, desktop, cloud, CI, and SDK may be multi-valued; they are not mutually exclusive categories. OpenRouter is a Provider/Router, Ollama is a Model/Runtime, and coding agent/harness is a separate identity axis.

Role-page resource tables follow the grouped `rowspan` rules above. Locales keep the same URL order, status, license, limits, and stable editorial rating (⭐⭐⭐–⭐⭐⭐⭐⭐), without volatile GitHub-star counts. ELI5 wording must preserve equivalent meaning, technical names, and safety boundaries.

### Cookbook

Keep the Cookbook’s purpose, chooser table, core terms, six recipe headings, outcomes, first copyable actions, required reading, curated resources, and completion check visible. Put the nine full-step, alternative-route, and troubleshooting sections in closed `<details markdown="1">` blocks; never add `open`. Define each core term in plain language and bold at its first use. Do not translate an executable command or product name into something else.

The full resource table always uses six separate `<tbody>` groups, with `scope="rowgroup"` and `rowspan` on the category cells. Keep URLs, commands, dates, licenses, safety boundaries, and editorial ratings aligned across all three locales. Label a community integration as unofficial, state that it may fail, and provide an official fallback. Add a verification date to changeable facts, but never promise that they are permanently current.

### Resources tool-cabinet entrance

`resources/README*` starts with a task. Let readers try a one-line edit in an existing assistant before offering practice with an AI tutor, courses and Python. Link the GitHub primer below the table for readers new to open source. Define Reference, Guide, Cookbook, Catalog and Glossary in plain language with bold labels. Keep guide names, uses, limits and return links visible. Collapse only further reading and maintainer notes. Keep counts out of headings and omit GitHub stars and line counts. Label former product names clearly.

Use five `<tbody>` groups of `4/4/3/4/1` rows. Merge category labels with `scope="rowgroup"` and `rowspan`. Keep the order and meaning consistent and point each link to the matching language.

### Glossary lookup entrance

Keep the quick map, tool-identity table, every term heading, and a one-sentence plain-language definition visible. Do not hide the shortest answer inside `<details>`. Only the complete maintainer classification table and source/verification notes are closed by default. Follow the site-wide rule by bolding a core term at first visible use while preserving its exact technical name.

The identity table must distinguish Provider API, Router, Model Runtime, Coding Agent/Agent Harness, and Agent Framework. Do not copy volatile model, price, context, or fixed token-conversion snapshots into the glossary; link to a freshness-gated chapter or official documentation instead.

### Internal links
- Between stages: relative path `[Stage 4](04-agent-frameworks.en.md)`
- Branch ↔ README: `[← Back to the main route](../README.en.md)`
- Cross-stage repo references: full name + link, not just "as cited earlier"

### External links
- GitHub repo: `https://github.com/owner/repo` (no trailing slash)
- Article / blog: full URL, bold title
- Commercial product (Grok Build, Make.com, etc.): official URL, not affiliate
- Link the first in-prose mention of a repository, specification, or official tool. Do not make a beginner search for a bare `owner/repo`; the full resource table can add status, license, limitations, and rating.

### Link text conventions
- Repo entry heading: `[owner/repo](url)` or `[Project Name](url)`
- In-prose citation: `[Repo Name](url)` or `\`owner/repo\`` (inline code for short references)
- Our own guides: use the name in the page title, such as "Glossary" or "CLI agents guide," so readers know they landed on the right page
- **Avoid**: "click here," "press this"

---

## Related internal design docs

This style guide covers "how to write an entry." For **design rationale** — why these 5 branches, why 8 stages — see:

- [`branches/DESIGN.md`](../branches/DESIGN.md) — Branch design notes (why these audiences, where entries belong) (zh)
- [`stages/DESIGN.md`](../stages/DESIGN.md) — Stage design notes (why this structure, how exercises are chosen) (zh)
- [`cli-agents-guide.en.md`](cli-agents-guide.en.md) — Cross-cutting CLI agent comparison

## Modifying this guide

PRs to this guide are welcome. Open an Issue first to discuss — terminology decisions affect many entries across three locales.

Current maintainer: [@WenyuChiou](https://github.com/WenyuChiou).


## Tables: verify GitHub and the documentation site separately

- Center the table itself and center merged category headers horizontally and vertically. Short ratings may be centered; keep explanatory prose left-aligned. Preserve category groups, complete URLs, limits, and editorial star ratings.
- Wrap native Markdown tables in `<div align="center" markdown="1">`, with blank lines around the table. Use `:---` for explanatory columns with no explicit alignment; reserve center/right alignment for ratings, categories, and genuine numeric columns. Leave fenced table examples untouched.
- Use `<div data-field="...">` for catalog fields so default paragraph margins do not inflate each entry. Keep field labels, order, and content. Use the smallest practical category width without shrinking text or breaking words into letters.
- Site CSS does not apply on GitHub. Inspect GitHub Markdown and the built site separately on desktop and phone widths, checking internal scrolling, column width, whitespace, wrapping, original facts, and visible important content. Check readability even when the whole page fits.

Prefer five columns for desktop resource comparisons: category, project or document, rating, use, and limits. Merge categories with real rowspan. Do not invent ratings or limits; navigation and definition tables keep the columns they need. Left-align explanatory text; categories and ratings may be centered. Keep GitHub Markdown useful for comparison, while site CSS may stack the same facts at phone and tablet widths.

Route and entry tables must leave enough room for complete names. Choose name-column widths from GitHub measurements rather than applying one width everywhere. Keep full titles, file names, and legacy-name hints visible; stack the same fields at full width on the mobile site.
