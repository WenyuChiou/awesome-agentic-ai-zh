# B2 — New chat. Why did the assistant forget?

> [繁體中文](./A2-cli-workflow.md) | [简体中文](./A2-cli-workflow.zh-Hans.md) | **English**

<a id="b2--do-i-have-to-explain-my-tracker-every-time"></a>
<a id="b3--do-you-have-to-say-it-again-every-time"></a>
<a id="a2--make-cli-agents-follow-the-same-method-every-time"></a>
<a id="a2--do-i-have-to-repeat-the-rule-for-every-notice"></a>

> [← B1 Plan it](A1-cli-intro.en.md) · **Track B · Use a coding agent** · [Next: B3 Connect tools](../../stages/05-claude-code-ecosystem.en.md)

<!-- freshness: canonical=tracks/cli/A2-cli-workflow.md; verified_on=2026-12-18; scope=cli-tools,skills,permissions,maintenance; max_age_days=90 -->

The draft still needs three things. The next day you open a new chat and ask for them, and the assistant counts Dan as free even though he never replied. You told it about that yesterday.

An assistant mostly sees what you say this time, the files it opens, and any rules it reads automatically. Claude Code also keeps some notes, but it decides what to write down. Here you’ll save the things worth remembering in files, then finish the draft.

## 📌 Learning goals

- Know what the assistant can see this time, and what you still need to give it.
- Save the agreements that always apply as one set of rules.
- Change one thing at a time, and go back a version if it breaks.
- Save your checking steps as a **Skill**, so one sentence is enough next time.

<a id="-entry-conditions"></a><a id="-three-core-terms-first"></a>
## 🚪 Entry requirements

Keep using the `dinner` folder from [B1](A1-cli-intro.en.md). It should have `plan.txt` and `index.html`. Joining halfway? [Download the dinner practice kit](../../examples/dinner/dinner.en.zip), unzip it, copy its `B1` folder to your desktop and rename it `dinner`.

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

About an hour. What you ask the assistant to do counts toward your plan’s usage.

</details>

## 🧩 Four core terms first

<p align="center"><img src="../../resources/ui/course/prompt.webp" width="26" height="26" align="absmiddle" alt=""> What you say now &nbsp; + &nbsp; <img src="../../resources/ui/course/reading.webp" width="26" height="26" align="absmiddle" alt=""> Rules &nbsp; + &nbsp; <img src="../../resources/ui/course/tools.webp" width="26" height="26" align="absmiddle" alt=""> Checking steps</p>

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>When</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">Here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" nowrap>Giving instructions</th><td><strong>Context</strong></td><td>Everything the assistant can see this time.</td><td>Picking out what it really needs is called <strong>context engineering</strong>.</td></tr>
<tr><td><strong>Project instructions</strong></td><td>Agreements that always apply. The assistant reads them in every new chat.</td><td>Such as “no reply doesn’t count as free”.</td></tr>
<tr><td><strong>Skill</strong></td><td>Like a recipe: steps you keep until you need them.</td><td>Here it checks the days and counts.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>Undoing</th><td><strong>Restore</strong></td><td>Going back when you don’t like a change.</td><td>For now, practice by copying files.</td></tr>
</tbody>
</table>
</div>

**Where should it go?** Ask yourself whether you’d have to say it again next time.

<table align="center">
<thead><tr><th scope="col">What you want to say</th><th scope="col">Where it goes</th></tr></thead>
<tbody>
<tr><td>Add a “Clear” button this time</td><td>Just say it. You need it once</td></tr>
<tr><td>No reply doesn’t count as free</td><td>Rules. It applies every time</td></tr>
<tr><td>The four things to check after a change</td><td>A Skill. Take it out when needed</td></tr>
</tbody>
</table>

## 📚 Required reading

Pick the assistant you use. Look up the name of its rules file and where it looks for Skills.

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude Code:** <a href="https://code.claude.com/docs/en/memory">rules</a>, <a href="https://code.claude.com/docs/en/skills">Skills</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> **Codex:** <a href="https://learn.chatgpt.com/docs/agent-configuration/agents-md">rules</a>, <a href="https://learn.chatgpt.com/docs/build-skills">Skills</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> **Grok Build (formerly Cursor):** <a href="https://docs.grok.com/build/agents-window/rules">rules</a>, <a href="https://docs.grok.com/build/agents-window/skills">Skills</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> **GitHub Copilot:** <a href="https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference">rules in VS Code</a>, <a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions">rules in Copilot CLI</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> **OpenCode:** <a href="https://opencode.ai/docs/instructions/">rules</a>, <a href="https://opencode.ai/docs/skills/">Skills</a>
- **Google:** <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <a href="https://antigravity.google/docs/customization-discovery/">Antigravity</a>, <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> <a href="https://geminicli.com/docs/cli/gemini-md/">Gemini CLI</a>

