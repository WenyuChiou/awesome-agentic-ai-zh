# B1 — You want your own tool. How do you tell an assistant?

> [繁體中文](./A1-cli-intro.md) | [简体中文](./A1-cli-intro.zh-Hans.md) | **English**

<a id="b1--change-one-line-how-do-you-undo-it-if-it-goes-wrong"></a>
<a id="a1--choose-a-cli-agent-and-safely-complete-your-first-small-task"></a>
<a id="a1--ask-for-one-edit-and-learn-to-undo-it"></a><a id="b1--build-your-first-expense-tracker-with-a-coding-agent"></a>

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

> <a href="../../stages/tools-and-skills.en.md">← Stage 3 Tools and skills</a> · **Track B · Use a coding agent** · [Next: B2](A2-cli-workflow.en.md)

You ask the group chat, “When can we have dinner?” Replies trickle in, and you scroll back to count which day suits the most people.

Would a small web page that counts for you help? The hard part is often saying what you want. Here a **coding agent** helps you think it through, then makes a first draft.

<a class="aaz-live-demo" href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/en/examples/dinner/B1/index.html"><img src="../../examples/dinner/screens/B1.en.png" alt="A draft of the dinner page. 1 friend is free on Friday, 3 on Saturday and 2 on Sunday. It suggests Saturday, and Dan hasn’t replied." width="560" /></a>

**Your draft may look like this.** <a href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/en/examples/dinner/B1/index.html">Try it</a>, then [start your own](#dinner-ask). No assistant yet? [Pick one](#choose-cli).

## 📌 Learning goals

- Say what you want so an assistant can follow it.
- Let it ask, then write a plan.
- Make a draft and check its numbers.
- Note what the draft is missing.

![B1 plan, B2 rules, B3 tools, B4 workflow, then the shared chapter, and B5 to finish.](../../resources/diagrams/dinner-roadmap.en.png)

Track B builds one dinner page. You make a draft here and hand it to a friend at B5.

<a id="-entry-conditions"></a>
## 🚪 Entry requirements

You need Stages 0–3, a computer and an assistant that opens folders. **No coding, no commands.** Only a phone? Try [Track A](../../branches/for-everyday-users.en.md).

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

- About 40 minutes the first time, not counting the time to install an assistant.
- Sign-in and usage limits depend on the assistant. You’ll have a dozen or so short exchanges, so if you pay by usage, check your balance first.
- The draft stays on your computer. Opening it in a browser is free and works offline.

</details>

<a id="do-only-this-for-now"></a>
<a id="choose-cli"></a>
<a id="choose-an-entry-point-from-what-you-already-have"></a>
<a id="where-do-you-usually-work"></a>
## 🧭 Where do you want to use it?

Use an assistant you already have if it opens folders and creates files.

