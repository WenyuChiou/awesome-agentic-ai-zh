# B1 — Change one line. How do you undo it if it goes wrong?

> [繁體中文](./A1-cli-intro.md) | [简体中文](./A1-cli-intro.zh-Hans.md) | **English**

<a id="a1--choose-a-cli-agent-and-safely-complete-your-first-small-task"></a>
<a id="a1--ask-for-one-edit-and-learn-to-undo-it"></a>

> [← Back to the main path README](../../README.en.md) · **Track B · Develop with a coding agent** · [Next: B2](code-and-test.en.md)

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

Your friend An wrote a small shopping list program. You type the command from its README, and the screen says the file can’t be found. Where is the mistake?

At this stop, an assistant looks in the folder, finds the cause and changes only that line. Then you practice undoing it. **You don’t need to know how to code.** B1 and B2 use the same small project. [Get the practice folder](#practice-copy), or first see [where to open an assistant](#choose-cli).

## 📌 Learning Goals

- Let the assistant look at one folder only, without changing any files yet.
- Understand its suggestion before you decide whether to let it edit.
- Compare before and after, and check that only one line changed.
- Restore the file, then open it again to check.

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
## Where do you want to use it?

Pick one you already have an account for. The steps are the same with any of them.

<img src="../../resources/ui/course/developer.webp" width="28" height="28" alt="" align="middle" /> **Desktop app or editor.** For example, Codex in the [ChatGPT desktop app](https://learn.chatgpt.com/docs/app), [Cursor](https://cursor.com/docs/agent/overview), [GitHub Copilot](https://code.visualstudio.com/docs/agents/overview) in VS Code, or [Google Antigravity](https://antigravity.google/). First time? Try starting here.

<img src="../../resources/ui/course/terminal.webp" width="28" height="28" alt="" align="middle" /> **Terminal.** A window where you type commands. This is called a **command-line interface (CLI)**. Examples are Claude Code, Codex CLI, OpenCode, Copilot CLI and Antigravity CLI.

Only have a phone or a chat app? Try [Track A](../../branches/for-everyday-users.en.md). You don’t edit any files there.

## 🧩 Five Core Terms First

When someone comes to fix your tap, you agree on which room they can enter, and you check the work afterward. Asking an assistant to change files is the same.

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">When you use it</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">How you use it here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Before the work</th><td><strong>Coding agent</strong></td><td>A repair person who comes in and does the work, not just gives advice over the phone.</td><td>It can read files, edit files and run commands.</td></tr>
<tr><td><strong>Workspace</strong></td><td>The room you let it into this time.</td><td>Open only <code>shopping-list</code>, not your whole desktop.</td></tr>
<tr><td><strong>Read-only</strong></td><td>It can look but not touch.</td><td>First have it find the line with the mistake.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">After the edit</th><td><strong>Diff</strong></td><td>Before and after side by side, to see what is different.</td><td>Only one line should be different.</td></tr>
<tr><td><strong>Restore</strong></td><td>Put it back the way it was.</td><td>Replace the file with the original you kept.</td></tr>
</tbody>
</table>
</div>

## 📚 Required Reading

Just read the line for your assistant. Look for two things first: which files it can read, and whether it asks before it edits.

- **Claude Code:** [Quickstart](https://code.claude.com/docs/en/quickstart), [permission modes](https://code.claude.com/docs/en/permission-modes)
- **Codex:** [CLI quickstart and setup](https://learn.chatgpt.com/docs/codex/cli)
- **Cursor:** [Agent modes](https://cursor.com/help/ai-features/agent)
- **GitHub Copilot:** [Review edits in VS Code](https://code.visualstudio.com/docs/agents/run/review-code-edits), [Copilot CLI](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli)
- **OpenCode:** [Built-in agents](https://opencode.ai/docs/agents/)
- **Google:** [Antigravity CLI modes](https://antigravity.google/docs/cli/modes/), [Gemini CLI plan mode](https://geminicli.com/docs/cli/plan-mode/)

<details markdown="1">
<summary>No tool yet? Pick one for the account you have</summary>

<table align="center">
<thead>
<tr><th scope="col">What you have</th><th scope="col">Which tool to try first</th></tr>
</thead>
<tbody>
<tr><th scope="row">Anthropic account or application programming interface (API) access</th><td><a href="https://code.claude.com/docs/en/quickstart">Claude Code</a></td></tr>
<tr><th scope="row">ChatGPT or OpenAI API access</th><td><a href="https://learn.chatgpt.com/docs/codex/cli">Codex</a></td></tr>
<tr><th scope="row">GitHub account</th><td><a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli">GitHub Copilot</a>. First check that your plan includes it.</td></tr>
<tr><th scope="row">Personal Google account</th><td><a href="https://antigravity.google/product/antigravity-cli">Antigravity CLI</a><br>You can select <a href="https://antigravity.google/docs/models/">Gemini Helium</a> on Free, Plus, Google AI Pro or Ultra. Try the default High setting first.</td></tr>
<tr><th scope="row">Existing Gemini CLI access</th><td><a href="https://geminicli.com/docs/">Gemini CLI</a><br>First check that your company’s Code Assist license, or your existing paid API key or Vertex AI setup, still works.</td></tr>
<tr><th scope="row">You want to pick a model provider yourself</th><td><a href="https://opencode.ai/docs/">OpenCode</a>, <a href="https://goose-docs.ai/">goose</a>, <a href="https://aider.chat/docs/">Aider</a>, <a href="https://docs.pi.dev/latest">Pi</a></td></tr>
<tr><th scope="row">You want to run a model on your own computer</th><td><a href="https://ollama.com/">Ollama</a>. You also need one of the assistants above to edit files.</td></tr>
</tbody>
</table>

<small>[Eligible Google accounts](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals) · 2026-12-18 UTC · Helium 2026-12-20 UTC</small>
</details>

## 🛠 Hands-on Exercises

<a id="practice-copy"></a>
### Exercise 1: Look, don’t edit

**① Get the practice folder.** Download [shopping-list.en.zip](../../examples/shopping-list/shopping-list.en.zip), unzip it and put the `shopping-list` folder on your desktop. **Don’t delete the zip file yet.** You need it later to restore a file.

Inside are the README file `README.txt`, the program `shopping.py` and the tests `test_shopping.py`. At this stop you change only `README.txt`.

<a id="permission-modes"></a>
**② Open only this folder and make it read-only.** Saying “don’t edit yet” won’t stop it, so choose this in the settings. In a terminal, first type `cd` and a space, drag the folder into the window, and press Enter to go in.

| Assistant | How to choose “look, don’t edit” |
|:---|:---|
| Claude Code | `claude --permission-mode plan` |
| Codex CLI | `codex --sandbox read-only --ask-for-approval never` |
| Cursor | Choose **Ask** in the chat box |
| Copilot (VS Code) | Choose **Ask** as the agent |
| Copilot CLI | Press `Shift+Tab` to switch to plan mode |
| OpenCode | Press `Tab` to switch to **Plan** |
| Antigravity CLI | `agy --mode=plan` |
| Gemini CLI | `gemini --approval-mode=plan` |

<small>Settings checked · 2026-12-22 UTC · Codex from `codex --help` in 0.179.0</small>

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

Reading the text alone won’t show this mistake. You have to open the folder and compare the file names. That’s what a coding agent can do beyond a chat app.

<details markdown="1">
<summary>Does read-only have gaps too?</summary>

- **Claude Code**: `plan` blocks the file-editing tools, but the commands it runs while looking around may still change files. When it shows you a plan and asks whether to start, saying yes ends read-only mode.
- **Codex**: read-only blocks writing, but it can still read other folders.
- **OpenCode**: by default, it can read and write outside the workspace.

So keep only sample files in the practice folder, with no passwords or real data. An environment that limits which files an assistant can touch is called a **sandbox**.

</details>

<a id="cli-1"></a>
<a id="hands-on-cli-1-read-the-demo-repo-first-then-make-one-reversible-small-change"></a>
<a id="hands-on-cli-1-edit-one-line-and-restore-the-copy"></a>
### Exercise 2: Change one line, then undo it

**① Switch back to a mode that can edit files.** There are roughly two kinds of assistants. First see which kind yours is.

- **Asks before it edits.** Start Claude Code with `claude --permission-mode manual`. Start Codex CLI with `codex --sandbox read-only --ask-for-approval on-request`. Copilot CLI, Antigravity CLI and Gemini CLI also ask first in their default mode. Check that only one line changes, then approve.
- **Edits first, then lets you decide what to keep.** Cursor, Copilot in VS Code and OpenCode work this way. When it finishes, look at the marked changes and undo anything that’s wrong.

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

**③ Open the file and look for yourself.** The first three lines should be the same as before, and line 4 should now be `python shopping.py`. “Done” from the assistant doesn’t count. Seeing it in the file does.

**④ Practice restoring.** Take another copy of the original `README.txt` from the zip file and replace the edited one. Open it. If line 4 says `shoping.py` again, the restore worked.

Many assistants also have an undo button. It usually brings back only the files the assistant edited itself. It can’t take back commands that already ran.

**⑤ Change it again, and keep it this time.** Paste the text from step ② again, then check once more. You use this version at the next stop.

<a id="cli-2"></a>
<a id="hands-on-cli-2-make-sure-the-project-rules-are-read-correctly"></a>
<a id="cli-2-will-i-have-to-repeat-the-rule-next-time"></a>
<a id="cli-3"></a>
<a id="hands-on-cli-3-run-the-same-request-again-with-a-second-harness"></a>
<a id="cli-3-will-a-different-assistant-ask-me-before-editing"></a>
<a id="cli-4"></a>
<a id="hands-on-cli-4-observe-authentication-failure-with-fake-credentials"></a>
<a id="cli-4-im-signed-in-why-cant-i-edit-the-file"></a>
### Stuck? See which kind of problem it is

- **It says you’re not signed in.** Check your account first. You don’t need to change permissions.
- **It says writing isn’t allowed.** You may still be in read-only mode. Switch to the mode in Exercise 2. There’s no need to open up everything.
- **It changed something else too.** Restore the file first. Then say clearly which file and which line to change, and try again.
- **It wants to read another folder.** Say no, and check that you opened only `shopping-list`.
- **You have to repeat the rules every time.** Go to [B3](A2-cli-workflow.en.md#cli-5) to save them.

## 🎯 Curated Projects

Want to know which models a tool can use, or how to set its permissions? Find your tool in the [CLI agents guide](../../resources/cli-agents-guide.en.md).

Stars show how strongly this course recommends each one. Just start with the `⭐⭐⭐⭐⭐` entries that fit you.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Featured coding agents" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">Category</th><th scope="col">Project</th><th scope="col">Rating</th><th scope="col">Best for</th><th scope="col">Watch first</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Official tools</th><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You use Anthropic</td><td>Turn on approval prompts</td></tr>
<tr><td><a href="https://github.com/openai/codex">codex</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You have a ChatGPT or OpenAI account</td><td>Check approvals and sandbox limits</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli">gemini-cli</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You already use Gemini CLI</td><td>Check sign-in and sandbox settings</td></tr>
<tr><td><a href="https://github.com/xai-org/grok-build">grok-build</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>You want to try xAI’s developer tools</td><td>Start in a practice folder</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Assistants with a choice of providers</th><td><a href="https://github.com/anomalyco/opencode">opencode</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You want to switch providers</td><td>Set rules and permissions separately</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose">goose</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want terminal and desktop access</td><td>Enable only the extensions you need</td></tr>
<tr><td><a href="https://github.com/Aider-AI/aider">aider</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You use Git to compare edits</td><td>Auto-commits by default</td></tr>
<tr><td><a href="https://github.com/earendil-works/pi">pi</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want to add extensions</td><td>No built-in sandbox</td></tr>
<tr><td><a href="https://github.com/NousResearch/hermes-agent">hermes-agent</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You want an assistant in a chat app</td><td>Check each tool’s permissions</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Assistants inside an editor</th><td><a href="https://cursor.com/docs">Cursor</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You want to watch the edits in your editor</td><td>Start with Ask to look without editing</td></tr>
<tr><td><a href="https://docs.github.com/en/copilot">GitHub Copilot</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You have a GitHub account</td><td>Agent edits files directly</td></tr>
</tbody>
</table>
</div>

<small>Tools and permissions checked · 2026-12-18 UTC</small>

<a id="a1-check"></a>

<a id="-self-check-before-a2"></a>
## ✅ Self-check before B2

- [ ] I let the assistant look only at `shopping-list`, and it told me about the mistake on line 4.
- [ ] I opened the file and checked that only line 4 changed.
- [ ] I restored the file once, then kept the correct version.

The README is fixed. Is the list the program makes correct? Go to [B2](code-and-test.en.md) and check it with tests. You can come back to the [CLI agents guide](../../resources/cli-agents-guide.en.md) at any time.

> **Safety tip:** Keep only sample files in the practice folder. Don’t paste passwords, keys or login details into chats, and don’t save them in the project.
