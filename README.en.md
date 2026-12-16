<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

<div align="center" markdown="1">

![Try a personal agent app on Track A. Start with Stages 0–2 for the terminal or to build an agent on Track B. You can also start by role.](resources/diagrams/banner.en.svg)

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

Learn to use or build an **AI Agent**. Each chapter explains one idea in plain language. Then try an exercise.

Explore [**open-source projects**](stages/04-agent-frameworks.en.md#-curated-projects) or take a [**free course**](resources/courses.en.md) online to solve problems at work or at home.

<a id="-start-now"></a>
## <img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" alt=""> Start now

**Use an AI agent or build your own?**

<div class="reader-route-table" role="region" tabindex="0" aria-label="Your choice">
<table align="center">
<thead><tr><th scope="col" width="130">Your choice</th><th scope="col">First step</th></tr></thead>
<tbody>
<tr><td><strong>A · Use one</strong></td><td>Use an app like <a href="https://muse.ai/">Meta Muse</a> to <a href="branches/for-everyday-users.en.md#-first-exercise-turn-a-fictional-message-into-a-checkable-reminder">draft a reminder from a message</a> (no code).</td></tr>
<tr><td><strong>B · Build one</strong></td><td>Building an assistant or workflow? If you know Python, start in <a href="stages/01-llm-basics.en.md">Stage 1</a> by asking a model a question.</td></tr>
</tbody>
</table>
</div>

- New to coding? In [Stage 0](stages/00-foundations.en.md), [check a GitHub follower count with Python](stages/00-foundations.en.md#first-local-exercise).
- [Ask AI for a study plan that fits your schedule.](resources/study-plan.en.md)

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" alt=""> Expand: clone it to your machine</summary>

```powershell
git clone https://github.com/WenyuChiou/awesome-agentic-ai-zh.git
cd awesome-agentic-ai-zh
```

</details>

<a id="stage-0-through-stage-8-plus-the-stage-75-reading-stop"></a>
<a id="-course-map"></a>
## <img class="course-symbol" src="resources/ui/course/branches.webp" width="28" height="28" alt=""> Course map

Give an **AI Agent** a goal. It chooses the next step, uses tools as needed and checks the result. It can keep going, try another approach or stop and ask you. With permission only to read your calendar, it can find a meeting time but can’t send invites.

Using an app? [Pick a task](#choose-an-exercise-for-work-or-home). No terminal needed. To code or edit files in a terminal, start with Stages 0–2. Know Python and Git? Try the Stage 0 self-check.

### Shared foundations: Stages 0–2

<div class="reader-route-table" role="region" tabindex="0" aria-label="Shared foundations route comparison">
<table align="center">
<thead><tr><th scope="col" width="260">Stage</th><th scope="col">Question</th><th scope="col">What you’ll do</th></tr></thead>
<tbody>
<tr><td><strong>0</strong> · <a href="stages/00-foundations.en.md">Foundations</a></td><td>How many followers does a GitHub account have?</td><td>Read GitHub’s response in JavaScript Object Notation (JSON) with Python. Save your code with Git</td></tr>
<tr><td><strong>1</strong> · <a href="stages/01-llm-basics.en.md">Language models</a></td><td>How does a model answer a question?</td><td>Pick a local or cloud model and ask it a question from your program</td></tr>
<tr><td><strong>2</strong> · <a href="stages/02-prompt-engineering.en.md">Prompt design</a></td><td>Do examples improve accuracy?</td><td>Try the same question with and without an example. Then try step-by-step reasoning with Chain-of-Thought (CoT)</td></tr>
</tbody>
</table>
</div>

<a id="track-a-get-work-done-with-a-cli-agent"></a>
### Track A: use an existing agent

- **Try the app.** A friend texts, “Poster due by Friday.” Ask your assistant to draft a reminder. Does it flag the missing time? Is it still unsent? [Check what your assistant can read or change before connecting a calendar.](branches/for-everyday-users.en.md#agent-permissions)
- **Editing files?** The terminal lessons below are optional. [Use the command-line interface (CLI) to edit a line and undo it in A1](tracks/cli/A1-cli-intro.en.md).

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track A route comparison">
<table align="center">
<thead><tr><th scope="col" width="260">Order</th><th scope="col">Question</th><th scope="col">What you’ll do</th></tr></thead>
<tbody>
<tr><td><strong>A1</strong> · <a href="tracks/cli/A1-cli-intro.en.md">Pick a CLI agent</a></td><td>How do I undo a mistake?</td><td>Have it read the file, change one line, and check that you can undo the edit</td></tr>
<tr><td><strong>A2</strong> · <a href="tracks/cli/A2-cli-workflow.en.md">Build a repeatable process</a></td><td>Do I have to repeat the rules?</td><td>Save the rules in the project and try another task</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.en.md">Claude Code ecosystem</a></td><td>How can it follow a set of steps?</td><td>Write a <strong>Skill</strong> like a recipe. Start with 5.1–5.4. Sections 5.5–5.8 are optional</td></tr>
<tr><td><strong>A3</strong> · <a href="tracks/cli/A3-cli-production.en.md">Plug into real work</a></td><td>Can it check files without editing them?</td><td>Give it read-only access and see what it checked</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.en.md">Agent interfaces</a></td><td>Can it use a browser?</td><td>Ask it to open a specific demo page and verify the address</td></tr>
</tbody>
</table>
</div>

### Track B: build an agent from scratch

Your agent checks the temperature, drafts an alert and waits for your OK to send it. That’s a **workflow**.

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track B route comparison">
<table align="center">
<thead><tr><th scope="col">Order</th><th scope="col">Question</th><th scope="col">What you’ll do</th></tr></thead>
<tbody>
<tr><td><strong>3</strong> · <a href="stages/03-tool-use-and-hello-agent.en.md">Tool Use &amp; Your First Agent Loop</a></td><td>What’s the temperature in Taipei?</td><td>Validate the city name before checking the weather. Limit the number of attempts</td></tr>
<tr><td><strong>4</strong> · <a href="stages/04-agent-frameworks.en.md">Workflow Graphs &amp; Agent Frameworks</a></td><td>Does the draft need research?</td><td>Map two paths in a framework. Either look up facts first or draft directly. Pause both for human review</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.en.md">Claude Code ecosystem</a></td><td>Can I add my own tool?</td><td>Connect a tool using the Model Context Protocol (<strong>MCP</strong>). Enable only the functions you need</td></tr>
<tr><td><strong>6</strong> · <a href="stages/06-memory-rag.en.md">Memory and document search</a></td><td>When does it open on Tuesday? Where did you find that?</td><td>Find the opening hours in a notice and use it to answer. This is Retrieval-Augmented Generation (<strong>RAG</strong>)</td></tr>
<tr><td><strong>7</strong> · <a href="stages/07-multi-agent-production.en.md">Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable</a></td><td>Can it send the summary right away?</td><td>Check the content (<strong>Eval</strong>), get approval before sending, and resume after interruptions</td></tr>
<tr><td><strong>7.5</strong> · <a href="stages/07.5-advanced-agentic-concepts.en.md">Advanced design</a></td><td>Does an extra check help?</td><td>Compare errors on the same cases before and after adding the check</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.en.md">Agent interfaces</a></td><td>How can it avoid clicking the wrong button?</td><td>Check the page and the action against your rules before acting</td></tr>
</tbody>
</table>
</div>

**When can I start the [Capstone](CAPSTONE.en.md)?** · [Track your progress](PROGRESS.en.md)

- **Track A** requires you to pass the self-checks for the shared foundations, A1, A2, the core of Stage 5 and A3 before the terminal capstone. Stage 8 is recommended.
- **Track B** treats Stage 7.5 as optional reading. The capstone requires all self-checks from Stage 0 through Stage 8, including Stage 7.5.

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

For a literature review, ask for numbers and sources, then check the papers. Or turn meeting notes into a to-do list.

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
## <img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" alt=""> How do you learn without getting stuck?

1. **See what you’ll do in this chapter.** Start with the example, then read the key terms and required reading.
2. **Try the example.** For coding exercises, start with the offline tests.
3. **Change one thing and try again.** In the weather exercise, change Taipei to Kaohsiung and see which city the program looks up.

<a id="-learning-entrances-to-bookmark"></a>
<a id="-learning-resources"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> Learning resources

- More stars mean higher priority. [All resources](RESOURCES.en.md).
- Need a terminal assistant (CLI Agent) or an [application programming interface (API)](stages/00-foundations.en.md) to query a [large language model (LLM)](stages/01-llm-basics.en.md)? See the [setup guide](resources/setup-guide.en.md).

<div class="reader-reference-table" role="region" tabindex="0" aria-label="Learning resource comparison">
<table align="center">
  <thead><tr><th>Purpose</th><th>Resource</th><th>When to use it</th><th>Priority</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Start</th><td><a href="resources/setup-guide.en.md">Setup guide</a></td><td>Install your tools</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="docs/HOW_TO_USE.md">How to use this material</a></td><td>Start your first exercise</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="PROGRESS.en.md">Progress tracker</a></td><td>Save your place and find the next step</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Learn</th><td><a href="resources/glossary.en.md">Core glossary</a></td><td>Look up an unfamiliar term</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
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

You can edit a passage, translate it or [help maintain a chapter](CONTRIBUTORS.md). Automated checks flag archived projects and report licenses and recent activity. Maintainers decide whether to include a project based on what readers can learn.

</details>

<a id="-key-inspirations-and-related-projects"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> Key inspirations and related projects

- [**Datawhale Hello-Agents**](https://github.com/datawhalechina/hello-agents) — Build agents with chapter-by-chapter exercises.
- [**Datawhale community**](https://github.com/datawhalechina) — Study machine learning with a Chinese-speaking community.
- [**liyupi/ai-guide**](https://github.com/liyupi/ai-guide) — Find AI tools and learning resources by topic.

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
