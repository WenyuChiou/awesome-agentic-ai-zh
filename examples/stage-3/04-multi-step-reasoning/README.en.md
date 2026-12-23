<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 4: Add more steps, from ratio to percentage

Corresponds to [C1 — Tool Use & Your First Agent Loop](../../../stages/03-tool-use-and-hello-agent.en.md) Exercise 4.
> 🎓 **How to use this**: First run the provided `starter.py` (`python starter.py`), then change exactly one small thing and run the existing test again: `python test.py`. If the test fails, undo or fix that one change and try again. You do not need to rename the file or rewrite the whole solution. See [`docs/HOW_TO_USE.en.md`](../../../docs/HOW_TO_USE.en.md) for the full method.

> 📚 **Follow the two population figures.** Find the two results from `lookup_population` and compare them with the inputs to `divide`. Which number is the denominator?
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents) — a chapter-by-chapter course in Chinese. **This exercise maps to hello-agents' planning / multi-step workflow chapter**
> - [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) (when to break a task into steps, and when not to)
> - Full references in [C1 curated projects](../../../stages/03-tool-use-and-hello-agent.en.md#-curated-projects)


## Why this matters

What percentage of New York’s population does Taipei have? Reuse the ReAct loop from Exercise 3. Have the model plan **3–5 steps**, using tools to look up both populations, divide one by the other and convert the ratio to a percentage.

Use the same question, prompt and tools for each model. For this evaluation (Eval), record where each model succeeds, fails, skips a step or stops early.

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

Budget: reserve **$0.10** per run. Actual cost is `input tokens × $1 / 1,000,000 + output tokens × $5 / 1,000,000`; Tool Use also adds prompt tokens. Prices checked on `2026-08-27`.

Expected output (local version, ideal 4-step path). The program prints in Chinese, so this is a translation:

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

## Validate the logic without API credits (mock-based)

```powershell
python test.py            # tests the local version, starter.py
python test_anthropic.py  # tests the cloud version, starter_anthropic.py
```

Both tests use `unittest.mock`, so they make no real API calls and cost $0. The local version returns the OpenAI-compatible shape. The cloud version returns Anthropic content blocks.

## Conceptual reminders

The core of multi-step tasks isn't "the model is good at math" — it's breaking a complex task into reliable small steps:

- **Give each tool one job.** `divide(a, b)` handles division. If `b=0`, it raises a `division_by_zero` error.
- **The LLM plans**: decides which tool to call next and when to stop
- **`max_iter=8` is a mandatory safety net**: prevents the model from looping forever without finishing
- **`messages` grows each round**: assistant response + tool_result are appended so the LLM can see history

<a id="what-to-watch-on-each-path"></a>
## What to watch in each version

| Observation | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| Completing 4 steps | Measure with a fixed eval | Measure with a fixed eval |
| Step ordering | Measure with a fixed eval | Measure with a fixed eval |
| End-turn detection | Measure with a fixed eval | Measure with a fixed eval |
| Budget reserve | $0.10 | $0 API cost |

This is precisely the teaching point of C1 Exercise 4 — **same ReAct loop, different model, which step breaks first**. For production, measure behavior and cost with a fixed eval.

## Want smarter answers?

Default is the pinned ID `claude-haiku-4-5-20251001`. To compare Sonnet:

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

Or in the local version, swap to a larger model:

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
$env:MODEL = "mistral-nemo:12b"; python starter.py
```

`MODEL` stays set in this terminal. To go back to the default, run `Remove-Item Env:MODEL` (`unset MODEL` on macOS or Linux).

## Extensions

- **Add more tools** — add one entry each to `TOOLS_SPEC`, `TOOL_IMPL` and `TOOL_ARGUMENTS`
- **Add retry / error handling** — see [`../05-error-handling/`](../05-error-handling/) for tool failure patterns
- **Schema design** — see [`../06-schema-design/`](../06-schema-design/) for a bad vs good schema A/B
