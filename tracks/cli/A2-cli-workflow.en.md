# B3 — Do you have to say it again every time?

> [繁體中文](./A2-cli-workflow.md) | [简体中文](./A2-cli-workflow.zh-Hans.md) | **English**

<a id="a2--make-cli-agents-follow-the-same-method-every-time"></a>
<a id="a2--do-i-have-to-repeat-the-rule-for-every-notice"></a>

> [← B2 Change code, run tests](code-and-test.en.md) · **Track B · Develop with a coding agent** · [Next: B4 Connect a tool](../../stages/05-claude-code-ecosystem.en.md)

<!-- freshness: canonical=tracks/cli/A2-cli-workflow.md; verified_on=2026-12-18; scope=cli-tools,skills,permissions,maintenance; max_age_days=90 -->

In B2, you told the assistant “run the tests when you finish.” Open a new chat tomorrow, and it has forgotten.

Now you **save those words in the project**. Rules you always use go in one file. Steps you use now and then go in another.

## 📌 Learning Goals

- Tell which instructions to say once and which to save.
- Save a rules file, and check that the assistant still knows the rules in a new chat.
- Turn “check before sharing” into a **Skill** that comes out only when you need it.
- Keep the same way of working when you switch to another assistant.

## 🚪 Entry Conditions

You finished [B2](code-and-test.en.md). All four test questions in `shopping-list` are green, and you have saved your work with Git.

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

About 45 minutes. Saving files is free. When you ask the assistant to do the work, it counts toward your plan’s usage. Stop when you run out.

</details>

## 🧩 Three Core Terms First

- **One-off prompt** is only for the task in front of you, such as “make it dinner for three tonight.”
- **Project instructions** are a file the assistant reads every time before it starts work, such as “run the tests after every change.”
- **Skill** works like a recipe card. You keep it put away and follow it only when you need it, such as “check before sharing.”

**How do you sort them?** Every time? Put it in the rules. Several steps, only now and then? Make it a Skill. Only today? Just say it.

## 📚 Required Reading

