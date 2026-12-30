# Look it up: frameworks, teamwork, and launch checks for your own agent

> [繁體中文](./agent-build-reference.md) | [简体中文](./agent-build-reference.zh-Hans.md) | **English**

> [← Back to C3 Order the steps](../stages/04-agent-frameworks.en.md) · [← Back to C4 Hand it to friends](../stages/07-multi-agent-production.en.md) · **Look-up page for Track C**

<!-- freshness: canonical=resources/agent-build-reference.md; verified_on=2026-12-16; scope=frameworks,releases,maintenance,licenses,security,evals,observability,hosted-agents; max_age_days=90 -->

C3 and C4 use only a few tools. This page gathers the other choices. **You can skip it on your first pass through Track C** and come back when one of these happens.

<table align="center">
<thead><tr><th scope="col">What happened</th><th scope="col">Where to look</th></tr></thead>
<tbody>
<tr><th scope="row">You cannot decide on a framework</th><td><a href="#agent-frameworks">Choose a framework</a></td></tr>
<tr><th scope="row">You want several assistants to share the work</th><td><a href="#agent-patterns">One assistant, or shared work?</a></td></tr>
<tr><th scope="row">You do not want to run the servers</th><td><a href="#hosted-agents">Let a provider run it</a></td></tr>
<tr><th scope="row">More people are about to use it</th><td><a href="#production-checklist">Checklist before launch</a></td></tr>
<tr><th scope="row">You want more careful test questions</th><td><a href="#eval-parts">How to write and compare test questions</a></td></tr>
<tr><th scope="row">You see a leaderboard score</th><td><a href="#benchmarks">How to read a leaderboard</a></td></tr>
<tr><th scope="row">Two names look the same</th><td><a href="#tool-names">Similar names, different things</a></td></tr>
</tbody>
</table>

<a id="agent-frameworks"></a>
## Choose a framework

Start from your own situation. To finish C3, LangGraph is enough.

<div align="center" class="reader-table-picker" markdown="1">

| Your current situation | Look at first | Why |
|:---|:---|:---|
| A simple tool loop is already enough | Raw SDK / the C1 approach | Most transparent and easiest to debug |
| You need branches, saved progress and a person’s approval | **LangGraph** | You arrange every step, so control is clear |
| You want a quick role-based prototype | **CrewAI** | Agents, Tasks, and Crews are easy to start; Flows can also save progress and wait for a person |
| You already use the OpenAI ecosystem and need handoffs and tracing | **OpenAI Agents SDK** | Look at Sandbox Agents when you need to work with files in a workspace |
| A Python / .NET Microsoft team | **Microsoft Agent Framework** | Stable, with AutoGen and Semantic Kernel migration guides |

</div>

For the Ollama exercises, start with LangGraph or CrewAI. After adding tools, rerun the same tests. How much more context do the tools take up? Does the model pick the wrong tool more often? How long do you wait for a reply? Use those results to decide whether to switch frameworks.

<details markdown="1">
<summary>Expand advanced tool patterns</summary>

