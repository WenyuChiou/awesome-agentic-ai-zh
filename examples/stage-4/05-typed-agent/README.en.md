<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 5: Reject an answer in the wrong format (Pydantic AI)

Pairs with [C3 — Workflow Graphs & Agent Frameworks](../../../stages/04-agent-frameworks.en.md) Exercise 5.
> 🎓 **How to use this**: First run the provided `starter.py` (`python starter.py`), then change exactly one small thing and run the existing test again: `python test.py`. If the test fails, undo or fix that one change and try again. You do not need to rename the file or rewrite the whole solution. See [`docs/HOW_TO_USE.en.md`](../../../docs/HOW_TO_USE.en.md) for the full method.

> 📚 **Want to go deeper?** This folder shows only the main idea. For full chapters, continue with:
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents) — a chapter-by-chapter course in Chinese. **This exercise maps to hello-agents' structured output / type-safe chapter**
> - [Pydantic AI official docs](https://ai.pydantic.dev/) + [Instructor library](https://github.com/567-labs/instructor) (another route to typed output)
> - Full references in [C3 curated projects](../../../stages/04-agent-frameworks.en.md#-curated-projects)


## Task

How sure is the assistant about its answer? In this exercise it must return both the answer and a confidence score in the **`AnswerWithConfidence`** format.

```python
class AnswerWithConfidence(BaseModel):
    answer: str
    confidence: float = Field(ge=0.0, le=1.0)  # runtime check
    sources: list[str]
```

Pydantic AI puts **schema validation**—rules about data shape—into the program. If the LLM violates the schema, the framework can reject or retry it. This checks the shape; it **does not prove the answer is true**.

<a id="how-to-run--two-paths"></a>
## How to run — two versions

> ⚠️ **Give each exercise its own Python 3.11 `.venv`.** Do not mix this Pydantic requirement set with the CrewAI exercises.

<a id="path-a-default-free-local"></a>
### Local version (default, free)

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
ollama pull qwen2.5:3b
.\.venv\Scripts\python.exe starter.py
```

Budget: the model API costs **$0**. Local hardware, electricity, and retry time still have a cost.

<a id="path-b-anthropic-compare-a-cloud-result"></a>
### Cloud version (Anthropic, for comparison)

```powershell
$env:ANTHROPIC_API_KEY="sk-ant-..."
.\.venv\Scripts\python.exe starter_anthropic.py
```

Pinned default: `claude-haiku-4-5-20251001`. A request with 2,000 input + 1,000 output tokens costs `2,000 / 1,000,000 × $1 + 1,000 / 1,000,000 × $5 = $0.007`. Validation failure can cause a retry, so set a provider spend limit of **$0.05**.

<details markdown="1">
<summary>macOS/Linux commands and verification information</summary>

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
ollama pull qwen2.5:3b
./.venv/bin/python starter.py

# Only if you want to compare Claude
export ANTHROPIC_API_KEY="sk-ant-..."
./.venv/bin/python starter_anthropic.py
```

Official sources: [Pydantic AI output](https://ai.pydantic.dev/output/) | [Pydantic AI testing](https://ai.pydantic.dev/testing/) | [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>Packages, model IDs, prices, and official links verified: 2026-08-28 UTC.</small>
</details>

## Validate the logic

```powershell
.\.venv\Scripts\python.exe test.py # official TestModel + schema boundaries
.\.venv\Scripts\python.exe test_anthropic.py # Anthropic setup + the same output contract
```

`test.py` uses Pydantic AI's official `TestModel` and verifies that `AnswerWithConfidence` rejects out-of-range confidence, wrong types, blank answers, and empty sources. It makes no LLM call.

## Why type-safe agents matter

```
C1 Exercise 6: schema = JSON Schema in the prompt
    LLM sees it, but what it returns is up to the LLM (may violate)

C3 Exercise 5: schema = Pydantic model in code
    LLM violates → framework auto-raises → retry / fix
    A successful output has passed runtime shape checks
    Factual truth still needs a separate check
```

For production:

| Need | Prompt-only schema | Pydantic AI |
|---|---|---|
| LLM drops a field | Your downstream code needs try/except | Auto-retry until conformant |
| Wrong type (confidence="high") | Downstream crash | Pydantic ValidationError, retry |
| Out of bound (confidence=1.5) | Downstream gets bad data | Reject, retry |
| Extra fields | Depends on your parser | Handled by the Pydantic model's configuration |

**Bottom line**: typed output is useful when downstream code needs fixed fields. C1 Exercise 6 teaches schema design; this exercise turns a schema into a runtime contract and reminds you to add fact checking.

## Core Pydantic AI concepts

### Agent + output_type

```python
agent = Agent(
    model=...,
    output_type=AnswerWithConfidence,   # ← force LLM into this shape
    system_prompt="..."
)
result = agent.run_sync(question)
answer: AnswerWithConfidence = result.output   # validated object
```

**Key**: the framework converts the Pydantic schema into structured-output instructions, validates the response, and retries according to your settings. A successful retry means the format passed—not that the content is true.

### Field constraints

```python
confidence: float = Field(ge=0.0, le=1.0, description="...")
```

`ge` means greater than or equal to, and `le` means less than or equal to. The `confidence` field accepts numbers from 0 to 1, including both 0 and 1. At `1.5`, Pydantic raises a `ValidationError`. This example allows up to 2 retries.

### Auto-retry

```python
Agent(..., retries=3)  # default 1, configurable
```

When Pydantic AI sees a ValidationError, it appends the error message back into the prompt and asks the LLM to retry.

<a id="what-to-watch-on-each-path"></a>
## What to watch in each version

| Observation | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| First-attempt schema pass | Measure with the same cases | Measure with the same cases |
| Retry count | Record the actual result | Record the actual result |
| Confidence bounds | Enforced by Pydantic | Enforced by Pydantic |
| Sources is a list | Enforced by Pydantic | Enforced by Pydantic |
| Cost | Depends on tokens and retries | Model API $0 |

**Teaching point**: when comparing models, record pass rate, retries, latency, and cost together. Do not look only at per-token price, and do not assume a larger model is always cheaper.

## Common pitfalls

- **`output_type` too complex**: deep nesting is harder to generate and maintain. Start with the minimum fields, then use evaluations to decide whether to split it
- **Missing `description`**: `Field(...)` without `description=` leaves the LLM guessing what the field is for
- **`retries=0`**: failure raises immediately. Choose a bounded retry count from your cost, latency, and failure patterns
- **Small model + deep nesting**: qwen2.5:3b may retry many times and still fail. Upgrade or flatten

## Want smarter answers?

```powershell
$env:MODEL="claude-sonnet-5"; .\.venv\Scripts\python.exe starter_anthropic.py
$env:MODEL="qwen2.5:7b"; .\.venv\Scripts\python.exe starter.py
```

`MODEL` stays set in this terminal. To go back to the default, run `Remove-Item Env:MODEL` (`unset MODEL` on macOS or Linux).

## Extensions

- **Add tools**: Pydantic AI agents can have tools + structured output simultaneously via `@agent.tool`
- **Stream typed output**: `agent.run_stream(...)` validates as it streams
- **Cross-model comparison**: run the same schema across Claude / GPT / Gemini / local models; compare pass rate, retries, and cost
- **Production wiring**: Pydantic AI integrates with FastAPI; a validated output can become an API response model
