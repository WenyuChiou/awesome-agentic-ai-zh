# Extension Path: For Everyday Users

> [繁體中文](./for-everyday-users.md) | [简体中文](./for-everyday-users.zh-Hans.md) | **English**

> [← Back to the main route](../README.en.md) · Start here. No coding or prior lessons needed.

<!-- freshness: canonical=branches/for-everyday-users.md; verified_on=2026-08-29; scope=chat-apps,connectors,cli-agents,local-runtimes,privacy,project-status; max_age_days=90 -->

<a id="use-cases-life-scenarios--how-ai-helps"></a>
## 📌 What this path helps you do

Your friend says “by Friday.” The assistant writes “Friday at 3 p.m.” Who added the time?

[Use a fictional message](#reminder-practice). Draft only. Do not paste real names, passwords, medical records, contracts, or company secrets.

## 🎯 Learning goals

1. Say what to do, which facts to use and how to reply.
2. Choose chat, a connector, a CLI or a local model.
3. Check permissions before granting access or running commands.
4. Compare the draft with its **Source** and spot invented details.

## 🧩 Nine core terms

- **Prompt** — Your note to the assistant. Give the task, sources and format.
- **Source** — The message, picture or data you check the answer against.
- **Private Data** — Passwords, ID numbers, internal files or other people’s details.
- **Hallucination** — A claim that sounds real but lacks evidence. For example, “Friday” becomes “Friday at 3 pm.”
- **Human Review** — You check each fact, correct mistakes and decide what to use.
- **App／Connector** — Paste a message into a chat app to draft a reply. To search Gmail or Drive, connect the service and limit access. Some products call connectors apps.
- A **command-line interface (CLI)** accepts typed commands. A **CLI Agent** can run them and edit files. Limit access to read-only before reviewing its plan.
- A **large language model (LLM)** can run on your computer. In **Local LLM／Runtime**, the model answers questions and the runtime runs it.
- **Approval Gate** — The tool waits for your OK before actions like sending mail or editing files.

<!-- connector-safety:start -->
**Before connecting an account, ask four questions:**

1. **What will it read?** Grant only the data this task needs.
2. **Where will it send data?** Check which services will receive it.
3. **What can it change?** Keep an **Approval Gate** before sending mail, editing files, or paying.
4. **How do I take it back?** Find how to stop the task, revoke the connection, and delete stored data.
<!-- connector-safety:end -->

<a id="reminder-practice"></a>
## 🛠 First exercise: turn a fictional message into a checkable reminder

Paste this **fictional** message into your usual assistant. Leave your calendar disconnected.

```text
Source message:
An will give May
the poster draft
by Friday.
Event: September 12.

Write a reminder.
Use only facts in the
source message.
Do not guess.
Do not send it.

1. Draft
2. Facts copied
3. Needs confirmation
```

**Check the message.** An owes May a poster draft by Friday. The event is September 12. No time? Ask first.

Facts match, no time guessed, and nothing sent? You’re done. Try “next week, date pending” instead. Does Friday slip back in?

Over a dozen emails at once? [Have your assistant compare quotes, then check the weekly report](../CAPSTONE.en.md#track-a-project).

Scheduling? [Compare two calendars](#agent-permissions). Editing? [Try a copy in A1](../tracks/cli/A1-cli-intro.en.md).

<a id="where-to-start-4-tiers-by-how-hands-on-are-you"></a>
<a id="tier-recommendations-for-everyday-users"></a>
<a id="-choose-one-of-four-doors-for-the-job"></a>

## 🚪 Which tool should I use to draft a message, check a calendar or edit a file?

**Pick the tool that fits the job.** A chat window is enough to draft a message. Give the assistant calendar access only if it needs to check your schedule.

<div class="reader-route-table" role="region" tabindex="0" aria-label="Chat and connector entry comparison">
<table align="center">
  <thead><tr><th>Tool</th><th>Uses and precautions</th></tr></thead>
  <tbody>
    <tr><td><strong>Chat surface</strong></td><td>Draft a message, explain a passage or organize public information in chat. Remove private details before pasting and keep the original for comparison.</td></tr>
    <tr><td><strong>App／Connector</strong></td><td>Search email, files or calendars. Grant access only to what you need. Require approval before changes or sending mail.</td></tr>
  </tbody>
</table>
</div>

<a id="tier-2--cli-agents-advanced-users-willing-to-learn-the-command-line"></a>
<div class="reader-route-table" role="region" tabindex="0" aria-label="CLI and local model entry comparison">
<table align="center">
  <thead><tr><th>Tool</th><th>Uses and precautions</th></tr></thead>
  <tbody>
    <tr><td><strong>CLI Agent</strong></td><td>Organize files in a terminal. Start with read-only access to just the practice folder. Review commands and edits before approval.</td></tr>
    <tr><td><strong>Local LLM／Runtime</strong></td><td>For offline work or to keep data on your computer, choose a local model. Cloud models, web search and other online features still use the internet.</td></tr>
  </tbody>
</table>
</div>

Want to understand how models answer? See [Stage 1](../stages/01-llm-basics.en.md).

<a id="agent-permissions"></a>
<a id="-personal-agents-define-the-goal-and-boundaries-first"></a>
## <img class="course-symbol" src="../resources/ui/course/everyday-users.webp" width="28" height="28" alt=""> Personal Agents: define the goal and boundaries first

A **Personal Agent** takes a goal and works through several steps. These products use a model to decide what to do next. Access depends on the tools and permissions.

Try [An and May’s fictional example](#reminder-practice) without connecting accounts.

```text
Free on Thursday
An 14:00–15:00
May 14:30–16:00
When are both free?
Draft an invitation
to discuss the poster.
If no time fits, ask
me. Don’t book a slot
or send the invite.
```

**Check, then change one fact.** They can meet at 14:30–15:00. Now give May only 15:30–16:00. The assistant should ask for another day.

It asked first and made no edits? [Compare quotes with your assistant](../CAPSTONE.en.md#track-a-project).

On your phone, reuse one prompt for [two notices](../tracks/cli/A2-cli-workflow.en.md#cli-5). Stop after the second.

**Optional · Connect your calendar**

Check [calendar permissions](https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt). Use read-only access.

Set an **Approval Gate** before sending, publishing, deleting or paying. A prompt alone can’t enforce it.

Missing either setting? Stay disconnected. Paste the two fictional time slots and ask for a draft only.

**Claude Duet** keeps working in the background. In Taiwan and other supported regions, it works on Pro, Max, Ultra, and enabled Team plans. Disconnecting an app **does not automatically delete memory**. Try fictional data first. ([Access and data limits](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))

<small>Personal Agent products checked 2026-10-02 UTC and 2026-10-16 UTC. Connector permissions checked 2026-12-15 UTC.</small>

<a id="learn-from-source"></a>

**Learn with your assistant.** GitHub hosts code and guides. A **repository (repo)** holds files and their history.

In the [prompts.chat](https://github.com/f/prompts.chat) project guide (**README**), find the line naming ChatGPT and Claude. Paste it below this request.

```text
Ask me one question
about this line.
Wait for my answer.
Quote the line. What
did I get right?
What lacks support?
```

It lists compatible assistants. Does it promise identical answers? No. Try a guide you want to learn next.

Want a draft that sounds more like you? [Give the assistant a writing sample](../tracks/cli/A2-cli-workflow.en.md#style-practice) and see how closely it follows your style.

<a id="required-reading"></a>
## 📖 Required reading

Pick one first. Drafting? 1 or 2. Connecting apps? 3 or 4. Privacy or local setup? 5 or 6.

1. [OpenAI — Prompt engineering best practices for ChatGPT](https://help.openai.com/en/articles/10032626-how-do-i-prompt-chatgpt-effectively): make the request and context clear.
2. [Anthropic — Get started with Claude](https://support.claude.com/en/articles/8114491-get-started-with-claude): start with normal conversation and add constraints step by step.
3. [OpenAI — Apps in ChatGPT](https://help.openai.com/en/articles/11487775-connectors-in): app capabilities vary by plan, region, and workspace, plus administrator settings.
4. [Anthropic — When to use desktop and web connectors](https://support.claude.com/en/articles/11725091-when-to-use-desktop-and-web-connectors): distinguish remote connectors from local desktop extensions.
5. [Google — Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961?hl=en): check activity, human review, and third-party policies before connecting data.
6. [Ollama — FAQ](https://docs.ollama.com/faq): distinguish local execution, cloud models, web search, and the `local-only` setting.

For a systematic introduction to prompts, zero-shot, one-shot, few-shot, and verification, continue to [Stage 2 — Prompt Engineering](../stages/02-prompt-engineering.en.md).

<a id="-curated-projects"></a>
## ⭐ Curated projects and learning resources

The stars are this project's teaching ratings. Three stars mark optional examples to compare. Ratings reflect documented teaching value. We have not tested these products hands-on. Other resources were checked on `2026-08-29 UTC`. The original Personal Agent review was on `2026-10-16 UTC`.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Resources by category, use and limits">
<table align="center">
  <thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Limits</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Chat surfaces</th><td><div data-field="entry"><strong><a href="https://claude.ai">Claude</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Cloud Chat surface</div><div data-field="use">Reading, writing, and iterative discussion</div></td><td><div data-field="status">Available; commercial cloud service</div><div data-field="limits">Features vary by plan and region; compare important content with the Source</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://chatgpt.com">ChatGPT</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Cloud Chat surface</div><div data-field="use">General questions, voice, and several work entry points</div></td><td><div data-field="status">Available; commercial cloud service</div><div data-field="limits">It can still be wrong; use Human Review for high-impact output</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://gemini.google.com">Gemini</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">Google cloud Chat surface</div><div data-field="use">Questions and eligible Google service connections</div></td><td><div data-field="status">Available; commercial cloud service</div><div data-field="limits">Check activity and human review settings; do not add confidential data</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://perplexity.ai">Perplexity</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">Cloud search assistant with source links</div><div data-field="use">Finding candidate sources and starting verification</div></td><td><div data-field="status">Available; commercial cloud service</div><div data-field="limits">A citation is not proof; open each source</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="8" align="center" valign="middle" width="80">Personal Agents</th><td><div data-field="entry"><strong><a href="https://learn.chatgpt.com/docs/dots">OpenAI dots</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">Personal Agent product／official docs</div><div data-field="use">For everyday users learning ongoing tasks and approval boundaries. Teaches goals, tools, and approval boundaries with fictional data.</div></td><td><div data-field="status">Availability varies by plan; some plans are rolling out; commercial cloud service</div><div data-field="limits">Plan, age, region, and admin limits; your account may not have access yet</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://support.claude.com/en/articles/17631495-get-started-with-claude-duet">Claude Duet</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">Personal Agent product／official docs</div><div data-field="use">For everyday users comparing ongoing tasks. Teaches limiting data before approving external actions.</div></td><td><div data-field="status">Available in supported regions, including Taiwan, on Pro, Max, Ultra, and Team · commercial cloud service</div><div data-field="limits">Team must enable it. Enterprise can request private beta access. Disconnecting an app does not delete memory automatically</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/"><img class="aaz-brand-icon" src="../resources/ui/brands/muse.webp" alt='' width="24" height="24" /> Meta Muse</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">Personal Agent product／official introduction</div><div data-field="use">For everyday users and small-business owners practicing cross-app drafts. Teaches cross-app drafting and human approval before actions.</div></td><td><div data-field="status">Region-limited · includes Taiwan · commercial cloud service</div><div data-field="limits">Connectors vary by market and account. Important external actions require approval</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://docs.x.ai/grok-bot/overview"><img class="aaz-brand-icon" src="../resources/ui/brands/grok-bot.png" alt='' width="24" height="24" /> Grok Bot</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">Personal Agent product／official docs</div><div data-field="use">For everyday users comparing ongoing tasks and shared data. Teaches ongoing tasks and shared-computer data boundaries.</div></td><td><div data-field="status">Grok Bot 1.0 · plan-based access · commercial cloud service</div><div data-field="limits">Bots on one account share files and logins. Check access before sharing</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://instinct.com/">Instinct</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">Text/call personal agent</div><div data-field="use">For users comparing everyday delegation. Teaches model-training and permission boundaries.</div></td><td><div data-field="status">Commercial service; check account eligibility</div><div data-field="limits">18+; training opt-out has exceptions</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://tab.bot/">Tab</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">Messaging personal agent</div><div data-field="use">For users comparing cross-tool delegation. Teaches waitlists, payment approval, and credential separation.</div></td><td><div data-field="status">Private beta; commercial service</div><div data-field="limits">Waitlist does not guarantee access; limited-beta payments</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://www.tomo.ai/about">Tomo</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">Mapo Labs personal AI</div><div data-field="use">For goal tracking and daily planning. Teaches ongoing context and group-chat data boundaries.</div></td><td><div data-field="status">Paid plans; commercial service</div><div data-field="limits">Authorized staff may review chats; groups include others’ data</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://poke.com/">Poke</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">Startup-origin messaging personal agent</div><div data-field="use">For users comparing email/calendar automation. Teaches proactive reminders, plans, and ownership changes.</div></td><td><div data-field="status">Free/paid plans; joined Cognition</div><div data-field="limits">Check usage, extra charges, and Maximum Privacy</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Official starter and safety guides</th><td><div data-field="entry"><strong><a href="https://help.openai.com/en/articles/10032626-how-do-i-prompt-chatgpt-effectively">OpenAI Prompt Guide</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Official ChatGPT guidance</div><div data-field="use">Clear, specific, iterative prompting</div></td><td><div data-field="status">Current; official guidance</div><div data-field="limits">A good prompt cannot guarantee correctness; still verify</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://support.claude.com/en/articles/8114491-get-started-with-claude">Claude Get Started</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Official Claude introduction</div><div data-field="use">First conversation and basic controls</div></td><td><div data-field="status">Current; official guidance</div><div data-field="limits">Plans have usage limits; do not assume every feature is available</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://help.openai.com/en/articles/11487775-connectors-in">Apps in ChatGPT</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Official App／Connector guide</div><div data-field="use">Understanding search, sync, and external actions</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Capabilities and permissions differ; high-impact actions need human confirmation</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://support.google.com/gemini/answer/13594961?hl=en">Gemini Privacy Hub</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Official Gemini privacy guidance</div><div data-field="use">Checking settings before connecting Google or third-party data</div></td><td><div data-field="status">Current; official privacy guidance</div><div data-field="limits">Sensitive content may be processed; do not connect confidential data you would not want a reviewer to see</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">CLI Agents</th><td><div data-field="entry"><strong><a href="https://github.com/anthropics/claude-code">Claude Code</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Anthropic CLI Agent</div><div data-field="use">Reading, editing, and running tasks inside a chosen workspace</div></td><td><div data-field="status">Active; commercial service; repository has no standard open-source license</div><div data-field="limits">Set permissions; inspect commands and diffs before approval</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/openai/codex">Codex</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">OpenAI coding agent</div><div data-field="use">App／CLI／IDE／cloud work</div></td><td><div data-field="status">Active; repository code is Apache-2.0, while app/cloud follow their service terms</div><div data-field="limits">Use approval to limit file writes, commands, and external actions</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/anomalyco/opencode">OpenCode</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Coding agent／harness that can connect to several providers</div><div data-field="use">Multi-step model work in a terminal or desktop app</div></td><td><div data-field="status">Active; MIT</div><div data-field="limits">Providers still need accounts or API keys; use permissions and AGENTS.md to limit scope</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/google-gemini/gemini-cli">Gemini CLI</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">Google CLI Agent</div><div data-field="use">Using Gemini and tools in a terminal</div></td><td><div data-field="status">Active; Apache-2.0</div><div data-field="limits">Inspect the diff and command; a sandbox only reduces risk</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Local LLM runtimes</th><td><div data-field="entry"><strong><a href="https://github.com/ollama/ollama">Ollama</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Local model runtime</div><div data-field="use">Downloading and running models on your computer</div></td><td><div data-field="status">Active; MIT</div><div data-field="limits">Choose a local model; cloud models and web search are not local inference</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://lmstudio.ai/">LM Studio</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">Graphical local model runtime</div><div data-field="use">Loading downloaded models through a desktop interface</div></td><td><div data-field="status">Commercial; commercial desktop application</div><div data-field="limits">Local features can work offline; cloud models, search, and other cloud features still use the network</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" width="80">Prompt material</th><td><div data-field="entry"><strong><a href="https://github.com/f/prompts.chat">prompts.chat</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">Community prompt examples</div><div data-field="use">Finding sentence patterns to adapt to your job</div></td><td><div data-field="status">Active; MIT / CC0</div><div data-field="limits">Quality varies; do not paste Private Data directly</div></td></tr>
  </tbody>
</table>
</div>

Optional · [QwenPaw](https://github.com/agentscope-ai/QwenPaw) ⭐⭐⭐ (Apache-2.0) is a self-hosted personal Agent. Ask for a daily summary of three fictional to-dos. Where does the data go with a local model, cloud model, or chat app? <small>License checked · 2026-12-11 UTC</small>

<details markdown="1">
<summary>🔐 Accounts, data, permissions, and cost</summary>

- Whether an App／Connector appears depends on the **plan, region, and workspace**, device, and administrator settings. A missing feature does not mean you did something wrong.
- Before connecting, ask: what can it read, what does it send to which service, can it write back, and how do I revoke access?
- Search and drafting are usually lower-impact. Sending mail, changing a calendar, deleting files, or purchasing is a write action and must keep an Approval Gate plus human confirmation.
- Free quotas, subscriptions, and API prices change. Check the current plan shown by the product instead of relying on a fixed price in this guide.
- If you are unsure whether you may upload something, do not upload it. Publicly readable does not mean you have permission to give someone else's content to a third-party service for processing.

Personal Agent product details (2026-10-16 UTC; document checks, not hands-on tests):

- [Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) works on its own cloud computer. It uses your Claude memory, Skills, and connectors, and counts against plan usage. There is no waitlist in supported regions, including Taiwan. Check what it is about to send before approving. ([Availability announcement](https://claude.com/changelog/claude-duet-out-of-research-preview))

- [OpenAI dots](https://learn.chatgpt.com/docs/dots) is a cloud assistant that can continue tasks in the background. Try one task on made-up data, check its activity, then decide whether to share private data. Pro 100, Pro 200, and Pro 500 are available to users aged 18 and older in supported regions, including the European Economic Area, UK, and Switzerland. Plus is rolling out to users who meet the same age and region requirements. Workspaces have separate plan and admin requirements. Availability verified 2026-12-03 UTC.
- [Meta Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) can work across apps. It launched in Taiwan on **2026-12-10**. Hong Kong, South Korea, New Zealand, and the EU are also supported. Ask it to shortlist three restaurants, then decide whether to book. Meta says it asks before publishing, sending, or spending. Muse is the personal Agent, Muse Spark is the model, and Muse Code is the terminal coding agent. ([Supported markets and business connectors](https://www.facebook.com/business/news/more-ways-to-grow-your-small-business-with-muse))
- [Grok Bot](https://docs.x.ai/grok-bot/overview) works with a browser, files, and a terminal on a cloud computer. Bots on the same account share files, browser sessions, and app logins. [Grok Bot 1.0](https://grok.com/news/grok-bot-1-0) lets Team and Enterprise users share a Bot in Slack or Microsoft Teams. The X Subscription includes Grok Bot on Premium, Super, and Ultra with weekly usage shared across Grok, Grok Bot, and Grok Build. For coding, see [Grok Build](https://docs.x.ai/build/overview). ([Plan documentation](https://docs.grok.com/x-subscription/grok-bot))

<small>Claude Duet, Meta Muse, and Grok Bot checked · 2026-12-11 UTC</small>
- [Instinct](https://instinct.com/) (Spear Street Technology): accepts everyday requests by text or call, with shopping and ticket-booking examples. Its [terms](https://instinct.com/terms) require users to be 18+. Complete pricing and regional eligibility are not listed publicly; check the current account offer. Its [privacy policy](https://instinct.com/privacy-policy) permits some model training with an opt-out and exceptions. Do not assume every external action automatically waits for approval.
- [Tab](https://tab.bot/) (Terrasoft): delegates work through messages, retains previous context, and uses its own computer, browser, connected accounts, and outbound calls. It is in [private beta](https://tab.bot/terms); waitlisting guarantees neither access timing, pricing, nor features. Payments are limited-beta features. Its [security documentation](https://tab.bot/security) describes transaction-specific approval and separate credential/payment flows; do not paste passwords or card details into messages.
- [Tomo](https://www.tomo.ai/about) (Mapo Labs): a small-team personal AI with remembered context, proactive reminders, email, and calendar connections. Useful for comparing goal follow-through and everyday scheduling. Paid plans have user-dependent pricing and messaging limits. Its [privacy policy](https://www.tomo.ai/privacy) permits authorized staff to review conversations and covers data from other group-chat participants; check sharing boundaries first.
- [Poke](https://poke.com/) (The Interaction Company, now [part of Cognition](https://cognition.com/blog/interaction)): combines personal context, connected services, and proactive messages for email, calendars, and automations. [Plans](https://poke.com/pricing) include free and paid tiers; check usage limits and additional charges. Its [privacy policy](https://poke.com/privacy) excludes Maximum Privacy users’ data from model training; review settings before connecting personal accounts.

</details>

<details markdown="1">
<summary>🧪 Advanced CLI Agent and local-model steps</summary>

A safe CLI Agent start:

1. Put a few fictional files you can restore in a practice folder.
2. Use the tool’s settings to give the assistant read-only access to that folder and nothing else. If you can’t set those limits, stop here and paste only fictional content into a chat instead.
3. Ask for a dry run that lists which files it plans to change and how.
4. Review the command and the proposed changes (diff) yourself. Approve just that step and grant only the access it needs.
5. Check the result yourself. During practice, don’t let the assistant send mail, delete files, pay, push or deploy.

Official boundaries:

- [Gemini CLI tools](https://geminicli.com/docs/reference/tools/) show an action before a mutating tool runs; the [sandbox guide](https://geminicli.com/docs/cli/sandbox/) also says a sandbox is not a zero-risk guarantee.
- [OpenCode permissions](https://opencode.ai/docs/agents/) can set ask／allow／deny for edit, bash, and external folders; its [provider guide](https://opencode.ai/docs/providers/) shows that model access still needs the matching account, OAuth, API key, or environment setup.
- Ollama can enable [cloud models](https://docs.ollama.com/cloud). For local-only use, follow the FAQ and set `disable_ollama_cloud` or `OLLAMA_NO_CLOUD=1`.
- LM Studio's [offline guide](https://lmstudio.ai/docs/app/offline) says downloaded models, chats, documents, and the local server can work offline; its [privacy guide](https://lmstudio.ai/app-privacy) separates local processing from cloud models and web search.

</details>

<a id="workflows-you-can-build-by-frequency"></a>
<details markdown="1">
<summary>🧰 More workflows, alternatives, and troubleshooting</summary>

Low-risk workflows you can add slowly:

- **Language practice**: ask AI to be a conversation partner, correct only two errors at a time, and check the final explanation against your learning material.
- **Weekly-note draft**: use only notes you are willing to place in the tool; list facts before writing the summary.
- **Public article summary**: attach the original, ask each point to name its Source paragraph, and open the original yourself.
- **Fictional file cleanup** — Give the tool read-only access to the practice folder alone. Preview the new names and approve the rename only after checking them yourself.

Common problems:

- The answer invents missing facts: make the job smaller and say, “If it is unknown, put it under Needs confirmation.”
- A connector cannot find data: check permissions in the original service, the plan, the workspace administrator, and the supported surface.
- A local model is slow: try a smaller model; “it runs” does not mean “it answers correctly.”
- Not sure which tool to use? Try the first exercise in a chat window (Chat surface). Return to the table if you need calendar access, file edits or offline use.

</details>

<a id="community-notes"></a>
## ✅ Completion check and next stop

- [ ] I can choose chat, a connector, a CLI or a local model.
- [ ] I can spot a made-up time by checking the source.
- [ ] I know which private data to leave out.
- [ ] I can require approval for edits and commands.
- [ ] I can tell a product from its model and check access.

- Write clearer prompts: continue to [Stage 2](../stages/02-prompt-engineering.en.md).
- Want to edit one line in a terminal and undo it? Continue to [Track A1](../tracks/cli/A1-cli-intro.en.md).
- Distinguish Apps, Connectors, MCP, and automation: use the [knowledge-worker path](./for-knowledge-worker.en.md).
- Help improve this path: read [CONTRIBUTING.en.md](../CONTRIBUTING.en.md).
