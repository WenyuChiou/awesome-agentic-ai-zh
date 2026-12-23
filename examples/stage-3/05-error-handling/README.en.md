<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 5: What if a tool times out?

Corresponds to [C1 — Tool Use & Your First Agent Loop](../../../stages/03-tool-use-and-hello-agent.en.md) Exercise 5.
> 🎓 **How to use this**: First run the provided `starter.py` (`python starter.py`), then change exactly one small thing and run the existing test again: `python test.py`. If the test fails, undo or fix that one change and try again. You do not need to rename the file or rewrite the whole solution. See [`docs/HOW_TO_USE.en.md`](../../../docs/HOW_TO_USE.en.md) for the full method.

> 📚 **Start with the first weather lookup.** Read `error` and `retry_hint`, then check what the assistant did next.
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents) — a chapter-by-chapter course in Chinese. **This exercise maps to hello-agents' Extra Chapter on error handling / circuit breakers**
> - [Rule 5 — structured error returns](../../../resources/schema-design-cheatsheet.en.md) (the cheatsheet already in this repo)
> - Full references in [C1 curated projects](../../../stages/03-tool-use-and-hello-agent.en.md#-curated-projects)


## Why this matters

What happens when a weather request times out? In this exercise, `fetch_weather(city)` first returns **an error and a retry hint** (`{"error": "network timeout", "retry_hint": "try again in 1s"}`). The second call succeeds. When the ReAct loop passes the message back, does the model retry, change its query or stop?

**This exercise returns the expected tool error in a dictionary (`dict`)** so the model can see what happened. Raising an exception without handling it would stop the program.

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

Expected output (local version, ideal retry-then-succeed path). The program prints in Chinese, so this is a translation:

```
❓ Question: Will it rain in Taipei today? (using Ollama qwen2.5:3b)
------------------------------------------------------------
[step 0] tool: fetch_weather({'city': 'Taipei'}) → {'error': 'network timeout', 'retry_hint': 'try again in 1s'}
[step 1] tool: fetch_weather({'city': 'Taipei'}) → {'city': 'Taipei', 'forecast': 'rain', 'temperature_c': 24}
------------------------------------------------------------
✅ Final answer: It will rain in Taipei today (24°C).
✅ Exercise 5 passed — on local qwen2.5:3b, you saw a tool error arrive in the ReAct loop as data, not as an exception, $0/run
```

## Validate the logic without API credits (mock-based)

```powershell
python test.py            # tests the local version, starter.py
python test_anthropic.py  # tests the cloud version, starter_anthropic.py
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

<a id="what-to-watch-on-each-path"></a>
## What to watch in each version

**How does each model respond to `retry_hint`?** Use the same prompt, error message and test cases. Record whether it follows the hint, ignores it or stops. C4 covers using evaluation results to choose a model for deployment.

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

Or in the local version, swap to a larger model:

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
```

`MODEL` stays set in this terminal. To go back to the default, run `Remove-Item Env:MODEL` (`unset MODEL` on macOS or Linux).

## Extensions

- **Add a retry quota** — track `error_count` and give up after N
- **Add a circuit breaker.** Pause after several failed weather lookups. If everyone retries immediately, the extra requests make it harder for the weather service to recover.
- **Classify errors** — transient (429 / connection) vs permanent (401 / 400) get different handling
- **Production tier** — see [`../../stage-1/05-error-handling/`](../../stage-1/05-error-handling/) for an API-level retry wrapper with exponential backoff + jitter