<img src="../../resources/ui/course/developer.webp" width="28" height="28" alt="" align="absmiddle" /> **Desktop app or editor (recommended).** Try Codex in the [ChatGPT desktop app](https://learn.chatgpt.com/docs/app) or [Google Antigravity](https://antigravity.google/). In VS Code, use [GitHub Copilot](https://code.visualstudio.com/docs/agents/overview). [Grok Build](https://docs.grok.com/build) (formerly Cursor) works too.

<img src="../../resources/ui/course/terminal.webp" width="28" height="28" alt="" align="absmiddle" /> **Terminal (optional).** Prefer typing commands? Use a **command-line interface (CLI)** such as Claude Code, Codex CLI, OpenCode, Copilot CLI or Antigravity CLI.

<details markdown="1">
<summary>No tool yet? Pick by what you have</summary>

<table align="center">
<thead>
<tr><th scope="col">What you have</th><th scope="col">Which tool to try first</th></tr>
</thead>
<tbody>
<tr><th scope="row">Anthropic account or application programming interface (API) access</th><td><a href="https://code.claude.com/docs/en/quickstart"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code</a></td></tr>
<tr><th scope="row">ChatGPT or OpenAI API access</th><td><a href="https://learn.chatgpt.com/docs/codex/cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex</a></td></tr>
<tr><th scope="row">GitHub account</th><td><a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> GitHub Copilot</a>. First check that your plan includes it.</td></tr>
<tr><th scope="row">Personal Google account</th><td><a href="https://antigravity.google/product/antigravity-cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI</a><br>You can select <a href="https://antigravity.google/docs/models/">Gemini Helium</a> on Free, Plus, Google AI Pro or Ultra. Try the default High setting first.</td></tr>
<tr><th scope="row">Existing Gemini CLI access</th><td><a href="https://geminicli.com/docs/"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI</a><br>First check that your company’s Code Assist license, or your existing paid API key or Vertex AI setup, still works.</td></tr>
<tr><th scope="row">You want to pick a model provider yourself, or can’t get the accounts above</th><td><a href="https://opencode.ai/docs/">OpenCode</a>, <a href="https://goose-docs.ai/">goose</a>, <a href="https://aider.chat/docs/">Aider</a>, <a href="https://docs.pi.dev/latest">Pi</a></td></tr>
<tr><th scope="row">You want to run a model on your own computer</th><td><a href="https://ollama.com/">Ollama</a>. You also need one of the assistants above to edit files.</td></tr>
</tbody>
</table>

<small>[Eligible Google accounts](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals) · 2026-12-18 UTC · Helium 2026-12-20 UTC</small>
</details>

## 🧩 Five core terms first

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>When</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">Here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" nowrap>Before</th><td><strong>Coding agent</strong></td><td>An assistant that reads and writes files and runs programs on your computer.</td><td>It asks, then writes a draft.</td></tr>
<tr><td><strong>Requirement</strong></td><td>Who it’s for, their problem, and what counts as done.</td><td>Goes in <code>plan.txt</code> for later stops.</td></tr>
<tr><td><strong>Workspace</strong></td><td>The folder the assistant can use.</td><td>Use an empty <code>dinner</code> folder, not your whole desktop.</td></tr>
<tr><td><strong>Permission</strong></td><td>What it may do alone, and what it must ask about.</td><td>Allow edits once you agree on the plan.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>Building</th><td><strong>Prototype</strong></td><td>The simplest version you can try.</td><td>One web page. Check its counts.</td></tr>
</tbody>
</table>
</div>

## 📚 Required reading

Read your assistant’s part: how to open a folder and whether it asks before editing.

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude Code:** <a href="https://code.claude.com/docs/en/quickstart">Quickstart</a>, <a href="https://code.claude.com/docs/en/permission-modes">permission modes</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> **Codex:** <a href="https://learn.chatgpt.com/docs/app">Desktop app</a>, <a href="https://learn.chatgpt.com/docs/codex/cli">CLI quickstart and setup</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> **Grok Build (formerly Cursor):** <a href="https://docs.grok.com/build/agents-window/help/ai-features/agent">Agent modes</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> **GitHub Copilot:** <a href="https://code.visualstudio.com/docs/agents/run/review-code-edits">Review edits in VS Code</a>, <a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli">Copilot CLI</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> **OpenCode:** <a href="https://opencode.ai/docs/agents/">Built-in agents</a>
- **Google:** <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <a href="https://antigravity.google/docs/plan">Antigravity plan mode</a>, <a href="https://antigravity.google/docs/cli/modes/">Antigravity CLI modes</a>, <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> <a href="https://geminicli.com/docs/cli/plan-mode/">Gemini CLI plan mode</a>

## 🛠 Hands-on exercises

> **Safety tip:** Use made-up names. Keep passwords, keys and friends’ phone numbers out of the chat and folder.

<a id="dinner-ask"></a>
<a id="practice-copy"></a><a id="exercise-1-look-dont-edit"></a>
### Exercise 1: Say what you want, and let it ask you

If you just say “make me a dinner tool”, it has to guess. Try talking first.

**① Make an empty `dinner` folder on your desktop.** Open it with your assistant, usually with “Open Folder”.

**② Paste this.** You’re only talking for now, so set it to [look, don’t edit](#permission-modes).

```text
I want a small web
page that finds the
day when the most
friends are free
for dinner.

Don't write code yet.
Ask me 3 questions
first, one at a time.
```

**③ Answer for your own situation.** Your questions may differ.

<table align="center">
<thead><tr><th scope="col">It might ask</th><th scope="col">You could answer</th></tr></thead>
<tbody>
<tr><td>Who will use it?</td><td>Just me. I type in the replies.</td></tr>
<tr><td>Which days?</td><td>Friday, Saturday and Sunday.</td></tr>
<tr><td>What if someone hasn’t replied?</td><td>Not free. List them separately.</td></tr>
<tr><td>Save the data?</td><td>Not this time.</td></tr>
</tbody>
</table>

**Be clear about “no reply”.** If those people count as free, the page may pick another day.

**④ Ask it to write a plan.** This creates a file, so [allow edits](#switch-mode) first.

```text
Save what we agreed
in plan.txt.
Use four parts:
Who it's for
The problem
Not yet
Done when
Don't make the page
yet.
```

Read `plan.txt` and fix anything wrong. It may look like this.

```text
Who it's for: me
Problem: I scroll
through messages and
count who is free
Not yet: saving data,
letting friends
fill it in
Done when: I can see
how many are free
each day, with
no-replies listed
```

Without “not yet”, it may do too much at once.

<a id="dinner-first"></a>
<a id="cli-1"></a>
<a id="hands-on-cli-1-read-the-demo-repo-first-then-make-one-reversible-small-change"></a><a id="hands-on-cli-1-edit-one-line-and-restore-the-copy"></a><a id="exercise-2-change-one-line-then-undo-it"></a>
### Exercise 2: Make a draft and count it yourself

**① Ask it to follow the plan.**

```text
Follow plan.txt and
make a draft.
Use only one file,
index.html, that opens
in a browser.
No installs, and no
internet needed.
Say how to open it.
```

If it wants to install something, say no. You don’t need to understand the code.

**② Double-click `index.html`.** Fill in these replies.

<table align="center">
<thead><tr><th scope="col">Friend</th><th scope="col">Fri</th><th scope="col">Sat</th><th scope="col">Sun</th></tr></thead>
<tbody>
<tr><th scope="row">Ann</th><td>Free</td><td>Free</td><td>Busy</td></tr>
<tr><th scope="row">Jay</th><td>Busy</td><td>Free</td><td>Free</td></tr>
<tr><th scope="row">Lily</th><td>Busy</td><td>Free</td><td>Free</td></tr>
<tr><th scope="row">Dan</th><td>No reply</td><td>No reply</td><td>No reply</td></tr>
</tbody>
</table>

**③ Count it yourself first.** Friday has **1**, Saturday **3** and Sunday **2**, so it’s Saturday. Dan belongs under “no reply”. If the numbers match, the page is right, whatever it looks like.

**Different numbers?** Say what you counted and what you see, not just “it’s wrong”.

```text
I count 2 people for
Sunday: Jay and Lily.
The page says 3.
First explain why.
Then fix it.
```

<a id="dinner-change"></a>
<a id="ledger-b1"></a><a id="exercise-3-can-you-claim-dinner-too"></a>
### Exercise 3: Try a few things. What’s missing?

Only look for problems for now.

**① Dan can only make Sunday.** Change his three cells. Saturday and Sunday now both have **3**. Does the draft mark both?

**② Reload the page.** Are your changes still there?

**③ It’s Ann’s birthday, so she has to come.** Does the draft know?

**④ Write down what you saw.** Your list may differ.

```text
Don't change the page.
At the end of plan.txt
add "Still missing":

1. When two days tie,
   only one is marked
2. After a reload,
   my entries are gone
3. I can't say who
   must come
```

**Why not fix it now?** Change three things at once, and you can’t tell which one broke the page. In B2 you’ll change one at a time.

## 🌱 Try it with your own task

**Why not just run a poll?** Often a poll is enough. Build your own when you have conditions, like “the birthday guest must come”.

What else do you count by hand? Fill this in and redo Exercise 1.

```text
I often have to:
The annoying part:
Done when I see:
```

## 🔐 What can my assistant read and edit?

<a id="permission-modes"></a>
<details markdown="1">
<summary>How do I get the assistant to look without editing?</summary>

You only need the row for your assistant. In a terminal, type `cd` and a space, drag the `dinner` folder in, press Enter, then start the assistant.

| Assistant | Settings to try for this exercise |
|:---|:---|
| <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | `claude --permission-mode plan` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI | `codex --sandbox read-only --ask-for-approval never` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex in the ChatGPT app | Enter `/plan` for plan mode |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build | Choose **Ask** in the chat box, or `Shift+Tab` in a terminal |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot (VS Code) | Choose **Ask** as the agent |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | `Shift+Tab` to plan mode |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | `Shift+Tab` to **Plan** (`Tab` in 1.x) |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity app | Type `/plan` before your prompt |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI | `agy --mode=plan` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | `gemini --approval-mode=plan` |

<small>Settings checked · 2026-12-22 UTC</small>

</details>

<details markdown="1">
<summary>Does read-only have gaps too?</summary>

- **Claude Code**: `plan` blocks the file-editing tools, but the commands it runs while looking around may still change files. When it shows you a plan and asks whether to start, saying yes ends read-only mode.
- **Codex**: read-only blocks writing, but it can still read other folders.
- **OpenCode**: by default, it can read and write outside the workspace.
- **Codex in the ChatGPT app** and **Antigravity**: `/plan` asks it to suggest an approach before it edits. The [ChatGPT](https://learn.chatgpt.com/docs/reference/slash-commands) and [Antigravity](https://antigravity.google/docs/plan) docs do not say that it locks your files.

**Does opening one folder limit what the tool can read?** Check its permissions. Keep only sample files here. Leave out passwords and real data.

</details>

[Back to Exercise 1](#dinner-ask)

<a id="switch-mode"></a>
<details markdown="1">
<summary>How do I enable editing?</summary>

| Assistant | How to switch | Asks before it edits? |
|:---|:---|:---|
| <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | If it asks about a plan, press `Esc` first. Then `Shift+Tab` until you see `manual mode on` | Yes |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI | `/permissions`, then **Read Only** | Yes, despite its name. But one yes can cover several edits |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex in the ChatGPT app | Enter `/plan` again | No |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build | Choose **Agent** | No |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot (VS Code) | Choose **Agent** | No |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | `Shift+Tab` to normal mode, not Autopilot | Yes |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | `Shift+Tab` to **Build** | No |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity app | Leave out `/plan`. If it shows a plan, click **Proceed** | No |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI | Restart with `agy --mode=default` | Yes |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | `Shift+Tab` to Default | Yes |

</details>

<details markdown="1">
<summary>Want to start a new chat instead?</summary>

- Start Claude Code with `claude --permission-mode manual`.
- Start Codex CLI with `codex --sandbox read-only --ask-for-approval on-request`. This was checked against `codex --help` in 0.180.0.
- To make Antigravity CLI ask first every time you open it, enter `/config` and set **Agent Mode** to `default`.
- Grok Build starts from a new chat when you change modes. To carry on, copy its last answer first, switch, then paste the answer back.

</details>

[Back to writing the plan](#dinner-ask)

<a id="cli-2"></a>
<a id="hands-on-cli-2-make-sure-the-project-rules-are-read-correctly"></a>
<a id="cli-2-will-i-have-to-repeat-the-rule-next-time"></a>
<a id="cli-3"></a>
<a id="hands-on-cli-3-run-the-same-request-again-with-a-second-harness"></a>
<a id="cli-3-will-a-different-assistant-ask-me-before-editing"></a>
<a id="cli-4"></a>
<a id="hands-on-cli-4-observe-authentication-failure-with-fake-credentials"></a>
<a id="cli-4-im-signed-in-why-cant-i-edit-the-file"></a>
<a id="-stuck-see-which-kind-of-problem-it-is"></a>

<a id="-what-if-the-assistant-didnt-do-what-you-expected"></a>
## 🙋 Need help?

<details markdown="1">
<summary>Page won’t open, or something odd happened?</summary>

- **You see a lot of code.** You may have opened it in a text editor. Right-click the file, choose “Open with”, then pick your browser.
- **The page is blank, or a button does nothing.** Tell the assistant what you clicked and what you saw. Ask it to find the cause before it changes anything.
- **You changed it, but nothing looks different.** Reload the page, then check that you opened the `index.html` inside `dinner`.
- **You want friends to fill it in themselves.** This version can’t do that. They would open a separate copy, and you wouldn’t see their answers. Type them in yourself for now.
- **It says you’re not signed in.** Check your account, not the permissions.
- **It says writing isn’t allowed.** You may still be in a look-only mode. Switch to [a mode that can edit](#switch-mode). There’s no need to allow everything.
- **It built things you didn’t ask for.** Point it to “not yet” in `plan.txt` and ask it to remove the extras.
- **It wants to read another folder.** You can say no, then check that you opened only `dinner`.

</details>

## 📖 Want to know more? These are all free

Pick one. For the paper, the abstract is enough.

<table align="center">
<thead><tr><th scope="col">You might wonder</th><th scope="col">Try this</th></tr></thead>
<tbody>
<tr><th scope="row">How do I break a big job into small ones?</th><td>Course: <a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/07-planning-design/README.md">Microsoft: Planning Design</a><br>With a video. See “Task Decomposition”.</td></tr>
<tr><th scope="row">How complete can a requirement be?</th><td>GitHub: <a href="https://github.com/github/spec-kit">spec-kit</a><br>Writes the spec before the code. See its steps.</td></tr>
<tr><th scope="row">What if I leave something out?</th><td>Paper: <a href="https://arxiv.org/abs/2505.13360">What Prompts Don't Say</a><br>Models guessed about 40% of unwritten requirements.</td></tr>
</tbody>
</table>

<small>Checked · 2026-12-30 UTC</small>

## 🎯 Curated projects

To compare the assistants, see the [CLI agents guide](../../resources/cli-agents-guide.en.md).

Stars are this course’s ratings. A **sandbox** limits which files an assistant can touch.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Featured coding agents" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">Category</th><th scope="col">Project</th><th scope="col">Rating</th><th scope="col">Good for</th><th scope="col">Know first</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Official tools</th><td><a href="https://github.com/anthropics/claude-code"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You use Anthropic</td><td>Turn on approval prompts</td></tr>
<tr><td><a href="https://github.com/openai/codex"><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> codex</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You have a ChatGPT or OpenAI account</td><td>See whether it asks before editing</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> gemini-cli</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You already use Gemini CLI</td><td>Check sign-in and sandbox</td></tr>
<tr><td><a href="https://github.com/xai-org/grok-build"><img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> grok-build</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>You want Grok Build in a terminal</td><td>Start in a practice folder</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Assistants with a choice of providers</th><td><a href="https://github.com/anomalyco/opencode"><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> opencode</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You want to switch providers</td><td>Set rules and permissions separately</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose"><img class="aaz-brand-icon" src="../../resources/ui/brands/goose.svg" alt="" width="24" height="24" align="absmiddle" /> goose</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want terminal and desktop access</td><td>Enable only extensions you need</td></tr>
<tr><td><a href="https://github.com/Aider-AI/aider">aider</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You use Git to compare edits</td><td>Saves a Git version after every edit</td></tr>
<tr><td><a href="https://github.com/earendil-works/pi"><img class="aaz-brand-icon" src="../../resources/ui/brands/pi.svg" alt="" width="24" height="24" align="absmiddle" /> pi</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want extensions</td><td>No built-in sandbox</td></tr>
<tr><td><a href="https://github.com/NousResearch/hermes-agent"><img class="aaz-brand-icon" src="../../resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24" align="absmiddle" /> hermes-agent</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want AI in a chat app</td><td>Check each tool’s permissions</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Assistants inside an editor</th><td><a href="https://docs.grok.com/build"><img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You want to watch edits in your editor</td><td>Start with Ask, which won’t edit</td></tr>
<tr><td><a href="https://docs.github.com/en/copilot"><img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> GitHub Copilot</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You have a GitHub account</td><td>Agent edits files directly</td></tr>
</tbody>
</table>
</div>

<small>Tools and permissions checked · 2026-12-18 UTC</small>

<a id="a1-check"></a>

<a id="-self-check-before-a2"></a>

## ✅ Self-check before B2

- [ ] `plan.txt` has all four parts.
- [ ] I counted all three days, and the draft matched.
- [ ] People with no reply aren’t counted as free.
- [ ] I wrote down what’s still missing.

In a new chat tomorrow, will the assistant remember that “no reply” isn’t free? [B2](A2-cli-workflow.en.md) shows how to say it just once.
