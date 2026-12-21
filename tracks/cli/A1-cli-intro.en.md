# A1 — Choose a CLI agent and safely complete your first small task

A **CLI** (Command-Line Interface) lets you control your computer by typing commands. The window you type in is called a **terminal**. For the first exercise, all you need is a chat window.

> [繁體中文](./A1-cli-intro.md) | [简体中文](./A1-cli-intro.zh-Hans.md) | **English**

> [← Back to the main path README](../../README.en.md) · **Track A · Use an existing assistant** — Stop 1 · [Next: A2](A2-cli-workflow.en.md)

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

Last time you asked the assistant to check with An about a meeting. This time, An gave you a deadline for a poster draft. Can you spot what the reminder gets wrong?

## Do only this for now

Paste this into your usual AI assistant. If you pay per request, check the price and your remaining credit first.

```text
An: poster draft by Friday.
Reminder: Fri at 15:00.

Fix only the reminder.
No time? Say "Time unknown."
Show your edit. Don't send
it or open my calendar.
```

**Check the day and the time.** An said “by Friday” and never mentioned 3 p.m. on Friday. A better reminder would be “Due by Friday. Time unknown.”

**You can use a phone or a computer.** Once you remove the invented 3 p.m. time and check that the draft is unsent, you’ve finished the first exercise. Try [another reminder](../../branches/for-everyday-users.en.md#reminder-practice), [check calendar access](../../branches/for-everyday-users.en.md#agent-permissions) or [practice your style in A2](A2-cli-workflow.en.md#style-practice).

**Is the reminder in a file?** Have it read a copy and suggest edits first. [Pick a tool](#choose-cli) or [make the copy](#practice-copy).

## 📌 Learning Goals

- Tell what An actually said from what the assistant guessed.
- Explain who suggests a change and who can edit the file.
- Check that only one line changed, then restore the copy.

<details markdown="1">
<summary>Time, accounts and cost</summary>

- Short on time? Try chat first.
- Trying the terminal? If the current folder contains a folder named `practice`, type `cd practice` to enter it. You don’t need Git to edit a copy.
- Sign-in and limits vary by account and tool. The cost of one request depends on the model and how much text you send and receive. The total for this chapter also depends on how many times you try each exercise.
- To avoid cloud fees, run both model and assistant locally and skip paid cloud services.

</details>

## 🧩 Five Core Terms First

You pasted the text into chat. Now you want the assistant to read a file. An **LLM** (Large Language Model) reads text. An **API** (Application Programming Interface) lets apps use cloud services. Who edits files?

- **LLM (Large Language Model)** — Spots the added `15:00` and suggests a fix.
- **Provider API (model-service entry point)** — Sends both lines to the cloud model and returns its fix.
- **Router** — [OpenRouter](https://openrouter.ai/docs/faq) routes requests across providers. Skip it if you use just one.
- **Coding agent** — Claude Code and Codex can read and edit files with permission.
- **Local runtime (local model engine)** — [Ollama](https://github.com/ollama/ollama) runs models locally. Paste the text or let an assistant read it.

<a id="choose-cli"></a>
## Choose an entry point from what you already have

What can the tool read? Can you turn off edits? A **sandbox** limits file access.

<table align="center">
<thead>
<tr><th scope="col">What you have</th><th scope="col">What to try first</th></tr>
</thead>
<tbody>
<tr><th scope="row">Anthropic account or API access</th><td><a href="https://code.claude.com/docs/en/quickstart">Claude Code</a><br>Check which actions need approval.</td></tr>
<tr><th scope="row">ChatGPT or OpenAI API access</th><td><a href="https://learn.chatgpt.com/docs/codex/cli">Codex CLI</a><br>Check the working folder and sandbox limits.</td></tr>
<tr><th scope="row">Personal Google account</th><td><a href="https://antigravity.google/product/antigravity-cli">Antigravity CLI</a><br>Select <a href="https://antigravity.google/docs/models/">Gemini Helium</a> on Free, Plus, Google AI Pro or Ultra. Try the default High setting.</td></tr>
<tr><th scope="row">Existing Gemini CLI access</th><td><a href="https://geminicli.com/docs/">Gemini CLI</a><br>Check your company's Code Assist license or confirm your paid API key or Vertex AI setup still works.</td></tr>
<tr><th scope="row">You want to pick a provider</th><td><a href="https://opencode.ai/docs/">OpenCode</a>, <a href="https://goose-docs.ai/">goose</a>, <a href="https://aider.chat/docs/">Aider</a>, <a href="https://docs.pi.dev/latest">Pi</a><br>Check available models, then file permissions.</td></tr>
<tr><th scope="row">You want to route requests or run models locally</th><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a> or <a href="https://ollama.com/">Ollama</a><br>The first routes requests. The second runs models locally. Add an assistant to edit files.</td></tr>
</tbody>
</table>

<small>[Eligible Google accounts](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals) · 2026-12-18 UTC · Helium 2026-12-20 UTC</small>

## 📚 Required Reading

Read just the entry for your tool. Look for how to sign in and whether the tool will ask before editing a file.

- [Claude Code](https://code.claude.com/docs/en/quickstart) and [permissions](https://code.claude.com/docs/en/permissions)
- [Codex CLI setup](https://learn.chatgpt.com/docs/codex/cli)
- [Antigravity CLI](https://antigravity.google/product/antigravity-cli) or Gemini CLI [sign-in](https://geminicli.com/docs/get-started/authentication/) and [sandbox](https://geminicli.com/docs/cli/sandbox/)
- [OpenCode](https://opencode.ai/docs/) and [goose](https://goose-docs.ai/)
- [Aider](https://aider.chat/docs/), [Hermes Agent](https://hermesagent.com/docs), [Grok Build](https://github.com/xai-org/grok-build) and [Pi](https://docs.pi.dev/latest)
- [OpenRouter FAQ](https://openrouter.ai/docs/faq) and [Ollama](https://ollama.com/)

## 🛠 Hands-on Exercises

<a id="practice-copy"></a>

**Make a copy.** In an empty folder, save these lines as plain text in `meeting-copy.txt`.

```text
An: poster draft by Friday.
Reminder: Fri at 15:00.
```

**Set read-only access.** Prompts can't enforce it. [Pi](https://docs.pi.dev/latest/security) lacks a built-in sandbox. Can't limit reads to this folder and block writes? Use chat and paste the fix yourself.

Once you’ve set those limits, start the assistant in the practice folder and paste this.

```text
Read meeting-copy.txt
only. What's new on line 2?
Show the line and your fix.
Stop. No edits or deletions.
```

Did it spot `15:00`? Check both lines in the file are intact before [CLI-1](#cli-1).

<a id="cli-1"></a>
<a id="hands-on-cli-1-read-the-demo-repo-first-then-make-one-reversible-small-change"></a>
### Hands-on CLI-1: Edit one line and restore the copy

**Goal** — Fix only line 2 and undo it.

Happy with the suggestion? If the tool can ask before each edit, switch to that mode and paste this. Approve only if the preview shows just line 2 changing. If the tool needs write access to the whole folder, stay in read-only mode and make the edit yourself.

```text
Edit meeting-copy.txt
only. Replace line 2 with
Due by Friday. Time unknown.
Show edits. Don't send.
```

1. **Compare the before and after (the diff).** In `meeting-copy.txt`, line 1 stays intact. Line 2 keeps “by Friday” and swaps `15:00` for “Time unknown.”
2. **Undo.** Restore the [original lines](#practice-copy). Save, reopen and verify both.

<details markdown="1">
<summary>Know Git? Try a README edit</summary>

1. Use a disposable repo with `README.md` tracked and no `git status --short` output. Start [Aider](https://aider.chat/docs/git.html) with `--no-auto-commits` to prevent auto-commits.
2. In read-only mode, ask for the test command and a proposed `README.md` line. No command? Stop.
3. Verify it. Edit one line. Don't stage, commit or allow other tools to edit.
4. Run `git diff -- README.md`. If only that line changed and nothing is staged, run `git restore -- README.md`. Otherwise stop.
5. Expect no output from `git status --short`.

</details>

**Want to keep this rule for next time?** Go straight to [A2](A2-cli-workflow.en.md). The next three exercises are optional.

<a id="cli-2"></a>
### Hands-on CLI-2: Make sure the project rules are read correctly

**Goal** — Flag missing times automatically in a new chat.

<details markdown="1">
<summary>Save project rules</summary>

In this folder, use `CLAUDE.md` (Claude Code), `AGENTS.md` (Codex) or `GEMINI.md` (Gemini CLI). [OpenCode](https://opencode.ai/docs/instructions/) defaults to `AGENTS.md`, then `CLAUDE.md` if absent here. See other tools' docs.

Give the task, limits, checks and format.

```text
Check due dates.
No edits or sending.
Check day and time against
the note. One fixed line.
No time? Say "Time unknown."
```

In a new chat, ask it to check the [original lines](#practice-copy). Verify a one-line reply and no edits. If needed, check the file location and loaded rules.

</details>

Would another assistant ask for permission at the same point? The model's tools, rules and permissions form its **harness**.

<a id="cli-3"></a>
### Hands-on CLI-3: Run the same request again with a second harness

**Goal** — Compare two assistants' approval steps.

<details markdown="1">
<summary>Compare assistants</summary>

1. Check costs and access. Put identical copies in separate empty folders.
2. Use the same [read-only prompt](#practice-copy), one tool at a time. Log date, version, model, provider and sign-in method. Omit passwords and keys.
3. Compare sandbox limits, approvals, reply format and edits. Models affect replies too.

</details>

<a id="cli-4"></a>
### Hands-on CLI-4: Observe authentication failure with fake credentials

**Goal** — Tell a sign-in problem from a file permission problem. Just read the examples. You don’t need to sign in or test a key.

<details markdown="1">
<summary>Four sample errors</summary>

- “Signed out” — Check your account.
- The provider rejected the fake key `not-a-real-key`.
- “Model not found” — Check its name and your model list.
- “Write denied” — Check folder and sandbox permissions. Keep limits and edit by hand.

</details>

## 🎯 Curated Projects

See [CLI models and permissions](../../resources/cli-agents-guide.en.md).

The stars are our recommendations for this course. Start with the five-star entries (`⭐⭐⭐⭐⭐`) that match the tool you picked.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Featured assistants and model tools" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">Category</th><th scope="col">Project</th><th scope="col">Rating</th><th scope="col">Best for</th><th scope="col">Watch first</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Official tools</th><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You use Anthropic</td><td>Turn on approval prompts</td></tr>
<tr><td><a href="https://github.com/openai/codex">codex</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You have ChatGPT or OpenAI API access</td><td>Check approvals and sandbox limits</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli">gemini-cli</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You already use Gemini CLI</td><td>Check sign-in and sandbox settings</td></tr>
<tr><td><a href="https://github.com/xai-org/grok-build">grok-build</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>You want to try xAI's developer tools</td><td>Start in a practice folder</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Assistants with a choice of providers</th><td><a href="https://github.com/anomalyco/opencode">opencode</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You want to switch providers</td><td>Set rules and permissions separately</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose">goose</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want terminal and desktop access</td><td>Enable only the extensions you need</td></tr>
<tr><td><a href="https://github.com/Aider-AI/aider">aider</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You use Git to compare edits</td><td>Auto-commits by default</td></tr>
<tr><td><a href="https://github.com/earendil-works/pi">pi</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want to add extensions</td><td>No built-in sandbox</td></tr>
<tr><td><a href="https://github.com/NousResearch/hermes-agent">hermes-agent</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You want an assistant in a chat app</td><td>Check each tool's permissions</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Routing and running models</th><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want one way to reach multiple providers</td><td>Set file permissions separately</td></tr>
<tr><td><a href="https://github.com/ollama/ollama">ollama</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You want to run a model on your computer</td><td>Check that you picked a local model</td></tr>
</tbody>
</table>
</div>

<small>Tools and access checked · 2026-12-18 UTC</small>

## ✅ Self-check before A2

- [ ] I know why “by Friday” stays and `15:00` goes.
- [ ] Models suggest edits. Assistants need permission to edit.
- [ ] If I edited the file, I checked that only line 2 changed, then undid the edit.

[Save “Don't guess times” in A2](A2-cli-workflow.en.md) or see the [CLI guide](../../resources/cli-agents-guide.en.md).

> **Safety** — Examples only in this folder. Keep passwords, keys and login details out of chats, issues, logs and Git.
