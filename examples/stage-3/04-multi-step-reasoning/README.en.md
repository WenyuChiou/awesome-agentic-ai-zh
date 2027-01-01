<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 4: Add more steps, from ratio to percentage

An optional exercise in [C1 — Tools and the loop](../../../stages/03-tool-use-and-hello-agent.en.md).
> 🎓 Open a terminal in the project folder that contains `stages` and `examples`. [Activate `.venv`](../../../resources/setup-guide.en.md#stage-3), then run `cd examples/stage-3/04-multi-step-reasoning`. Install the packages with the commands below. First run the offline test. Then change exactly one thing and run the existing test again. You do not need to rename the file or rewrite the whole solution. To see how a model answers, start the local model. [How to use this curriculum](../../../docs/HOW_TO_USE.en.md)

> 📚 **Follow the two population figures.** Find the two results from `lookup_population` and compare them with the inputs to `divide`. Which number is the denominator?
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) introduces Plan-and-Solve in **Section 4.3**. You can try it here by listing the steps of the calculation first, then following them one by one.
> - [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) (when to break a task into steps, and when not to)
> - More resources: [C1 curated projects](../../../stages/03-tool-use-and-hello-agent.en.md#-curated-projects)


## Why this matters

What percentage of New York’s population does Taipei have? Reuse the ReAct loop from Exercise 3. Have the model plan **3–5 steps**, using tools to look up both populations, divide one by the other and convert the ratio to a percentage.

Try smaller numbers first. Suppose the two populations are 2 and 8. `divide` gives `2 ÷ 8 = 0.25`. To express that ratio per 100 people, `to_percentage` multiplies 0.25 by 100. The result is 25, or 25%.

Use the same question, prompt and tools for each model. For this evaluation (Eval), record where each model succeeds, fails, skips a step or stops early.

<a id="how-to-run--two-paths"></a>
## How to run — two versions

<a id="path-a-default-free-local"></a>
### Local version (default, free)

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
pip install -r requirements.txt
python test.py
ollama pull qwen2.5:3b
python starter.py
```

Budget: **$0 API cost**; hardware, memory, and electricity are excluded.

<a id="path-b-anthropic-cloud-comparison"></a>
### Cloud version (Anthropic, for comparison)

**Budget** You can set aside US$0.10 per run. [Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) costs US$1 per million input tokens and US$5 per million output tokens at [standard rates](https://platform.claude.com/docs/en/about-claude/pricing).

At those rates, the estimated cost per request in US dollars is `(input tokens × 1 + output tokens × 5) ÷ 1,000,000`. Tool descriptions and system instructions count as input.

Looking up populations and calculating a percentage can take several rounds. By default the program makes 1 model request per round for up to 8 rounds. Add the charges for the rounds that ran.

The optional C1 exercises cost US$0 in API fees if you use only local models. Turning the weather tool into an MCP server doesn’t call a model. To estimate the chapter total, add the cloud charges for each exercise, including retries. If you switch models, use the new rates.

<small>Model ID and standard rates checked · 2026-12-29 UTC</small>

```powershell
pip install -r requirements.txt
```

Choose the command for your shell. At the prompt, paste your key and press Enter. Your input stays hidden.

**PowerShell**

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

<details markdown="1">
<summary>How do I set a key in Bash on macOS or Linux?</summary>

On a Mac, type `bash` and press Enter to start Bash.

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

</details>

Run the exercise in the same terminal.

```powershell
python starter_anthropic.py
```

Expected output (local version, when it finishes in exactly four tool steps). The program prints in Chinese, so this is a translation:

```
❓ Question: Find Taipei population divided by New York population, then express it as a percentage. (using Ollama qwen2.5:3b)
------------------------------------------------------------
[step 0] tool: lookup_population({'city': 'Taipei'}) → 2602000
[step 1] tool: lookup_population({'city': 'New York'}) → 8336000
[step 2] tool: divide({'a': 2602000, 'b': 8336000}) → 0.3121...
[step 3] tool: to_percentage({'ratio': 0.3121}) → 31.21
------------------------------------------------------------
✅ Final answer: Taipei is about 31.21% of New York's population.
   Took 5 rounds.
✅ Exercise 4 passed — multi-step ReAct loop ran locally on qwen2.5:3b, $0/run
```

<a id="validate-the-logic-without-api-credits-mock-based"></a>
## Validate the logic without API credits

```powershell
python test.py            # tests the local version, starter.py
python test_anthropic.py  # tests the cloud version, starter_anthropic.py
```

Both tests use `unittest.mock`, so they make no real API calls and cost $0. The local version returns the OpenAI-compatible shape. The cloud version returns Anthropic content blocks.

## Conceptual reminders

The hard part here is not arithmetic. It is splitting one big task into small steps:

- **Give each tool one job.** `divide(a, b)` handles division. If `b=0`, it reports a `division_by_zero` error.
- **The model decides the order.** It picks the next tool and decides when to stop.
- **`max_iter=8` is required.** If the model keeps asking for tools and never answers, the loop stops after round 8.
- **`messages` grows every round.** The reply from the model and the tool result are both added, so the next round can see what happened.

<a id="what-to-watch-on-each-path"></a>
## What to watch in each version

Use this table to check the local run. If you try the cloud version, record its results alongside it.

| What to check | How to tell |
|---|---|
| Did it complete all 4 steps? | Check the `tool:` lines locally or the tool names in `trace` for the cloud run. Which steps, if any, are missing? |
| Was the order right? | Look up both populations, divide, then turn the result into a percentage |
| Did it stop by itself? | It printed a final answer instead of being cut off at round 8 |
| What did it cost? | The local version costs $0 in API fees; set aside $0.10 per run for the cloud version |

You’re done when you can trace both population figures through to the percentage. To compare models, use the same questions, find the first step where the results differ and compare costs.

<a id="want-smarter-answers"></a>
## Optional practice with another model

The default is the pinned model `claude-haiku-4-5-20251001`. To compare Sonnet:

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

If you have enough disk space, you can also use `ollama pull` to download one of the local models below. Run the line for the model you chose.

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
$env:MODEL = "mistral-nemo:12b"; python starter.py
```

`MODEL` stays set in this terminal. To go back to the default, run `Remove-Item Env:MODEL`. On macOS or Linux, set it with `export MODEL="qwen2.5:7b"` and clear it with `unset MODEL`.

## Extensions

- **Add more tools**: add one entry each to `TOOLS_SPEC`, `TOOL_IMPL` and `TOOL_ARGUMENTS`
- **When a tool fails**: see [`../05-error-handling/`](../05-error-handling/)
- **Write a better tool spec**: see [`../06-schema-design/`](../06-schema-design/) and compare a clear spec with an unclear one
