<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 5: Tool Error Handling

Corresponds to [Stage 3 — Tool Use & Your First Agent Loop](../../../stages/03-tool-use-and-hello-agent.en.md) Exercise 5.
> 🎓 **How to use this**: First run the provided `starter.py` (`python starter.py`), then change exactly one small thing and run the existing test again: `python test.py`. If the test fails, undo or fix that one change and try again. You do not need to rename the file or rewrite the whole solution. See [`docs/HOW_TO_USE.md`](../../../docs/HOW_TO_USE.md) for the full method.

> 📚 **Want the chapter-length version?** The starter in this folder is a 70-150 line illustrative build focused on `the core pattern + two SDK paths` — it is not in-depth teaching material. Recommended for depth:
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents) ⭐ the most complete Chinese-language course out there — chapter-based, covering 16 production capabilities. **this exercise maps to hello-agents' Extra Chapter on error handling / circuit breakers**
> - [Rule 5 — structured error returns](../../../resources/schema-design-cheatsheet.en.md) (the cheatsheet already in this repo)
> - Full references in [Stage 3 Curated Projects](../../../stages/03-tool-use-and-hello-agent.en.md#-curated-projects)


## Why this matters

What happens when a weather request times out? In this exercise, `fetch_weather(city)` first returns **an error and a retry hint** (`{"error": "network timeout", "retry_hint": "try again in 1s"}`). The second call succeeds. When the ReAct loop passes the message back, does the model retry, change its query or stop?

**This exercise returns the expected tool error in a dictionary (`dict`)** so the model can see what happened. Raising an exception without handling it would stop the program.

## How to run — two paths

### Path A (default, free, local)

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b
ollama serve
python starter.py
```

Budget: **$0 API cost**; hardware, memory, and electricity are excluded.

### Path B (Anthropic, cloud comparison)

```powershell
pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "your-key"
python starter_anthropic.py
```

Budget: reserve **$0.05** per run. Actual cost is `input tokens × $1 / 1,000,000 + output tokens × $5 / 1,000,000`; Tool Use also adds prompt tokens. Prices checked on `2026-08-27`.

Expected output (Path A, local, ideal retry-then-succeed path):

```
❓ Question: Will it rain in Taipei today? (using Ollama qwen2.5:3b)
------------------------------------------------------------
[step 0] tool: fetch_weather({'city': 'Taipei'}) → {'error': 'network timeout', 'retry_hint': 'try again in 1s'}
[step 1] tool: fetch_weather({'city': 'Taipei'}) → {'city': 'Taipei', 'forecast': 'rain', 'temperature_c': 24}
------------------------------------------------------------
✅ Final answer: It will rain in Taipei today (24°C).
✅ Exercise 5 passed — tool errors are data, not exceptions, $0/run
```

## Validate the logic without API credits (mock-based)

```powershell
python test.py            # validates Path A (Ollama) starter.py logic
python test_anthropic.py  # validates Path B (Anthropic) starter_anthropic.py logic
```

Both test suites use `unittest.mock`, no real API call, $0/run.

## Design reminders

Errors should be structured data, so the LLM has context to make decisions:

| Bad | Good |
|---|---|
| `raise Exception("failed")` | `return {"error": "network timeout", "retry_hint": "try again in 1s"}` |
| `return "failed"` | `return {"error": "...", "category": "transient", "retry_hint": "..."}` |
| Unbounded retry | `max_iter` safety + business-layer retry quota |

Returning just `"failed"` leaves the model with nothing to act on. Adding `retry_hint`, error category, and recovery suggestions gives the model enough context to choose. And cap your retries — otherwise the agent loops forever on a broken tool.

## What to watch on each path

**How does each model respond to `retry_hint`?** Use the same prompt, error message and test cases. Record whether it follows the hint, ignores it or stops. Stage 7 covers using evaluation results to choose a model for deployment.

| Observation | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| Retries on `retry_hint` | Measure with a fixed eval | Measure with a fixed eval |
| Graceful end after repeated failure | Measure with a fixed eval | Measure with a fixed eval |
| Distinguishing transient vs permanent | Measure with a fixed eval | Measure with a fixed eval |

## Want smarter answers?

Default is the pinned ID `claude-haiku-4-5-20251001`. To compare Sonnet:

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

Or on the Ollama path, swap to a larger model:

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
```

## Extensions

- **Add a retry quota** — track `error_count` and give up after N
- **Add a circuit breaker** — after consecutive failures, stop calling for a while (avoids wave-after-wave on a broken downstream)
- **Classify errors** — transient (429 / connection) vs permanent (401 / 400) get different handling
- **Production tier** — see [`../../stage-1/05-error-handling/`](../../stage-1/05-error-handling/) for an API-level retry wrapper with exponential backoff + jitter
