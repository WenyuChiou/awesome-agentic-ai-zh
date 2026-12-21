<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

<div align="center" markdown="1">

![Shared basics, then A to use an agent or B to build one. Start with a role exercise anytime.](resources/diagrams/banner.en.svg)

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

Rain changes your plans, so you ask the agent to find a museum instead of a park. It can check opening hours and prices. Even with permission to buy tickets, it should ask you before placing the order.

<a id="-start-now"></a>
## <img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" alt=""> Where should I start?
**New here?** [Stage 0](stages/00-foundations.en.md) introduces AI agents and their uses. A phone is enough.

<div class="reader-route-table" role="region" tabindex="0" aria-label="Your choice">
<table align="center">
<thead><tr><th scope="col" width="31%">I want to…</th><th scope="col">Start here</th></tr></thead>
<tbody>
<tr><td><strong>A · Use an agent</strong></td><td>Try an app like <a href="https://muse.ai/">Meta Muse</a> to <a href="branches/for-everyday-users.en.md#-first-exercise-turn-a-fictional-message-into-a-checkable-reminder">draft a reminder from a message</a> (no code).</td></tr>
<tr><td><strong>B · Build an agent</strong></td><td>Design a workflow with <a href="stages/03-tool-use-and-hello-agent.en.md">Stage 3’s mock weather tool</a>. New to coding? See <a href="resources/first-python.en.md#developer-tools">coding basics</a>.</td></tr>
</tbody>
</table>
</div>

