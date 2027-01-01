<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# `examples/` — small runnable exercises

> [← Back to the main route](../README.en.md)

<!-- freshness: canonical=examples/README.md; verified_on=2026-12-16; scope=example-inventory,local-model-tags,download-sizes,sdk-entry-points; max_age_days=90 -->

Once you’ve read about a concept, try it here. Pick one exercise, open its README and install only what it needs. Comments and some printed lines in the programs are in Chinese. The English README in each folder explains them.

**On Track C?** The code for all four stations is in [`trip/`](trip/C1/README.en.md). Start with C1.

**On Track B?** Start with the [dinner practice kit](dinner/README.en.md). You can open the finished page for every station. For a second project, try the [open-source expense tracker](ledger/README.en.md).

> **Cloud example compatibility**: Examples keep the Haiku 4.5 compatibility baseline. Check the exercise budget before using the cloud; a model upgrade needs more than a new ID. Offline tests do not validate live model quality.

<a id="newer-model"></a>
<details markdown="1">
<summary>What to check before switching to Haiku 5.5</summary>

**Switching to Haiku 5.5?** These examples use **Haiku 4.5** as a compatibility baseline. It is not the latest or the cheapest model. The new fixed ID is `claude-haiku-5-5`, but changing only the ID is not enough. Read the [Haiku 5.5 migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide), then change these.

- It thinks first by default (adaptive thinking). Use only the content where `type == "text"` as the answer.
- Remove `temperature`, `top_p` and `top_k`.
- Recount tokens, the output limit and your budget.
- In a tool loop, keep thinking blocks unchanged and only add to the history.

Passing offline tests does not mean a live model answers well.

</details>

## 🧩 First, separate five terms

<div align="center" markdown="1">

| Core term | Plain explanation | Exact meaning |
|:---|:---|:---|
| **Example** | A box with every piece you need | A folder with instructions, a program and tests |
| **Starter** | The model already built inside the box | A short program you can run right away, usually `starter.py`. Run it once, then change one thing |
| **Local / cloud version** | Two ways to run the same exercise | The local version uses a model on your computer. The cloud version uses a cloud model |
| **Mock** | Practicing with a toy phone | A fixed fake answer used to check program logic without a real model |
| **Live call** | Making the real phone call | A request to a local or cloud model; output, time, and cost can vary |

</div>

## 🎯 What you will learn

- Use a **Mock** to find program errors before a **Live call** checks model behavior.
- Know what Ollama, the Anthropic API, and tests each do.
- Find the right folder from the Stage index instead of guessing filenames.
- Read tests, diffs, and limits instead of treating “it printed something” as proof.

## 📚 Required reading

1. [Setup guide](../resources/setup-guide.en.md): make Python, Git, and the model you chose work first.
2. [Stage 1: Language Models](../stages/01-llm-basics.en.md): choose a model and understand cost and Context.
3. [CLI agents guide](../resources/cli-agents-guide.en.md): separate a Coding Agent, Router, and Local Runtime.

<a id="first-run"></a>
## 🛠 First run: start with a test that uses no model API

