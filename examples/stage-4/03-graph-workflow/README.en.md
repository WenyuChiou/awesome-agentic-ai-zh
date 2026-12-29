<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

<a id="exercise-3-pause-the-draft-until-you-approve-it-langgraph"></a>
# Exercise 3: Simulate approving or rejecting a draft (LangGraph)

Pairs with [C3 — Workflow Graphs & Agent Frameworks](../../../stages/04-agent-frameworks.en.md) Exercise 3.
> 🎓 Open a terminal in the project folder `examples/stage-4/03-graph-workflow`. Install the packages with the commands below. First run the offline test. Then change exactly one thing and run the existing test again. You do not need to rename the file or rewrite the whole solution. To see how a model answers, start the local model. [How to use this curriculum](../../../docs/HOW_TO_USE.en.md)

> 📚 **Want to go deeper?** This folder shows only the main idea. For full chapters, continue with:
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) also uses LangGraph in **Section 6.5**. You can compare the examples to see where the workflow branches.
> - [LangGraph interrupts (human-in-the-loop)](https://docs.langchain.com/oss/python/langgraph/interrupts) + [LangGraph time-travel docs](https://docs.langchain.com/oss/python/langgraph/use-time-travel)
> - More resources: [C3 curated projects](../../../stages/04-agent-frameworks.en.md#-curated-projects)


## Task

**This exercise simulates a review. It never posts the draft online.** The local starter runs one approval and one rejection. The cloud starter runs only the approval. Both supply the decisions automatically.

`classify → [search?] → respond → [HITL] → final`

- **`classify_node`** reads the question and decides whether to look up information (`needs_search`).
- A **conditional branch** runs `search` first if `needs_search=True`. Otherwise it goes straight to `respond` to draft an answer.
- At the **human-in-the-loop (HITL) checkpoint**, `review_node` calls `interrupt()` to pause the workflow. The starter resumes it with the preset decision.
- **`final_node`** puts `PUBLISHED` (`approved=True`) or `REJECTED` (`approved=False`) in front of the draft.

This exercise uses **graph state**, a **checkpoint**, `interrupt()`, and `Command(resume=...)`. You can see where the graph pauses and how it resumes from the same `thread_id`.

<a id="how-to-run--two-paths"></a>
## How to run — two versions

> ⚠️ **Each exercise needs its own Python 3.11 virtual environment (`.venv`).** Frameworks may need different package versions. Install only this exercise’s `requirements.txt`. Do not combine it with the files from other exercises.

<a id="path-a-ollama-local"></a>
### Local version (Ollama)

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
ollama pull qwen2.5:3b
.\.venv\Scripts\python.exe starter.py
```

**C3 costs** Running one exercise or all five locally costs **$0** in model API fees. Only the drafting step in `starter.py` needs Ollama. The other steps run fixed Python code.

<a id="path-b-anthropic-compare-a-cloud-result"></a>
### Cloud version (Anthropic, for comparison)

The cloud version uses `claude-haiku-4-5-20251001` by default. At [standard rates](https://platform.claude.com/docs/en/about-claude/pricing), a million input tokens cost US$1 and a million output tokens cost US$5. One call with 2,000 input tokens and 1,000 output tokens would cost `(2,000 × 1 + 1,000 × 5) ÷ 1,000,000 = US$0.007`.

The draft is short, but the model may need more than one try. Retries also count toward the bill. You could budget **US$0.05** for a first run. Actual costs depend on usage. To see how much the whole chapter cost, add up the cloud charges for all five exercises, including retries.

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

Official sources: [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) | [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>Packages and official links verified: 2026-08-28 UTC.</small>
</details>

## Validate the logic without spending money

```powershell
.\.venv\Scripts\python.exe test.py # really goes through the branch, the pause and the resume
.\.venv\Scripts\python.exe test_anthropic.py # cloud setup, same graph
```

## LangGraph structure (condensed)

```python
g = StateGraph(State)
g.add_node("classify", classify_node)
g.add_node("search", search_node)
g.add_node("respond", respond_node)
g.add_node("review", review_node)
g.add_node("final", final_node)

g.add_edge(START, "classify")
g.add_conditional_edges("classify", should_search, {"search": "search", "respond": "respond"})
g.add_edge("search", "respond")
g.add_edge("respond", "review")
g.add_edge("review", "final")
g.add_edge("final", END)

graph = g.compile(checkpointer=InMemorySaver())
```

## How HITL works

```python
# Phase 1: review_node calls interrupt(); the graph checkpoints and pauses
config = {"configurable": {"thread_id": "demo"}}
state_before = graph.invoke({"query": ...}, config=config)
# state_before["__interrupt__"] carries the draft and the question

# Phase 2: after the person answers, continue with the same thread_id
state_after = graph.invoke(Command(resume=True), config=config)
```

**Key point**: `interrupt()` means "stop here for now". `Command(resume=True/False)` means "carry on with the person's answer". In a real product, the answer can come from a button on a web page or from a Slack message.

<a id="why-this-pattern-matters"></a>
## Why stop and ask a person

| What the agent wants to do | Without asking | Asking first (HITL) |
|---|---|---|
| Send an email | Sends it right away | Shows you the draft and sends it only if you agree |
| Change production settings | Changes them right away | Lists what will change and waits for approval |
| Issue a refund | Refunds automatically | Waits for review above a set amount |

**When an action changes something outside your program (a side effect)**, first think about what happens if it goes wrong. Sending email, issuing refunds and changing production settings usually need approval, a permission check and a record. Reading low-risk data does not need a question every time.

<a id="what-to-watch-on-each-path"></a>
## What to watch in each version

Both versions use the same graph. **Compare the approved drafts about Taipei’s population** to see how the two models handle the same question in `respond`.

The node does one thing: it stops, then saves the answer in the state.

```python
from langgraph.types import interrupt

def review_node(state):
    approved = interrupt({"draft": state["draft"], "question": "Approve?"})
    return {"approved": approved}
```

The program that calls the graph gets the person's answer and continues with the same `thread_id`:

```python
from langgraph.types import Command

human_answer = True
result = graph.invoke(Command(resume=human_answer), config=config)
```

## Common pitfalls

- **No `checkpointer`**: the graph has nowhere to save its progress, so it cannot continue after it stops
- **Different `thread_id`**: the first `invoke` and `Command(resume=...)` must use the same config, or the graph cannot find where it stopped
- **Sending email or charging money before `interrupt()`**: when the graph continues, this node runs again from the start, so the email may go out twice. Put such actions after approval, and add an ID that prevents repeats (an idempotency key)
- **The branch function returns the wrong name**: what `should_search` returns must match one of the names in the third argument of `add_conditional_edges` (`search` or `respond`), or the graph cannot find the next step

## Want smarter answers?

Try another model and compare. You can also save progress in a database instead of in memory, so it is still there after you close the program. Read the official persistence docs before you pick a database, then test whether the graph can continue after an interruption.

## Extensions

- **Retry when a lookup fails**: write `g.add_node("search", search_node, retry_policy=RetryPolicy(max_attempts=3))` and import `RetryPolicy` from `langgraph.types`
- **Ask more than once**: call `interrupt()` in different review nodes, and say clearly each time what the person is approving
- **Go back to an earlier step (time travel)**: `graph.get_state_history(config)` lists every checkpoint, and you can start again from any of them
- **Show progress as it runs (streaming)**: use `for state in graph.stream(...)` to see the state after each step
