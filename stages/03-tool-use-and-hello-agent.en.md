# C1 — Tool Use & Your First Agent Loop ⭐

> [繁體中文](./03-tool-use-and-hello-agent.md) | [简体中文](./03-tool-use-and-hello-agent.zh-Hans.md) | **English**

> [← Stage 3 Tools and skills](tools-and-skills.en.md) · **Track C · Build your own agent** · [Next: C2 Look things up and remember preferences](06-memory-rag.en.md)

<a id="stage-3--tool-use--your-first-agent-loop-"></a>

“How warm is it in Taipei right now?” Where can the model look if it has no current reading?

The model asks your program to look up the temperature. The program checks the city and unit, calls the weather tool, then passes the result back to the model for its answer. That’s **Tool Use**.

**This tool always returns 26°C** so you can check the answer. For the current temperature, you’d need a live weather source.

<!-- freshness: canonical=stages/03-tool-use-and-hello-agent.md; verified_on=2026-12-16; scope=models,pricing,tool-apis,security; max_age_days=90 -->

<a id="-learning-objectives"></a>
## 📌 Learning goals

- Identify what the model requested and what the tool returned.
- Write a weather tool and reject requests with no city.
- Let the assistant check again, with a cap on how many steps it can take.
- Tell when the model needs new facts and when it can just format the facts you have.
- Optional practice — compare two tool descriptions or two models on the same questions.

<a id="-entry-conditions"></a>
## 🚪 Entry requirements

