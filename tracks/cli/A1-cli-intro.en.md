# A1 — Choose a CLI agent and safely complete your first small task

**CLI** (Command-Line Interface): an interface operated by typed terminal commands.

> [繁體中文](./A1-cli-intro.md) | [简体中文](./A1-cli-intro.zh-Hans.md) | **English**

> [← Back to the main path README](../../README.en.md) · **Track A: CLI Power User** — Stop 1 · [Next: A2](A2-cli-workflow.en.md)

Just want to draft a reminder in an app? Try the [reminder exercise](../../branches/for-everyday-users.en.md#reminder-practice). You won’t need a terminal.

If the reminder is saved as a file, how can you make the assistant change only the wrong line? You will inspect its plan first, then let it edit a copy.

<a id="practice-copy"></a>
## Do only this for now

Create an empty folder with one plain-text file, `meeting-copy.txt`. Copy these two lines into the file and save it.

```text
An: poster by Friday.
Reminder: Fri 15:00
```

Start the assistant in this folder. Need to install one? [Choose a tool](#choose-cli). Check which files it can read. Keep write access off for now.

```text
Read only this file:
meeting-copy.txt
What did line 2 add?
Show the original
and a suggested edit.
Stop. Do not edit or
delete any files.
```

The notes say only “by Friday.” Check that the assistant spotted the extra time and that the file is unchanged. Then go to [CLI-1](#cli-1).

## 📌 Learning Goals

- Tell five roles apart. An **LLM** (Large Language Model) generates replies. A **Provider API** (Application Programming Interface) lets a program call a model service. A **Router** forwards requests. A **Coding agent** helps edit code. A **Local runtime** runs the model on your computer.
- Choose a tool based on the account or local environment you already have.
- Compare the original with the edit (the **diff**), then restore the copy.

<details markdown="1">
<summary>Expand time, prerequisites, account, and cost</summary>

- **Time:** The first read-only pass and plan review can usually be completed in one short session; you can spread CLI-1 through CLI-4 over several days rather than doing them all at once.
- **Prerequisites:** Know how to open a folder in a terminal. See [Stage 0](../../stages/00-foundations.en.md) for a refresher. You can edit the copy in CLI-1 without Git. The optional project exercises use Git.
- **Account:** Prepare a sign-in method supported by the tool you choose, or connect the agent to a local model runtime. If you have no account, start with the selection table and the official Quickstart below.
- **Cost:** Do not guess. Check the day’s official pricing / usage page before you start; this exercise has no model API charge only when the entire flow stays local.
</details>

## 🧩 Five Core Terms First

<div align="center" markdown="1">

| Core term | What it is, in plain language | How A1 uses it | What it is not |
|:---|:---|:---|:---|
| **LLM (Large Language Model)** | The model that generates text or code, like the brain that thinks of answers in a workbench | Claude, GPT, and Gemini are model families | It does not manage the repo, file permissions, or billing |
| **Provider API (model-service entry point)** | The door that lets a tool send a request to one model service | Anthropic, OpenAI, and Gemini APIs handle authentication and billing | It is not a coding agent that edits files |
| **Router** | A transfer station that sends the same request to different providers | [OpenRouter](https://openrouter.ai/docs/faq) can centralize API, routing, and usage | It is not an LLM and does not manage file permissions |
| **Coding agent (coding workbench)** | A workbench that can read files, edit files, and run commands in the terminal | Claude Code, Codex, OpenCode, and Pi are in this group | Its model, provider, and sandbox still need separate checks |
| **Local runtime (local model engine)** | An engine that runs a model on your own computer, like a motor starting the model | [Ollama](https://github.com/ollama/ollama) lets compatible agents call a local model | It is not a coding agent and does not read a repo by itself |

</div>

<a id="choose-cli"></a>
## Choose an entry point from what you already have

<table align="center">
<thead>
<tr><th scope="col">What you already have</th><th scope="col">Entry points to check first</th><th scope="col">Confirm first</th></tr>
</thead>
<tbody>
<tr><th scope="row">An Anthropic account or API</th><td><a href="https://code.claude.com/docs/en/quickstart">Claude Code</a></td><td>Sign-in and permission prompts</td></tr>
<tr><th scope="row">ChatGPT or an OpenAI API</th><td><a href="https://learn.chatgpt.com/docs/codex/cli">Codex CLI</a></td><td>Approval, sandbox, and working directory</td></tr>
<tr><th scope="row">A Google account, API, or Vertex AI</th><td><a href="https://google-gemini.github.io/gemini-cli/">Gemini CLI</a></td><td>Authentication and sandbox</td></tr>
<tr><th scope="row">You want to switch providers or use a local model</th><td><a href="https://opencode.ai/docs/">OpenCode</a>, <a href="https://block.github.io/goose/">goose</a>, <a href="https://aider.chat/docs/">Aider</a>, or <a href="https://pi.dev/docs/latest">Pi</a></td><td>Provider and permission boundaries</td></tr>
<tr><th scope="row">You want a Router or local runtime</th><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a> or <a href="https://ollama.com/">Ollama</a></td><td>They must be paired with a coding agent</td></tr>
</tbody>
</table>

## 📚 Required Reading

- [Claude Code Quickstart](https://code.claude.com/docs/en/quickstart) and [permissions](https://code.claude.com/docs/en/permissions)
- [Codex CLI](https://learn.chatgpt.com/docs/codex/cli)
- [Gemini CLI authentication](https://google-gemini.github.io/gemini-cli/docs/get-started/authentication.html) and [sandbox configuration](https://google-gemini.github.io/gemini-cli/docs/get-started/configuration.html)
- [OpenCode docs](https://opencode.ai/docs/) and [goose docs](https://block.github.io/goose/)
- [Aider docs](https://aider.chat/docs/), [Hermes Agent docs](https://hermes-agent.nousresearch.com/docs/), [Grok Build repo](https://github.com/xai-org/grok-build), and [Pi docs](https://pi.dev/docs/latest)
- [OpenRouter FAQ](https://openrouter.ai/docs/faq) and [Ollama](https://ollama.com/)

Before using a cloud model, check your provider’s current pricing and usage pages. The cost per request and for the chapter as a whole depends on your account, provider, model, input and output token counts, and subscription allowance. To avoid model API charges for this exercise, configure both the agent and the provider to use only local Ollama and make sure nothing else calls a cloud service. Even with a local model, check which files the assistant can read or edit and which commands it can run.
## 🛠 Hands-on Exercises

<a id="cli-1"></a>
<a id="hands-on-cli-1-read-the-demo-repo-first-then-make-one-reversible-small-change"></a>
### Hands-on CLI-1: Edit one line and restore the copy

**Outcome:** Edit just the second line and restore the copy. An ordinary folder is enough. If you want to try Git in a practice project (**demo repo**), see the optional steps below.

Check the plan, then paste this request. When prompted, approve only this edit to line 2 of `meeting-copy.txt`. If the tool requires write access to the whole folder, keep it read-only and make the edit yourself.

```text
Edit only line 2 of
meeting-copy.txt.
Replace “Fri 15:00”
with this text:
by Friday, time unset
Show the edit. Stop.
Do not send anything.
```

1. **Check the edit.** Open the copy. Line 1 should be unchanged. Line 2 should say “time unset” because the exact time is still unknown. If you still see `15:00`, the edit is incomplete.
2. **Restore the copy.** Paste the [original two lines](#practice-copy) back in and save. Reopen the file and compare both lines with the original.

<details markdown="1">
<summary>Optional exercise — compare and undo an edit to a project README with Git</summary>

1. Use a disposable practice project with no keys, personal data, contracts or production settings. Check that Git tracks `README.md` and `git status --short` prints nothing.
2. Give the assistant read-only access. Ask what the project does, how to run its tests and what single line it would add to `README.md`. Stop if it cannot find the test command.
3. Check the command, then approve just that one line. Do not stage or commit it. Keep other assistants from editing the project.
4. Run `git diff -- README.md`. Stop if you see any other edits. Use `git restore -- README.md` only if this is the only edit and you haven’t run `git add` yet.
5. Check that `git status --short` prints nothing again.

</details>

**Optional.** CLI-2 and CLI-3 use a practice Git repository. If you just wanted to edit a file, you can stop here.

<a id="cli-2"></a>
### Hands-on CLI-2: Make sure the project rules are read correctly

**Outcome:** You can use a short rules file to state the project purpose, prohibitions, test command, and delivery format, then verify that the tool followed it.

<details markdown="1">
<summary>Expand project-rule locations and verification for each CLI</summary>

- Claude Code reads the project’s `CLAUDE.md`; Codex uses `AGENTS.md`.
- OpenCode gives `AGENTS.md` priority; `CLAUDE.md` is a compatibility fallback when `AGENTS.md` is absent. Do not create `OPENCODE.md` as a general rules file.
- Gemini CLI commonly uses `GEMINI.md`; goose, Aider, Hermes Agent, Pi, and Grok Build use filenames and loading scopes set by their respective official docs.
- Keep rules limited to content that changes behavior: project purpose, things it must not do, the test command, and the delivery format. Do not put a long API reference into a rules file that loads every time.

Add one observable rule in the demo repo, such as “propose a plan first; do not modify `data/`,” then send a request that triggers it. Finally, inspect the agent’s response and `git diff`.
</details>

<a id="cli-3"></a>
### Hands-on CLI-3: Run the same request again with a second harness

**Outcome** — Give two CLI assistants (harnesses) the same request. Record the model and provider each uses, when it asks for approval, what its sandbox restricts, and how it formats the reply.

<details markdown="1">
<summary>Expand the fair-comparison steps for a second CLI</summary>

Run each tool once in the same clean demo repo with the same prompt and same set of files. Record the date, CLI version, LLM, provider, sign-in method, approval / sandbox settings, whether it actually changed files, and the `git diff` result. Do not start two sessions that can write at the same time; undo the changes after each run before starting the next one.
</details>

<a id="cli-4"></a>
### Hands-on CLI-4: Observe authentication failure with fake credentials

**Outcome** — Use the error message to tell whether sign-in failed, the provider rejected an API key, the model was missing, or a permission or sandbox rule blocked the action. Use fake credentials for this exercise. Keep real keys and passwords out of prompts and logs.

<details markdown="1">
<summary>Expand the safe authentication-error experiment</summary>

In a one-time terminal session, use a value clearly marked as fake, such as `not-a-real-key`; do not change a production shell configuration or shared `.env`. First observe the not-signed-in error; then, in a signed-in CLI, enter an officially nonexistent model name and record the error type and recovery guidance. Clear the fake value immediately after testing, and confirm that the shell history, working directory, and logs contain no real key.

Requests using valid credentials may incur charges; for the first exercise, you can use local Ollama or a provider’s explicitly free quota, based on that day’s official pricing and actual usage.
</details>

## 🎯 Curated Projects

How do you sign in to your tool? Which provider does it use, and what does its sandbox restrict? The [`CLI Agents reference guide`](../../resources/cli-agents-guide.en.md) lists settings and official sources for all 9 tools. We last checked these sources on **2026-08-30 UTC**.

The ratings suggest a reading order, independent of GitHub stars. Once you pick a tool, start with the `⭐⭐⭐⭐⭐` entries for that tool. You can skip installing the others.

<table align="center">
<thead>
<tr><th scope="col">Category</th><th scope="col">Project</th><th scope="col">Rating</th><th scope="col">Best for</th><th scope="col">Watch first</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Official model ecosystems</th><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>People using the Anthropic ecosystem</td><td>Keep the permission prompt; start in a demo repo</td></tr>
<tr><td><a href="https://github.com/openai/codex">codex</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>People with ChatGPT or an OpenAI API</td><td>Confirm approval, sandbox, and working directory</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli">gemini-cli</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>People with Google auth or Vertex AI</td><td>Confirm authentication and sandbox first</td></tr>
<tr><td><a href="https://github.com/xai-org/grok-build">grok-build</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>People trying the xAI ecosystem or a new tool</td><td>Observe in a demo repo; do not make it your first production tool</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Provider-flexible</th><td><a href="https://github.com/anomalyco/opencode">opencode</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>People switching providers or using a compatible endpoint</td><td><code>AGENTS.md</code> has priority; check permission settings</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose">goose</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>People using CLI, desktop, and extensions</td><td>Start with low-privilege extensions</td></tr>
<tr><td><a href="https://github.com/Aider-AI/aider">aider</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>People who value git diff and commit workflows</td><td>Understand its git auto-commit behavior</td></tr>
<tr><td><a href="https://github.com/earendil-works/pi">pi</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>People extending a small core with extensions, skills, or RPC</td><td>No built-in sandbox; use a container or VM when isolation is needed</td></tr>
<tr><td><a href="https://github.com/NousResearch/hermes-agent">hermes-agent</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>People using one agent in terminal, desktop, or chat</td><td>Enable provider, Skill, and MCP permissions one at a time</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Router / local engine</th><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>People switching providers through one API</td><td>It is a Router and still needs an agent</td></tr>
<tr><td><a href="https://github.com/ollama/ollama">ollama</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>People running models on their own computer</td><td>It is a local runtime and still needs an agent</td></tr>
</tbody>
</table>
<details markdown="1">
<summary>Expand the shortest way to distinguish “tool, Router, and local runtime”</summary>

- Claude Code, Codex, Gemini CLI, OpenCode, goose, Aider, Hermes Agent, Grok Build, and Pi: CLI agents / harnesses that receive tasks and operate in the working directory.
- OpenRouter: a Router that sends an agent’s request to a provider; it does not manage your file permissions.
- Ollama: a runtime for running models locally; it does not read a repo by itself and must be called by an agent that supports it.
- When unsure, ask only three questions: Who runs the model? Who forwards the request? Who can read and write my files?
</details>

## ✅ Self-check before A2

- [ ] I can explain the five roles in my own words. For example, OpenRouter forwards requests and Ollama runs a model on my computer.
- [ ] I kept the practice file read-only until I checked the plan, then approved a one-line edit.
- [ ] I checked the diff for one small change and can undo it.
- [ ] I know how to sign in to my CLI, which provider it uses, which actions need my approval, and what the sandbox restricts.

Want the assistant to remember “Never guess a missing time”? Continue to [A2 — Build a reusable CLI workflow](A2-cli-workflow.en.md). To compare the tools’ official status again, return to [`resources/cli-agents-guide.en.md`](../../resources/cli-agents-guide.en.md).

> **Safety reminder** — For your first exercise, stay out of folders that contain secrets or grant access to production systems. Keep confirmation prompts enabled. Never paste API keys, browser tokens, or authentication files into prompts, issues, or logs, or commit them to Git.
