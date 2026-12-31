<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 5: Reject an answer in the wrong format (Pydantic AI)

An optional exercise in [C3 — Arrange the workflow](../../../stages/04-agent-frameworks.en.md).
> 🎓 Open a terminal in the project folder `examples/stage-4/05-typed-agent`. Install the packages with the commands below. First run the offline test. Then change exactly one thing and run the existing test again. You do not need to rename the file or rewrite the whole solution. To see how a model answers, start the local model. [How to use this curriculum](../../../docs/HOW_TO_USE.en.md)

> 📚 **Want to go deeper?** This folder shows only the main idea. For full chapters, continue with:
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) uses AgentScope to build a Werewolf game in **Section 6.3**. You can see how the program specifies a response format for each role.
> - [Pydantic AI official docs](https://ai.pydantic.dev/) + [Instructor library](https://github.com/567-labs/instructor) (another library that makes a model answer in a set format)
> - More resources: [C3 curated projects](../../../stages/04-agent-frameworks.en.md#-curated-projects)


## Task

How sure is the assistant about its answer? In this exercise it must return both the answer and a confidence score in the **`AnswerWithConfidence`** format.

```python
class AnswerWithConfidence(BaseModel):
    answer: str
    confidence: float = Field(ge=0.0, le=1.0)  # checked at run time: must be between 0 and 1
    sources: list[str]
```

Pydantic AI checks the **format (schema validation)**. In `test.py`, it rejects a `confidence` of `1.1` because the maximum is 1. What if the score is `0.9` but the answer names a different city? **The format can pass even when the city is wrong.**

<a id="how-to-run--two-paths"></a>
## How to run — two versions

> ⚠️ **Each exercise needs its own Python 3.11 virtual environment (`.venv`).** Frameworks may need different package versions. Install only this exercise’s `requirements.txt`. Do not combine it with the files from other exercises.

<a id="path-a-default-free-local"></a>
### Local version (default, free)

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
ollama pull qwen2.5:3b
.\.venv\Scripts\python.exe starter.py
```

**C3 costs** Running one exercise or all five locally costs **$0** in model API fees. Retries take extra time and use more electricity.

<a id="path-b-anthropic-compare-a-cloud-result"></a>
### Cloud version (Anthropic, for comparison)

The cloud version uses `claude-haiku-4-5-20251001` by default. At [standard rates](https://platform.claude.com/docs/en/about-claude/pricing), a million input tokens cost US$1 and a million output tokens cost US$5. One call with 2,000 input tokens and 1,000 output tokens would cost `(2,000 × 1 + 1,000 × 5) ÷ 1,000,000 = US$0.007`.

If the answer has the wrong format, the program may ask again. You could budget **US$0.05** for a first run. Actual costs depend on usage. To see how much the whole chapter cost, add up the cloud charges for all five exercises, including retries.

<small>Model and rates checked · 2026-12-29 UTC</small>

**PowerShell** At the prompt, paste your key and press Enter. Your input stays hidden.

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe starter_anthropic.py
```

<details markdown="1">
<summary>macOS/Linux commands and verification information</summary>

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
ollama pull qwen2.5:3b
./.venv/bin/python starter.py
```

On a Mac, type `bash` and press Enter to start Bash. To try Claude instead, run the next two commands in Bash. At the prompt, paste your key and press Enter. Your input stays hidden.

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python starter_anthropic.py
```

Official sources: [Pydantic AI output](https://ai.pydantic.dev/output/) | [Pydantic AI testing](https://ai.pydantic.dev/testing/) | [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>Packages and official links verified: 2026-08-28 UTC.</small>
</details>

## Validate the logic

```powershell
.\.venv\Scripts\python.exe test.py # checks the format rules with the official TestModel
.\.venv\Scripts\python.exe test_anthropic.py # cloud setup, same format rules
```

`test.py` uses Pydantic AI's official `TestModel` in place of a real model, so it makes no API call. It checks that a wrong format is rejected, such as a confidence above 1, a wrong type, a blank answer or no sources.

<a id="why-type-safe-agents-matter"></a>
## Why set a format for the answer

```
C1, writing tool specs: the format is in the tool spec, for the model to read
    The model can see it, but may not follow it

This exercise: the format is in the code, and the program checks it
    Wrong format → rejected → the model is asked again
    The answer you get in the end has the right format
    Whether it is true still needs a separate check
```

In a real product, this is the difference:

| The model's answer | Format only in the prompt | With Pydantic AI |
|---|---|---|
| A field is missing | Your code has to handle it | Retries automatically, up to the number you set |
| Wrong type (`confidence="high"`) | Later code may crash | Rejected (`ValidationError`), then tried again |
| Out of range (`confidence=1.5`) | Later code gets a wrong number | Rejected, then tried again |
| Extra fields | Depends on how your code reads it | Depends on how the Pydantic format is set up |

**When to use it**: set a format when later code has to read fixed fields. The tool-spec exercise in C1 shows how to write the spec; in this one, the program checks against it. Whether the content is true still needs checking.

## Core Pydantic AI concepts

<a id="agent--output_type"></a>
### Set the output format (`output_type`)

```python
agent = Agent(
    model=...,
    output_type=AnswerWithConfidence,   # ← the model must answer in this format
    system_prompt="..."
)
result = agent.run_sync(question)
answer: AnswerWithConfidence = result.output   # already checked
```

**Does a successful retry mean the answer is right?** The framework tells the model which format to use, checks each reply and retries according to your settings. Passing this check does not prove the answer is correct.

<a id="field-constraints"></a>
### Limit the range of a number (`Field`)

```python
confidence: float = Field(ge=0.0, le=1.0, description="...")
```

`ge` means greater than or equal to, and `le` means less than or equal to. The `confidence` field accepts numbers from 0 to 1, including both 0 and 1. At `1.5`, Pydantic raises a `ValidationError`. This example allows up to 2 retries.

<a id="auto-retry"></a>
### Retry when the format is wrong (`retries`)

```python
Agent(..., retries=2)  # Up to 2 retries after the first answer
```

When the format is wrong, Pydantic AI sends the error back to the model and asks it to try again. Both versions use `build_agent()` in `starter.py`. To allow one more retry, change `retries=2` to `retries=3`.

<a id="what-to-watch-on-each-path"></a>
## What to watch in each version

The starters print only the final answer. To compare how often the first reply matches the format and how many retries it takes, you’ll need to log each request separately.

| What to check | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| Right format on the first try | Test with the same questions | Test with the same questions |
| Number of retries | Write down the real number | Write down the real number |
| Confidence is between 0 and 1 | Checked by Pydantic | Checked by Pydantic |
| Sources are a list | Checked by Pydantic | Checked by Pydantic |
| Cost | Depends on tokens and retries | Model API $0 |

**The point of this exercise**: when you compare models, look at the pass rate, retries, waiting time and cost together. Do not look only at the price per token, and do not assume a larger model saves money just because it retries less.

## Common pitfalls

- **The format is too complex**: the more layers it has, the harder it is for the model to fill in and for you to maintain. Start with the fewest fields, test, then decide whether to split it
- **No `description`**: without `description=` in `Field(...)`, the model does not know what the field is for and is more likely to fill it in wrong
- **`retries=0`**: the first wrong format raises an error right away. Choose the number of retries by how much money and time you can spend, but always set a limit
- **A small model with a complex format**: qwen2.5:3b may retry several times and still fail. Use a larger model or simplify the format

## Want smarter answers?

```powershell
$env:MODEL="claude-sonnet-5"; .\.venv\Scripts\python.exe starter_anthropic.py
$env:MODEL="qwen2.5:7b"; .\.venv\Scripts\python.exe starter.py
```

`MODEL` stays set in this terminal. To go back to the default, run `Remove-Item Env:MODEL`. On macOS or Linux, set it with `export MODEL="qwen2.5:7b"` and clear it with `unset MODEL`.

## Extensions

- **Add tools**: put `@agent.tool` above a function, and the agent can use it first and then answer in the set format
- **Check while it runs**: use `agent.run_stream(...)`
- **Compare models**: run the same format on Claude, GPT, Gemini and a local model, then compare the pass rate, retries and cost
- **Build a web service**: with FastAPI, an answer that passed the check can be used directly as the API response
