# A1 — Ask for one edit and learn to undo it

<a id="a1--choose-a-cli-agent-and-safely-complete-your-first-small-task"></a>

> [繁體中文](./A1-cli-intro.md) | [简体中文](./A1-cli-intro.zh-Hans.md) | **English**

> [← Back to the main path README](../../README.en.md) · **Track A · Use an existing assistant** — Stop 1 · [Next: A2](A2-cli-workflow.en.md)

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

An asked for a poster draft by Friday. Somehow the reminder says Friday at 3 p.m. How can you fix that line without changing anything else?

Keep the original and try it on a **copy**. If you already use an assistant, [start with the copy](#practice-copy). Otherwise, [pick a place to work](#choose-cli).

## 📌 Learning Goals

- Choose whether to paste the text or let the assistant read a copy, and explain why.
- Tell a suggested edit from a change to a file.
- Compare the two versions and check that only line 2 changed.
- Restore the copy and open it again to check.

<details markdown="1">
<summary>Time, accounts and cost</summary>

- Trying the terminal? If the current folder contains a folder named `practice`, type `cd practice` to enter it. You don’t need Git to edit a copy.
- Sign-in and limits vary by account and tool. The cost of one request depends on the model and how much text you send and receive. The total for this chapter also depends on how many times you try each exercise.
- To avoid cloud fees, run both model and assistant locally and skip paid cloud services.

</details>

<a id="do-only-this-for-now"></a>
<a id="choose-cli"></a>
<a id="choose-an-entry-point-from-what-you-already-have"></a>
## Where do you usually work?

Pick one option. If you pay by usage, check the price and your remaining credit first.

<img src="../../resources/ui/course/everyday-users.webp" width="28" height="28" alt="" align="middle" /> **Chat app** Paste the two lines into chat. Put the suggested sentence back into your copy yourself. A phone is enough.

<img src="../../resources/ui/course/developer.webp" width="28" height="28" alt="" align="middle" /> **Desktop app or editor** Try the [ChatGPT desktop app](https://learn.chatgpt.com/docs/app), [Google Antigravity](https://antigravity.google/), or [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode?tool=jetbrains) in IntelliJ IDEA. Open only the practice folder.

<img src="../../resources/ui/course/terminal.webp" width="28" height="28" alt="" align="middle" /> **Terminal** Type commands in this window using a **command-line interface (CLI)**. Try Codex CLI or Claude Code.

## 🧩 Five Core Terms First

The suggestion looks right. Why hasn’t the file changed?

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">Question</th><th scope="col">Term</th><th scope="col">What it means</th><th scope="col">In this example</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Who does what?</th><td><strong>Coding agent</strong></td><td>An assistant that can use tools to edit files.</td><td>Codex needs a tool and permission to edit your file.</td></tr>
<tr><td><strong>LLM (Large Language Model)</strong></td><td>It suggests an edit based on the text.</td><td>An gave no time, so the model suggests removing it.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">How do you use a model?</th><td><strong>Provider API</strong> (Application Programming Interface)</td><td>The provider gives the assistant a way to contact its model service.</td><td>The assistant sends the notice and gets a suggestion. Editing still requires permission.</td></tr>
<tr><td><strong>Router</strong></td><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a> routes requests to different providers.</td><td>You can skip this with one provider.</td></tr>
<tr><td><strong>Local runtime (local model engine)</strong></td><td><a href="https://github.com/ollama/ollama">Ollama</a> runs a model on your computer.</td><td>You still need to paste text or let the assistant read the file.</td></tr>
</tbody>
</table>
</div>

## 📚 Required Reading

Read only what applies to you. In chat, see how to [check a reminder](../../branches/for-everyday-users.en.md#reminder-practice) and [review calendar access](../../branches/for-everyday-users.en.md#agent-permissions). For file access, check which folders the assistant can open and whether it asks before editing.

- [Claude Code](https://code.claude.com/docs/en/quickstart) and [permissions](https://code.claude.com/docs/en/permissions)
- [Codex CLI setup](https://learn.chatgpt.com/docs/codex/cli)
- [Antigravity CLI](https://antigravity.google/product/antigravity-cli) or Gemini CLI [sign-in](https://geminicli.com/docs/get-started/authentication/) and [sandbox](https://geminicli.com/docs/cli/sandbox/)
- [OpenCode](https://opencode.ai/docs/) and [goose](https://goose-docs.ai/)
- [Aider](https://aider.chat/docs/), [Hermes Agent](https://hermesagent.com/docs), [Grok Build](https://github.com/xai-org/grok-build) and [Pi](https://docs.pi.dev/latest)
- [OpenRouter FAQ](https://openrouter.ai/docs/faq) and [Ollama](https://ollama.com/)

<details markdown="1">
<summary>Using a terminal? Pick a tool for your account</summary>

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
</details>

## 🛠 Hands-on Exercises

<a id="practice-copy"></a>

**① Keep the original.** An wrote the first line. Copy both lines into a new note. To practice with a file, save them as `meeting-copy.txt` in an empty folder.

```text
Poster draft by Fri.
Reminder: Fri 15:00
```

**② Ask the assistant what’s wrong.** In a chat app, paste the two lines above along with this request.

```text
Use the first line
to fix the reminder.
Keep “Reminder:”.
Name the task.
No time given?
Add “Time unknown.”
Reply in one line.
Don’t send it or
open my calendar.
```

**If the assistant will read the file**, set [**read-only** access](#permission-modes) and limit it to the practice folder. A **sandbox** restricts what it can access. [Pi](https://docs.pi.dev/latest/security) has no built-in sandbox. If you can’t set these limits, use chat instead. A request to wait can’t block writes.

```text
Read only this file:
meeting-copy.txt
What did line 2 add?
Show that line and
suggest a fix.
Don’t edit the file.
```

<a id="permission-modes"></a>
<details markdown="1">
<summary>In a terminal, how do I set read-only access or make it ask before editing files?</summary>

Access is set when the assistant starts, so go to your practice folder first. Then start with one of these lines.

| You want | Assistant | Start with |
|:---|:---|:---|
| Read only, no edits | Claude Code | `claude --permission-mode plan` |
| Read only, no edits | Codex | `codex --sandbox read-only --ask-for-approval never` |
| Ask before editing files | Claude Code | `claude --permission-mode manual` |
| Ask before editing files | Codex | `codex --sandbox read-only --ask-for-approval on-request` |

- **Recent Claude Code versions start in `auto`**, which doesn’t ask before every edit, so choose a mode when you start. You can also press `Shift+Tab` to switch. Check which mode the screen shows before you continue.
- **`plan` blocks the file-editing tools**, but a command it runs while looking around can still change files. Keep using a copy. When it shows a plan and asks whether to start, choose to keep planning. Approving ends read-only mode and starts the edits, and pressing `Shift+Tab` at that point also approves.
- **Codex `read-only` only blocks writing.** It can still read files outside your practice folder. If your computer holds anything it shouldn’t see, use chat instead.
- **One approval can cover several changes.** Before you approve, read which files and lines it wants to change.

For another assistant, check its official permission guide first. Commands checked on 2026-12-22: [Claude Code permission modes](https://code.claude.com/docs/en/permission-modes) and `codex --help` in Codex 0.179.0.

</details>

An never said `15:00`. Check that the copy is still intact before you [edit line 2](#cli-1).

<a id="cli-1"></a>
<a id="hands-on-cli-1-read-the-demo-repo-first-then-make-one-reversible-small-change"></a>
### Hands-on CLI-1: Edit one line and restore the copy

**Goal** — Edit only line 2 of the copy, then undo it.

**In chat**, check the answer and paste it into your copy in place of line 2. For example, “Reminder: poster draft by Friday. Time unknown.”

**Want the assistant to edit the file?** First [make it ask before each edit](#permission-modes), then paste this request. Approve only if the preview changes just line 2. If it needs write access to the whole folder, stay in read-only mode and edit the copy yourself.

```text
Open the copy:
meeting-copy.txt
Edit line 2 only.
Keep “Reminder:”.
Use the task and
date from line 1.
No time given?
Add “Time unknown.”
Show the changes.
Don’t send it.
```

1. **Compare the versions (diff).** Even if the assistant says it’s done, open the copy. Line 1 should match the original. Line 2 should keep “by Friday” and replace `15:00` with “Time unknown.”
2. **Undo the edit.** Paste the [original lines](#practice-copy) back in. Save, reopen and check both lines.

<details markdown="1">
<summary>Know Git? Try a README edit</summary>

1. Use a disposable repo with `README.md` tracked and no `git status --short` output. Start [Aider](https://aider.chat/docs/git.html) with `--no-auto-commits` to prevent auto-commits.
2. In read-only mode, ask for the test command and a proposed `README.md` line. No command? Stop.
3. Verify it. Edit one line. Don't stage, commit or allow other tools to edit.
4. Run `git diff -- README.md`. If only that line changed and nothing is staged, run `git restore -- README.md`. Otherwise stop.
5. Expect no output from `git status --short`.

</details>

You can [check your work](#a1-check) now. The next three questions are optional.

<a id="cli-2"></a>
<a id="hands-on-cli-2-make-sure-the-project-rules-are-read-correctly"></a>
### CLI-2: Will I have to repeat the rule next time?

**Goal** — Save “Mark missing times as unknown” for next time.

[Try two notices in A2](A2-cli-workflow.en.md#cli-5) to see if the assistant picked up the rule.

<a id="cli-3"></a>
<a id="hands-on-cli-3-run-the-same-request-again-with-a-second-harness"></a>
### CLI-3: Will a different assistant ask me before editing?

**Goal** — Find out whether the assistant asks before editing.

The tools, rules and permissions form the assistant’s **harness**. Check what it can read and whether it asks before every edit. No preview? Keep access read-only and edit the copy yourself.

To compare how two assistants read files, [check the same handout link in A2](A2-cli-workflow.en.md#cli-8).

<a id="cli-4"></a>
<a id="hands-on-cli-4-observe-authentication-failure-with-fake-credentials"></a>
### CLI-4: I’m signed in. Why can’t I edit the file?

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

<a id="a1-check"></a>

## ✅ Self-check before A2

- [ ] I know who edited the line and what the assistant had permission to do.
- [ ] I kept “by Friday” and removed the invented `15:00`.
- [ ] I restored the copy and checked both lines against the original.

Next, [reuse a rule in A2](A2-cli-workflow.en.md). Want the assistant to sound like you? [Give it an old reminder](A2-cli-workflow.en.md#style-practice). You can always look up tools in the [CLI guide](../../resources/cli-agents-guide.en.md).

> **Safety** — Examples only in this folder. Keep passwords, keys and login details out of chats, issues, logs and Git.
