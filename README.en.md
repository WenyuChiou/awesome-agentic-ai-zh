<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

<div align="center" markdown="1">

![Try a personal agent app on Track A. Start with Stages 0–2 for the terminal or to build an agent on Track B. You can also start by role.](resources/diagrams/banner.en.svg)

# awesome-agentic-ai-zh

**Get more from your AI assistant, or build one yourself.**

[![License](https://img.shields.io/badge/license-MIT-blue?style=flat)](LICENSE)
[![zh-TW](https://img.shields.io/badge/語言-繁體中文-red?style=flat)](README.md)
[![zh-Hans](https://img.shields.io/badge/語言-简体中文-orange?style=flat)](README.zh-Hans.md)
[![EN](https://img.shields.io/badge/lang-English-blue?style=flat)](README.en.md)
![GitHub stars](https://img.shields.io/github/stars/WenyuChiou/awesome-agentic-ai-zh?style=flat&logo=github)
[![Docs site](https://img.shields.io/badge/線上閱讀-立即開始-2ea44f?style=flat)](https://wenyuchiou.github.io/awesome-agentic-ai-zh/)

[![Star History global rank](https://api.star-history.com/badge?repo=WenyuChiou/awesome-agentic-ai-zh&type=rank)](https://www.star-history.com/wenyuchiou/awesome-agentic-ai-zh)

</div>

> <img class="course-symbol" src="resources/ui/course/interface.webp" width="28" height="28" alt=""> On a phone, read the [docs site](https://wenyuchiou.github.io/awesome-agentic-ai-zh/).

<a id="-what-does-this-map-help-you-do"></a>
## <img class="course-symbol" src="resources/ui/course/goal.webp" width="28" height="28" alt=""> What does this map help you do?

An **AI Agent** can decide what to do next and act on your goal within the limits you set.

Learn to **delegate routine work** and **check the results**. You decide when your agent needs to ask first.

<a id="-start-now"></a>
## <img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" alt=""> Start now

<div class="reader-route-table" role="region" tabindex="0" aria-label="Your goal">
<table align="center">
<thead><tr><th scope="col" width="130">Track</th><th scope="col">First step</th></tr></thead>
<tbody>
<tr><td><strong>A · Use an agent</strong></td><td>Use an AI app to <a href="branches/for-everyday-users.en.md#-first-exercise-turn-a-fictional-message-into-a-checkable-reminder">turn a message into a reminder draft</a> (no code).</td></tr>
<tr><td><strong>B · Build an agent</strong></td><td>In <a href="stages/01-llm-basics.en.md">Stage 1</a>, write code to ask the model a question.</td></tr>
</tbody>
</table>
</div>

> **Is the reminder correct?** “By Friday” gives no exact time. Did the agent flag the missing time and leave the draft unsent? [Make a study plan and practice with AI](resources/study-plan.en.md).

- Before connecting your calendar, [check what your personal agent can read and change](branches/for-everyday-users.en.md#agent-permissions).
- Want to edit a file in a terminal? [Use the command-line interface (CLI) in A1 to change one line and undo it](tracks/cli/A1-cli-intro.en.md).
- New to coding? In [Stage 0](stages/00-foundations.en.md), [use Python to read data from a public API](stages/00-foundations.en.md#first-local-exercise).
- Setting up a CLI Agent or a [large language model (LLM)](stages/01-llm-basics.en.md) API? See the [setup guide](resources/setup-guide.en.md).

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

- **Using a personal agent?** [Pick an exercise by role](#keep-going-by-who-you-are). No coding needed.
- **Using a terminal or building an agent?** Start with Stages 0–2. Know the basics? Take the Stage 0 self-check.

### Shared foundations: Stages 0–2

<div class="reader-route-table" role="region" tabindex="0" aria-label="Shared foundations route comparison">
<table align="center">
<thead><tr><th scope="col" width="260">Stage</th><th scope="col">Question</th><th scope="col">What you’ll do</th></tr></thead>
<tbody>
<tr><td><strong>0</strong> · <a href="stages/00-foundations.en.md">Foundations</a></td><td>How many followers does a GitHub account have?</td><td>Read JSON (JavaScript Object Notation) data in Python and save the program with Git</td></tr>
<tr><td><strong>1</strong> · <a href="stages/01-llm-basics.en.md">LLM fundamentals</a></td><td>How does a model answer a question?</td><td>Pick a local or cloud model and ask it a question from your program</td></tr>
<tr><td><strong>2</strong> · <a href="stages/02-prompt-engineering.en.md">Prompt design</a></td><td>Do examples improve accuracy?</td><td>Ask the same question with and without examples. Try step-by-step reasoning with CoT (Chain-of-Thought)</td></tr>
</tbody>
</table>
</div>

<a id="track-a-get-work-done-with-a-cli-agent"></a>
### Track A: use an existing agent

Once you’ve checked the reminder draft against the original message in the app, you’re done. Start A1 if you want help editing project files.

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track A route comparison">
<table align="center">
<thead><tr><th scope="col" width="260">Order</th><th scope="col">Question</th><th scope="col">What you’ll do</th></tr></thead>
<tbody>
<tr><td><strong>A1</strong> · <a href="tracks/cli/A1-cli-intro.en.md">Pick a CLI agent</a></td><td>Can I let it edit a file safely?</td><td>Have it read the file, change one line, and check that you can undo the edit</td></tr>
<tr><td><strong>A2</strong> · <a href="tracks/cli/A2-cli-workflow.en.md">Build a repeatable process</a></td><td>Do I have to repeat the rules?</td><td>Save the rules in the project and try another task</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.en.md">Claude Code ecosystem</a></td><td>How can it follow a set of steps?</td><td>Write a <strong>Skill</strong> like a recipe. Start with 5.1–5.4. Sections 5.5–5.8 are optional</td></tr>
<tr><td><strong>A3</strong> · <a href="tracks/cli/A3-cli-production.en.md">Plug into real work</a></td><td>Can it check files without editing them?</td><td>Give it read-only access and see what it checked</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.en.md">Agent interfaces</a></td><td>Can it use a browser?</td><td>Ask it to open a specific demo page and verify the address</td></tr>
</tbody>
</table>
</div>

### Track B: build an agent from scratch

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track B route comparison">
<table align="center">
<thead><tr><th scope="col">Order</th><th scope="col">Question</th><th scope="col">What you’ll do</th></tr></thead>
<tbody>
<tr><td><strong>3</strong> · <a href="stages/03-tool-use-and-hello-agent.en.md">Tool Use &amp; Your First Agent Loop</a></td><td>What’s the temperature in Taipei?</td><td>Validate the city name before checking the weather. Limit the number of attempts</td></tr>
<tr><td><strong>4</strong> · <a href="stages/04-agent-frameworks.en.md">Workflow Graphs &amp; Agent Frameworks</a></td><td>Does the draft need research?</td><td>Map two paths in a framework. Either look up facts first or draft directly. Pause both for human review</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.en.md">Claude Code ecosystem</a></td><td>Can I add my own tool?</td><td>Connect it via <strong>MCP</strong> and limit what it can do</td></tr>
<tr><td><strong>6</strong> · <a href="stages/06-memory-rag.en.md">Memory and document search</a></td><td>How can it back up an answer?</td><td>Find documents first, then answer from them. This is <strong>RAG</strong> (Retrieval-Augmented Generation)</td></tr>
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
- Stage 4 first explains the **Workflow Graph**, then uses a framework to build it. If the city is given, look it up. Otherwise, ask first.
- Stage 5 · The tools and rules are part of the environment the agent works in (**Harness**).
- Stage 6 · Choosing what the model needs now is **Context Engineering**. Use long-term memory to save your preferred unit. Adding a place name to a passage before indexing it is one form of contextual retrieval.
- Stage 7 · Wait for someone to approve the weather alert before sending it (Human-in-the-loop).
- Stage 7.5 · Plan, act, then reflect on the result (Plan–Act–Reflect, or PAR loop), or ask another agent to score it against criteria (agent-as-judge).

Prompt, Context, Harness, Loop, and Graph can all work together in a single weather lookup. They are not five layers.
</details>

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/workflow.webp" width="28" height="28" alt=""> View time estimates (planning aid, not a deadline)</summary>

- **Track A** takes about 8–10 weeks for the terminal course.
- **Track B** covers the main path in about 16–22 weeks. At 5–8 hours per week, plan for 5–7 months.

The map has 10 learning stops (8 topic stages + the Stage 0 readiness check + the Stage 7.5 advanced reading stop).

</details>

### Keep going by who you are

![What would you like to try first? Pick one exercise. You can start before Stage 8.](resources/diagrams/branch-decision-tree.en.svg)

<div class="reader-route-table" role="region" tabindex="0" aria-label="What would you like to try first? Pick one exercise. You can start before Stage 8.">
<table align="center">
<thead><tr><th scope="col">Role</th><th scope="col">First exercise</th><th scope="col">What to check</th></tr></thead>
<tbody>
<tr><td>Researchers</td><td><a href="branches/for-researcher.en.md#-what-this-path-helps-you-do">Check a claim in a literature review</a></td><td>What does the number measure?</td></tr>
<tr><td>Developers</td><td><a href="branches/for-developer.en.md#-first-exercise-make-one-small-reversible-change">Edit a sentence in the README</a></td><td>Did anything else change?</td></tr>
<tr><td>Teachers</td><td><a href="branches/for-teacher.en.md#-first-exercise-draft-a-classroom-activity-you-can-check">Plan a 15-minute shadow experiment</a></td><td>Is the science correct?</td></tr>
<tr><td>Knowledge workers</td><td><a href="branches/for-knowledge-worker.en.md#-first-exercise-turn-meeting-notes-into-a-checkable-action-table">Turn meeting notes into tasks</a></td><td>Who owns each task? When is it due?</td></tr>
<tr><td>Everyday users</td><td><a href="branches/for-everyday-users.en.md#-first-exercise-turn-a-fictional-message-into-a-checkable-reminder">Draft a reminder</a></td><td>Did the agent invent a time?</td></tr>
</tbody>
</table>
</div>

<a id="-how-do-you-learn-without-getting-stuck"></a>
## <img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" alt=""> How do you learn without getting stuck?

1. **Check the goal.** Find out what you’ll make, then read the key terms and required material.
2. **Try it once.** For coding exercises, copy the command to run the offline test.
3. **Change one thing and try again.** Compare the results and check the completion criteria before moving on.

<a id="-learning-entrances-to-bookmark"></a>
<a id="-learning-resources"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> Learning resources

Stars show what to read first. Browse the [full resource list](RESOURCES.en.md) for more.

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
    <tr><td><a href="resources/courses.en.md">Course and certification map</a></td><td>Separates completion certificates, skill badges, and certification exams</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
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
<li><a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="24" height="24" /> <strong>Meta Muse</strong></a> · Personal agent across apps.</li>
<li><a href="https://grok.com/product/bot"><img class="aaz-brand-icon" src="resources/ui/brands/grok-bot.png" alt="" width="24" height="24" /> <strong>Grok Bot</strong></a> · Agent for multi-step work.</li>
</ul>

<a id="-help-improve-this-map"></a>
## <img class="course-symbol" src="resources/ui/course/integrate.webp" width="28" height="28" alt=""> Help improve this map

- Wrong content, broken links, or stale information: open an [Issue](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues).
- Adding a project or learning resource: say which Stage it teaches, and what.
- Sending a PR: read [CONTRIBUTING.en.md](CONTRIBUTING.en.md) and the [style guide](resources/style-guide.en.md) first.
- Recent changes: see [CHANGELOG.md](CHANGELOG.md).

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/tools.webp" width="28" height="28" alt=""> Expand: all the ways to contribute, and the automated checks</summary>

You can fix wording, fill in a missing trilingual mirror, report a missing topic, or maintain a Stage or role route long term. For a new GitHub project link, the automated check shows archive status, license, and last update; inclusion stays a maintainer call based on learning value.

Full roles and rules are in [CONTRIBUTORS.md](CONTRIBUTORS.md).

</details>

<a id="-key-inspirations-and-related-projects"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> Key inspirations and related projects

- [**Datawhale Hello-Agents**](https://github.com/datawhalechina/hello-agents) — for readers who want full chapters and deep hands-on work.
- [**Datawhale community**](https://github.com/datawhalechina) — a Chinese-language machine learning study community with many reliable entrances.
- [**liyupi/ai-guide**](https://github.com/liyupi/ai-guide) — a breadth-first resource hub; this repo handles the learning order instead.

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
