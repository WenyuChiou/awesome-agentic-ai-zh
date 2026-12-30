# C3 — Arrange the workflow: Workflow Graphs & Agent Frameworks

> [繁體中文](./04-agent-frameworks.md) | [简体中文](./04-agent-frameworks.zh-Hans.md) | **English**

> [← C2 Look things up and remember preferences](06-memory-rag.en.md) · **Track C · Build your own agent** · [Next: Shared by B and C](harness-and-loop.en.md)

<a id="stage-4--workflow-graphs--agent-frameworks"></a>

In C1, your assistant looked up the temperature in Taipei. In C2, it looked up a museum’s opening hours. Now connect the two and ask it to write a short travel guide to the city.

It found an address but no opening hours. Should it keep looking or start writing? Who decides when to publish?

Sketch the steps. The assistant can decide what else to look up. The program must wait for your approval before publishing.

<!-- freshness: canonical=stages/04-agent-frameworks.md; verified_on=2026-12-16; scope=frameworks,releases,maintenance,licenses,security; max_age_days=90 -->

## 📌 Learning goals

- Draw the steps from looking up facts to drafting and waiting for approval.
- Decide when a few lines of code are enough and when a **framework** would help.
- Compare LangGraph, CrewAI, Smolagents, and Pydantic AI in five exercises.
- Explain when to divide the work, how to hand it off, and how to resume after a pause.

## 🧩 Eight core terms first

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">Question</th><th scope="col" nowrap="nowrap">Core term</th><th scope="col" nowrap="nowrap">Meaning</th><th scope="col" nowrap="nowrap">In this chapter</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">What’s the plan?</th><td><strong>Workflow / Workflow Graph</strong></td><td>A workflow is a sequence of steps. A graph maps them out.</td><td>Look up facts, draft the Taipei guide, then pause for approval. Each step is a <strong>node</strong>. An <strong>edge</strong> points to the next step.</td></tr>
<tr><td><strong>Framework</strong></td><td>A ready-made toolbox.</td><td>Use it to connect the lookup to the writing step and save progress.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Who does what?</th><td><strong>Agent</strong></td><td>An assistant that picks a next step based on the goal.</td><td>It can decide to search again. Your program controls whether it can publish.</td></tr>
<tr><td><strong>Orchestration</strong></td><td>An editor assigning work.</td><td>Decide who looks up facts, who writes, what they pass along, and where to resume if something fails.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">How do we pick up later?</th><td><strong>State</strong></td><td>Working notes for this task.</td><td>Keep the facts, the current draft, and your decision together.</td></tr>
<tr><td><strong>Checkpoint</strong></td><td>A saved copy of those notes.</td><td>Save the draft before pausing so the work can continue after your decision.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Who takes over?</th><td><strong>Handoff</strong></td><td>Pass a task to another assistant.</td><td>Give the writer only the facts and permissions it needs.</td></tr>
<tr><td><strong>Human-in-the-loop (HITL)</strong></td><td>A person makes the important decision.</td><td>Stop and ask before publishing. Without your approval, the draft stays put.</td></tr>
</tbody>
</table>
</div>

<a id="-first-separate-loop-framework-and-graph"></a>
## 🔁 First, separate loop, graph, and framework

<div align="center" class="reader-table-picker" markdown="1">

| Term | What do you need to decide? | In the Taipei guide |
|:---|:---|:---|
| **Agent Loop** | Do I need another search? | Check the result before deciding whether to continue |
| **Workflow Graph** | Which step comes next? | Pick a branch based on the current state. Draft if you have enough facts, otherwise search first |
| **Agent Framework** | What can I reuse? | Use built-in tools to save the draft and progress |
| **Loop Engineering** | When should I stop trying? | Stop and explain what’s missing |
| **Production orchestration** | What else matters when others use it? | In C4, set a budget, check the result, and monitor each step. Ask a person to approve publication. Recover after a lost connection without publishing twice. |

</div>

One round trip in C1 was `model → tool call → execute → tool result → model`. The lookup step in your graph can contain that whole loop.

Start with one Agent. If you split the work across assistants (**Multi-Agent**), plan their handoffs. You may also see the term **Graph Engineering**. Its meaning varies.

<a id="-start-with-this-choice-map"></a>
## 🗺️ One worker or shared work? Use this choice map

