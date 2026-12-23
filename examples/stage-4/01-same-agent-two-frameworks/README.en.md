<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 1: One task, two frameworks (LangGraph and CrewAI)

Pairs with [C3 — Workflow Graphs & Agent Frameworks](../../../stages/04-agent-frameworks.en.md) Exercise 1.
> 🎓 First run both offline tests. Then change exactly one thing and run the existing tests again. You do not need to rename the file or rewrite the whole solution. To compare the two summaries, start the local model. [How to use this curriculum](../../../docs/HOW_TO_USE.en.md)

> 📚 **Want to go deeper?** This folder shows only the main idea. For full chapters, continue with:
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents) — a chapter-by-chapter course in Chinese. **This exercise maps to hello-agents' framework comparison / orchestration chapter**
> - [LangGraph Quickstart](https://docs.langchain.com/oss/python/langgraph/quickstart) + [CrewAI official docs](https://docs.crewai.com/)
> - Full references in [C3 curated projects](../../../stages/04-agent-frameworks.en.md#-curated-projects)


## Task

Build an assistant that **looks up information and summarizes it**.

- Enter a request such as “summarize Taipei.”
- The assistant calls `search` to look up information in the knowledge base.
- The model summarizes what it found in 1–2 sentences.

Try this in **LangGraph** and **CrewAI**. Compare how each framework organizes the steps.

<a id="how-to-run--two-paths--two-frameworks"></a>
## How to run — two versions + two frameworks

> ⚠️ **Give each exercise its own Python 3.11 `.venv`.** Do not install all five `requirements.txt` files together. They demonstrate different frameworks whose dependency ranges can conflict.

<a id="local-comparison"></a>

<a id="path-a-default-free-local"></a>
### Local version (default, free)

Run both offline checks from the exercise folder. Look for `all pass` twice before continuing.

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

Budget: the model API costs **$0**. Your computer, memory, electricity, and download time are not free.

<a id="path-b-anthropic-compare-a-cloud-result"></a>
### Cloud version (Anthropic, for comparison)

```powershell
$env:ANTHROPIC_API_KEY="sk-ant-..."
.\.venv\Scripts\python.exe starter_anthropic.py # LangGraph + Claude
```

Pinned default: `claude-haiku-4-5-20251001`. Haiku 4.5 costs **$1** per million input tokens and **$5** per million output tokens. A request with 2,000 input + 1,000 output tokens costs `2,000 / 1,000,000 × $1 + 1,000 / 1,000,000 × $5 = $0.007`. A framework may make more than one request, so set a provider spend limit of **$0.05** for this exercise. This is an estimate, not a billing promise.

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

Official sources: [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview) | [CrewAI docs](https://docs.crewai.com/) | [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>Packages, model IDs, prices, and official links verified: 2026-08-28 UTC.</small>
</details>

## Validate the logic (mock-based)

```powershell
.\.venv\Scripts\python.exe test.py # LangGraph behavior
.\.venv\Scripts\python.exe test_anthropic.py # cloud version behavior
.\.venv\Scripts\python.exe test_crewai.py # CrewAI behavior
```

## Side-by-side framework comparison

| Dimension | LangGraph | CrewAI |
|---|---|---|
| Core abstraction | `StateGraph` + node + edge | `Agent` + `Task` + `Crew` |
| Mental model | "How does state flow?" | "Who plays what role?" |
| Loop control | Explicit conditional edges | Hidden inside `Crew.kickoff()` |
| Debug path | Inspect graph state and checkpoints | Inspect task output and verbose logs |
| Useful when | You need explicit state and branches | You want to express role/task collaboration quickly |
| Learning curve | Medium-high | Low |

### LangGraph style (condensed)

```python
g = StateGraph(State)
g.add_node("agent", agent_node)
g.add_node("tools", tool_node)
g.add_conditional_edges("agent", should_continue, {"tools": "tools", END: END})
g.add_edge("tools", "agent")
```

"I tell the system explicitly: state shape, nodes, edges, branching via `should_continue`."

### CrewAI style (condensed)

```python
researcher = Agent(role="Researcher", goal="...", tools=[search], llm=MODEL)
task = Task(description=query, expected_output="...", agent=researcher)
crew = Crew(agents=[researcher], tasks=[task])
crew.kickoff()
```

"I describe: who plays this role, what task, what tools. Framework decides how to run."

## What to observe

1. **Abstraction cost**: CrewAI hides more, writes less code; but stack depth grows when debugging
2. **Small-model behavior**: test both versions; role descriptions, tool schemas, and task length can all change the result
3. **Controllability**: LangGraph exposes state transitions; CrewAI is "result-oriented"
4. **When to pick**: try LangGraph when you need to inspect each state transition; try CrewAI when roles are the clearest first description, then measure on your own task

## Common pitfalls

- **LangGraph `bind_tools`**: must `llm.bind_tools([search])` to expose tool schema. Without it the model doesn't know the tool exists
- **CrewAI model spec**: use LiteLLM format (`"ollama/qwen2.5:3b"`, not `"qwen2.5:3b"`). A wrong provider prefix can select a different backend, so print and verify the setting before a run
- **CrewAI return type**: `crew.kickoff()` returns a `CrewOutput` object; `str(result)` to get text. Bare `print(result)` may show repr

## Want smarter answers?

```powershell
$env:MODEL="claude-sonnet-5"; .\.venv\Scripts\python.exe starter_anthropic.py
$env:MODEL="qwen2.5:7b"; .\.venv\Scripts\python.exe starter.py
```

`MODEL` stays set in this terminal. To go back to the default, run `Remove-Item Env:MODEL` (`unset MODEL` on macOS or Linux).

## Extensions

- **Streaming**: use LangGraph `graph.stream(...)`; for CrewAI, construct `Crew(..., stream=True)` and then call `crew.kickoff()`
- **Checkpointing**: LangGraph + `MemorySaver` for time-travel debug
- **Human-in-the-loop**: see Exercise 3
