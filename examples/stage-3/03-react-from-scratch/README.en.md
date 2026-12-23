<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 3: Write the loop yourself (ReAct)

Corresponds to [C1 — Tool Use & Your First Agent Loop](../../../stages/03-tool-use-and-hello-agent.en.md) Exercise 3.
> 🎓 **How to use this**: First run the provided `starter.py` (`python starter.py`), then change exactly one small thing and run the existing test again: `python test.py`. If the test fails, undo or fix that one change and try again. You do not need to rename the file or rewrite the whole solution. See [`docs/HOW_TO_USE.en.md`](../../../docs/HOW_TO_USE.en.md) for the full method.

> 📚 **On your first read, look for three things.** How does the assistant request a tool? How does the program return the result? When does the loop stop?
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents) — a chapter-by-chapter course in Chinese. **This exercise maps to hello-agents' ReAct chapter (paired with the [`learn_version` branch](https://github.com/jjyaoao/HelloAgents/tree/learn_version))**
> - [The original ReAct paper](https://arxiv.org/abs/2210.03629) (Yao et al. 2022, Section 3) + [pguso/ai-agents-from-scratch](https://github.com/pguso/ai-agents-from-scratch) (from-scratch implementation on a local LLM)
> - Full references in [C1 curated projects](../../../stages/03-tool-use-and-hello-agent.en.md#-curated-projects)


## Why write it from scratch

With **ReAct (Reasoning + Acting)**, the assistant looks at the result of each action before deciding what to do next.

```
while not done:
    thought     = LLM reads current context and verbalizes the next step
    action      = LLM calls a tool
    observation = tool result, fed back to the LLM
```

LangGraph / CrewAI hide this loop from you. **Writing it once yourself** is what teaches you:

- Why the `messages` array keeps growing
- How `tool_use_id` pairs with `tool_result`
- Why `stop_reason` is `tool_use` vs `end_turn`
- Why `max_iter` is a mandatory safety net

Find `max_iter` in `react_loop`. What does the program return if the loop hits that limit?

<a id="how-to-run--two-paths"></a>
## How to run — two versions

<a id="path-a-default-free-local"></a>
### Local version (default, free)

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b
python starter.py
```

Budget: **$0 API cost**; hardware, memory, and electricity are excluded.

<a id="path-b-anthropic-cloud-comparison"></a>
### Cloud version (Anthropic, for comparison)

```powershell
pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "your-key"
python starter_anthropic.py
```

Budget: reserve **$0.05** per run. Actual cost is `input tokens × $1 / 1,000,000 + output tokens × $5 / 1,000,000`; Tool Use also adds prompt tokens. Prices checked on `2026-08-27`.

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

## Program structure walkthrough

Open `starter.py` and look for these in order:

| Section | What it does |
|---|---|
| `tool_calculator` | Calculator. Accepts only numbers and `+ - * /`, and never uses `eval` |
| `tool_lookup_fact` | Made-up facts, so nothing goes online |
| `TOOLS_SPEC` | The tool descriptions the model sees |
| `TOOL_IMPL` | Which function each tool name runs |
| `TOOL_FIELDS` | The one field each tool accepts |
| `execute_tool` | Checks the name and arguments, then runs the tool |
| `react_loop` | Main loop. Puts each tool result back into `messages` and stops at `max_iter` |

## Common pitfalls

1. **Forgetting to append the assistant response to messages** — next round the LLM can't see what it just said, leading to infinite loops
2. **Not passing `tool_use_id` with tool_result** — the LLM can't pair results to calls
3. **`while True` without `max_iter`** — if a tool returns garbage the LLM may call it forever; safety net is mandatory
4. **Unfiltered eval**: never send model text to `eval`, or it can become an RCE; do not rely on a character whitelist or `ast.literal_eval` for arithmetic. Use an explicit AST operator allowlist with input-length, AST-depth, node-count, and number/result bounds.

## Want smarter answers?

Default model is the pinned ID `claude-haiku-4-5-20251001`. To compare Sonnet:

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

Or change `MODEL = ...` in `starter_anthropic.py`.

`MODEL` stays set in this terminal. To go back to the default, run `Remove-Item Env:MODEL` (`unset MODEL` on macOS or Linux).

## Extensions

- **Add more tools** — add one entry each to `TOOLS_SPEC`, `TOOL_IMPL` and `TOOL_FIELDS`
- **Add streaming** — swap `client.messages.create(...)` for `with client.messages.stream(...) as s:`, print as it goes
- **Add prompt cache** — pass `cache_control={"type":"ephemeral"}` on `system=` or `tools=` to save 90% on repeat calls
- **Try [LangGraph](https://langchain-ai.github.io/langgraph/) or [Pydantic AI](https://ai.pydantic.dev/)** and see which steps in the loop the framework handles for you.
