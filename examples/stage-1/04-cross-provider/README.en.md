<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 4: Ask different models the same question (Claude / GPT / Gemini)

Corresponds to [Stage 1 — Language Models](../../../stages/01-llm-basics.en.md) Exercise 4.
> 🎓 Open a terminal in the project folder `examples/stage-1/04-cross-provider`. Install the packages with the commands below. First run the offline test. Then change exactly one thing and run the existing test again. You do not need to rename the file or rewrite the whole solution. To see how a model answers, set one cloud key, or add Ollama as shown in the local version below. [How to use this curriculum](../../../docs/HOW_TO_USE.en.md)

## Why compare

Ask Claude, GPT and Gemini the same question. How does artificial general intelligence (AGI) differ from AI designed for a specific task (narrow AI)? Once you have at least two answers, compare them.

- Which answers start with a definition? Which start with an example?
- Which sentence explains the difference most clearly?
- Which examples help? What’s still unclear?

Read the three numbers above each answer. `latency` is the wait in milliseconds. `in` and `out` count the input and output tokens. Try another question and the results may change.

## How to run

**Budget** This script asks each configured provider once. If you want to compare only two, check that only their keys are set in this terminal. Using only local Ollama models for this chapter costs US$0 in model API fees, though it still takes computing resources and electricity. If you also try cloud models, you can estimate the chapter total by adding the charges for all calls and retries across providers.

The steps below use cloud models. If you don’t have a cloud key, start with the [local version](#path-a) further down, which uses Ollama on your computer.

```powershell
pip install -r requirements.txt
python test.py
```

One provider’s key is enough to try the example. To compare answers, you can choose two providers and run one command for each. Providers without keys are skipped. At the prompt, paste your key and press Enter. Your input stays hidden.

**PowerShell**

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
$env:OPENAI_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'OpenAI API key' -AsSecureString)).Password
```

```powershell
$env:GOOGLE_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Google API key' -AsSecureString)).Password
```

<details markdown="1">
<summary>How do I set a key in Bash on macOS or Linux?</summary>

On a Mac, type `bash` and press Enter to start Bash.

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
read -r -s -p 'OpenAI API key: ' OPENAI_API_KEY && export OPENAI_API_KEY
```

```bash
read -r -s -p 'Google API key: ' GOOGLE_API_KEY && export GOOGLE_API_KEY
```

</details>

Run the exercise in the same terminal.

```powershell
python starter.py
```

- **Python from `uv`** Skip the `pip` line and replace each `python` with `uv run --python 3.12 --with-requirements requirements.txt python`.

Expected output (sample):

```
prompt: Explain the difference between AGI and narrow AI in 1-2 sentences.
============================================================
⚠ skipping call_gemini (no API key for it)

[Anthropic / claude-haiku-4-5]  latency=823ms  in=21 out=58
AGI (artificial general intelligence) can learn and solve problems across domains; narrow AI is good at a single task...

[OpenAI / gpt-6-luna]  latency=612ms  in=24 out=49
Narrow AI specializes in a specific task (chess, recognition); AGI by contrast has...

✅ Exercise 4 done: 2 answers received. Check the answers, response times and token counts.
```

