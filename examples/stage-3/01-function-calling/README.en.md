<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 1: Let the model check the weather with a tool

Corresponds to Exercise 1 in [C1 — Tool Use & Your First Agent Loop](../../../stages/03-tool-use-and-hello-agent.en.md).

This exercise does one thing: the model says “call `get_weather`,” your Python program validates the arguments, executes the tool, and returns the result to the model. After running it, you will see:

`Question → Tool Call → Program validates and executes → Tool Result → Final answer`

**Tool Call** is a tool request from the model. **Tool Result** is the result returned by your program after execution. A model request does not mean it has permission to execute code directly.

## First action

Open a terminal in the project folder that contains `stages` and `examples`. In a new window, first [activate `.venv`](../../../resources/setup-guide.en.md#stage-3). Paste these three lines to run a test with sample weather data.

```powershell
cd examples/stage-3/01-function-calling
python -m pip install -r requirements.txt
python test.py
```

When you see `all pass`, the test has passed. Choose the local or cloud version below and keep using this terminal.

<a id="path-a-ollama-local-api-cost-0"></a>
## Local version: Ollama (API cost `$0`)

Open Ollama. If it is already running, skip to the commands below.

To start Ollama manually, **open a second terminal** and run `ollama serve`. Leave that window open. Back in the terminal where you ran the test, download the model and run the example.

```powershell
ollama pull qwen2.5:3b
python starter.py
```

The weather tool always returns 26°C so you can check the result. When you see `C1 Exercise 1 Ollama check passed`, the model has asked your program to call the weather tool.

The local version uses the OpenAI Python SDK connected to `http://localhost:11434/v1`; data is not sent to the OpenAI cloud.

<a id="path-b-anthropic-requires-an-api-key"></a>
## Cloud version: Anthropic (requires an API key)

Use the terminal where you ran the test. If you jumped straight here, complete “First action” above.

The program uses a specific model version, `claude-haiku-4-5-20251001`, by default. The cloud version uses the same simulated weather tool. It always returns 26°C.

**Budget** You can set aside US$0.05 per run. [Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) costs US$1 per million input tokens and US$5 per million output tokens at [standard rates](https://platform.claude.com/docs/en/about-claude/pricing).

At those rates, the estimated cost per request in US dollars is `(input tokens × 1 + output tokens × 5) ÷ 1,000,000`. Tool descriptions and system instructions count as input.

A successful run makes 2 model requests. The first asks the model to choose a tool and provide the city. The second gives it the temperature so it can write the answer. For the cost of one run, add the two charges. An example would be `US$0.001 + US$0.002 = US$0.003`.

C1 exercises 1–6 cost US$0 in API fees if you use only local models. Exercise 7 connects an MCP tool without calling a model. To estimate the chapter total, add the cloud charges for each exercise, including retries. If you switch models, use the new rates.

<small>Model ID and standard rates checked · 2026-12-29 UTC</small>

**PowerShell** At the prompt, paste your key and press Enter. Your input stays hidden.

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
python starter_anthropic.py
```

<details markdown="1">
<summary>macOS/Linux commands</summary>

**Bash** On a Mac, type `bash` and press Enter to start Bash. At the prompt, paste your key and press Enter. Your input stays hidden.

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
python starter_anthropic.py
```

</details>

## Free self-check

These tests use fake model responses: they do not connect to Ollama or call the Anthropic API.

```powershell
python test.py
python test_anthropic.py
```

You should see `all pass` twice. The tests also deliberately send bad JSON, extra fields, and an unknown tool to confirm the program blocks them first.

## What you are protecting

- **Allowlist**: only `get_weather` can execute; a model-generated different tool name is rejected.
- **Argument validation.** Both versions require a nonempty `city` and reject extra fields. The local version also requires `unit` to be `celsius`. The cloud version accepts only `city`.
- **Result matching**: every result carries the original `tool_call_id` or `tool_use_id`.
- **Error marker**: the cloud version adds `is_error: true` on failure so the model knows it is not a normal result.

## Completion conditions

- [ ] The local or cloud version succeeds at least once.
- [ ] Both offline tests show `all pass`.
- [ ] I can explain in my own words: “The model only makes a request; the program actually executes it.”
- [ ] I can point to where the program validates the tool name and arguments.

## Official references

- [OpenAI Function Calling](https://developers.openai.com/api/docs/guides/function-calling)
- [Anthropic: How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
- [Anthropic: Handle tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)
- [Ollama OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility)

Docs and SDKs checked on `2026-08-27`.

> 📚 **Want the chapter-length version?** This folder teaches only the smallest first loop. Continue with:
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) shows tool calls in **Section 7.5**. You can compare the examples with the weather tool to see how the program sends the result back to the assistant.
> - [Anthropic Tool Use Cookbook](https://github.com/anthropics/claude-cookbooks/tree/main/tool_use): official notebooks that grow from one tool to multiple tools.
> - [C1 curated projects](../../../stages/03-tool-use-and-hello-agent.en.md#-curated-projects): return to the learning map and choose the next resource.
