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

Learn to use an **AI Agent** or build your own with plain language and short exercises.

<div class="aaz-start-actions" markdown="1">

[<span class="aaz-glyph aaz-glyph--setup" aria-hidden="true"></span><span class="aaz-choice"><strong>A · Use an agent</strong> <span class="aaz-choice-task">Turn a message into a reminder with no code.</span></span><span class="aaz-map-arrow" aria-hidden="true">→</span>](branches/for-everyday-users.en.md#-first-exercise-turn-a-fictional-message-into-a-checkable-reminder){ .aaz-primary }
[<span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span><span class="aaz-choice"><strong>B · Build an agent</strong> <span class="aaz-choice-task">Start at Stage 3 and teach it to use a tool.</span></span><span class="aaz-map-arrow" aria-hidden="true">→</span>](stages/03-tool-use-and-hello-agent.en.md){ .aaz-build }

[View the map](#course-map)
[Plan a lesson](resources/study-plan.en.md)

</div>
</div>

## Course map

Stages 0–2 cover the basics. Choose A to practice in an app. Choose A1 to practice editing files. You can also [pick a role exercise](#role-exercises).

<div class="aaz-map-foundation" markdown="1">

### Shared foundations

<ol class="aaz-map-stops" role="list">
<li><a href="stages/00-foundations.en.md" target="_self"><span class="aaz-glyph aaz-glyph--setup" aria-hidden="true"></span><span><span class="aaz-map-number">0</span> Meet AI agents</span></a></li>
<li><a href="stages/01-llm-basics.en.md"><span class="aaz-glyph aaz-glyph--model" aria-hidden="true"></span><span><span class="aaz-map-number">1</span> Language models</span></a></li>
<li><a href="stages/02-prompt-engineering.en.md"><span class="aaz-glyph aaz-glyph--prompt" aria-hidden="true"></span><span><span class="aaz-map-number">2</span> Prompts</span></a></li>
</ol>

</div>

<div class="aaz-map-tracks" markdown="1">

## Pick a learning track

<div class="aaz-map-lane aaz-map-lane-a">
<a href="branches/for-everyday-users.en.md#reminder-practice" class="aaz-map-track">
  <span class="aaz-map-letter">Track A</span>
  <strong>Use an existing agent</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="tracks/cli/A1-cli-intro.en.md" aria-label="A1 · Edit one line and undo it"><span class="aaz-glyph aaz-glyph--terminal" aria-hidden="true"></span><span>A1</span></a></li>
<li><a href="tracks/cli/A2-cli-workflow.en.md" aria-label="A2 · Use one rule on two notices"><span class="aaz-glyph aaz-glyph--workflow" aria-hidden="true"></span><span>A2</span></a></li>
<li><a href="stages/05-claude-code-ecosystem.en.md" class="aaz-map-shared" aria-label="5 · Claude Code ecosystem · Shared stop"><span class="aaz-glyph aaz-glyph--ecosystem" aria-hidden="true"></span><span>5</span></a></li>
<li><a href="tracks/cli/A3-cli-production.en.md" aria-label="A3 · Connect it to real work"><span class="aaz-glyph aaz-glyph--integrate" aria-hidden="true"></span><span>A3</span></a></li>
<li><a href="stages/08-agent-interfaces.en.md" class="aaz-map-shared aaz-map-reading" aria-label="8 · Agent interfaces · Optional on Track A"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span>8</span></a></li>
</ol>
</div>
<div class="aaz-map-lane aaz-map-lane-b">
<a href="stages/03-tool-use-and-hello-agent.en.md" class="aaz-map-track">
  <span class="aaz-map-letter">Track B</span>
  <strong>Build your own agent</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="stages/03-tool-use-and-hello-agent.en.md" aria-label="3 · Tool Use &amp; Your First Agent Loop"><span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span><span>3</span></a></li>
<li><a href="stages/04-agent-frameworks.en.md" aria-label="4 · Workflow Graphs &amp; Agent Frameworks"><span class="aaz-glyph aaz-glyph--branches" aria-hidden="true"></span><span>4</span></a></li>
<li><a href="stages/05-claude-code-ecosystem.en.md#track-b-start" class="aaz-map-shared" aria-label="5 · Claude Code ecosystem · Shared stop"><span class="aaz-glyph aaz-glyph--ecosystem" aria-hidden="true"></span><span>5</span></a></li>
<li><a href="stages/06-memory-rag.en.md" aria-label="6 · Memory and document retrieval"><span class="aaz-glyph aaz-glyph--memory" aria-hidden="true"></span><span>6</span></a></li>
<li><a href="stages/07-multi-agent-production.en.md" aria-label="7 · Agent Production Engineering"><span class="aaz-glyph aaz-glyph--launch" aria-hidden="true"></span><span>7</span></a></li>
<li><a href="stages/07.5-advanced-agentic-concepts.en.md" class="aaz-map-reading" aria-label="7.5 · Advanced concepts (optional) · Advanced reading"><span class="aaz-glyph aaz-glyph--reading" aria-hidden="true"></span><span>7.5</span></a></li>
<li><a href="stages/08-agent-interfaces.en.md" class="aaz-map-shared" aria-label="8 · Agent interfaces · Track B core"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span>8</span></a></li>
</ol>
</div>

</div>

[View the full illustration](resources/diagrams/banner.en.png)

</div>

<div class="aaz-definition-anchor"><a id="-first-what-is-an-ai-agent"></a></div>

## First: what is an AI Agent?

An **AI Agent** works toward your goal in steps. It picks the next step and uses tools as needed. Each result tells it to keep going, try another approach or stop and ask you.

Rain ruins your park plans. The agent can check museum hours and prices. Even with permission to buy tickets, it should ask you first.

**New here?** [Meet AI agents in Stage 0](stages/00-foundations.en.md){ target="_self" }. Choose A for apps like [Meta Muse](https://muse.ai/) or B to design a workflow.

[Try a meal expense report](stages/00-foundations.en.md#expense-practice){ target="_self" }　Give the agent three meal costs. Check what you spent and what you can claim.

<div class="aaz-next-steps" markdown="1">

<div class="aaz-next-a" markdown="1">

**An app is enough for Track A.** A friend says “Poster due by Friday.” [Check the draft reminder](branches/for-everyday-users.en.md#reminder-practice). Does it flag the missing time? Is it unsent?

[Review calendar permissions](branches/for-everyday-users.en.md#agent-permissions), then [try one rule on two notices](tracks/cli/A2-cli-workflow.en.md#cli-5). If your app supports scheduling, try [recurring quote checks](examples/capstone/quotation-review/README.en.md#which-update-deserves-your-attention).

Want to edit one line and undo it? [Practice on a copy in A1](tracks/cli/A1-cli-intro.en.md) in a desktop app, editor or terminal.

[Track A · Use an assistant to compare quotes](CAPSTONE.en.md#track-a-project) after checking a reminder in the app. For the terminal path, pass the shared foundations, A1, A2, core Stage 5 and A3 checks first. Stage 8 is optional.

</div>

<div class="aaz-next-b" markdown="1">

**New to coding?** [Meet the tools](resources/first-python.en.md#developer-tools){ target="_self" }, then [run the Python example](resources/first-python.en.md#first-local-exercise){ target="_self" }.

[Track B · Build a quote comparison tool](CAPSTONE.en.md#track-b-project) after the core lessons from Stage 0 through Stage 8. Stage 7.5 is optional.

</div>

</div>

**Choose one track for your capstone.**

## Learning resources

See how others solve problems at work or at home with [**open-source projects**](stages/04-agent-frameworks.en.md#-curated-projects) and [**free courses**](resources/courses.en.md).

Read the learning goal. Try the example. Change one thing and try again. Look up unfamiliar terms in the [glossary](resources/glossary.en.md).

<a id="role-exercises"></a>

## What would you like to try first?

Try a task from your own work at any point.

<div class="aaz-role-links">
<ul role="list">
<li><a href="branches/for-researcher.en.md#-what-this-path-helps-you-do">
    <span class="aaz-glyph aaz-glyph--researcher" aria-hidden="true"></span>
    <span><strong>Researchers</strong> <span class="aaz-role-task">Check a claim in a literature review</span></span>
  </a></li>
<li><a href="branches/for-developer.en.md#-first-exercise-make-one-small-reversible-change">
    <span class="aaz-glyph aaz-glyph--developer" aria-hidden="true"></span>
    <span><strong>Developers</strong> <span class="aaz-role-task">Edit a line in the README and check what changed.</span></span>
  </a></li>
<li><a href="branches/for-teacher.en.md#-first-exercise-draft-a-classroom-activity-you-can-check">
    <span class="aaz-glyph aaz-glyph--teacher" aria-hidden="true"></span>
    <span><strong>Teachers</strong> <span class="aaz-role-task">Plan a 15-minute shadow experiment.</span></span>
  </a></li>
<li><a href="branches/for-knowledge-worker.en.md#-first-exercise-turn-meeting-notes-into-a-checkable-action-table">
    <span class="aaz-glyph aaz-glyph--knowledge-worker" aria-hidden="true"></span>
    <span><strong>Knowledge Workers</strong> <span class="aaz-role-task">Turn meeting notes into a to-do list.</span></span>
  </a></li>
<li><a href="branches/for-everyday-users.en.md#-first-exercise-turn-a-fictional-message-into-a-checkable-reminder">
    <span class="aaz-glyph aaz-glyph--everyday-users" aria-hidden="true"></span>
    <span><strong>Everyday Users</strong> <span class="aaz-role-task">Turn a message into a draft reminder.</span></span>
  </a></li>
</ul>
</div>

Compare the answer with the source. For example, if the meeting notes don’t say who owns a task, the assistant shouldn’t assign it to anyone.


<a id="stage-0-through-stage-8-plus-the-stage-75-reading-stop"></a>

## What will you do in Stages 0–8?

Learn to check information before connecting tools. Both tracks use Stage 5. On B, you can go straight from Stage 7 to Stage 8.

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="stages/00-foundations.en.md" target="_self" class="aaz-route-link">
    <span class="aaz-route-label">Stage 0</span>
    <span class="aaz-route-title">Meet AI agents</span>
    <span class="aaz-route-result">Is a personal agent an AI agent? See how it adjusts a trip and when it should ask you first.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/01-llm-basics.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 1</span>
    <span class="aaz-route-title">Language models</span>
    <span class="aaz-route-result">What’s the “brain” of an AI agent? Learn how a model answers and which facts need checking.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/02-prompt-engineering.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 2</span>
    <span class="aaz-route-title">Writing prompts</span>
    <span class="aaz-route-result">How do I explain what I need? Write a prompt for a trip to Tokyo. Check whether the itinerary fits your pace.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>

<li><a href="stages/03-tool-use-and-hello-agent.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 3</span>
    <span class="aaz-route-title">Tool Use &amp; Your First Agent Loop</span>
    <span class="aaz-route-result">Check the city and units against a practice response of 26°C.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/04-agent-frameworks.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 4</span>
    <span class="aaz-route-title">Workflow Graphs &amp; Agent Frameworks</span>
    <span class="aaz-route-result">Plan when to look up facts, draft and wait for approval.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/05-claude-code-ecosystem.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 5</span>
    <span class="aaz-route-title">Tools, rules and teamwork</span>
    <span class="aaz-route-result">A uses 5.1–5.4 to save a checklist. B uses 5.5–5.7 to split up research for a travel guide.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/06-memory-rag.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 6</span>
    <span class="aaz-route-title">Look up facts and remember preferences</span>
    <span class="aaz-route-result">Answer from a notice. Ask before saving preferences.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/07-multi-agent-production.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 7</span>
    <span class="aaz-route-title">Agent Production Engineering</span>
    <span class="aaz-route-result">Test results, trace errors, ask for approval and resume.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/07.5-advanced-agentic-concepts.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 7.5</span>
    <span class="aaz-route-title">Advanced design (optional)</span>
    <span class="aaz-route-result">Compare errors, time and cost before and after a change.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/08-agent-interfaces.en.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 8</span>
    <span class="aaz-route-title">Use a browser or desktop</span>
    <span class="aaz-route-result">Limit pages and actions. Verify the results in the log.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

## AI tools and model providers

<ul class="aaz-brand-links" role="list">
<li><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="resources/ui/brands/claude.svg" alt="" width="24" height="24"> <strong>Anthropic · Claude Code</strong></a> · Terminal coding assistant.</li>
<li><a href="https://antigravity.google/"><img class="aaz-brand-icon" src="resources/ui/brands/antigravity.svg" alt="" width="24" height="24"> <strong>Google Antigravity</strong></a> · AI coding workspace.</li>
<li><a href="https://openai.com/codex/"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" src="resources/ui/brands/openai.svg" alt="" width="24" height="24"></picture> <strong>OpenAI</strong></a> · GPT models and Codex.</li>
<li><a href="https://www.deepseek.com/"><img class="aaz-brand-icon" src="resources/ui/brands/deepseek.svg" alt="" width="24" height="24"> <strong>DeepSeek</strong></a> · Language models via API.</li>
<li><a href="https://hermes-agent.nousresearch.com/docs/"><img class="aaz-brand-icon" src="resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24"> <strong>Hermes Agent</strong></a> · Local AI assistant.</li>
<li><a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="24" height="24" /> <strong>Meta Muse</strong></a> · A personal assistant that connects to other apps.</li>
<li><a href="https://grok.com/product/bot"><img class="aaz-brand-icon" src="resources/ui/brands/grok-bot.png" alt="" width="24" height="24" /> <strong>Grok Bot</strong></a> · Agent for multi-step work.</li>
</ul>

[Project overview](README.en.md)

</div>
