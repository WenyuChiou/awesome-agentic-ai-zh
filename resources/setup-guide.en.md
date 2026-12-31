> [繁體中文](./setup-guide.md) | [简体中文](./setup-guide.zh-Hans.md) | **English**

# 🚀 From Zero — A Setup Guide for Beginners

> [← Back to the main route](../README.en.md)

<!-- freshness: canonical=resources/setup-guide.md; verified_on=2026-12-16; scope=install-paths,api-keys,authentication,provider-entrypoints,project-status; max_age_days=90 -->

Just want to chat with AI? Start in your browser. To ask a model a question from your own program, follow Steps 1, 2 and 3.

Already familiar with Python, Git, the terminal and how to protect an **API Key**? Go straight to [Stage 1](../stages/01-llm-basics.en.md).

## 📌 What this guide will help you complete

- Tell Web Chat, Desktop, IDE, **CLI Agent**, and **API** apart.
- Understand why an **API Key** is like a password and where not to put it.
- Use `uv` to prepare Python 3.12. You don’t need to learn package management first.
- Copy a Python program and get a reply from a model.
- Know which chapter to open next.

<details markdown="1">
<summary>View time, device, and prerequisites</summary>

- Web Chat only: you can start in a few minutes.
- Steps 1–3: usually 20–40 minutes. Account review, payment setup and your network may add time.
- You need: a Windows, macOS or Linux computer where you can install software. For the cloud version, also an account that can sign in to the Console.
- You do not need: programming experience, Git, or a full set of developer tools.

A company or school computer may block installs or API keys. Ask an administrator. Don’t work around it.

</details>

<a id="-choose-one-door-first"></a>

## 🧭 Choose a task

Find your task in the table and try the first action in that row.

<div align="center" markdown="1">

