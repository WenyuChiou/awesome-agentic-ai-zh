<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 6: Does a clear tool description help?

Corresponds to [C1 — Tool Use & Your First Agent Loop](../../../stages/03-tool-use-and-hello-agent.en.md) Exercise 6.
> 🎓 **How to use this**: First run the provided `starter_bad.py` and `starter_good.py` (`python starter_bad.py`, `python starter_good.py`), then change exactly one small thing and run the existing tests again: `python test.py` and `python test_anthropic.py`. If a test fails, undo or fix that one change and try again. You do not need to rename the files or rewrite the whole solution. See [`docs/HOW_TO_USE.en.md`](../../../docs/HOW_TO_USE.en.md) for the full method.

> 📚 **Compare the tool descriptions.** Find `convert_temperature` in `starter_bad.py` and `starter_good.py`. Which version tells you how to supply the temperature and unit?
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents) — a chapter-by-chapter course in Chinese. **This exercise maps to hello-agents' [Extra08 — How to Write a Good Skill](https://github.com/datawhalechina/hello-agents/blob/main/Extra-Chapter/Extra08-如何写出好的Skill.md)**
> - [OpenAI Function Calling guide](https://developers.openai.com/api/docs/guides/function-calling) + [the schema design cheatsheet](../../../resources/schema-design-cheatsheet.en.md)
> - Full references in [C1 curated projects](../../../stages/03-tool-use-and-hello-agent.en.md#-curated-projects)


## Why this matters

Ask “What’s 32 degrees Celsius in Fahrenheit?” Which tool does the model choose? Its **prompt includes the tool schema**. Compare the versions in `starter_bad` and `starter_good`.

1. Read each tool’s `description`. Can you tell when to use `process_data` and when to use `convert_temperature`?
2. Check whether `required` lists both `value` and `unit`. Does `enum` limit the unit to `celsius` and `fahrenheit`?
3. Check the type of `value`. A temperature should be a `number`. A `string` would treat it as text.

Test both versions on the same questions. Count how often the assistant chooses `convert_temperature` in each one.

<a id="how-to-run--two-paths"></a>
## How to run — two versions

<a id="path-a-default-free-local-4-starters"></a>
### Local version (default, free)

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b

python starter_bad.py    # watch a bad schema mislead qwen
python starter_good.py   # watch a good schema lead qwen to the right tool
```

Budget: **$0 API cost**; hardware, memory, and electricity are excluded.

<a id="path-b-anthropic-cloud-comparison"></a>
### Cloud version (Anthropic, for comparison)

```powershell
pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "your-key"

python starter_bad_anthropic.py
python starter_good_anthropic.py
```

Budget: reserve **$0.05** per run. Actual cost is `input tokens × $1 / 1,000,000 + output tokens × $5 / 1,000,000`; Tool Use also adds prompt tokens. Prices checked on `2026-08-27`.

## Validate the logic without API credits (mock-based)

```powershell
python test.py            # tests the local version, starter_bad + starter_good
python test_anthropic.py  # tests the cloud version, starter_*_anthropic
```

Each test suite also asserts on the schema structure directly (`good` has `required` + `enum`; `bad` doesn't) — not just on the LLM's choice.

## Bad vs good schema A/B

| Design dimension | Bad | Good |
|---|---|---|
| Description | "Process data." | "Use only to summarize structured JSON table rows. Do not use for temperature conversion." |
| Param types | All `string` | `number` / `array` / actual types |
| Required | None | `["value", "unit"]` |
| Enum constraint | None | `["celsius", "fahrenheit"]` |
| Error return | Plain string | Structured dict + retry_hint |

<a id="what-to-watch-on-each-path-the-teaching-point"></a>
## What to watch in each version (the teaching point)

Try this in Ollama. Do different models pick the same tool? Keep the prompt, schema and test cases fixed and record each choice.

| Observation | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| Whether bad schema guesses right | Measure with a fixed eval | Measure with a fixed eval |
| Whether good schema picks correctly | Measure with a fixed eval | Measure with a fixed eval |
| Gap between bad and good | Measure with a fixed eval | Measure with a fixed eval |

In other words: measure schema quality and model behavior together with a fixed eval. Want to run a cheap model (qwen / mistral) in production? Your schemas need to be solid enough to run in production.

## Further reading

More schema design rules in [`resources/schema-design-cheatsheet.en.md`](../../../resources/schema-design-cheatsheet.en.md): clear usage, correct types, required fields, enum constraints, structured error returns.

## Extensions

- **Deliberately break the good schema** — remove one `enum` constraint and watch qwen start to miss
- **Add a third tool** — one with usage similar to but boundary-blurry with `convert_temperature`, and observe the LLM's choice
- **Combine with the structured-error pattern** from [`../05-error-handling/`](../05-error-handling/) — schema design + error handling is the combo for shipping to production
