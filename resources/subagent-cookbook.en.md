# Subagent cookbook

> [繁體中文](./subagent-cookbook.md) | [简体中文](./subagent-cookbook.zh-Hans.md) | **English**

> **Would another assistant help?** Can the tasks be done independently? Can you tell whether the results are right? If you’re unsure, start with [four cases to keep in your main chat](#when-not-to-use-a-subagent).
>
> 📋 [B3, section 5.5](../stages/05-claude-code-ecosystem.en.md#55--subagents-claude-codes-native-multi-agent-mechanism--2025-new-feature) introduces subagents. Each of these **15 scenarios** explains which subagent to use and when to skip it, with a prompt you can copy.
>
> ⚠️ **New to subagents?** Start with [Three Checks Before Dispatching a Subagent](../stages/05-claude-code-ecosystem.en.md#subagent-preflight-checks) in B3, section 5.5. Limit the tools and turns before you begin.
>
> **Using another assistant?** Codex, Antigravity, Grok Build and Copilot can split up work too. See [the table in B3](../stages/05-claude-code-ecosystem.en.md#ecosystems).

---

## How to read this cookbook

Each recipe uses the same 4-part structure:

<div align="center" markdown="1">

| Section | Content | Why it exists |
|:---|:---|:---|
| **Scenario** | A situation you might run into today | Start from the problem you have |
| **Subagent** | Which one to use (create `code-reviewer` first; the others are built in) | Copy the name directly; no guessing |
| **Prompt Template** | A prompt you can paste as it is | You don’t have to write one from scratch |
| **When Not to Use It** | When there’s an easier way | Small jobs are faster to do yourself |

</div>

> 💡 **How to send out a subagent**: **Paste the prompt into the Claude Code chat box.** There’s no command to remember and no special format. Claude picks a matching subagent, lets it work, and brings back the main points. To choose one yourself, start with “Use the `Explore` subagent to…”.
>
> 📌 Not sure which assistant to use? Check the [Recipe Index](#recipe-index-by-subagent-type) at the end of this page. Then pick one of the 15 examples here to try.

---

## First, check which subagents you have available

Ask Claude Code directly: “Which subagents can you use right now?” It lists the built-in ones, any from plugins, and your own. In current versions, `/agents` no longer shows this list.

This cookbook uses four **built-in** subagents: `Explore`, `Plan`, `general-purpose`, and `claude-code-guide` (checked against the [official docs](https://code.claude.com/docs/en/sub-agents) on 2026-12-22).

**`code-reviewer` is not built in, so create it first.** Recipes 1, 4, and 8 use it. Add `.claude/agents/code-reviewer.md` to your project, paste this in and save it. It’s ready after a few seconds:

```markdown
---
name: code-reviewer
description: Reviews code changes for bugs, security issues, and missing tests.
tools: Read, Glob, Grep, Bash
---

You review code changes. Use git diff or git log to find what changed,
then read the related files. Report each problem with file:line and a
suggested fix. Do not edit files.
```

If Claude can’t find it, restart Claude Code. If you would rather not add a file, ask Claude to use `general-purpose` with the same prompt.

> 📌 The [official list](https://code.claude.com/docs/en/sub-agents) explains each built-in subagent. To decide what is worth handing off, see [B3, section 5.5](../stages/05-claude-code-ecosystem.en.md#which-subagents-can-you-dispatch). To match a task with a subagent, use the index at the end of this page.

> 💡 **Are the names Claude lists different from this page?** You may have plugins, or another version of Claude Code. Use the closest match. For example, if you don’t have `Explore`, `general-purpose` can find files too.

All set? Pick one of the 15 recipes below that fits your situation, and paste its prompt into Claude Code.

---

## The 15 recipes

### Recipe 1: Review a batch of new code before committing

**Scenario**: You just wrote 50 or more lines of new code. Before you commit, you want to check for bugs and security problems.

**Subagent**: `code-reviewer`

**Prompt Template**:
```
Review the staged changes in this repo (git diff --cached).
Focus on: (1) security issues (hardcoded secrets, SQL injection, XSS),
(2) error handling gaps, (3) missing tests, (4) violations of CLAUDE.md
conventions. Per-category PASS/FAIL + concrete fix for each issue with
file:line reference + overall verdict (APPROVE / REQUEST CHANGES).
```

**When Not to Use It**: You only fixed a typo or some formatting, under 20 lines. Look at `git diff` yourself and save the quota.

---

### Recipe 2: Enter a new repo and find where to start reading

**Scenario**: You just copied someone else’s project, and its `README.md` doesn’t say where to start reading.

**Subagent**: `Explore`

**Prompt Template**:
```
Map the entry points and core structure of this codebase. Report:
(1) main entry script(s) — what file gets run first,
(2) core module organization — top 3-5 directories and what each does,
(3) test directory layout,
(4) any "where to start reading" guidance in docs/.
Under 300 words with file paths.
```

**When Not to Use It**: You already know which file to look at. Just ask Claude to read it.

---

### Recipe 3: Design a refactor / migration plan before touching code

**Scenario**: You want to reorganize a large piece of code or move to another framework, and you’d like a list of steps first.

**Subagent**: `Plan`

**Prompt Template**:
```
Design a step-by-step plan to refactor <module-name> (currently a single
file with tight coupling) into clear, testable components with explicit
interfaces. Include: (1) phased breakdown (≤ 5 phases), (2) which files
touched per phase, (3) what tests gate each phase, (4) rollback strategy
if a phase fails. Don't write code — just the plan.
```

**When Not to Use It**: Only one or two files change. Just start. You don’t need a plan first.

---

### Recipe 4: Review multi-file / cross-locale parity

**Scenario**: You changed the Traditional Chinese, Simplified Chinese and English versions, and you want to be sure all three still say the same thing.

**Subagent**: `code-reviewer`

**Prompt Template**:
```
Review the staged diff for cross-locale parity across the 3 locale
variants of <file-stem> (.md / .zh-Hans.md / .en.md). Check: (1) same
section structure (## headers match), (2) same table row counts, (3)
same required terms present in each locale, (4) locale conventions
correct (zh-Hans uses "" not 「」; en uses English). Report per-file
PASS/FAIL.
```

**When Not to Use It**: Your project has only one language. There is nothing to compare.

---

### Recipe 5: Multi-source fact-check / research

**Scenario**: You want to quote a claim, but you’re not sure your sources are talking about the same thing. You’d like to compare them.

**Subagent**: `general-purpose`

**Prompt Template**:
```
Fact-check this claim: "<claim>". Search for: (1) primary source / official
docs / paper, (2) 2-3 independent secondary sources, (3) any contradictions
or version differences. Report: confirmed / contradicted / nuanced, with
direct quotes and URLs. Under 400 words.
```

**When Not to Use It**: You already have a reliable official source. Just read it.

---

### Recipe 6: Find where a symbol / function is defined

**Scenario**: The code uses `parse_config` everywhere, and you want to know which file it’s written in.

**Subagent**: `Explore`

**Prompt Template**:
```
Find where `<symbol-name>` is defined in this codebase. Report: (1) the
file:line where it's defined, (2) what it does (1-line summary), (3) which
files import / use it (top 5). Use Grep, not full file reads.
```

**When Not to Use It**: Your editor can jump there with “Go to definition.” That’s faster.

---

### Recipe 7: Compare whether several papers / sources agree on a claim

**Scenario**: You’re writing a literature review. Three papers disagree about the same thing, and you don’t know which one to trust.

**Subagent**: `general-purpose`

**Prompt Template**:
```
Find and compare 3 independent sources on the topic <topic>. For each
source, capture: title + author + year + URL. Then report: (1) what
they agree on, (2) where they disagree (with direct quotes), (3) which
is most recent / authoritative, (4) suggested phrasing if you had to
summarize the consensus. Flag if a key source is behind a paywall and
unreadable.
```

**When Not to Use It**: All three come from the same author or research group, so there’s no second view to compare.

---

### Recipe 8: Release commit security audit

**Scenario**: You’re about to release v1.0 or a big upgrade, and you want one last security check.

**Subagent**: `code-reviewer`

**Prompt Template**:
```
Pre-release security audit for <release-tag> (use git log to find the
relevant commit range since last release). Check: (1) hardcoded
credentials / API keys, (2) eval() / exec() / shell injection risks,
(3) deprecated dependencies with known CVEs, (4) any auth / session
handling changes since last release, (5) public API surface changes
(breaking? documented?). Per-category PASS/FAIL + remediation per
finding.
```

**When Not to Use It**: It’s a small fix that changes one line. A quick look yourself is enough.

---

### Recipe 9: Assess the blast radius of an architecture change

**Scenario**: You want to change a class or helper function that’s used in many places, and you don’t know how many files it will affect.

**Subagent**: `Plan`

**Prompt Template**:
```
Assess the blast radius of changing <component>. Report: (1) direct
dependents (which files import this), (2) indirect dependents (transitive
imports), (3) tests that gate the change, (4) suggested rollout order
(safest → riskiest), (5) feature flag / kill switch strategy if available.
Don't make the change yet — just the impact analysis.
```

**When Not to Use It**: The change stays inside one file and affects nothing else.

---

<a id="recipe-10-spawn-parallel-subagents-for-the-same-task-across-multiple-targets"></a>
### Recipe 10: Send several subagents to do the same job at the same time

**Scenario**: Four files need the same check, and you want all four done at the same time.

**Subagent**: `general-purpose` (one for each file)

> 💡 **How to run them at the same time**: Put all four files in one prompt and ask Claude to give each one to a separate subagent. After you send it, look at the run status to see whether they really overlap.

**Prompt Template** (replace these with your four file paths):
```
Use separate subagents to audit these files in parallel: A.md, B.md, C.md, D.md.
Each subagent reports on one file. Check: (1) over-engineering
jargon without first-use explanation, (2) clarity (long sentences,
vague pronouns), (3) unsupported % claims, (4) persona-fit (wrong
technical level for the file's stated target audience — see the
file's banner / intro callout for who it's for). Report 4-category
PASS/FAIL + fix-list with line numbers. Under 500 words.
```

**When Not to Use It**: There is only one file. One subagent is enough.

---

### Recipe 11: Find similar implementations across repos

**Scenario**: You saw something done well in one project, and you wonder whether another project does it in a similar way.

**Subagent**: `Explore`

**Prompt Template**:
```
In <repo-path>, search for code patterns similar to: <description of
pattern, e.g., "retry decorator with exponential backoff">. Report:
(1) up to 5 candidates with file:line, (2) brief description of each,
(3) which is most idiomatic for this codebase's style.
```

**When Not to Use It**: You already know the function name. Recipe 6 finds it faster.

---

### Recipe 12: LLM-as-judge eval (structured PASS / FAIL)

**Scenario**: You ran 100 test questions and need to decide whether each answer meets the spec, without reading them one by one.

**Subagent**: `general-purpose`

**Prompt Template**:
```
Evaluate the agent outputs in <eval-file.jsonl> against the spec stated
in the file's first 5 lines (or in <spec-file.md>). For each row: PASS /
FAIL with 1-sentence reason. Aggregate: pass rate + top-3 failure modes.
Output as structured JSON: {"case_id": "...", "verdict": "PASS|FAIL",
"reason": "..."}.
```

**When Not to Use It**: There are fewer than five questions, so reading them yourself is faster. If “good” is a matter of taste, don’t leave it to a model either.

---

### Recipe 13: UI component design / accessibility audit

**Scenario**: You finished a React component. You want to check that screen readers can read it, that it works with only a keyboard, and that it looks right on a phone.

**Subagent**: `general-purpose`

**Prompt Template**:
```
Audit <component-file> for: (1) ARIA roles + labels (screen reader
compatibility), (2) keyboard navigation (tab order, Enter / Esc / arrows
behavior), (3) responsive breakpoints (mobile 360px / tablet 768px /
desktop 1280px), (4) color contrast (WCAG AA), (5) touch target size
(≥ 44px). Report per-category findings + fixes.
```

**When Not to Use It**: Back-end code and terminal tools have no screen to check.

---

### Recipe 14: Ask how to use a Claude Code feature

**Scenario**: You forgot how to set up hooks, or which fields a settings file needs, and you want to look it up.

**Subagent**: `claude-code-guide`

**Prompt Template**:
```
How do I <specific Claude Code feature question, e.g., "configure a
PreToolUse hook to block dangerous bash commands">? Show: (1) minimum
config in settings.json, (2) example hook script (Python or shell),
(3) 1 common gotcha, (4) where in the official docs to read more.
```

**When Not to Use It**: You’ve set this up before. Looking at your own `~/.claude/settings.json` is faster.

---

### Recipe 15: Implement React form validation logic

**Scenario**: You need a sign-up form that checks the email format and password strength while people type.

**Subagent**: `general-purpose`

**Prompt Template**:
```
Implement a React sign-up form with: (1) email format validation
(real-time, debounce 300ms), (2) password strength meter (≥ 8 chars,
mixed case, digit, symbol), (3) inline error messages with ARIA
live region, (4) submit button disabled until valid. Use <library, e.g.,
React Hook Form + Zod>. Include: component code, validation schema,
1 happy-path test, 1 error-path test.
```

**When Not to Use It**: Your project doesn’t use React. Replace React and the library names in the prompt with yours first.

---

## Recipe index (by subagent type)

Not sure which subagent to use? Find the task most like yours in the right column:

<div align="center" markdown="1">

| Subagent | Recipes |
|:---|:---|
| `code-reviewer` | **1** (check before a commit), **4** (compare language versions), **8** (security check before a release) |
| `Explore` | **2** (get to know someone else’s project), **6** (find a function), **11** (find similar code) |
| `Plan` | **3** (plan a big change), **9** (how many files a change affects) |
| `general-purpose` | **5** (check a claim), **7** (compare papers), **10** (several at once), **12** (act as a judge), **13** (check a web component), **15** (write a form) |
| `claude-code-guide` | **14** (ask how Claude Code works) |

</div>

---

## When not to use a subagent

A subagent uses extra quota, and you have to wait for it. These four kinds of work are better in your main chat:

1. **Things you can finish in five minutes**: You’d have to explain the background and wait for the report, so it takes longer.
2. **Things that need your opinion halfway**: A subagent reports once, when it’s done. It can’t stop to ask you.
3. **Things that only make sense with the earlier chat**: A subagent can’t see what you talked about before. If your request says “the one we just discussed,” keep it here.
4. **Decisions you want to talk through**: “Which design should we choose?” needs back-and-forth, so it isn’t something to hand over and wait for.

> 💡 **A quick test**: If you can write it down so that someone new could do it, it suits a subagent. If it’s “let’s talk this over,” keep it in the main chat.

---

## Next steps

- **See how subagents, Skills and MCP differ** → [B3, section 5.5](../stages/05-claude-code-ecosystem.en.md#55--subagents-claude-codes-native-multi-agent-mechanism--2025-new-feature)
- **Write your own, split work between several, or find out what went wrong** → [Advanced subagents](./subagent-advanced.en.md)
- **Compare subagents with other ways of running agents** → [How to classify Agent tools](./agent-paradigms.en.md#subagent--spawning-an-agent-inside-an-agent-runtime)
- **Look up a term** → [Subagent in the glossary](./glossary.en.md#subagent)
