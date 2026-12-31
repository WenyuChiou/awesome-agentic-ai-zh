<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 2: Three tools, pick the right one

An optional exercise in [C1 — Tools and the loop](../../../stages/03-tool-use-and-hello-agent.en.md).
> 🎓 Open a terminal in the project folder that contains `stages` and `examples`. [Activate `.venv`](../../../resources/setup-guide.en.md#stage-3), then run `cd examples/stage-3/02-multi-tool-selection`. Install the packages with the commands below. First run the offline test. Then change exactly one thing and run the existing test again. You do not need to rename the file or rewrite the whole solution. To see how a model answers, start the local model. [How to use this curriculum](../../../docs/HOW_TO_USE.en.md)

> 📚 **Start with tool selection.** Read the three tool descriptions. Which line tells you to use `calculator` for the arithmetic problem?
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) covers the tool system in **Section 7.5**. It’s a good place to explore how an assistant chooses among several tools.
> - [Anthropic Tool Use Cookbook](https://github.com/anthropics/claude-cookbooks/tree/main/tool_use) (runnable notebooks: one tool, several tools, and calls made at the same time)
> - More resources: [C1 curated projects](../../../stages/03-tool-use-and-hello-agent.en.md#-curated-projects)


## Why this matters

Both versions start with “What is (19 × 42) − 8?” The model can choose `web_search`, `calculator` or `calendar_lookup`. Check that `tool` is `calculator`, then look for `790` in `observation`.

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

**Budget** You can set aside US$0.05 per run. [Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) costs US$1 per million input tokens and US$5 per million output tokens at [standard rates](https://platform.claude.com/docs/en/about-claude/pricing).

At those rates, the estimated cost per request in US dollars is `(input tokens × 1 + output tokens × 5) ÷ 1,000,000`. Tool descriptions and system instructions count as input.

The model picks the tool and supplies the expression. The program does the math, so a normal run costs the price of 1 model request.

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

Expected output (local version). The program prints in Chinese, so this is a translation:

```
❓ Question: What is (19 * 42) - 8? Use the best available tool. (using Ollama qwen2.5:3b)
   tool: calculator
   tool_input: {'expression': '(19 * 42) - 8'}
   observation: 790
✅ Exercise 2 passed — you ran multi-tool selection locally on qwen2.5:3b, $0/run
```

What if you ask “Do I have a meeting tomorrow?” In `test.py`, `test_llm_selects_calendar` simulates a model choosing `calendar_lookup` and checks the result against sample events. If you try that question in `starter.py` or `starter_anthropic.py`, update its final tool name check (`assert`) to expect `calendar_lookup` instead of `calculator`.

<a id="validate-the-logic-without-api-credits-mock-based"></a>
## Validate the logic without API credits

```powershell
python test.py            # tests the local version, starter.py
python test_anthropic.py  # tests the cloud version, starter_anthropic.py
```

Both tests use `unittest.mock`, so they make no real API calls and cost $0. The local version returns the OpenAI-compatible shape. The cloud version returns Anthropic content blocks.

<a id="sdk-differences-between-the-two-paths"></a>
## SDK differences between the two versions

Only three things differ:

| Part | Cloud version (Anthropic) | Local version (OpenAI-compat / Ollama) |
|---|---|---|
| How the tool spec is wrapped | `tools=[{name, description, input_schema}, ...]` | `tools=[{"type": "function", "function": {name, description, parameters}}, ...]` |
| Where you read the tool call | `resp.content[i].type == "tool_use"` | `resp.choices[0].message.tool_calls[i]` |
| Format of the arguments | `call.input` is already a dictionary (dict) | `call.function.arguments` is a JSON string, so parse it with `json.loads(...)` first |

**To compare models**, use the same prompt, tool schema and test questions. Record how often each model picks the right tool and where it goes wrong.

## Common pitfalls

With several tools, the usual mistake is in the description (`description`). It should tell the model **when to use this tool**, not only what the tool is:

- If `calendar_lookup` only says "calendar", the model may pick `web_search` instead. "Look up what is planned for a given day" makes it clear
- `web_search` looks up things that are external, recent or uncertain; `calculator` only does arithmetic. The clearer the split, the fewer wrong picks
- Different models may react differently to the same description. Do not guess which one is better; try the same set of questions on each

## Want smarter answers?

The default is the pinned model `claude-haiku-4-5-20251001`. To compare Sonnet:

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

In the local version you can switch to `qwen2.5:7b`. Then run the same set of questions again:

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
```

`MODEL` stays set in this terminal. To go back to the default, run `Remove-Item Env:MODEL`. On macOS or Linux, set it with `export MODEL="qwen2.5:7b"` and clear it with `unset MODEL`.

## Extensions

- **Add more tools**: add one entry each to `TOOLS_SPEC`, `TOOL_IMPL` and `TOOL_FIELDS`
- **Act one step at a time (ReAct)**: turn the single request to the model into a loop; see [`../03-react-from-scratch/`](../03-react-from-scratch/)
- **Write a better tool spec**: see [`../06-schema-design/`](../06-schema-design/) and compare how often the model picks the right tool with a clear spec and an unclear one