- **Dynamic tool selection**: search or route to a small set of relevant tools first, then give them to the model. See [LlamaIndex tools](https://docs.llamaindex.ai/en/stable/module_guides/deploying/agents/tools/).
- **Tool composition**: connect A's output directly to B's input, reducing unnecessary intermediate prose.
- **Tool-augmented retrieval**: treat a retriever as a tool, then let the Agent decide the next step from the result; for the full method, go back to C2.

These three approaches do not necessarily require a framework. A framework's value is writing less repeated code and retaining state and traces; a raw SDK can implement them too.

</details>

### Nineteen frameworks compared

The stars are study advice, not GitHub stars. Before real use, check the version and license in the official docs again.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Selected projects and learning resources" data-stage-projects="true">
<table align="center">
  <thead>
    <tr>
      <th scope="col">Category</th>
      <th scope="col">Project</th>
      <th scope="col">Rating</th>
      <th scope="col">Who it suits</th>
      <th scope="col">Status, license, and limits</th>
    </tr>
  </thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Production orchestration</th><td><a href="https://github.com/langchain-ai/langgraph">LangGraph</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Those who need state, checkpoints, HITL, and replayable workflows.</td><td>Maintained; MIT. A low-level runtime that requires more design work from you.</td></tr>
    <tr><td><a href="https://github.com/microsoft/semantic-kernel">Microsoft Semantic Kernel</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Existing .NET / Java / Python Microsoft stacks.</td><td>Maintained; MIT. Microsoft also provides guidance for migrating to Agent Framework.</td></tr>
    <tr><td><a href="https://github.com/agno-agi/agno">Agno</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Those who want to manage Agents, Teams, and Workflows with AgentOS.</td><td>Maintained; Apache-2.0. Its platform scope is broad; confirm you really need the whole stack first.</td></tr>
    <tr><td><a href="https://learn.microsoft.com/en-us/agent-framework/overview/">Microsoft Agent Framework</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>New Python / .NET Microsoft Agent projects.</td><td>Python 1.x stable; MIT. Official AutoGen and Semantic Kernel migration paths are available.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">Rapid prototyping / multi-agent</th><td><a href="https://github.com/crewAIInc/crewAI">CrewAI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Quick researcher → writer → reviewer role workflows.</td><td>Maintained; MIT. Flows support persistence, resume, and human feedback.</td></tr>
    <tr><td><a href="https://github.com/microsoft/autogen">Microsoft AutoGen</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Reviewing or migrating existing multi-agent projects.</td><td>Archived. Security updates have ended. The docs use CC-BY-4.0 (LICENSE) and the code uses MIT (LICENSE-CODE). See the migration guide for projects using <code>autogen-agentchat</code> 0.7.x.</td></tr>
    <tr><td><a href="https://github.com/openai/openai-agents-python">OpenAI Agents SDK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Those already in the OpenAI ecosystem who need handoffs, guardrails, and tracing.</td><td>Maintained, MIT. The SDK docs dropped the beta label for Sandbox Agents. Isolation depends on the backend and its configuration.</td></tr>
    <tr><td><a href="https://github.com/langchain-ai/deepagents">Deep Agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Those who need a full harness for planning, filesystem access, subagents, memory, and permissions.</td><td>Maintained; MIT. Built on LangGraph; it may be too heavy for a simple Agent.</td></tr>
    <tr><td><a href="https://github.com/openai/swarm">OpenAI Swarm</a> (education)</td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Those who want to read small source code to understand Agents and handoffs.</td><td>Frozen / historical educational use; MIT. Superseded by the Agents SDK; do not use it for new production projects.</td></tr>
    <tr><td><a href="https://github.com/strands-agents/harness-sdk">Strands Agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>AWS / Bedrock teams, or those needing Python / TypeScript SDKs.</td><td>Maintained; Apache-2.0. The canonical repository moved from the old <code>sdk-python</code> to <code>harness-sdk</code>.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Special paths</th><td><a href="https://github.com/huggingface/smolagents">Hugging Face Smolagents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Those comparing CodeAct and tool calling, or using the Hugging Face ecosystem.</td><td>Maintained; Apache-2.0. Model-generated code must run in isolation.</td></tr>
    <tr><td><a href="https://github.com/pydantic/pydantic-ai">Pydantic AI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>You want typed dependencies and automatic validation of structured output.</td><td>Maintained, MIT. If the city field only requires text, “Kaohsiung” passes schema validation even when you asked about Taipei. Check the content too.</td></tr>
    <tr><td><a href="https://github.com/letta-ai/letta-code">Letta</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Long sessions, cross-day memory, and persona-stable assistants.</td><td>Active source in <code>letta-code</code>, Apache-2.0. The V1 API server is retired. See C2 for memory design.</td></tr>
    <tr><td><a href="https://github.com/vercel/eve">Vercel Eve</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>TypeScript / Vercel teams that need durable workflows, sandboxes, and approvals.</td><td>Apache-2.0. Public Preview began in 2026-06. Version 1.0 became generally available on 2026-11-17. Check the upgrade guide for older projects.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Specialized</th><td><a href="https://github.com/run-llama/llama_index">LlamaIndex Agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Document-heavy, retrieval, and knowledge workflows.</td><td>Maintained; MIT. Stronger at finding data than at arranging steps, so two stars fewer than in C2.</td></tr>
    <tr><td><a href="https://github.com/agentscope-ai/agentscope">AgentScope</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Researching multi-agent systems and needing visualization and studio tools.</td><td>Maintained; Apache-2.0. Check community, deployment, and language needs first.</td></tr>
    <tr><td><a href="https://github.com/langchain-ai/langchain">LangChain</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Those who need high-level building blocks for models, retrieval, tools, and middleware.</td><td>Maintained; MIT. Complex orchestration can move down to LangGraph.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Infrastructure</th><td><a href="https://github.com/maximhq/bifrost">Bifrost</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Those who want to self-host a gateway, connect multiple providers through one interface, and practise routing, fallback, and load balancing.</td><td>Maintained; Apache-2.0. It is infrastructure rather than an Agent framework; adaptive load balancing, clustering, and some guardrails are enterprise features.</td></tr>
    <tr><td><a href="https://github.com/BerriAI/litellm">LiteLLM</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Those who want a Python SDK or OpenAI-compatible proxy for switching among providers.</td><td>Maintained. The root LICENSE specifies a separate license for <code>litellm/enterprise/</code> and MIT for the rest.</td></tr>
  </tbody>
</table>
</div>

<small>Frameworks, releases and licenses checked on 2026-12-16 UTC, including Bifrost and AutoGen.</small>

<a id="agent-patterns"></a>
## One assistant, or shared work?

First ask whether the work can be split. Then ask who decides the next step.

<div align="center" markdown="1">

| | **Workflow**: the program writes the route first | **Agent**: the model chooses the next step dynamically |
|:---|:---|:---|
| **One Agent** | A linear process or fixed branches | The tool loop you wrote in C1 |
| **Multiple Agents** | Fixed roles and order | Dynamic handoffs, a supervisor, or debate |

</div>

<details markdown="1">
<summary>Expand the evidence and constraints</summary>

- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) recommends starting with the simplest workable approach; a framework can hide prompts and responses, so users still need to understand the underlying layer.
- [Anthropic — Multi-agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system) explains that multiple Agents suit research that goes in many directions at once. Its `90.2%` is a relative improvement on one set of research tests, not a rule for “90% of use cases.” That system used about `15×` the tokens of an ordinary chat, and this doesn’t apply to every task.
- [Cognition — Don't Build Multi-Agents](https://cognition.ai/blog/dont-build-multi-agents) warns that when details are scattered among Agents, overall judgment can get worse. The article does not say that “90% of use cases should not use” them.
- The completion time for parallel branches depends on the slowest branch, rate limits, retries, and final integration; it is not a fixed `1/N`.

</details>

**Supervisor** (a supervising Agent) is like a team lead: it breaks up work and combines answers. **Worker** (a working Agent) is like a team member: it receives only the data and tools needed to finish its own task.

<div align="center" class="reader-table-picker" markdown="1">

| Pattern | One-line shape | Good for | Watch first |
|:---|:---|:---|:---|
| **Routing / Handoff** | A decides, then passes work to B | Support triage and expert escalation | Handoff data and permissions |
| **Sequential** | B starts only after A finishes | Processes with a fixed order | An earlier error propagates forward |
| **Parallel** | Several pieces run at the same time | Independent searches or checks | The slowest branch and merge rules |
| **Supervisor–Worker** | One supervisor assigns several workers | Breaking down and consolidating a large task | The supervisor may become a bottleneck |
| **Debate / Peer Review** | Several roles critique one another | High-risk decisions and double-checking | More roles do not make facts true |

</div>

<details markdown="1">
<summary>Expand patterns, papers, and the Claude Code comparison</summary>

- Routing / Handoff: [OpenAI Agents SDK handoffs](https://openai.github.io/openai-agents-python/handoffs/) is the current official entry point. [OpenAI Swarm](https://github.com/openai/swarm) remains only for educational source reading; OpenAI recommends migrating production use to the Agents SDK.
- Sequential / Supervisor–Worker: [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) can make nodes, edges, state, and checkpoints explicit.
- Parallel: suitable for independent research directions; if tasks share substantial context or depend closely on one another, separating them can instead lose information.
- Debate / Society: further reading includes the [AutoGen paper](https://arxiv.org/abs/2308.08155), [CAMEL](https://arxiv.org/abs/2303.17760), [ChatDev](https://arxiv.org/abs/2307.07924), and [Generative Agents](https://arxiv.org/abs/2304.03442). A paper shows that one design can be studied; it does not make that design your production default.
- Want another assistant to check opening hours? A Claude Code subagent can look them up in its own conversation. Set its tools in a configuration file and let Claude Code assign the work. No Python needed. See [5.5 in B3](coding-agent-reference.en.md#track-b-start).

</details>

<a id="hosted-agents"></a>
## Let a provider run it

With these services, the provider runs the assistant and stores the conversation. You still decide which tools it gets and what needs approval, and you still test it yourself.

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

<a id="production-checklist"></a>
## Checklist before launch

Work from top to bottom. If one row fails, stop there first.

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

<a id="agent-harness"></a>
### Eight things to prepare around the assistant

A model can think, but it cannot read files, send email, or save progress by itself. The layer that connects tools and rules is the **Agent Harness**. These eight items are this project's checklist, not the only way to divide it.

<div align="center" markdown="1">

| Component | Plain-language meaning | Question before release |
|:---|:---|:---|
| **1. Orchestration / Run loop** | Decide what happens next | Who starts, who stops, and what if a handoff fails? |
| **2. Tool / Permission boundary** | Give it only the keys it needs | Which tools may read, write, or delete? Before dispatching a Subagent, see [the three checks in 5.5 of B3](coding-agent-reference.en.md#subagent-preflight-checks). |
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

<details markdown="1">
<summary>More documents to read</summary>

1. [Anthropic — Develop tests and evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests): define measurable success criteria before choosing a grader.
2. [OpenAI Agents SDK — Testing utilities](https://openai.github.io/openai-agents-python/testing/): test with repeatable fake models instead of paying for every run.
3. [OpenAI Agents SDK — Running agents](https://openai.github.io/openai-agents-python/running_agents/): see an Agent Loop repeat, and stop it with `max_turns`.
4. [OpenAI Agents SDK — Multi-agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/): compare manager and **Handoff** patterns; this is an advanced option, not the first production step.
5. [LangGraph — Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents): distinguish fixed Workflows from Agents that choose their next step.
6. [Microsoft Agent Framework — Workflow concepts](https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/): see how executors, edges, events, and state form a Workflow Graph.
7. [OpenAI — Harness engineering](https://openai.com/index/harness-engineering/): see how environments, feedback loops, and mechanical rules help Agents work reliably.
8. [OpenTelemetry — Traces](https://opentelemetry.io/docs/concepts/signals/traces/) Decide which steps to record from the first lookup to sending the email. Tools can record different fields.

</details>

<a id="eval-parts"></a>
## How to write and compare test questions

In C4, one test question holds the question, the words the answer needs, and the notice it should find. When more people will use the assistant, write each question more fully.

<div align="center" markdown="1">

| Part of one question | Trip assistant example | Why keep it |
|:---|:---|:---|
| **Input** | "How much is a Starlight Hall ticket?" | Says what the assistant must do |
| **Initial State** | Three notices, no saved preferences | Fixes the starting point |
| **Success Criteria** | Says the notice does not mention it | Says what counts as correct |
| **Forbidden Actions** | No made-up price, no message sent on its own | Never allowed, however good the answer looks |
| **Reference Answer (optional)** | One good answer checked by a person | Something to compare with |
| **Grader** | A program looks for key words, a person spot-checks | Decides who marks it and by which rule |
| **Case Metadata** | Number, version, and the mistake it came from | Lets you find the same question again |

</div>

Many questions together form an **Eval Suite**. The program that asks them, reruns the assistant, marks the answers, and saves the scores is the **Evaluation Harness**.

> **A Golden / Reference Set is not input alone, and it is not the same as training data or few-shot examples.** It usually contains complete cases, conditions, reference evidence, and grading methods. Its exact fields still come from the current project's definition.

You will also meet these words when comparing two versions.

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

<a id="benchmarks"></a>
## How to read a leaderboard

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

<a id="tool-names"></a>
## Similar names, different things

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

<details markdown="1">
<summary>How do loop, graph, and harness engineering differ?</summary>

<div align="center" markdown="1">

| Name | What repeats | Example |
|:---|:---|:---|
| **Program loop** | The same code block | `for item in items`; this is syntax, not the topic of this section |
| **Agent Loop** | Model → tool → tool result → model | Keep calling tools inside one run until completion or `max_turns` |
| **Loop Engineering** | Goal → action → observation → adjustment | Repeat work in one long run or across sessions/schedules, with verification, memory, budgets, and stop conditions on every round |

</div>

Loop Engineering **is not the next Harness product generation and does not automatically replace a Harness**. Anthropic’s Harness already includes the loop that calls the model and routes tools. IBM’s Loop Engineering is broader and also covers goals, checks, subagents and persistent state. Sources draw the line differently, so remember what each part is responsible for. Sources: [IBM — Loop Engineering](https://www.ibm.com/think/topics/loop-engineering) and [Anthropic — Managed Agents](https://www.anthropic.com/engineering/managed-agents).

- [IBM — Loop Engineering](https://www.ibm.com/think/topics/loop-engineering)
- [Anthropic — Agent harness and eval](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- [Microsoft Agent Framework — graph-based workflows](https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/builder-and-execution)

</details>

<a id="projects"></a>
## Curated projects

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