<a id="stage-0-through-stage-8-plus-the-stage-75-reading-stop"></a>
<a id="-course-map"></a>
## <img class="course-symbol" src="resources/ui/course/branches.webp" width="28" height="28" alt=""> Course map
Skip what you know. [Pick a task by role](#choose-an-exercise-for-work-or-home) or [plan your study time](resources/study-plan.en.md).

### Shared foundations: Stages 0–2

<div class="reader-route-table" role="region" tabindex="0" aria-label="Shared foundations route comparison">
<table align="center">
<thead><tr><th scope="col" width="31%">Lesson</th><th scope="col">What you’ll learn</th></tr></thead>
<tbody>
<tr><td><strong>0</strong> · <a href="stages/00-foundations.en.md">Meet AI agents</a></td><td><strong>Is a personal agent an AI agent?</strong><br>See how it adjusts a trip and when it should ask you first.</td></tr>
<tr><td><strong>1</strong> · <a href="stages/01-llm-basics.en.md">Language models</a></td><td><strong>What’s the “brain” of an AI agent?</strong><br>Learn how a model answers and which facts need checking.</td></tr>
<tr><td><strong>2</strong> · <a href="stages/02-prompt-engineering.en.md">Writing prompts</a></td><td><strong>How do I explain what I need?</strong><br>Write a prompt for a trip to Tokyo. Check whether the itinerary fits your pace.</td></tr>
</tbody>
</table>
</div>

[Try a meal expense report](stages/00-foundations.en.md#expense-practice)　Give the agent three meal costs. Check what you spent and what you can claim.

<a id="track-a-get-work-done-with-a-cli-agent"></a>
### Track A: use an existing agent
- **An app is enough for Track A.** A friend says “Poster due by Friday.” [Check the draft reminder](branches/for-everyday-users.en.md#reminder-practice). Does it flag the missing time? Is it unsent?
- [Review calendar permissions](branches/for-everyday-users.en.md#agent-permissions), then [try one rule on two notices](tracks/cli/A2-cli-workflow.en.md#cli-5). If your app supports scheduling, try [recurring quote checks](examples/capstone/quotation-review/README.en.md#which-update-deserves-your-attention).

**Editing files?** In optional [A1](tracks/cli/A1-cli-intro.en.md), type commands in a terminal using a command-line interface (CLI).

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track A route comparison">
<table align="center">
<thead><tr><th scope="col" width="31%">Lesson</th><th scope="col">What you’ll learn</th></tr></thead>
<tbody>
<tr><td><strong>A1</strong> · <a href="tracks/cli/A1-cli-intro.en.md">Terminal basics</a></td><td><strong>Can I undo an edit?</strong><br>Change one line in a copy, compare and undo.</td></tr>
<tr><td><strong>A2</strong> · <a href="tracks/cli/A2-cli-workflow.en.md">Reuse rules</a></td><td><strong>Repeat the rules every time?</strong><br>Save a rule and try it on a new notice.</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.en.md">Tools and skills</a></td><td><strong>How do I reuse steps?</strong><br>Save a checklist (<strong>Skill</strong>). Connect tools with Model Context Protocol (<strong>MCP</strong>). Read 5.1–5.4. 5.5–5.8 are optional.</td></tr>
<tr><td><strong>A3</strong> · <a href="tracks/cli/A3-cli-production.en.md">Team checks</a></td><td><strong>Can someone repeat my check?</strong><br>Limit access to one folder. Share the log and repeat the check.</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.en.md">Browser use (optional)</a></td><td><strong>Did it open the right page?</strong><br>Compare the address, screen and log.</td></tr>
</tbody>
</table>
</div>

### Track B: build an agent from scratch
Check the weather, draft an alert, wait for approval, then send it. You’ll code this kind of **workflow**.

[Coding basics](resources/first-python.en.md#developer-tools) · [Run Python](resources/first-python.en.md#first-local-exercise) to read JavaScript Object Notation (JSON) fields. Save a version with Git. Or skip to Stage 3.

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" alt=""> Expand: clone it to your machine</summary>

```powershell
git clone https://github.com/WenyuChiou/awesome-agentic-ai-zh.git
cd awesome-agentic-ai-zh
```

</details>

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track B route comparison">
<table align="center">
<thead><tr><th scope="col" width="31%">Lesson</th><th scope="col">What you’ll learn</th></tr></thead>
<tbody>
<tr><td><strong>3</strong> · <a href="stages/03-tool-use-and-hello-agent.en.md">Tool Use &amp; Your First Agent Loop</a></td><td><strong>How does it check Taipei’s weather?</strong><br>Check the city and units. The example always returns 26°C.</td></tr>
<tr><td><strong>4</strong> · <a href="stages/04-agent-frameworks.en.md">Workflow Graphs &amp; Agent Frameworks</a></td><td><strong>Does a draft need research?</strong><br>Map two paths. Either look up facts or draft directly. Pause both for human review.</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.en.md#track-b-start">Split the research</a></td><td><strong>Who checks opening hours?</strong><br>Start at 5.5. Have a second assistant check sources. Resolve conflicts.</td></tr>
<tr><td><strong>6</strong> · <a href="stages/06-memory-rag.en.md">Look up facts and remember preferences</a></td><td><strong>Look it up or remember it?</strong><br>Answer from a notice with Retrieval-Augmented Generation (<strong>RAG</strong>). Ask before saving preferences.</td></tr>
<tr><td><strong>7</strong> · <a href="stages/07-multi-agent-production.en.md">Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable</a></td><td><strong>Could a retry send two emails?</strong><br>Use evaluation (<strong>Eval</strong>) to check steps and results. Trace errors, require approval and resume.</td></tr>
<tr><td><strong>7.5</strong> · <a href="stages/07.5-advanced-agentic-concepts.en.md">Advanced design (optional)</a></td><td><strong>Is another check worth it?</strong><br>Compare errors, cost and time on the same cases.</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.en.md">Use a browser or desktop</a></td><td><strong>How do I avoid a stray click?</strong><br>Limit pages and actions. Check the log.</td></tr>
</tbody>
</table>
</div>

**When can I start the [Capstone](CAPSTONE.en.md)?** · [Track your progress](PROGRESS.en.md)
- **Track A** [Compare quotes for a weekly report](CAPSTONE.en.md#track-a-project) after checking an app reminder or completing Stages 0–2, A1, A2, core Stage 5 and A3 in a terminal. Stage 8 is recommended for browser use. It’s optional.
- **Track B** Pass the core Stage 0–8 self-checks, then [build a price comparison tool](CAPSTONE.en.md#track-b-project). Stage 7.5 is optional.

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" alt=""> A weather example to explain the terms</summary>

- Stage 2 · “Check the temperature in Taipei in Celsius” is your instruction (**Prompt**). Give no examples (Zero-Shot), one (One-Shot), or several (Few-Shot).
- Stage 3 · Make a request, read the result, and decide whether to continue. That’s an **Agent Loop**.
- Stage 4 · Draw the **Workflow Graph** first, then build it with a framework. If you know the city, check the weather. Otherwise, ask which city.
- Stage 5 · The tools and rules are part of the environment the agent works in (**Harness**).
- Stage 6 · Choosing what the model needs now is **Context Engineering**. Use long-term memory to save your preferred unit. Adding a place name to a passage before indexing it is one form of contextual retrieval.
- Stage 7 · Wait for someone to approve the weather alert before sending it (Human-in-the-loop).
- Stage 7.5 · Plan, act, then reflect on the result (Plan–Act–Reflect, or PAR loop), or ask another agent to score it against criteria (agent-as-judge).

A single weather lookup can involve a Prompt, Context, a Harness, a Loop, and a Graph. They work together. They are not five layers.
</details>

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/workflow.webp" width="28" height="28" alt=""> View time estimates (planning aid, not a deadline)</summary>

- **Track A** takes about 8–10 weeks for the terminal course.
- **Track B** covers the main path in about 16–22 weeks. At 5–8 hours per week, plan for 5–7 months.
- The 10 learning stops include the basics in Stage 0, eight topics (Stages 1–8) and advanced reading in Stage 7.5.

</details>

<a id="keep-going-by-who-you-are"></a>
### Choose an exercise for work or home
![What would you like to try first? Pick one exercise. You can start before Stage 8.](resources/diagrams/branch-decision-tree.en.svg)

<div class="reader-route-table" role="region" tabindex="0" aria-label="What would you like to try first? Pick one exercise. You can start before Stage 8.">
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
