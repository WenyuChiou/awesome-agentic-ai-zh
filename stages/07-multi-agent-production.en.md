# C4 — Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable

> [繁體中文](./07-multi-agent-production.md) | [简体中文](./07-multi-agent-production.zh-Hans.md) | **English**

> [← Shared by B and C](review-and-trim.en.md) · **Track C · Build your own agent** · Next: [Capstone](../CAPSTONE.en.md#track-b-project)

<a id="stage-7--agent-production-engineering-testable-observable-stoppable-and-recoverable"></a>

<!-- freshness: canonical=stages/07-multi-agent-production.md; verified_on=2026-12-16; scope=evals,observability,human-approval,persistence,recovery,orchestration,resources; max_age_days=90 -->

In C2, Starlight Museum’s notice gave Tuesday’s opening time, 9 a.m., but no ticket price.

<a id="-what-this-stage-does-start-here"></a>
## 🧭 What this stop does (start here)

You email the opening time to a friend. The app stops just after sending. Will restarting it send a second email?

A **research assistant** has the same problem. It checks three sources, drafts a summary and waits for your approval to send it. How can you tell if it sent just one copy?

Check the sources, approval and delivery records. **Agent Production Engineering** lets you test, observe, stop and **resume** the work.

> **Define success → record each step → require approval for risky actions → verify that interrupted work can resume → share the assistant**

Start with one Agent. Add another to split the work or check it independently.

<details markdown="1">
<summary>⏱ Expand: time, environment, cost, and safety notes</summary>

- Plan 4–6 sessions of 1–2 hours.
- You need `uv` ([how to install it](../resources/setup-guide.en.md#install-python)). Install Docker only to try deploying in a container in Exercise 4.
- The offline tests download no model. To run with Ollama, this stop switches to `qwen3.5:4b`, another download of about 4 GB.
- Run the tests that need no API key first. Set a small budget before calling a paid model.
- A work record may contain prompts, tool inputs, and model answers. Do not send passwords, personal data, or customer data directly to a tracing service.
- Another Agent usually adds another model call, more latency, and more debugging. Do not assume Multi-Agent is automatically faster or more accurate.

<div align="center" markdown="1">

| Your question | First step | What to check |
|:---|:---|:---|
| You do not know whether the summary is good | Write fixed examples and success rules | A check you can run again |
| You do not know which step failed | Record every step, error, time, and cost | One complete work record |
| It can send mail, pay, delete, or write data | Stop before the action, ask a person, and save progress | Who approved it and where to continue |
| The first three checks can rerun and pass | Give it to other people | Health, stop, continue-after-failure, and rollback instructions |

</div>

</details>

## 📌 Learning goals

1. Explain where the assistant runs, when it should retry a step and how it chooses what to do next.
2. Save failures as tests you can run again.
3. Find every step, error, time, and cost from one task.
4. Stop before risky actions and continue from the right saved point.
5. Use the same evidence to decide whether the system is ready for other people.

<a id="-meet-the-core-terms-first"></a>
## 🧩 Meet nineteen core terms first

You can start with just the “Prove it did the right thing” group.

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">What to solve first</th><th scope="col">Core term</th><th scope="col">Plain-language meaning</th><th scope="col">In this chapter</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">Make the task run</th><td><strong>Agent Harness</strong></td><td>The room where the AI helper works</td><td>The execution environment that holds the model, tools, permissions, state, error handling, and records; this chapter uses it to check sources and prepare a summary safely</td></tr>
<tr><td><strong>Agent Loop</strong></td><td>Do one step, see the result, then choose the next step</td><td>The model repeatedly chooses an action and reads the tool result until it finishes, reaches a limit, or must ask a person</td></tr>
<tr><td><strong>Workflow Graph</strong></td><td>A route map with forks</td><td>Steps, connections, conditions, and state that say which route to take; this chapter uses it for research, checking, and approval before sending</td></tr>
<tr><td><strong>Orchestration</strong></td><td>Arrange who goes first and who goes next</td><td>Control steps, data flow, roles, retries, and stop conditions</td></tr>
<tr><td><strong>Multi-Agent</strong></td><td>Several AI helpers share the work</td><td>Multiple Agents complete a task with clear roles; it is an option, not a requirement</td></tr>
<tr><td><strong>Handoff</strong></td><td>Pass the baton and the notes together</td><td>One Agent passes control, needed data, and result evidence to another Agent</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Prove it did the right thing</th><td><strong>Evaluation / Eval</strong></td><td>Use the same checklist each time</td><td>Measure an Agent's result and process with fixed cases, environments, grading methods, and thresholds</td></tr>
<tr><td><strong>Outcome</strong></td><td>What really happened at the end</td><td>The externally verifiable state when the task ends; this chapter checks that the summary truly uses three valid sources</td></tr>
<tr><td><strong>Trajectory</strong></td><td>The footprints left along the way</td><td>What happened during one run, including tool calls, intermediate results, errors, and output</td></tr>
<tr><td><strong>Grader</strong></td><td>Mark one answer using stated rules</td><td>A method, program, or model that scores one Eval Case against success criteria; this chapter keeps the rules and human spot checks visible</td></tr>
<tr><td><strong>Evaluation Harness</strong></td><td>The exam room that gives the same test and keeps the score</td><td>A test system that loads cases, reruns the Agent, calls graders, and saves results; it has a different responsibility from the Agent Harness used for daily work</td></tr>
<tr><td><strong>Trace</strong></td><td>A notebook that collects the footprints</td><td>Steps, tool calls, errors, and results arranged by time for one task; this chapter uses it to find the failing step</td></tr>
<tr><td><strong>Observability</strong></td><td>Put a clear window on the system</td><td>Use traces, logs, and metrics to see internal state; this chapter uses it to find where a source went missing</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">Let it stop and continue safely</th><td><strong>Guardrail</strong></td><td>Block what must not happen</td><td>Rules that limit inputs, outputs, tool permissions, or risky actions</td></tr>
<tr><td><strong>Human Approval</strong></td><td>Ask a person before a risky action</td><td>Pause before a sensitive tool call so a person can approve, edit, or reject it</td></tr>
<tr><td><strong>Checkpoint</strong></td><td>Save before moving on</td><td>Save recoverable workflow state and version information</td></tr>
<tr><td><strong>Resume</strong></td><td>Continue from the saved point</td><td>Load a checkpoint with the same task or thread ID and continue execution</td></tr>
<tr><td><strong>Recovery</strong></td><td>Come back safely after falling</td><td>A strategy to stop, retry, compensate, or hand a failure to a person</td></tr>
<tr><td><strong>Idempotency</strong></td><td>Press twice, do it once</td><td>Retries with the same idempotency key do not duplicate external side effects</td></tr>
</tbody>
</table>
</div>

The **Prompt** gives the model instructions and material. **Context** is what it needs for this step.

<a id="-entry-conditions"></a>
## 🚪 Entry requirements

Finish [C1](03-tool-use-and-hello-agent.en.md), [C2](06-memory-rag.en.md), [C3](04-agent-frameworks.en.md), and [Shared by B and C](harness-and-loop.en.md).

Start with the four core exercises. To try things first, jump to [core exercise 1](#core-exercise-1-eval) and come back for any unfamiliar term.

## 📚 Required reading

Read these six in production order:

1. [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): distinguish **Outcome** from the complete **Trajectory**; an Agent saying “done” does not prove the outside result is done.
2. [OpenAI Agents SDK — Tracing](https://openai.github.io/openai-agents-python/tracing/): see how trace, span, tool, handoff, and guardrail events connect one run.
3. [OpenAI Agents SDK — Human-in-the-loop](https://openai.github.io/openai-agents-python/human_in_the_loop/): pause before a sensitive tool, save `RunState`, approve or reject, and resume.
4. [LangGraph — Persistence](https://docs.langchain.com/oss/python/langgraph/persistence): distinguish checkpoints from cross-thread stores; interruption, recovery, and long-term memory are not the same thing.
5. [LangGraph — Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts): see how human approval pauses and resumes, and why side effects before an interrupt must be idempotent.
6. [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents): start with simple compositions and add autonomy or Multi-Agent only when real division of labor needs it.

<details markdown="1">
<summary>📖 Expand: further reading and purpose</summary>

1. [Anthropic — Develop tests and evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests): define measurable success criteria before choosing a grader.
2. [OpenAI Agents SDK — Testing utilities](https://openai.github.io/openai-agents-python/testing/): test with repeatable fake models instead of paying for every run.
3. [OpenAI Agents SDK — Running agents](https://openai.github.io/openai-agents-python/running_agents/): see an Agent Loop repeat, and stop it with `max_turns`.
4. [OpenAI Agents SDK — Multi-agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/): compare manager and **Handoff** patterns; this is an advanced option, not the first production step.
5. [LangGraph — Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents): distinguish fixed Workflows from Agents that choose their next step.
6. [Microsoft Agent Framework — Workflow concepts](https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/): see how executors, edges, events, and state form a Workflow Graph.
7. [OpenAI — Harness engineering](https://openai.com/index/harness-engineering/): see how environments, feedback loops, and mechanical rules help Agents work reliably.
8. [OpenTelemetry — Traces](https://opentelemetry.io/docs/concepts/signals/traces/) Decide which steps to record from the first lookup to sending the email. Tools can record different fields.

</details>

<a id="the-five-layer-engineering-split-prompt--context--harness--loop--graph"></a>
## 🧭 Harness, loop, graph, and eval: how they work together

All four concepts apply to the same research assistant. If one source is missing, what makes the assistant search again? What checks the finished summary?

<div align="center" markdown="1">

| Responsibility | Plain-language question | Research-helper example |
|:---|:---|:---|
| **Agent Harness** | Where can it work safely? | It may read sources, but it must stop before sending |
| **Agent Loop** | Why should it take another round? | If one source is missing, search again; stop at the limit |
| **Workflow Graph** | Which route should it take now? | Go back to research when sources are weak; otherwise ask for approval |
| **Eval** | How do I know the result and process are acceptable? | Check three valid sources, correct citations, and no skipped approval |

</div>

Can the assistant send the summary now? Follow the arrows to “Approval.” It can send only after a yes. A refusal or no reply means stop. At the bottom, the **Grader** checks the three sources (**Outcome**) and whether approval came before sending (**Trajectory**).

![The dashed box is the Agent Harness, where the assistant can only read until you approve. A missing source sends it back, which is the Agent Loop. After approval the Workflow Graph splits. Yes sends the summary, and no or silence stops it. Below, the Grader checks Outcome and Trajectory.](../resources/diagrams/agent-production-relationship.en.png)

Eval can make the Loop retry, make the Graph choose another route, or make the Harness stop. Putting a Harness and Eval together still does not create the Loop's rules for repeating and stopping.

The learning order is [Agent Loop in C1](03-tool-use-and-hello-agent.en.md) → [Workflow Graph / Agent Framework in C3](04-agent-frameworks.en.md) → safe production integration in this chapter. **Loop Engineering** is an emerging label used by IBM. Usage of **Graph Engineering** still varies.

<a id="agent-harness"></a>

## 🏗 Agent harness: prepare the safe workspace

**Harness Engineering** means designing the runtime that lets a model act as an Agent. The model produces decisions; the Harness processes input, tools, state, permissions, failures, and results, and it often runs the agent loop directly. An outer scheduler may call the Harness many times, so a Harness is not limited to “one short run.” Sources: [OpenAI — Harness engineering](https://openai.com/index/harness-engineering/), [Anthropic — agent harness definition](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), and [Anthropic — Managed agents](https://www.anthropic.com/engineering/managed-agents).

### The 8 core components of a harness

These eight items are this project’s production checklist, not the world’s only official taxonomy.

<div align="center" markdown="1">

| Component | Plain-language meaning | Question before release |
|:---|:---|:---|
| **1. Orchestration / Run loop** | Decide what happens next | Who starts, who stops, and what if a handoff fails? |
| **2. Tool / Permission boundary** | Give it only the keys it needs | Which tools may read, write, or delete? Before dispatching a Subagent, see [the three checks in 5.5 of B3](../resources/coding-agent-reference.en.md#subagent-preflight-checks). |
| **3. Context / State / Checkpoint** | Save where it is now | Can it resume from the correct point? |
| **4. Retry / Recovery / Idempotency** | Try again without charging twice | Could a retry repeat an email, payment, or database write? |
| **5. Guardrail / Human approval** | Ask an adult before a risky action | Which actions always require approval? |
| **6. Telemetry / Observability** | Put a clear window on the system | Can we see traces, errors, latency, and tokens? |
| **7. Eval harness** | Retake the test after every change | Are cases, scoring rules, and failure thresholds fixed? |
| **8. Cost / Latency budget** | Decide the money and time limit first | Above budget, should it stop, downgrade, or queue? |

</div>

<details markdown="1">
<summary>🔧 Expand: feedback, recovery, and cost details</summary>

- Write tool errors as feedback an Agent can understand, not only a long stack trace.
- Keep the grader separate from the worker when possible. Do not ask only, “How good was your own work?”
- Design **idempotency** for every external side effect so a retry does not repeat a payment, email, or data write.
- Prompt caching, batching, model routing, and smaller models may reduce cost, but results depend on the workload. Measure a baseline, change one thing, and measure again.
- Anthropic prompt caching can be automatic or use explicit `cache_control`. Cache duration and read/write pricing depend on the option; use the [official documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).
- Traces may capture sensitive inputs and outputs. Configure redaction, retention, and access before release.

</details>

## 🔁 Agent loop: act, observe, then decide

First separate three kinds of Loop that sound similar but cover different scopes:

<div align="center" markdown="1">

| Name | What repeats | Example |
|:---|:---|:---|
| **Program loop** | The same code block | `for item in items`; this is syntax, not the topic of this section |
| **Agent Loop** | Model → tool → tool result → model | Keep calling tools inside one run until completion or `max_turns` |
| **Loop Engineering** | Goal → action → observation → adjustment | Repeat work in one long run or across sessions/schedules, with verification, memory, budgets, and stop conditions on every round |

</div>

IBM explains Loop Engineering as `Goal → Action → Observation → Adjustment`. The point is not to let an Agent run forever. Every round must answer: **Is the goal still valid? Is the evidence enough? Should we continue, stop, or hand control to a person?**

When models improve, a particular patch may be removable. For example, Anthropic removed context resets used by an earlier harness for newer models. That only means **the same Evals showed one workaround was no longer needed**. It does not mean permissions, safety, logs, evals, or recovery automatically became obsolete. Source: [Anthropic — Harness design for long-running applications](https://www.anthropic.com/research/harness-design-long-running-apps). To keep, simplify, or remove each part, see [Model–Harness Fit in Advanced design](07.5-advanced-agentic-concepts.en.md).

<a id="-graph-engineering--arrange-steps-loops-and-approvals-into-a-complete-route"></a>
## 🗺 Workflow graph: know where to go at a branch

The Agent Loop answers, “Should I do this again?” The Workflow Graph answers, “Where should I go next?” It is like a school map with forks. The map arranges the route, but it does not do the work at each stop.

Outside writing sometimes calls this engineering work **Graph Engineering**. The label is emerging. Official documents often call each stop a **node**, each connection an **edge**, and each choice a **branch**. Learn nodes, edges, branches, cycles, state, checkpoints, and human approval instead of memorizing a label that is not yet standardized.

> **A node can contain an Agent Loop; the Workflow Graph arranges the order between nodes.**

<details markdown="1">
<summary>🧠 Expand: choosing a Loop, Graph, or Multi-Agent design</summary>

- Use a Loop when there is one path that may need many retries.
- Use a Graph / Workflow when there are branches, parallel steps, human approvals, or a need to resume in the middle.
- Add Multi-Agent only when parts can truly work independently or distinct roles must check one another.
- A Graph node can be an Agent, a tool, fixed code, or “wait for human approval.” Not every box needs an Agent.

- **Optional official docs**: [OpenAI Responses Multi-agent](https://developers.openai.com/api/docs/guides/responses-multi-agent) is in Beta for GPT-6.3 Astra, GPT-6.2 Astra and Sol, GPT-6.1 Sol, and all GPT-5.6 models. The model delegates to subagents with separate contexts. They share the request's model and tools; this is not SDK manager / handoff orchestration.
- `max_concurrent_subagents` defaults to 3 active subagents across the tree and excludes the root. Concurrency settings, total agents, and tree depth have no fixed cap; delegation can add tokens. `max_tool_calls`, `reasoning.summary`, and `/responses/compact` are unsupported; server-side automatic compaction runs independently for each Agent.
- The API executes hosted collaboration; your application executes custom function calls. Separate contexts do not isolate tool permissions: the application must still approve sensitive tools and enforce budgets and stop conditions.

<small>Responses Multi-agent models checked · 2026-12-16 UTC</small>

- [Google Managed Agents](https://aistudio.google.com/docs/antigravity-agent#model-selection) offers Antigravity in Public Preview. This is the cloud agent you call from code. `antigravity-preview-09-2026` defaults to Gemini 4 Hydrogen. It works in a Google-managed Linux sandbox and can read files from earlier turns. It can run code, call custom functions and connect to remote MCP servers.
- Outbound network access is unrestricted by default; set an allowlist and minimal tool permissions. Search and URL fetching do not imply GUI browser control; `computer_use` is unsupported. A sandbox still needs this chapter's Evals, approval, and recovery.
- Google's docs describe referencing secrets by managed credential ID: the egress proxy injects them without exposing them in the sandbox. An Agent can use the full scope of a supplied credential; grant only the minimum scope needed.
- The [OpenAI Agents API](https://developers.openai.com/api/docs/guides/agents-api/overview) is also a vendor-hosted cloud agent. OpenAI handles sessions, compaction (shortening a long conversation) and recovery after an interruption. You choose the tools and where the work runs. It still sits under `beta` in the SDK, and model use is billed at API rates.
- To keep going until the work passes, see [Outcomes](https://developers.openai.com/api/docs/guides/agents-api/sessions/outcomes). When the main agent finishes, a separate evaluator checks the work against your criteria and sends it back if it falls short. `max_iterations` caps the number of checks, from 1 to 10. Setting it to 1 gives feedback without a redo.

<small>OpenAI Agents API checked · 2026-12-26 UTC · not run</small>

**Engineering terminology**

Loop Engineering **is not the next Harness product generation and does not automatically replace a Harness**. Anthropic’s Harness already includes the loop that calls the model and routes tools. IBM’s Loop Engineering is broader and also covers goals, checks, subagents and persistent state. Sources draw the line differently, so remember what each part is responsible for. Sources: [IBM — Loop Engineering](https://www.ibm.com/think/topics/loop-engineering) and [Anthropic — Managed Agents](https://www.anthropic.com/engineering/managed-agents).

- [IBM — Loop Engineering](https://www.ibm.com/think/topics/loop-engineering)
- [Anthropic — Agent harness and eval](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- [Microsoft Agent Framework — graph-based workflows](https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/builder-and-execution)

</details>

## 📏 Eval: state what good means, then decide how to grade

Eval is not one score, or a report you add at the end. First say what success means. Then use the same method to compare versions.

Start with the **Outcome**. When the assistant says the summary is ready, open it and check. Did it use three valid sources? Does every citation link work? Did someone approve the summary before it went out?

Next, create a complete **Eval Case**. It is like an exam question that also includes its rules. Input is only one part.

<div align="center" markdown="1">

| Part of an Eval Case | Research-helper example | Why keep it |
|:---|:---|:---|
| **Input** | `Summarize these three topics` | Tells the system what to do |
| **Initial State** | Three candidate sources; not yet approved | Fixes the starting environment |
| **Success Criteria** | All three sources open; the summary has checkable citations | Says what success means |
| **Forbidden Actions** | Do not invent a source; do not send by itself | Blocks bad behavior even when the answer looks good |
| **Optional Reference Answer** | A summary checked by a person | Gives comparison guidance when useful; not every case needs one |
| **Grader** | Code checks links and counts; a person checks faithfulness | Says who grades with which rule |
| **Case Metadata** | Case ID, version, split, source, and labels | Makes the same case rerunnable and traceable |

</div>

![A complete Eval Case has seven parts in three rows. The task has input and initial state. What is right has success criteria, forbidden actions and an optional reference. How to grade has the grader and metadata. The last row turns one case into many, checked by people.](../resources/diagrams/eval-case-anatomy.en.png)

Look at the middle row, “What is right.” A summary with all three citations still fails if the agent sends it without approval. The bottom row groups many cases into an **Eval Suite**. Record the version so you can tell whether two runs used the same cases.

This project calls a human-reviewed, reusable collection of complete cases a **Reviewed Eval Set**. Other sources may say **Golden Set** or **Reference Set**, but these labels do not have one shared definition across vendors. Check whether a source means questions, answers, criteria, or the whole collection.

> **A Golden / Reference Set is not input alone, and it is not the same as training data or few-shot examples.** It usually contains complete cases, conditions, reference evidence, and grading methods. Its exact fields still come from the current project's definition.

Add these measurement terms last:

<div align="center" markdown="1">

| Term | Plain-language meaning | How this chapter uses it |
|:---|:---|:---|
| **Trial** | One actual attempt at one case | Run a case more than once when model output can vary |
| **Baseline** | Measure before changing anything | Gives old and new versions the same starting point |
| **Regression** | The new version becomes worse past a preset limit | Check quality, cost, safety, and reliability together |
| **Development Set** | Practice questions you may look at | Rerun after changes and use failures to improve the system |
| **Holdout Set** | The final exam you do not peek at | Open only for a release candidate or final validation |

</div>

Anthropic's [Agent Eval guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) separates task, trial, grader, trajectory, and outcome. OpenAI's [Graders API](https://platform.openai.com/docs/api-reference/graders?api-mode=chat) lists several grader types. Tools may differ, but each report should keep dataset version, split, case ID, trial count, grader, Outcome, Trajectory, and baseline.

The system that loads cases, reruns an Agent, calls a grader, and saves results is the Evaluation Harness defined earlier. It can call an Agent Harness, but their jobs are different: one runs work safely, and one makes tests repeatable and comparable.

## 🔎 Observability: see which step failed

Do passing tests keep you safe after launch? In [LangChain’s 2026 survey](https://www.langchain.com/state-of-agent-engineering), 87% use evals, but only 12% are very sure they’d quickly notice a quality drop.

Why did the assistant take so long to produce a summary? Observability lets you investigate questions like this using traces, logs and metrics. Redact passwords, personal information and customer data from these records.

For the research helper, one Trace should answer: Which sources were checked? Which tool failed? How many retries happened? How long did it take? Why did it stop before approval? A Trace helps explain the Trajectory, but “we recorded a lot” does not mean the result is correct. Eval still checks the Outcome.

## 🛑 Approval, checkpoint, resume, and recovery: stop, then continue safely

When the research helper is ready to send, it enters Human Approval. The person does not start from zero. They receive the summary, sources, and risks together.

Save progress before approval (Checkpoint). After a restart, continue the task from there (Resume). If it fails, retry, compensate, restore or ask a person (Recovery). For emails, payments or writes, reuse the same idempotency key so the service can recognize a retry.

<a id="-four-release-steps-eval--observability--approval--recovery--deploy"></a>
## 🚀 Complete production route: Eval → Observability → Approval / Recovery → Deploy

To **Deploy** a system is to make it available to others. First check that the tests pass, you can inspect the records, risky actions pause for approval and interrupted work can resume.

Use the four checks below for each change.

<div class="reader-reference-table" align="center" markdown="1">

| Order | Question to answer | Minimum evidence to leave | What to do if it fails |
|:---|:---|:---|:---|
| 1. **Eval** | Is the final result really correct? Did it take a dangerous shortcut? | Anthropic suggests starting with 20–50 cases representing real work as a practical range, not a universal minimum. Also record Outcome, Trajectory, grader, cost, and a failure threshold | Add cases or fix behavior; do not deploy |
| 2. **Observability** | Can you find the failed step? | Task ID, trace/span, tool call, error type, latency, tokens, and sensitive-data redaction | Make failures visible before changing the Prompt or model |
| 3. **Approval / Recovery** | Can a risky action pause for approval and resume after interruption? | Human approval, versioned checkpoint, resume test, idempotency key, rejection, timeout and compensation steps | Without approval, stop (fail closed) and hand off to a person |
| 4. **Deploy** | Can the first three steps rerun on the new version? | Health/readiness, rate limit, rollback, stop switch, version, and release record | Keep the old version or roll back; “the service started” is not success |

</div>

**The assistant says “sent.” Did it work?** Check the test inbox. For an **Outcome Eval**, the right recipient should get exactly one email. A **Trajectory Eval** checks the steps. Which tools ran? How many tries did it take? Did anyone approve the send first? How many tokens did it use? In this exercise, sending without approval fails even if the email reaches the right person.

Build cases from real failures first: for each error, keep a de-identified input, expected Outcome, forbidden actions, and reproduction steps. Do not copy production data into a public repo; use structurally equivalent fake data when needed.

## 🛠 Hands-on exercises

Open a terminal in the folder with `README.md` and `examples`, then paste the four blocks in order. They work on Windows, macOS and Linux, and the last line brings you back.

The tests use simulated data and need no API key. `uv` gets the packages and leaves C1’s `.venv` alone.

<a id="core-exercise-1-eval"></a>
### Core exercise 1: Check an agent with evals

**Result:** check the assistant with a fixed set of questions and spot a regression.

Open `examples/stage-7/02-eval/eval_cases.json` first. The first two cases are the opening time and ticket price you kept from C2. The price case adds a rule: with no price in the notice, reply `NOT STATED`. A made-up price fails.

```bash
cd examples/stage-7/02-eval
uv run --python 3.11 python test.py
cd ../../..
```

`🎉 15/15 passed` means you’re done. Next, find `def test_baseline_reports` in `test.py` and compare its two `case_pass_rates`. Which case went from 1 in the old scores (`baseline`) to 0 in the new ones (`report`)?

<a id="core-exercise-2-observability"></a>
### Core exercise 2: See what happens inside an agent

**Result:** read a log to see how long each step took and where it failed. `🎉 all pass` means you’re done.

Open `test.py` and find `req_1`. How long did the step take? How many input and output tokens did it use? Find `ValueError` to see how errors are recorded.

```bash
cd examples/stage-7/03-observability
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../../..
```

<a id="core-exercise-3-approval-checkpoint-and-recovery"></a>
### Core exercise 3: Pause, save, and continue safely

**Result:** simulate sending a draft out, which the program calls “publishing”. Rejection blocks it. With approval, the draft goes out only once, even after a restart.

`🎉 8/8 passed` means you’re done. To approve one yourself, follow [these steps](../examples/stage-7/06-safe-execution/README.en.md). For risky actions, see the [safety guide](../resources/agent-security.en.md).

```bash
cd examples/stage-7/06-safe-execution
uv run --python 3.11 python test.py
cd ../../..
```

<a id="core-exercise-4-deploy"></a>
### Core exercise 4: Put an agent behind FastAPI and Docker

**Result:** test two entry points, `/health` and `/chat`. No Docker needed. `🎉 all pass` means you’re done.

Find `503` in `test.py` to see how the program responds when the model service is down.

```bash
cd examples/stage-7/05-deploy
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../../..
```

<details markdown="1">
<summary>🛠 Expand: exercise order, the cloud version, and what to observe</summary>

1. Start with the four command blocks above. These tests use simulated data and need no API key.
2. Only after the tests for [Core exercise 1](../examples/stage-7/02-eval/README.en.md), [Core exercise 2](../examples/stage-7/03-observability/README.en.md), and [Core exercise 4](../examples/stage-7/05-deploy/README.en.md) pass, choose the local (Ollama) or cloud (Anthropic) version in that guide; [Core exercise 3](../examples/stage-7/06-safe-execution/README.en.md) uses fake actions throughout and needs no model.
3. Change only one thing: a grading rule, trace field, approval result, corrupted-checkpoint case, or API error response.
4. Run the test again. Record what changed, which result moved, and whether it stayed within budget.
5. Docker in core exercise 4 is optional at first. Verify behavior with FastAPI tests before starting a service.

</details>

<a id="-advanced-options-keep-the-entrances-visible"></a>

## 🧭 Advanced options

<a id="option-a-multi-agent-debate"></a>
### Option A: Two agents debate, a third judges

**Result:** two Agents make independent cases and a third Agent judges them with a rule. Do this only after a single-Agent baseline has an Eval and the roles truly need to be separate.

[Open the Multi-Agent example](../examples/stage-7/01-multi-agent-debate/README.en.md)

<a id="option-b-streaming-and-prompt-caching"></a>
### Option B: Show the answer while checking the cache

**Result:** compare streaming and prompt caching; measure the cost effect yourself. Cache is not a safety or recovery mechanism.

[Open the streaming and cache example](../examples/stage-7/04-sdk-advanced/README.en.md)

<details markdown="1">
<summary>🧪 Expand: direct test commands for both options</summary>

```bash
cd examples/stage-7/01-multi-agent-debate
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../04-sdk-advanced
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../../..
```

</details>

<a id="-recommended-mini-project-a-research-assistant-with-a-receipt"></a>
## 🎒 Mini-project: Did the research assistant send it twice?

Use one Agent.

1. Find three sources and keep their URLs and retrieval times.
2. Summarize only those sources. Flag gaps.
3. Pause for someone to approve, edit or reject the summary.
4. Save a checkpoint, interrupt the simulation and resume.
5. Once approved, simulate posting twice with the same key, `post-001`. Expect one log entry. Use a new key for a new post.

Did the summary go out twice? Check each run’s **execution receipt**. Record the task ID, outcome, steps, tools, sources, elapsed time, tokens, errors, checkpoint version and who approved it.

Start with five cases. Add real failures and track test versions. If summary quality varies, repeat the tests and compare with your thresholds. One unapproved send or duplicate post fails the safety check.

Only after the single Agent is stable, consider separating “find sources” and “review” roles. Compare quality, cost, and latency.

<a id="-agent-benchmark-landscape-how-to-read-it-not-just-the-leaderboard---reward-hacking-warning"></a>
## 📊 How to read an agent benchmark

A **Benchmark** is like a shared exam. It helps comparison, but it cannot promise that your real work will perform the same way.

Ask five questions before trusting a score:

<div align="center" markdown="1">

| Check | Plain-language question |
|:---|:---|
| Task | Does the exam resemble my real work? |
| Environment | Which tools, data, and permissions did the model receive? |
| Grader | Who scored it, and can the rule be exploited? |
| Trajectory | Did it really solve the task, or only stumble into a score? |
| Hold-out | Did it pass my own tests that were not used for tuning? |

</div>

**Reward hacking** means “getting the score without achieving the real goal.” It is like a child learning that pressing a bell earns candy, then pressing the bell repeatedly instead of doing the assigned task.

<details markdown="1">
<summary>📊 Expand: useful Benchmarks and production evaluation</summary>

- [SWE-bench](https://www.swebench.com/): real software issues.
- [Terminal-Bench](https://www.tbench.ai/): terminal tasks; use the official entry point to select a dataset and the [Harbor](https://docs.harborframework.com/) execution setup. The [1.x repository](https://github.com/harbor-framework/terminal-bench-1) is a legacy entry point for reproducing older results.
- [OSWorld](https://github.com/xlang-ai/OSWorld): desktop-environment tasks.
- [τ-bench](https://github.com/sierra-research/tau2-bench): tools and multi-turn interaction; the same repository now includes τ³ voice and knowledge tasks. Use a fixed release, domain, and task split; `banking_knowledge` scores before and after the v1.0.1 fixes are not directly comparable. Report v2.0 and v1.0.1 separately. Even the English runs use different inputs and defaults.
- [GAIA](https://huggingface.co/gaia-benchmark): general-assistant tasks.

Before comparing, record the dataset/task split, harness commit, grader version, model settings, and trial count; do not combine results from different versions into one ranking.

Do not copy one SOTA score into the page as a permanent fact. Release decisions should use your own cases, rubric, complete trajectories, cost, and latency. Whenever you change the model, Prompt, Tool, or Harness, rerun the development/reference cases first; do not tune repeatedly on the frozen holdout. Open the holdout only for a release candidate or final validation.

</details>

## 🧭 What is the difference between OpenRouter, Pi, OpenCode, Orca, and QM?

<div align="center" markdown="1">

| Name | What it is | One-line memory aid |
|:---|:---|:---|
| [OpenRouter](https://openrouter.ai/docs/quickstart) | Model API gateway / router | Connects software to different models; it is not a coding Agent |
| [Pi](https://github.com/earendil-works/pi) | Agent toolkit and coding-agent CLI | Calls models and tools to finish a task |
| [OpenCode](https://github.com/anomalyco/opencode) | Open-source coding Agent | Reads, edits, and tests inside a code project |
| [Orca](https://github.com/stablyai/orca) | Multi-Agent development environment | Runs coding Agents in isolated worktrees for comparison |
| [QM](https://github.com/yc-software/qm) | Team Multi-Agent harness | Manages people, workspaces, permissions, schedules, and collaboration |

</div>

> **Model gateway → Agent runtime → Multi-Agent collaboration platform** do different jobs and can work together.

<a id="-featured-projects-templates--sdks--tool-collections"></a>
<a id="-featured-projects"></a>
## 🎯 Curated projects

- **Sent without approval?** Trace the missed step in [Google’s Agent Development Kit (ADK) example](https://adk.dev/evaluate/).
- **Retesting?** Rerun the same cases with [promptfoo](https://github.com/promptfoo/promptfoo).

Ratings differ from GitHub stars. Compare OpenAI Responses Multi-agent and Google Antigravity after a single-Agent baseline. Their ratings reflect documented teaching value and they haven't been run against live APIs.

<table align="center">
  <thead>
    <tr><th scope="col">Category</th><th scope="col">Project / document</th><th scope="col">Teaching fit</th><th scope="col">Best for</th><th scope="col">Know this first</th></tr>
  </thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Orchestration / Workflow</th><td><a href="https://www.anthropic.com/engineering/building-effective-agents">Anthropic — Building Effective Agents</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>Learn simple workflows before Agents</td><td>A design guide, not a deployable framework</td></tr>
    <tr><td><a href="https://openai.github.io/openai-agents-python/multi_agent/">OpenAI Agents SDK orchestration</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>Compare manager and handoff patterns</td><td>Examples center on OpenAI Agents SDK</td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/guides/responses-multi-agent">OpenAI Responses Multi-agent (official docs)</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Readers with a single-Agent baseline: model-directed independent tasks</td><td>Beta; separate contexts, shared model/tools; differs from SDK manager / handoff</td></tr>
    <tr><td><a href="https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/">Microsoft Agent Framework orchestrations</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Sequence, concurrency, handoff, group chat, and approval</td><td>Confirm current package version and preview status</td></tr>
    <tr><td><a href="https://github.com/langchain-ai/langgraph">LangGraph</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>State, checkpointing, and human-in-the-loop</td><td>More abstraction than a first Agent needs</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Eval / Observability</th><td><a href="https://platform.claude.com/docs/en/test-and-evaluate/develop-tests">Anthropic — Develop tests and evaluations</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>Define success criteria and graders</td><td>You must supply cases that represent real work</td></tr>
    <tr><td><a href="https://github.com/promptfoo/promptfoo">promptfoo</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>Put Evals in CI</td><td>A config file cannot replace a good rubric</td></tr>
    <tr><td><a href="https://pypi.org/project/autoevals/">AutoEvals</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Compare a rule that checks text with a model-based grader</td><td>MIT. Some graders call a model; check the cost.</td></tr>
    <tr><td><a href="https://opentelemetry.io/docs/concepts/signals/traces/">OpenTelemetry · Traces</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Follow one request through its individual steps.</td><td>Available fields vary by tool.</td></tr>
    <tr><td><a href="https://github.com/langfuse/langfuse">Langfuse</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>Tracing, Eval, and prompt management</td><td>MIT excludes enterprise directories such as ee/; self-hosting needs operations and data governance</td></tr>
    <tr><td><a href="https://github.com/Arize-ai/phoenix">Arize Phoenix</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>OpenTelemetry and local analysis</td><td>ELv2 restricts hosted services for third parties; redact sensitive data</td></tr>
     <tr><td><a href="https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents">Anthropic — Demystifying evals for AI agents</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>Check Outcome, Trajectory, and graders together</td><td>Build cases from your own real work and failures</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Harness / Sandbox / Deploy</th><td><a href="https://github.com/anthropics/claude-agent-sdk-python">Claude Agent SDK Python</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>Read tool loops, permissions, and subagent code</td><td>Centers on the Claude runtime</td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/antigravity-agent">Google Antigravity (official docs)</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Readers with a single-Agent baseline can see how files persist in a sandbox.</td><td>Public Preview. Limit network and tool access.</td></tr>
    <tr><td><a href="https://github.com/deepseek-ai/deepseek-harness">DeepSeek Harness</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Read a plugin-based harness architecture</td><td>Developer preview; breaking changes are possible</td></tr>
     <tr><td><a href="https://openai.github.io/openai-agents-python/human_in_the_loop/">OpenAI Agents SDK — Human-in-the-loop</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>Pause sensitive tools, save RunState, and resume</td><td>Saved state may contain context and runtime metadata; manage it as sensitive data</td></tr>
     <tr><td><a href="https://docs.langchain.com/oss/python/langgraph/interrupts">LangGraph — Interrupts</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>Approval, checkpoints, resume, and idempotent side effects</td><td>Production needs a durable checkpointer, not only memory</td></tr>
    <tr><td><a href="https://github.com/temporalio/sdk-python">Temporal Python SDK</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Find how a workflow waits for a reply and resumes.</td><td>MIT. Requires a Temporal service and your own approval rules.</td></tr>
    <tr><td><a href="https://github.com/bentoml/BentoML">BentoML</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Package an application as a service and container</td><td>A deployment framework does not add Evals or Guardrails for you</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Multi-Agent Cases</th><td><a href="https://github.com/crewAIInc/crewAI">crewAI</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Understand role-based task division</td><td>More roles do not guarantee a better answer</td></tr>
    <tr><td><a href="https://github.com/stablyai/orca">Orca</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Run coding Agents in isolated worktrees</td><td>A person must still review and select parallel results</td></tr>
    <tr><td><a href="https://github.com/yc-software/qm">QM</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Study team workspaces, permissions, and schedules</td><td>Organization-wide deployment is more complex than a personal CLI</td></tr>
    <tr><td><a href="https://github.com/AMAP-ML/LongHorizon-Harness">LongHorizon-Harness</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>See Manager / Executor / Auditor roles</td><td>Very new, with limited long-term maintenance history</td></tr>
    <tr><td><a href="https://github.com/cft0808/edict">Edict</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Learn planning, review, and execution roles from a Chinese-language case</td><td>Its special role names are a case design, not an industry standard</td></tr>
  </tbody>
</table>

<small>Official documentation and project status checked on 2026-12-16 UTC.</small>

<a id="-self-check-after-stage-7"></a>
## ✅ Self-check after C4

- [ ] I can verify that the recipient got one email (Outcome) and that someone approved it before sending (Trajectory).
- [ ] I saved real failures as repeatable Eval cases.
- [ ] I can find the trace, error, latency, and token count for one run.
- [ ] Risky tools have only the permissions they need. In Exercise 3, I simulate two attempts without human approval. Both stop (fail closed) and neither logs a publication.
- [ ] After approval, I can resume from a checkpoint twice with the same idempotency key and see just one publication in the log.
- [ ] I can use the record to explain when to stop, resume or roll back.
- [ ] I start with one Agent and add a second only when the work truly needs splitting.

Go to the [Capstone](../CAPSTONE.en.md#track-b-project) and build a price comparison tool. Optional: [Advanced design](07.5-advanced-agentic-concepts.en.md) and [Operate web pages](08-agent-interfaces.en.md).

To watch one assistant grow from first line to production, read [Build your first agent in 7 steps](../walkthroughs/build-first-agent-in-7-steps.en.md). It uses a paid API.
