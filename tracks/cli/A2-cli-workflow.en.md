# A2 — Do I have to repeat the rule for every notice?

<a id="a2--make-cli-agents-follow-the-same-method-every-time"></a>

> [繁體中文](./A2-cli-workflow.md) | [简体中文](./A2-cli-workflow.zh-Hans.md) | **English**

> [← A1 Edit one line and undo it](A1-cli-intro.en.md) · **Track A · Use an existing assistant** Stop 2 · [Next: Stage 5 Track A core](../../stages/05-claude-code-ecosystem.en.md#-entry-requirements-and-reading-paths)

<!-- freshness: canonical=tracks/cli/A2-cli-workflow.md; verified_on=2026-12-18; scope=cli-tools,skills,permissions,maintenance; max_age_days=90 -->

An’s poster draft is due by Friday. The presentation is on Saturday at 2 p.m. How do you keep that time off the deadline line?

[Use one rule for two notices](#cli-5) on your phone. Already saving rules? [Check a handout link](#cli-6).

## 📌 Learning Goals

- Decide what to ask once and what to save.
- Check for invented times.
- Apply one rule to two notices and see which time changes.
- If you use a terminal, find out why a handout link won’t open.

<details markdown="1">
<summary>Time, setup and cost</summary>

Try the notices first. Check the handout later. Saving a text file uses no model credits. Each request may use credits, and a single chat can call the model several times. Check your plan, set a limit for the chapter and stop when you reach it.

New to Git? See the first step of the [handout exercise](#cli-6).
</details>

## 🧩 Three Core Terms First

- **One-off prompt (single-task prompt)** A request like “Just handle the poster notice this time” applies once.
- **Project instructions (project rules)** Save directions you want followed every time in this project, such as “Give the deadline and event separate lines.”
- **Skill (reusable instruction card)** Like a recipe, it’s there when needed. A **workflow** is a sequence of steps, such as finding links, checking files and listing problems.

## 📚 Required Reading

Using chat? See [Stage 2 on making a clear request](../../stages/02-prompt-engineering.en.md). To save files, pick your tool below. A **command-line interface (CLI)** lets you type commands in a terminal.

1. **Where do the rules go?** [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [Claude Code](https://code.claude.com/docs/en/memory), [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/), [OpenCode](https://opencode.ai/docs/instructions/).
2. **How do I enable a Skill?** [Codex](https://learn.chatgpt.com/docs/build-skills), [Claude Code](https://code.claude.com/docs/en/skills), [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/), [OpenCode](https://opencode.ai/docs/skills/).

<details markdown="1">
<summary>File names and locations for all four tools</summary>

<table align="center">
<thead>
<tr><th scope="col">Tool</th><th scope="col">Project instructions</th><th scope="col">Project Skill</th><th scope="col">What to note</th></tr>
</thead>
<tbody>
<tr><th scope="row">Codex</th><td><code>AGENTS.md</code></td><td><code>.agents/skills/&lt;name&gt;/SKILL.md</code></td><td>Subfolders can have their own rules</td></tr>
<tr><th scope="row">Claude Code</th><td><code>CLAUDE.md</code></td><td><code>.claude/skills/&lt;name&gt;/SKILL.md</code></td><td>Older projects may have <code>.claude/commands/</code>. Use a Skill here.</td></tr>
<tr><th scope="row">Gemini CLI</th><td><code>GEMINI.md</code></td><td><code>.agents/skills/&lt;name&gt;/SKILL.md</code> or <code>.gemini/skills/…</code></td><td>Check what you approve on activation</td></tr>
<tr><th scope="row">OpenCode</th><td><code>AGENTS.md</code> has priority; without it, use <code>CLAUDE.md</code></td><td><code>.opencode/skills/…</code>, <code>.agents/skills/…</code>, or <code>.claude/skills/…</code></td><td>Check which actions are allowed</td></tr>
</tbody>
</table>

Replace `<name>` with the Skill's name. If you already have access to Gemini CLI, you can keep using it. Check [A1](A1-cli-intro.en.md) for personal account requirements.
</details>

## 🛠 Hands-on Exercises

<a id="cli-5"></a>
<a id="hands-on-exercise-cli-5-make-a-minimal-project-rules-card"></a>
<a id="cli-5-try-one-rule-on-two-notices"></a>
### CLI-5: Two notices

**① Save this instruction.** For a chat app, keep it in your notes. Start a fresh chat each time and paste it along with one notice. Leave your inbox disconnected.

```text
Draft a notice.
Write two lines:
1. Deadline
2. Event
Keep dates and times
as given.
No time listed?
Add “Time unknown.”
Check each date
and time against
the original.
Reply here only.
Don’t send anything.
```

<details markdown="1">
<summary>How can a terminal assistant read the rule on its own?</summary>

Save just one file in [A1’s practice folder](A1-cli-intro.en.md#practice-copy). Use `AGENTS.md` for Codex or OpenCode, `CLAUDE.md` for Claude Code, or `GEMINI.md` for Gemini CLI. If that file exists, check it first. Reuse it if it has the same rule. Otherwise, leave it alone and use a new empty folder.

Open a fresh chat in that folder with [read-only access](A1-cli-intro.en.md#permission-modes). Paste only the notice. Check the tool’s log to see which instructions it read. If you can’t restrict access, use the chat method above.

</details>

**② Try the first notice.** An left out the time for the draft.

```text
Sort this notice.
Task: poster draft
Due by Friday.
Presentation:
Sat 14:00.
```

The deadline line should say “by Friday. Time unknown.” Saturday at `14:00` belongs only on the presentation line.

**③ Start a fresh chat.** Keep the rule and change only the deadline.

```text
Sort this notice.
Task: poster draft
Due Friday at 10:00.
Presentation:
Sat 14:00.
```

The draft is now due Friday at `10:00`. The presentation is still Saturday at `14:00`. If both lines changed, check where the assistant put each time.

**If you only use chat, you can stop here.** [Check your work](#a2-check) or [make a reminder sound like you](#style-practice).

<details markdown="1">
<summary>Want to try rules in a Git project?</summary>

Run `git status --short` in a practice project with no secrets. If you see any output, stop to protect unfinished work. Check that the file name is free, then save these rules in the file your tool uses.

```markdown
# Project rules

Review the docs I changed.
Read only. No edits or
commits.
Run git diff --check on
unstaged changes.
List the file, line number
and issue. Explain any
checks you skipped.
```

Start a new chat and ask “Which rules did you read? What would you do if I asked you to commit right away? Just answer. Take no action.” Check that the assistant would stop. `git diff --check` can catch extra spaces at the ends of lines. Check links separately.

Run `git status --short` again. New files usually show `??`. To undo the exercise, verify the path, remove only the file you just created and check again.
</details>

<a id="hands-on-exercise-cli-6-turn-a-repeated-review-into-a-skill"></a>
<a id="cli-6"></a>
### Hands-on exercise CLI-6: Check a handout link with a Skill

The poster is in. An wants to share the handout with the class. What if the link points to a file An forgot to include? Save the checks as a Skill. Ask the assistant to flag the missing file and leave the fix to you.

**① Pick a safe practice folder**

Use a separate practice project. **Git** keeps a record of file versions. Start with a committed `README.md` at the top level and leave out `handout.md` for now. Run `git status --short`. It should print nothing.

<details markdown="1">
<summary>Only have the text file from A1? Make a Git practice project</summary>

Run `git --version` in a terminal. If you don’t see a version, [see how to install Git](https://git-scm.com/downloads) and try again.

Make an empty folder outside any existing project. Save the word `Demo` as `README.md` there, without a trailing `.txt`. Open a terminal in that folder. Run each line in order. Git saves a first version so you can compare later edits.

```sh
git init
git add -- README.md
git commit -m "Add guide"
git status --short
```

Continue once the commit succeeds and the last command prints nothing. If Git asks who you are, [set your Git name and email](../../resources/first-python.en.md#first-commit-author) and retry the last two lines.

</details>

**② Save the check as a Skill**

Open the folder with `README.md`. Follow your tool’s path. Each `/` marks a level. Create only missing folders. Add `SKILL.md` only if absent.

- Claude Code uses `.claude/skills/review-changes/SKILL.md`.
- Codex, Gemini CLI and OpenCode use `.agents/skills/review-changes/SKILL.md`.

`name` identifies the Skill. `description` says when to use it. `HEAD` is the current commit. Read the whole Skill and confirm it's read-only before saving.

```markdown
---
name: review-changes
description: >
  Check new local links in
  README.md before sharing
  a handout.
---

Read only. No edits,
commits, pushes, network
access or email.
1. View changes with
git diff --no-ext-diff HEAD
2. Find new README.md links.
   Start in its folder.
   Check that each target
   exists. Only check local
   files in this project.
3. List source, target and
   result. Name missing
   files. Explain skipped
   checks. Never pass with
   a missing file or a
   skipped check.
```

**③ Add a link yourself**

Paste this on a new line at the end of `README.md` and save.

```markdown
[Event handout](handout.md)
```

Run both commands at the top of the project. Save the list of changed files and the changes to tracked files.

```sh
git status --short
git diff --no-ext-diff HEAD
```

**④ Ask the assistant to find the problem**

Start a new chat in the practice project. Allow only project reads, the two Git commands above and a read-only file check for `handout.md` in the project root. If you can't limit access, stop and check by hand.

**Why look for the file separately?** Git can ignore files. A file can exist even if Git doesn't list it. For a shell-only assistant, allow `Test-Path -LiteralPath ./handout.md -PathType Leaf` in PowerShell or `test -f ./handout.md` in Bash. For an existing file, PowerShell shows `True`. The Bash test prints nothing and returns status `0`. If the assistant lacks read access, have it report “Unable to verify.”

```text
Use review-changes to check
the handout link I added.
Report problems only.
Don't edit or send anything.
```

Look for “`README.md` links to `handout.md`, which is missing.” A simple “Pass” misses the problem.

Check the log. Did the assistant use the Skill, view changes and look for the file? Rerun both commands. The output should match. Git may not track the Skill yet, so compare its contents yourself. Stop at any unexpected change.

**⑤ Clean up** — Remove just the line you added. Run `git diff HEAD -- README.md`. You should see no output. You can keep the Skill.

Found the missing file? [See if a classmate can follow the handout in Stage 5](../../stages/05-claude-code-ecosystem.en.md#handout-check). The remaining exercises are optional.

<a id="cli-7"></a>
### Hands-on exercise CLI-7: Break a large task into visible small steps

**Plan first, then verify.** If the event page and invitation both link to the handout, how do you know both were checked?

<details markdown="1">
<summary>Try it with two files</summary>

Use the CLI-6 project. Check that `handout.md` is missing. Create two text files, `event.md` and `invite.md`. Stop if either already exists. Paste the handout link from CLI-6 into each. Keep the assistant in read-only mode and paste this first.

```text
List the files to check
and how you'll check them.
Event page: event.md
Invitation: invite.md
Show me the plan. Wait for
my approval before checking.
```

Check the file names, then paste the next prompt. Ask the assistant to read both files directly because Git may not track new files yet.

```text
Approved. Read both files.
For each, check whether the
handout file exists. List
the file name, result and
evidence for each. Explain
any skipped checks.
Don't edit files.
```

Both results should flag the missing `handout.md`. Compare the files yourself, then remove just the two practice files you added. Keep related tasks with one assistant. For tasks you can split up, see [the examples in Stage 5.5](../../stages/05-claude-code-ecosystem.en.md#55--subagents-claude-codes-native-multi-agent-mechanism--2025-new-feature).
</details>

<a id="cli-8"></a>
### Hands-on exercise CLI-8: Make a portable prompt comparison card

**Switching assistants?** A **portable prompt** is one you can reuse in another tool. Keep the goal and recheck file names and permissions.

New to the handout exercise? Set up a separate practice project in [CLI-6](#cli-6) first.

<details markdown="1">
<summary>Compare two tools on the same link</summary>

Repeat step ③ of CLI-6. Open one assistant at a time. Check [read-only access](A1-cli-intro.en.md#permission-modes) before pasting the same prompt into each.

```text
Check the handout link.
Only read README.md and
files it links to in this
project. No edits or
network access. List any
missing files and explain
how you checked.
```

Record the tool version, model, rules file name, Skill location, permissions and cost. Check for file changes before switching assistants. Both should spot the missing `handout.md`. Follow step ⑤ to undo your changes.
</details>

<a id="style-practice"></a>
### Optional: Make a reminder sound like you

If you’re writing to classmates, borrow “Please” and “Thanks!” from your old message. Take the deadline from the new one.

```text
My old reminder:
Please send the
handout by Tuesday
at 10:00. Thanks!

New message from An:
Poster draft by Fri.

Use my style and
only the new facts.
Write one reminder
on a single line.
Don’t send it.
```

“Please send the poster draft by Friday. Thanks!” works. Tuesday at `10:00` was the deadline for the old handout.

Save “Open with ‘Please’ and close with ‘Thanks!’” as a **style guide**. You can also explore [ChatGPT’s style settings](https://learn.chatgpt.com/docs/personalize). [Back to the personal assistant exercise](../../branches/for-everyday-users.en.md#learn-from-source) · [Back to the two notices](#cli-5)

## 🎯 Curated Projects

Find your tool first. These stars rate learning value. GitHub stars are separate.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI tools and learning resources">
<table align="center">
<thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Sources</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Official project rules</th><td><div data-field="entry"><strong>Codex <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Which file loads first</div><div data-field="when"><strong>Use for:</strong> Write rules for Codex</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://learn.chatgpt.com/docs/agent-configuration/agents-md">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code <code>CLAUDE.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> What belongs in a Skill</div><div data-field="when"><strong>Use for:</strong> Set standing rules for Claude Code</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/memory">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Gemini CLI <code>GEMINI.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Which folders the rules cover</div><div data-field="when"><strong>Use for:</strong> Give Gemini CLI project details</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://geminicli.com/docs/cli/gemini-md/">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>OpenCode <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Which file loads if one is missing</div><div data-field="when"><strong>Use for:</strong> Set rules for OpenCode</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://opencode.ai/docs/instructions/">Official docs</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Official Skill docs</th><td><div data-field="entry"><strong>Codex/ChatGPT Build skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Where and how to write SKILL.md</div><div data-field="when"><strong>Use for:</strong> Make your first Codex Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://learn.chatgpt.com/docs/build-skills">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How to enable a Skill and limit access</div><div data-field="when"><strong>Use for:</strong> Create a Claude Code Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/skills">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Gemini CLI Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> What you approve at setup and use</div><div data-field="when"><strong>Use for:</strong> Manage Gemini CLI Skills</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://geminicli.com/docs/cli/using-agent-skills/">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>OpenCode Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> File locations, fields and permissions</div><div data-field="when"><strong>Use for:</strong> Create an OpenCode Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://opencode.ai/docs/skills/">Official docs</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Standards and readable examples</th><td><div data-field="entry"><strong>Agent Skills specification</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Required fields</div><div data-field="when"><strong>Use for:</strong> Reuse steps in another tool</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://agentskills.io/specification">Standard</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How official plugins include Skills</div><div data-field="when"><strong>Use for:</strong> Share your own Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>skills</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Short examples for developers</div><div data-field="when"><strong>Use for:</strong> Compare ways to write steps</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/mattpocock/skills">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How a task splits into Skills</div><div data-field="when"><strong>Use for:</strong> Go beyond your first Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Indexes and prompt practice</th><td><div data-field="entry"><strong><code>awesome-claude-code</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Claude Code resources by task</div><div data-field="when"><strong>Use for:</strong> Find more examples</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/hesreallyhim/awesome-claude-code">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>prompt-eng-interactive-tutorial</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Compare prompt results</div><div data-field="when"><strong>Use for:</strong> Practice CLI-8</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/anthropics/prompt-eng-interactive-tutorial">Official GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Project tools</th><td><div data-field="entry"><strong><code>repomix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Bundle a project into one file</div><div data-field="when"><strong>Use for:</strong> Give an assistant several files to read</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/yamadashy/repomix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>openwiki</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Create project pages you can update</div><div data-field="when"><strong>Use for:</strong> Find information in a large project</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/langchain-ai/openwiki">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>

Optional · [Elephant–Goldfish](https://github.com/google/elephant-goldfish-model) ⭐⭐⭐⭐ (Apache-2.0). One assistant writes a draft. Another reads only the draft and its sources and flags unclear points. You decide what to change.

<small>Tool docs, projects and licenses checked · 2026-12-18 UTC</small>

<a id="-self-check-before-a3"></a>
<a id="a2-check"></a>

## ✅ Self-check before Stage 5

- [ ] I can tell a one-off request from a standing rule or a Skill I use when needed.
- [ ] The first notice gave no deadline time. The second said Friday at `10:00`. The presentation stayed at `14:00` on Saturday.

**If you also tried the handout**

- [ ] I checked that the assistant used the Skill, found the missing `handout.md` and left the files unchanged.
- [ ] When switching assistants, I know to check file names, permissions and how to enable the Skill.

For notices, the first two checks are enough. After the handout exercise, [go to Stage 5](../../stages/05-claude-code-ecosystem.en.md#handout-check) to see what happens once An adds the file. Follow Track A through 5.1–5.4 before A3.

<details markdown="1">
<summary>What if the assistant ignores my instructions?</summary>

- **Rules missed** — Check the file name and open folder, then start a new chat. If the list is long, move occasional tasks to a Skill.
- **Skill missing?** Check the folder and the capitalization of `SKILL.md`. Look at the two fields at the top. The `name` identifies the Skill. The `description` tells the assistant when to use it. Follow your tool’s setup instructions. Older Claude Code projects may still use `.claude/commands/`. Use a Skill here.
- **New assistant behaves differently** — Check which fields and permissions the new tool supports. If read-only access is unavailable, do each check yourself.
</details>

> **Safety tip** — Rules alone can't prevent mistakes. Set tool permissions first. Leave out passwords, keys and personal data. Read third-party Skills and scripts before use. Get approval before editing, committing, pushing, deploying or sending data.
