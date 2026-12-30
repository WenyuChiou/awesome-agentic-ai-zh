# Advanced subagents: descriptions, teamwork and debugging

> [繁體中文](./subagent-advanced.md) | [简体中文](./subagent-advanced.zh-Hans.md) | **English**

> 📋 Have you tried the built-in subagents in [B3, section 5.5](../stages/05-claude-code-ecosystem.en.md#55--subagents-claude-codes-native-multi-agent-mechanism--2025-new-feature) and the [Subagent cookbook](./subagent-cookbook.en.md)? Here you’ll learn to **write a subagent**, **split work across several subagents** and **debug a failed run**.
>
> ⚠️ **Before you start**, read [Three Checks Before Dispatching a Subagent](../stages/05-claude-code-ecosystem.en.md#subagent-preflight-checks) in B3, section 5.5, and the 15 cookbook scenarios. Check that you know when to use a built-in subagent.

---

<a id="how-to-read-this-doc"></a>
## How to use this page

The three topics stand alone. Go straight to the one you need:

<div align="center" markdown="1">

| Your question | Go to |
|:---|:---|
| I wrote a subagent, but Claude never uses it on its own | [§1 Write the description](#description) |
| I want two or three subagents to work together | [§2 Split up the work](#patterns) |
| A subagent fails or ignores its settings | [§3 Where to look first](#debug) |

</div>

---

<a id="description"></a>
<a id="1-how-to-write-a-description-that-triggers-proactive-dispatch"></a>

## §1 Write a description so Claude picks your subagent on its own

A subagent’s settings file goes in `.claude/agents/<name>.md`. The block at the very top, wrapped in two `---` lines, is the settings block (frontmatter). Claude mostly reads the **`description`** in it to decide whether to use the subagent.

Here are four common problems and how to fix them:

<a id="bug-1-the-description-is-too-abstract-so-claude-does-not-know-when-to-dispatch-it"></a>
### Problem 1: Too vague, so Claude can’t tell when to use it

❌ **Before**:

```yaml
description: A helpful code reviewer.
```

**What’s wrong**: It says the reviewer is “helpful,” but not when to call it. Claude can only wait for you to ask by name.

✅ **After** (say when to use it and what it does):

```yaml
description: Use proactively when the user has staged ≥ 50 lines of changes and is about to commit. Reviews staged diff for security issues, style violations, missing error handling, and test gaps. Returns per-category PASS/FAIL + concrete fix list.
```

**Why it works**: It tells Claude to step in (`proactively`), names a clear moment, lists the four things it checks, and says what it hands back.

---

<a id="bug-2-proactively-is-present-but-the-condition-is-too-broad"></a>
### Problem 2: It says `proactively`, but covers too much

❌ **Before**:

```yaml
description: Use proactively for all code-related tasks.
```

**What’s wrong**: “All code-related tasks” is too broad. It may step in when you only asked Claude to fix a typo.

✅ **After** (narrow it down):

```yaml
description: Use proactively when a commit is about to land that modifies authentication, database queries, or API routes — these are high-risk surface areas needing extra review.
```

**Why it works**: It steps in only where a mistake would hurt: sign-in, the database and the API.

---

<a id="bug-3-proactively-is-missing-so-the-subagent-can-only-wait-passively"></a>
### Problem 3: No `proactively`, so it waits for you

❌ **Before**:

```yaml
description: Reviews code when asked.
```

**What’s wrong**: It only reviews when someone asks. If you forget to ask, it never shows up.

✅ **After** (add `proactively` and a clear moment):

```yaml
description: Code reviewer. Use proactively when staged changes touch test files but the test count didn't increase — likely missing test coverage for new logic.
```

> 💡 **Should it step in, or wait for you?**
>
> - **You want it to check on its own** (security problems, for example): write `proactively`, then say exactly when to use it.
> - **You’ll ask when you need it** (deep research that uses a lot of quota, for example): leave out `proactively` and write `Use when the user asks for ...`.

---

<a id="bug-4-the-description-is-too-long-for-the-pickers-preferences"></a>
### Problem 4: So long that the point gets lost

❌ **Before** (everything goes in):

```yaml
description: This subagent performs comprehensive code review including security analysis, performance profiling, style enforcement, type checking, dependency auditing, license compliance, documentation completeness verification, test coverage assessment, accessibility validation, internationalization checks... (continues for paragraphs)
```

**What’s wrong**: Every description takes up room in your main conversation. Once the subagents you added pass 15,000 tokens of descriptions in total, [Claude Code shows a warning](https://code.claude.com/docs/en/sub-agents#understand-automatic-delegation). A long description also hides how this subagent differs from the others.

✅ **After** (two or three sentences: when to use it, and what it covers):

```yaml
description: Use proactively before commits touching auth or payment code. Checks: hardcoded secrets, missing input validation, SQL injection risk. Returns issue list with file:line.
```

> 📌 **Five tips for a good description**:
>
> 1. Open with when to use it: `Use proactively when ...` or `Use when the user asks for ...`.
> 2. List two to four **specific things it does**. “Helpful” and “comprehensive” don’t count.
> 3. Say what it hands back, such as a list of issues with line numbers.
> 4. Two or three sentences are enough.
> 5. Keep it distinct from your other subagents, so it’s clear which one fits the job.
>
> 💡 **Which language?** Any language you like. The official examples are in English, so English is easier to compare with them. What matters is a clear “when.”

---

<a id="patterns"></a>
<a id="2-how-to-design-composition-patterns"></a>

## §2 Split up the work between subagents

When you want to use two or more subagents, start with these three setups:

![Three ways to split up work. In Pattern A nobody waits, so each helper looks up one thing at the same time. In Pattern B a step starts after the last one is done. In Pattern C a helper splits its own job again and hands the pieces to the next layer of helpers.](../resources/diagrams/subagent-composition-patterns.en.png)

> Ask one question first: does the next step wait for a result? If not, use A. If it does, use B. Use C only when the job you handed off has to be split again.

<a id="pattern-a--parallel-isolation-most-common-and-simplest"></a>
### Pattern A: At the same time (most common and simplest)

**When to use it**: The jobs are **separate** and don’t wait for each other. For example:

- Before a day out, look up restaurants, trains and the weather at the same time.
- Four files need the same check, so each file gets one subagent.

**How to do it**: List the jobs in one prompt and ask Claude to give each one to a separate subagent. Then look at the run status to see whether they really overlap. Sending several messages does not guarantee that.

**Cost**: There’s no order to arrange, but every subagent uses its own share of your quota.

**Watch out for**: Subagents can’t see each other’s results. If one job has to wait for another, use Pattern B. Also, **don’t let two subagents edit the same file at the same time**. The later one may overwrite the earlier one.

---

<a id="pattern-b--pipeline-chaining-multi-step-collaboration"></a>
### Pattern B: One after another

**When to use it**: A step needs the result of the step before it. For example:

- Put a reading list together, write up the notes, then check them.
- One makes a plan, one changes the code to match it, and the last one checks.

**How to do it**: Write the order down as a Skill, so Claude can send out one step at a time. [agent-collab-skills](https://github.com/WenyuChiou/agent-collab-skills) is a ready-made example. If you call each one by hand every time, it’s easy to miss a step.

**Cost**: Besides the quota for each step, you need to save the results in between so the next step can use them.

**Where it goes wrong** Each extra step is a chance to miss something. If the first assistant leaves a book off the list, the next one won’t summarize it. Agree on what to check at each step. For example, verify the titles and count the books before writing summaries.

---

<a id="pattern-c--meta-agent-not-recommended-included-as-a-pitfall"></a>

### Pattern C: A subagent sends out more subagents

**When to use it**: The job you handed off can be split again. For example, a code-review subagent finds two suspicious spots, then sends one subagent to check each of them.

Your main assistant → a subagent it starts (first level) → another helper that subagent starts (second level).

**How to do it**: In Claude Code, a subagent can start its own subagents by default, [up to three layers below the main conversation](https://code.claude.com/docs/en/sub-agents#let-subagents-spawn-their-own-subagents) (checked 2026-12-22). If a subagent has a `tools` list, `Agent` must be on it, or it can’t send out others.

**Watch out for**:

- More layers use more quota and make it harder to find which one went wrong. If Pattern A can do the job, use A first.
- To stop one subagent from sending out others, leave `Agent` out of its `tools` list.
- In Claude Code, you can set `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` to `1`. The main assistant can still start subagents, but they can’t start more of their own. Check the instructions above for your version first.
- For subagents you use often, write the settings file yourself and check which tools it can use. Don’t let an agent add new ones as it works.

---

<a id="how-to-choose-among-the-3-patterns"></a>
### Which setup fits?

<div align="center" markdown="1">

| Your situation | Use |
|:---|:---|
| Several separate jobs, each handing back a result | **Pattern A** |
| A step needs the result of the step before it | **Pattern B** |
| The job you handed off has to be split again | **Pattern C** (limit the tools and layers first) |

</div>

---

<a id="debug"></a>
<a id="3-debugging-tools-for-custom-subagents"></a>

## §3 When a subagent goes off track, where to look first

> 📌 Before you hand off work, go through the [three checks in B3, section 5.5](../stages/05-claude-code-ecosystem.en.md#subagent-preflight-checks).
> If a subagent doesn’t do what you expected, check these **5 places** in order.

<a id="debug-entry-point-1-confirm-claude-code-can-see-your-agent"></a>
### Check 1: Can Claude Code see it?

Ask in the Claude Code conversation:

```text
Which subagents can you use right now?
```

The answer should include the name you wrote. If it doesn’t, look for one of these:

- **It’s in the wrong place**: use `.claude/agents/<name>.md` for this project only, or `~/.claude/agents/<name>.md` for all your projects. If both have the same name, Claude Code uses the one in the project.
- **The settings block has a mistake**: `---` must be on the first line of the file, and both `name` and `description` must be filled in.
- **The name is taken**: another subagent has the same name. Pick a new one.

---

<a id="debug-entry-point-2-confirm-the-description-can-be-selected"></a>
### Check 2: Does the description say when to use it?

Describe a moment when it should step in, but don’t say its name. See which one Claude picks. If yours checks code, for example, finish a change and say:

```text
I’m done with the change and ready to commit.
```

If Claude didn’t pick it, go back to [the description in §1](#description):

- No `proactively`: add it.
- The moment is too vague: name a specific one.
- It sounds like another subagent: write down what’s different.

---

<a id="debug-entry-point-3-confirm-tool-permissions-are-correct"></a>
### Check 3: Does it have the tools it needs?

If it reports “I don’t have access to X tool,” something is missing from the `tools:` list.

```yaml
# Commonly forgotten tools:
tools:
  - Read
  - Grep
  - Glob       # Find files
  - Bash       # Run git / pytest
  - WebFetch   # Read external URLs
  - WebSearch  # Search the web
  - Agent      # Only if it should send out subagents
```

> ⚠️ **Leaving out `tools:` doesn’t mean “no tools.”** The subagent gets the tools your main conversation can use. To limit it, write the list.

---

<a id="debug-entry-point-4-confirm-the-model-is-not-silently-burning-money"></a>
### Check 4: Is it using a more expensive model?

Without `model`, a subagent uses the same model as the main conversation. For simple lookups, you can choose a smaller model, then compare the usage records.

```yaml
# sonnet is enough for most tasks:
model: sonnet

# Use haiku for simple tasks (finding files, running grep):
model: haiku

# Use opus only when strong reasoning is truly needed (your call):
# model: opus
```

To see how much you’ve used, type `/usage` in Claude Code.

---

<a id="debug-entry-point-5-confirm-the-prompt-is-self-contained"></a>
### Check 5: Is the task written out in full?

A subagent **can’t see your earlier conversation**. It starts from scratch every time.

❌ **It can’t follow this**:

```
Review the changes we discussed.
```

It doesn’t know what “we discussed” means, so it has to guess.

✅ **It can follow this**:

```
Review the staged changes in this repo (git diff --cached). Focus: security
issues, error handling gaps. Per-issue: file:line + suggested fix.
```

This one says it all: where to look, what to look for and how to report back.

---

<a id="5-point-quick-check"></a>
### Quick lookup

<div align="center" markdown="1">

| What you see | Check first |
|:---|:---|
| Claude doesn’t list your subagent | Check 1 (place and settings block) |
| Claude never picks it on its own | Check 2 (description) |
| It says a tool is missing | Check 3 (tool list) |
| Your quota runs out fast | Check 4 (model) |
| It does something you didn’t ask for | Check 5 (the full task) |

</div>

---

## Next steps

- **More prompts you can copy** → [Subagent cookbook](./subagent-cookbook.en.md)
- **How subagents, Skills and MCP differ** → [B3, section 5.5](../stages/05-claude-code-ecosystem.en.md#55--subagents-claude-codes-native-multi-agent-mechanism--2025-new-feature)
- **Several assistants, one after another** → [agent-collab-skills](https://github.com/WenyuChiou/agent-collab-skills)
- **Look up a term** → [Subagent in the glossary](./glossary.en.md#subagent)
