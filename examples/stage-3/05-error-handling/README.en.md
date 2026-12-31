<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 5: What if a tool times out?

An optional exercise in [C1 — Tools and the loop](../../../stages/03-tool-use-and-hello-agent.en.md).
> 🎓 Open a terminal in the project folder that contains `stages` and `examples`. [Activate `.venv`](../../../resources/setup-guide.en.md#stage-3), then run `cd examples/stage-3/05-error-handling`. Install the packages with the commands below. First run the offline test. Then change exactly one thing and run the existing test again. You do not need to rename the file or rewrite the whole solution. To see how a model answers, start the local model. [How to use this curriculum](../../../docs/HOW_TO_USE.en.md)

> 📚 **Start with the first weather lookup.** Read `error` and `retry_hint`, then check what the assistant did next.
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) describes real failures in **Extra09** (in Chinese). One example shows how to pause a tool after repeated failures so the assistant doesn’t keep retrying.
> - [Rule 5 — structured error returns](../../../resources/schema-design-cheatsheet.en.md) (a cheatsheet in this repo)
> - More resources: [C1 curated projects](../../../stages/03-tool-use-and-hello-agent.en.md#-curated-projects)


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
python test.py
ollama pull qwen2.5:3b
python starter.py
```

Budget: **$0 API cost**; hardware, memory, and electricity are excluded.

<a id="path-b-anthropic-cloud-comparison"></a>
### Cloud version (Anthropic, for comparison)

**Budget** You can set aside US$0.10 per run. [Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) costs US$1 per million input tokens and US$5 per million output tokens at [standard rates](https://platform.claude.com/docs/en/about-claude/pricing).

At those rates, the estimated cost per request in US dollars is `(input tokens × 1 + output tokens × 5) ÷ 1,000,000`. Tool descriptions and system instructions count as input.

The first weather lookup is set to fail. The program shows the error to the model so it can decide what to do next. The default is 1 model request per round for up to 5 rounds. Include the round that handles the error in the total.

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

Expected output (local version, when the model follows the hint and retries). The program prints in Chinese, so this is a translation:

```
❓ Question: Will it rain in Taipei today? (using Ollama qwen2.5:3b)
------------------------------------------------------------
[step 0] tool: fetch_weather({'city': 'Taipei'}) → {'error': 'network timeout', 'retry_hint': 'try again in 1s'}
[step 1] tool: fetch_weather({'city': 'Taipei'}) → {'city': 'Taipei', 'forecast': 'rain', 'temperature_c': 24}
------------------------------------------------------------
✅ Final answer: It will rain in Taipei today (24°C).
✅ Exercise 5 passed — on local qwen2.5:3b, you saw a tool error arrive in the ReAct loop as data, not as an exception, $0/run
```

<a id="validate-the-logic-without-api-credits-mock-based"></a>
## Validate the logic without API credits

```powershell
python test.py            # tests the local version, starter.py
python test_anthropic.py  # tests the cloud version, starter_anthropic.py
```

Both tests use `unittest.mock`. They never call a real API, so they cost $0.

## Design reminders

Write clear errors too, so the model knows what to do next:

| Unclear | Clear |
|---|---|
| `raise Exception("failed")` | `return {"error": "network timeout", "retry_hint": "try again in 1s"}` |
| `return "failed"` | `return {"error": "...", "category": "transient", "retry_hint": "..."}` |
| Retrying forever | `max_iter` caps the total rounds; also cap how often the same tool may be retried |

With only `"failed"`, the model cannot tell whether to retry or give up. Add an error type and a `retry_hint` so it can decide. Limit the retries too, or the agent gets stuck on a broken tool.

<a id="what-to-watch-on-each-path"></a>
## What to watch in each version

**How does each model respond to `retry_hint`?** Use the same prompt, error message and test cases. Record whether it follows the hint, ignores it or stops. C4 covers using evaluation results to choose a model for deployment.

| What to check | How to try it |
|---|---|
| Does it follow `retry_hint`? | Run it once and see whether it looks up the weather again after the first failure |
| Does it stop when every try fails? | Change `[True, False]` near the bottom of `starter.py` to five `True` values. Does it admit that it could not find out, or make up the weather? |
| Can it tell two kinds of errors apart? | Restore `[True, False]`, change `network timeout` to `permission denied` and remove `retry_hint`. Does it still retry? |

Compare the `tool:` lines from the first two runs. Which run returned a `temperature_c` value? If every call failed, what evidence would the assistant have for reporting a temperature?

## Want smarter answers?

The default is the pinned model `claude-haiku-4-5-20251001`. To compare Sonnet:

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

Or, in the local version, switch to a larger model:

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
```

`MODEL` stays set in this terminal. To go back to the default, run `Remove-Item Env:MODEL`. On macOS or Linux, set it with `export MODEL="qwen2.5:7b"` and clear it with `unset MODEL`.

## Extensions

- **Limit retries**: count failures in the loop with `error_count` and give up after a set number
- **Add a circuit breaker.** Pause after several failed weather lookups. If everyone retries immediately, the extra requests make it harder for the weather service to recover.
- **Sort errors into two kinds**: temporary ones (429 too many requests, connection failures) are worth another try later; ones that will not fix themselves (401 no permission, 400 bad request) are not
- **For production, do more**: see [`../../stage-1/05-error-handling/`](../../stage-1/05-error-handling/). Wait a little longer before each retry and add some random time, so that everyone does not retry at once
