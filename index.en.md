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

Use an **AI Agent**, edit with a **coding agent**, or build your own. Each track starts with a plain language exercise.

New here? [Check a meal claim in Stage 0](stages/00-foundations.en.md){ target="_self" } using just your phone.

<div class="aaz-start-actions" markdown="1">

[<span class="aaz-glyph aaz-glyph--everyday-users" aria-hidden="true"></span><span class="aaz-choice"><strong>A · Use a personal agent</strong> <span class="aaz-choice-task">Let a ready-made assistant write a reminder, no code.</span></span><span class="aaz-map-arrow" aria-hidden="true">→</span>](branches/for-everyday-users.en.md#reminder-practice){ .aaz-primary }
[<span class="aaz-glyph aaz-glyph--terminal" aria-hidden="true"></span><span class="aaz-choice"><strong>B · Use a coding agent</strong> <span class="aaz-choice-task">Ask an assistant that edits files to change one line.</span></span><span class="aaz-map-arrow" aria-hidden="true">→</span>](tracks/cli/A1-cli-intro.en.md){ .aaz-coding }
[<span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span><span class="aaz-choice"><strong>C · Build your own agent</strong> <span class="aaz-choice-task">Start at C1: write code that lets it check the temperature.</span></span><span class="aaz-map-arrow" aria-hidden="true">→</span>](stages/03-tool-use-and-hello-agent.en.md){ .aaz-build }

At 5–8 hours a week: A takes about 2 weeks, B 8–10 and C 16–22.

[View the map](#course-map)
[Practice with AI](resources/study-plan.en.md)

</div>
</div>

## Course map

Stages 0–3 are the shared foundation. Choose A to hand over small tasks on your phone, B to have an assistant edit files or write code, or C to build your own agent. You can also [pick a role exercise](#role-exercises).<a id="shared-foundations"></a>

<div class="aaz-map-foundation" markdown="1">

### Shared foundation

<ol class="aaz-map-stops" role="list">
<li><a href="stages/00-foundations.en.md" target="_self"><span class="aaz-glyph aaz-glyph--setup" aria-hidden="true"></span><span><span class="aaz-map-number">0</span> Meet AI agents</span></a></li>
<li><a href="stages/01-llm-basics.en.md"><span class="aaz-glyph aaz-glyph--model" aria-hidden="true"></span><span><span class="aaz-map-number">1</span> Language models</span></a></li>
<li><a href="stages/02-prompt-engineering.en.md"><span class="aaz-glyph aaz-glyph--prompt" aria-hidden="true"></span><span><span class="aaz-map-number">2</span> Prompts</span></a></li>
<li><a href="stages/tools-and-skills.en.md"><span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span><span><span class="aaz-map-number">3</span> Tools and skills</span></a></li>
</ol>

</div>

<div class="aaz-map-tracks" markdown="1">

## Pick a learning track

<div class="aaz-map-lane aaz-map-lane-a">
<a href="branches/for-everyday-users.en.md#reminder-practice" class="aaz-map-track">
  <span class="aaz-map-letter">Track A</span>
  <strong>Use a personal agent</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="branches/for-everyday-users.en.md#reminder-practice"><span class="aaz-glyph aaz-glyph--prompt" aria-hidden="true"></span><span><span class="aaz-map-number">A1</span> Hand over</span></a></li>
<li><a href="branches/for-everyday-users.en.md#agent-permissions"><span class="aaz-glyph aaz-glyph--key" aria-hidden="true"></span><span><span class="aaz-map-number">A2</span> Connect</span></a></li>
<li><a href="branches/for-everyday-users.en.md#make-a-skill"><span class="aaz-glyph aaz-glyph--reading" aria-hidden="true"></span><span><span class="aaz-map-number">A3</span> Skill</span></a></li>
<li><a href="branches/for-everyday-users.en.md#build-a-workflow"><span class="aaz-glyph aaz-glyph--workflow" aria-hidden="true"></span><span><span class="aaz-map-number">A4</span> Workflow</span></a></li>
<li><a href="stages/08-agent-interfaces.en.md" class="aaz-map-reading"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span><span class="aaz-map-number">Optional</span> Web pages</span></a></li>
</ol>
</div>
<div class="aaz-map-lane aaz-map-lane-b">
<a href="tracks/cli/A1-cli-intro.en.md" class="aaz-map-track">
  <span class="aaz-map-letter">Track B</span>
  <strong>Use a coding agent</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="tracks/cli/A1-cli-intro.en.md"><span class="aaz-glyph aaz-glyph--knowledge-worker" aria-hidden="true"></span><span><span class="aaz-map-number">B1</span> Change one line</span></a></li>
<li><a href="tracks/cli/code-and-test.en.md"><span class="aaz-glyph aaz-glyph--terminal" aria-hidden="true"></span><span><span class="aaz-map-number">B2</span> Run tests</span></a></li>
<li><a href="tracks/cli/A2-cli-workflow.en.md"><span class="aaz-glyph aaz-glyph--reading" aria-hidden="true"></span><span><span class="aaz-map-number">B3</span> Save rules</span></a></li>
<li><a href="stages/05-claude-code-ecosystem.en.md"><span class="aaz-glyph aaz-glyph--integrate" aria-hidden="true"></span><span><span class="aaz-map-number">B4</span> Connect a tool</span></a></li>
<li><a href="stages/harness-and-loop.en.md"><span class="aaz-glyph aaz-glyph--key" aria-hidden="true"></span><span><span class="aaz-map-number">B + C</span> Shared</span></a></li>
<li><a href="tracks/cli/A3-cli-production.en.md"><span class="aaz-glyph aaz-glyph--check" aria-hidden="true"></span><span><span class="aaz-map-number">B5</span> Request to merge</span></a></li>
<li><a href="stages/08-agent-interfaces.en.md" class="aaz-map-reading"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span><span class="aaz-map-number">Optional</span> Web pages</span></a></li>
</ol>
</div>
<div class="aaz-map-lane aaz-map-lane-c">
<a href="stages/03-tool-use-and-hello-agent.en.md" class="aaz-map-track">
  <span class="aaz-map-letter">Track C</span>
  <strong>Build your own agent</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="stages/03-tool-use-and-hello-agent.en.md"><span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span><span><span class="aaz-map-number">C1</span> Tools and the loop</span></a></li>
<li><a href="stages/06-memory-rag.en.md"><span class="aaz-glyph aaz-glyph--memory" aria-hidden="true"></span><span><span class="aaz-map-number">C2</span> Look up, remember</span></a></li>
<li><a href="stages/04-agent-frameworks.en.md"><span class="aaz-glyph aaz-glyph--branches" aria-hidden="true"></span><span><span class="aaz-map-number">C3</span> Arrange the workflow</span></a></li>
<li><a href="stages/harness-and-loop.en.md"><span class="aaz-glyph aaz-glyph--key" aria-hidden="true"></span><span><span class="aaz-map-number">B + C</span> Shared</span></a></li>
<li><a href="stages/07-multi-agent-production.en.md"><span class="aaz-glyph aaz-glyph--launch" aria-hidden="true"></span><span><span class="aaz-map-number">C4</span> Go live</span></a></li>
<li><a href="stages/08-agent-interfaces.en.md" class="aaz-map-reading"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span><span class="aaz-map-number">Optional</span> Web pages</span></a></li>
</ol>
</div>

</div>

[View the full illustration](resources/diagrams/banner.en.png)

</div>

<div class="aaz-definition-anchor"><a id="-first-what-is-an-ai-agent"></a></div>

## <img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> First: what is an AI agent?

An **AI Agent** uses tools to work toward a goal. From each result, it picks the next step. It can keep going, try another approach or stop and ask you.

Rain changed your plans? It can check museum hours and prices. With permission to buy tickets, it should still ask first.

**New here?** [Meet AI agents in Stage 0](stages/00-foundations.en.md){ target="_self" }. Choose A to use a **personal agent**, such as the <a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="20" height="20" align="absmiddle"> Meta Muse</a> app. Choose B to have a **coding agent** edit files or write code. Choose C to build your own agent and join its steps into an **agentic workflow**.

[Try a meal expense report](stages/00-foundations.en.md#expense-practice){ target="_self" }　Give the agent three meal costs. Check what you spent and what you can claim.

## <img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" align="absmiddle" alt=""> What comes first on each track?

See the first exercise on each track, and when you can start a capstone project.

<div class="aaz-next-steps" markdown="1">

<div class="aaz-next-a" markdown="1">

**An app is enough to finish Track A.** A friend invites you to dinner and wants a reply by Friday, but doesn’t say what time. [Check the draft reminder](branches/for-everyday-users.en.md#reminder-practice). Is the missing time marked “needs confirmation”? Is the message still unsent?

Next, [review calendar permissions](branches/for-everyday-users.en.md#agent-permissions), then [turn your dinner-planning steps into a Skill](branches/for-everyday-users.en.md#make-a-skill). Finally, [connect them into a workflow](branches/for-everyday-users.en.md#build-a-workflow), from reading the message to setting a reminder.

[Track A · Use an assistant to compare quotes](CAPSTONE.en.md#track-a-project)　You can start once you finish the reminder exercise. A computer is easier than a phone here.

</div>

<div class="aaz-next-b" markdown="1">

**Want an assistant to edit files?** [Fix the shopping list’s instructions in B1](tracks/cli/A1-cli-intro.en.md). Try changing one line, then undo it. A desktop app, an editor or a terminal all work.

[Track B · Use an assistant to compare quotes](CAPSTONE.en.md#track-a-project)　Pass the self-checks for the shared foundation, B1–B5 and the part shared by B and C first. Operate web pages is optional.

</div>

<div class="aaz-next-c" markdown="1">

**New to coding?** [Meet the tools](resources/first-python.en.md#developer-tools){ target="_self" }, then [run the Python example](resources/first-python.en.md#first-local-exercise){ target="_self" }.

[Track C · Build a price comparison tool](CAPSTONE.en.md#track-b-project)　You can start once you finish Stages 0–3, C1–C4 and the part shared by B and C. Advanced design and Operate web pages are optional.

</div>

</div>

**Choose one capstone project.**

## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> Learning resources

Look up a new word, or see how other people did it.

Explore [**open-source projects**](stages/04-agent-frameworks.en.md#-curated-projects) and [**free courses**](resources/courses.en.md).

Read the learning goal. Try the example. Change one thing and try again. Look up unfamiliar terms in the [glossary](resources/glossary.en.md).

To see how this map is put together and licensed, read the [project overview](README.en.md).

<a id="role-exercises"></a>

## <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> What would you like to try first?

Try a task from your own work at any point.

<div class="aaz-role-links">
<ul role="list">
<li><a href="branches/for-researcher.en.md#-what-this-path-helps-you-do">
    <span class="aaz-glyph aaz-glyph--researcher" aria-hidden="true"></span>
    <span><strong>Researchers</strong> <span class="aaz-role-task">Check a number in a literature review.</span></span>
  </a></li>
<li><a href="branches/for-developer.en.md#first-exercise">
    <span class="aaz-glyph aaz-glyph--developer" aria-hidden="true"></span>
    <span><strong>Developers</strong> <span class="aaz-role-task">Edit a line in the README and check what changed.</span></span>
  </a></li>
<li><a href="branches/for-teacher.en.md#first-exercise">
    <span class="aaz-glyph aaz-glyph--teacher" aria-hidden="true"></span>
    <span><strong>Teachers</strong> <span class="aaz-role-task">Plan a 15-minute shadow experiment.</span></span>
  </a></li>
<li><a href="branches/for-knowledge-worker.en.md#first-exercise">
    <span class="aaz-glyph aaz-glyph--knowledge-worker" aria-hidden="true"></span>
    <span><strong>Knowledge Workers</strong> <span class="aaz-role-task">Turn meeting notes into a to-do list.</span></span>
  </a></li>
<li><a href="branches/for-everyday-users.en.md#reminder-practice">
    <span class="aaz-glyph aaz-glyph--everyday-users" aria-hidden="true"></span>
    <span><strong>Everyday Users</strong> <span class="aaz-role-task">Turn a message into a draft reminder.</span></span>
  </a></li>
</ul>
</div>

Compare the answer with the source. For example, if the meeting notes don’t say who owns a task, the assistant shouldn’t assign it to anyone.


<a id="stage-0-through-stage-8-plus-the-stage-75-reading-stop"></a><a id="what-will-you-do-in-stages-08"></a>

## <img class="course-symbol" src="resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> What will you do in each chapter?

Try the shared Stages 0–3 first, then pick a track to follow.

### Stages 0–3 · Shared foundation

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="stages/00-foundations.en.md" target="_self" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--setup" aria-hidden="true"></span>
    <span class="aaz-route-label">Stage 0</span>
    <span class="aaz-route-title">Meet AI agents</span>
    <span class="aaz-route-result">Is a personal assistant an AI agent? See how it adjusts a trip and when it should ask you first.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/01-llm-basics.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--model" aria-hidden="true"></span>
    <span class="aaz-route-label">Stage 1</span>
    <span class="aaz-route-title">Language models</span>
    <span class="aaz-route-result">What’s the “brain” of an AI agent? Learn how a model answers and which facts need checking.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/02-prompt-engineering.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--prompt" aria-hidden="true"></span>
    <span class="aaz-route-label">Stage 2</span>
    <span class="aaz-route-title">Writing prompts</span>
    <span class="aaz-route-result">How do I explain what I need? Write a prompt for a trip to Tokyo. Check whether the itinerary fits your pace.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/tools-and-skills.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span>
    <span class="aaz-route-label">Stage 3</span>
    <span class="aaz-route-title">Tools, connections, skills, and memory</span>
    <span class="aaz-route-result">Cook dinner to learn about tools, connections, Skills and memory, then use a checklist once.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

<a id="track-a--use-an-ai-agent-directly"></a>
### Track A · Use a personal agent

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="branches/for-everyday-users.en.md#reminder-practice" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--prompt" aria-hidden="true"></span>
    <span class="aaz-route-label">A1</span>
    <span class="aaz-route-title">Hand over a task</span>
    <span class="aaz-route-result">Your friend didn’t say what time. Will the assistant guess? Check the draft and confirm nothing was sent.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="branches/for-everyday-users.en.md#agent-permissions" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--key" aria-hidden="true"></span>
    <span class="aaz-route-label">A2</span>
    <span class="aaz-route-title">Connections and permissions</span>
    <span class="aaz-route-result">Find a dinner time for two. Skip permissions you don’t need.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="branches/for-everyday-users.en.md#make-a-skill" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--reading" aria-hidden="true"></span>
    <span class="aaz-route-label">A3</span>
    <span class="aaz-route-title">Make a Skill</span>
    <span class="aaz-route-result">Save your dinner-planning steps as a Skill, then change the people and times.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="branches/for-everyday-users.en.md#build-a-workflow" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--workflow" aria-hidden="true"></span>
    <span class="aaz-route-label">A4</span>
    <span class="aaz-route-title">Build a workflow</span>
    <span class="aaz-route-result">Link four small steps, from reading the message to setting a reminder. It stops when it should ask you.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

<a id="track-b--develop-with-a-coding-agent"></a>
### Track B · Use a coding agent

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="tracks/cli/A1-cli-intro.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--knowledge-worker" aria-hidden="true"></span>
    <span class="aaz-route-label">B1</span>
    <span class="aaz-route-title">Change one line, then undo it</span>
    <span class="aaz-route-result">Let the assistant find a wrong file name in a folder. Change one line, then put it back.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="tracks/cli/code-and-test.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--terminal" aria-hidden="true"></span>
    <span class="aaz-route-label">B2</span>
    <span class="aaz-route-title">Change code, run tests</span>
    <span class="aaz-route-result">The shopping list missed expired eggs. Get it fixed, then check with tests and Git.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="tracks/cli/A2-cli-workflow.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--reading" aria-hidden="true"></span>
    <span class="aaz-route-label">B3</span>
    <span class="aaz-route-title">Save rules, make a Skill</span>
    <span class="aaz-route-result">Save “run the tests” as a rule, so you don’t repeat it in every new chat.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/05-claude-code-ecosystem.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--integrate" aria-hidden="true"></span>
    <span class="aaz-route-label">B4</span>
    <span class="aaz-route-title">Connect a tool</span>
    <span class="aaz-route-result">Give this connection read-only access to the recipes. Check that it refuses to read the diary.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/harness-and-loop.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--key" aria-hidden="true"></span>
    <span class="aaz-route-label">Shared by B and C</span>
    <span class="aaz-route-title">Boundaries, harness, and loop</span>
    <span class="aaz-route-result">Decide what it should ask you first, add a check and set how many tries to allow before it stops.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/review-and-trim.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--check" aria-hidden="true"></span>
    <span class="aaz-route-label">Shared by B and C</span>
    <span class="aaz-route-title">Reviews and shorter rules</span>
    <span class="aaz-route-result">Ask a second assistant to find mistakes, turn them into tests, and delete old rules.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="tracks/cli/A3-cli-production.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--check" aria-hidden="true"></span>
    <span class="aaz-route-label">B5</span>
    <span class="aaz-route-title">From request to merge</span>
    <span class="aaz-route-result">Approve a plan, let GitHub test the change, then decide whether to merge.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

<a id="track-c--build-your-own-agentic-workflow"></a>
### Track C · Build your own agent

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="stages/03-tool-use-and-hello-agent.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span>
    <span class="aaz-route-label">C1</span>
    <span class="aaz-route-title">Tools and the loop</span>
    <span class="aaz-route-result">Check the city and units against a practice response of 26°C.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/06-memory-rag.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--memory" aria-hidden="true"></span>
    <span class="aaz-route-label">C2</span>
    <span class="aaz-route-title">Look things up and remember preferences</span>
    <span class="aaz-route-result">Answer from a notice. Ask before saving preferences.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/04-agent-frameworks.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--branches" aria-hidden="true"></span>
    <span class="aaz-route-label">C3</span>
    <span class="aaz-route-title">Arrange the workflow</span>
    <span class="aaz-route-result">Plan when to look up facts, draft and wait for approval.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/harness-and-loop.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--key" aria-hidden="true"></span>
    <span class="aaz-route-label">Shared by B and C</span>
    <span class="aaz-route-title">Boundaries, harness, and loop</span>
    <span class="aaz-route-result">Once the workflow starts, who checks the result? When should it stop retrying?</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/review-and-trim.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--check" aria-hidden="true"></span>
    <span class="aaz-route-label">Shared by B and C</span>
    <span class="aaz-route-title">Reviews and shorter rules</span>
    <span class="aaz-route-result">Ask a second assistant to find mistakes, turn them into tests, and delete old rules.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/07-multi-agent-production.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--launch" aria-hidden="true"></span>
    <span class="aaz-route-label">C4</span>
    <span class="aaz-route-title">Go live</span>
    <span class="aaz-route-result">Test results, trace errors, ask for approval and resume.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

### Optional

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="stages/07.5-advanced-agentic-concepts.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--researcher" aria-hidden="true"></span>
    <span class="aaz-route-label">Optional</span>
    <span class="aaz-route-title">Advanced design (for B and C)</span>
    <span class="aaz-route-result">Compare errors, time and cost before and after a change.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/08-agent-interfaces.en.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span>
    <span class="aaz-route-label">Optional</span>
    <span class="aaz-route-title">Operate web pages and computers</span>
    <span class="aaz-route-result">Limit pages and actions. Verify the results in the log.</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

## <img class="course-symbol" src="resources/ui/course/integrate.webp" width="28" height="28" align="absmiddle" alt=""> AI tools and model providers

See a name you don’t know? Go to its official site from here.

<ul class="aaz-brand-links" role="list">
<li><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="resources/ui/brands/claude.svg" alt="" width="24" height="24"> <strong>Anthropic · Claude Code</strong></a> · Terminal coding assistant.</li>
<li><a href="https://antigravity.google/"><img class="aaz-brand-icon" src="resources/ui/brands/antigravity.svg" alt="" width="24" height="24"> <strong>Google Antigravity</strong></a> · AI coding workspace.</li>
<li><a href="https://gemini.google.com/"><img class="aaz-brand-icon" src="resources/ui/brands/gemini.svg" alt="" width="24" height="24"> <strong>Gemini</strong></a> · Google’s AI assistant and model family.</li>
<li><a href="https://openai.com/codex/"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" src="resources/ui/brands/openai.svg" alt="" width="24" height="24"></picture> <strong>OpenAI</strong></a> · GPT models and Codex.</li>
<li><a href="https://www.deepseek.com/"><img class="aaz-brand-icon" src="resources/ui/brands/deepseek.svg" alt="" width="24" height="24"> <strong>DeepSeek</strong></a> · Call models in code.</li>
<li><a href="https://hermesagent.com/docs/"><img class="aaz-brand-icon" src="resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24"> <strong>Hermes Agent</strong></a> · Local AI assistant.</li>
<li><a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="24" height="24" /> <strong>Meta Muse</strong></a> · Connects to your apps.</li>
<li><a href="https://grok.com/product/bot"><img class="aaz-brand-icon" src="resources/ui/brands/grok-bot.png" alt="" width="24" height="24" /> <strong>Grok Bot</strong></a> · Multi-step agent.</li>
</ul>

</div>
