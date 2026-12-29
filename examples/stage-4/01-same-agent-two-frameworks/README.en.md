<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 1: One task, two frameworks (LangGraph and CrewAI)

Pairs with [C3 — Workflow Graphs & Agent Frameworks](../../../stages/04-agent-frameworks.en.md) Exercise 1.
> 🎓 First run both offline tests. Then change exactly one thing and run the existing tests again. You do not need to rename the file or rewrite the whole solution. To compare the two summaries, start the local model. [How to use this curriculum](../../../docs/HOW_TO_USE.en.md)

> 📚 **Want to go deeper?** This folder shows only the main idea. For full chapters, continue with:
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) compares AutoGen, AgentScope, CAMEL and LangGraph through four small projects in **Chapter 6**.
> - [LangGraph Quickstart](https://docs.langchain.com/oss/python/langgraph/quickstart) + [CrewAI official docs](https://docs.crewai.com/)
> - More resources: [C3 curated projects](../../../stages/04-agent-frameworks.en.md#-curated-projects)


## Task

Build an assistant that **looks up information and summarizes it**.

- Both versions ask the same question, `summarize what you know about Taipei`.
- The assistant can call `search` to look up information in the sample knowledge base.
- The model summarizes what it found in 1–2 sentences.

Run both **LangGraph** and **CrewAI**. Find the `taipei` entry in each starter. Which details in the two summaries can you trace to that entry? Which would you need to check elsewhere?

<a id="how-to-run--two-paths--two-frameworks"></a>
## How to run — two versions + two frameworks

> ⚠️ **Each exercise needs its own Python 3.11 virtual environment (`.venv`).** Frameworks may need different package versions. Install only this exercise’s `requirements.txt`. Do not combine it with the files from other exercises.

<a id="local-comparison"></a>

<a id="path-a-default-free-local"></a>
### Local version (default, free)

Open a terminal in the project folder `examples/stage-4/01-same-agent-two-frameworks` and run both offline checks. Look for `all pass` twice before continuing.

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_crewai.py
```

To compare the two summaries, open the Ollama app. If you start Ollama with `ollama serve`, leave it running in a second terminal and return to the first one.

```powershell
ollama pull qwen2.5:3b

.\.venv\Scripts\python.exe starter.py # LangGraph + Ollama
.\.venv\Scripts\python.exe starter_crewai.py # CrewAI + Ollama comparison
```

**C3 costs** Running one exercise or all five locally costs **$0** in model API fees. The download takes time. Running the model uses memory and electricity.

<a id="path-b-anthropic-compare-a-cloud-result"></a>
### Cloud version (Anthropic, for comparison)

The cloud version uses `claude-haiku-4-5-20251001` by default. At [standard rates](https://platform.claude.com/docs/en/about-claude/pricing), a million input tokens cost US$1 and a million output tokens cost US$5. One call with 2,000 input tokens and 1,000 output tokens would cost `(2,000 × 1 + 1,000 × 5) ÷ 1,000,000 = US$0.007`.

The framework can call the model several times in one run. You could budget **US$0.05** for a first run. Actual costs depend on usage. To see how much the whole chapter cost, add up the cloud charges for all five exercises, including retries.

<small>Model and rates checked · 2026-12-29 UTC</small>

**PowerShell** At the prompt, paste your key and press Enter. Your input stays hidden.

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe starter_anthropic.py # LangGraph + Claude
```

<details markdown="1">
<summary>macOS/Linux commands and verification information</summary>

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
./.venv/bin/python test_crewai.py
ollama pull qwen2.5:3b
./.venv/bin/python starter.py
./.venv/bin/python starter_crewai.py
```

On a Mac, type `bash` and press Enter to start Bash. To try Claude instead, run the next two commands in Bash. At the prompt, paste your key and press Enter. Your input stays hidden.

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python starter_anthropic.py
```

Official sources: [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview) | [CrewAI docs](https://docs.crewai.com/) | [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>Packages and official links verified: 2026-08-28 UTC.</small>
</details>

<a id="validate-the-logic-mock-based"></a>
## Validate the logic without API credits

```powershell
.\.venv\Scripts\python.exe test.py # LangGraph behavior
.\.venv\Scripts\python.exe test_anthropic.py # cloud version behavior
.\.venv\Scripts\python.exe test_crewai.py # CrewAI behavior
```

## Side-by-side framework comparison

| What to compare | LangGraph | CrewAI |
|---|---|---|
| Main parts | `StateGraph`, nodes, edges | `Agent`, `Task`, `Crew` |
| What you think about first | "Which step does the data go to next?" | "Who is in charge of what?" |
| Who controls the loop | You draw every branch yourself | `Crew.kickoff()` handles it for you |
| Where to check a mistake in the summary | How `tool_node` in `starter.py` adds search results to `messages` | What the `Task` in `starter_crewai.py` tells the assistant to base its summary on |
| Good for | Flows with branches where you want to see every step | Saying first who plays which role and does which task |
| How hard it is to start | Medium to high | Low |

### LangGraph style (condensed)

```python
g = StateGraph(State)
g.add_node("agent", agent_node)
g.add_node("tools", tool_node)
g.add_conditional_edges("agent", should_continue, {"tools": "tools", END: END})
g.add_edge("tools", "agent")
```

"I draw the whole map myself: what to remember, which step follows which, and when to take which path (`should_continue`)."

### CrewAI style (condensed)

```python
researcher = Agent(role="Researcher", goal="...", tools=[search], llm=MODEL)
task = Task(description=query, expected_output="...", agent=researcher)
crew = Crew(agents=[researcher], tasks=[task])
crew.kickoff()
```

"I only say who is in charge, what to finish and which tools to use. The framework arranges the rest."

## What to observe

1. **The price of writing less code**: CrewAI wraps many steps for you, so the program is shorter. When something breaks, you have to dig through a few more layers
2. **Small-model behavior**: test both versions; role descriptions, tool schemas, and task length can all change the result
3. **How much you can see**: LangGraph shows how the state changes at every step; with CrewAI it is easy to see only the final result
4. **Which to try first**: start with LangGraph if you need to see every step; start with CrewAI if you want to settle who does what first. Then compare them on your own task

## Common pitfalls

- **Forgetting `bind_tools` in LangGraph**: write `llm.bind_tools([search])` so the model can see the tool. Without it, the model does not know that `search` exists
- **Leaving out the first part of the model name in CrewAI**: include the provider, such as `"ollama/qwen2.5:3b"`, not `"qwen2.5:3b"`. A wrong prefix may connect to another service, so print the setting and check it before you run
- **CrewAI does not return plain text**: `crew.kickoff()` returns a `CrewOutput` object. Convert it with `str(result)` before you save or compare the text

## Want smarter answers?

```powershell
$env:MODEL="claude-sonnet-5"; .\.venv\Scripts\python.exe starter_anthropic.py
$env:MODEL="qwen2.5:7b"; .\.venv\Scripts\python.exe starter.py
```

`MODEL` stays set in this terminal. To go back to the default, run `Remove-Item Env:MODEL`. On macOS or Linux, set it with `export MODEL="qwen2.5:7b"` and clear it with `unset MODEL`.

## Extensions

- **Show progress as it runs (streaming)**: LangGraph uses `graph.stream(...)`, so you see the state after each step; for CrewAI, create `Crew(..., stream=True)` and then call `crew.kickoff()`
- **Remember every step (checkpoint)**: add `InMemorySaver` to LangGraph and you can go back to an earlier step
- **Ask a person before continuing (human-in-the-loop)**: you will do this in Exercise 3
