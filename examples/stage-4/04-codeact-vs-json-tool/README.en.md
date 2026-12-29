<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 4: Let it write code, or only use tools? (Smolagents)

Pairs with [C3 — Workflow Graphs & Agent Frameworks](../../../stages/04-agent-frameworks.en.md) Exercise 4.
> 🎓 Open a terminal in the project folder `examples/stage-4/04-codeact-vs-json-tool`. Install the packages with the commands below. First run the offline test. Then change exactly one thing and run the existing test again. You do not need to rename the file or rewrite the whole solution. To see how a model answers, start the local model. [How to use this curriculum](../../../docs/HOW_TO_USE.en.md)

> 📚 **Want to go deeper?** This folder shows only the main idea. For full chapters, continue with:
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) shows how FunctionCallAgent calls tools with JSON in **Section 7.4.5**. You can compare that approach with CodeAct in the smolagents examples below.
> - [Smolagents official examples](https://github.com/huggingface/smolagents/tree/main/examples)
> - More resources: [C3 curated projects](../../../stages/04-agent-frameworks.en.md#-curated-projects)


<a id="two-agent-action-paradigms"></a>
## How the two approaches differ

| Approach | How the model asks for an action | Frameworks that work this way |
|---|---|---|
| **JSON tool** | Returns a piece of JSON: `{"name": "tool_x", "arguments": {...}}` | OpenAI function calling, LangGraph, CrewAI |
| **CodeAct** | Writes a piece of Python, and the framework runs it | Hugging Face Smolagents |

In [C1 Exercise 3](../../stage-3/03-react-from-scratch/README.en.md), the model used JSON to request two population figures and divide Taipei’s by New York’s. With **CodeAct**, it writes Python to solve the same problem. Before you run that code, consider which files on your computer it needs to read.

<a id="how-to-run--two-paths"></a>
## How to run — two versions

> ⚠️ **Each exercise needs its own Python 3.11 virtual environment (`.venv`).** Frameworks may need different package versions. Install only this exercise’s `requirements.txt`. Do not combine it with the files from other exercises.

The offline checks `test.py` and `test_anthropic.py` run without Docker. Before running either the local or cloud starter, start Docker, check that `docker version` succeeds and run `test_docker_smoke.py` to check the container.
>
> Run model-generated code only inside the container. Never run it directly on the host. The demo container may still have network access, so keep secrets and private data out of it.

<a id="path-a-default-free-local"></a>
### Local version (default, free)

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
ollama pull qwen2.5:3b
docker version
.\.venv\Scripts\python.exe test_docker_smoke.py
.\.venv\Scripts\python.exe starter.py
```

**C3 costs** Running one exercise or all five locally costs **$0** in model API fees. Docker also uses local resources. Smaller models may need several attempts, so the example sets `max_steps` to 4.

<a id="path-b-anthropic-compare-a-cloud-result"></a>
### Cloud version (Anthropic, for comparison)

The cloud version uses `anthropic/claude-haiku-4-5-20251001` by default. At [standard rates](https://platform.claude.com/docs/en/about-claude/pricing), a million input tokens cost US$1 and a million output tokens cost US$5. One call with 2,000 input tokens and 1,000 output tokens would cost `(2,000 × 1 + 1,000 × 5) ÷ 1,000,000 = US$0.007`.

CodeAct may take several steps. Each model call adds to the cost. You could budget **US$0.10** for a first run. Actual costs depend on usage. To see how much the whole chapter cost, add up the cloud charges for all five exercises, including retries.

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
docker version
./.venv/bin/python test.py
./.venv/bin/python test_docker_smoke.py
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

Price formula: `input_tokens / 1,000,000 × $1 + output_tokens / 1,000,000 × $5`.

Official sources: [Secure code execution](https://huggingface.co/docs/smolagents/tutorials/secure_code_execution) | [Python executors](https://huggingface.co/docs/smolagents/reference/python_executors) | [Docker port publishing](https://docs.docker.com/engine/network/port-publishing/) | [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>Packages and official links verified: 2026-08-28 UTC.</small>
</details>

## Validate the logic

```powershell
.\.venv\Scripts\python.exe test.py # allows only basic arithmetic and the listed tools, and checks the container limits
.\.venv\Scripts\python.exe test_anthropic.py # cloud setup, same safety limits
```

These two offline tests **do not** run code written by a model, and Docker does not need to be running. You run `test_docker_smoke.py` yourself: it really starts the container, checks that your computer can reach it, and checks that the control port is open only to your own computer (`127.0.0.1`). Make sure `docker version` works first. The container can still reach the internet; passing this test does not mean it is offline.

## How CodeAct works

The model does not return JSON. It returns **a piece of Python code**:

````
(you) Find Taipei population, divide by NYC, give ratio.

(the model answers)
```python
pop_taipei = lookup_fact(query="Taipei population")  # 2602000
pop_nyc = lookup_fact(query="New York population")   # 8336000
ratio = calculator(expression=f"{pop_taipei}/{pop_nyc}")  # 0.3121
print(ratio)
```

(Smolagents runs this code and hands the printed result back to the model)
````

This example runs the code in a Docker container and adds several limits. The control port is open only to your own computer (`127.0.0.1`); extra system permissions are removed and cannot be raised; memory, the number of processes and the number of steps all have a cap. But the container **may still reach external networks or other services on the host**, so use it only for practice, not in production. To run code you do not trust, you also need a firewall that blocks outgoing connections, or a remote sandbox built for isolation.

## CodeAct vs JSON tool

| What to compare | JSON tool | CodeAct |
|---|---|---|
| What the model returns | A piece of JSON | A piece of Python |
| How it keeps intermediate results | The program adds tool results to the conversation | The code stores them in variables (`pop_taipei = ...`) |
| Several calculation steps | The model reads tool results before deciding what to do next | The model can write several lines at once |
| Tokens per round | Fewer | More, because the code is longer |
| Can a small model do it? | Easier: the format is fixed | Harder: the Python has to run |
| Where to look when it breaks | Each tool call | The log of the code that ran |
| Safety | Allow only the listed tools and check the arguments | Treat it as untrusted code: isolate it and limit its permissions and resources |
| Good for | One clear step | Several steps that reuse earlier results |

**Hugging Face's reasoning**: code can combine several actions and reuse them, and it can keep the result of one step for the next.

<a id="what-to-watch-on-each-path"></a>
## What to watch in each version

| What to check | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| Does the Python run? | Same set of test questions | Same set of test questions |
| Does it reuse variables? | Read the log | Read the log |
| Is the ratio right? | Check the final number | Check the final number |
| How many steps? | At most 4 (`max_steps=4`) | At most 4 (`max_steps=4`) |
| Model API cost | Depends on tokens and steps | $0 |

**The point**: CodeAct runs code that the model wrote, a risk that JSON tools do not have. Do not assume that one model or approach wins; compare success rate, steps, cost, and safety boundaries on the same tasks.

## Common pitfalls

- **The docstring of a function is part of the prompt**: Smolagents shows the docstring of each `@tool` function to the model. If it is unclear, the model does not know when to use the tool
- **Thinking that Docker alone makes it safe**: this example only narrows what the code can do. Before production, also check what is inside the container, its permissions, what it can connect to, its resource limits and its logs
- **You reach `max_steps`.** Check whether the program is repeating a step. Raising the limit could cost more without solving the problem.
- **The code from the model has a syntax error**: Smolagents hands the error back so the model can fix it, but that uses extra steps. Check your test results before you switch models

## Want smarter answers?

```powershell
$env:MODEL="anthropic/claude-sonnet-5"; .\.venv\Scripts\python.exe starter_anthropic.py
$env:MODEL="qwen2.5:7b"; .\.venv\Scripts\python.exe starter.py
```

`MODEL` stays set in this terminal. To go back to the default, run `Remove-Item Env:MODEL`. On macOS or Linux, set it with `export MODEL="qwen2.5:7b"` and clear it with `unset MODEL`.

## Extensions

- **Add more tools**: put `@tool` above a function, and Smolagents reads its docstring as the description
- **Switch to `ToolCallingAgent`**: Smolagents can call tools with JSON too. Compare both on the same question
- **Use a model hosted by Hugging Face**: with `InferenceClientModel`, you do not need to run Ollama on your computer
- **Read [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)**: Anthropic suggests starting with the simplest solution and adding complexity only when you need it
