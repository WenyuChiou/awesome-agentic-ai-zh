# C3 — Stargazing on Saturday or Sunday? Teach your assistant to plan first

> [繁體中文](./04-agent-frameworks.md) | [简体中文](./04-agent-frameworks.zh-Hans.md) | **English**

<a id="stage-4--workflow-graphs--agent-frameworks"></a>

> [← C2 Look things up and remember preferences](06-memory-rag.en.md) · **Track C · Build your own agent** · [Next: shared by B and C](harness-and-loop.en.md)

<a id="c3--arrange-the-workflow-workflow-graphs--agent-frameworks"></a>
<!-- freshness: canonical=stages/04-agent-frameworks.md; verified_on=2026-12-16; scope=frameworks,releases,maintenance,licenses,security; max_age_days=90 -->

The last question in C2 needed both the notice and the weather. When there is more to do, an assistant that decides as it goes easily skips a step.

So this time it **lists the steps first, and your program follows them one by one**. At the end it writes a message to a friend, then stops and asks before sending.

```text
You asked: I want to go stargazing at
  Starlight Hall. Saturday or Sunday?
Plan 1  Look up: When is stargazing
  available at Starlight Hall?
Plan 2  Check weather: Saturday
Plan 3  Check weather: Sunday
Done 1  Starlight Hall visitor notice
  | Rooftop stargazing
Done 2  Saturday: rain is likely,
  80% chance
Done 3  Sunday: rain is unlikely,
  10% chance
Draft: Let's go stargazing at
  Starlight Hall on Sunday...
Stopped here, waiting for you
To send it, run python starter.py y.
  If not, use n
```

