> [繁體中文](./setup-guide.md) | [简体中文](./setup-guide.zh-Hans.md) | **English**

# 🚀 From Zero — Setup Guide for People Without a Development Background

> [← Back to the main roadmap README](../README.en.md)

<!-- freshness: canonical=resources/setup-guide.md; verified_on=2026-12-16; scope=install-paths,api-keys,authentication,provider-entrypoints,project-status; max_age_days=90 -->

Just want to chat with AI? Start in your browser. To ask a model a question from your own program, check the table and follow steps A, B and C.

Already familiar with Python, Git, the terminal and how to protect an **API Key**? Go straight to [Stage 1](../stages/01-llm-basics.en.md).

## 📌 What This Guide Will Help You Complete

- Distinguish Web Chat, Desktop, IDE, **CLI Agent**, and **API** so you no longer treat them as the same kind of tool.
- Understand why an **API Key** is like a password and where it must not be placed.
- Use `uv` to prepare Python 3.12 without first learning a pile of package-management details.
- Copy a Python program and actually receive a model response.
- Know when to go to Stage 1 and when to go to B4.

<details markdown="1">
<summary>View time, device, and prerequisites</summary>

- Web Chat only: you can start in a few minutes.
- Complete the API quick start: usually about 20–40 minutes; account review, payment setup, and network conditions may make it longer.
- You need: a Windows, macOS, or Linux computer where you can install software, plus an account that can open the provider Console.
- You do not need: prior programming experience, knowledge of Git branches, or a full IDE installed.

Company or school computers may prohibit installing programs or creating API keys. If that happens, ask an administrator; do not bypass the restriction.

</details>

<a id="-choose-one-door-first"></a>

## 🚪 Choose a Task

The table shows five ways to get started. Find your task and try the first action in that row.

<div align="center" markdown="1">

