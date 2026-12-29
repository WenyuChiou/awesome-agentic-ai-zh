<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 2: One researches, one writes, one reviews (CrewAI)

Pairs with [C3 — Workflow Graphs & Agent Frameworks](../../../stages/04-agent-frameworks.en.md) Exercise 2.
> 🎓 Open a terminal in the project folder `examples/stage-4/02-multi-agent-roles`. Install the packages with the commands below. First run the offline test. Then change exactly one thing and run the existing test again. You do not need to rename the file or rewrite the whole solution. To see how a model answers, start the local model. [How to use this curriculum](../../../docs/HOW_TO_USE.en.md)

> 📚 **Want to go deeper?** This folder shows only the main idea. For full chapters, continue with:
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) shows an AutoGen software team in **Section 6.2** and two assistants writing an e-book together with CAMEL in **Section 6.4**.
> - [CrewAI Examples repo](https://github.com/crewAIInc/crewAI-examples) (official examples, both in order and assigned by a manager; ⚠️ archived 2026-04, still useful as a reference)
> - More resources: [C3 curated projects](../../../stages/04-agent-frameworks.en.md#-curated-projects)


## Task

Have 3 agents write the opening of a blog post together. One researches the topic, another drafts the opening and the third reviews it.

```
Researcher → Writer → Critic
  (find facts)  (write)  (verify, PASS/ISSUES)
```

CrewAI gives the second agent the research so it can draft a two-sentence opening. **The third agent gets both the research and the draft** and can flag any claims the research doesn’t support.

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

**C3 costs** Running one exercise or all five locally costs **$0** in model API fees. You can time the three roles on your machine. Speed depends on the computer, model and prompt.

<a id="path-b-anthropic-compare-a-cloud-result"></a>
### Cloud version (Anthropic, for comparison)

The cloud version uses `anthropic/claude-haiku-4-5-20251001` by default. At [standard rates](https://platform.claude.com/docs/en/about-claude/pricing), a million input tokens cost US$1 and a million output tokens cost US$5. One call with 2,000 input tokens and 1,000 output tokens would cost `(2,000 × 1 + 1,000 × 5) ÷ 1,000,000 = US$0.007`.

Research, drafting and review can each use the model. Retries add to the cost. You could budget **US$0.10** for a first run. Actual costs depend on usage. To see how much the whole chapter cost, add up the cloud charges for all five exercises, including retries.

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

Official sources: [CrewAI docs](https://docs.crewai.com/) | [LiteLLM docs](https://docs.litellm.ai/) | [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>Packages and official links verified: 2026-08-28 UTC.</small>
</details>

## Validate the logic

```powershell
.\.venv\Scripts\python.exe test.py # roles, tasks, handoff, and stop condition
.\.venv\Scripts\python.exe test_anthropic.py # cloud version behavior
```

Offline tests use sample data to check the 3 roles, the order of the 3 tasks and the stopping conditions. To judge the writing, you’ll need to read the introduction yourself.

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

**Did the critic miss anything?** Both the local and cloud versions print only the final verdict by default. If it starts with `ISSUES`, you may see a list of problems without the draft.

To check for yourself, you can add these two lines just after `result = crew.kickoff()` in the `run()` function in `starter.py`. Keep the indentation shown. Both versions use this function.

```python
    for task in result.tasks_output:
        print(task.raw)
```

Run it again to see the research notes, draft and verdict in order. Another cloud run incurs a separate charge.

| What do you want to check? | What can you look at? |
|:---|:---|
| Did the researcher use `search`? | The three texts alone can’t tell you. You’ll need to log the tool calls separately. |
| Is the draft supported? | Compare each of its two sentences with the first assistant’s research notes. |
| Did the critic catch the gaps? | Did it flag the claims you couldn’t find in the notes? |
| How long does it take? | Time both runs using the same topic. |
| What does the model API cost? | The local model costs $0 in API fees. For the cloud version, include input and output usage for every call. |

If the first assistant misses a figure, the next two may miss it too. You can check what it found and what it passed on before you change a prompt, a tool or a stopping condition.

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