| What you want to do | Tool | First action |
|:---|:---|:---|
| Chat with a model first | **Web Chat**: conversation in a browser | Open [Claude](https://claude.ai), [ChatGPT](https://chatgpt.com), [Gemini](https://gemini.google.com), or [Mistral Vibe](https://chat.mistral.ai) |
| Chat or handle files in a computer app | **Desktop App**: a chat interface installed on your computer | Install it from the product's official download page |
| Get help while writing code | An **IDE Assistant** works inside your editor | See the [developer branch](../branches/for-developer.en.md) |
| Let an assistant read or edit files and run commands in a specific folder | A **CLI Agent** runs in your terminal | See the [CLI agents guide](cli-agents-guide.en.md) |
| Call a model from your own program | An **API** lets your program send a request to a model service | Follow Steps 1, 2 and 3 below |

</div>

<details markdown="1">
<summary>View the complete official entry points for Web, Desktop, IDE, and CLI</summary>

The table below is an entry-point list, not a ranking. The recommendation rating means “how suitable is it as a starting point for this learning roadmap.”

<table align="center">
<thead><tr><th scope="col">Type</th><th scope="col">Official entry point / project</th><th scope="col">Know this first</th><th scope="col">Rating</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Web Chat</th><td><a href="https://claude.ai"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> Claude</a></td><td>Cloud chat interface; plans and features vary by account and region</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://chatgpt.com"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../resources/ui/brands/openai.svg" alt='' width="24" height="24" align="absmiddle" /></picture> ChatGPT</a></td><td>Cloud chat interface; a ChatGPT subscription is not OpenAI API credit</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://gemini.google.com"><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt='' width="24" height="24" align="absmiddle" /> Gemini</a></td><td>Cloud chat interface; check data permissions before connecting services</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://chat.mistral.ai"><img class="aaz-brand-icon" src="../resources/ui/brands/mistral.svg" alt='' width="24" height="24" align="absmiddle" /> Mistral Vibe</a></td><td>Formerly Le Chat. Start a quick conversation in Vibe Work.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Desktop</th><td><a href="https://claude.com/download"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> Claude Desktop</a></td><td>Windows, macOS and Linux. The Linux beta supports Ubuntu and Debian.</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://chatgpt.com/download"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../resources/ui/brands/openai.svg" alt='' width="24" height="24" align="absmiddle" /></picture> ChatGPT Desktop</a></td><td>Use the official download page for platform requirements</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://gemini.google/mac"><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt='' width="24" height="24" align="absmiddle" /> Gemini for desktop</a></td><td>Download the Windows or macOS app, or use Gemini in a browser.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://lmstudio.ai/download">LM Studio</a></td><td>Local-model runtime and graphical interface; you still manage models, hardware, and file permissions</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">IDE/Editor</th><td><a href="https://docs.grok.com/build"><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt='' width="24" height="24" align="absmiddle" /> Grok Build (formerly Cursor)</a></td><td>Code editor with AI built in. Look before each edit or command</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://devin.ai/desktop">Devin Desktop (formerly Windsurf)</a></td><td>Windsurf's new name. Check tool permissions and plans first</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://cline.bot"><img class="aaz-brand-icon" src="../resources/ui/brands/cline.svg" alt='' width="24" height="24" align="absmiddle" /> Cline</a></td><td>Coding agent inside VS Code. Start with few permissions</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://zed.dev/ai">Zed AI</a></td><td>AI features in the Zed editor</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/features/copilot"><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt='' width="24" height="24" align="absmiddle" /> GitHub Copilot</a></td><td>Works in GitHub, editors and more. Permissions differ in each</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">CLI Agent</th><td><a href="https://code.claude.com/docs/en/quickstart"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> Claude Code</a></td><td>Let it ask before each action. Start with a small folder</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/openai/codex"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt='' width="24" height="24" align="absmiddle" /> OpenAI Codex</a></td><td>Check that it runs in a sandbox, asks first and shows what changed</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli"><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt='' width="24" height="24" align="absmiddle" /> Gemini CLI</a></td><td>For enterprise Gemini Code Assist. Free individual accounts and Google AI Pro or Ultra users should use Antigravity CLI.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/anomalyco/opencode"><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt='' width="24" height="24" align="absmiddle" /> OpenCode</a></td><td>Coding agent that works with models from many companies</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose"><img class="aaz-brand-icon" src="../resources/ui/brands/goose.svg" alt='' width="24" height="24" align="absmiddle" /> goose</a></td><td>Connects to many models and add-ons. Limit its tools first</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://aider.chat/docs/">Aider</a></td><td>Works through Git and commits for you. Read each commit yourself</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/NousResearch/hermes-agent"><img class="aaz-brand-icon" src="../resources/ui/brands/hermes-agent.svg" alt='' width="24" height="24" align="absmiddle" /> Hermes Agent</a></td><td>General-purpose agent; try small tasks in an isolated environment first</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
</table>

<small>Mistral Vibe name verified · 2026-12-06 UTC · <a href="https://docs.mistral.ai/vibe">Official Vibe overview</a></small>

</details>

## 🧩 Seven core terms to distinguish

- **Chat Surface**: the screen where you type, paste files, and read replies, such as Claude.ai. It is not a model API.
- **API**: the entry point where a program sends a request and receives a result. People usually do not chat directly on an API screen.
- **API Key**: a secret string that tells a service which account this program may use. Whoever obtains it may spend your credit.
- **Environment Variable**: a small drawer for handing settings to a program. The program can read it, so the secret stays out of your code.
- **Runtime**: the software that actually runs things. Python runs programs. Ollama runs models on your computer.
- **Package Manager**: helps install and run packages written by others. This guide uses `uv`.
- **CLI Agent**: an assistant that reads files, edits them and runs tools in the terminal. It is not a model or an API service.

## 📚 Required reading and official starting points

If your screen looks different, check the official instructions below.

<table align="center">
<thead><tr><th scope="col">Category</th><th scope="col">Official resource</th><th scope="col">What it helps you do</th><th scope="col">Rating</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Claude API</th><td><a href="https://platform.claude.com/docs/en/get-started">Claude API Quickstart</a></td><td>Create a key and send the first request</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://platform.claude.com/docs/en/api/sdks/python">Anthropic Python SDK</a></td><td>Confirm Python requirements, environment variables, and the current code shape</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
</tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Python tools</th><td><a href="https://docs.astral.sh/uv/getting-started/installation/">uv Installation</a></td><td>Install or update uv for your operating system</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">CLI basics</th><td><a href="https://code.claude.com/docs/en/terminal-guide">Claude Code Terminal Guide</a></td><td>Open a terminal for the first time, change folders, and run commands</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Secret security</th><td><a href="https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning">GitHub Secret Scanning</a></td><td>Understand why secrets must not enter Git history</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr></tbody>
</table>

<a id="a--get-your-first-api-key-about-10-minutes"></a>

<a id="-a--get-your-first-api-key"></a>
## 🔑 Step 1 — Get your first API key

For the cloud exercise, follow the Claude API steps below. API usage is billed separately from a Claude.ai subscription. For the local exercise, skip this step, finish [Step 2](#install-python), then return to the [local exercise in Stage 1](../stages/01-llm-basics.en.md#how-do-i-start-the-first-exercise).

1. Open the [Claude Console](https://platform.claude.com/).
2. In **API Keys**, create a personal key for this exercise. Choose yourself as the **Linked account** and limit the key to one workspace.
3. Choose a short expiration period. The example below uses a key scoped to one workspace. If you only have an organization-wide key, follow the [official instructions](https://platform.claude.com/docs/en/manage-claude/api-keys) to add the `anthropic-workspace-id` header.
4. Copy the key and save it in a password manager. Don’t paste it into a chat.
5. Check billing and usage in the Console. If you can set a spend limit or an alert, pick a small amount before you call the API.

**Three API Key rules:**

- **Do not paste** it into chats, email, GitHub issues or screenshots.
- **Do not write** it into code or Git history.
- **Do not share** it. Use one key per project and revoke it when you’re done.

<details markdown="1">
<summary>Want another company’s API, or a model on your own computer?</summary>

These are the official pages. Prices, free quotas and models change often, so check there.

<table align="center">
<thead><tr><th scope="col">Type</th><th scope="col">Official entry point</th><th scope="col">Compatibility / limits</th><th scope="col">Rating</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Cloud API</th><td><a href="https://platform.openai.com/docs/quickstart">OpenAI API</a></td><td>A ChatGPT subscription and the API are billed separately</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://ai.google.dev/gemini-api/docs/openai">Gemini API</a></td><td>Works with OpenAI’s packages. See the official notes</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://docs.api.nvidia.com/nim/reference/llm-apis">NVIDIA NIM</a></td><td>Each address supports different formats and models. Check the official page</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://api-docs.deepseek.com/">DeepSeek API</a></td><td>Official documentation provides an OpenAI-compatible way to use it</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://platform.kimi.com/docs/api/overview">Kimi API</a></td><td>Use the official Console for the region, endpoint, and models</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://help.aliyun.com/en/model-studio/base-url">Alibaba Model Studio/Qwen</a></td><td>Use the corresponding base URL for your region; the official service provides an OpenAI-compatible endpoint</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://docs.z.ai/api-reference/introduction">Z.ai/GLM API</a></td><td>Use the current endpoint in the official reference</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Local Runtime</th><td><a href="https://docs.ollama.com/api/openai-compatibility">Ollama</a></td><td>Compatible with only part of the OpenAI API; you must download local models separately</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr></tbody>
</table>

A model on your own computer has no API bill. Hardware, electricity, download time and file safety are still up to you. For all the steps, see the [local model walkthrough in the Cookbook](cookbook.en.md#6-edit-code-with-a-model-on-your-own-computer).

**Want to be sure your data stays on your own computer?** Try reading these two notes first.

- Ollama also offers [cloud models](https://docs.ollama.com/cloud). To use only local models, follow the [FAQ](https://docs.ollama.com/faq) and set `disable_ollama_cloud` or `OLLAMA_NO_CLOUD=1`.
- Once you’ve downloaded a model, LM Studio can [work offline](https://lmstudio.ai/docs/app/offline). To see which features connect to the internet, read the [privacy page](https://lmstudio.ai/app-privacy).

The exercises here mainly use these local models: `gemma4:e4b` for Stages 1–2, `qwen2.5:3b` for C1–C4, `qwen3-embedding:0.6b` for C2–C4, and `qwen3.5:4b` for the optional C4 exercises. These are our defaults, not a ranking.

</details>

<a id="b--install-your-local-environment-about-10-minutes"></a>

<a id="-b--set-up-the-python-runtime"></a>

<a id="install-python"></a>

## 📦 Step 2 — Set up the Python runtime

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

`Python 3.12` on the last line means it worked.

- Came from Stage 1 or the Python example? Go back and carry on.
- Trying a cloud model? Step 3 runs `hello-claude.py`. It needs a paid API key.
- Doing C1 on Track C? Create the virtual environment below.

<details markdown="1">
<summary>View operating-system alternatives if installation fails</summary>

- On Windows, you can use `winget install --id=astral-sh.uv -e`.
- On macOS, you can use `brew install uv`.
- You can also download a release binary from the [official uv installation page](https://docs.astral.sh/uv/getting-started/installation/).
- If your company blocks installation scripts, stop and ask an administrator for an approved method; do not force your way past security software.

Already having Python 3.10–3.14 is fine; `uv` will find an available Python. The commands above simply prepare a consistent 3.12 for this tutorial.

</details>

<a id="stage-3"></a>
### Before C1: create a virtual environment

Need the project files? On [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh), choose **Code → Download ZIP** and unzip the file.

Open a terminal in the top folder (it has `examples/stage-3`). No `.venv` yet? Run this once. It keeps practice packages inside this project.

```bash
uv venv --python 3.12 --seed .venv
```

In each new terminal, activate the environment from the project root.

- macOS/Linux (bash or zsh) — `source .venv/bin/activate`
- Windows PowerShell — `.\.venv\Scripts\Activate.ps1`
- Windows Command Prompt (cmd) — `.venv\Scripts\activate.bat`

If PowerShell blocks the script, open Command Prompt (cmd) in the project root and run the last line. cmd has no `cp`; use File Explorer.

Run `python -m pip --version` in the same window. Look for `.venv` in the path and `python 3.12`. Keep using this window for [C1](../stages/03-tool-use-and-hello-agent.en.md).

<a id="c--run-your-first-hello-claudepy-about-5-minutes"></a>

<a id="-c--run-your-first-hello-claudepy"></a>
## 💻 Step 3 — Run your first `hello-claude.py`

### 1. Create an exercise folder

PowerShell, macOS, and Linux terminals can all use:

```bash
mkdir my-first-llm
cd my-first-llm
```

Use a text editor, such as VS Code, to create the following files in `my-first-llm`. Keep the exact filenames; do not add `.txt`.

### 2. Create `.gitignore` first

Create a file named `.gitignore` and paste in:

```gitignore
.env
__pycache__/
*.pyc
```

Exclude `.env` before you create the secret file, so it’s less likely to end up in Git.

### 3. Create `.env` next

Create a file named `.env`. Replace the placeholder with your own key; do not paste a real key into this document or commit it:

```dotenv
ANTHROPIC_API_KEY=PASTE_YOUR_KEY_HERE
```

### 4. Copy the Python program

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

### 5. Run it directly

```bash
uv run --python 3.12 --with anthropic --with python-dotenv python hello-claude.py
```

A one-line introduction means everything is connected. Output is capped at 1,024 tokens, so this run costs about 1 cent at most.

<details markdown="1">
<summary>View common errors and safe recovery</summary>

<div align="center" markdown="1">

| What you see | What it usually means | Do this first |
|:---|:---|:---|
| `401`, `authentication_error` or `Could not resolve authentication method` | The key was not read, has expired or was pasted wrong | Check that the file is named `.env`, not `.env.txt`. Still failing? Revoke the old key and make a new one |
| `429` / `rate_limit_error` | Request rate or spending limit reached | Check the error message and Console usage. Follow `retry-after` when present. If you hit a spending cap, wait until access resumes. |
| `ModuleNotFoundError` | A package is missing | Copy the whole `uv run --with …` line, not only `python hello-claude.py` |
| `uv` not found | The terminal doesn’t know `uv` is installed yet | Close and reopen the terminal. Still missing? See the official uv installation page |
| Connection error | A network, firewall or service problem | Check the provider’s status page. On a company or school network, ask an administrator |

</div>

Did a key appear in Git, a chat or a screenshot? Deleting the text is not enough. Revoke it in the Console right away and make a new one.

</details>

<a id="d--install-claude-code-for-the-first-time-about-10-minutes-needed-for-stage-5--for-developer"></a>

<a id="-d--open-claude-code-for-the-first-time"></a>
## 🤖 Optional — Open Claude Code for the first time

Track B uses a coding agent, and Claude Code is one choice. Install it as shown below. You don’t need Node.js first.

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

Claude Code needs a paid plan, a Console account or a supported cloud service. The free Claude.ai plan does not include it. Run `claude` and sign in through the browser. The [sign-in guide](https://code.claude.com/docs/en/authentication) compares the account types.

You need Windows, macOS or Linux, at least 4 GB of memory and an internet connection. PowerShell is enough on Windows. Consider WSL 2 only if you need Linux tools or a sandbox.

You can also put a `CLAUDE.md` in the project’s top folder and write down your rules:

```markdown
# What this project does
This is a small learning project.

# Working rules
- Say which files you plan to change before editing them.
- Do not read or modify `.env`.
- Do not commit automatically; let me review the diff first.
- Ask before deleting files, installing packages, or using the network.

# Done when
- Run the tests related to this change.
- Explain what changed, what you tested, and what risks remain.
```

`CLAUDE.md` is a reminder. It can’t block an action. Keep the permission prompts, version history and your own review.

</details>

<a id="e--your-first-skill-example-about-5-minutes-needed-for-stage-53"></a>

<a id="-e--create-your-first-skill"></a>
## 🛠 Optional — Create your first Skill

A **Skill** is a folder with a name, when to use it and what to do, so you can use it again. It does not block risky actions.

Create `.claude/skills/hello-skill/SKILL.md`. Check two things separately. Is the reply bilingual? Does the log show that `hello-skill` ran?

<details markdown="1">
<summary>View a directly copyable SKILL.md</summary>

```markdown
---
name: hello-skill
description: When the user explicitly asks for a greeting, reply in two languages.
---

When the user asks for a greeting:

1. Greet the user in Traditional Chinese.
2. Greet them again in English.
3. Do not read files, use the network, or run other tools.
```

Open `claude` in this project and enter “Please greet me.” Check that the greeting comes first in Traditional Chinese and then in English, with no extra actions.

Look for `hello-skill` in the activity log for that request. If the tool shows no log, record only whether the reply matched your expectations. The reply alone can’t tell you which Skill ran.

Try another request, such as “Please greet my new colleague.”

For fuller responsibility boundaries, see [B3 5.3 — Skills](coding-agent-reference.en.md#53--skills-on-demand-procedure-cards); for more examples, see the [Cookbook](cookbook.en.md).

</details>

## ✅ Completion check

Once any of these is true, you can leave this guide. You don’t need to install everything:

- I can complete one conversation in Web Chat and know that it is not an API.
- I completed Steps 1, 2 and 3 and saw `hello-claude.py` print a model response.
- I use a CLI Agent and can name its working folder and what it may do.

Also confirm:

- My key is not in any code, Git history, chat or screenshot.
- I know how to revoke a key, and that API costs and chat subscriptions are separate.
- Even when an assistant works alone, I look at what changed and run the tests.

<a id="where-to-go-next"></a>
## 🚀 Where to go next

<div align="center" markdown="1">

| What you want to do now | Next stop |
|:---|:---|
| Get to know models, tokens and context windows | [Stage 1 — Language Models](../stages/01-llm-basics.en.md) |
| Learn prompting | [Stage 2 — Prompt Engineering](../stages/02-prompt-engineering.en.md) |
| Use an assistant in the terminal | [B1 — Plan it](../tracks/cli/A1-cli-intro.en.md) |
| Connect a tool and see what else each assistant can do | [B3 — Connect a tool](../stages/05-claude-code-ecosystem.en.md) |
| Use a model on your own computer | [Cookbook: local model walkthrough](cookbook.en.md#6-edit-code-with-a-model-on-your-own-computer) |
| Tell OpenRouter, Ollama, OpenCode and Pi apart | [Glossary: five kinds of tools](glossary.en.md#-separate-five-tool-identities-first) |

</div>

<small>Installation, sign-in and tool links checked on 2026-12-16 UTC.</small>
