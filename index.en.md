---
hide:
  - navigation
  - toc
---

<div class="aaz-landing" markdown="1">

<div class="aaz-start" markdown="1">

<div class="aaz-intro" markdown="1">

<div class="aaz-project-id" markdown="1">

[awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh){ .aaz-project }

</div>

# The AI Agent learning map

An **AI Agent** is an AI helper that works toward your goal by choosing what to do next and taking action. It adjusts based on what happens and stays within the permissions you give it.

<div class="aaz-start-actions" markdown="1">

[Do the first exercise](stages/00-foundations.en.md#first-local-exercise){ .aaz-primary }
[View the map](#course-map)

</div>
</div>

<a id="course-map"></a>

## Course map

<div class="aaz-map-foundation" markdown="1">

### Shared foundations

<ol class="aaz-map-stops" role="list">
<li><a href="stages/00-foundations.en.md"><span class="aaz-glyph aaz-glyph--setup" aria-hidden="true"></span><span><span class="aaz-map-number">0</span> Set up</span></a></li>
<li><a href="stages/01-llm-basics.en.md"><span class="aaz-glyph aaz-glyph--model" aria-hidden="true"></span><span><span class="aaz-map-number">1</span> LLM basics</span></a></li>
<li><a href="stages/02-prompt-engineering.en.md"><span class="aaz-glyph aaz-glyph--prompt" aria-hidden="true"></span><span><span class="aaz-map-number">2</span> Prompts</span></a></li>
</ol>

</div>

<div class="aaz-map-tracks" markdown="1">

## Pick a learning track

<div class="aaz-map-lane aaz-map-lane-a">
<a href="tracks/cli/A1-cli-intro.en.md" class="aaz-map-track">
  <span class="aaz-map-letter">Track A</span>
  <strong>Use an AI helper in the terminal</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="tracks/cli/A1-cli-intro.en.md" aria-label="A1 · Pick a CLI helper"><span class="aaz-glyph aaz-glyph--terminal" aria-hidden="true"></span><span>A1</span></a></li>
<li><a href="tracks/cli/A2-cli-workflow.en.md" aria-label="A2 · Build a reusable workflow"><span class="aaz-glyph aaz-glyph--workflow" aria-hidden="true"></span><span>A2</span></a></li>
<li><a href="stages/05-claude-code-ecosystem.en.md" class="aaz-map-shared" aria-label="5 · Claude Code ecosystem · Shared stop"><span class="aaz-glyph aaz-glyph--ecosystem" aria-hidden="true"></span><span>5</span></a></li>
<li><a href="tracks/cli/A3-cli-production.en.md" aria-label="A3 · Connect it to real work"><span class="aaz-glyph aaz-glyph--integrate" aria-hidden="true"></span><span>A3</span></a></li>
<li><a href="stages/08-agent-interfaces.en.md" class="aaz-map-shared" aria-label="8 · Agent interfaces · Shared stop"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span>8</span></a></li>
</ol>
</div>
<div class="aaz-map-lane aaz-map-lane-b">
<a href="stages/03-tool-use-and-hello-agent.en.md" class="aaz-map-track">
  <span class="aaz-map-letter">Track B</span>
  <strong>Build an agent of your own</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="stages/03-tool-use-and-hello-agent.en.md" aria-label="3 · Tool Use &amp; Your First Agent Loop"><span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span><span>3</span></a></li>
<li><a href="stages/04-agent-frameworks.en.md" aria-label="4 · Workflow Graphs &amp; Agent Frameworks"><span class="aaz-glyph aaz-glyph--branches" aria-hidden="true"></span><span>4</span></a></li>
<li><a href="stages/05-claude-code-ecosystem.en.md" class="aaz-map-shared" aria-label="5 · Claude Code ecosystem · Shared stop"><span class="aaz-glyph aaz-glyph--ecosystem" aria-hidden="true"></span><span>5</span></a></li>
<li><a href="stages/06-memory-rag.en.md" aria-label="6 · Memory and document retrieval"><span class="aaz-glyph aaz-glyph--memory" aria-hidden="true"></span><span>6</span></a></li>
<li><a href="stages/07-multi-agent-production.en.md" aria-label="7 · Agent Production Engineering"><span class="aaz-glyph aaz-glyph--launch" aria-hidden="true"></span><span>7</span></a></li>
<li><a href="stages/07.5-advanced-agentic-concepts.en.md" class="aaz-map-reading" aria-label="7.5 · Advanced concepts (optional) · Advanced reading"><span class="aaz-glyph aaz-glyph--reading" aria-hidden="true"></span><span>7.5</span></a></li>
<li><a href="stages/08-agent-interfaces.en.md" class="aaz-map-shared" aria-label="8 · Agent interfaces · Shared stop"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span>8</span></a></li>
</ol>
</div>

</div>

Stage 8 is recommended after A3. You can start the Track A capstone after A3. Stage 7.5 is advanced reading and is required for the Track B capstone. [See the capstone requirements](CAPSTONE.en.md)

[View the full illustration](resources/diagrams/banner.en.png)

</div>

<div class="aaz-definition-anchor"><a id="-first-what-is-an-ai-agent"></a></div>

## First: what is an AI Agent?

### What are some common types of AI agents?

Start with the work you want done. Here are four common uses, and one agent can do more than one.

<div class="reader-route-table aaz-agent-types" role="region" tabindex="0" aria-label="What are some common types of AI agents?" markdown="1">

| Common type | What can it help you do? |
| :--- | :--- |
| **Personal Agent** | Compare calendars and find a time when everyone can meet. |
| **Coding Agent** | Edit code and run tests to check the result. |
| **Research Agent** | Find information, check the sources, and summarize the main points. |
| **Business Workflow Agent** | Sort customer support requests and alert a person when something unusual comes up. |

</div>

### Ask a personal agent to find a meeting time

1. You say “Find a time when everyone can meet” and give the agent permission to read the relevant calendars.
2. If someone is busy on Tuesday afternoon, it looks for another time.
3. It shows you the time it found and waits for your approval before sending the invitation.

<details markdown="1">
<summary>Optional · How do chatbots, fixed workflows, and agents differ?</summary>

A **chatbot** can suggest edits. A **fixed workflow** checks things in steps set in advance. An **AI Agent** can choose the next step based on what happens. A chat window can also be the way you use an agent.

</details>

## Find a path that fits your work

<div class="aaz-role-links">
<ul role="list">
<li><a href="branches/for-researcher.en.md">
    <span class="aaz-glyph aaz-glyph--researcher" aria-hidden="true"></span> <span>Researchers</span>
  </a></li>
<li><a href="branches/for-developer.en.md">
    <span class="aaz-glyph aaz-glyph--developer" aria-hidden="true"></span> <span>Developers</span>
  </a></li>
<li><a href="branches/for-teacher.en.md">
    <span class="aaz-glyph aaz-glyph--teacher" aria-hidden="true"></span> <span>Teachers</span>
  </a></li>
<li><a href="branches/for-knowledge-worker.en.md">
    <span class="aaz-glyph aaz-glyph--knowledge-worker" aria-hidden="true"></span> <span>Knowledge workers</span>
  </a></li>
<li><a href="branches/for-everyday-users.en.md">
    <span class="aaz-glyph aaz-glyph--everyday-users" aria-hidden="true"></span> <span>Everyday users</span>
  </a></li>
</ul>
</div>

## Stage 0 through Stage 8, plus the Stage 7.5 reading stop

Both tracks use Stages 5 and 8. Stage 7.5 is optional advanced reading.

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="stages/00-foundations.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 0</span>
    <span class="aaz-route-title">Foundations</span>
    <span class="aaz-route-result">Read data with Python and save your work with Git.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/01-llm-basics.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 1</span>
    <span class="aaz-route-title">LLM basics</span>
    <span class="aaz-route-result">Understand language models and pick one to practice with.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/02-prompt-engineering.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 2</span>
    <span class="aaz-route-title">Prompt design</span>
    <span class="aaz-route-result">Describe what you want so the model can follow it.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>

<li><a href="stages/03-tool-use-and-hello-agent.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 3</span>
    <span class="aaz-route-title">Tool Use &amp; Your First Agent Loop</span>
    <span class="aaz-route-result">Build an AI helper that picks a tool and checks the result.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/04-agent-frameworks.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 4</span>
    <span class="aaz-route-title">Workflow Graphs &amp; Agent Frameworks</span>
    <span class="aaz-route-result">Send the program down different paths in different situations.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/05-claude-code-ecosystem.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 5</span>
    <span class="aaz-route-title">Claude Code ecosystem</span>
    <span class="aaz-route-result">Build a workflow with tools, skills, and delegated tasks.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/06-memory-rag.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 6</span>
    <span class="aaz-route-title">Memory and document retrieval</span>
    <span class="aaz-route-result">Help your agent find documents and remember useful information.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/07-multi-agent-production.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 7</span>
    <span class="aaz-route-title">Agent Production Engineering</span>
    <span class="aaz-route-result">Test the agent, understand errors, and stop or resume runs safely.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/07.5-advanced-agentic-concepts.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 7.5</span>
    <span class="aaz-route-title">Advanced concepts (optional)</span>
    <span class="aaz-route-result">Decide when your agent needs a more advanced design.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/08-agent-interfaces.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 8</span>
    <span class="aaz-route-title">Agent interfaces</span>
    <span class="aaz-route-result">Choose how people will use your agent.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

## AI tools and model providers

<ul class="aaz-brand-links" role="list">
<li><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="resources/ui/brands/claude.svg" alt="" width="24" height="24"> <strong>Anthropic · Claude Code</strong></a> · AI coding assistant for the terminal.</li>
<li><a href="https://antigravity.google/"><img class="aaz-brand-icon" src="resources/ui/brands/antigravity.svg" alt="" width="24" height="24"> <strong>Google Antigravity</strong></a> · AI platform for working with coding agents.</li>
<li><a href="https://openai.com/codex/"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" src="resources/ui/brands/openai.svg" alt="" width="24" height="24"></picture> <strong>OpenAI</strong></a> · Makes GPT models and the Codex coding assistant.</li>
<li><a href="https://www.deepseek.com/"><img class="aaz-brand-icon" src="resources/ui/brands/deepseek.svg" alt="" width="24" height="24"> <strong>DeepSeek</strong></a> · Language models you can call through an API.</li>
<li><a href="https://hermes-agent.nousresearch.com/docs/"><img class="aaz-brand-icon" src="resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24"> <strong>Hermes Agent</strong></a> · An AI assistant you can run locally.</li>
</ul>

[Project overview](README.en.md)

</div>
