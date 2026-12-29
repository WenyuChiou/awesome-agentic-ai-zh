# B1 — Change one line. How do you undo it if it goes wrong?

> [繁體中文](./A1-cli-intro.md) | [简体中文](./A1-cli-intro.zh-Hans.md) | **English**

<a id="a1--choose-a-cli-agent-and-safely-complete-your-first-small-task"></a>
<a id="a1--ask-for-one-edit-and-learn-to-undo-it"></a>

> <a href="../../stages/tools-and-skills.en.md">← Stage 3 Tools and skills</a> · **Track B · Use a coding agent** · [Next: B2](code-and-test.en.md)

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

Your friend An wrote a small shopping list program. The command in its README can’t find the file. Where is the mistake?

An assistant finds the cause and changes one line. Then you undo it. **You don’t need to know how to code.** [Get the practice folder](#practice-copy), or first see [where to open an assistant](#choose-cli).

## 📌 Learning goals

- Let the assistant look at one folder without changing files.
- Understand its suggestion before you let it edit.
- Check that only one line changed.
- Put the file back the way it was.

## 🚪 Entry requirements

You finished Stages 0–3, and you have a computer. Just a phone or chat app? Try [Track A](../../branches/for-everyday-users.en.md).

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

Pick one you have an account for. The steps are the same.

<img src="../../resources/ui/course/developer.webp" width="28" height="28" alt="" align="absmiddle" /> **Desktop app or editor.** For example, Codex in the [ChatGPT desktop app](https://learn.chatgpt.com/docs/app), [Grok Build](https://docs.grok.com/build) (formerly Cursor), [GitHub Copilot](https://code.visualstudio.com/docs/agents/overview) in VS Code, or [Google Antigravity](https://antigravity.google/). New to this? Start here.

<img src="../../resources/ui/course/terminal.webp" width="28" height="28" alt="" align="absmiddle" /> **Terminal.** You type commands in a **command-line interface (CLI)**, such as Claude Code, Codex CLI, OpenCode, Copilot CLI and Antigravity CLI.

## 🧩 Five core terms first

Before you start, check which files the assistant can read and edit.

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">When you use it</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">How you use it here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Before the work</th><td><strong>Coding agent</strong></td><td>A repair person who does the work, not just gives advice.</td><td>It can read and edit files and run commands.</td></tr>
<tr><td><strong>Workspace</strong></td><td>The room you let it into this time.</td><td>Open only <code>shopping-list</code>, not your whole desktop.</td></tr>
<tr><td><strong>Read-only</strong></td><td>It can look but not touch.</td><td>First, find the line with the mistake.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">After the edit</th><td><strong>Diff</strong></td><td>Before and after, side by side.</td><td>Only one line should be different.</td></tr>
<tr><td><strong>Restore</strong></td><td>Put it back the way it was.</td><td>Replace the file with the original you kept.</td></tr>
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

**① Get the practice folder.** Download [shopping-list.en.zip](../../examples/shopping-list/shopping-list.en.zip), unzip it and put the `shopping-list` folder on your desktop. **Keep the zip file.** You’ll restore from it.

You should see `README.txt`, the program `shopping.py` and the tests `test_shopping.py`. On Windows, use the inner folder if there are two.

<a id="permission-modes"></a>
**② Open just `shopping-list`.** Choose “Open Folder” or type `cd` and a space in a terminal, drag the folder in and press Enter.

**Plan mode** asks for a plan. Some tools can still edit files. For this check, choose **read-only** if available.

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

**③ Ask it to find the cause.**

```text
Read the files here.
Which README.txt line
gives a command that
can't find its file?
Tell me the line number
and what it says. Then
suggest a fix.
Don't edit files yet.
```

It should say **line 4**. The README says `shoping.py`, but the file in the folder is `shopping.py`. One p is missing.

Folder access lets the assistant compare file names.

<details markdown="1">
<summary>Does read-only have gaps too?</summary>

- **Claude Code**: `plan` blocks the file-editing tools, but the commands it runs while looking around may still change files. When it shows you a plan and asks whether to start, saying yes ends read-only mode.
- **Codex**: read-only blocks writing, but it can still read other folders.
- **OpenCode**: by default, it can read and write outside the workspace.
- **Codex in the ChatGPT app** and **Antigravity**: `/plan` asks it to suggest an approach before it edits. The [ChatGPT](https://learn.chatgpt.com/docs/reference/slash-commands) and [Antigravity](https://antigravity.google/docs/plan) docs do not say that it locks your files.

**Does opening one folder limit what the tool can read?** Check its permissions. Keep only sample files here. Leave out passwords and real data.

</details>

<a id="cli-1"></a>
<a id="hands-on-cli-1-read-the-demo-repo-first-then-make-one-reversible-small-change"></a>
<a id="hands-on-cli-1-edit-one-line-and-restore-the-copy"></a>
### Exercise 2: Change one line, then undo it

<a id="switch-mode"></a>
**① Switch back to a mode that can edit files.**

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
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI | `Shift+Tab` until no mode shows at the bottom right | Yes |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | `Shift+Tab` to Default | Yes |

If it asks, approve only a one-line change. If not, check in ③ and restore in ④ if needed.

<details markdown="1">
<summary>Want to start a new chat instead?</summary>

- Start Claude Code with `claude --permission-mode manual`.
- Start Codex CLI with `codex --sandbox read-only --ask-for-approval on-request`. This was checked against `codex --help` in 0.180.0.
- To make Antigravity CLI ask first every time you open it, enter `/config` and set **Agent Mode** to `default`.
- Grok Build starts from a new chat when you change modes. To carry on, copy its last answer first, switch, then paste the answer back.

</details>

**② Paste this.**

```text
In README.txt, change
only the file name on
line 4. Use the name of
the file that is really
in this folder.
Change nothing else.
Then show the line
before and after.
```

**③ Open the file and look for yourself.** Line 4 should now be `python shopping.py`, and nothing else has changed. “Done” from the assistant doesn’t count.

**④ Practice restoring.** Take `README.txt` from the zip file and replace the edited one. If line 4 says `shoping.py` again, it worked.

Undo can’t take back commands that already ran.

**⑤ Change it again and keep it.** Paste ② again and check. B2 uses this version.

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

## 🙋 What if the assistant didn’t do what you expected?

- **It says you’re not signed in.** Check your account, not the permissions.
- **It says writing isn’t allowed.** It may still be read-only. Switch as in Exercise 2. Don’t open up everything.
- **It changed something else too.** Restore the file. Name the file and line, then try again.
- **It wants to read another folder.** Say no, and check that you opened only `shopping-list`.
- **You have to repeat the rules every time.** Go to [B3](A2-cli-workflow.en.md#cli-5) to save them.

## 🎯 Curated projects

For models and permissions, see the [CLI agents guide](../../resources/cli-agents-guide.en.md).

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

- [ ] The assistant looked only at `shopping-list` and found the mistake on line 4.
- [ ] I opened the file, and only line 4 changed.
- [ ] I restored the file once, then kept the correct version.

The README is fixed. Is the shopping list correct? Check it with tests in [B2](code-and-test.en.md).