Write it by hand first, then switch to LangGraph to see what it saves you. You can [start right away](#stage4-practice).

<a id="-start-with-this-choice-map"></a>

## 📌 Learning goals

- Ask the model for a list of steps, and let your program do them one by one.
- Read the plan and spot a missing or extra step.
- Use LangGraph to keep the order and save progress, so you can close the window and carry on later.
- Stop and wait for your approval before anything that cannot be undone, such as sending a message.

## 🚪 Entry requirements

Finish exercises 1 and 2 in [C2](06-memory-rag.en.md) and keep your `my_search.py`. Exercise 2 uses it.

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

**Time**: about 2 to 3 hours for exercises 1–3. Pick optional ones only if they interest you.

The **local version** uses Ollama, so **the API cost is `$0`**. It uses the same models as C2, with nothing new to download.

The **cloud version** uses Claude Haiku 5.5 and is optional. It costs `$0.10 / $0.50` per million input and output tokens. Set aside `$0.01` for one run. Finding the notices still uses Ollama on your computer.

In “Want more practice?”, the cloud versions use Haiku 4.5 at `$1 / $5` per million tokens. Each exercise states its own budget limit.

<small>[Standard rates](https://platform.claude.com/docs/en/about-claude/pricing) checked · 2026-12-22 UTC</small>

</details>

<a id="-eight-core-terms-first"></a>
## 🧩 Seven core terms first

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>When</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">In this chapter</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Set the order</th><td nowrap><strong>Plan-and-Solve</strong></td><td>List the steps first, then follow them.</td><td>Three steps: one notice, Saturday, Sunday.</td></tr>
<tr><td nowrap><strong>Workflow</strong></td><td>A series of steps whose order your program decides.</td><td>Plan, look things up, write a draft, wait for you.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" nowrap>Hand it over</th><td nowrap><strong>Framework</strong></td><td>Code someone else wrote that you can build on.</td><td>LangGraph keeps the order and saves progress.</td></tr>
<tr><td nowrap><strong>Graph</strong></td><td>Each box does one thing and is called a <strong>node</strong>. Each arrow is an <strong>edge</strong>.</td><td>Four nodes. The one that looks things up repeats.</td></tr>
<tr><td nowrap><strong>State</strong></td><td>What has been done and what you have so far.</td><td>The plan, the findings and the draft.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Stop and wait</th><td nowrap><strong>Checkpoint</strong></td><td>The current state, saved to a file.</td><td>Close the window and answer tomorrow.</td></tr>
<tr><td nowrap><strong>Human-in-the-loop (HITL)</strong></td><td>A person approves an important step first.</td><td>It sends only after you answer <code>y</code>.</td></tr>
</tbody>
</table>
</div>

![From left to right: the model lists steps, the program does one step, the model writes a draft, then it stops for you. While steps remain, it repeats. It sends only if you say y. If you say n, it does not.](../resources/diagrams/trip-plan-flow.en.png)

<a id="-first-separate-loop-framework-and-graph"></a>
<details markdown="1">
<summary>The C1 assistant also picks its next step. What is different?</summary>

<table align="center">
<thead><tr><th scope="col">Way of working</th><th scope="col">Who decides the next step</th><th scope="col">Good for</th></tr></thead>
<tbody>
<tr><th scope="row">ReAct, as in C1</th><td>The model. It reads a result, then thinks again</td><td>You cannot know how many lookups it takes</td></tr>
<tr><th scope="row">Plan-and-Solve, as in C3</th><td>The model lists the steps, the program follows</td><td>Many steps, and you do not want to miss one</td></tr>
<tr><th scope="row">A fixed workflow</th><td>The program, every time</td><td>The steps never change</td></tr>
</tbody>
</table>

You can mix all three. Fixed steps are easier to check and cost less.

</details>

## 📚 Required reading

Read the first one now. Keep the other two open while you work.

1. <a href="https://www.anthropic.com/engineering/building-effective-agents">Building Effective Agents</a> ⭐⭐⭐⭐⭐ — When a fixed workflow is enough, and when to let an agent decide.
2. <a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter4/Chapter4-Building-Classic-Agent-Paradigms.md">Hello-Agents, chapter 4</a> ⭐⭐⭐⭐⭐ — Start with section 4.3. Exercise 2 is exactly this.
3. <a href="https://docs.langchain.com/oss/python/langgraph/workflows-agents">LangGraph Workflows and Agents</a> ⭐⭐⭐⭐⭐ — How a workflow becomes a graph. Used in exercise 3.

## 🛠 Hands-on exercises

<a id="stage4-practice"></a>
The files are in `examples/trip/en/C3`. Open a terminal with [your `.venv` turned on](../resources/setup-guide.en.md#stage-3), go to the folder that contains `examples`, and run these two lines.

```powershell
cd examples/trip/en/C3
python -m pip install -r requirements.txt
```

### Exercise 1: Run it once and watch it follow the plan

**① Try it without a model.** The plan and the draft are written in advance. At the end, type `y` or `n`. It says “saved”, but the demo keeps no file.

```powershell
python demo.py
python demo.py 2
```

The second time, the model adds a step called “Book tickets”. The program only knows “Look up” and “Check weather”, so it still does the same three steps.

**② Use a real model.** Open Ollama, then run this line.

```powershell
python starter.py
```

It lists three steps, does them one by one and writes a draft. Then **the program ends**. Nothing has been sent yet.

**③ Answer it.** You can close the window first and come back later.

```powershell
python starter.py y
```

When you see “Sent”, open `outbox.txt` and find the message. Nothing goes to a real person here.

Run the same line again. It says no draft is waiting, and nothing is sent twice.

<a id="stage4-plan"></a>
### Exercise 2: Write your own from an empty file

First copy your C2 program and the notices.

```powershell
cp ../C2/my_search.py .
cp -r ../C2/notices .
```

If you did not keep it, use `cp ../C2/search.py my_search.py` for the first line.

Add `my_plan.py`, and run `python my_plan.py` after each step.

You do not need `my_agent.py` this time, and saving preferences can wait too. The steps are listed up front, so the model does not have to pick tools along the way. Keep both: use `my_agent.py` to ask whatever comes to mind, and this one when the steps are fixed and something gets sent at the end.

**① Ask the model for steps only.**

```python
from openai import OpenAI

QUESTION = "I want to go stargazing at Starlight Hall. Saturday or Sunday?"
PLANNER = """You write the plan. Do not answer yet. One step per line, and only these two kinds of step:
Look up: a short question about one hall
Check weather: Saturday or Sunday

For example, the plan for "Is Saturday or Sunday better for photos at Moonriver Hall?" is:
Look up: When can I take photos at Moonriver Hall?
Check weather: Saturday
Check weather: Sunday"""

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


def ask(rules, text):
    reply = client.chat.completions.create(
        model="qwen2.5:3b",
        temperature=0,
        messages=[{"role": "system", "content": rules}, {"role": "user", "content": text}],
    )
    return reply.choices[0].message.content


def make_plan(question):
    lines = [line.strip() for line in ask(PLANNER, question).splitlines()]
    return [line for line in lines if line.startswith(("Look up: ", "Check weather: "))][:5]


print(make_plan(QUESTION))
```

It prints three steps: one notice, Saturday, Sunday.

- **`PLANNER`**　Says there are only two kinds of step, then gives an example. Without an example, a small model often invents its own steps.
- **`startswith`**　Drops any line it does not know. The model may list anything, but the program does not have to do it.
- **`[:5]`**　Keeps 5 steps at most, so it cannot go on forever.

**② Do the steps one by one.** Delete the last `print` line and add this.

```python
from my_search import search

RAIN = {"Saturday": 80, "Sunday": 10}  # made-up chance of rain


def do(step):
    kind, what = step.split(": ", 1)
    if kind == "Look up":
        return search(what, top=1)[0]
    if what not in RAIN:
        return f"{what}: no weather for this day"
    return f"{what}: rain is {'likely' if RAIN[what] >= 50 else 'unlikely'}, {RAIN[what]}% chance"


if __name__ == "__main__":
    notes = []
    for step in make_plan(QUESTION):
        print("Plan:", step)
        notes.append(do(step))
        print("Found:", notes[-1])
```

All three steps are done, with none missing. **The model does not decide here.** The program simply follows the plan. Looking up a notice still uses Ollama.

Why write “rain is likely”? With bare numbers, a small model sometimes reads them the wrong way round. Plain words are harder to misread.

**③ When everything is found, ask for a draft.** Paste this above `if __name__`.

```python
WRITER = "Write a message inviting a friend, three sentences at most. Pick the better day from what was found. Say which day, where, and why that day. Only write what is in the findings."


def write(notes):
    return ask(WRITER, f"Question: {QUESTION}\n\nWhat was found:\n" + "\n".join(notes)).strip()


def send(draft):
    with open("outbox.txt", "a", encoding="utf-8") as file:
        file.write(draft + "\n---\n")
```

**④ Ask you, then send.** Add these at the very end. Keep the spaces: `draft` is level with `for`.

```python
    draft = write(notes)
    print("Draft:", draft)
    if input("Send it? (y/n) ").strip().lower() == "y":
        send(draft)
        print("Sent, saved in outbox.txt")
    else:
        print("OK, not sent")
```

Delete the `outbox.txt` left from exercise 1. Run it twice, answer `n` once and `y` once, then open the file. There is only one message.

Your program runs `send`. The model cannot send anything by itself. **For things you cannot undo, let the program decide.** Asking the model nicely in the rules is not enough.

Stuck? Compare with `plan.py`. It has a few extra parameters so the tests can swap the model, and does the same work.

<a id="stage4-graph"></a>
<a id="-what-is-a-multi-agent-framework"></a>
<a id="-what-is-an-agent-framework"></a>
### Exercise 3: Switch to LangGraph and answer tomorrow

Exercise 2 has a problem. If you close the window while it waits for your answer, everything it found and wrote is gone.

You could save progress yourself, but every new workflow means writing it again. A **framework** has done this already. Here you use LangGraph, which is free.

Add `my_graph.py`.

**① Connect the steps first.** They reuse what you wrote in exercise 2.

```python
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from my_plan import QUESTION, do, make_plan, send, write


class State(TypedDict):
    plan: list
    notes: list
    draft: str


def plan_node(state):
    steps = make_plan(QUESTION)
    print("Plan:", steps)
    return {"plan": steps, "notes": []}


def work_node(state):
    step = state["plan"][len(state["notes"])]
    print("Doing this step:", step)
    return {"notes": state["notes"] + [do(step)]}


def write_node(state):
    draft = write(state["notes"])
    print("Draft:", draft)
    return {"draft": draft}


def where_next(state):
    return "work" if len(state["notes"]) < len(state["plan"]) else "write"


graph = StateGraph(State)
graph.add_node("plan", plan_node)
graph.add_node("work", work_node)
graph.add_node("write", write_node)
graph.add_edge(START, "plan")
graph.add_conditional_edges("plan", where_next, ["work", "write"])
graph.add_conditional_edges("work", where_next, ["work", "write"])

graph.add_edge("write", END)
app = graph.compile()
app.invoke({"notes": []})
```

- **`State`**　Names the three things to remember.
- **Each `_node`**　Reads the state, does one thing, and returns what changed.
- **`add_edge`**　After this node, always go to that one.
- **`add_conditional_edges`**　Asks `where_next` first. If steps remain, it does another. If not, it writes the draft.
- **`compile()` and `invoke(…)`**　Turn the graph into something you can run, then run it from the start. Nothing has been found yet, so `notes` is empty.

Run `python my_graph.py`. You see the plan, each step and the draft. It does not ask you anything yet.

**② Save progress, and make it stop and ask.** Delete the last three lines, starting at `graph.add_edge("write", END)`, and put this in their place.

```python
import sqlite3
import sys

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.types import Command, interrupt


def approve_node(state):
    if interrupt("Send it?").lower() == "y":
        send(state["draft"])
        print("Sent, saved in outbox.txt")
    else:
        print("OK, not sent")


graph.add_node("approve", approve_node)
graph.add_edge("write", "approve")
graph.add_edge("approve", END)

saver = SqliteSaver(sqlite3.connect("my_progress.db", check_same_thread=False))
app = graph.compile(checkpointer=saver)
trip = {"configurable": {"thread_id": "stars"}}

if len(sys.argv) > 1:
    if app.get_state(trip).next == ("approve",):
        app.invoke(Command(resume=sys.argv[1]), trip)
    else:
        print("No draft is waiting. Run python my_graph.py first")
else:
    app.invoke({"notes": []}, trip)
    print("Stopped here, waiting for you")
```

- **`interrupt`**　Stops here and waits for you. This is human-in-the-loop. Your `y` or `n` is the value it gets later.
- **`SqliteSaver`**　Saves the state to `my_progress.db` after every node. Each saved copy is a checkpoint.
- **`thread_id`**　Gives this trip a name, so it can find the same progress next time.
- **`sys.argv`**　What you type after the file name, such as the `y` in `python my_graph.py y`.
- **`Command(resume=…)`**　Hands your answer to the node that stopped.
- **`get_state(trip).next`**　Shows where it stopped. Your answer counts only if that is `approve`, so a draft you have not seen is never sent.

**③ Stop, close it, and carry on.**

```powershell
python my_graph.py
```

When you see the draft, close the terminal. Open it again, go back to the same folder, and answer.

```powershell
python my_graph.py y
```

It does not plan or look things up again. It sends the draft from before. Answer once more and it says no draft is waiting.

**What does the framework save you?** You did not change a line of `make_plan`, `do` or `write`. It takes care of the order, the progress and the pause. For three steps and an answer on the spot, exercise 2 is enough.

The finished version is `starter.py`. It checks one more thing: with an empty plan, it writes no draft.

<details markdown="1">
<summary>Something looks different? Check these first</summary>

- **`No module named 'my_search'`**　Your terminal is not in `examples/trip/en/C3`, or you have not copied the file yet.
- **`No module named 'langgraph'`**　Your `.venv` is not active, or the packages are not installed.
- **cmd does not know `cp`**　Copy the files in File Explorer instead.
- **The plan is empty, `[]`**　The model did not follow the format. In `PLANNER`, check that each step has a colon and a space after it.
- **The draft gives an odd reason**　Small models do this. Run `python my_plan.py` and check its “Found” lines first, then the draft.
- **`Expected node …` or `KeyError: 'draft'`**　The names a node returns must match the ones in `State`.
- **`IndentationError`**　Copy ④ in exercise 2 with its leading spaces.
- **You want to start over**　Delete `my_progress.db` and `outbox.txt`.
- **`Connection error`**　Ollama is not running.
- **Still stuck**　See the [README](../examples/trip/C3/README.en.md) for C3.

</details>

<details markdown="1">
<summary>Want to try a cloud model? (Anthropic, set aside <code>$0.01</code>)</summary>

Set `ANTHROPIC_API_KEY` as shown in the [key example](../examples/README.en.md#cloud-key), then run these two lines. Finding the notices still uses Ollama, so open it first.

```powershell
python starter_anthropic.py
python starter_anthropic.py y
```

Your question and the pieces it finds go to Anthropic. Leave out anything private.

To check the code first, run `python test.py` and `python test_anthropic.py`. They need no model and no key. `all pass` means it is fine.

</details>

<a id="stage4-debug"></a>
## 🩺 Odd result? Read the plan first

- **A step is missing**　Add that kind of step to the example in `PLANNER`.
- **There is an extra step, or the wrong hall**　The model sometimes copies the photo step from the example. Print the plan and read it before the program acts.
- **The plan is right, the findings are wrong**　The problem is in `do`, not in the model.
- **The findings are right, but the draft leaves out the time**　This is common. On the next page, it checks the draft and rewrites it.

<a id="-recommended-mini-project-a-human-checked-research-summary-workflow"></a>
<a id="-recommended-mini-project-a-taipei-travel-guide-with-approval-before-publication"></a>
## 🎒 Recommended mini-project: your own three steps

Pick something you do often in roughly the same steps, such as “see what is in the fridge → find a recipe → write a shopping list”.

1. Change the two kinds of step and the example in `PLANNER`.
2. In `do`, write what each kind of step does. Made-up data is fine at first.
3. Stop and ask before the last step, then save the result to a file.

**First, decide which steps cannot be undone.** Sending mail, paying and deleting files all come after your approval. Steps that look things up may read, but not change anything.

<a id="exercise-1-one-task-two-frameworks"></a>
<a id="exercise-2-one-researches-one-writes-one-reviews"></a>
<a id="exercise-3-pause-the-draft-until-you-approve-it"></a>
<a id="exercise-4-let-it-write-code-or-only-use-tools"></a>
<a id="exercise-5-reject-an-answer-in-the-wrong-format"></a>
## 🔎 Want more practice? Pick just one

All optional.

<a id="exercise-1-same-agent-two-frameworks"></a>
<a id="exercise-2-multi-agent-role-assignment"></a>
<a id="exercise-3-graph-based-workflow"></a>
<a id="exercise-4-generated-code-actions-vs-json-tools"></a>
<a id="exercise-5-schema-validated-agent-output"></a>
<table align="center">
<thead><tr><th scope="col">You may wonder</th><th scope="col">Exercise</th></tr></thead>
<tbody>
<tr><th scope="row">How different is another framework?</th><td><a href="../examples/stage-4/01-same-agent-two-frameworks/README.en.md">The same introduction with LangGraph and with CrewAI</a></td></tr>
<tr><th scope="row">Do three assistants do better?</th><td><a href="../examples/stage-4/02-multi-agent-roles/README.en.md">One researches, one writes, one reviews</a></td></tr>
<tr><th scope="row">How do I draw a fork in the road?</th><td><a href="../examples/stage-4/03-graph-workflow/README.en.md">Decide whether to look things up, then wait for approval</a></td></tr>
<tr><th scope="row">What if it writes code directly?</th><td><a href="../examples/stage-4/04-codeact-vs-json-tool/README.en.md">Code (CodeAct) compared with tools</a>. The local version needs Docker, so it runs in isolation</td></tr>
<tr><th scope="row">How do I stop answers in the wrong format?</th><td><a href="../examples/stage-4/05-typed-agent/README.en.md">Check every field with Pydantic</a></td></tr>
</tbody>
</table>

<a id="-entry-conditions"></a>
<a id="-first-separate-loop-graph-and-framework"></a>
<a id="-one-worker-or-shared-work-use-this-choice-map"></a>
<a id="choose-a-tool-by-need"></a>
<a id="five-collaboration-patterns"></a>
<a id="what-is-an-agent-framework"></a>
## 📖 Want to know more?

<a id="two-dimensions-to-clarify-first-workflow-vs-agent--single-vs-multi"></a>
<a id="when-do-you-really-need-multi-agent-dont-force-it"></a>
<table align="center">
<thead><tr><th scope="col">What happened</th><th scope="col">Read next</th></tr></thead>
<tbody>
<tr><th scope="row">You want several assistants to share the work<br>(Multi-Agent)</th><td>Let one finish it first. If it really cannot, see <a href="../resources/agent-build-reference.en.md#agent-patterns">one agent or several?</a></td></tr>
<tr><th scope="row">You are not sure which framework to pick</th><td><a href="../resources/agent-build-reference.en.md#agent-frameworks">21 projects compared</a></td></tr>
<tr><th scope="row">You want another LangGraph example</th><td><a href="https://huggingface.co/learn/agents-course/en/unit2/langgraph/first_graph">Hugging Face: sorting mail</a></td></tr>
<tr><th scope="row">You want to compare four frameworks</th><td><a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter6/Chapter6-Framework-Development-Practice.md">Hello-Agents, chapter 6</a>. LangGraph is in section 6.5</td></tr>
<tr><th scope="row">You want ready-made assistants to split the work</th><td><a href="../resources/coding-agent-reference.en.md#track-b-start">How to hand work to a subagent (B3 reference page)</a></td></tr>
</tbody>
</table>

## 🎯 Curated projects

> Stars show our reading advice for this chapter, not GitHub stars. Start with five stars.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Curated projects and learning resources" data-stage-projects="true">
<table align="center">
  <thead><tr><th scope="col">Category</th><th scope="col">Project</th><th scope="col">Recommendation</th><th scope="col">Start here</th><th scope="col">Status / license</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Workflows</th><td><a href="https://github.com/langchain-ai/langgraph">LangGraph</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Finish exercise 3, then read the official overview.</td><td>MIT</td></tr>
    <tr><td><a href="https://learn.microsoft.com/en-us/agent-framework/overview/">Microsoft Agent Framework</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>If you use .NET or Microsoft tools.</td><td>MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Sharing work</th><td><a href="https://github.com/openai/openai-agents-python">OpenAI Agents SDK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>To see how assistants hand work over.</td><td>MIT</td></tr>
    <tr><td><a href="https://github.com/crewAIInc/crewAI">CrewAI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>To set up a researcher, a writer and a reviewer quickly.</td><td>MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" nowrap>Other styles</th><td><a href="https://github.com/anthropics/claude-agent-sdk-python">Claude Agent SDK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>To have your program ask Claude Code to edit files. Set its permissions first.</td><td>MIT, plus Anthropic’s commercial terms</td></tr>
    <tr><td><a href="https://github.com/huggingface/smolagents">Smolagents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>To let the model work by writing code. Run it in isolation.</td><td>Apache-2.0</td></tr>
    <tr><td><a href="https://github.com/pydantic/pydantic-ai">Pydantic AI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>To check the format of every field. You still check whether it is true.</td><td>MIT</td></tr>
    <tr><td><a href="https://github.com/google/adk-python">Google ADK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>If you use Gemini.</td><td>Apache-2.0</td></tr>
  </tbody>
</table>
</div>

<small>Project status and licenses checked on 2026-12-31 UTC.</small>

<a id="-self-check-before-stage-5"></a>
<a id="-self-check-before-you-move-on"></a>
## ✅ Self-check before you go on

- [ ] I can say which steps the model does and which my program does.
- [ ] My `my_plan.py` lists three steps and misses none.
- [ ] Answering `n` sends nothing, and answering `y` sends one message.
- [ ] After I close the window and open it again, `my_graph.py` carries on.
- [ ] I know when the exercise 2 version is enough.

Look at your draft again. Does it say “7 pm”? In our test it left the time out, so your friend would not know when to meet.

Tracks B and C share the next two pages. First, teach it to [check its own work and try again](harness-and-loop.en.md). Then [ask another assistant to look for mistakes](review-and-trim.en.md), and go on to C4.
