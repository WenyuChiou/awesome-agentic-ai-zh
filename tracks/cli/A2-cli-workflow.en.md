# B2 — Do I have to explain my tracker every time?

> [繁體中文](./A2-cli-workflow.md) | [简体中文](./A2-cli-workflow.zh-Hans.md) | **English**

<a id="b3--do-you-have-to-say-it-again-every-time"></a>
<a id="a2--make-cli-agents-follow-the-same-method-every-time"></a>
<a id="a2--do-i-have-to-repeat-the-rule-for-every-notice"></a>

> [← B1 Edit the tracker](A1-cli-intro.en.md) · **Track B · Use a coding agent** · [Next: B3 Import statements](../../stages/05-claude-code-ecosystem.en.md)

<!-- freshness: canonical=tracks/cli/A2-cli-workflow.md; verified_on=2026-12-18; scope=cli-tools,skills,permissions,maintenance; max_age_days=90 -->

In B1 you picked expenses to claim. Now imagine spending 300 on a book and getting 100 back. How can the page show that you spent only 200? Will you have to explain refunds to the assistant every time it edits the page?

## 📌 Learning goals

- Separate today’s request from ongoing rules.
- Add categories and refunds and check net spending.
- Save the checks as a **Skill** and try it in a new chat.
- Find out what a shared skill reads and runs.

<a id="-entry-conditions"></a>
## 🚪 Entry requirements

Use your [B1](A1-cli-intro.en.md) tracker. Joining here? Copy `B1/index.html` into an empty folder. We call your working copy `work`. Check breakfast and lunch again for a claim of 210.

[Download Daybook](../../examples/ledger/ledger.en.zip) · [Which version?](../../examples/ledger/README.en.md)

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

About 45 minutes. Saving files is free. When you ask the assistant to do the work, it counts toward your plan’s usage. Stop when you run out.

</details>

## 🧩 Three core terms first

<p align="center"><img src="../../resources/ui/course/prompt.webp" width="26" height="26" align="absmiddle" alt=""> One request &nbsp; → &nbsp; <img src="../../resources/ui/course/reading.webp" width="26" height="26" align="absmiddle" alt=""> Rules &nbsp; → &nbsp; <img src="../../resources/ui/course/tools.webp" width="26" height="26" align="absmiddle" alt=""> Steps</p>

- **One-off Prompt** for a single change, such as adding categories.
- **Project Instructions** give ongoing rules. Use negative amounts for refunds and Taiwan dollars for examples.
- **Skill** works like a recipe. Save the steps and use it when you need it.

## 📚 Required reading