| What you want to do | Tool | First action |
|:---|:---|:---|
| Chat with a model first | **Web Chat**: conversation in a browser | Open [Claude](https://claude.ai), [ChatGPT](https://chatgpt.com), [Gemini](https://gemini.google.com), or [Mistral Vibe](https://chat.mistral.ai) |
| Chat or handle files in a computer app | **Desktop App**: a chat interface installed on your computer | Install it from the product's official download page |
| Get help while writing code | An **IDE Assistant** works inside your editor | See the [developer branch](../branches/for-developer.en.md) |
| Let an assistant read or edit files and run commands in a specific folder | A **CLI Agent** runs in your terminal | See the [CLI Agents guide](cli-agents-guide.en.md) |
| Call a model from your own program | An **API** lets your program send a request to a model service | Follow A → B → C below |

</div>

<details markdown="1">
<summary>View the complete official entry points for Web, Desktop, IDE, and CLI</summary>

The table below is an entry-point list, not a ranking. The recommendation rating means “how suitable is it as a starting point for this learning roadmap.”

<table align="center">
<thead><tr><th scope="col">Type</th><th scope="col">Official entry point / project</th><th scope="col">Know this first</th><th scope="col">Recommendation</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Web Chat</th><td><a href="https://claude.ai"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="middle" /> Claude</a></td><td>Cloud chat interface; plans and features vary by account and region</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://chatgpt.com"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../resources/ui/brands/openai.svg" alt='' width="24" height="24" align="middle" /></picture> ChatGPT</a></td><td>Cloud chat interface; a ChatGPT subscription is not OpenAI API credit</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://gemini.google.com"><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt='' width="24" height="24" align="middle" /> Gemini</a></td><td>Cloud chat interface; check data permissions before connecting services</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://chat.mistral.ai"><img class="aaz-brand-icon" src="../resources/ui/brands/mistral.svg" alt='' width="24" height="24" align="middle" /> Mistral Vibe</a></td><td>Formerly Le Chat. Start a quick conversation in Vibe Work.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Desktop</th><td><a href="https://claude.com/download"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="middle" /> Claude Desktop</a></td><td>Windows, macOS and Linux. The Linux beta supports Ubuntu and Debian.</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://chatgpt.com/download"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../resources/ui/brands/openai.svg" alt='' width="24" height="24" align="middle" /></picture> ChatGPT Desktop</a></td><td>Use the official download page for platform requirements</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://gemini.google/mac"><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt='' width="24" height="24" align="middle" /> Gemini for desktop</a></td><td>Download the Windows or macOS app, or use Gemini in a browser.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://lmstudio.ai/download">LM Studio</a></td><td>Local-model runtime and graphical interface; you still manage models, hardware, and file permissions</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">IDE／Editor</th><td><a href="https://docs.grok.com/build"><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt='' width="24" height="24" align="middle" /> Grok Build (formerly Cursor)</a></td><td>AI editor; confirm every edit and terminal action</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://devin.ai/desktop">Devin Desktop (formerly Windsurf)</a></td><td>Windsurf's current desktop coding-agent / IDE surface; still check tool permissions and plans</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://cline.bot"><img class="aaz-brand-icon" src="../resources/ui/brands/cline.svg" alt='' width="24" height="24" align="middle" /> Cline</a></td><td>VS Code coding agent; start with low permissions</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://zed.dev/ai">Zed AI</a></td><td>AI features in the Zed editor</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/features/copilot"><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt='' width="24" height="24" align="middle" /> GitHub Copilot</a></td><td>Available in GitHub, IDEs, and other interfaces; permissions differ by interface</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">CLI Agent</th><td><a href="https://code.claude.com/docs/en/quickstart"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="middle" /> Claude Code</a></td><td>Keep the permission prompt enabled first; begin with a small folder</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/openai/codex"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt='' width="24" height="24" align="middle" /> OpenAI Codex</a></td><td>Coding agent; confirm its sandbox, approval, and diff</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli"><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt='' width="24" height="24" align="middle" /> Gemini CLI</a></td><td>For enterprise Gemini Code Assist. Free individual accounts and Google AI Pro or Ultra users should use Antigravity CLI.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/anomalyco/opencode"><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt='' width="24" height="24" align="middle" /> OpenCode</a></td><td>Multi-provider coding agent / harness, not a model router</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose"><img class="aaz-brand-icon" src="../resources/ui/brands/goose.svg" alt='' width="24" height="24" align="middle" /> goose</a></td><td>Connects to providers and extensions; narrow tool permissions first</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://aider.chat/docs/">Aider</a></td><td>Git-first pair programmer; auto-commit does not mean you can skip review</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/NousResearch/hermes-agent"><img class="aaz-brand-icon" src="../resources/ui/brands/hermes-agent.svg" alt='' width="24" height="24" align="middle" /> Hermes Agent</a></td><td>General-purpose agent; try small tasks in an isolated environment first</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
</table>

<small>Mistral Vibe name verified · 2026-12-06 UTC · <a href="https://docs.mistral.ai/vibe">Official Vibe overview</a></small>

</details>

## 🧩 Seven Core Terms to Distinguish

- **Chat Surface**: the screen where you type, paste files, and read replies, such as Claude.ai. It is not a model API.
- **API**: the entry point where a program sends a request and receives a result. People usually do not chat directly on an API screen.
- **API Key**: a secret string that tells a service which account this program may use. Whoever obtains it may spend your credit.
- **Environment Variable**: a small drawer for handing settings to a program. The program can read it without the secret being written in source code.
- **Runtime**: what actually runs a program; Python is a runtime, and Ollama is a local-model runtime.
- **Package Manager**: helps install and run packages written by others. This guide uses `uv`.
- **CLI Agent**: an Agent that reads files, edits files, and runs tools in the terminal. It is not an API Provider or a single model.

## 📚 Required Reading and Official Starting Points

If your screen looks different, check the official instructions below.

<table align="center">
<thead><tr><th scope="col">Category</th><th scope="col">Official resource</th><th scope="col">What it helps you do</th><th scope="col">Recommendation</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Claude API</th><td><a href="https://platform.claude.com/docs/en/get-started">Claude API Quickstart</a></td><td>Create a key and send the first request</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://platform.claude.com/docs/en/api/sdks/python">Anthropic Python SDK</a></td><td>Confirm Python requirements, environment variables, and the current code shape</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
</tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Python tools</th><td><a href="https://docs.astral.sh/uv/getting-started/installation/">uv Installation</a></td><td>Install or update uv for your operating system</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">CLI basics</th><td><a href="https://code.claude.com/docs/en/terminal-guide">Claude Code Terminal Guide</a></td><td>Open a terminal for the first time, change folders, and run commands</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Secret security</th><td><a href="https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning">GitHub Secret Scanning</a></td><td>Understand why secrets must not enter Git history</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr></tbody>
</table>

<a id="a--get-your-first-api-key-about-10-minutes"></a>

## 🛠 A — Get Your First API Key

For the cloud exercise, follow the Claude API instructions below. API usage is billed separately from a Claude.ai subscription. For the local exercise, return to the Ollama steps in Stage 1.

1. Open the [Claude Console](https://platform.claude.com/).
2. In **API Keys**, create a personal key for this exercise. Choose yourself as the **Linked account** and limit the key to one workspace.
3. Choose a short expiration period. The example below uses a key scoped to one workspace. If you only have an organization-wide key, follow the [official instructions](https://platform.claude.com/docs/en/manage-claude/api-keys) to add the `anthropic-workspace-id` header.
4. Copy the key and put it in a password manager first; do not paste it into a chat window.
5. Check billing / usage in the Console first; if your account offers a spend limit or alert, set it to a small amount you can accept before calling the API.

**Three API Key rules:**

- **Do not paste** it into chat, group chats, email, issues, or screenshots.
- **Do not write** it into Python source code or Git history.
- **Do not share** one key across many projects; revoke it when you no longer need it.

<details markdown="1">
<summary>View other Cloud APIs and the local Runtime</summary>

The table below lists only current official entry points. Click the official pages for prices, free quotas, and available models; this getting-started guide does not freeze them.

<table align="center">
<thead><tr><th scope="col">Type</th><th scope="col">Official entry point</th><th scope="col">Compatibility / limits</th><th scope="col">Recommendation</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Cloud API</th><td><a href="https://platform.openai.com/docs/quickstart">OpenAI API</a></td><td>Official SDK and API; a ChatGPT subscription is not API billing</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://ai.google.dev/gemini-api/docs/openai">Gemini API</a></td><td>Google officially documents compatibility with OpenAI libraries</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://docs.api.nvidia.com/nim/reference/llm-apis">NVIDIA NIM</a></td><td>Check the endpoint for its supported API shape and models</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://api-docs.deepseek.com/">DeepSeek API</a></td><td>Official documentation provides an OpenAI-compatible way to use it</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://platform.kimi.com/docs/api/overview">Kimi API</a></td><td>Use the official Console for the region, endpoint, and models</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://help.aliyun.com/en/model-studio/base-url">Alibaba Model Studio／Qwen</a></td><td>Use the corresponding base URL for your region; the official service provides an OpenAI-compatible endpoint</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://docs.z.ai/api-reference/introduction">Z.ai／GLM API</a></td><td>Use the current endpoint in the official reference</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Local Runtime</th><td><a href="https://docs.ollama.com/api/openai-compatibility">Ollama</a></td><td>Compatible with only part of the OpenAI API; you must download local models separately</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr></tbody>
</table>

Local inference has no provider model API bill, but you remain responsible for hardware, electricity, download time, device security, files, and logs. For the complete path, see the [Cookbook local LLM walkthrough](cookbook.en.md#6-local-llm--cli-agent-quick-walkthrough).

**Want to be sure your data stays on your own computer?** Try reading these two notes first.

- Ollama also offers [cloud models](https://docs.ollama.com/cloud). To use only local models, follow the [FAQ](https://docs.ollama.com/faq) and set `disable_ollama_cloud` or `OLLAMA_NO_CLOUD=1`.
- Once you’ve downloaded a model, LM Studio can [work offline](https://lmstudio.ai/docs/app/offline). To see which features connect to the internet, read the [privacy page](https://lmstudio.ai/app-privacy).

This repo currently uses these practice tags: `gemma4:e4b` for Stages 1–2, `qwen2.5:3b` for Tool Use／ReAct in B4 and C1–C3, and `qwen3.5:4b` for Eval／Observability／Streaming／Deploy in C4. These are curriculum defaults, not a universal model ranking.

</details>

<a id="b--install-your-local-environment-about-10-minutes"></a>

<a id="install-python"></a>

## 🛠 B — Set Up the Python Runtime

Here `uv` manages both Python and packages. Install `uv` first:

macOS, Linux, or WSL:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows PowerShell:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close and reopen the terminal, then copy these in order:

```bash
uv --version
uv python install 3.12
uv run --python 3.12 python --version
```

When you see `Python 3.12`, skip to C for `hello-claude.py`. For the C1 exercises, set up the virtual environment below.

<details markdown="1">
<summary>View operating-system alternatives if installation fails</summary>

- On Windows, you can use `winget install --id=astral-sh.uv -e`.
- On macOS, you can use `brew install uv`.
- You can also download a release binary from the [official uv installation page](https://docs.astral.sh/uv/getting-started/installation/).
- If your company blocks installation scripts, stop and ask an administrator for an approved method; do not force your way past security software.

Already having Python 3.10–3.14 is fine; `uv` will find an available Python. The commands above simply prepare a consistent 3.12 for this tutorial.

</details>

<a id="stage-3"></a>
### C1

Open a terminal in the project root (the folder with `examples/stage-3`). If `.venv` is missing, create it with `pip` included. This virtual environment keeps packages local to the project.

```bash
uv venv --python 3.12 --seed .venv
```

In each new terminal, activate the environment from the project root.

- macOS/Linux (bash or zsh) — `source .venv/bin/activate`
- Windows PowerShell — `.\.venv\Scripts\Activate.ps1`
- Windows Command Prompt (cmd) — `.venv\Scripts\activate.bat`

If PowerShell blocks the script, open Command Prompt (cmd) in the project root and run the last line above.

Run `python -m pip --version` in the same window. Look for `.venv` in the path and `python 3.12`. Keep using this window for [C1](../stages/03-tool-use-and-hello-agent.en.md).

<a id="c--run-your-first-hello-claudepy-about-5-minutes"></a>

## 🛠 C — Run Your First `hello-claude.py`

### 1. Create an Exercise Folder

PowerShell, macOS, and Linux terminals can all use:

```bash
mkdir my-first-llm
cd my-first-llm
```

Use a text editor, such as VS Code, to create the following files in `my-first-llm`. Keep the exact filenames when saving; do not add `.txt`.

### 2. Create `.gitignore` First

Create a file named `.gitignore` and paste in:

```gitignore
.env
__pycache__/
*.pyc
```

Exclude `.env` first, before creating the secret file, to reduce the chance of accidentally adding it to Git.

### 3. Create `.env` Next

Create a file named `.env`. Replace the placeholder with your own key; do not paste a real key into this document or commit it:

```dotenv
ANTHROPIC_API_KEY=PASTE_YOUR_KEY_HERE
```

### 4. Copy the Python Program

Create `hello-claude.py`:

```python
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic()  # Read the key from ANTHROPIC_API_KEY

message = client.messages.create(
    model="claude-sonnet-5-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Introduce yourself in one sentence."}],
)

for block in message.content:
    if block.type == "text":
        print(block.text)
```

### 5. Run It Directly

```bash
uv run --python 3.12 --with anthropic --with python-dotenv python hello-claude.py
```

When the model prints an introduction, Python, the packages, the API key, and the network are all connected.

<details markdown="1">
<summary>View common errors and safe recovery</summary>

<div align="center" markdown="1">

| What you see | What it usually means | Do this first |
|:---|:---|:---|
| `401`／`authentication_error` | The key was not read, has expired, or was pasted incorrectly | Revoke any questionable key; confirm the filename is `.env`, then create a new key |
| `429` / `rate_limit_error` | Request rate or spending limit reached | Check the error message and Console usage. Follow `retry-after` when present. If you hit a spending cap, wait until access resumes. |
| `ModuleNotFoundError` | You did not use the environment from this `uv run --with ...` command | Copy the full run command; do not run only `python hello-claude.py` |
| `uv` not found | The post-install terminal has not read the new PATH | Close and reopen the terminal; then check the official uv installation page |
| Connection error | A network, proxy, firewall, or service-status problem | Check the provider status page first; ask your company / school administrator about managed networks |

</div>

If a key has appeared in Git, chat, a screenshot, or a public log, deleting the text is not enough; revoke it in the Console immediately and create a new key.

</details>

<a id="d--install-claude-code-for-the-first-time-about-10-minutes-needed-for-stage-5--for-developer"></a>

## 🛠 D — Open Claude Code for the First Time

This is the entry point for B4, not a requirement for completing the API quick start. Claude Code now prefers the native installer; you do not need to install Node.js first.

macOS, Linux, or WSL:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Windows PowerShell:

```powershell
irm https://claude.ai/install.ps1 | iex
```

After installation, run `claude --version` first, then run `claude` in a small exercise folder. See [Claude Code Installation](https://code.claude.com/docs/en/installation) for complete requirements and other installation methods.

<details markdown="1">
<summary>View login, system requirements, and your first CLAUDE.md</summary>

Claude Code currently requires one of the Claude plans, a Console account, or a supported cloud provider listed by the official documentation; the free Claude.ai plan does not include Claude Code. After running `claude`, follow the browser login prompt; see [Authentication](https://code.claude.com/docs/en/authentication) for identity details.

The current basic requirements include a supported Windows, macOS, or Linux system, at least 4 GB RAM, an internet connection, and an available shell. Windows can use PowerShell natively; consider WSL 2 when you need a Linux toolchain or sandbox.

You can create `CLAUDE.md` in the project root:

```markdown
# What this project does
This is a small learning project.

# Working rules
- Say which files you plan to change before editing them.
- Do not read or modify `.env`.
- Do not commit automatically; let me review the diff first.
- Ask before deleting files, installing packages, or using the network.

# Done when
- Run the smallest relevant test.
- Explain what changed, what you tested, and what risks remain.
```

`CLAUDE.md` is project instructions, not a security sandbox. Tool permissions, approval, version control, and human review still need to remain in place.

</details>

<a id="e--your-first-skill-example-about-5-minutes-needed-for-stage-53"></a>

## 🛠 E — Create Your First Skill

This is an extension for B4 5.3. A **Skill** is a reusable folder with a name, description, and operating instructions; it does not automatically become a security permission.

First action: create `.claude/skills/hello-skill/SKILL.md`.

<details markdown="1">
<summary>View a directly copyable SKILL.md</summary>

```markdown
---
name: hello-skill
description: When the user explicitly asks for a greeting, reply in two languages.
---

When the user asks for a greeting:

1. Say hello once in Traditional Chinese.
2. Say hello once in English.
3. Do not read files, use the network, or run other tools.
```

Open `claude` in that project and enter “Please say hello.” Seeing both languages, with no extra actions, means you are done.

For fuller responsibility boundaries, see [B4 5.3 — Skills](../stages/05-claude-code-ecosystem.en.md#53--skills-on-demand-procedure-cards); for more examples, see the [Cookbook](cookbook.en.md).

</details>

## ✅ Completion Check

Once any one of the following is true, you can leave this guide; you do not need to install every entry point:

- I can complete one conversation in Web Chat and know that it is not an API.
- I completed A → B → C and saw `hello-claude.py` print a model response.
- I chose the CLI path and can state the CLI Agent's working folder and permission scope.

Also confirm:

- A real API key has not appeared in source code, Git, chat, screenshots, or logs.
- I know how to revoke a key and know that API billing and chat subscriptions are separate.
- I did not skip diffs, tests, or human confirmation just because a tool can execute automatically.

## Where to Go Next

<div align="center" markdown="1">

| What you want to do now | Next stop |
|:---|:---|
| Understand models, Tokens, Context Windows, and APIs | [Stage 1 — LLM Basics](../stages/01-llm-basics.en.md) |
| Learn Prompt directly | [Stage 2 — Prompt Engineering](../stages/02-prompt-engineering.en.md) |
| Work with a CLI Agent | [B1 — CLI Basics](../tracks/cli/A1-cli-intro.en.md) |
| Understand Claude Code, MCP, Skills, Plugins, and Subagents | [B4 — Connect a tool, with Claude Code parts in the second half](../stages/05-claude-code-ecosystem.en.md) |
| Use local models | [Cookbook: local LLM walkthrough](cookbook.en.md#6-local-llm--cli-agent-quick-walkthrough) |
| Still cannot distinguish OpenRouter, Ollama, OpenCode, or Pi | [Glossary: distinguish five tool identities](glossary.en.md#-separate-five-tool-identities-first) |

</div>

<small>Installation, sign-in and tool links checked on 2026-12-16 UTC.</small>
