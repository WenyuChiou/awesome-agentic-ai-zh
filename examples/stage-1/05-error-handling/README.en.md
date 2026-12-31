<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 5: Handle errors and retry

Corresponds to [Stage 1 — Language Models](../../../stages/01-llm-basics.en.md) Exercise 5.
> 🎓 Open a terminal in the project folder `examples/stage-1/05-error-handling`. Install the packages with the commands below. First run the offline test. Then change exactly one thing and run the existing test again. You do not need to rename the file or rewrite the whole solution. To see how a model answers, start the local model. [How to use this curriculum](../../../docs/HOW_TO_USE.en.md)

## Why this matters

In the chapters from C1 onward, an assistant may call an API several times. If a call fails, find out why before deciding whether to retry.

- Rate limit (429). Check the service’s usage limits.
- Connection reset. Check that the network is back up.
- Authentication failed (401). Check the API key and update your settings if the key changed.
- Bad request (400). Check the error message. The conversation history may be too long.

**When should you retry?** Wait before retrying a temporary rate limit or network failure. If the key is wrong or the input is too long, fix the request first.

<a id="how-to-run--two-paths"></a>
## How to run — two versions

<a id="path-a-default-free-local"></a>
### Local version (default, free)

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

`starter.py` first tries a port where nothing is listening. Expect an `APIConnectionError` here. Next it connects to Ollama and asks for one emoji. Did you get a reply?

```powershell
pip install -r requirements.txt
python test.py
ollama pull gemma4:e4b
python starter.py
```

**Budget** At the end, the program sends a long passage to Ollama to see how it handles it. Using only local Ollama models for this chapter costs US$0 in model API fees, though it still takes computing resources and electricity. If you also try cloud models, you can estimate the chapter total by adding the charges for all calls and retries across providers.

If you installed Python with `uv`, skip the `pip` line and replace each `python` with `uv run --python 3.12 --with-requirements requirements.txt python`.

<a id="path-b-anthropic-real-cloud-errors"></a>
### Cloud version (Anthropic, real errors)

The cloud version deliberately uses a bad key first. After the expected `AuthenticationError`, it uses your key to ask for one emoji, then tests an oversized input.

**Budget** Scenario 2 asks `claude-haiku-4-5` for one emoji. [Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) costs US$1 per million input tokens and US$5 per million output tokens at [standard rates](https://platform.claude.com/docs/en/about-claude/pricing).

For example, 100 input and 30 output tokens cost about `(100 × 1 + 30 × 5) ÷ 1,000,000 = US$0.00025`. Two runs at that usage cost about US$0.0005 for scenario 2 alone. The total for the exercise includes every billed request, including any retries you’re charged for.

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

The local version prints something like this (translated from Chinese):

```
[Scenario 1] Connect to a port where nothing answers
  ✅ Caught APIConnectionError
  💡 In a live product: wait, then try again. Network failures are usually temporary

[Scenario 2] Ask one normal question and retry on failure (open Ollama first)
  ✅ Success. The answer: 👋

[Scenario 3] More text than the model can read at once
  ⚠ Ollama reported no error. It may have cut off part of the text. A cloud API usually returns 400

✅ Exercise 5 done: retry a dropped connection, but fix a wrong key first. Cost: $0
```

<a id="validate-the-logic-without-network-failures-mock-based"></a>
## Test it for free, without disconnecting

```powershell
python test.py            # the local version
python test_anthropic.py  # the cloud version
```

All 6 tests use `unittest.mock` to create fake errors and fake waits, so they finish right away. The `⚠ attempt … fail` lines in between are those fake errors. You can ignore them.

```
✅ test_no_retry_when_success_first_time
✅ test_retry_on_connection_error_then_success
✅ test_retry_on_rate_limit
✅ test_raise_after_max_attempts
✅ test_no_retry_on_auth_error
✅ test_exponential_backoff_delays

🎉 all pass — ...
```

> **Why practice locally first?** Ollama on your computer has no usage limit, so you never see a real 429 error. The tests use fake errors instead. They show up right away and cost nothing.

<a id="program-structure-walkthrough"></a>
## What the program does

| Part | What it does |
|---|---|
| `RETRIABLE = (APIConnectionError, RateLimitError)` | Only these two errors are worth retrying. Everything else stops right away |
| `with_retry(fn, ...)` | After a failure, waits 1, 2 and 4 seconds (plus a little random time) and retries at most 3 times |
| `demo_bad_key()` | Fails on purpose. The local version uses a port where nothing answers, the cloud version a wrong key |
| `demo_with_retry()` | Asks one normal question, which should work the first time |
| `demo_too_long_prompt()` | Sends a very long text to see what happens |

<a id="exception-class-mapping-between-sdks"></a>
## Error names in the two SDKs

| Anthropic SDK | OpenAI SDK (Ollama uses it too) | Meaning | Retry? |
|---|---|---|---|
| `anthropic.APIConnectionError` | `openai.APIConnectionError` | Can’t reach the network | ✅ |
| `anthropic.RateLimitError` | `openai.RateLimitError` | Too many requests (429) | ✅ |
| `anthropic.AuthenticationError` | `openai.AuthenticationError` | Wrong key (401) | ❌ |
| `anthropic.APIStatusError` | `openai.APIStatusError` | Other HTTP errors | Depends on the status code |

Both SDKs use the same names, so the retry code stays the same. To switch, change the `import` lines.

## Common pitfalls

1. **Retrying every error**: if the key is wrong (401), every retry ends in 401 and you only wait longer. That’s why the program lists the errors worth retrying in `RETRIABLE`.
2. **Everyone retrying at once**: 1,000 programs are blocked together, all retry one second later, and get blocked again. `random.uniform(0, 0.3)` makes each one wait a little longer, so the retries spread out (jitter).
3. **Add up the wait time.** Here `max_attempts=4` includes the first attempt, so you get at most 3 retries. If you allowed 8 retries and doubled the delay each time starting at 1 second, you’d wait `1+2+4+8+16+32+64+128 = 255` seconds before adding any random delay (jitter).
4. **Not counting the attempts**: in a live product, record how often you retry and send an alert when the number jumps. That’s how you learn that something is wrong.
5. **Ignoring `Retry-After`**: when you hit a rate limit, the service uses this field to say how long to wait. The SDK handles it for you. Don’t forget it if you write your own retry.

## Extensions

- **Try another kind of random wait**: with [decorrelated jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/), the waiting times spread out more.
- **Pause after repeated failures**: this is called a circuit breaker. After several failures in a row, stop calling for a while.
- **Use [tenacity](https://github.com/jd/tenacity)**: in a live product, a proven package is safer than your own retry code.
- **Wait differently for different errors**: set 429, 500, 502 and 503 separately.
- **What if a tool fails?** See [the C1 error-handling example](../../stage-3/05-error-handling/). It hands a tidy error to the model, which decides what to do next.