**Want to see an example first?** Open [Anthropic’s examples](https://github.com/anthropics/skills), pick a folder under `skills` and read `SKILL.md`. Look at `description` to see when it applies. Check which files it reads and which scripts it runs. Before installing, find out why it needs any uploads or extra permissions.

Compare how [Superpowers](https://github.com/obra/superpowers) breaks up work and how [Matt Pocock’s Skills](https://github.com/mattpocock/skills) guide the assistant to ask questions. Borrow one idea for Exercise 2. Ask when information is missing. Hugging Face offers a free [Skills introduction](https://huggingface.co/learn/context-course/en/unit1/introduction) and a [first Skill walkthrough](https://huggingface.co/learn/context-course/en/unit1/building-skills).

Pick the assistant you use. Look up the name of its instructions file and where it looks for Skills.

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude Code:** [Rules](https://code.claude.com/docs/en/memory), [Skills](https://code.claude.com/docs/en/skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> **Codex:** [Rules](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [Skills](https://learn.chatgpt.com/docs/build-skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> **Grok Build (formerly Cursor):** [Rules](https://docs.grok.com/build/agents-window/rules), [Skills](https://docs.grok.com/build/agents-window/skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> **GitHub Copilot:** [Rules in VS Code](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference), [rules in Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> **OpenCode:** [Rules](https://opencode.ai/docs/instructions/), [Skills](https://opencode.ai/docs/skills/)
- **Google:** <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> [Antigravity](https://antigravity.google/docs/customization-discovery/), <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/)

See an example Skill folder in the [Agent Skills overview](https://agentskills.io/home).

<a id="ledger-b2"></a>

## 🛠 Hands-on exercises

<a id="cli-5"></a>
<a id="hands-on-exercise-cli-5-make-a-minimal-project-rules-card"></a>
<a id="cli-5-try-one-rule-on-two-notices"></a>
<a id="cli-5-two-notices"></a>
### Exercise 1: Save the rules, then try a new chat

**① Find your assistant below.** For example, Codex looks for `work/AGENTS.md`. For Claude Code, use `work/CLAUDE.md`.

<div class="reader-table-picker" align="center" markdown="1">

| Assistant | Rules file | Skill folder (for Exercise 2) |
|:---|:---|:---|
| <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | `CLAUDE.md` | `.claude/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot (VS Code) | `AGENTS.md` | `.github/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | `GEMINI.md` | `.agents/skills/` |

</div>

<small>File names and locations checked · 2026-12-22 UTC · Grok Build and Antigravity: official docs read, not tested</small>

**② Save these two lines in the instructions file.** You can add them yourself or [let the assistant edit the file](A1-cli-intro.en.md#switch-mode). Keep any existing instructions.

```markdown
Use Taiwan dollars.
Record refunds as
negative amounts.
Keep the bills intact.
```

**③ Ask for refunds and categories in a new chat.**

```text
Only edit index.html.
Add food, books,
travel and unsorted
categories.
Allow refunds. Load
five January entries:
the meals, a book
(300) and a refund
(100).
Mark only breakfast
and lunch as claims.
```

Put both entries under Books. The book cost 200 after the refund. With meals, **net spending is 560 and claims are 210**. Got 760? Check the sign on the refund.

![A negative refund offsets part of the book purchase alongside three meals](../../examples/ledger/screens/B2.en.png)

<details markdown="1">
<summary>What if the new chat ignores the rule?</summary>

Check that you opened `work`. Compare the file name and location with the table. Some assistants need you to reopen the project before they pick up a change.

</details>

<details markdown="1">
<summary>How long should the rules be?</summary>

Try to start with five or fewer. The assistant reads them in every chat. If the list is too long, the important ones are easier to miss.

When the assistant makes the same mistake again, add a rule. When a rule hasn’t been needed for a long time, delete it. A new model is also a good time to [shorten them](../../stages/review-and-trim.en.md#trim).

**Rules are reminders, not locks.** For things that must be blocked, use permission settings. You practice that in [Shared by B and C](../../stages/harness-and-loop.en.md#boundaries).

</details>

<a id="shopping-skill"></a><a id="exercise-2-turn-check-before-sharing-into-a-skill"></a><a id="exercise-2-turn-the-shopping-routine-into-a-skill"></a>
### Exercise 2: Turn the ledger checks into a Skill

Give the assistant the page and sample statements. Keep real statements elsewhere. Choosing the right information for a task is part of **Context Engineering**.

Read `check-ledger/SKILL.md` in the kit. Copy the whole `check-ledger` folder to the location above. Folders starting with a dot may be hidden. If missing, ask the agent to create them under `work`. For Codex, look for `work/.agents/skills/check-ledger/SKILL.md`.

Add a check of your own, such as “Unchecking lunch must leave spending unchanged.” Then try a new chat.

```text
I changed the tracker.
Check the refunds and
claims in the sample.
Which checks did you
run? What do I still
need to try myself?
```

Look for `check-ledger` in the activity log. A correct total alone does not prove the skill ran. If your tool cannot load skills, paste the steps. **The page calculates totals. The skill tells the assistant how to check them.**

The next two optional exercises use a separate B1 shopping-list copy to check code changes. For the ledger, continue to exercise 3.

<a id="test-rules"></a>
<details markdown="1">
<summary>Optional · How can the assistant run tests after a code change?</summary>

After the Git exercise and the expiry fix in B4, add these five rules to the instructions file. They apply when you ask for a code change.

```markdown
# Project rules

1. Change only what I
   mention.
2. Leave the test file
   alone unless I ask
   for a new question.
3. After a change, run
   python -m unittest
4. If any test fails,
   stop and tell me
   which one.
5. Don't commit. Leave
   it for my review.
```

In a practice copy, ask it to change the built-in recipe to 4 tomatoes and 5 eggs. Expect 2 tomatoes and 5 eggs on the list. Check the log for a test run, then put the original quantities back.

</details>

<a id="cli-6"></a>
<a id="hands-on-exercise-cli-6-turn-a-repeated-review-into-a-skill"></a>
<a id="hands-on-exercise-cli-6-check-a-handout-link-with-a-skill"></a>

<details markdown="1">
<summary>Optional · Once you use Git, try a Skill that checks a folder before you share it</summary>

After [the Git exercise in B4](shopping-list-lab.en.md#save-point), start with a clean working tree and try `share-check`.

**① Create `share-check/SKILL.md`.** Find your assistant’s Skills path in the table. Create any missing folders, then add a `share-check` folder. Open it and save the text below as `SKILL.md`.

```markdown
---
name: share-check
description: >-
  Use before sharing
  the project. Checks
  for missing files and
  private information.
---

Read only. Don't edit
or upload anything.

1. Read README.txt.
   Is every file it
   mentions in this
   folder?
2. Look for passwords,
   phone numbers and
   addresses.
3. Run
   git status --short
   Which edits are
   still uncommitted?

Write a result for each
check, with file names
and line numbers.
If one check fails or
couldn't be done, don't
say it's OK to share.
```

`name` must match the folder name. `description` tells the assistant **when to use the Skill**.

**② Commit just this Skill.** Replace `.agents/skills/` with your assistant’s path if it differs.

```bash
git add .agents/skills/share-check/SKILL.md
git commit -m "Add share-check skill"
```

Can the assistant spot a missing file? Save this line at the end of `README.txt` without committing it.

```text
Menus are in menu.txt.
```

**③ Open a new chat and ask one question.** Don’t name the Skill yet. See whether the assistant uses it on its own.

```text
Can I share this
folder with my family?
```

It should say **not yet**, and point out two things.

- Line 5 of `README.txt` mentions `menu.txt`, but there is no such file.
- `README.txt` has a change that isn’t committed yet.

**Did it use the Skill?** Look for `share-check` or a read of `SKILL.md` in the log. No record? It’s unverified. Check the path and both `---` lines, then try naming the Skill.

**④ Try again.** After `git restore README.txt`, ask the same question in a new chat. All three checks should pass.

</details>

<a id="cli-8"></a>
<a id="hands-on-exercise-cli-8-make-a-portable-prompt-comparison-card"></a>
### Exercise 3: Switch assistants, keep your way of working

A **portable prompt** works across assistants. File names and locations may differ.

Try the same request with another assistant. What happens to the 300 book purchase after a refund of 100? Does it wrongly report 400?

<details markdown="1">
<summary>Two tools read different file names. How do you keep just one copy?</summary>

Write the rules in `AGENTS.md`, and put a single line in the other file that points to it. For Claude Code, for example, write this line in `CLAUDE.md`:

```text
@AGENTS.md
```

From then on, change only `AGENTS.md`, and both are up to date.

</details>

<a id="cli-7"></a>
<a id="hands-on-exercise-cli-7-break-a-large-task-into-visible-small-steps"></a>
## 🧭 What else would you like to learn?

- **You want to see a plan first.** [Exercise 3 in B5](A3-cli-production.en.md#plan-first) starts only after you agree to the plan.
- **You want the assistant to write messages in your own voice.** See the [optional exercise in Track A](../../branches/for-everyday-users.en.md#learn-from-source). A chat app is enough.<a id="style-practice"></a><a id="optional-make-a-reminder-sound-like-you"></a>
- **You wrote the rules, and it still doesn’t listen.** Go to [Shared by B and C](../../stages/harness-and-loop.en.md#harness) to add a check it can’t skip.

## 🎯 Curated projects

Find your own tool first. Stars are this course’s ratings, not GitHub stars.

> **Safety tip:** Before you use someone else’s Skill, read its `SKILL.md` and any programs that come with it.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI tools and learning resources">
<table align="center">
<thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Sources</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Official project rules</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Which file loads first</div><div data-field="when"><strong>Use for:</strong> Write rules for Codex</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://learn.chatgpt.com/docs/agent-configuration/agents-md">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code <code>CLAUDE.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> What belongs in a Skill</div><div data-field="when"><strong>Use for:</strong> Set standing rules for Claude Code</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/memory">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI <code>GEMINI.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Which folders the rules cover</div><div data-field="when"><strong>Use for:</strong> Give Gemini CLI project details</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://geminicli.com/docs/cli/gemini-md/">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Which file loads if one is missing</div><div data-field="when"><strong>Use for:</strong> Set rules for OpenCode</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://opencode.ai/docs/instructions/">Official docs</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Official Skill docs</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex/ChatGPT Build skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Where and how to write SKILL.md</div><div data-field="when"><strong>Use for:</strong> Make your first Codex Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://learn.chatgpt.com/docs/build-skills">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How to enable a Skill and limit access</div><div data-field="when"><strong>Use for:</strong> Create a Claude Code Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/skills">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> What you approve at setup and use</div><div data-field="when"><strong>Use for:</strong> Manage Gemini CLI Skills</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://geminicli.com/docs/cli/using-agent-skills/">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> File locations, fields and permissions</div><div data-field="when"><strong>Use for:</strong> Create an OpenCode Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://opencode.ai/docs/skills/">Official docs</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Standards and readable examples</th><td><div data-field="entry"><strong>Agent Skills specification</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Required fields</div><div data-field="when"><strong>Use for:</strong> Reuse steps in another tool</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://agentskills.io/specification">Standard</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How official plugins include Skills</div><div data-field="when"><strong>Use for:</strong> Share your own Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>skills</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Short examples for developers</div><div data-field="when"><strong>Use for:</strong> Compare ways to write steps</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/mattpocock/skills">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How a task splits into Skills</div><div data-field="when"><strong>Use for:</strong> Go beyond your first Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Indexes and prompt practice</th><td><div data-field="entry"><strong><code>awesome-claude-code</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Claude Code resources by task</div><div data-field="when"><strong>Use for:</strong> Find more examples</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/hesreallyhim/awesome-claude-code">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>prompt-eng-interactive-tutorial</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Compare prompt results</div><div data-field="when"><strong>Use for:</strong> Exercise 3</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/anthropics/prompt-eng-interactive-tutorial">Official GitHub repo</a></div></td></tr>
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
<a id="-self-check-before-stage-5"></a>
<a id="-self-check-before-b4"></a>
## ✅ Self-check before B3

- [ ] I know why the refund is −100 and can verify 560 and 210.
- [ ] I can tell rules from a skill and know where to look for evidence.

What if you have a hundred entries? [B3](../../stages/05-claude-code-ecosystem.en.md) adds statement imports.
