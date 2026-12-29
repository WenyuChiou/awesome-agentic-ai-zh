<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Core exercise: See what happens inside an agent

**Observability** is like adding an instrument panel to an agent: when it becomes slow, fails, or uses too many tokens, you can find the responsible step.

Pairs with core exercise 2 in [C4 — Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable](../../../stages/07-multi-agent-production.en.md).

## 🎯 Learning goals

- Learn five core signals: **Request ID, Span, Latency, Usage, and Error**.
- Connect all steps in one job with the same request ID.
- Trace the source of the token counts and explain why a local reading of `0` can mean usage data is missing.

## Run the model-free tests first

The first command uses `uv` to create a Python 3.11 environment for this exercise. If you need to [install `uv`](../../../resources/setup-guide.en.md#install-python), reopen your terminal afterwards and check that `uv --version` prints a version number.

Open PowerShell in `examples/stage-7/03-observability` and run these commands in order. On macOS or Linux, use the [macOS/Linux commands](#macos-linux).

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

Two `🎉` messages mean the tests passed with simulated successes and failures. They check how the program records steps, timing, errors and usage. Run the local version to see what your own model reports.

**C4 costs**　Running one exercise or all six locally costs **$0** in model API fees. If you also try cloud versions, add the charges for all calls across the chapter, including any repeats.

<details markdown="1">
<summary>Local · Follow a request through the Ollama example</summary>

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
ollama pull qwen3.5:4b
.\.venv\Scripts\python.exe starter.py
```

Find `input_tokens` and `output_tokens` under `Trace summary`. Both counters start at `0` and increase only when the program receives `usage`. **A zero can also mean Ollama omitted the count.** The summary alone can’t distinguish these cases, so don’t use it for billing.

Ollama charges no model API fee. Hardware, electricity and time still have costs.

</details>

<details markdown="1">
<summary>Cloud · Check the token counts Anthropic reports</summary>

The example asks the model to add 2 + 2 once and records the `usage` from the reply. Look at the printed `trace` to see the input and output token counts.

The default model is `claude-haiku-4-5-20251001`. At [standard rates](https://platform.claude.com/docs/en/about-claude/pricing), a million input tokens cost US$1 and a million output tokens cost US$5.

For a dedicated practice account, consider setting a low [monthly spending limit](https://platform.claude.com/docs/en/api/rate-limits), such as US$1 if your account allows it. On a shared account, check the budget with the administrator first. Changing the limit can affect everyone.

<small>Model and rates checked · 2026-12-29 UTC</small>

**PowerShell** At the prompt, paste your key and press Enter. Your input stays hidden.

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe starter_anthropic.py
```

```text
estimated cost = (input_tokens × $1 / 1M) + (output_tokens × $5 / 1M)
```

</details>

<a id="macos-linux"></a>
<details markdown="1">
<summary>Commands for macOS and Linux</summary>

Run the tests, then try it with Ollama. The local version has no model fees.

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
./.venv/bin/python test_anthropic.py
ollama pull qwen3.5:4b
./.venv/bin/python starter.py
```

You can also try Claude with the commands below. This step incurs usage charges at the rates listed in the cloud section above.

**Bash** On a Mac, type `bash` and press Enter to start Bash. At the prompt, paste your key and press Enter. Your input stays hidden.

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python starter_anthropic.py
```

</details>

## Five important terms

- **Request ID**: a tracking number for one request.
- **Span**: one smaller step inside the request, such as search or llm_call.
- **Latency**: how long a step takes.
- **Usage** gives the input and output token counts reported by the model service. A local summary can still show the initial `0`.
- **Error**: the failing step and a safe error category, such as `ValueError`; after recording it, raise the exception again. Raw exception messages may contain secrets and must not be logged.

```text
request_id
├─ span: search      → latency
└─ span: llm_call    → latency + usage + error
```

This starter uses a tiny `TraceContext` to teach the idea. Production systems commonly use OpenTelemetry and send the data to an observability platform.

## Change one thing

In `starter.py`, change `search` in `trace_span(ctx, "search")` to `retrieve_context` and run the local version again. Find the two `span=` log lines. Check that `retrieve_context` and `llm_call` share the same request ID, then look for a `span_count` of `2` in the summary.

## Success check

- [ ] One request uses one request ID.
- [ ] Every step has a name and latency.
- [ ] An empty model reply records an error and raises an exception.
- [ ] Logs contain neither an API key, the full prompt, nor a raw exception message.

<details markdown="1">
<summary>Common issues and what to check before launch</summary>

A production service should answer: Which step is slow? Which errors are common? How many tokens did one request use? When did behavior change?

Common problems:

- Only total time is recorded: you cannot tell whether search or the model was slow.
- An exception is swallowed: callers mistakenly see success. Record it, then raise it again.
- Full prompts or raw exception messages are logged: they may contain personal data, documents, or secrets. Log only safe error categories, then add redaction and access controls.
- Storing more traces increases storage costs and privacy risks. You can choose which requests to record (sampling), how long to keep the records (retention) and how to delete them when they expire.
- A local token estimate is labeled provider usage: name estimates and provider-returned fields separately.

</details>

## 📚 Required reading and learning resources

- ⭐⭐⭐⭐⭐ [Langfuse](https://github.com/langfuse/langfuse): open-source traces, evals, and prompt management.
- ⭐⭐⭐⭐ [Arize Phoenix](https://github.com/Arize-ai/phoenix): OpenTelemetry-oriented observability under Elastic License 2.0 (ELv2), with limits on hosted services for third parties.
- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) covers tool-call evaluation in **Section 12.2**. If you later add tools to the assistant, you can also record which one it chose and the arguments it sent.
- ⭐⭐⭐⭐ [LangSmith](https://smith.langchain.com/): useful in the LangChain and LangGraph ecosystem.
- ⭐⭐⭐⭐ [Helicone](https://www.helicone.ai/): collect LLM request data through a proxy path.
- ⭐⭐⭐⭐ [Datadog LLM Observability](https://www.datadoghq.com/product/llm-observability/): useful for teams already using Datadog APM.
- ⭐⭐⭐⭐ [Anthropic Console](https://console.anthropic.com/): inspect Claude API usage and billing data.

See the full list in [C4 curated projects](../../../stages/07-multi-agent-production.en.md#-curated-projects).

<small>Packages and links checked: 2026-08-28 UTC.</small>
