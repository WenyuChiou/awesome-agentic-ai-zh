<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

<div align="center" markdown="1">

![Stages 0–2 are shared. Use an existing agent on Track A or build your own on Track B. The five role paths are optional.](resources/diagrams/banner.en.svg)

# awesome-agentic-ai-zh

**🤖 One map from “what is an AI agent?” to “I can build a reliable system.”**

**Pick a route, then walk it one step at a time. Concepts, exercises, and resources are already in order.**

[![License](https://img.shields.io/badge/license-MIT-blue?style=flat)](LICENSE)
[![zh-TW](https://img.shields.io/badge/語言-繁體中文-red?style=flat)](README.md)
[![zh-Hans](https://img.shields.io/badge/語言-简体中文-orange?style=flat)](README.zh-Hans.md)
[![EN](https://img.shields.io/badge/lang-English-blue?style=flat)](README.en.md)
![GitHub stars](https://img.shields.io/github/stars/WenyuChiou/awesome-agentic-ai-zh?style=flat&logo=github)
[![Docs site](https://img.shields.io/badge/線上閱讀-立即開始-2ea44f?style=flat)](https://wenyuchiou.github.io/awesome-agentic-ai-zh/)

[![Star History global rank](https://api.star-history.com/badge?repo=WenyuChiou/awesome-agentic-ai-zh&type=rank)](https://www.star-history.com/wenyuchiou/awesome-agentic-ai-zh)

</div>

> 📱 On a phone, read the [docs site](https://wenyuchiou.github.io/awesome-agentic-ai-zh/).

## 🎯 What does this map help you do?

An **AI Agent** is an AI system that can work toward your goal on its own, within the limits you set.

Start from scratch and learn to **use an existing AI agent to get work done** or **build your own**.

## 🚀 Start now

Do you want to use an existing AI agent or build your own?

<div class="reader-route-table" role="region" tabindex="0" aria-label="Do you want to use an existing AI agent or build your own?">
<table align="center">
<thead><tr><th scope="col">Track</th><th scope="col">What do you want to do?</th><th scope="col">Start here</th></tr></thead>
<tbody>
<tr><td><strong>Track A · Use an agent</strong></td><td>Use an agent to organize documents and make a to-do list.</td><td><a href="branches/for-everyday-users.en.md#-personal-agents-define-the-goal-and-boundaries-first">Meet personal agents</a></td></tr>
<tr><td><strong>Track B · Build an agent</strong></td><td>Connect your tools and data so the agent can follow your workflow or your team’s.</td><td><a href="stages/01-llm-basics.en.md">Explore language models</a></td></tr>
</tbody>
</table>
</div>

- Want to try it now? [Turn a message into a draft reminder](branches/for-everyday-users.en.md#-first-exercise-turn-a-fictional-message-into-a-checkable-reminder). No coding needed.
- New to AI agents? [Learn about language models (LLMs) in Stage 1](stages/01-llm-basics.en.md).
- New to Python, Git, or APIs? Start at [Stage 0](stages/00-foundations.en.md) and [read public data with Python](stages/00-foundations.en.md#first-local-exercise).
- Want to use an agent in your terminal (CLI Agent) or call a model from your code via an API? See the [setup guide](resources/setup-guide.en.md).

<details markdown="1">
<summary>💻 Expand: clone it to your machine</summary>

```powershell
git clone https://github.com/WenyuChiou/awesome-agentic-ai-zh.git
cd awesome-agentic-ai-zh
```

Then open `stages/00-foundations.en.md`, or jump to your first stop above.

</details>

## Stage 0 through Stage 8, plus the Stage 7.5 reading stop

![AI Agent learning map](resources/diagrams/learning-map.en.png)

The map has **8 topic stages + the Stage 0 readiness check + the Stage 7.5 advanced reading stop**: **10 learning stops** in total. Track A / B readers first check the **shared Stage 0–2 foundations**; skip Stage 0 if you already know Python, Git, and APIs. Everyday users can go straight to the role guide.

### Shared foundations: Stages 0–2

<div class="reader-route-table" role="region" tabindex="0" aria-label="Shared foundations route comparison">
<table align="center">
<thead><tr><th scope="col" width="260">Stage</th><th scope="col">What it settles</th><th scope="col">What you can do after</th></tr></thead>
<tbody>
<tr><td><strong>0</strong> · <a href="stages/00-foundations.en.md">Foundations</a></td><td>Machine and tools ready?</td><td>Call a public API in Python, read JSON (JavaScript Object Notation, a text data-exchange format), save with Git</td></tr>
<tr><td><strong>1</strong> · <a href="stages/01-llm-basics.en.md">LLM fundamentals</a></td><td>What are LLM, token, context; how do models differ?</td><td>Call an LLM and pick a cloud or local model</td></tr>
<tr><td><strong>2</strong> · <a href="stages/02-prompt-engineering.en.md">Prompt design</a></td><td>How to state goal, data, rules, output clearly?</td><td>Compare Zero-Shot, One-Shot, Few-Shot, and the boundary of CoT (Chain-of-Thought, reason through intermediate steps)</td></tr>
</tbody>
</table>
</div>

### Track A: get work done with a CLI agent

Route: `A1 → A2 → Stage 5 → A3 → Stage 8`. Stage 8 is recommended, not required for Track A Capstone.

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track A route comparison">
<table align="center">
<thead><tr><th scope="col" width="260">Order</th><th scope="col">What it settles</th><th scope="col">What you can do after</th></tr></thead>
<tbody>
<tr><td><strong>A1</strong> · <a href="tracks/cli/A1-cli-intro.en.md">Pick a CLI agent</a></td><td>What are OpenRouter, OpenCode, Pi, Ollama?</td><td>Pick a tool and finish one small task</td></tr>
<tr><td><strong>A2</strong> · <a href="tracks/cli/A2-cli-workflow.en.md">Build a repeatable process</a></td><td>How to keep rules and steps for next time?</td><td>Write project instructions, a Skill, a reusable workflow</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.en.md">Claude Code ecosystem</a></td><td>How do MCP, Skills, Plugins, Hooks, Subagents differ?</td><td>Read core 5.1–5.4; choose 5.5–5.8 only when your work needs them</td></tr>
<tr><td><strong>A3</strong> · <a href="tracks/cli/A3-cli-production.en.md">Plug into real work</a></td><td>How to safely connect tools, CI, and team process?</td><td>Integrate with least privilege, human checks, a record</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.en.md">Agent interfaces</a></td><td>How does an agent drive a browser, screen, sandbox?</td><td>Decide if a task needs CLI, browser, Computer Use, or API</td></tr>
</tbody>
</table>
</div>

### Track B: build an agent from scratch

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track B route comparison">
<table align="center">
<thead><tr><th scope="col">Order</th><th scope="col">What it settles</th><th scope="col">What you can do after</th></tr></thead>
<tbody>
<tr><td><strong>3</strong> · <a href="stages/03-tool-use-and-hello-agent.en.md">Tool Use &amp; Your First Agent Loop</a></td><td>How does a model call tools safely and continue?</td><td>Build an agent loop with a turn limit and validated arguments</td></tr>
<tr><td><strong>4</strong> · <a href="stages/04-agent-frameworks.en.md">Workflow Graphs &amp; Agent Frameworks</a></td><td>How to draw several steps as one map?</td><td>Choose between workflow, agent, graph, framework</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.en.md">Claude Code ecosystem</a></td><td>How do MCP, Skills, Plugins, Hooks, Subagents work together?</td><td>Combine tools, rules, reusable capabilities</td></tr>
<tr><td><strong>6</strong> · <a href="stages/06-memory-rag.en.md">Memory · RAG (Retrieval-Augmented Generation, retrieve information before answering)</a></td><td>How does an agent search, save, and get back what matters?</td><td>Build a minimal RAG, long-term memory, and contextual retrieval flow</td></tr>
<tr><td><strong>7</strong> · <a href="stages/07-multi-agent-production.en.md">Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable</a></td><td>How does an agent stay stable in production?</td><td>Add Eval, observability, budget, Human-in-the-loop approval, recovery</td></tr>
<tr><td><strong>7.5</strong> · <a href="stages/07.5-advanced-agentic-concepts.en.md">Advanced agentic concept map</a></td><td>Which advanced patterns are worth knowing?</td><td>Pick what you need from 12 concepts such as PAR loop and agent-as-judge</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.en.md">Agent interfaces</a></td><td>How does an agent work beyond the API?</td><td>Choose Computer Use, Browser Use, or a code sandbox</td></tr>
</tbody>
</table>
</div>

Stage 4 first explains the **Workflow Graph**, then uses a framework to build it. Stage 7 adds Eval, observability, approval, and recovery for reliability.

> 🔭 **Learning order**: Stage 2 Prompt → Stage 3 **Agent Loop** → Stage 4 **Workflow Graph** / framework → Stage 5 tools and rules → Stage 6 **Context Engineering** → Stage 7 production. Prompt, Context, Harness, Loop, and Graph work together; they are not five layers or product generations that replace one another.

Start the [Capstone](CAPSTONE.en.md) after A3 (Track A) or Stage 8, including 7.5 (Track B). [Track progress](PROGRESS.en.md).

<details markdown="1">
<summary>⏱️ View time estimates (planning aid, not a deadline)</summary>

- **Track A**: about 8–10 weeks, using an existing CLI agent to get work done.
- **Track B**: main path about 16–22 weeks; at 5–8 hours a week, usually 5–7 months.
- **Stage 5** is the tools-and-rules hub: Track A uses them, Track B combines them.
- **Stage 8** is the interface hub: Track A delegates, Track B builds them in.

The timeline is a planning aid. Finish the step in front of you; no need to read the whole map at once.

</details>

### Keep going by who you are

![What would you like to try first? Pick one exercise. You can start before Stage 8.](resources/diagrams/branch-decision-tree.en.svg)

<div class="reader-route-table" role="region" tabindex="0" aria-label="What would you like to try first? Pick one exercise. You can start before Stage 8.">
<table align="center">
<thead><tr><th scope="col">Role</th><th scope="col">First exercise</th><th scope="col">What to check</th></tr></thead>
<tbody>
<tr><td>Researchers</td><td><a href="branches/for-researcher.en.md#-first-exercise-verify-three-answers-about-one-paper">Check three answers against a paper</a></td><td>Does the paper support them?</td></tr>
<tr><td>Developers</td><td><a href="branches/for-developer.en.md#-first-exercise-make-one-small-reversible-change">Edit a sentence in the README</a></td><td>Did anything else change?</td></tr>
<tr><td>Teachers</td><td><a href="branches/for-teacher.en.md#-first-exercise-draft-a-classroom-activity-you-can-check">Plan a 15-minute shadow experiment</a></td><td>Is the science correct?</td></tr>
<tr><td>Knowledge workers</td><td><a href="branches/for-knowledge-worker.en.md#-first-exercise-turn-meeting-notes-into-a-checkable-action-table">Turn meeting notes into tasks</a></td><td>Who owns each task? When is it due?</td></tr>
<tr><td>Everyday users</td><td><a href="branches/for-everyday-users.en.md#-first-exercise-turn-a-fictional-message-into-a-checkable-reminder">Draft a reminder</a></td><td>Did the agent invent a time?</td></tr>
</tbody>
</table>
</div>

## 💡 How do you learn without getting stuck?

1. **One Stage at a time**: answer that chapter's core question first.
2. **Read the core terms and required reading first**: the exercises use them directly.
3. **Copy the first command as-is**: run the offline test first, don't retype a blank file.
4. **Change one thing at a time**: rerun the test right after, so you know what caused the result.
5. **Meet the completion check before moving on**: understanding is not the same as doing.

## 📚 Learning entrances to bookmark

Only the most-used entrances are here; the full list is in [RESOURCES.en.md](RESOURCES.en.md). Stars mean **learning priority**, not a ranking.

<div class="reader-reference-table" role="region" tabindex="0" aria-label="Learning resource comparison">
<table align="center">
  <thead><tr><th>Purpose</th><th>Entrance</th><th>When to use it</th><th>Priority</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Start</th><td><a href="resources/setup-guide.en.md">Zero-to-setup guide</a></td><td>First install and first run</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="docs/HOW_TO_USE.md">How to use this material</a></td><td>Before your first hands-on exercise</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="PROGRESS.en.md">Progress tracker</a></td><td>Want the next step, or to log what you finished</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Learn</th><td><a href="resources/glossary.en.md">Core glossary</a></td><td>You hit an unfamiliar word: token, RAG, MCP</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="examples/README.en.md">Runnable examples</a></td><td>Want to run offline tests and small cases</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="resources/cookbook.en.md">Hands-on cookbook</a></td><td>Building a Skill, MCP, Office, Zotero, or local LLM</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Look it up</th><td><a href="resources/README.en.md">Resource toolbox</a></td><td>Not sure if you need a guide, catalog, or cookbook</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="RESOURCES.en.md">Full resource list</a></td><td>Official docs, courses, communities, further reading</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="resources/cli-agents-guide.en.md">CLI agent selection guide</a></td><td>Starting Track A, or comparing CLI tools</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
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

## 🤝 Help improve this map

- Wrong content, broken links, or stale information: open an [Issue](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues).
- Adding a project or learning resource: say which Stage it teaches, and what.
- Sending a PR: read [CONTRIBUTING.en.md](CONTRIBUTING.en.md) and the [style guide](resources/style-guide.en.md) first.
- Recent changes: see [CHANGELOG.md](CHANGELOG.md).

<details markdown="1">
<summary>🧰 Expand: all the ways to contribute, and the automated checks</summary>

You can fix wording, fill in a missing trilingual mirror, report a missing topic, or maintain a Stage or role route long term. For a new GitHub project link, the automated check shows archive status, license, and last update; inclusion stays a maintainer call based on learning value.

Full roles and rules are in [CONTRIBUTORS.md](CONTRIBUTORS.md).

</details>

## 🙏 Key inspirations and related projects

- [**Datawhale Hello-Agents**](https://github.com/datawhalechina/hello-agents) — for readers who want full chapters and deep hands-on work.
- [**Datawhale community**](https://github.com/datawhalechina) — a Chinese-language machine learning study community with many reliable entrances.
- [**liyupi/ai-guide**](https://github.com/liyupi/ai-guide) — a breadth-first resource hub; this repo handles the learning order instead.

<details markdown="1">
<summary>📖 Expand: contributors and citation format</summary>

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

## ☕ Support and contact

MIT licensed, free, and public. Stars and Issues welcome.

[Buy Me a Coffee](https://buymeacoffee.com/wenyuchiou) (voluntary, no perks) · [Corporate or conditional offers](mailto:wenyuchiou1234@gmail.com?subject=Sponsorship%20and%20collaboration) · [Terms](resources/sponsorship.en.md)

[![Greptile: The War on Bugs](https://www.greptile.com/badge.svg)](https://www.greptile.com/?utm_source=oss_badge&utm_medium=readme&utm_campaign=greptile_for_open_source)

## ⭐ Star History

[![GitHub star history for this project](https://api.star-history.com/svg?repos=WenyuChiou/awesome-agentic-ai-zh&type=Date)](https://www.star-history.com/#WenyuChiou/awesome-agentic-ai-zh&Date)

## License

MIT. Maintained by [@WenyuChiou](https://github.com/WenyuChiou).