To estimate what you spent, [compare costs](#extensions) using the `in` and `out` token counts.

[Gemini 3.6 Flash](https://aistudio.google.com/docs/models/gemini-3.6-flash) counts [both the answer and thinking](https://aistudio.google.com/docs/thinking) as output. An answer of 50 tokens plus 30 thinking tokens gives `out=80`. Those 30 are already included when you apply the [output price](https://aistudio.google.com/docs/pricing#gemini-3.6-flash). If you see `out=?`, the usage data is incomplete. Skip the estimate for that run.

<small>Gemini 3.6 Flash model ID and output billing checked · 2026-12-29 UTC · [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) model ID checked · 2027-01-01 UTC · not called live</small>

## Validate the logic without spending money

```powershell
python test.py
```

All 6 tests run offline. Tests that need a model response use simulated data. Some keys are left out on purpose, so `⚠ skip` is expected. Look for the six checks below and `🎉 all pass` on the last line.

```
✅ test_skip_when_no_key
✅ test_compare_returns_only_valid_replies
✅ test_reply_dataclass_shape
✅ test_compare_one_provider_set
✅ test_openai_request_uses_reasoning_model_limit
✅ test_gemini_output_includes_thinking_once
```

<a id="program-structure-walkthrough"></a>
## What the program does

| Part | What it does |
|---|---|
| `Reply` | Each company returns a different format. This puts them into the same fields, such as the answer, tokens used and waiting time |
| `call_claude / call_openai / call_gemini` | Asks one company each. Returns `None` when its key is missing |
| `compare(prompt)` | Asks all three, skips each `None` and lists the answers it received |
| `__main__` | Prints the comparison, then runs the self-check |

## Common pitfalls

1. **Each company has its own call.** Anthropic uses `messages.create`, OpenAI uses `chat.completions.create` and Google uses `models.generate_content`. Put the results into the same fields before you compare them.
2. **The token fields have different names.** Anthropic has `input_tokens / output_tokens`, OpenAI has `prompt_tokens / completion_tokens`, and Google has `prompt_token_count / (candidates_token_count + thoughts_token_count)`.
3. **One missing key stops everything.** Skip that company and carry on. The same goes for a live product: when one company is down, the others should still answer.
4. **No waiting time recorded.** You can’t compare speed after the run is over. In a live product, this number helps you decide which company to ask first.
5. **It ran yesterday, and today the model can’t be found.** Companies retire model names. This exercise used `gpt-5-mini` until OpenAI shut it down on 2026-12-11. OpenAI suggests `gpt-6.1-terra` instead. This exercise asks one short question, so it uses the cheaper `gpt-6-luna`. If you see this error, look up the name on the [official deprecations page](https://developers.openai.com/api/docs/deprecations), then pick a model that is still available.

## Want more providers?

OpenRouter, Mistral, Cohere, Groq and other services have OpenAI-compatible addresses, but changing `base_url` may not be enough. Also check the model name, sign-in method, supported parameters, tool schema, response and usage fields, rate limits and error messages:

```python
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"],
)
```

<a id="path-a"></a>

<a id="-path-b--add-a-local-ollama-as-a-fourth-point-of-comparison"></a>
## 🦙 Local version: add Ollama as a fourth point of comparison

Open Ollama, then run `ollama pull gemma4:e4b` to download the model.

Open `starter.py` and paste the code below just above `def compare`. It’s very close to `call_openai`. Only the address, the model and the answer-length settings change.

```python
def call_ollama(prompt: str) -> Reply | None:
    """Ask Ollama on this computer. Returns None if it isn't open, so the program skips it."""
    import requests
    try:
        requests.get("http://localhost:11434/api/tags", timeout=2)
    except Exception:
        return None  # Ollama isn't running
    from openai import OpenAI
    client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    t0 = time.time()
    r = client.chat.completions.create(
        model="gemma4:e4b",
        max_tokens=200,
        reasoning_effort="none",  # thinking could use up all 200 tokens before the answer
        messages=[{"role": "user", "content": prompt}],
    )
    return Reply(
        provider="Ollama-local",
        model="gemma4:e4b",
        text=r.choices[0].message.content or "",
        in_tokens=r.usage.prompt_tokens,
        out_tokens=r.usage.completion_tokens,
        latency_ms=int((time.time() - t0) * 1000),
    )
```

Next, find `for fn in (call_claude, call_openai, call_gemini):` in `compare()` and add `, call_ollama` after `call_gemini`. Save the file and run `python starter.py` again.

You’ll see Ollama’s answer even without any cloud keys. If you see `⚠ skip call_ollama`, Ollama isn’t open yet.

Local runs have no API bill, but they take storage, electricity and time. To find out which one is faster or answers better, try the same question on your own computer.

## Extensions

- **Compare costs** You can follow the `PRICING` example in [the Stage 1 pricing exercise](../../../stages/01-llm-basics.en.md#exercise-3-pricing--latency). Enter the input and output rates for each model, then add a column for the estimated cost in US dollars.
- **Run it a few times**: add a loop inside `compare()`, ask the same question five times and see how much the waiting time changes.
- **Ask another model to score**: let a fourth model grade each answer. [This optional C4 exercise](../../stage-7/02-eval/README.en.md) shows how.
