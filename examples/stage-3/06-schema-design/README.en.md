<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 6: Does a clear tool description help?

An optional exercise in [C1 — Tools and the loop](../../../stages/03-tool-use-and-hello-agent.en.md).
> 🎓 Open a terminal in the project folder that contains `stages` and `examples`. [Activate `.venv`](../../../resources/setup-guide.en.md#stage-3), then run `cd examples/stage-3/06-schema-design`. Install the packages with the commands below. First run the offline test. Then change exactly one thing and run the existing test again. You do not need to rename the file or rewrite the whole solution. To see how a model answers, start the local model. [How to use this curriculum](../../../docs/HOW_TO_USE.en.md)

> 📚 **Compare the tool descriptions.** Find `convert_temperature` in `starter_bad.py` and `starter_good.py`. Which version tells you how to supply the temperature and unit?
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) also covers descriptions in [Extra08 — How to Write a Good Skill](https://github.com/datawhalechina/hello-agents/blob/main/Extra-Chapter/Extra08-如何写出好的Skill.md) (in Chinese). How does the assistant know when to use a particular tool or Skill?
> - [OpenAI Function Calling guide](https://developers.openai.com/api/docs/guides/function-calling) + [the schema design cheatsheet](../../../resources/schema-design-cheatsheet.en.md)
> - More resources: [C1 curated projects](../../../stages/03-tool-use-and-hello-agent.en.md#-curated-projects)


## Why this matters

Ask “What’s 32 degrees Celsius in Fahrenheit?” Which tool does the model choose? Its **prompt includes the tool schema**. Compare the versions in `starter_bad` and `starter_good`.

1. Read each tool’s `description`. Can you tell when to use `process_data` and when to use `convert_temperature`?
2. Check whether `required` lists both `value` and `unit`. Does `enum` limit the unit to `celsius` and `fahrenheit`?
3. Check the type of `value`. A temperature should be a `number`. A `string` would treat it as text.

Both versions can pick `convert_temperature`. Now check `observation`. The tool in `starter_bad.py` just returns a line of text. The one in `starter_good.py` does the conversion. You should get 89.6°F for 32°C.

<a id="how-to-run--two-paths"></a>
## How to run — two versions

<a id="path-a-default-free-local-4-starters"></a>
### Local version (default, free)

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
pip install -r requirements.txt
python test.py
ollama pull qwen2.5:3b

python starter_bad.py    # Check which tool the model chose
python starter_good.py   # Check the input temperature, unit and result
```

Budget: **$0 API cost**; hardware, memory, and electricity are excluded.

<a id="path-b-anthropic-cloud-comparison"></a>
### Cloud version (Anthropic, for comparison)

**Budget** You can set aside US$0.05 per run. [Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) costs US$1 per million input tokens and US$5 per million output tokens at [standard rates](https://platform.claude.com/docs/en/about-claude/pricing).

At those rates, the estimated cost per request in US dollars is `(input tokens × 1 + output tokens × 5) ÷ 1,000,000`. Tool descriptions and system instructions count as input.

Each version makes 1 model request to pick a tool. If you run both once, add the cost of those 2 requests to get the total for the comparison.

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

python starter_bad_anthropic.py
python starter_good_anthropic.py
```

<a id="validate-the-logic-without-api-credits-mock-based"></a>
## Validate the logic without API credits

```powershell
python test.py            # tests the local version, starter_bad + starter_good
python test_anthropic.py  # tests the cloud version, starter_*_anthropic
```

Both tests use `unittest.mock`. They never call a real API, so they cost $0. They also check the specs themselves: the good version has `required` and `enum`; the bad one does not.

<a id="bad-vs-good-schema-ab"></a>
## How the two tool specs differ

| What to compare | Bad version | Good version |
|---|---|---|
| Description (`description`) | "Process data." | "Use only to summarize structured JSON table rows. Do not use for temperature conversion." |
| Argument types | Everything is text (`string`) | `number` or `array`, to match the real data |
| Required fields (`required`) | Not listed | `["value", "unit"]` |
| Allowed values (`enum`) | No limit | `["celsius", "fahrenheit"]` |
| What reaches `convert_temperature` after validation? | Only `value` | Both `value` and `unit` |

**Both versions require `value` and `unit` at runtime.** If the model gives the temperature as `32` without saying Celsius or Fahrenheit, both programs reject the request. The `bad` schema leaves out that requirement. Even when the model supplies both fields correctly, the `bad` version passes only `value` to the conversion function.

An invalid unit produces an `error` before the function runs. That’s why you won’t see the `retry_hint` inside the function in `starter_good.py` or `starter_good_anthropic.py`.

<a id="what-to-watch-on-each-path-the-teaching-point"></a>
## What to watch in each version

Try this in Ollama. Do different models pick the same tool? Keep the prompt, schema and test cases fixed and record each choice.

| What to check | How to record it |
|---|---|
| How often the bad version is right | Ask the same question 5 times and count how often it picks `convert_temperature` |
| How often the good version is right | Ask it 5 times too |
| The gap | Subtract one number from the other |

Want to use a cheaper, smaller model (such as qwen or mistral) in a real product? Write the tool spec even more clearly, then test it on the same set of questions.

## Further reading

More tips are in the [schema design cheatsheet](../../../resources/schema-design-cheatsheet.en.md): say when to use the tool, use the right types, mark required fields, limit the allowed values, and write clear errors.

## Extensions

- **Break the good version on purpose**: remove `enum` and see whether qwen starts filling in the wrong unit
- **Add a third tool**: write one that looks a lot like `convert_temperature` and see which one the model picks
- **Combine it with the errors from Exercise 5**: see [`../05-error-handling/`](../05-error-handling/). A tool needs both a clear spec and clear errors before you ship it