Open a terminal in the top folder of the project. Start with these three commands to run the example’s `test.py`. If you installed Python with `uv`, [create and activate the virtual environment](../resources/setup-guide.en.md#stage-3) first.

```powershell
cd examples/stage-3/01-function-calling
python -m pip install -r requirements.txt
python test.py
```

A passing test shows that your code handles these fixed cases. To see how a model answers, try a live call.

Most exercises run in two ways. The **local version** uses Ollama on your computer. The **cloud version** uses a cloud API. Start with the local one, then run the cloud version if you want to compare answers.

<div align="center" markdown="1">

| How to run it | Who produces the answer | First action | Best time to use it |
|:---|:---|:---|:---|
| **Offline test (Mock)** | A fixed fake answer | `python test.py` | First; find program errors |
| **Local version: Ollama** | A model on your computer | Install Ollama and pull the model named by the exercise | Practice real model behavior without a provider model API bill |
| **Cloud version: Anthropic** | An Anthropic cloud model | Set `ANTHROPIC_API_KEY` | Compare the same exercise with a cloud model |

</div>

<details markdown="1">
<summary>Run the local example with Ollama</summary>

<a id="path-a-ollama"></a><a id="local-version-ollama"></a>**Local version: Ollama**

Start Ollama. If you start the server manually, run `ollama serve` in a separate terminal and leave it open. Run these two commands in the terminal you used for the test.

```powershell
ollama pull qwen2.5:3b
python starter.py
```

Local execution does not create a provider model API bill, but it still uses storage, memory, electricity, and time. Protect files, logs, and tool permissions.

</details>

<a id="cloud-key"></a>

<a id="path-b-anthropic-api"></a><a id="cloud-version-anthropic-api"></a>

**Cloud version · How do I set up an Anthropic API key?**

A program uses your **API key** to call Claude. Any charges go to your account. If you need a key, the [Claude quickstart](https://platform.claude.com/docs/en/get-started) shows how to create one in the Claude Console.

Before your first run, you can check your remaining credits and estimate the cost. Enter the key only at the terminal prompt. Keep it out of your code and Git commits.

Choose the command for your shell. At the prompt, paste your key and press Enter. Your input stays hidden.

**PowerShell**

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

**Bash** On a Mac, type `bash` and press Enter to start Bash.

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

You can now go back to your exercise and run it in this terminal.

The key is stored in this terminal’s environment, so programs you start here can read it. We recommend closing the window when you finish.

**Optional.** If you’re still in the folder where you tested the tool (`01-function-calling`), you can run the command below to see how Claude responds. This uses your API credits.

```powershell
python starter_anthropic.py
```

## 🧭 Find examples by Stage

Find your chapter in the left column, then look up its folder on the right. The main exercises for C1–C4 are in `trip/`. The folders `stage-3/`, `stage-4/`, `stage-6/` and `stage-7/` hold optional exercises and keep the old numbering. **Use a separate Python 3.11 environment for each `stage-4/` exercise.** Some short exercises are in the chapters themselves.

<div align="center" markdown="1">

| Stage | What this Stage teaches | Runnable folders |
|:---|:---|:---|
| [Stage 1](../stages/01-llm-basics.en.md) | Language models and error handling | `stage-1/`: 2 |
| [Stage 2](../stages/02-prompt-engineering.en.md) | Prompt design and a small evaluation loop | `stage-2/`: 1 |
| [C1](../stages/03-tool-use-and-hello-agent.en.md) | **Tools and the loop** | [`trip/C1`](trip/C1/README.en.md). Optional: `stage-3/`, 6 |
| [C3](../stages/04-agent-frameworks.en.md) | **Arrange the workflow** | [`trip/C3`](trip/C3/README.en.md). Optional: `stage-4/`, 5, each in its own Python 3.11 environment |
| [B3](../stages/05-claude-code-ecosystem.en.md) | Connecting tools, Claude Code parts and Skills | `stage-5/`: 1; the others stay in the Stage page |
| [C2](../stages/06-memory-rag.en.md) | **Look things up and remember preferences** | [`trip/C2`](trip/C2/README.en.md). Optional: `stage-6/`, 5 |
| [C4](../stages/07-multi-agent-production.en.md) | **Go live** | [`trip/C4`](trip/C4/README.en.md). Optional: `stage-7/`, 6. You can go Eval → Observability → Safe Execution → Deploy |
| [B1–B5](../tracks/cli/A1-cli-intro.en.md) | Build a dinner page with a coding agent | [Dinner practice kit](dinner/README.en.md). Optional: [offline expense tracker](ledger/README.en.md), [shopping list](shopping-list/shopping-list.en.zip) |
| [Optional: operate web pages](../stages/08-agent-interfaces.en.md) | Have an assistant shop for eggs and stop before paying | [Steps](../stages/08-agent-interfaces.en.md#s8-read). The page is in `practice-shop/`. Nothing to install |

</div>

## 🧠 Choose a local model

Start with the tag in the exercise. The table shows download sizes from Ollama’s official tag pages on **2026-12-16 UTC**. Memory requirements depend on your settings.

<div align="center" markdown="1">

| Range | Default tag | Official download size | Why |
|:---|:---|---:|:---|
| Stages 1–2 | [`gemma4:e4b`](https://ollama.com/library/gemma4:e4b) | 9.5 GB | Chat and Prompt exercises |
| C1–C4 | [`qwen2.5:3b`](https://ollama.com/library/qwen2.5:3b) | 1.9 GB | The trip assistant and the tool-use exercises |
| C2–C4 | [`qwen3-embedding:0.6b`](https://ollama.com/library/qwen3-embedding:0.6b) | 639 MB | Finds notices with a similar meaning (checked 2026-12-30) |
| C4, optional | [`qwen3.5:4b`](https://ollama.com/library/qwen3.5:4b) | 4.0 GB | Evaluation, observability, and deployment in `stage-7/`; `06-safe-execution` needs no model |

</div>

**The optional C2 exercises start with embeddings, retrieval and chunking.** Exercise 4 introduces answer generation. The cloud version of exercise 1 uses the OpenAI embeddings API. Check its key and cost instructions first.

Current models, prices, Context, and alternatives are maintained only in [Stage 1](../stages/01-llm-basics.en.md), so two pages do not tell two different stories.

## ✅ Folders do not all have the same shape

Open that exercise's `README` first. File names change with the lesson, so a folder is not broken just because it has no plain `starter.py`.

<div align="center" markdown="1">

| Shape | Actual folder | What you will see |
|:---|:---|:---|
| Local + cloud version | Most Python exercises | `starter.py`, `starter_anthropic.py`, two offline tests, three locale READMEs, and `requirements.txt` |
| Provider switch | `stage-1/04-cross-provider/` | Each provider uses its own SDK, and one file compares all three, so there is only `starter.py` and `test.py` |
| Good/bad schema comparison | `stage-3/06-schema-design/` | `starter_bad*` and `starter_good*` instead of the usual starter names |
| Framework/deployment extra | `stage-4/01-same-agent-two-frameworks/`<br>`stage-4/04-codeact-vs-json-tool/`<br>`stage-7/05-deploy/` | A folder with both versions, plus CrewAI, a Docker smoke test, or a `Dockerfile` |
| Safe Execution | `stage-7/06-safe-execution/` | Only `starter.py`, `test.py`, and three locale READMEs; fake actions in a local JSON ledger teach approval, checkpoints, resume, and idempotency without calling a model |
| Skill package | `stage-5/tool-calling-tutor/` | `SKILL.md`, references, translations, and three locale READMEs; it is not a Python starter project |

</div>

**Adding an example?** Keep the starter small. Test deterministic Python logic offline and check Skill packages with the repository’s structure tests. If your example needs a key, use the prompts above so readers can paste the key separately. Compare live model responses on a fixed set of cases. Hooks run automatically at specific points in a workflow. Keep required hooks and approvals in place.

<details markdown="1">
<summary>Expand Windows encoding, contribution rules, and troubleshooting</summary>

- On Windows, `starter.py` and `test.py` need UTF-8 stdout configuration so cp950 does not fail on Chinese text or emoji.
- A starter should normally stay under 80 LOC. Route chapter-length depth to official docs or a canonical tutorial.
- When something fails, record the folder, Python version, full error, command, and which version you ran (local or cloud) before opening an issue.
- Never upload a real API key, `.env`, private data, or model-response logs.

</details>

## 🎯 Curated projects and learning resources

Stars are this learning map's reading priority. They are not GitHub stars or an overall tool ranking.

<div class="reader-reference-table" role="region" tabindex="0" aria-label="Selected learning resources">
<table align="center">
<thead><tr><th scope="col">Group</th><th scope="col">Resource</th><th scope="col">Learn this first</th><th scope="col">Rating</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Model execution</th><td><a href="https://github.com/ollama/ollama">ollama</a></td><td>Run one model locally, then call it from a starter</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/vllm-project/vllm">vllm</a></td><td>Learn it later when you need server-grade throughput</td><td align="center" valign="middle">⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Python SDKs</th><td><a href="https://github.com/openai/openai-python">openai-python</a></td><td>Understand an OpenAI-compatible client and response shape</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/anthropics/anthropic-sdk-python">anthropic-sdk-python</a></td><td>Compare Anthropic messages and tool schemas</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Validation and data</th><td><a href="https://github.com/pytest-dev/pytest">pytest</a></td><td>Move from small asserts to repeatable tests</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/pydantic/pydantic">pydantic</a></td><td>Validate tool input, structured output, and errors</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
</table>
</div>

## ✅ Completion check

- [ ] I can use the Stage index to find a folder that really exists.
- [ ] I run a Mock before deciding whether to make a Live call.
- [ ] I know Ollama runs the model on my computer, and a cloud API runs it on the provider’s computers.
- [ ] I did not put a key or private data in the repo.
- [ ] I judge results with tests and diffs, not only by whether the program printed something.

<small>Example inventory, model tags, and official entry points checked: 2026-12-16 UTC.</small>
