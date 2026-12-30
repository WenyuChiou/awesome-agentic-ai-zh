# B1 — Build your first expense tracker with a coding agent

> [繁體中文](./A1-cli-intro.md) | [简体中文](./A1-cli-intro.zh-Hans.md) | **English**

<a id="b1--change-one-line-how-do-you-undo-it-if-it-goes-wrong"></a>
<a id="a1--choose-a-cli-agent-and-safely-complete-your-first-small-task"></a>
<a id="a1--ask-for-one-edit-and-learn-to-undo-it"></a>

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

> <a href="../../stages/tools-and-skills.en.md">← Stage 3 Tools and skills</a> · **Track B · Use a coding agent** · [Next: B2](A2-cli-workflow.en.md)

In [Stage 3](../../stages/tools-and-skills.en.md), you asked for a shopping list. A friend sends you the project. Which file would you open first?

A **Coding Agent** can read files you share, explain the code and edit it. Try one reversible change in the shopping project. Then add a feature to your expense tracker.

[Get the practice folder](#practice-copy) · [Choose an assistant](#choose-cli) · [Start the tracker](#ledger-b1)

## 📌 Learning goals

- Ask what each file does.
- Check the proposed fix before allowing one edit.
- Compare the file before and after.
- Add reimbursements to a tracker and check both totals.

## 🚪 Entry requirements

After Stages 0–3, you’ll need a computer and an assistant that opens folders. **With a desktop app, you can skip installing Python and typing commands.** Just a phone or chat app? Try [Track A](../../branches/for-everyday-users.en.md).

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

- About 30 minutes the first time, not counting the time to install an assistant.
- Sign-in and usage limits depend on the assistant you use. This stop takes only a few short chats. If you pay by usage, check your remaining credit first.
- If both the assistant and the model run on your own computer, there are no cloud fees.

</details>

<a id="do-only-this-for-now"></a>
<a id="choose-cli"></a>
<a id="choose-an-entry-point-from-what-you-already-have"></a>
<a id="where-do-you-usually-work"></a>
## 🧭 Where do you want to use it?

Use any assistant that can open your folder. A chat app’s **code interpreter** can run code but may have no access to files on your computer.

<img src="../../resources/ui/course/developer.webp" width="28" height="28" alt="" align="absmiddle" /> **Desktop app or editor.** Try Codex in the [ChatGPT desktop app](https://learn.chatgpt.com/docs/app) or [Google Antigravity](https://antigravity.google/). Already use VS Code? Try [GitHub Copilot](https://code.visualstudio.com/docs/agents/overview). [Grok Build](https://docs.grok.com/build) (formerly Cursor) works too.

An **integrated development environment (IDE)** lets you open files, write code and run it in one place.

<img src="../../resources/ui/course/terminal.webp" width="28" height="28" alt="" align="absmiddle" /> **Terminal (optional).** Prefer typing commands? Use a **command-line interface (CLI)** such as Claude Code, Codex CLI, OpenCode, Copilot CLI or Antigravity CLI.

## 🧩 Five core terms first

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">When you use it</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">How you use it here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Before the work</th><td><strong>Coding agent</strong></td><td>An assistant that reads and edits files and runs commands.</td><td>Ask it to explain the program.</td></tr>
<tr><td><strong>Workspace</strong></td><td>The folder you open for this task.</td><td>Open only <code>shopping-list</code>.</td></tr>
<tr><td><strong>Read-only</strong></td><td>Allows reading but blocks writes.</td><td>Check the file names first.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">After the edit</th><td><strong>Diff</strong></td><td>A comparison of two versions.</td><td>Which line changed?</td></tr>
<tr><td><strong>Restore</strong></td><td>Put the original file back.</td><td>Use the copy in your zip file.</td></tr>
</tbody>
</table>
</div>

## 📚 Required reading

Does your assistant ask before editing?

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude Code:** [Quickstart](https://code.claude.com/docs/en/quickstart), [permission modes](https://code.claude.com/docs/en/permission-modes)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> **Codex:** [CLI quickstart and setup](https://learn.chatgpt.com/docs/codex/cli)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> **Grok Build:** [Agent modes](https://docs.grok.com/build/agents-window/help/ai-features/agent)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> **GitHub Copilot:** [Review edits in VS Code](https://code.visualstudio.com/docs/agents/run/review-code-edits), [Copilot CLI](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> **OpenCode:** [Built-in agents](https://opencode.ai/docs/agents/)
- **Google:** <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> [Antigravity CLI modes](https://antigravity.google/docs/cli/modes/), <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> [Gemini CLI plan mode](https://geminicli.com/docs/cli/plan-mode/)

<details markdown="1">
<summary>No tool yet, or none of these accounts? Pick by what you have</summary>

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

## 🛠 Hands-on exercises

> **Safety tip:** Don’t paste passwords, keys or login details into chats or save them in the project.

<a id="practice-copy"></a>
### Exercise 1: Look, don’t edit

**① Download [shopping-list.en.zip](../../examples/shopping-list/shopping-list.en.zip).** Unzip it and keep the zip file for later.

**② Open `shopping-list`.** Choose “Open Folder” in the app or editor. If you see another folder with the same name, open that one. These files make up a **project**.

- `README.txt` has the instructions. Start here.
- `shopping.py` makes the shopping list.
- `test_shopping.py` checks the results. Leave it for later.

Try **read-only** first. **Plan mode** may allow edits. Decline requests to open other folders. [Permissions](#permission-modes)

**③ Paste this into the chat.**

```text
I'm making tomato and
egg stir-fry. I need
a shopping list.
Which file should I
read first? What does
each file do?

Do the file names in
README.txt match the
ones in this folder?
If not, quote the line
and give its number.
Don't edit files yet.
Don't run the program.
```

Check **line 4** of `README.txt`. `shoping.py` is missing a p. The file is `shopping.py`. No need to run it.

<a id="cli-1"></a>
<a id="hands-on-cli-1-read-the-demo-repo-first-then-make-one-reversible-small-change"></a>
<a id="hands-on-cli-1-edit-one-line-and-restore-the-copy"></a>
### Exercise 2: Change one line, then undo it

**① Keep the zip file before you [enable edits](#switch-mode).** Some tools edit immediately.

**② Ask for the fix.**

```text
Fix the file name on
line 4 of README.txt.
Change nothing else.
Show the line before
and after the edit.
```

**③ Check the edits.** Only line 4 of `README.txt` should change, to `python shopping.py`.

**④ Restore** only `README.txt` from the zip file. Check for `shoping.py` again. Restoring a file cannot undo a command. Finally, correct line 4 again to `python shopping.py`.

<a id="ledger-b1"></a>

### Exercise 3: Can you claim dinner too?

[Download Daybook](../../examples/ledger/ledger.en.zip) · [Which version?](../../examples/ledger/README.en.md)

Remember the [three meals in Stage 0](../../stages/00-foundations.en.md#expense-practice)? The page adds up your spending. How much can you claim for the trip?

Extract the ZIP and open `work/index.html` in your browser. Add, edit and delete an entry. Reload to reset the example. Open **only** `work` in your coding agent and try this.

```text
What would you change?
Only edit index.html.
Let me mark expenses
I can claim. Show both
spending and claims.
Keep existing features.
```

Once the plan looks right, let it edit. Reopen the page. Claim breakfast (80) and lunch (130), leaving dinner (150) out. Uncheck lunch. Spending stays at **360** while claims fall from **210** to **80**.

![Breakfast and lunch account for 210 of the 360 spent](../../examples/ledger/screens/B1.en.png)

Compare with `B1/index.html`. The design can differ, but the totals should match. Use fictional data only. Reloading resets the page. The offline page costs nothing to run.

## 🔐 What can my assistant read and edit?

<a id="permission-modes"></a>
<details markdown="1">
<summary>How do I start by reading files?</summary>

Find your assistant below. In a terminal, type `cd` and a space, drag the practice folder in and press Enter before starting the assistant.

| Assistant | Settings to try for this exercise |
|:---|:---|
| <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | `claude --permission-mode plan` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI | `codex --sandbox read-only --ask-for-approval never` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex in the ChatGPT app | Enter `/plan` for plan mode |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build | Choose **Ask** in the chat box, or `Shift+Tab` in a terminal |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot (VS Code) | Choose **Ask** as the agent |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | `Shift+Tab` to plan mode |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | `Shift+Tab` to **Plan** (`Tab` in 1.x) |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity app | Type `/plan` before the question in ③ |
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

[Back to Exercise 1](#practice-copy)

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

[Back to Exercise 2](#cli-1)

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
<summary>What if the assistant didn’t do what you expected?</summary>

- **It says you’re not signed in.** Check your account, not the permissions.
- **It says writing isn’t allowed.** It may still be read-only. Switch as in Exercise 2. Don’t open up everything.
- **It changed something else too.** Restore the file. Name the file and line, then try again.
- **It wants to read another folder.** Say no, and check that you opened only `shopping-list`.

</details>

- **You have to repeat the rules every time.** Go to [B2](A2-cli-workflow.en.md#cli-5) to save them.

## 🎯 Curated projects

The [CLI agents guide](../../resources/cli-agents-guide.en.md) explains [permissions](../../resources/cli-agents-guide.en.md#permission-rules). For an open-source example, follow the Codex link below and read its README.

Stars show what this course recommends. Start with five-star ones that fit you. A **sandbox** limits what an assistant can touch.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Featured coding agents" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">Category</th><th scope="col">Project</th><th scope="col">Rating</th><th scope="col">Best for</th><th scope="col">Watch first</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Official tools</th><td><a href="https://github.com/anthropics/claude-code"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You use Anthropic</td><td>Turn on approval prompts</td></tr>
<tr><td><a href="https://github.com/openai/codex"><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> codex</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You have a ChatGPT or OpenAI account</td><td>Check approvals and sandbox</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> gemini-cli</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You already use Gemini CLI</td><td>Check sign-in and sandbox</td></tr>
<tr><td><a href="https://github.com/xai-org/grok-build"><img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> grok-build</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>You want Grok Build in a terminal</td><td>Start in a practice folder</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Assistants with a choice of providers</th><td><a href="https://github.com/anomalyco/opencode"><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> opencode</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You want to switch providers</td><td>Set rules and permissions separately</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose"><img class="aaz-brand-icon" src="../../resources/ui/brands/goose.svg" alt="" width="24" height="24" align="absmiddle" /> goose</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want terminal and desktop access</td><td>Enable only extensions you need</td></tr>
<tr><td><a href="https://github.com/Aider-AI/aider">aider</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You use Git to compare edits</td><td>Auto-commits by default</td></tr>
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

- [ ] I know which file has the instructions and which is the program.
- [ ] I checked that only line 4 of the README changed.
- [ ] I restored the file, then kept the corrected version.

- [ ] Unchecking lunch leaves the spending total unchanged.

If a bookshop refunds 100, will the tracker count it as spending? Add refunds and categories in [B2](A2-cli-workflow.en.md).
