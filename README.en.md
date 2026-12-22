<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

<div align="center" markdown="1">

![Read the shared foundation, Stages 0–3, first. Then choose A to use an assistant directly, B to develop and write code, or C to build your own workflow. B and C share a section in the middle, and all three tracks end at the shared optional chapters. You can also pick a role exercise at any time.](resources/diagrams/banner.en.svg)

# awesome-agentic-ai-zh

**A beginner’s roadmap to AI agents.**

[![License](https://img.shields.io/badge/license-MIT-blue?style=flat)](LICENSE)
[![zh-TW](https://img.shields.io/badge/語言-繁體中文-red?style=flat)](README.md) [![zh-Hans](https://img.shields.io/badge/語言-简体中文-orange?style=flat)](README.zh-Hans.md) [![EN](https://img.shields.io/badge/lang-English-blue?style=flat)](README.en.md)
![GitHub stars](https://img.shields.io/github/stars/WenyuChiou/awesome-agentic-ai-zh?style=flat&logo=github)
[![Docs site](https://img.shields.io/badge/線上閱讀-立即開始-2ea44f?style=flat)](https://wenyuchiou.github.io/awesome-agentic-ai-zh/)

[![Star History global rank](https://api.star-history.com/badge?repo=WenyuChiou/awesome-agentic-ai-zh&type=rank)](https://www.star-history.com/wenyuchiou/awesome-agentic-ai-zh)

</div>

> <img class="course-symbol" src="resources/ui/course/interface.webp" width="28" height="28" alt=""> On a phone, read the [docs site](https://wenyuchiou.github.io/awesome-agentic-ai-zh/).

<a id="-what-does-this-map-help-you-do"></a><a id="what-does-this-map-help-you-do"></a>
<a id="-how-to-use-this-roadmap"></a>
## <img class="course-symbol" src="resources/ui/course/goal.webp" width="28" height="28" alt=""> What will you learn?
Learn to use an **AI Agent** or build your own with plain language and short exercises.

See how others solve problems at work or at home with [**open-source projects**](stages/04-agent-frameworks.en.md#-curated-projects) and [**free courses**](resources/courses.en.md).

## <img class="course-symbol" src="resources/ui/course/model.webp" width="28" height="28" alt=""> What is an AI agent?
An **AI Agent** works toward your goal in steps. It picks the next step and uses tools as needed. Each result tells it to keep going, try another approach or stop and ask you.

Rain ruins your park plans. The agent can check museum hours and prices. Even with permission to buy tickets, it should ask you first.

<a id="-start-now"></a>
## <img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" alt=""> Where should I start?
**New here?** [Stage 0](stages/00-foundations.en.md) introduces AI agents and their uses. A phone is enough.

<div class="reader-route-table" role="region" tabindex="0" aria-label="Your choice">
<table align="center">
<thead><tr><th scope="col" width="31%">I want to…</th><th scope="col">Start here</th></tr></thead>
<tbody>
<tr><td><strong>A · Use an AI agent directly</strong></td><td>Try an app like <a href="https://muse.ai/">Meta Muse</a> to <a href="branches/for-everyday-users.en.md#-first-exercise-turn-a-fictional-message-into-a-checkable-reminder">draft a reminder from a message</a> (no code).</td></tr>
<tr><td><strong>B · Develop or write code</strong></td><td>Ask a <strong>coding agent</strong> to edit files in your folder. First, <a href="tracks/cli/A1-cli-intro.en.md">change one line, then undo it</a>.</td></tr>
<tr><td><strong>C · Build your own agentic workflow</strong></td><td>Want to design a workflow? Start with <a href="stages/03-tool-use-and-hello-agent.en.md">C1’s mock weather tool</a>. New to coding? See <a href="resources/first-python.en.md#developer-tools">coding basics</a>.</td></tr>
</tbody>
</table>
</div>

<a id="stage-0-through-stage-8-plus-the-stage-75-reading-stop"></a>
<a id="-course-map"></a>
## <img class="course-symbol" src="resources/ui/course/branches.webp" width="28" height="28" alt=""> Course map
All three tracks use the first four chapters. Skip what you know. You can also [pick a task by role](#choose-an-exercise-for-work-or-home) or [plan your study time](resources/study-plan.en.md).

<a id="shared-foundations-stages-02"></a>
### Shared foundation: Stages 0–3

<div class="reader-route-table" role="region" tabindex="0" aria-label="Shared foundation route comparison">
<table align="center">
<thead><tr><th scope="col" width="31%">Chapter</th><th scope="col">What you’ll learn</th></tr></thead>
<tbody>
<tr><td><strong>0</strong> · <a href="stages/00-foundations.en.md">Meet AI agents</a></td><td><strong>Is a personal agent an AI agent?</strong><br>See how it adjusts a trip and when it should ask you first.</td></tr>
<tr><td><strong>1</strong> · <a href="stages/01-llm-basics.en.md">Language models</a></td><td><strong>What’s the “brain” of an AI agent?</strong><br>Learn how a model answers and which facts need checking.</td></tr>
<tr><td><strong>2</strong> · <a href="stages/02-prompt-engineering.en.md">Writing prompts</a></td><td><strong>How do I explain what I need?</strong><br>Write a prompt for a trip to Tokyo. Check whether the itinerary fits your pace.</td></tr>
<tr><td><strong>3</strong> · <a href="stages/tools-and-skills.en.md">Tools, connections, skills, and memory</a></td><td><strong>How does the assistant know if you have eggs?</strong><br>Cook dinner to learn about tools, Model Context Protocol (<strong>MCP</strong>), <strong>Skills</strong> and <strong>memory</strong>. Then check a shopping list with a step card.</td></tr>
</tbody>
</table>
</div>

[Try a meal expense report](stages/00-foundations.en.md#expense-practice)　Give the agent three meal costs. Check what you spent and what you can claim.

<a id="track-a-use-an-existing-agent"></a>
### Track A: Use an AI agent directly
A phone or a browser is enough. You don’t need to learn the terminal.

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track A chapter comparison">
<table align="center">
<thead><tr><th scope="col" width="31%">Exercise</th><th scope="col">What you’ll learn</th></tr></thead>
<tbody>
<tr><td><strong>A1</strong> · <a href="branches/for-everyday-users.en.md#reminder-practice">Hand over a task</a></td><td><strong>Your friend didn’t say what time. Will the assistant guess?</strong><br>Check a draft reminder. Is the missing time marked “needs confirmation”? Is the message still unsent?</td></tr>
<tr><td><strong>A2</strong> · <a href="branches/for-everyday-users.en.md#agent-permissions">Connections and permissions</a></td><td><strong>It wants to see your calendar. What should you allow?</strong><br>Find a dinner time for two people. See which permissions this task doesn’t need.</td></tr>
<tr><td><strong>A3</strong> · <a href="branches/for-everyday-users.en.md#make-a-skill">Make a Skill</a></td><td><strong>Do you explain every dinner plan from scratch?</strong><br>Save the steps for planning a dinner as a Skill. Then try it four times, changing the people and times.</td></tr>
<tr><td><strong>A4</strong> · <a href="branches/for-everyday-users.en.md#build-a-workflow">Build a workflow</a></td><td><strong>How do you connect a dinner plan from start to finish?</strong><br>Link reading the message, finding a time, writing the invitation and setting a reminder. It stops when it should ask you.</td></tr>
<tr><td><strong>Optional</strong> · <a href="stages/08-agent-interfaces.en.md">Operate web pages</a></td><td><strong>You only want the class time. Should it click “Sign up now”?</strong><br>A phone is enough for the notice exercise at the start.</td></tr>
</tbody>
</table>
</div>

<a id="track-a-get-work-done-with-a-cli-agent"></a>
### Track B: Develop with a coding agent
A **coding agent** is an assistant that can read files, edit them and run commands. Try changing one line in [B1](tracks/cli/A1-cli-intro.en.md) with a desktop app or an editor. You can also type commands in a terminal. That’s called a command-line interface (CLI).

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track B chapter comparison">
<table align="center">
<thead><tr><th scope="col" width="31%">Chapter</th><th scope="col">What you’ll learn</th></tr></thead>
<tbody>
<tr><td><strong>B1</strong> · <a href="tracks/cli/A1-cli-intro.en.md">Change one line, then undo it</a></td><td><strong>You typed the command from the instructions. Why can’t it find the file?</strong><br>Let the assistant look in the folder for the cause. Change only one line, then practice undoing it.</td></tr>
<tr><td><strong>B2</strong> · <a href="tracks/cli/code-and-test.en.md">Change code</a></td><td><strong>How do you know a change didn’t break anything?</strong><br>The shopping list ignores that the eggs have expired. Ask the assistant to fix it, then check the work yourself with tests and Git.</td></tr>
<tr><td><strong>B3</strong> · <a href="tracks/cli/A2-cli-workflow.en.md">Save rules</a></td><td><strong>Do you have to repeat yourself every time?</strong><br>Save “run the tests after each change” as a rule. A new chat still remembers it. Then turn your before-sharing check into a <strong>Skill</strong>.</td></tr>
<tr><td><strong>B4</strong> · <a href="stages/05-claude-code-ecosystem.en.md">Connect a tool</a></td><td><strong>The recipes are in another folder. Can the assistant read them?</strong><br>Connect the recipes with <strong>MCP</strong> and allow reading only. Then confirm it can’t read the diary next to them.</td></tr>
<tr><td><strong>Shared by B and C</strong> · <a href="stages/harness-and-loop.en.md">Boundaries, harness, loop</a></td><td><strong>What can it do alone, and what should it ask you first?</strong><br>On Track B, you adjust the assistant’s existing settings.</td></tr>
<tr><td><strong>B5</strong> · <a href="tracks/cli/A3-cli-production.en.md">Run the full flow</a></td><td><strong>How does a one-sentence request become a new version?</strong><br>Read the plan before the assistant makes changes. GitHub runs the tests again after you upload. You decide whether to merge.</td></tr>
<tr><td><strong>Optional</strong> · <a href="stages/08-agent-interfaces.en.md">Operate web pages</a></td><td><strong>How do you know it opened the right page?</strong><br>Compare the address, the screen and the log.</td></tr>
</tbody>
</table>
</div>

<a id="track-b-build-an-agent-from-scratch"></a>
### Track C: Build your own agentic workflow
Check the temperature, write an alert, then send it once you approve. That series of steps is a **workflow**. On Track C, you connect them with code.

[Coding basics](resources/first-python.en.md#developer-tools) · [Run Python](resources/first-python.en.md#first-local-exercise) to read JavaScript Object Notation (JSON) fields. Save a version with Git. Or skip to C1.

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" alt=""> Expand: clone it to your machine</summary>

```powershell
git clone https://github.com/WenyuChiou/awesome-agentic-ai-zh.git
cd awesome-agentic-ai-zh
```

</details>

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track C chapter comparison">
<table align="center">
<thead><tr><th scope="col" width="31%">Chapter</th><th scope="col">What you’ll learn</th></tr></thead>
<tbody>
<tr><td><strong>C1</strong> · <a href="stages/03-tool-use-and-hello-agent.en.md">Tools and the loop</a></td><td><strong>How does it check Taipei’s temperature?</strong><br>Check the city and units first. The practice tool always returns 26°C so it’s easy to verify. You only need weather data for live temperatures.</td></tr>
<tr><td><strong>C2</strong> · <a href="stages/06-memory-rag.en.md">Memory and RAG</a></td><td><strong>Opening hours or your preferences: which should it look up again?</strong><br>Check the notice, then answer. That’s Retrieval-Augmented Generation (<strong>RAG</strong>). It saves preferences only with your consent.</td></tr>
<tr><td><strong>C3</strong> · <a href="stages/04-agent-frameworks.en.md">Arrange the workflow</a></td><td><strong>Does a draft need research?</strong><br>Map two paths. Either look up facts or draft directly. Pause both for human review.</td></tr>
<tr><td><strong>Shared by B and C</strong> · <a href="stages/harness-and-loop.en.md">Boundaries, harness, loop</a></td><td><strong>It keeps retrying. When should it stop?</strong><br>On Track C, you write these rules yourself.</td></tr>
<tr><td><strong>C4</strong> · <a href="stages/07-multi-agent-production.en.md">Go live</a></td><td><strong>You made a new version. How do you know it’s better?</strong><br>Use evaluation (<strong>Eval</strong>) to find what went wrong. After an interruption, a retry won’t send the same email twice.</td></tr>
<tr><td><strong>Optional</strong> · <a href="stages/08-agent-interfaces.en.md">Operate web pages and computers</a></td><td><strong>You only want the time. How do you avoid a stray click on “Sign up”?</strong><br>Limit the pages and buttons it can use. Check the log to see what it did.</td></tr>
</tbody>
</table>
</div>

<a id="bc-shared"></a>
### Shared by B and C: set boundaries, tune the harness, run the loop
After B4 or C3, both tracks meet on [this page](stages/harness-and-loop.en.md). **Track B adjusts existing settings. Track C writes its own.**

<div class="reader-route-table" role="region" tabindex="0" aria-label="Ideas shared by B and C">
<table align="center">
<thead><tr><th scope="col" width="31%">Idea</th><th scope="col">What you’ll learn</th></tr></thead>
<tbody>
<tr><td><a href="stages/harness-and-loop.en.md#boundaries">Set boundaries</a></td><td><strong>It wants to delete a file. Will it ask you first?</strong><br>Sort actions into “do it”, “ask me first” and “never”. Then test whether the limits hold.</td></tr>
<tr><td><a href="stages/harness-and-loop.en.md#harness">Tune the harness</a></td><td><strong>How do checks run every time, even if it forgets?</strong><br>Rules, tools, permissions and checks together are called a <strong>harness</strong>. Here you add a check before each save.</td></tr>
<tr><td><a href="stages/harness-and-loop.en.md#loop">Run the loop</a></td><td><strong>It’s not right yet. How many more tries?</strong><br>Check the result and fix what’s wrong. Stop after three tries at most.</td></tr>
<tr><td><strong>Optional</strong> · <a href="stages/07.5-advanced-agentic-concepts.en.md">Advanced design</a></td><td><strong>Is another check worth it?</strong><br>Compare errors, cost and time before and after the change on the same cases.</td></tr>
</tbody>
</table>
</div>

**When can I start the [Capstone](CAPSTONE.en.md)?**　[Track your progress](PROGRESS.en.md)

- **Track A** Once you’ve checked a draft reminder, you can [compare quotes for a weekly report](CAPSTONE.en.md#track-a-project).
- **Track B** Finish Stages 0–3, B1–B5 and the part shared by B and C, then do the same project. Want the assistant to use web pages? Try [Operate web pages](stages/08-agent-interfaces.en.md) next (optional).
- **Track C** Pass the self-checks for Stages 0–3, C1–C4 and the part shared by B and C, then [build a price comparison tool](CAPSTONE.en.md#track-b-project). To connect your own tool to another assistant, try [exercise 7 in C1](stages/03-tool-use-and-hello-agent.en.md#weather-mcp) (optional). To have a second assistant share the research, see [5.5 in B4](stages/05-claude-code-ecosystem.en.md#track-b-start) (optional). Advanced design and Operate web pages are optional too.

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" alt=""> A weather example to explain the terms</summary>

- Stage 2 · “Check the temperature in Taipei in Celsius” is your instruction (**Prompt**). Give no examples (Zero-Shot), one (One-Shot), or several (Few-Shot).
- C1 · Make a request, read the result, and decide whether to continue. That’s an **Agent Loop**.
- C3 · Draw the **Workflow Graph** first, then build it with a framework. If you know the city, check the weather. Otherwise, ask which city.
- Shared by B and C · The tools it can use and the rules it must follow are part of the environment the agent works in (**Harness**).
- C2 · Choosing what the model needs now is **Context Engineering**. Use long-term memory to save your preferred unit. Adding a place name to a passage before indexing it is one form of contextual retrieval.
- C4 · Wait for someone to approve the weather alert before sending it (Human-in-the-loop).
- Advanced design · Plan, act, then reflect on the result (Plan–Act–Reflect, or PAR loop), or ask another agent to score it against criteria (agent-as-judge).

A single weather lookup can involve a Prompt, Context, a Harness, a Loop, and a Graph. They work together. They are not five layers.
</details>

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/workflow.webp" width="28" height="28" alt=""> View time estimates (planning aid, not a deadline)</summary>

These times all include the shared foundation (about 1 week).

- **Track A** takes about 2 weeks.
- **Track B** takes about 8–10 weeks.
- **Track C** covers the main path in about 16–22 weeks. At 5–8 hours per week, plan for 5–7 months.
- Learn the shared Stages 0–3 first, then follow one track. A has four stops. B has five and C has four, and both learn boundaries, harness and loop together along the way. Operate web pages and Advanced design are optional.

</details>

<a id="keep-going-by-who-you-are"></a>
### Choose an exercise for work or home
![What would you like to try first? Pick one exercise. No need to wait for the last chapter.](resources/diagrams/branch-decision-tree.en.svg)

<div class="reader-route-table" role="region" tabindex="0" aria-label="What would you like to try first? Pick one exercise. No need to wait for the last chapter.">
<table align="center">
<thead><tr><th scope="col">Role</th><th scope="col">First exercise</th><th scope="col">What to check</th></tr></thead>
<tbody>
<tr><td>Researchers</td><td><a href="branches/for-researcher.en.md#-what-this-path-helps-you-do">Check a number in a literature review</a></td><td>What does the number measure in the original paper?</td></tr>
<tr><td>Developers</td><td><a href="branches/for-developer.en.md#-first-exercise-make-one-small-reversible-change">Edit a sentence in the README</a></td><td>Did anything else change?</td></tr>
<tr><td>Teachers</td><td><a href="branches/for-teacher.en.md#-first-exercise-draft-a-classroom-activity-you-can-check">Plan a 15-minute shadow experiment</a></td><td>Is the science correct?</td></tr>
<tr><td>Knowledge workers</td><td><a href="branches/for-knowledge-worker.en.md#-first-exercise-turn-meeting-notes-into-a-checkable-action-table">Turn meeting notes into tasks</a></td><td>Who owns each task? When is it due?</td></tr>
<tr><td>Everyday users</td><td><a href="branches/for-everyday-users.en.md#-first-exercise-turn-a-fictional-message-into-a-checkable-reminder">Draft a reminder</a></td><td>Did the agent invent a time?</td></tr>
</tbody>
</table>
</div>

<a id="-how-do-you-learn-without-getting-stuck"></a>
## <img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" alt=""> Learn with an AI assistant
Read the learning goal. Try the example. Change one thing and try again.<br>
Stuck? Paste the text and ask:

```text
Explain one term with an everyday example.
Ask one question. Wait for my answer.
Use the text to explain any mistakes.
```

Save this chat.

<a id="-learning-entrances-to-bookmark"></a>
<a id="-learning-resources"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> Learning resources
- Try five-star picks first. [All resources](RESOURCES.en.md).
- Using a terminal assistant (CLI Agent) or an [application programming interface (API)](resources/first-python.en.md) for a [large language model (LLM)](stages/01-llm-basics.en.md)? [Setup guide](resources/setup-guide.en.md).

<div class="reader-reference-table" role="region" tabindex="0" aria-label="Learning resource comparison">
<table align="center">
  <thead><tr><th>Purpose</th><th>Resource</th><th>When to use it</th><th>Priority</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Start</th><td><a href="resources/setup-guide.en.md">Setup guide</a></td><td>Install your tools</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="docs/HOW_TO_USE.md">How to use this material</a></td><td>Start your first exercise</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="PROGRESS.en.md">Progress tracker</a></td><td>Save your place and find the next step</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Learn</th><td><a href="resources/glossary.en.md">Core glossary</a></td><td>Look up terms like Chain-of-Thought (CoT)</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="examples/README.en.md">Runnable examples</a></td><td>Run offline tests</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="resources/cookbook.en.md">Hands-on cookbook</a></td><td>Follow an example to create a Skill</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Look it up</th><td><a href="resources/README.en.md">Resource toolbox</a></td><td>Find guides and examples by task</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="RESOURCES.en.md">Full resource list</a></td><td>Find official docs, courses, and communities</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="resources/cli-agents-guide.en.md">CLI agent selection guide</a></td><td>Compare command-line tools</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="resources/courses.en.md">Course and certification map</a></td><td>Lists free courses and separates completion certificates, skill badges, and certification exams</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
</table>
</div>

### AI tools and model providers

<ul class="aaz-brand-links" role="list">
<li><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="resources/ui/brands/claude.svg" alt="" width="24" height="24"> <strong>Anthropic · Claude Code</strong></a> · Terminal coding assistant.</li>
<li><a href="https://antigravity.google/"><img class="aaz-brand-icon" src="resources/ui/brands/antigravity.svg" alt="" width="24" height="24"> <strong>Google Antigravity</strong></a> · AI coding workspace.</li>
<li><a href="https://openai.com/codex/"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" src="resources/ui/brands/openai.svg" alt="" width="24" height="24"></picture> <strong>OpenAI</strong></a> · GPT models and Codex.</li>
<li><a href="https://www.deepseek.com/"><img class="aaz-brand-icon" src="resources/ui/brands/deepseek.svg" alt="" width="24" height="24"> <strong>DeepSeek</strong></a> · Language models via API.</li>
<li><a href="https://hermes-agent.nousresearch.com/docs/"><img class="aaz-brand-icon" src="resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24"> <strong>Hermes Agent</strong></a> · Local AI assistant.</li>
<li><a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="24" height="24" /> <strong>Meta Muse</strong></a> · A personal assistant that connects to other apps.</li>
<li><a href="https://grok.com/product/bot"><img class="aaz-brand-icon" src="resources/ui/brands/grok-bot.png" alt="" width="24" height="24" /> <strong>Grok Bot</strong></a> · Agent for multi-step work.</li>
</ul>

<a id="-help-improve-this-map"></a>
## <img class="course-symbol" src="resources/ui/course/integrate.webp" width="28" height="28" alt=""> Help improve this map
- Spotted an error or a broken link? Check [recent changes](CHANGELOG.md) or [open an issue](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues).
- To recommend a project or resource, suggest a chapter and tell us what readers can practice with it.
- Before submitting changes, read the [contribution guide](CONTRIBUTING.en.md) and [style guide](resources/style-guide.en.md).

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/tools.webp" width="28" height="28" alt=""> Expand: all the ways to contribute, and the automated checks</summary>

Edit, translate or [help maintain a chapter](CONTRIBUTORS.md). Checks show archive status, licenses and recent activity. Maintainers pick projects for teaching value.

</details>

<a id="-key-inspirations-and-related-projects"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> Key inspirations and related projects
- [**Datawhale Hello-Agents**](https://github.com/datawhalechina/hello-agents) — Build agents with chapter-by-chapter exercises.
- [**Datawhale community**](https://github.com/datawhalechina) — Study machine learning with a Chinese-speaking community.
- [**ai-guide**](https://github.com/liyupi/ai-guide) — Find AI tools and learning resources by topic.

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> Expand: contributors and citation format</summary>

[![Contributors](https://contrib.rocks/image?repo=WenyuChiou/awesome-agentic-ai-zh)](https://github.com/WenyuChiou/awesome-agentic-ai-zh/graphs/contributors)

```bibtex
@misc{awesome_agentic_ai_zh_2026,
  title = {awesome-agentic-ai-zh: A Structured Learning Roadmap for Agentic AI},
  author = {Chiou, Wenyu},
  year = {2026},
  url = {https://github.com/WenyuChiou/awesome-agentic-ai-zh}
}
```

</details>

<a id="-support-and-contact"></a>
## <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" alt=""> Support and contact
MIT licensed, free, and public. Stars and Issues welcome.

[Buy Me a Coffee](https://buymeacoffee.com/wenyuchiou) (voluntary, no perks) · [Corporate or conditional offers](mailto:wenyuchiou1234@gmail.com?subject=Sponsorship%20and%20collaboration) · [Terms](resources/sponsorship.en.md)

[![Greptile: The War on Bugs](https://www.greptile.com/badge.svg)](https://www.greptile.com/?utm_source=oss_badge&utm_medium=readme&utm_campaign=greptile_for_open_source)

<a id="-star-history"></a>
## <img class="course-symbol" src="resources/ui/course/goal.webp" width="28" height="28" alt=""> Star History

[![GitHub star history for this project](https://api.star-history.com/svg?repos=WenyuChiou/awesome-agentic-ai-zh&type=Date)](https://www.star-history.com/#WenyuChiou/awesome-agentic-ai-zh&Date)

## License
MIT. Maintained by [@WenyuChiou](https://github.com/WenyuChiou).