Read the line for your assistant. Where does the file go?

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="middle" /> **Claude Code:** [Rules](https://code.claude.com/docs/en/memory), [Skills](https://code.claude.com/docs/en/skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="middle" /> **Codex:** [Rules](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [Skills](https://learn.chatgpt.com/docs/build-skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="middle" /> **Grok Build (formerly Cursor):** [Rules](https://docs.grok.com/build/agents-window/rules), [Skills](https://docs.grok.com/build/agents-window/skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="middle" /> **GitHub Copilot:** [Rules in VS Code](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference), [rules in Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="middle" /> **OpenCode:** [Rules](https://opencode.ai/docs/instructions/), [Skills](https://opencode.ai/docs/skills/)
- **Google:** <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="middle" /> [Antigravity](https://antigravity.google/docs/customization-discovery/), <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="middle" /> [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/)

## 🛠 Hands-on Exercises

<a id="cli-5"></a>
<a id="hands-on-exercise-cli-5-make-a-minimal-project-rules-card"></a>
<a id="cli-5-try-one-rule-on-two-notices"></a>
<a id="cli-5-two-notices"></a>
### Exercise 1: Save the rules, then try a new chat

**① See which file name your assistant reads.**

<div class="reader-table-picker" align="center" markdown="1">

| Assistant | Rules file | Skill folder (for Exercise 2) |
|:---|:---|:---|
| <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="middle" /> Claude Code | `CLAUDE.md` | `.claude/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="middle" /> Codex | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="middle" /> Grok Build | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="middle" /> Copilot (VS Code) | `AGENTS.md` | `.github/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="middle" /> Copilot CLI | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="middle" /> OpenCode | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="middle" /> Antigravity | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="middle" /> Gemini CLI | `GEMINI.md` | `.agents/skills/` |

</div>

<small>File names and locations checked · 2026-12-22 UTC · Grok Build and Antigravity: official docs read, not tested</small>

**② Add the rules file.** Create that file inside `shopping-list` and paste this.

```markdown
# Project rules

1. Change only what I
   mention.
2. Leave the test file
   alone unless I ask
   for a new question.
3. After a change, run
   `python -m unittest`
4. If any test fails,
   stop and tell me
   which one.
5. Don't commit. Leave
   it for me to review.
```

If you normally type `python3`, change rule 3 to `python3` too.

**③ Close the chat and open a new one.** [Switch to a mode that can edit files](A1-cli-intro.en.md#switch-mode). Say only what you want today, and don’t repeat the rules.

```text
Make it dinner for
three tonight: use
4 tomatoes and 5 eggs.
```

**④ Compare the result.** Run `python shopping.py` yourself.

```text
Buy: tomato x 2
Buy: egg x 5
```

You have two good tomatoes at home, so buy two more. The eggs have expired, so buy all five.

**⑤ The right numbers aren’t enough.** Find the commands it ran in the chat, then run `git status --short`.

- [ ] It ran the tests on its own, without a reminder from you.
- [ ] The only file it changed is `shopping.py`. The new rules file shows `??` because you added it.
- [ ] It didn’t commit anything.

If one is missing, ask it “Which project rules did you read?” **If it says none, the file name or the folder is probably wrong.**

**⑥ Put the menu back and save the rules.** Replace `RULES_FILE` with your file name.

```bash
git restore shopping.py
git add RULES_FILE
git commit -m "Add project rules"
```

<details markdown="1">
<summary>How long should the rules be?</summary>

Try to start with five or fewer. The assistant reads them in every chat. If the list is too long, the important ones are easier to miss.

When the assistant makes the same mistake again, add a rule. When a rule hasn’t been needed for a long time, delete it. A new model is also a good time to [shorten them](../../stages/review-and-trim.en.md#trim).

**Rules are reminders, not locks.** For things that must be blocked, use permission settings. You practice that in [Shared by B and C](../../stages/harness-and-loop.en.md#boundaries).

</details>

<a id="cli-6"></a>
<a id="hands-on-exercise-cli-6-turn-a-repeated-review-into-a-skill"></a>
<a id="hands-on-exercise-cli-6-check-a-handout-link-with-a-skill"></a>
### Exercise 2: Turn “check before sharing” into a Skill

You want to send `shopping-list` to your family. Check three things first. Are all the files the README mentions there? Is there private information? Did you forget to commit a change?

You need these only now and then. **Make them a Skill.**

**① Add the Skill file.** Make its folder first. Replace `.agents/skills` with your place in the Exercise 1 table.

```bash
mkdir -p .agents/skills/share-check
```

Your file manager may hide this folder, so open it in an editor. Add `SKILL.md` inside, with the same capital and small letters.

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
   Are there changes
   not yet committed?

Write a result for each
check, with file names
and line numbers.
If one check fails or
couldn't be done, don't
say it's OK to share.
```

`name` must match the folder name. `description` tells the assistant **when to use it**. The clearer it is, the better the assistant picks the right time.

**② Save first, then break something on purpose.** Replace `YOUR_SKILL_FOLDER` with the one in the table.

```bash
git add YOUR_SKILL_FOLDER
git commit -m "Add share-check skill"
```

Open `README.txt`, add this line at the end and save. The folder has no such file.

```text
New menu? See menu.txt.
```

**③ Open a new chat and ask one question.** Don’t name the Skill yet. See whether the assistant uses it on its own.

```text
Can I share this folder
with my family now?
```

It should say **not yet**, and point out two things.

- Line 5 of `README.txt` mentions `menu.txt`, but there is no such file.
- `README.txt` has a change that isn’t committed yet.

**It didn’t use the Skill?** Say “Please check with share-check.” Still nothing? Check the folder name and `SKILL.md`.

**④ Fix it and ask again.** Run `git restore README.txt`, open a new chat and ask the same question. This time all three checks should pass.

**⑤ Try a time when it shouldn’t be used.** Ask “Why do I need to buy three eggs?” It should just answer, without running the check. **A well-written Skill is used when needed and left alone when not.**

<a id="cli-8"></a>
<a id="hands-on-exercise-cli-8-make-a-portable-prompt-comparison-card"></a>
### Exercise 3: Switch assistants, keep your way of working

When you switch tools, **the content can stay, but the file names and locations change**. Wording you can take with you is called a **portable prompt**.

Optional. Put the same rules and Skill where another assistant can read them, then repeat steps ③ and ④ of Exercise 2.

- Do both find the missing `menu.txt`?
- Do both leave the files alone?
- Which one needs more reminders from you?

Open one assistant at a time, so you can tell which one changed a file.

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
### What else would you like to learn?

- **You want to see a plan first.** [Exercise 3 in B5](A3-cli-production.en.md#plan-first) starts only after you agree to the plan.
- **You want the assistant to write messages in your own voice.** See the [optional exercise in Track A](../../branches/for-everyday-users.en.md#learn-from-source). A chat app is enough.<a id="style-practice"></a><a id="optional-make-a-reminder-sound-like-you"></a>
- **You wrote the rules, and it still doesn’t listen.** Go to [Shared by B and C](../../stages/harness-and-loop.en.md#harness) to add a check it can’t skip.

## 🎯 Curated Projects

Find your own tool first. Stars are this course’s ratings, not GitHub stars.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI tools and learning resources">
<table align="center">
<thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Sources</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Official project rules</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="middle" /> Codex <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Which file loads first</div><div data-field="when"><strong>Use for:</strong> Write rules for Codex</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://learn.chatgpt.com/docs/agent-configuration/agents-md">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="middle" /> Claude Code <code>CLAUDE.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> What belongs in a Skill</div><div data-field="when"><strong>Use for:</strong> Set standing rules for Claude Code</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/memory">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="middle" /> Gemini CLI <code>GEMINI.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Which folders the rules cover</div><div data-field="when"><strong>Use for:</strong> Give Gemini CLI project details</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://geminicli.com/docs/cli/gemini-md/">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="middle" /> OpenCode <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Which file loads if one is missing</div><div data-field="when"><strong>Use for:</strong> Set rules for OpenCode</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://opencode.ai/docs/instructions/">Official docs</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Official Skill docs</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="middle" /> Codex/ChatGPT Build skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Where and how to write SKILL.md</div><div data-field="when"><strong>Use for:</strong> Make your first Codex Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://learn.chatgpt.com/docs/build-skills">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="middle" /> Claude Code Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How to enable a Skill and limit access</div><div data-field="when"><strong>Use for:</strong> Create a Claude Code Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/skills">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="middle" /> Gemini CLI Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> What you approve at setup and use</div><div data-field="when"><strong>Use for:</strong> Manage Gemini CLI Skills</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://geminicli.com/docs/cli/using-agent-skills/">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="middle" /> OpenCode Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> File locations, fields and permissions</div><div data-field="when"><strong>Use for:</strong> Create an OpenCode Skill</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://opencode.ai/docs/skills/">Official docs</a></div></td></tr>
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
## ✅ Self-check before B4

- [ ] I can tell apart things I say once, rules for every time, and a Skill I use only when needed.
- [ ] In a new chat, the assistant ran the tests on its own without me repeating the rules.
- [ ] `share-check` found that `menu.txt` doesn’t exist, and it didn’t change any files.
- [ ] The rules file and the Skill are both saved in Git.

What if the recipe is in another folder? Can the assistant read it? Can you let it read only that one? Go to [B4](../../stages/05-claude-code-ecosystem.en.md) to connect it.

<details markdown="1">
<summary>The assistant didn’t follow the rules. Where do you look first?</summary>

- **It didn’t read the rules.** Check the file name, then see whether you opened the assistant in the `shopping-list` folder itself. After a fix, open a new chat.
- **It can’t find the Skill.** Check the folder, the capital letters in `SKILL.md`, and that both `---` lines are at the top.
- **It read them but didn’t follow them.** Are there too many rules, or do two of them conflict? Cut them down to five and try again.

</details>

> **Safety tip:** Before you use someone else’s Skill, read its `SKILL.md` and any programs that come with it. Rules files and Skills are shared with the project, so don’t put passwords or personal information in them.