Finish the [shared foundation, Stages 0–3](../README.en.md#shared-foundation-stages-03), then do these two things.

1. Run the examples in [your first Python program](../resources/first-python.en.md) until you can read a function and a dictionary (`dict`).
2. Do [coding Exercise 1 in Stage 1](01-llm-basics.en.md#exercise-1-ask-a-model-from-code), so you have called a model yourself once.

In Stage 3, you saw how tools made by other people help an assistant look things up. Here, you write that tool.

Need the project files? On [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh), choose **Code → Download ZIP** and unzip the file. [Install uv and Python 3.12](../resources/setup-guide.en.md#install-python), then [activate the project’s virtual environment](../resources/setup-guide.en.md#stage-3). Run `python` and `python -m pip` in that same terminal throughout this chapter.

<details markdown="1">
<summary>Expand setup, time, and costs</summary>

**Local practice** uses Ollama with `qwen2.5:3b`. This time the model needs to be able to request tools.

Open Ollama. To start it from the command line, open a second terminal, run `ollama serve`, and leave it open. Paste these two lines in your exercise terminal.

```powershell
ollama pull qwen2.5:3b
python -m pip install "openai>=3.5,<4"
```

**Cloud comparison** uses Anthropic. The install command keeps the SDK on 1.x for compatibility with this chapter’s Haiku 4.5 examples.

```powershell
python -m pip install "anthropic>=1.1,<2"
```

Once the package is installed, [set `ANTHROPIC_API_KEY`](../examples/README.en.md#cloud-key) in the same window. Enter the key only in your terminal. Please keep it out of your code and Git commits.

**Time**: Plan about 2–3 hours for Exercises 1–3. Exercises 4–7 are optional. Doing them all takes about 3–5 more hours.

**Cost calculation**:

```text
cost = input tokens ÷ 1,000,000 × input price
     + output tokens ÷ 1,000,000 × output price
```

At the [standard rates](https://platform.claude.com/docs/en/about-claude/pricing) checked on 2026-12-16, Claude Haiku 4.5 costs `$1 / $5` per million input and output tokens, respectively. A request with 2,000 input and 1,000 output tokens costs about `$0.007`. A tool loop can send multiple requests. Budget `$0.05` to `$0.25` per exercise (each one says how much) and `$1` for the chapter, then adjust based on actual usage.

The local version (Ollama) costs **`$0` in API fees** and uses your own hardware, memory and electricity.

</details>

## 🧩 Eight core terms first

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">Question</th><th scope="col" nowrap="nowrap">Core term</th><th scope="col" nowrap="nowrap">Meaning</th><th scope="col" nowrap="nowrap">In this chapter</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Who can act?</th><td><a id="tool-use"></a><strong>Tool Use</strong></td><td>Ask a program for help, like asking someone to check the weather.</td><td>Your program decides whether to run the tool. The model has no direct access to your computer here.</td></tr>
<tr><td><a id="function-calling"></a><strong>Function Calling</strong></td><td>A request your program can read.</td><td>Name the function and give it the values it needs. Those values are the <strong>arguments</strong>.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">How do we look it up?</th><td><a id="tool-schema"></a><strong>Tool Schema</strong></td><td>A blank form with the tool’s name, purpose, required fields, and data types.</td><td>The weather tool needs a city and a unit. Your program still checks the values and permissions.</td></tr>
<tr><td><a id="tool-call"></a><strong>Tool Call</strong></td><td>The form the model filled out.</td><td>Ask <code>get_weather</code> about Taipei in <code>celsius</code>. Only run tools on your approved list (the <strong>allowlist</strong>).</td></tr>
<tr><td><a id="tool-result"></a><strong>Tool Result</strong></td><td>The answer the tool sends back.</td><td>Use the request identifier (<strong>call ID</strong>) to match 26°C to the right question. Report an error if the lookup fails.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">How do we answer?</th><td><a id="agent-loop"></a><strong>Agent Loop</strong></td><td>Read the result and decide whether to answer or look again.</td><td>Your program checks every request and stops at the turn limit.</td></tr>
<tr><td><a id="react"></a><strong>ReAct</strong></td><td>Reasoning + Acting. Choose a step, act, and see what happened.</td><td>After getting the temperature in Celsius, decide whether to convert it to Fahrenheit. Log only what the assistant did (action) and what the tool returned (observation).</td></tr>
<tr><td><a id="structured-output"></a><strong>Structured Output</strong></td><td>Fill in fixed fields with facts you have.</td><td>Put Taipei and 26°C in separate fields. A valid format can contain a wrong number. Handle refusals and incomplete answers separately.</td></tr>
</tbody>
</table>
</div>

Programs exchange data as text in **JavaScript Object Notation (JSON)**. **JSON Schema** describes how to fill in the form. Your program still has to check the values and permissions.

Treat text from tools as data. Never let it override your instructions. Log actions and results without asking for the model’s private chain of thought.

Here’s one complete round trip. `model → tool call → execute → tool result → model`.

![Six steps of one weather lookup. The model lacks data and fills in a request. Your code checks it, runs get_weather and sends the result back. The model writes the answer.](../resources/diagrams/tool-use-loop.en.png)

The model in the top row only asks. Your code in the bottom row does the work. It checks the tool name and city (step 3) before it runs `get_weather` (step 4). A blank city stops at step 3.

<a id="choose-the-right-method-first"></a>
<a id="-choose-the-right-method-first"></a>
## 🧭 An answer, a fixed format, or a tool?

<div align="center" class="reader-table-picker" markdown="1">

| What you need | Start with | Example |
|:---|:---|:---|
| Only a text answer | A normal model response | Rewrite an email |
| Data in a fixed shape | Structured Output | Extract a name and date |
| Live data or an action | Function Calling / Tool Use | Check weather, create a ticket |

</div>

Can you use a search tool the provider already runs? The optional example below uses DeepSeek.

**Privacy:** Practise with public URLs or synthetic files only. Do not upload private data.

<details markdown="1">
<summary>Optional reading. Which tools does DeepSeek provide, and what do they cost?</summary>

DeepSeek provides web search, URL reading and file input for `deepseek-flash` conversations. These are tools available to the same model. The **Model Context Protocol (MCP)** is a standard for connecting applications to tools or data.

DeepSeek announced hosted tools on 2026-11-13. Use web tools when the model decides when to search. Use the standalone Search & Fetch APIs when your code decides when to search or fetch a URL.

Since 2026-11-18, model-triggered search and fetch have no separate call fee; only model token usage is billed. Standalone text search and fetch each cost US$0.75 per 1,000 successful requests. File parsing and **OCR** (optical character recognition, extracting text from images) cost US$0.225 per 1,000 pages.

[Release note](https://api-docs.deepseek.com/updates/?release=releasing-the-full-suite-of-application-apis) · [Web tools](https://api-docs.deepseek.com/guides/web_tools/) · [Search & Fetch](https://api-docs.deepseek.com/guides/search/) · [Pricing](https://api-docs.deepseek.com/quick_start/pricing/)

<small>DeepSeek documentation checked 2026-12-01 UTC. These tools weren’t tested here.</small>

</details>

<a id="structured-output-structured-outputs--json-mode--function-callings-twin"></a>
### Structured outputs: put the answer into fixed fields

To look up the temperature in Taipei, the model can use Function Calling to ask your program to run a weather tool. Once you have 26°C, use Structured Output to put the city, temperature, and unit in separate fields. In Function Calling, the schema specifies the arguments the tool takes. In Structured Output, it specifies the fields in the answer.

<details markdown="1">
<summary>Expand strict mode, JSON mode, and common limitations</summary>

- **JSON mode** usually guarantees only that the response can be parsed as JSON; it does not necessarily follow your field rules.
- **Structured Output** constrains the schema shape within provider-supported limits; refusal, truncation, or semantic errors can still occur.
- **OpenAI strict mode** requires every object to set `additionalProperties: false` and list all properties as required; Chat Completions is still not strict by default.
- **Anthropic strict tool use** also uses `strict: true`. In an Anthropic tool definition, put the argument schema in `input_schema`. Check permissions before running the tool.
- **Ollama/other compatible endpoints** vary by model and version. Check with a fixed **eval** (the same questions every time); do not infer identical behavior from “compatible.”

For Python model-based schema management, see [567-labs/instructor](https://github.com/567-labs/instructor); for constrained decoding, see [dottxt-ai/outlines](https://github.com/dottxt-ai/outlines). Whichever you use, the program must handle parsing and semantic errors.

</details>

## ⚠️ Five guardrails before writing your first agent

1. Only run tools on the allowlist.
2. Check argument types, ranges, and permissions first.
3. Give a weather lookup read-only access.
4. Ask for confirmation before deleting data, paying, or sending email.
5. Limit the number of turns, the wait per call (timeout), and total spending.

## 📚 Required reading

Suggested reading order:

1. [Ollama Tool Calling](https://docs.ollama.com/capabilities/tool-calling) ⭐⭐⭐⭐⭐ — Watch the model request one tool call, then see how it uses the result to decide whether to make another.
2. [Anthropic — How Tool Use Works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works) ⭐⭐⭐⭐⭐ — Find where the model makes its request, where the application runs the tool, and how the tool result gets back to the model.
3. [ReAct paper](https://arxiv.org/abs/2210.03629) ⭐⭐⭐⭐ — Start with the abstract to see how ReAct combines Reasoning and Acting. Save the equations for later.

### Classic agent paradigms (thinking patterns)

<details markdown="1">
<summary>Expand for the differences between CoT, ReAct, Reflection, and Planning</summary>

<div align="center" class="reader-table-picker" markdown="1">

| Term | Plain-language use | Where to learn it |
|:---|:---|:---|
| **Chain-of-Thought (CoT)** | Early prompt techniques often asked for intermediate reasoning. Do not treat a full private chain of thought as a general output requirement; when checking, look at the final answer and a short, verifiable reason | [Stage 2](02-prompt-engineering.en.md) |
| **ReAct** | Alternate actions and observations in a loop, then decide the next step | Exercise 3 of this chapter |
| **Reflection** | A broad practice of using one round of feedback to improve the next attempt | The Reflection section below |
| **Reflexion / Self-Refine** | Research patterns with an explicit Actor/Critic or self-feedback process | This chapter’s concepts; persistent-memory version in [C2](06-memory-rag.en.md) |
| **Planning** | Break the task into steps, then adjust the plan from results | [Advanced design](07.5-advanced-agentic-concepts.en.md) |

</div>

These terms describe different ways to solve problems, not the only test for whether something is an Agent. Computer-use, CodeAct, and workflow agents may use different loops too.

</details>

## 🛠 Hands-on exercises

In **Exercises 1–3**, make one call, choose a tool, then stop at the right time. **Exercises 4–7 are optional.** Try a multi-step lookup, handle errors, rewrite a tool description, and connect your tool to another assistant.

**Each exercise runs in two ways.** The local version uses Ollama on your computer. The cloud version uses the Anthropic API. Either one completes the exercise.

<a id="exercise-1-function-calling-one-tool-one-call"></a>
### Exercise 1: Let the model check the weather with a tool

**Try the test first.** In the terminal where you [activated `.venv`](../resources/setup-guide.en.md#stage-3), run these commands from the project root. Once the packages are installed, the test uses simulated replies. You don’t need an API key or a running Ollama server.

```powershell
python -m pip install "openai>=3.5,<4" "anthropic>=1.1,<2"
python examples/stage-3/01-function-calling/test.py
```

If you see `all pass`, the program got the expected 26°C and blocked a tool outside the allowlist. Open [Exercise 1](../examples/stage-3/01-function-calling/README.en.md) for the test and full program. Comments and some printed lines in the example programs are in Chinese. The English README explains them.

**Try a local model.** Start Ollama and run `ollama pull qwen2.5:3b`. Expand “Local version” below and save the code in the project root as `hello_tool.py`. Does the model use the tool result to answer 26°C?

<details markdown="1">
<summary>Local version: complete copyable Ollama example (API cost <code>$0</code>)</summary>

```python
import json

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

TOOLS = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get demonstration weather data for a specified city",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "City name, for example Taipei"},
                "unit": {"type": "string", "enum": ["celsius"]},
            },
            "required": ["city", "unit"],
            "additionalProperties": False,
        },
    },
}]


def get_weather(city: str, unit: str) -> dict:
    if unit != "celsius":
        raise ValueError("Only celsius is accepted")
    return {"city": city, "temperature": 26, "unit": unit}


messages = [{"role": "user", "content": "What is the temperature in Taipei now?"}]
first = client.chat.completions.create(
    model="qwen2.5:3b", messages=messages, tools=TOOLS
)
assistant = first.choices[0].message
messages.append(assistant.model_dump(exclude_none=True))

for call in assistant.tool_calls or []:
    if call.function.name != "get_weather":
        raise ValueError(f"Tool not allowed: {call.function.name}")
    args = json.loads(call.function.arguments)
    if (
        not isinstance(args, dict)
        or set(args) != {"city", "unit"}
        or not isinstance(args["city"], str)
        or not args["city"].strip()
        or args["unit"] != "celsius"
    ):
        raise ValueError("city must be a non-empty string and unit must be celsius")
    result = get_weather(args["city"], args["unit"])
    messages.append({
        "role": "tool",
        "tool_call_id": call.id,
        "content": json.dumps(result, ensure_ascii=False),
    })

if not assistant.tool_calls:
    raise RuntimeError("The model did not call a tool; check the model and schema")

final = client.chat.completions.create(
    model="qwen2.5:3b", messages=messages, tools=TOOLS
)
print(final.choices[0].message.content)

assert assistant.tool_calls[0].function.name == "get_weather"
assert any(message["role"] == "tool" for message in messages)
```

```powershell
python hello_tool.py
```

This uses the **OpenAI Python SDK connected to Ollama’s compatible Chat Completions endpoint**; data is not sent to the OpenAI cloud. `additionalProperties: false` helps with the schema, but Ollama and OpenAI strict-mode guarantees are not identical; the program must still validate.

If the model does not call the tool, keep the question, model, and schema unchanged and rerun three times, recording the success count; do not declare that the model “does not support it” after one failure.

</details>

> **Using the cloud?** The example uses Haiku 4.5. If you want to switch to Haiku 5.5, read the upgrade and cost notes in the cloud version below.

<details markdown="1">
<summary>Cloud version: complete Anthropic round trip (reserve <code>$0.05</code> first per run)</summary>

> **Switching to Haiku 5.5?** These examples use **Haiku 4.5** as a compatibility baseline. It is not the latest or the cheapest model. The new fixed ID is `claude-haiku-5-5`, but changing only the ID is not enough. Read the [Haiku 5.5 migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide), then change these.
>
> - It thinks first by default (adaptive thinking). Use only the content where `type == "text"` as the answer.
> - Remove `temperature`, `top_p` and `top_k`.
> - Recount tokens, the output limit and your budget.
> - In a tool loop, keep thinking blocks unchanged and only add to the history.
>
> Passing offline tests does not mean a live model answers well.

```python
import json
import os

import anthropic

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
tools = [{
    "name": "get_weather",
    "description": "Get demonstration weather data for a specified city",
    "input_schema": {
        "type": "object",
        "properties": {
            "city": {"type": "string"},
            "unit": {"type": "string", "enum": ["celsius"]},
        },
        "required": ["city", "unit"],
        "additionalProperties": False,
    },
}]


def get_weather(city: str, unit: str) -> dict:
    return {"city": city, "temperature": 26, "unit": unit}


messages = [{"role": "user", "content": "What is the temperature in Taipei now?"}]

first = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=512,
    tools=tools,
    messages=messages,
)
messages.append({"role": "assistant", "content": first.content})
tool_results = []
for block in first.content:
    if block.type == "tool_use":
        if block.name != "get_weather":
            raise ValueError(f"Tool not allowed: {block.name}")
        if (
            set(block.input) != {"city", "unit"}
            or not isinstance(block.input["city"], str)
            or not block.input["city"].strip()
            or block.input["unit"] != "celsius"
        ):
            raise ValueError("city must be a non-empty string and unit must be celsius")
        result = get_weather(block.input["city"], block.input["unit"])
        tool_results.append({
            "type": "tool_result",
            "tool_use_id": block.id,
            "content": json.dumps(result, ensure_ascii=False),
        })

if not tool_results:
    raise RuntimeError(f"No tool request; stop_reason={first.stop_reason}")

messages.append({"role": "user", "content": tool_results})
final = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=512,
    tools=tools,
    messages=messages,
)
print("\n".join(block.text for block in final.content if block.type == "text"))
```

Save it in the project root as `hello_claude.py`. Install the package and set the key as shown under “setup, time, and costs” near the top of this page, then run `python hello_claude.py`.

An Anthropic client-tool failure must use the corresponding `tool_use_id` and add `"is_error": true`. Do not insert a tool result into the system prompt.

</details>

<a id="exercise-2-multi-tool-selection"></a>
### Exercise 2: Three tools, pick the right one

“Am I busy tomorrow?” calls for `calendar_lookup`. “What’s 20 divided by 5?” needs `calculator`. For news, use `web_search`. This test uses mock data and never reads your calendar.

Run the test from the project root. Check which tool handles each question.

```powershell
python examples/stage-3/02-multi-tool-selection/test.py
```

You pass when you see `all pass`.

<details markdown="1">
<summary>Expand both versions, observation points, and budget</summary>

- [Local version guide (Ollama)](../examples/stage-3/02-multi-tool-selection/README.en.md): run `python starter.py`.
- The same folder’s `starter_anthropic.py` is the cloud version; run `python test_anthropic.py` to validate the message shape with a mock first.
- Observe `tool_calls[0].function.name`, then confirm that the program rejects unknown names.
- Do not dispatch tools with `globals()[model_name]()` or `eval()`.

The local version has `$0` in API cost; reserve `$0.05` for one cloud round first.

</details>

<a id="exercise-3-implement-react-from-scratch-no-framework"></a>
### Exercise 3: Write the loop yourself (ReAct)

“How big is Taipei’s population compared with New York’s?” Look up both sample figures with `lookup_fact`, then use `calculator`. Test that the loop stops when done and also stops at the limit if the model keeps requesting tools.

```powershell
python examples/stage-3/03-react-from-scratch/test.py
```

You pass when you see `all pass`.

<details markdown="1">
<summary>Expand the loop outline (a sketch, not runnable), both versions, and completion conditions</summary>

```python
for step in range(MAX_STEPS):
    response = ask_model(messages, tools)
    calls = read_tool_calls(response)
    if not calls:
        return read_final_text(response)
    for call in calls:
        name, args, call_id = validate_call(call)
        result = TOOL_IMPL[name](**args)
        messages.append(make_tool_result(call_id, result))
raise RuntimeError(f"Agent exceeded {MAX_STEPS} steps and stopped")
```

The real program must also put the assistant’s Tool Call back into history and handle refusal, max tokens, timeout, unknown tools, JSON parsing, and tool exceptions. Both complete versions are in [`03-react-from-scratch`](../examples/stage-3/03-react-from-scratch/README.en.md).

Read the trace. Which tool did the assistant request? What arguments did it send? What did the tool return? Compare that result with the final answer. Recording `action / observation / final` lets you check these steps without needing the model’s private reasoning.

The example above calls the limit `MAX_STEPS`. The starter code calls it `max_iter`. Stop at the limit, and don’t count a truncated answer as complete. The local version costs `$0` in API fees. Allow `$0.05` per cloud run.

</details>

<a id="exercise-4-multi-step-reasoning-task"></a>
### Exercise 4: Add more steps, from ratio to percentage

Now ask for the population ratio as a percentage.

```powershell
python examples/stage-3/04-multi-step-reasoning/test.py
```

You pass when you see `all pass`. To follow each step, open `test.py` and find call IDs `t1` to `t4`. Each result becomes a number the next step needs.

<details markdown="1">
<summary>Expand the task, comparison method, and budget</summary>

Use `lookup_population` for each city’s sample population, `divide` for the ratio, and `to_percentage` for the percentage. Follow each result into the next call.

See [`04-multi-step-reasoning`](../examples/stage-3/04-multi-step-reasoning/README.en.md) for both approaches. Keep the prompt, tools, schema, `MAX_STEPS` and test cases fixed. Run each model at least five times and record success rates and failure types.

The local version has `$0` in API cost; reserve `$0.10` for multiple cloud requests. A larger model may be more stable, or merely more expensive. Test both on the same questions before you decide.

</details>

<a id="exercise-5-error-handling"></a>
### Exercise 5: What if a tool times out?

**Did the tests fetch today’s weather?** Both use simulated replies. Here the lookup times out. Watch how the program reports the error to the model and when it stops retrying.

```powershell
python examples/stage-3/05-error-handling/test.py
python examples/stage-3/05-error-handling/test_anthropic.py
```

You pass when both show `all pass`.

<details markdown="1">
<summary>Expand error categories, bounded retry, and budget</summary>

<div align="center" markdown="1">

| Error | What the program does first | Send back to the model? |
|:---|:---|:---|
| Network timeout/rate limit | Retry with a bound; record the error | Usually not at first |
| Tool Call JSON parsing failure | Do not execute the tool; report a format error | Yes, as an error result |
| Unknown tool/unauthorized argument | Reject execution; leave an audit log | Yes, but never relax permissions |
| Tool cannot find data | Return a clear, minimal semantic error | Yes, so the model can revise or give up |
| `MAX_STEPS`/cost limit reached | Stop immediately | Do not retry |

</div>

Anthropic’s failed `tool_result` uses `"is_error": true`. With the OpenAI-compatible API, structured errors can go in the `role: tool` content, but the application must still limit retries.

Both complete versions are in [`05-error-handling`](../examples/stage-3/05-error-handling/README.en.md). The local version has `$0` in API cost; reserve `$0.10` for one cloud error-recovery round.

</details>

<a id="exercise-6-function-schema-design-fixing-a-bad-schema"></a>
### Exercise 6: Does a clear tool description help?

“Convert 32 degrees Celsius to Fahrenheit.” Would a tool called “process data” be the right one? Compare `starter_bad.py` and `starter_good.py`. Which description spells out the value, unit and allowed choices (`enum`)?

```powershell
python examples/stage-3/06-schema-design/test.py
python examples/stage-3/06-schema-design/test_anthropic.py
```

Why do both tests say `all pass`? They simulate two choices. One picks the wrong tool. The other converts the temperature to 89.6 °F. Both match the expected behavior. A live model may choose differently.

<details markdown="1">
<summary>Five ways to clarify a tool description, how to compare results and what to budget</summary>

1. Use a clear verb plus noun for a tool name, such as `get_weather`.
2. Say when to use the tool and when not to use it in the description.
3. Give every field a clear name, type, and example.
4. Use `enum`, ranges, and `additionalProperties: false` to constrain inputs explicitly when possible.
5. The schema owns only the interface; the program still validates permissions, business rules, and data safety.

Both complete versions are in [`06-schema-design`](../examples/stage-3/06-schema-design/README.en.md). For more rules and common mistakes, see the [schema design cheatsheet](../resources/schema-design-cheatsheet.en.md).

Try each version 5 times. Count how often `tool` is `convert_temperature`. The `bad` tool only returns text. Only `good` converts the value. Check its `observation` for 89.6 °F.

```text
Question: 32°C in °F?
bad: __ / 5 picked it
good: __ / 5 picked it
Which fields differ?
```

These counts describe only this exercise. Local API cost is `$0`. For five cloud comparisons, budget `$0.25`.

**Optional local comparison.** [LFM2.5 8B](https://ollama.com/library/lfm2.5/tags) downloads at about 5.2 GB as `lfm2.5:8b`. Memory needs vary. Reuse this chapter's successful call, bad argument, and denial cases. Check the [LFM 1.0 license](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B) first. The standard exercises keep their existing model. <small>Checked 2026-12-03 UTC.</small>

</details>

<a id="weather-mcp"></a>
### Exercise 7: Turn the weather tool into an MCP server

Only your own program can use the tool from Exercise 1. Rewrite it to follow the **Model Context Protocol (MCP)**, and other assistants can connect to it too.

This exercise does not call a model. It needs no API key and costs nothing.

<details markdown="1">
<summary>Expand the two files and the steps</summary>

**① Install the package.** Run this in the terminal where you activated `.venv`.

```powershell
python -m pip install "mcp>=2.4,<3"
```

**② Write the tool as a server.** Create a separate empty folder, `cd` into it in the terminal, and save this as `weather_server.py`.

```python
from mcp.server import MCPServer

server = MCPServer("weather")


@server.tool()
def get_weather(city: str) -> str:
    """Look up a city's temperature in Celsius."""
    if not city.strip():
        return "Please name a city first"
    return f"{city} 26°C (sample data)"


if __name__ == "__main__":
    server.run()
```

The function name, types, and description (the text in triple quotes) automatically become the tool description other people see. Write them clearly so an assistant knows when to use the tool.

**③ Pretend to be an assistant and connect to it.** In the same folder, save this as `try_server.py`, then run `python try_server.py`.

```python
import asyncio
import sys

from mcp import Client, StdioServerParameters

SERVER = StdioServerParameters(
    command=sys.executable, args=["weather_server.py"])


async def main():
    async with Client(SERVER) as client:
        for tool in (await client.list_tools()).tools:
            print("Tool:", tool.name)
        for city in ("Taipei", " "):
            result = await client.call_tool(
                "get_weather", {"city": city})
            print(result.content[0].text)


asyncio.run(main())
```

```text
Tool: get_weather
Taipei 26°C (sample data)
Please name a city first
```

Look at the third line. **With no city, the tool stops the request itself. It does not rely on the model to remember.**

**④ Connect it to a ready-made assistant.** The assistant starts it from another folder, so it needs full paths. Run this in the same terminal. It prints two lines: where Python is, and where the server is.

```powershell
python -c "import os, sys; print(sys.executable); print(os.path.abspath('weather_server.py'))"
```

Fill in the two lines. With Claude Code, it looks like this:

```bash
claude mcp add weather -- "path from line 1" "path from line 2"
```

For another assistant, change the first half using the [setup table in B3](05-claude-code-ecosystem.en.md#connect-recipes), and use the name `weather`.

If the table says to create a file, as it does for VS Code, split the two lines. Line 1 goes in `command`. Line 2 goes inside the brackets of `args`.

```json
{
  "mcpServers": {
    "weather": {
      "type": "stdio",
      "command": "path from line 1",
      "args": ["path from line 2"]
    }
  }
}
```

On Windows, write each path as `C:\\Users\\...`, with every backslash typed twice.

</details>

## 🎒 Recommended mini-project: a safe weather helper

Put `get_weather` and `convert_temperature` on the allowlist with read-only access. Check the arguments. Set a step limit (`max_iter` in the file) and a timeout.

Create three files.

- `agent.py`: start from a copy of `examples/stage-3/03-react-from-scratch/starter.py`. Swap in the two tools above. Change four places: the tool functions, `TOOLS_SPEC`, `TOOL_IMPL`, and `TOOL_FIELDS`.
- `eval_cases.json`: a fixed set of test questions (an **eval**, the same questions every time). Give each one a question and the result you expect, such as `{"question": "How warm is Taipei?", "expect": "26"}`.
- `test_agent.py`: check the cases one by one.

Each tool in that example takes a single text argument, so pass the temperature as text too, such as `"26"`. Start with mock data. Once the tests pass, try a local model. Your five cases:

1. The mock tool returns 26°C for Taipei. What temperature does the helper report?
2. Does it convert that to 78.8°F?
3. If you leave out the city, does it ask before looking up the weather?
4. If you ask it to send an email, does the program block the tool call?
5. Make the mock tool return a timeout error. Does the helper stop? ([Exercise 5](../examples/stage-3/05-error-handling/README.en.md) shows how.)

<a id="-reflection-reflexion--self-refine--concept--routing"></a>
### 🪞 Reflection (Reflexion / Self-Refine) — look at the result, then improve it

<details markdown="1">
<summary>Expand the relationship between Reflection, Reflexion, Self-Refine, and memory</summary>

- **Reflection** is the broad term: inspect the previous round and improve the next one.
- **Reflexion** often writes failures, feedback, and the next strategy into reusable text records.
- **Self-Refine** often improves one output through a “generate → critique → rewrite” cycle.
- These are sibling patterns to ReAct; they are not Tool Use and do not necessarily need persistent memory.

This chapter covers a single-session loop only. For carrying failed experiences across sessions, see [how to keep a lesson for next time](../resources/agent-memory.en.md); for fuller planning, verification, and long-running execution, go to [Advanced design](07.5-advanced-agentic-concepts.en.md).

</details>

## 🎯 Curated projects

The helper says, “I’ll check the temperature in Taipei.” Which line of code actually looks it up? Read the **Hugging Face** weather example below, then find the tool call in Exercise 1.

> These ratings are reading suggestions for this chapter, independent of GitHub stars. `⭐⭐⭐⭐⭐` marks the core material, `⭐⭐⭐⭐` is worth reading early, `⭐⭐⭐` is useful for reference and `⭐⭐` covers older approaches or special cases.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Selected projects and learning resources" data-stage-projects="true">
<table align="center">
  <thead>
    <tr>
      <th scope="col">Category</th>
      <th scope="col">Resource</th>
      <th scope="col">Rating</th>
      <th scope="col">Do first</th>
      <th scope="col">Status / license</th>
    </tr>
  </thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">Official core docs</th><td><a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works">Anthropic — How Tool Use Works</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Follow the app from receiving tool_use to returning tool_result.</td><td>Official docs</td></tr>
    <tr><td><a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls">Anthropic — Handle Tool Calls</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Look at call IDs, results, and <code>is_error</code>.</td><td>Official docs</td></tr>
    <tr><td><a href="https://docs.ollama.com/capabilities/tool-calling">Ollama — Tool Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Run the single-tool and agent-loop examples once.</td><td>Official docs</td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/guides/function-calling">OpenAI — Function Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Compare function schemas and strict mode.</td><td>Official docs</td></tr>
    <tr><td><a href="https://ai.google.dev/gemini-api/docs/function-calling">Google Gemini — Function Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Compare sequential/parallel calls when you need Gemini.</td><td>Official docs</td></tr>
    <tr><td><a href="https://arxiv.org/abs/2210.03629">ReAct paper</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Read the abstract and method diagram first.</td><td>Original paper; arXiv</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Official courses and examples</th><td><a href="https://github.com/anthropics/courses">Anthropic Courses — Tool Use</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Read the older Tool Use notebook; use the Cookbook in the next row when building.</td><td>Archived official course; upstream provides no SPDX</td></tr>
    <tr><td><a href="https://github.com/anthropics/claude-cookbooks/tree/main/tool_use">Anthropic Tool Use Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Move from one tool to parallel tools.</td><td>Maintained; MIT</td></tr>
    <tr><td><a href="https://github.com/anthropics/claude-quickstarts">Anthropic Quickstarts</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>After the exercises, see how a full app connects tools.</td><td>Maintained; MIT</td></tr>
    <tr><td><a href="https://github.com/microsoft/ai-agents-for-beginners">Microsoft AI Agents for Beginners</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Choose a chapter if you want another complete course.</td><td>Maintained; MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">From-scratch implementations</th><td><a href="https://github.com/pguso/ai-agents-from-scratch">ai-agents-from-scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Use Ollama to compare with Exercise 3’s loop.</td><td>Maintained; MIT</td></tr>
    <tr><td><a href="https://huggingface.co/learn/agents-course/en/unit1/tools">Hugging Face · Tools</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>What information does the weather tool need?</td><td>Free lesson with an illustrative tool.</td></tr>
    <tr><td><a href="https://adk.dev/get-started/python/">Google Agent Development Kit (ADK)</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐</span></td><td>Why does every city return 10:30 AM in this example?</td><td>Free to read. Running it requires model setup.</td></tr>
    <tr><td><a href="https://github.com/lsdefine/GenericAgent">GenericAgent</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Compare it later if you want to see a small framework.</td><td>Maintained; MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Framework / CodeAct comparisons</th><td><a href="https://github.com/huggingface/smolagents">Hugging Face Smolagents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Compare CodeAct after completing the JSON-tool loop.</td><td>Maintained; Apache-2.0</td></tr>
    <tr><td><a href="https://github.com/google/adk-python">ADK Python</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Compare the time example with the way ADK registers tools.</td><td>Apache-2.0. Start with the examples.</td></tr>
    <tr><td><a href="https://docs.langchain.com/oss/python/langchain/agents">LangChain · Agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Compare the tool loop with your own.</td><td>Official guide. Some examples require a model API key.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Chapter-style textbooks</th><td><a href="https://github.com/datawhalechina/hello-agents">hello-agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Use this route for complete chapters in Chinese or English.</td><td>Maintained; upstream metadata provides no SPDX</td></tr>
    <tr><td><a href="https://github.com/jjyaoao/HelloAgents">HelloAgents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Run the code alongside the textbook; check the matching branch first.</td><td>Maintained; upstream metadata provides no SPDX</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Structured Output tools</th><td><a href="https://github.com/567-labs/instructor">instructor</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Read it for typed models, validation, and retry.</td><td>Former <code>jxnl/instructor</code> redirects here; MIT</td></tr>
    <tr><td><a href="https://github.com/dottxt-ai/outlines">outlines</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Read it to study constrained decoding locally.</td><td>Maintained; Apache-2.0</td></tr>
  </tbody>
</table>
</div>

<small>Resources checked: 2026-12-16 UTC</small>

<a id="-self-check-before-stage-4"></a>
## ✅ Self-check before C2

- [ ] I can explain schema → call → execute → result → answer using Taipei. Who makes the request? Who gets the 26°C reading?
- [ ] I can distinguish Tool Call, Tool Result, and Structured Output.
- [ ] My program checks arguments, runs only tools on the allowlist and stops at the step limit (`MAX_STEPS`).
- [ ] I completed Exercises 1–3 and saw at least one successful lookup and one example of how the program handles an error.
- [ ] **Optional, Exercises 4 or 6** — I recorded the scores for each model or tool schema using the same questions and scoring rules.

Can you explain where 26°C came from and which request was blocked? Continue to [C2 — Look things up and remember preferences](06-memory-rag.en.md). A tool can look up the temperature, but opening hours are written in a notice. With hundreds of files, how do you find the right passage?