Hugging Face also has a free <a href="https://huggingface.co/learn/context-course/en/unit1/introduction">introduction to Skills</a> and <a href="https://huggingface.co/learn/context-course/en/unit1/building-skills">a first Skill to build</a>. The second one uses Python.

<a id="ledger-b2"></a>

## 🛠 Hands-on exercises

<a id="cli-5"></a>
<a id="hands-on-exercise-cli-5-make-a-minimal-project-rules-card"></a>
<a id="cli-5-try-one-rule-on-two-notices"></a>
<a id="cli-5-two-notices"></a>
### Exercise 1: Save the rules, then try a new chat

**① Find the file name your assistant reads.** For Codex it’s `dinner/AGENTS.md`. For Claude Code it’s `dinner/CLAUDE.md`.

<div class="reader-table-picker" align="center" markdown="1">

| Assistant | Rules file | Skills folder (for Exercise 3) |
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

**② Save these lines in the rules file.** It’s best to [ask the assistant](A1-cli-intro.en.md#switch-mode). Notepad often adds `.txt`, and then the file isn’t found.

```markdown
No reply doesn't
count as free. List
those names.
When two days tie,
list both and let me
choose.
Change only the one
thing I ask for.
```

**③ Open a new chat and quiz it first.**

```text
Don't edit files yet.
1. When two days tie,
   who decides?
2. How do you treat
   people who haven't
   replied?
3. Which file told you
   that?
```

Without any reminder, it should answer that you decide, and tell you it read that in the rules file.

<details markdown="1">
<summary>What if the new chat ignores the rule?</summary>

First check that `dinner` is the open folder, then compare the file name and place with the table. Some assistants only read new rules after you reopen the folder. You can also ask, “Which rules files did you read this time?” In Claude Code, type `/memory` to see its rules files and the notes it has kept.

<small><a href="https://code.claude.com/docs/en/memory">Claude Code docs</a> checked · 2026-12-31 UTC · Not tested</small>

</details>

<details markdown="1">
<summary>How long should the rules be?</summary>

Try to start with five or fewer. The assistant reads them in every chat. If the list is too long, the important ones are easier to miss.

When the assistant makes the same mistake again, add a rule. When a rule hasn’t been needed for a long time, delete it. A new model is also a good time to [shorten them](../../stages/review-and-trim.en.md#trim).

**Rules are reminders, not locks.** For things that must be blocked, use permission settings. You practice that in [Shared by B and C](../../stages/harness-and-loop.en.md#boundaries).

</details>

<a id="one-change"></a>
### Exercise 2: Finish the draft, one change at a time

**① Keep an old copy first.** Copy `index.html` and rename the copy `index-1.html`. Each time you finish one part, save another copy with the next number.

**② Start with saving.**

```text
Only edit index.html.
Do just one thing:
after a reload, keep
the replies I filled
in.
Also add a "Clear"
button.
```

Table empty? Fill in [B1’s replies](A1-cli-intro.en.md#dinner-first) first. Change a cell and reload. If it stays, change it back and move on.

**③ Next, handle ties.** Set Dan to free on Sunday only. Saturday and Sunday now both have **3**.

```text
Only edit index.html.
Do just one thing:
when two days tie,
mark both days.
```

**④ Last, the birthday guest.**

```text
Only edit index.html.
Do just one thing:
let me pick a friend
who must come.
Don't suggest days
when they're busy.
```

Pick Ann, and only **Saturday** should be left, because she’s busy on Sunday. Clear the choice, and both days are marked again.

<a class="aaz-live-demo" href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/en/examples/dinner/B2/index.html"><img src="../../examples/dinner/screens/B2.en.png" alt="Saturday and Sunday both have 3 friends free. Both are marked as best, and you choose. A menu below lets you pick someone who must come." width="560" /></a>

Compare it with <a href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/en/examples/dinner/B2/index.html">the finished page</a>. It doesn’t have to look the same.

**What if a change breaks it?** Delete the current `index.html`, copy the version before it, rename the copy `index.html` and reload. Try it once now, so it feels familiar later.

<details markdown="1">
<summary>Where are the replies saved?</summary>

In the browser on this computer. You won’t see them on another computer or in another browser, or after you clear your browsing data. To pass replies to someone else, you’ll use the file in B3.

</details>

<a id="shopping-skill"></a><a id="exercise-2-turn-check-before-sharing-into-a-skill"></a><a id="exercise-2-turn-the-shopping-routine-into-a-skill"></a>
### Exercise 3: Turn your checks into a Skill

You just checked three changes by hand. Write the steps down, and next time the assistant can follow them.

**① Make a folder.** Using the table in Exercise 1, add `check-dinner` inside your Skills folder. For Codex, the file goes in `dinner/.agents/skills/check-dinner/SKILL.md`. Can’t see folders that start with a dot? Ask the assistant to make it.

**② Save this as `SKILL.md`.**

```markdown
---
name: check-dinner
description: >-
  Use after changing
  the dinner page or
  the replies. Checks
  the days and counts.
---

Check only. No edits.

1. Count the replies
   yourself. How many
   are free each day?
2. Which days could we
   suggest? List ties.
3. Who hasn't replied?
4. How does this differ
   from the page?

Make a table: your
count and the page.
If you can't see the
page, ask me to paste
its numbers.
```

The `description` says **when to use it**. The assistant relies on it to decide whether to open the Skill.

**③ Open a new chat and try one sentence.** Don’t mention the Skill by name.

```text
I just changed the
dinner page.
Please check it.

Ann: Fri, Sat free
Jay: Sat, Sun free
Lily: Sat, Sun free
Dan: Sun free

The page shows Fri 1,
Sat 3, Sun 3.
```

Scroll up and look for `check-dinner` in the list of actions. Correct numbers alone don’t prove that it used the Skill. If it isn’t there, check the folder name and the two `---` lines, then ask for the Skill by name.

<a id="cli-8"></a><a id="hands-on-exercise-cli-6-check-a-handout-link-with-a-skill"></a><a id="hands-on-exercise-cli-8-make-a-portable-prompt-comparison-card"></a>
### Exercise 4: Switch assistants and take your setup along

Before you switch, look up where the other assistant keeps its rules file and Skills in the table in Exercise 1. If the places differ, put a copy in each. Then open the same `dinner` folder with it and ask the three questions from Exercise 1. The answers should match.

<details markdown="1">
<summary>Two assistants need different file names. Can I keep just one set of rules?</summary>

Write the rules in `AGENTS.md`. Since version 2.1.277, Claude Code reads `AGENTS.md` when there is no `CLAUDE.md`.

<small><a href="https://code.claude.com/docs/en/memory#agents-md">Official docs</a> checked · 2026-12-31 UTC · Not tested</small>

On an older version, or if you already have a `CLAUDE.md`, add this line to `CLAUDE.md` so it points there:

```text
@AGENTS.md
```

From then on, change only `AGENTS.md`, and both are up to date.

</details>

<a id="test-rules"></a><a id="exercise-2-turn-the-ledger-checks-into-a-skill"></a><a id="cli-6"></a><a id="hands-on-exercise-cli-6-turn-a-repeated-review-into-a-skill"></a><a id="cli-7"></a><a id="exercise-3-switch-assistants-keep-your-way-of-working"></a><a id="hands-on-exercise-cli-7-break-a-large-task-into-visible-small-steps"></a>
## 🧭 What else would you like to learn?

- **Copying files gets tedious.** You can [record each version with Git](shopping-list-lab.en.md#save-point) instead.
- **You want a Skill that checks files before you share them.** See the [optional GitHub practice](github-lab.en.md#share-check).
- **You want the assistant to write messages in your voice.** See [A3 on Track A](../personal/A3-save-the-method.en.md#skill-tone).<a id="style-practice"></a><a id="optional-make-a-reminder-sound-like-you"></a>
- **It still ignores a rule.** In the [chapter B and C share](../../stages/harness-and-loop.en.md#harness), you’ll add a check that runs every time.

## 📖 Want to know more? These are all free

Pick just one to start. For the paper, the abstract at the top is enough.

<table align="center">
<thead><tr><th scope="col">You might wonder</th><th scope="col">Try this</th></tr></thead>
<tbody>
<tr><th scope="row">What else does an assistant look at?</th><td>Course: <a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/12-context-engineering/README.md">Microsoft: Context Engineering</a><br>Includes a video. Start with “Types of Context”.</td></tr>
<tr><th scope="row">How do other people write Skills?</th><td>GitHub: <a href="https://github.com/anthropics/skills">anthropics/skills</a><br>Pick one and open its <code>SKILL.md</code>.</td></tr>
<tr><th scope="row">Are more rules always better?</th><td>Paper: <a href="https://arxiv.org/abs/2602.11988">Evaluating AGENTS.md</a><br>Success rates mostly didn’t rise, and costs went up by more than 20%.</td></tr>
</tbody>
</table>

<small>Checked · 2026-12-30 UTC</small>

## 🎯 Curated projects

Find your own tool first. Stars are this course’s ratings, not GitHub stars.

> **Safety tip:** Before you use someone else’s Skill, read its `SKILL.md` and any programs that come with it.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI tools and learning resources">
<table align="center">
<thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Sources</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Official project rules</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Which file loads first</div><div data-field="when"><strong>Use for:</strong> Writing rules for Codex</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://learn.chatgpt.com/docs/agent-configuration/agents-md">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code <code>CLAUDE.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> What belongs in a Skill</div><div data-field="when"><strong>Use for:</strong> Setting standing rules for Claude Code</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/memory">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI <code>GEMINI.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Which folders the rules cover</div><div data-field="when"><strong>Use for:</strong> Giving Gemini CLI project details</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://geminicli.com/docs/cli/gemini-md/">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Which file loads if one is missing</div><div data-field="when"><strong>Use for:</strong> Setting rules for OpenCode</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://opencode.ai/docs/instructions/">Official docs</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Official Skill docs</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex/ChatGPT Build skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Where and how to write SKILL.md</div><div data-field="when"><strong>Use for:</strong> Making your first Codex Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://learn.chatgpt.com/docs/build-skills">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How to enable a Skill and limit access</div><div data-field="when"><strong>Use for:</strong> Creating a Claude Code Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/skills">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> What you approve at setup and use</div><div data-field="when"><strong>Use for:</strong> Managing Gemini CLI Skills</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://geminicli.com/docs/cli/using-agent-skills/">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> File locations, fields and permissions</div><div data-field="when"><strong>Use for:</strong> Creating an OpenCode Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://opencode.ai/docs/skills/">Official docs</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Standards and readable examples</th><td><div data-field="entry"><strong>Agent Skills specification</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Required fields</div><div data-field="when"><strong>Use for:</strong> Reusing steps in another tool</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://agentskills.io/specification">Standard</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How official plugins include Skills</div><div data-field="when"><strong>Use for:</strong> Sharing your own Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>skills</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Short examples for developers</div><div data-field="when"><strong>Use for:</strong> Comparing ways to write steps</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/mattpocock/skills">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How a task splits into Skills</div><div data-field="when"><strong>Use for:</strong> Going beyond your first Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Indexes and prompt practice</th><td><div data-field="entry"><strong><code>awesome-claude-code</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Claude Code resources by task</div><div data-field="when"><strong>Use for:</strong> Finding more examples</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/hesreallyhim/awesome-claude-code">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>prompt-eng-interactive-tutorial</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Compare results from different prompts</div><div data-field="when"><strong>Use for:</strong> Writing clearer prompts</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/anthropics/prompt-eng-interactive-tutorial">Official GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Project tools</th><td><div data-field="entry"><strong><code>repomix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Bundle a project into one file</div><div data-field="when"><strong>Use for:</strong> Giving an assistant several files to read</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/yamadashy/repomix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>openwiki</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Create project pages you can update</div><div data-field="when"><strong>Use for:</strong> Finding information in a large project</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/langchain-ai/openwiki">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>

<small>Tool docs, projects and licenses checked · 2026-12-18 UTC</small>

<a id="-self-check-before-a3"></a>
<a id="a2-check"></a>
<a id="-self-check-before-stage-5"></a>
<a id="-self-check-before-b4"></a>
## ✅ Self-check before B3

- [ ] In a new chat, without a reminder, the assistant knows that no reply doesn’t count as free.
- [ ] Replies survive a reload, and both days are marked when they tie.
- [ ] When Ann must come, only Saturday is left.
- [ ] I went back to an earlier version once, and I can explain how rules and Skills differ.

This time you’re inviting about ten people. Do you still have to fill in every cell? In [B3](../../stages/05-claude-code-ecosystem.en.md), bring your friends’ replies in.
