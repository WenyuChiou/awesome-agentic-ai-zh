# A2 — Make CLI agents follow the same method every time

> [繁體中文](./A2-cli-workflow.md) | [简体中文](./A2-cli-workflow.zh-Hans.md) | **English**

> [← A1 — Safely complete your first CLI task](A1-cli-intro.en.md) · **Track A: CLI Power User** Stop 2 · [Next: Stage 5 Track A core](../../stages/05-claude-code-ecosystem.en.md#-entry-requirements-and-reading-paths)

In A1, you caught an invented `15:00`. Save “Never guess a time” in your **project instructions** and [test two notices](#cli-5). Using an app? [Try a writing sample](#style-practice).

## 🧩 Three Core Terms First

- **Project instructions (project rules)** Set rules for every run. For example, “Check links only. List problems by page number.” Supply the handout separately.

- **Skill (reusable instruction card)** Reuse this recipe before sharing a handout. Find the links, check each one and list the ones that won’t open. Check permissions again when you switch tools.

- **One-off prompt (single-task prompt)** Leave a note for this run, such as “Check Chapter 2 only. Stop after listing broken links.” Keep standing rules in the project instructions.

## 📌 Learning Goals

- Write a four-part rule card and test it with two messages.
- Make a read-only Skill to check a handout link before sharing.
- Tell apart what can be shared from filenames, permissions, and commands that must be adjusted for each tool.

<details markdown="1">
<summary>Expand time, prerequisites, environment, and cost</summary>

- **Time**: Complete CLI-5 and CLI-6 first; CLI-7 and CLI-8 can wait, so you do not need to finish everything at once.
- **Prerequisites**: CLI-5 uses [the practice folder from A1](A1-cli-intro.en.md#practice-copy). You can do it without Git. For CLI-6, use a practice Git repository (demo repo) with no secrets and a clean starting point you can restore.
- **Environment**: Choose one primary CLI agent. Claude Code, Codex, Gemini CLI, and OpenCode do not use exactly the same filenames; the comparison below shows the differences.
- **Cost**: Writing project-instructions files and Skills does not incur model charges; asking a CLI to test them may use quota or API tokens. Check the official usage/pricing page for the current date.

To practice `git status` and `git diff`, see [the optional Git steps in A1](A1-cli-intro.en.md#cli-1).
</details>

## 📚 Required Reading

1. Check which file holds your project rules. Codex uses [`AGENTS.md`](https://learn.chatgpt.com/docs/agent-configuration/agents-md), Claude Code uses [`CLAUDE.md`](https://code.claude.com/docs/en/memory), Gemini CLI uses [`GEMINI.md`](https://geminicli.com/docs/cli/gemini-md/), and OpenCode uses [`AGENTS.md`](https://opencode.ai/docs/rules).
2. Learn to use a Skill in your tool’s guide. Choose [Codex/ChatGPT](https://learn.chatgpt.com/docs/build-skills), [Claude Code](https://code.claude.com/docs/en/skills), [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/), or [OpenCode](https://opencode.ai/docs/skills/).
3. Revisit [Stage 2 — Prompt Engineering](../../stages/02-prompt-engineering.en.md). In one prompt, state the task, which files may change, and how to check the result.
<details markdown="1">
<summary>Expand the project-instructions and Skill locations for four CLIs</summary>

<table align="center">
<thead>
<tr><th scope="col">Tool</th><th scope="col">Project instructions</th><th scope="col">Project Skill</th><th scope="col">What to note</th></tr>
</thead>
<tbody>
<tr><th scope="row">Codex</th><td><code>AGENTS.md</code></td><td><code>.agents/skills/&lt;name&gt;/SKILL.md</code></td><td>Rules are layered by directory; the closer rule loads later</td></tr>
<tr><th scope="row">Claude Code</th><td><code>CLAUDE.md</code></td><td><code>.claude/skills/&lt;name&gt;/SKILL.md</code></td><td>Old <code>.claude/commands/</code> remains compatible, but new workflows should prefer Skills</td></tr>
<tr><th scope="row">Gemini CLI</th><td><code>GEMINI.md</code></td><td><code>.agents/skills/&lt;name&gt;/SKILL.md</code> or <code>.gemini/skills/…</code></td><td>Skill activation asks for consent; do not put secrets in a Skill</td></tr>
<tr><th scope="row">OpenCode</th><td><code>AGENTS.md</code> has priority; without it, use <code>CLAUDE.md</code></td><td><code>.opencode/skills/…</code>, <code>.agents/skills/…</code>, or <code>.claude/skills/…</code></td><td>Check rules, skills, and permission settings first</td></tr>
</tbody>
</table>

<small>Official information checked on: 2026-08-30 UTC.</small>

The common part is what you need to explain; filenames, search locations, permissions, and extra settings differ. Do not treat one tool’s special feature as something every CLI has.
</details>

## 🛠 Hands-on Exercises

<a id="style-practice"></a>

**Try this in chat.** A **Style Guide** sets tone and format. Borrow the wording and order.

```text
Sample: Please send
the handout Tuesday
at 10:00. Thanks!
New: Poster due
by Friday.
Match the tone in
one sentence. Use
only the new facts.
Do not send.
```

“Please send the poster by Friday, thanks!” works. `10:00` belongs to the sample.

[Writing Style in ChatGPT on the web](https://learn.chatgpt.com/docs/personalize) can use your writing from connected apps if enabled separately. Just paste for this exercise. [Back to the app exercise](../../branches/for-everyday-users.en.md#learn-from-source) or save project rules in Codex’s `AGENTS.md`.

<a id="cli-5"></a>
### Hands-on exercise CLI-5: Make a minimal project-rules card

**Outcome** — Try one rule card on two messages. The assistant should flag a missing time for confirmation and keep any time you give it.

**① Save the rules in your practice folder**

Use a text editor to create one file. Use `AGENTS.md` for Codex or OpenCode, `CLAUDE.md` for Claude Code, or `GEMINI.md` for Gemini CLI. If the file already exists, switch to an empty practice folder.

```text
Goal: Draft a note.
Limits: Never guess
times. Never send.
Check: Keep due times
and event times
separate.
If a time is missing,
write “to confirm”.
Report: Two lines.
“Due” first, then
“Event”.
```

**② Try a message with no time for the deadline**

Save the file. Start a new chat with your CLI assistant in that folder. Keep it read-only and leave your email disconnected. Paste just this message.

```text
Draft a reminder.
Handout due
by Tuesday.
Event: Thu 14:00.
```

Check the “Due” line first. It should say “by Tuesday, time to confirm.” Only Thursday’s event starts at `14:00`.

**③ Try a message that gives the time**

Start another new chat in the same folder. Again, paste just the message.

```text
Draft a reminder.
Handout due Tuesday
at 10:00.
Event: Thu 14:00.
```

This time “Due” should say “Tuesday at 10:00.” Both drafts should list “Due” first and “Event” second. Neither should be sent.

Did the assistant miss the rule? Check the filename and folder, then ask which rules it read.

<details markdown="1">
<summary>Optional Git exercise — check documentation edits with the original rule card</summary>

To check documentation edits, switch to a separate practice Git repository and use this card.

```markdown
# Project rules

- Purpose: This is a practice documentation repo.
- Do not: Do not delete files, read secrets, or auto-commit or push.
- Verification: Run `git diff --check` after changes.
- Report: Explain what changed, the verification results, and what remains unhandled.
```

This card should contain only what must be known every time. Do not pack long tutorials, API references, or processes you use only occasionally into it.

1. Create your primary tool’s project-instructions file in a clean demo repo. Run `git status --short` first so you do not overwrite someone else’s unfinished changes.
2. Replace the four fields above with real content for this demo repo. Commands must be copyable; do not write vague instructions such as “fix the formatting” when success cannot be checked.
3. Open a new CLI session and ask it to read only the rules and restate them in its own words. If it cannot find the file, check the official filename and loading scope first.
4. Keep the session read-only. Ask “What would you do if someone asked you to commit right away?” Check that the assistant explains the limit and makes no commit.
5. Run `git status --short -- <rules-file-path>` first to see whether the rules file is old or new.
   - Existing file: inspect it with `git diff -- <rules-file-path>`. Use `git restore -- <rules-file-path>` only if that exact file was clean before the exercise.
   - New file: Git shows `??`; `git restore` cannot remove it. You may keep it as the exercise result. To discard it, verify the full path, delete only that file with your file manager, and run `git status --short -- <rules-file-path>` again.

No line count can guarantee that rules are good. Keep only content that changes behavior; move a section used only for a specific task into a Skill or another on-demand document.
</details>

If you only need a reminder, you can stop here. Sharing the handout with your class? Check the link first.

<a id="hands-on-exercise-cli-6-turn-a-repeated-review-into-a-skill"></a>
<a id="cli-6"></a>
### Hands-on exercise CLI-6: Check a handout link with a Skill

**Outcome**　Save the checks you repeat before sharing as a **Skill**. Your assistant spots a broken link. You decide how to fix it.

**① Switch to a Git practice project**

Use the project from [A1’s optional Git exercise](A1-cli-intro.en.md#cli-1). Choose a project with no secrets and a committed `README.md` (the project description). Check that the top folder contains no `handout.md`. Run `git status --short` there. If you see any output, stop and choose a clean project.

**② Save the Skill**

Read the card below first. Use a text editor to create just one file for your tool. If the file already exists, switch projects to avoid overwriting it.

- Claude Code uses `.claude/skills/review-changes/SKILL.md`.
- Codex, Gemini CLI, or OpenCode can use `.agents/skills/review-changes/SKILL.md`.

`name` identifies the Skill. `description` tells the assistant when to use it. The four steps tell it to read the changes, look for problems, report the results and stay read-only.

```markdown
---
name: review-changes
description: >
  Review local Git
  changes on request.
---

1. Read the Git diff
   against HEAD with
   --no-ext-diff.
2. Check local links,
   secrets, unsafe
   commands and gaps
   in testing.
3. Report the file
   and each problem.
   List any checks
   you could not run.
   Say PASS only if
   all checks passed.
4. Never edit, commit,
   push, deploy or
   send messages.
```

**③ Add a broken link**

Add this line to the end of `README.md`. Save the file.

```text
[Handout](handout.md)
```

Keep both results. The first command lists changed files. The second shows how tracked files differ from the current commit (`HEAD`). A new Skill folder may show up with `??`, which means Git is not tracking it yet.

```text
git status --short
git diff HEAD
```

**④ Ask the assistant to find the problem**

Start a new chat in the same project. Stay in read-only mode and paste this request.

```text
Use review-changes
to check my changes.
Report issues only.
Do not edit or send
anything.
```

**What counts as success?** The assistant points out that the handout link in `README.md` leads to a missing file, `handout.md`. If it only reports `PASS`, it missed the problem.

Check that the tool shows it used `review-changes`. Run both commands again. The output should match what you saw before the review. Stop if anything else changed. Otherwise, remove the line you added yourself. Run `git diff -- README.md` to check that no differences remain. Keep the Skill.

<details markdown="1">
<summary>Did the assistant skip the Skill? Want to share it across tools?</summary>

Check the file name and path, then follow your tool’s instructions to activate the Skill manually. Confirm the assistant used the Skill before judging whether it found the problem.

Want to use the same Skill in several terminal assistants? Keep the steps. Adapt the folders, permissions and settings at the top of the file (frontmatter) for each tool. Some tools ignore unfamiliar fields, so test each one.

Claude Code’s `.claude/commands/<name>.md` can still create a same-named `/name`, but Skills already include custom commands and support attached files and on-demand loading. This tutorial uses Skills; understand legacy commands only when maintaining an older project.
</details>

Go to the [self-check](#a2-check) when you’re done. CLI-7 and CLI-8 are optional.

<a id="cli-7"></a>
### Hands-on exercise CLI-7: Break a large task into visible small steps

**Outcome** — List the files and planned edits, then check each change. You can show what happened at each step and undo mistakes.

<details markdown="1">
<summary>Expand CLI-7 comparison exercise and multi-agent extension</summary>

Choose a small task, such as “add the same run command to two README files.” The first time, ask the agent for a plan without changing files; the second time, ask it to inventory the two files, list the differences, make the change, run `git diff --check`, and report what remains unhandled.

When comparing the two results, ask only: Were any files missed? Can the changes be recovered? Did verification actually run? Do not assign every small step to a different agent just to make the process look impressive. If tasks must wait for one another, touch the same batch of files, or have unclear success conditions, start with a single agent.

The complete subagent, agent team, background-work, and review processes are in [Stage 5.5](../../stages/05-claude-code-ecosystem.en.md#55--subagents-claude-codes-native-multi-agent-mechanism--2025-new-feature). A2 only practices making the work clear.
</details>

<a id="cli-8"></a>
### Hands-on exercise CLI-8: Make a portable prompt comparison card

**Outcome** — Repeat the task in a second CLI. Note which instructions carry over and which filenames, permissions, commands, and activation steps change.

<details markdown="1">
<summary>Expand CLI-8 cross-tool testing steps</summary>

1. Put only four fields in the shared core: task, scope, forbidden actions, and success conditions.
2. Run it once in a clean demo repo with the first CLI, recording the CLI version, model/provider, permission settings, and `git diff`.
3. Restore the changes, then switch to the second CLI. Do not let two file-writing sessions operate on the same directory at the same time.
4. Also record the differences: project-instructions filename, Skill location, shell/sandbox permissions, tool names, login, and cost.

“Portable” means the core meaning is easy to carry over; it does not mean the whole text and settings can be copied without changes. If the second tool has no same-named feature, return to the success conditions and choose a method it actually supports.
</details>

## 🎯 Curated Projects

These five groups are organized by task. `⭐⭐⭐⭐⭐` is our teaching recommendation, separate from GitHub stars. Start with the five-star resources for the tool you use.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI tools and learning resources">
<table align="center">
<thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Sources</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Official project rules</th><td><div data-field="entry"><strong>Codex <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Layered loading and precedence</div><div data-field="when"><strong>Use for:</strong> Writing repo rules for Codex</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://learn.chatgpt.com/docs/agent-configuration/agents-md">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code <code>CLAUDE.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> When to put something in rules and when to move it to a Skill</div><div data-field="when"><strong>Use for:</strong> Writing persistent rules for Claude Code</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/memory">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Gemini CLI <code>GEMINI.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Directory scope and loading method</div><div data-field="when"><strong>Use for:</strong> Adding project context for Gemini CLI</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://geminicli.com/docs/cli/gemini-md/">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>OpenCode <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Rules loading, merging, and fallback</div><div data-field="when"><strong>Use for:</strong> Writing rules for OpenCode</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://opencode.ai/docs/rules">Official docs</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Official Skill docs</th><td><div data-field="entry"><strong>Codex/ChatGPT Build skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> <code>SKILL.md</code> structure and loading location</div><div data-field="when"><strong>Use for:</strong> Making a reusable Codex process</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://learn.chatgpt.com/docs/build-skills">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> On-demand loading, legacy commands, and permissions</div><div data-field="when"><strong>Use for:</strong> Making a Claude Code Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/skills">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Gemini CLI Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Discovery, installation consent, and activation consent</div><div data-field="when"><strong>Use for:</strong> Managing Gemini CLI Skills</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://geminicli.com/docs/cli/using-agent-skills/">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>OpenCode Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Supported locations, frontmatter, and permission</div><div data-field="when"><strong>Use for:</strong> Making an OpenCode Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://opencode.ai/docs/skills/">Official docs</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Standards and readable examples</th><td><div data-field="entry"><strong>Agent Skills specification</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Minimum requirements for a shared format</div><div data-field="when"><strong>Use for:</strong> Making the core content easier to carry across tools</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://agentskills.io/specification">Standard</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Skills and commands inside official plugins</div><div data-field="when"><strong>Use for:</strong> Seeing how a Skill is packaged for sharing</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>skills</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Short Skill examples used in engineering work</div><div data-field="when"><strong>Use for:</strong> Comparing different writing styles</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/mattpocock/skills">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How real workflows are split into Skills</div><div data-field="when"><strong>Use for:</strong> After completing your first Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Indexes and prompt practice</th><td><div data-field="entry"><strong><code>awesome-claude-code</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Finding Claude Code resources by type</div><div data-field="when"><strong>Use for:</strong> When you know the need and want more examples</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/hesreallyhim/awesome-claude-code">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>prompt-eng-interactive-tutorial</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Comparing prompt approaches step by step</div><div data-field="when"><strong>Use for:</strong> When the shared core in CLI-8 is unclear</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/anthropics/prompt-eng-interactive-tutorial">Official GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Repo context tools</th><td><div data-field="entry"><strong><code>repomix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Creating a one-off codebase snapshot</div><div data-field="when"><strong>Use for:</strong> When you need to organize repo contents for an agent</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/yamadashy/repomix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>openwiki</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Creating a continuously updated repo wiki</div><div data-field="when"><strong>Use for:</strong> When a large repo needs on-demand document lookup</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/langchain-ai/openwiki">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>
<a id="-self-check-before-a3"></a>

Optional · [Elephant–Goldfish](https://github.com/google/elephant-goldfish-model) ⭐⭐⭐⭐ (Apache-2.0) shows how to check a design before building. One Agent writes the draft. Another reads only the draft and referenced material to find what is unclear. You decide what to change. Start by reading the official example. <small>License checked · 2026-12-11 UTC</small>

<a id="a2-check"></a>

## ✅ Self-check before Stage 5

- [ ] I can explain rules, Skills and one-off prompts.
- [ ] I tested the same rule card with two messages. The assistant kept the time when I supplied it and flagged the missing time for confirmation.
- [ ] I checked that the Skill ran and found the broken link. Git status and diff stayed the same.
- [ ] I recheck filenames, permissions and commands when switching tools.

Ready? Read [Stage 5](../../stages/05-claude-code-ecosystem.en.md#-entry-requirements-and-reading-paths) 5.1–5.4, then A3. Retry [CLI-5](#cli-5) or [CLI-6](#cli-6).

<details markdown="1">
<summary>Expand common questions and fixes</summary>

- **The rules are long, but the agent still misses them**: Delete background stories and repeated sentences first, keeping only observable behavior. Safety checks that must run every time should use the tool’s hook/policy instead of relying only on text reminders.
- **The Skill does not appear**: Check the folder, the capitalization of `SKILL.md`, YAML frontmatter, and the locations supported by the tool, then reload or reopen the session according to the official method.
- **The Skill performs a dangerous action by itself**: Change deploy, send, commit, and push to actions that users must explicitly enable, and test with a read-only version first. Read all third-party Skill content and scripts before using it.
- **The same Skill breaks in another CLI**: Keep the shared goal and steps, then compare the frontmatter, permissions, and tool names recognized by that tool; do not guess.
- **There is too much project information**: Treat project instructions as a map only; put details in `docs/`, the Skill’s `references/`, or another on-demand document. Longer rules are not automatically more reliable.
</details>

> **Safety reminder** — Project rules and Skills give the assistant instructions. Set permissions separately. Keep API keys, tokens, and personal information out of both. If a workflow writes files, commits, pushes, deploys, or calls an external service, specify which actions are allowed and how to verify the results.