![Four boxes. Code picks the next step on the left, the agent picks it on the right. One worker in the top row, shared work in the bottom row. Start at the top-left single workflow and move right or down only when it falls short.](../resources/diagrams/agent-framework-choice-map.en.png)

**Do you need separate agents to research and write?** For a Taipei guide, try the top-left workflow if the steps are fixed. If one agent decides when to look again, see the top right. The bottom row shows how to split the work.

<a id="-entry-conditions"></a>
## 🚪 Entry requirements

- You finished Exercises 1–3 in [C1](03-tool-use-and-hello-agent.en.md) and can explain why one lookup succeeded and another was blocked.
- You finished [C2](06-memory-rag.en.md) and know that notices need a fresh lookup, while preferences can be remembered.

The first exercise does not use `async` or `await`. Save them for when your program needs to do other work while waiting for data.

<details markdown="1">
<summary>⏱ Expand time, environment, and budget</summary>

- Suggested time: `2–3 weeks`, about `10–15 hours`. You do not need to read all 19 projects at once.
- Use Python `3.11`. Package versions can conflict, so create a separate environment in each exercise folder. Exercise 1 specifies CrewAI `>=1.15,<2.0`.
- Local version: Ollama exercises have no API charge; your hardware, electricity, and download time still cost something.
- Cloud version: Claude Haiku 4.5, for comparison. At the [standard rates](https://platform.claude.com/docs/en/about-claude/pricing) checked on 2026-12-22, each request costs `input tokens ÷ 1,000,000 × $1 + output tokens ÷ 1,000,000 × $5`. An exercise can send multiple requests. Add up all requests across the five exercises to estimate the chapter total.

</details>

## 📚 Required reading

As you read the first article, ask where the Taipei guide needs the model’s judgment. After items 2 and 3, choose one quickstart from item 4.

1. [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents): first distinguish a workflow from an agent, and understand why you should start with the simplest approach.
2. [LangGraph — Workflows and Agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents): see how fixed and dynamic routes become graphs.
3. [OpenAI Agents SDK — Multi-agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/): compare manager-as-tools with handoffs.
4. Choose one Quickstart: [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) or [CrewAI](https://docs.crewai.com/); go deep on just one first.

Third-party rankings can offer a candidate list, but they cannot prove a version, license, availability, or which option is “best.” Use official documentation and your own evals for those questions.

<a id="-what-is-a-multi-agent-framework"></a>
<a id="-what-is-an-agent-framework"></a>
## <img class="course-symbol" src="../resources/ui/course/integrate.webp" width="28" height="28" align="absmiddle" alt=""> What is an agent framework?

For a single temperature lookup, stick with the code from C1. If you draft guides every day, a framework can save you from repeatedly writing the code to pause for approval and save progress. **Even one Agent can use a framework.**

<a id="two-dimensions-to-clarify-first-workflow-vs-agent--single-vs-multi"></a>
### Two dimensions to clarify first (workflow vs agent / single vs multi)

<div align="center" markdown="1">

| | **Workflow**: the program writes the route first | **Agent**: the model chooses the next step dynamically |
|:---|:---|:---|
| **One Agent** | A linear process or fixed branches | The tool loop you wrote in C1 |
| **Multiple Agents** | Fixed roles and order | Dynamic handoffs, a supervisor, or debate |

</div>

You can combine both approaches. Let the model judge whether you have enough information, then use a branch in code (a conditional edge) to pick the next step. Every route must pause for approval before publishing.

<a id="when-do-you-really-need-multi-agent-dont-force-it"></a>
### When do you **really** need multi-agent? (Don't force it)

Start with one Agent. Before you add more roles, ask yourself these questions.

- Can you split up the work and describe what each role will deliver?
- Which tools, permissions, or background information (context) does each role need? What confusion would you avoid by keeping them separate?
- Which tasks can run at the same time? Who will combine and check the results?
- When you test both setups on the same questions (an eval), do multiple Agents give more reliable results? Is the improvement worth the extra tokens, wait time, and debugging work?

If you’re unsure what you’d gain by splitting up the work, give one Agent the tools and context it needs and limit how many times the loop can run. That’s usually easier to test. Adding more Agents won’t necessarily make the results more accurate or faster.

<details markdown="1">
<summary>Expand the evidence and constraints</summary>

- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) recommends starting with the simplest workable approach; a framework can hide prompts and responses, so users still need to understand the underlying layer.
- [Anthropic — Multi-agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system) explains that multiple Agents suit research that goes in many directions at once. Its `90.2%` is a relative improvement on one set of research tests, not a rule for “90% of use cases.” That system used about `15×` the tokens of an ordinary chat, and this doesn’t apply to every task.
- [Cognition — Don't Build Multi-Agents](https://cognition.ai/blog/dont-build-multi-agents) warns that when details are scattered among Agents, overall judgment can get worse. The article does not say that “90% of use cases should not use” them.
- The completion time for parallel branches depends on the slowest branch, rate limits, retries, and final integration; it is not a fixed `1/N`.

</details>

### Five collaboration patterns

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
- Want another assistant to check opening hours? A Claude Code subagent can look them up in its own conversation. Set its tools in a configuration file and let Claude Code assign the work. No Python needed. See [5.5 in B3](../resources/coding-agent-reference.en.md#track-b-start).

</details>

### Choose a tool by need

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

## 🛠 Hands-on exercises

Open a terminal in the project folder, where you can see `README.md` and `examples`. The commands are the same on Windows, macOS and Linux. Paste a whole block to run the offline tests.

`uv` downloads Python 3.11 and gives each exercise its own environment. It leaves the `.venv` from C1 alone. The last line returns to the project folder, ready for the next block.

Once the tests pass, follow that exercise’s README to try the local version (Ollama). Check the README’s spending limit before trying the cloud version (Anthropic).

<a id="exercise-1-same-agent-two-frameworks"></a>
### Exercise 1: One task, two frameworks

**Start with a draft.** Use LangGraph and CrewAI to write a short guide from the same sample facts about Taipei. Run two offline tests first. One simulates a model asking a tool for facts. The other checks the task CrewAI assigns to its researcher. You’ll add approval in Exercise 3.

```bash
cd examples/stage-4/01-same-agent-two-frameworks
uv run --python 3.11 --with-requirements requirements.txt python test.py
uv run --python 3.11 --with-requirements requirements.txt python test_crewai.py
cd ../../..
```

Once you see `all pass` twice, [run both examples with local Ollama and compare their summaries](../examples/stage-4/01-same-agent-two-frameworks/README.en.md#local-comparison).

Budget: the local version has a `$0` API charge per run; the cloud version uses `$1 / $5` per million input / output tokens. If you run all five exercises once, this chapter's total is the sum of the five actual token costs.

<a id="exercise-2-multi-agent-role-assignment"></a>
### Exercise 2: One researches, one writes, one reviews

**Outcome** — The Researcher gathers facts, the Writer uses them to draft the text, and the Critic checks the facts and tone. You can explain what each hands off to the next. `all pass` means you’re done.

```bash
cd examples/stage-4/02-multi-agent-roles
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../../..
```

Budget: the local version has a `$0` API charge per run; the cloud version uses the same formula. More roles usually add prompts and calls, but there is no fixed multiplier, so record the actual tokens.

<a id="exercise-3-graph-based-workflow"></a>
### Exercise 3: Pause the draft until you approve it

**Add an approval step.** Use LangGraph to decide whether to look up facts, then pause after drafting.

The command below runs `test.py`. It simulates approval and rejection. If both tests pass, all you’ll see is `all pass`.

To see `PUBLISHED` (approved) and `REJECTED` (declined), run `starter.py` separately with Ollama. The example supplies both decisions automatically. It won’t wait for your input or publish anything.

```bash
cd examples/stage-4/03-graph-workflow
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../../..
```

Budget: the local version has a `$0` API charge per run; the cloud version is calculated from actual tokens. A checkpoint saves progress; it does not automatically lower model charges.

<a id="exercise-4-generated-code-actions-vs-json-tools"></a>
### Exercise 4: Let it write code, or only use tools?

With **CodeAct**, the model writes code to perform a task. This can help when the tools you have can’t do the job. Treat all model-generated code as untrusted. Run it only in a sandbox or another restricted environment. Never let it run unrestricted on the host.

**Outcome**: compare constrained CodeAct with a JSON tool call on the same problem, and explain which route is easier to validate. `all pass` means you’re done.

The offline test doesn’t need Docker. Running the local version does. If you’d rather not install it, pick another exercise for the self-check.

```bash
cd examples/stage-4/04-codeact-vs-json-tool
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../../..
```

Budget: the local version has a `$0` API charge per run; the cloud version is calculated from actual tokens. A sandbox, container, or managed execution environment may have additional charges.

<a id="exercise-5-schema-validated-agent-output"></a>
### Exercise 5: Reject an answer in the wrong format

The assistant returns an answer (`answer`), a confidence score (`confidence`) and sources (`sources`). A **type-safe** response uses the right kind of data for each field. The score must be a number. Pydantic also checks that it falls between 0 and 1.

**How can you tell the check works?** In [`test.py`](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/examples/stage-4/05-typed-agent/test.py), look for the case where `confidence` is `1.1`. If the test run ends with `all pass`, the program rejected that value as expected. You still need to check the answer against the sources.

```bash
cd examples/stage-4/05-typed-agent
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../../..
```

Budget: the local version has a `$0` API charge per run; the cloud version is calculated from actual tokens. Retries after schema-validation failure also incur token costs.

<details markdown="1">
<summary>Expand both versions and debugging entry points</summary>

Every folder has a trilingual README, `starter.py`, `starter_anthropic.py`, `test.py`, and `test_anthropic.py`. Install its requirements first and then run the mock test; after it succeeds, follow the README to start a real model:

1. [Exercise 1 README](../examples/stage-4/01-same-agent-two-frameworks/README.en.md)
2. [Exercise 2 README](../examples/stage-4/02-multi-agent-roles/README.en.md)
3. [Exercise 3 README](../examples/stage-4/03-graph-workflow/README.en.md)
4. [Exercise 4 README](../examples/stage-4/04-codeact-vs-json-tool/README.en.md)
5. [Exercise 5 README](../examples/stage-4/05-typed-agent/README.en.md)

Can’t find `uv`? Install it with the [setup guide](../resources/setup-guide.en.md#install-python), then close the terminal and open it again.

</details>

<a id="-recommended-mini-project-a-human-checked-research-summary-workflow"></a>

## 🎒 Recommended mini-project: a Taipei travel guide with approval before publication

Write a short Taipei guide using the sample data and cite the sources. Try one assistant first, then split research and writing between two assistants. Can you trace every sentence back to its source?

**Check the result.** A rejection must block publication. Only approval lets it proceed. Exercise 3 keeps checkpoints in memory. To resume after closing the program, save progress to a file or database.

**Set permissions first.** Let the research helper read only the chosen sources. The program only enables publishing after a person checks the content and destination. Read [Agent Safety Basics](../resources/agent-security.en.md), then test whether the simulated workflow waits for approval in C4.

## 🎯 Curated projects

What makes Exercise 3 return `REJECTED`? Try tracing a different decision. Find `route_email` in [Hugging Face’s email example](https://huggingface.co/learn/agents-course/en/unit2/langgraph/first_graph) and see where spam goes.

To change a rule yourself, explore [LangGraph](https://github.com/langchain-ai/langgraph) ⭐⭐⭐⭐⭐. Stars indicate reading priority.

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

<a id="-self-check-before-stage-5"></a>
## ✅ Self-check before you move on

- [ ] I can distinguish an Agent Loop, an Agent framework, a Workflow Graph, and a multi-agent system instead of treating them as the same thing.
- [ ] I can compare one assistant with two on the same guide and explain whether splitting the work helped.
- [ ] I know what to record (State), where to save progress (Checkpoint), who takes over (Handoff) and when to ask a person (HITL).
- [ ] I have run the offline tests for all five exercises and completed the local version of at least one.
- [ ] I know to isolate code generated by CodeAct. Even type-safe output can list the wrong opening hours.

Who decides what happens next? If you’re unsure, revisit the diagram. You can skip rereading the 19-row table.

Who checks the workflow? When should it stop retrying? Before C4, take both shared lessons. First [set limits](harness-and-loop.en.md), then [get a second assistant to check the work](review-and-trim.en.md).

<details markdown="1">
<summary>💡 Want to go another way?</summary>

- To split up research with a ready-made assistant (optional), see [5.5 in B3](../resources/coding-agent-reference.en.md#track-b-start).
- To learn about long-term memory, go back to [C2](06-memory-rag.en.md).
- To put multi-agent systems into production and add evals and observability, go to [C4](07-multi-agent-production.en.md).
- To see more frontier harnesses, dynamic workflows, and failure research, read the optional [Advanced design](07.5-advanced-agentic-concepts.en.md) page.
- To let an Agent operate a browser, computer, or sandbox, go to the [optional chapter](08-agent-interfaces.en.md).

</details>
