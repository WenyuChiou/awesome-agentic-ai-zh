<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 2: One researches, one writes, one reviews (CrewAI)

Pairs with [C3 — Workflow Graphs & Agent Frameworks](../../../stages/04-agent-frameworks.en.md) Exercise 2.
> 🎓 Open a terminal in the project folder `examples/stage-4/02-multi-agent-roles`. Install the packages with the commands below. First run the offline test. Then change exactly one thing and run the existing test again. You do not need to rename the file or rewrite the whole solution. To see how a model answers, start the local model. [How to use this curriculum](../../../docs/HOW_TO_USE.en.md)

> 📚 **Want to go deeper?** This folder shows only the main idea. For full chapters, continue with:
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents) — a chapter-by-chapter course in Chinese and English. **For more examples of splitting work, read Section 6.2 (a software team built with AutoGen) and Section 6.4 (two agents writing an e-book together with CAMEL)**
> - [CrewAI Examples repo](https://github.com/crewAIInc/crewAI-examples) (official examples, both in order and assigned by a manager; ⚠️ archived 2026-04, still useful as a reference)
> - More resources: [C3 curated projects](../../../stages/04-agent-frameworks.en.md#-curated-projects)


## Task

Have 3 agents write the opening of a blog post together. One researches the topic, another drafts the opening and the third reviews it.

```
Researcher → Writer → Critic
  (find facts)  (write)  (verify, PASS/ISSUES)
```

This is a **role-based pipeline**: you write down each role, goal and task, and CrewAI passes the results along in order.

<a id="how-to-run--two-paths"></a>
## How to run — two versions

> ⚠️ **Give each exercise its own Python 3.11 `.venv`.** Do not mix the five C3 `requirements.txt` files.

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

Budget: the model API costs **$0**. How long it takes depends on your computer, the model and the prompt, so time it yourself.

<a id="path-b-anthropic-compare-a-cloud-result"></a>
### Cloud version (Anthropic, for comparison)

```powershell
$env:ANTHROPIC_API_KEY="sk-ant-..."
.\.venv\Scripts\python.exe starter_anthropic.py
```

Pinned default: `anthropic/claude-haiku-4-5-20251001`. One model request with 2,000 input + 1,000 output tokens costs `2,000 / 1,000,000 × $1 + 1,000 / 1,000,000 × $5 = $0.007`. Each of the three roles may call the model once and may retry, so first set your provider's spending limit to **$0.10**.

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

Official sources: [CrewAI docs](https://docs.crewai.com/) | [LiteLLM docs](https://docs.litellm.ai/) | [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>Packages, model IDs, prices, and official links verified: 2026-08-28 UTC.</small>
</details>

## Validate the logic

```powershell
.\.venv\Scripts\python.exe test.py # roles, tasks, handoff, and stop condition
.\.venv\Scripts\python.exe test_anthropic.py # cloud version behavior
```

The offline tests do not call a real model. They check that there are three roles and three tasks, that the tasks run in order, that results are passed on, and that the crew stops when it is done. To judge the writing, you need a real model.

<a id="core-crewai-multi-agent-concepts"></a>
## How CrewAI organizes the three agents

<a id="agent"></a>
### Roles (`Agent`)

```python
researcher = Agent(
    role="Researcher",
    goal="...",          # one sentence: what counts as done well
    backstory="...",     # background, also written into the prompt
    tools=[search],
    llm=MODEL,
)
```

**Key point**: `role` and `goal` both go into the prompt. Do not just write "Agent"; say what it is in charge of, such as "Researcher who finds factual data".

<a id="task-1"></a><a id="task_1"></a>
### Tasks (`Task`)

```python
research_task = Task(
    description="Search for X and report findings.",
    expected_output="A 1-2 sentence factual entry.",
    agent=researcher,
)
```

**Key point**: `expected_output` tells the model what counts as good enough. "A two-sentence intro in active voice" is clearer than "Some text". Try it on your own task to see whether it helps.

<a id="context-dependency"></a>
### Who sees whose results (`context`)

```python
write_task = Task(..., context=[research_task])   # the writer sees the research
critic_task = Task(..., context=[research_task, write_task])  # the critic sees both
```

**Key point**: `context` decides which earlier results this task can see. `critic_task` lists two, so the critic sees both the research and the draft.

<a id="sequential-vs-hierarchical-process"></a>
### In order, or assigned by a manager (`process`)

```python
Crew(..., process=Process.sequential)    # one finishes, then the next starts
Crew(..., process=Process.hierarchical)  # one manager hands out the work; needs manager_llm
```

This exercise uses `sequential` because the order is easy to follow. `hierarchical` adds a manager who decides along the way who takes the next task. Try it once you have evaluations and a stop condition.

<a id="observation-across-both-paths"></a>
## What to watch in each version

| What to check | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| Did the researcher use `search`? | Read the log and the output | Read the log and the output |
| Did the writer use the research? | Check with test questions | Check with the same test questions |
| Did the critic catch mistakes? | It may miss some | It may miss some |
| How long does it take? | Time it on your network | Time it on your computer |
| Model API cost | Depends on tokens and number of calls | $0 |

**The point**: more Agents means more handoffs. If one role drops information, the mistake can travel forward. Model size is not the only answer; evaluate role prompts, tool results, handoffs, and stop conditions.

## Common pitfalls

- **`expected_output` is too vague**: with only "Some output", the model cannot tell what counts as good. Change it to "A 2-sentence blog intro paragraph in active voice", then compare on the same questions
- **Too few tasks in `context`**: if you leave `context` out, a sequential crew passes on all earlier results. Once you write it, only the tasks you list are passed on. If `critic_task` lists only `write_task`, the critic cannot see the original research
- **A small model playing three roles**: it may be slow or skip a step. Read the log first; if needed, compare `qwen2.5:7b` or Claude
- **Be careful with `allow_delegation=True`**: it lets the roles ask each other for help, and they may pass work back and forth without end. Start with `False`

## Want smarter answers?

```powershell
$env:MODEL="anthropic/claude-sonnet-5"; .\.venv\Scripts\python.exe starter_anthropic.py
$env:MODEL="ollama/qwen2.5:7b"; .\.venv\Scripts\python.exe starter.py
```

`MODEL` stays set in this terminal. To go back to the default, run `Remove-Item Env:MODEL`. On macOS or Linux, set it with `export MODEL="ollama/qwen2.5:7b"` and clear it with `unset MODEL`.

## Extensions

- **Add a manager**: use `process=Process.hierarchical` with `manager_llm=...`, and the manager decides who does what
- **Add memory**: set `memory=True`, and the next run still remembers earlier ones. Saving and searching that memory use OpenAI's embedding service by default and need a key; to keep everything on your own computer, set your own `embedder`
- **Run many questions at once**: `crew.kickoff_for_each(...)` handles a list of inputs, and `crew.kickoff_async(...)` runs asynchronously. To see progress as it runs, add `stream=True` here too
- **Show progress as it runs (streaming)**: create `Crew(..., stream=True)`, then call `crew.kickoff()`
- **Ask a person before continuing (human-in-the-loop)**: Exercise 3 shows this with LangGraph; in CrewAI you can set `human_input=True` on a task
