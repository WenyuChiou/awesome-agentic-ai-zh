# Glossary

> [繁體中文](./glossary.md) | [简体中文](./glossary.zh-Hans.md) | **English**

When you come across an unfamiliar term, look it up here and then return to your exercise.

## ⚡ Start with these 12 terms

- [**Prompt**](#prompt) — The instructions you give a model. You can include data, examples and limits along with the task.
- [**Token**](#token) — a small unit a model uses to split input; usage limits and billing often count it.
- [**Context Window**](#context-window) — the information space a model can consider together in one call.
- [**Agent**](#agent) — An AI system that chooses the next step toward your goal and acts within its rules and permissions.
- [**Tool Use**](#tool-use--function-calling) — the model requests a tool, but the program checks and executes it.
- [**Agent Loop**](#agent-loop) — the running cycle of deciding, acting, and observing until completion or a stop condition.
- [**RAG** (Retrieval-Augmented Generation)](#rag-retrieval-augmented-generation) — retrieve evidence first, then give that evidence to the model for an answer.
- [**Memory**](#memory--two-orthogonal-classification-axes) — save information that will matter later, then read it back when needed.
- [**MCP** (Model Context Protocol)](#mcp-model-context-protocol) — an open protocol for connecting AI applications to tools and data in a shared way.
- [**Eval**](#eval) — fixed cases and success rules that show whether a change really improved the system.
- [**Agent Harness**](#agent-harness) — the system around a model that manages tools, permissions, state, records, and stopping.
- [**Workflow Graph**](#workflow-graph) — nodes and edges that make steps, branches, and shared state explicit.

## 🧭 Separate five tool identities first

One screen may contain a model, a Router, and an Agent at the same time. Ask what job each product performs before comparing their names.

<table align="center">
<thead>
<tr><th scope="col">Identity</th><th scope="col">Plain-language job</th><th scope="col">Example and boundary</th></tr>
</thead>
<tbody>
<tr><td><strong>Model Provider / API (Application Programming Interface)</strong></td><td>The model company's service entrance.</td><td><a href="https://platform.claude.com/docs/en/api/overview">Anthropic API</a>; it returns model output but is not an Agent that edits files.</td></tr>
<tr><td><strong>LLM (Large Language Model) Router</strong></td><td>An LLM reads and writes language; the router forwards requests to providers.</td><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a>; it is neither a model nor a coding agent.</td></tr>
<tr><td><strong>Model Runtime</strong></td><td>Loads and runs a model locally or as a service.</td><td><a href="https://docs.ollama.com/api/introduction">Ollama</a>; it exposes a model API but does not edit a project by itself.</td></tr>
<tr><td><strong>Coding Agent / Harness</strong></td><td>Reads files, edits files, runs commands, and reports results.</td><td><a href="https://opencode.ai/docs">OpenCode</a> and <a href="https://github.com/earendil-works/pi">Pi</a>; the model inside can be changed.</td></tr>
<tr><td><strong>Agent Framework</strong></td><td>Helps developers combine Agents, tools, state, and workflows.</td><td><a href="https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/">Microsoft Agent Framework</a>; it is a toolkit, not a model.</td></tr>
</tbody>
</table>

<details markdown="1">
<summary>Maintainers: fixed project terminology (37 terms)</summary>

This table keeps names consistent across Stages. General readers do not need to memorize it first.

<table align="center">
<thead>
<tr><th scope="col">Group</th><th scope="col">English term</th><th scope="col">Project meaning</th><th scope="col">Main Stage</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Input and information</th><td>Prompt Engineering</td><td>Prompt design</td><td>Stage 2</td></tr>
<tr><td>Context Engineering</td><td>Context management</td><td>C2 / C4</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="17" align="center" valign="middle">Agent execution</th><td>Agent Production Engineering</td><td>Making Agents dependable</td><td>C4</td></tr>
<tr><td>Harness Engineering</td><td>Agent execution-system design</td><td>B and C / C4</td></tr>
<tr><td>Loop Engineering</td><td>Agent loop design</td><td>B and C / C4</td></tr>
<tr><td>Graph Engineering</td><td>Workflow Graph engineering</td><td>C3 / C4</td></tr>
<tr><td>Tool Use</td><td>Using tools</td><td>C1</td></tr>
<tr><td>Function Calling</td><td>Function / tool calling</td><td>C1</td></tr>
<tr><td>Tool Schema</td><td>Tool input rules</td><td>C1</td></tr>
<tr><td>Tool Call</td><td>Tool request</td><td>C1</td></tr>
<tr><td>Tool Result</td><td>Tool result</td><td>C1</td></tr>
<tr><td>Structured Output</td><td>Machine-readable output</td><td>C1</td></tr>
<tr><td>Agent Loop</td><td>Agent execution loop</td><td>C1</td></tr>
<tr><td>Framework</td><td>Toolkit</td><td>C3</td></tr>
<tr><td>Orchestration</td><td>Coordination and scheduling</td><td>C3 / C4</td></tr>
<tr><td>Handoff</td><td>Task handoff</td><td>C4</td></tr>
<tr><td>Supervisor / Worker</td><td>Coordinator / executor</td><td>C4</td></tr>
<tr><td>Runtime</td><td>Execution layer</td><td>C4</td></tr>
<tr><td>Scaffolding</td><td>Supporting structure</td><td>C4</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="9" align="center" valign="middle">Quality and production</th><td>Observability</td><td>Inspectable operation records</td><td>C4</td></tr>
<tr><td>Telemetry</td><td>Runtime records</td><td>C4</td></tr>
<tr><td>Eval</td><td>Outcome evaluation</td><td>C4</td></tr>
<tr><td>Evaluation Harness</td><td>Evaluation system</td><td>C4</td></tr>
<tr><td>Production</td><td>Dependable use / going live</td><td>C4</td></tr>
<tr><td>Production-grade</td><td>Dependable over time</td><td>C4</td></tr>
<tr><td>Deployment</td><td>Deployment</td><td>C4</td></tr>
<tr><td>Cost Tracking</td><td>Cost tracking</td><td>C4</td></tr>
<tr><td>Latency</td><td>Waiting time</td><td>C4</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Retrieval and models</th><td>Vector DB</td><td>Vector database</td><td>C2</td></tr>
<tr><td>Retrieval</td><td>Retrieval</td><td>C2</td></tr>
<tr><td>Reranking</td><td>Reordering candidates</td><td>C2</td></tr>
<tr><td>Long Context</td><td>Long context</td><td>C2</td></tr>
<tr><td>Fine-tuning</td><td>Adjusting model weights</td><td>C2</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Interfaces</th><td>Agent Interfaces</td><td>Ways an Agent acts</td><td>Optional chapter</td></tr>
<tr><td>Code Sandbox</td><td>Isolated code environment</td><td>Optional chapter</td></tr>
<tr><td>Cold Start</td><td>Startup delay</td><td>Optional chapter</td></tr>
<tr><td>Reward Hacking</td><td>Gaming the score</td><td>C4 / Optional chapter</td></tr>
</tbody>
</table>

</details>

## 📚 Look up terms by topic

The sections below are not a new reading order. Jump to the term you just met.

## 1. Basic concepts

### LLM (Large Language Model)

An **LLM** is a model that generates content from input and learned patterns. It can request a tool, but an outside program reads the file, uses the network, or sends the message.

📍 Details: [Stage 1](../stages/01-llm-basics.en.md)

### Model Provider / Provider API

A **Model Provider / Provider API** is the service entrance to a model company. Your program sends messages, the provider returns results and bills according to its plan; it is not a coding agent.

### LLM Router / API Router

An **LLM Router / API Router** works like a switchboard: one API can forward requests to different models or backends. It chooses a route; it does not become the model or the Agent.

### Model Runtime

A **Model Runtime** loads a model and exposes an inference API. Ollama, llama.cpp, and [MLX LM](https://github.com/ml-explore/mlx-lm) fit this identity; a separate Agent or application is still needed to read files or run commands. MLX itself is an array framework; MLX LM is the package meant here for running LLMs with MLX.

### Token

A **Token** is a small unit used when a model splits text or other input. Each model splits differently, so count with the tool for the model you use.

📍 Details: [Stage 1](../stages/01-llm-basics.en.md)

### Context Window

A **Context Window** is the token space a model can consider in one call. A larger space does not make every part equally important; include what the task needs, then check [Stage 1](../stages/01-llm-basics.en.md) for current official limits.

### Temperature

**Temperature** sets how adventurous the word choice is. Low values favor the likeliest tokens, and high values let other wording through. A low value doesn’t guarantee a right answer.

### Top-K

**Top-K** keeps only the K likeliest tokens. With K set to 3, the model picks from the top three.

### Top-P

**Top-P** adds up tokens from the likeliest down, stops at a set share, and picks from the ones it kept.

📍 All three settings: [Stage 1](../stages/01-llm-basics.en.md)

### Prompt

A **Prompt** tells the model what to do. It can include instructions, input data, background, examples, success criteria and an output format. **Prompt Engineering** involves designing those instructions and testing how well they work through evaluation (Eval).

📍 Details: [Stage 2](../stages/02-prompt-engineering.en.md)

### Zero-shot / One-shot / Few-shot

These names only count how many demonstrations appear in the Prompt:

- **Zero-shot**: give no demonstration; state the task directly.
- **One-shot**: give one example input and answer first.
- **Few-shot**: give a small set of examples to show format or boundaries.

More examples are not automatically better. Compare them with the same Eval.

### Chain-of-Thought (CoT)

**Chain-of-Thought (CoT)** asks a model to work through intermediate steps before answering. The original research is [Few-shot CoT](https://arxiv.org/abs/2201.11903) and [Zero-shot CoT](https://arxiv.org/abs/2205.11916). In everyday use, ask for short reasons you can check.

## Model training and adaptation

### Pre-training

**Pre-training** uses large amounts of data to teach a model general patterns. It changes model weights and produces a Base Model that can be adapted later.

### Post-training

**Post-training** is the training stage after a Base Model is complete. It uses demonstrations, preferences, or feedback to help the model follow instructions and complete tasks safely.

### Inference

**Inference** is when a trained model receives this input and produces this result. It uses the model; it does not retrain it.

### Fine-tuning

**Fine-tuning** continues changing model weights with smaller, specialized data. It suits repeated behavior or formats; facts that change daily usually belong in RAG or tools.

### SFT (Supervised Fine-Tuning)

**SFT** gives the model good inputs and answers to imitate. It is a common Post-training method and changes model weights.

### DPO (Direct Preference Optimization)

**DPO** teaches preferences from pairs of better and worse answers. It needs trustworthy preference data and changes weights.

### RLHF / RL

**RLHF** (Reinforcement Learning from Human Feedback)/RL (Reinforcement Learning) trains a model with human or rule-based feedback. Poorly designed feedback can teach the model to exploit the score, so an independent Eval is still needed.

### GRPO

**GRPO** (Group Relative Policy Optimization) compares several answers to the same question, then updates the model from their relative results. It is one Post-training method.

### PEFT / LoRA

**PEFT** (Parameter-Efficient Fine-Tuning) is a group of methods that trains fewer parameters; **LoRA** (Low-Rank Adaptation) freezes the original weights and trains added low-rank matrices. They reduce the parameters that must be updated, but still need data and Eval.

### Distillation

**Distillation** teaches a smaller Student Model from a larger Teacher Model. It often aims to shrink a model or lower inference cost; test the result on your own task.

📍 Optional guide: [Model training and adaptation guide](model-training-guide.en.md)

<a id="2-agent--tool-use"></a>
## 2. Agents and tool use

### Agent

An **Agent** is an AI system that can decide what to do next and take action toward a person's goal. Once a person gives it a goal, it reads the current state, decides the next step, uses tools when needed, then, based on the result, continues, corrects course, stops, or hands control back to the person. It can do work automatically on a person's behalf, but only within clear rules and permissions.

A one-shot chatbot or a fixed script with every step hard-coded in advance is not necessarily an Agent. The key is whether the AI decides how to achieve the goal based on the current state while it runs. This boundary follows <a href="https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/">OpenAI's practical guide to building agents</a> and <a href="https://www.anthropic.com/engineering/building-effective-agents">Anthropic's explanation of effective agents</a>.

### Personal Agent

A **Personal Agent** is a ready-made assistant for daily life and work, such as Meta Muse or Grok Bot. You give it a job from your phone or a web page. It looks things up and writes drafts with the accounts you connect. It should ask before it sends or pays for anything.

📍 Details: <a href="../branches/for-everyday-users.en.md">Track A</a>

### Coding Agent

A **Coding Agent** is an assistant that works on files, such as Claude Code or Codex. It reads files, edits them and runs commands in the folder you choose. You look at the diff, then decide whether to keep the change.

📍 Details: <a href="../tracks/cli/A1-cli-intro.en.md">Track B</a>

### Agentic Workflow

An **Agentic Workflow** is a process you design yourself, where AI decides some of the steps. You choose which steps are fixed, which ones the model handles, and where it stops to ask a person.

📍 Details: <a href="../stages/03-tool-use-and-hello-agent.en.md">Track C</a>

### Tool Use / Function Calling

**Tool Use / Function Calling** lets a model produce a structured tool request. The model only says what it wants to call; your program must still validate the tool name, arguments, and permissions before execution.

📍 Details: [C1](../stages/03-tool-use-and-hello-agent.en.md)

### Tool Schema

A **Tool Schema** lists a tool’s name, purpose, input types and required fields. A weather tool may require a city and allow a choice of units. Valid inputs can still be false or unsafe.

### Tool Call

A **Tool Call** contains the tool name and arguments requested by a model. Treat it as untrusted input: validate it before executing, rejecting, or asking a person for approval.

### Tool Result

A **Tool Result** is what the program returns to the model after running a tool. Success, failure, and the original call ID must line up so the model knows what happened.

### ReAct (Reasoning + Acting)

**ReAct** alternates observable Actions and Observations so a model can choose the next step from new evidence. It comes from the [ReAct paper](https://arxiv.org/abs/2210.03629); implementations still need step limits, tool permissions, and stop conditions.

### Structured Output

**Structured Output** requires output to follow a JSON Schema or type. It makes parsing dependable, but valid structure does not make the contents true; values, sources, and business rules still need checks.

### Agent Loop

An **Agent Loop** is the cycle that actually runs: the model chooses an action, the program executes it, the model reads the result, and then chooses again. It must stop on completion, error, timeout, budget limits, or maximum steps.

### Workflow Graph

A **Workflow Graph** uses nodes, edges, branches, and state to make a route explicit. A node may contain an Agent Loop, ordinary code, a tool, or human approval; not every Agent needs this shape.

📍 Details: [C3](../stages/04-agent-frameworks.en.md)

### Self-Refine (basic reflection / no memory)

**Self-Refine** asks a model to produce an answer, use feedback, and revise one or more times. The original method is in the [Self-Refine paper](https://arxiv.org/abs/2303.17651); without an outside check and stop rule, repeated rewriting can remain wrong.

<a id="3-memory--retrieval--rag"></a>
## 3. Memory, retrieval, and RAG

<a id="memory--two-orthogonal-classification-axes" name="user-content-memory--two-orthogonal-classification-axes"></a>

### Memory — How long should it last? What should it store?

**Memory** lets an assistant save and recall information. Short-term memory may last one chat. Long-term memory can span chats.

A museum lookup is an event (episodic), a preference for brief answers is a fact (semantic), and checking the notice before confirming the time is a routine (procedural). Each can have its own retention period.

### RAG (Retrieval-Augmented Generation)

**RAG** means retrieving evidence before asking a model to answer from it. The original method appears in the [RAG paper](https://arxiv.org/abs/2005.11401). It does not guarantee correctness; data quality, retrieval, citations, and answer faithfulness still need tests.

📍 Details: [C2](../stages/06-memory-rag.en.md)

### Reflexion (full reflection / episodic memory)

**Reflexion** stores earlier attempts, feedback, and reflections as episodic memory for later attempts. It adds memory across attempts to the basic Self-Refine idea; see the [Reflexion paper](https://arxiv.org/abs/2303.11366).

### Embedding

An **Embedding** turns the meaning of text or images into a list of numbers (a vector), so a system can tell which ones are close. Dense vectors look at meaning, sparse ones at keywords. Test with your own questions, not by vector size.

### Vector DB

A **Vector DB** stores vectors with the source of each passage (metadata) and finds passages with a similar meaning. It only finds them; chunking, querying, Reranking, and answering are other RAG steps.

### Semantic Search

**Semantic Search** finds content by similar meaning rather than only identical words. It helps with paraphrases, while names, IDs, and exact strings often still need keyword search.

### Chunking

**Chunking** divides a long document into smaller retrievable pieces. Test the split against document structure and real questions; no fixed size works for every dataset.

### Hybrid Search

**Hybrid Search** combines semantic-vector and keyword signals before merging results. It often balances similar meaning with exact-name matches.

### Reranking

**Reranking** uses another model or rule to inspect initial candidates and move the most relevant ones upward. It may improve quality, but it also adds latency and cost.

### Contextual Retrieval

**Contextual Retrieval** adds a short piece of document context to each chunk before indexing it. Anthropic's <a href="https://www.anthropic.com/engineering/contextual-retrieval">method description</a> evaluates contextual embeddings together with contextual BM25; measure the effect on your own data.

<a id="4-multi-agent"></a>
## 4. Several agents working together (Multi-Agent)

### Multi-Agent

**Multi-Agent** means two or more Agents divide or hand off work. Use it when roles, tools, permissions, or context truly need separation; adding more Agents does not automatically improve an answer.

### Handoff

A **Handoff** moves a task and the required context from one Agent to another. A good handoff states the goal, completed work, evidence, remaining work, and stopping conditions.

### A2A (Agent-to-Agent) Protocol

**A2A** is an open protocol that helps independent, potentially opaque Agents discover capabilities, exchange messages, and manage collaborative tasks. See the <a href="https://a2a-protocol.org/latest/specification/">official specification</a> for the current version.

<a id="5-claude-code-ecosystem" name="user-content-5-claude-code-ecosystem"></a>

## 5. Tools, connections, and skills

### Connector

A **Connector** links your assistant to another service, such as cloud notes. It sees nothing until you agree. Some products call it an App.

### Permission

A **Permission** decides what the assistant can see and change. Turn on only what this task needs, then turn it off.

### Approval

**Approval** means the assistant stops and waits for your OK. Use it before buying, sending or deleting.

### Rules

**Rules** tell the assistant what to do each time. Try adding “Use grams for ingredients” to custom instructions.

### Schedule

A **Schedule** runs a task at a set time, such as a grocery reminder every Thursday. Find out how to turn it off, too.

📍 All five terms: [Stage 3](../stages/tools-and-skills.en.md)

### MCP (Model Context Protocol)

Many connectors use **MCP** to link assistants to data and tools. A Server can offer **Prompts**, **Resources** and **Tools**. The Host and Client shape display, consent and transport. See the <a href="https://modelcontextprotocol.io/specification">current specification</a> for fields, transports and security rules.

📍 Start with [Stage 3](../stages/tools-and-skills.en.md). To set it up yourself: [5.2 in B3](coding-agent-reference.en.md#52--mcp-model-context-protocol--foundation)

### Project Instructions

**Project Instructions** are shared rules a tool reads for a project, such as purpose, prohibited actions, verification commands, and delivery format. File names and loading order vary by tool.

📍 Start: [B2](../tracks/cli/A2-cli-workflow.en.md)

### Skills / SKILL.md

A **Skill** gives an assistant steps to follow when needed. The [Agent Skills specification](https://agentskills.io/specification) requires `name` and `description` at the top of `SKILL.md` in the Skill folder. Check permissions, scripts and attachments before installing.

📍 Try [A3’s rescheduling email](../branches/for-everyday-users.en.md#make-a-skill) or the [Stage 3 example](../stages/tools-and-skills.en.md#step-card). Write `SKILL.md` in [B2](../tracks/cli/A2-cli-workflow.en.md).

### One-off Prompt

“Just show me lunch this time” is a **One-off Prompt**. In B2, “no reply doesn’t count as free” goes into the Project Instructions. After each change to the page, the `check-dinner` Skill checks it item by item.

### Plugin / Marketplace

A **Plugin** bundles Skills, commands, event triggers (hooks) or MCP settings. Find and install plugins in a **Marketplace**.

### Slash Command

A **Slash Command** begins with `/` and is supplied by an application. It may open a feature, setting, or reusable workflow; names and behavior come from the tool's current documentation.

### CLAUDE.md

**CLAUDE.md** is one project-instruction file Claude Code can read to learn how a project works. It is context for the model to follow, not an enforcement boundary that can block unsafe operations by itself.

### Hooks

**Hooks** run a fixed check or action when a selected event occurs. They work well for linting, logging, notifications, or blocking high-risk actions. For the available events, see the [Claude Code Hooks reference](https://code.claude.com/docs/en/hooks).

### Deep Agent

**Deep Agent** is not one formal cross-vendor standard. LangChain's <a href="https://github.com/langchain-ai/deepagents">deepagents</a> uses the label for an agent harness with planning, files, subagents, and context management; check which definition an author means.

### Subagent

A **Subagent** is an isolated worker that receives delegated work from a main Agent and usually has its own context. Current Claude Code configuration, inheritance, and permission boundaries are in the <a href="https://code.claude.com/docs/en/sub-agents">official documentation</a>; a Subagent still needs a clear task and verification.

📍 Learn: [B3 §5.5](coding-agent-reference.en.md#55--subagents-claude-codes-native-multi-agent-mechanism--2025-new-feature) · [Subagent cookbook](./subagent-cookbook.en.md) · [Advanced subagents](./subagent-advanced.en.md)

<a id="6-production--eval--cost"></a>
## 6. Going live: production, evals, and cost

### CI (Continuous Integration)

**CI** automatically runs fixed checks on a push or PR, such as tests, lint, and security scans. A green CI result only says the configured checks passed; it does not replace review or authorize deployment.

### Eval

An **Eval** compares a Prompt, model, or Agent with fixed inputs, success criteria, and records. Start with a small representative set and rerun the same cases before and after a change to compare quality, cost, and latency.

📍 Start: [Stage 2](../stages/02-prompt-engineering.en.md); Agent systems: [C4](../stages/07-multi-agent-production.en.md)

### Case/Task

An Eval **Case/Task** is one question on the exam: fixed input, test environment, and success criteria. Without a clear case, you cannot tell whether two runs tested the same thing.

### Suite

A **Suite** is a set of questions (cases) that run together and share a version. Record that version; otherwise, “90% this time” cannot be compared with an earlier score from different questions.

### Golden Set/Reference Set

A **Golden Set/Reference Set** contains human-reviewed cases that represent real work and their expected criteria. It checks the system and is not training data or Few-shot examples.

### Reference Solution/Criteria

**Reference Solution/Criteria** explains what success means. Agent tasks may have more than one good answer, so this can define required evidence, acceptable ranges, prohibited behavior, and a rubric instead of one exact text answer.

### Trial

A **Trial** is one complete execution of a case. Model output can change, so high-risk or unstable cases need multiple trials; one run is not proof of fixed capability.

### Grader

A **Grader** applies rules to a trial. Prefer a deterministic grader when code can check the result exactly. For fuzzy quality, a model or person may grade it, but keep the rubric, version, and original evidence.

### Baseline

A **Baseline** is the comparison point measured before a change. It must use the same case version, environment, trial count, and thresholds, or the before-and-after scores are not a fair comparison.

### Regression

A **Regression** is a decline beyond a predefined threshold relative to the baseline. It can affect quality, cost, safety, or reliability. Review multiple trials and failed cases before deciding whether to block a release.

### Holdout Set

A **Holdout Set** contains frozen cases that are not repeatedly used for tuning. Use development/reference cases while iterating; open the holdout only for a release candidate or final validation so the system is not shaped only around questions it has already seen.

### Observability

**Observability** leaves inspectable records of Agent steps, tools, state, timing, usage, and results. It works like a flight recorder; redact secrets, private data, and unnecessary Prompt content.

### Prompt Caching

**Prompt Caching** reuses a previously cached, byte-identical Prompt prefix to reduce repeated processing; similar but different content is a cache miss. Minimum length, retention, and price vary by provider, so check the <a href="https://platform.claude.com/docs/en/build-with-claude/prompt-caching">current caching documentation</a> and record actual usage.

### Streaming

**Streaming** sends small pieces as the model produces them instead of waiting for a complete answer. The interface reacts sooner, but the client must handle partial content, cancellation, errors, and incomplete tool calls.

### Batch API

A **Batch API** groups requests that do not need an immediate response. It suits offline classification, summaries, or Evals; completion time, limits, and discounts come from the provider's current documentation.

### Token Cost / Inference Cost

**Token Cost / Inference Cost** is the price of model inference. The smallest formula is input usage times input price plus output usage times output price; an Agent also adds every loop turn, tool service, and compute cost.

### Guardrails

**Guardrails** are rules that constrain inputs, outputs, and actions, such as schema validation, allowlists, permissions, and human approval. They reduce risk but do not replace least privilege, isolation, and testing.

### Prompt Injection

**Prompt Injection** hides malicious instructions in a page, document, or tool result to steer an Agent away from its task. Treat external content as untrusted data and use least privilege plus human review for high-risk actions.

### Lethal Trifecta

The **Lethal Trifecta** describes an Agent that can read private data, encounter untrusted content, and communicate outward at the same time; Prompt Injection may then exfiltrate data. <a href="https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/">Simon Willison</a> framed the concept. Break at least one dangerous path.

<a id="7-terms--buzzwords"></a>
## 7. Other terms and buzzwords you’ll hear

### CLI Agent

A **CLI Agent** reads files, edits them or runs commands in a terminal within your permissions. Examples include Claude Code, Codex, OpenCode, Pi and Aider. Gemini CLI targets enterprise Code Assist. Individuals can use Antigravity CLI.

### BYO API Key (Bring Your Own)

**BYO API Key** means a tool lets you supply your own model-provider key. This can make provider switching easier, but billing, permissions, storage, and revocation remain your responsibility.

### Local LLM / On-Device

**Local LLM / On-Device** means the model runs on your device or self-managed machine. The full workflow stays local only when its model, tools, data, and records do not call a cloud service elsewhere.

### Quantization

**Quantization** represents model weights at lower precision and often reduces memory and compute needs. Changes in speed, size, and quality depend on the model, format, and hardware, so measure them.

### Hallucination

A **Hallucination** is content that sounds plausible but lacks reliable support. Citations, RAG, tools, and Structured Output can help, but important facts still need sources or Evals.

### Frontier Model

A **Frontier Model** is among the most capable models of its time. Check the ID, price, context and availability in [Stage 1](../stages/01-llm-basics.en.md). Test replacements on the same tasks before retirement.

### Context Engineering

**Context Engineering** decides what information enters each model call, in what order, and when it should be removed or compressed. It works with Prompt Engineering rather than replacing it; see <a href="https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents">Anthropic's practical guide</a>.

### Agent Production Engineering

**Agent Production Engineering** is this roadmap's name for making an Agent dependable, safe and observable. It covers Harnesses, Loops, Workflow Graphs, Evals, Guardrails, cost, recovery, and human approval.

The learning order is [C1 Agent Loop](../stages/03-tool-use-and-hello-agent.en.md) → [C2 RAG and Memory](../stages/06-memory-rag.en.md) → [C3 Workflow Graph / Agent Framework](../stages/04-agent-frameworks.en.md) → [Harness and Loop, shared by B and C](../stages/harness-and-loop.en.md) → [C4 Agent Production Engineering](../stages/07-multi-agent-production.en.md). Prompt, Context, Harness, Loop and Graph work together. They are not five layers.

### Agent Harness

An **Agent Harness** is the execution system around a model. It connects tools and context and manages permissions, state, records, errors, and stop rules; the same Harness may contain an Agent Loop or sit inside a Workflow Graph node.

### Harness Engineering

**Harness Engineering** designs and improves an Agent Harness. OpenAI's <a href="https://openai.com/index/harness-engineering/">case study</a> emphasizes environments, knowledge, tests, and feedback.

### Loop Engineering

**Loop Engineering** designs how an Agent starts, acts repeatedly, checks work, saves progress, stops, or escalates to a person. See <a href="https://www.ibm.com/think/topics/loop-engineering">IBM’s explanation</a>.

An **Agent Loop** is the cycle that runs. **Loop Engineering** is the work of designing that cycle and its surrounding rules. It can use Harnesses, Hooks, Skills, Subagents, and Workflow Graphs instead of replacing them.

### Graph Engineering

**Graph Engineering** is an emerging label some authors use for Workflow Graph design, not a cross-vendor standard. The stable learning objects are nodes, edges, branches, state, and checkpoints; see the current [survey preprint](https://arxiv.org/abs/2608.21156) for one research use of the label.

Here, graph means an execution flow rather than the GraphRAG knowledge graph in C2.

<a id="8-agent-interfaces"></a>
## 8. Letting an agent use web pages and computers

### Computer Use

**Computer Use** lets a model look at a screenshot and propose mouse or keyboard actions. The Harness checks the rules first; only then does the executor, the program that clicks and types, act. If an API or a ready-made tool can do the job, try that first.

### Browser Use

**Browser Use** lets an Agent read data, find elements, fill forms, or move between pages. It may read the page structure (DOM), the Accessibility Tree, or screenshots; [browser-use](https://github.com/browser-use/browser-use) is one open-source implementation.

### Sandbox

A **Sandbox** limits what running code can see and do. Its real boundary depends on file, network, process, secret, CPU / memory, and lifecycle controls; using a container alone does not prove safety.

To compare Search / Fetch, Browser Use, Computer Use, and Sandboxes, return to [Operate web pages](../stages/08-agent-interfaces.en.md).

### microVM (micro Virtual Machine)

A **microVM** is a streamlined execution environment that still uses a virtual-machine isolation boundary. It is often used for untrusted code, but security still depends on images, networking, permissions, and host configuration.

### Firecracker

**Firecracker** is an open-source Virtual Machine Monitor that creates microVMs with KVM. It supplies isolation technology but does not automatically manage image updates, network policy, or tenant safety; see the <a href="https://github.com/firecracker-microvm/firecracker">official repository</a>.

### gVisor

**gVisor** places a userspace application kernel between an application and the host kernel, reducing direct exposure to host system calls. It is not a full virtual machine; use the [official documentation](https://gvisor.dev/docs/) for compatibility and performance tradeoffs.

## Cannot find a term?

- Go back to the chapter you were reading. Each important term should have a plain explanation where it first appears.
- If it is still missing, open an issue and include where the term appeared and which sentence was unclear.

<details markdown="1">
<summary>Sources and verification</summary>

Changeable product and protocol statements above use official documentation; research terms link to original papers. Current model, price, and Context tables live in Stage 1 instead of being copied here.

<small>Official links, product identities, and model lifecycle checked: 2026-12-16 UTC.</small>

<!-- freshness: canonical=resources/glossary.md; verified_on=2026-12-16; scope=protocols,product-identities,terminology,official-links,model-lifecycle; max_age_days=90 -->

</details>
