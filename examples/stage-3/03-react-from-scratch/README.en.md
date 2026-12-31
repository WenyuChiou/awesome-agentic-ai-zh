<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 3: Write the loop yourself (ReAct)

An optional exercise in [C1 — Tools and the loop](../../../stages/03-tool-use-and-hello-agent.en.md).
> 🎓 Open a terminal in the project folder that contains `stages` and `examples`. [Activate `.venv`](../../../resources/setup-guide.en.md#stage-3), then run `cd examples/stage-3/03-react-from-scratch`. Install the packages with the commands below. First run the offline test. Then change exactly one thing and run the existing test again. You do not need to rename the file or rewrite the whole solution. To see how a model answers, start the local model. [How to use this curriculum](../../../docs/HOW_TO_USE.en.md)

> 📚 **On your first read, look for three things.** How does the assistant request a tool? How does the program return the result? When does the loop stop?
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) covers ReAct in **Section 4.2**. The code on the [`learn_version` branch](https://github.com/jjyaoao/HelloAgents/tree/learn_version) shows how an assistant uses a tool’s result to decide what to do next.
> - [The original ReAct paper](https://arxiv.org/abs/2210.03629) (Yao et al. 2022, Section 3) + [ai-agents-from-scratch](https://github.com/pguso/ai-agents-from-scratch) (built from zero with a local model)
> - More resources: [C1 curated projects](../../../stages/03-tool-use-and-hello-agent.en.md#-curated-projects)


## Why write it from scratch

With **ReAct (Reasoning + Acting)**, the assistant looks at the result of each action before deciding what to do next.

```
while not done:
    thought     = the model reads the conversation so far and says what to do next
    action      = the model asks to use a tool
    observation = the tool's result, handed back to the model
```

The frameworks you’ll meet in C3 (LangGraph, CrewAI) hide this loop. **Write it once yourself** and you’ll see:

- Why the `messages` list, the chat so far, keeps growing
- How an ID matches each tool result to its request (`tool_call_id` in the local version, `tool_use_id` in the cloud version)
- How the model says “I need another tool” or “I’m done” (`finish_reason` in the local version, `stop_reason` in the cloud version)
- Why you always need `max_iter`, a limit on the number of rounds

Find `max_iter` in `react_loop`. What does the program return if the loop hits that limit?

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

When you run the example as shown, the program makes 1 model request per round for up to 5 rounds. Add the charges for the rounds that actually ran.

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

Expected output (local version). The program prints in Chinese, so this is a translation. The model may word its lines differently:

```
❓ Question: Divide 'Taipei population' by 'NYC population', 4 decimal places. (using Ollama qwen2.5:3b)
------------------------------------------------------------
[step 0] assistant: Let me look up Taipei's population...
           tool: lookup_fact({'query': '台北人口'}) → 2602000
[step 1] assistant: Now NYC's...
           tool: lookup_fact({'query': '紐約人口'}) → 8336000
[step 2] assistant: Compute the ratio...
           tool: calculator({'expression': '2602000 / 8336000'}) → 0.3121...
[step 3] assistant: The answer is 0.3121...
------------------------------------------------------------
✅ Final answer: Taipei / NYC ≈ 0.3121
   Took 4 rounds.
✅ Exercise 3 passed — you ran ReAct + tool use locally on qwen2.5:3b, $0/run
```

## Validate the logic without spending API credits

```powershell
python test.py            # tests the local version, starter.py
python test_anthropic.py  # tests the cloud version, starter_anthropic.py
```

Both tests use `unittest.mock`, so they make no real API calls and cost $0. The local version returns the OpenAI-compatible shape. The cloud version returns Anthropic content blocks.

`test.py` never connects to Ollama. It swaps the connection for a `unittest.mock.MagicMock` and checks your loop against prepared replies. Running `test.py` prints these names. The last line starts with `🎉 all pass`:

```
✅ test_calculator_basic
✅ test_calculator_rejects_unsafe_expressions
✅ test_lookup_fact
✅ test_react_loop_single_tool_call
✅ test_react_loop_multi_step
✅ test_react_loop_respects_max_iter
```

<a id="program-structure-walkthrough"></a>
## How does the next step get the population figures?

Find Taipei’s sample population, `2602000`, in `starter.py`. When `lookup_fact` returns that number, `react_loop` adds it to the conversation in `messages`. Once both figures are there, the model can ask `calculator` to evaluate `2602000 / 8336000`.

| Section | What it does |
|---|---|
| `tool_calculator` | Calculator. Accepts only numbers and `+ - * /`, and never uses `eval` |
| `tool_lookup_fact` | Made-up facts, so nothing goes online |
| `TOOLS_SPEC` | The tool descriptions the model sees |
| `TOOL_IMPL` | Which function each tool name runs |
| `TOOL_FIELDS` | The one field each tool accepts |
| `execute_tool` | Checks the name and arguments, then runs the tool |
| `react_loop` | Returns tool results to the model so it can look up another fact, calculate or answer |

The local starter calls the loop with `max_iter=5`. If the model has no answer after 5 rounds, the program stops and prints a warning.

## Common pitfalls

1. **Forgetting to add the model's reply to `messages`**: next round the model can't see what it just asked for, so it keeps repeating the same step
2. **Returning a tool result without its ID** (`tool_call_id`, or `tool_use_id` in the cloud version): the model can't tell which request the result answers
3. **`while True` without `max_iter`**: if a tool result is unclear, the model may keep calling the tool, so always set a limit
4. **Passing the model's expression straight to `eval`**: `eval` runs any code, so someone could use it to take control of your computer (remote code execution, RCE). Blocking a few characters is not enough, and `ast.literal_eval` is not meant for arithmetic. The `calculator` here allows only `+ - * /`, and it also limits the expression length, nesting depth, number of steps and size of the numbers

## Want smarter answers?

The default is the pinned model `claude-haiku-4-5-20251001`. To compare Sonnet:

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

Or change `MODEL = ...` in `starter_anthropic.py`.

`MODEL` stays set in this terminal. To go back to the default, run `Remove-Item Env:MODEL`. On macOS or Linux, set it with `export MODEL="claude-sonnet-5"` and clear it with `unset MODEL`.

## Extensions

- **Add more tools**: add one entry each to `TOOLS_SPEC`, `TOOL_IMPL` and `TOOL_FIELDS`
- **Show text as it is written (streaming)**: replace `client.messages.create(...)` with `with client.messages.stream(...) as s:` and print each piece as it arrives
- **Reuse repeated input (Prompt Caching)**: add `cache_control={"type":"ephemeral"}` to `system=` or `tools=`. Repeated input gets cheaper, but the token count stays the same. Haiku 4.5 caches only prompts of 4,096 tokens or more, and this one is too short. See the [C4 example](../../stage-7/04-sdk-advanced/README.en.md)
- **Try [LangGraph](https://langchain-ai.github.io/langgraph/) or [Pydantic AI](https://ai.pydantic.dev/)** and see which steps in the loop the framework handles for you.
