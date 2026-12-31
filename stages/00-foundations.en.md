# Stage 0 — What is an AI agent?

> [繁體中文](./00-foundations.md) | [简体中文](./00-foundations.zh-Hans.md) | **English**

<a id="stage-0--foundations"></a>

<div class="aaz-stage-start" markdown="1">

You and a friend have five days and four nights in Tokyo. If it rains on day three, what could replace the park visit?

An **AI agent** is a system that works toward a goal you give it. After each step, it looks at the result and decides whether to continue, try something else, or stop and ask you.

What if you got one meal wrong? Check the math yourself.

<div class="aaz-start-actions">
<a class="aaz-primary" href="#expense-practice" target="_self">Try a meal expense report</a>
</div>
</div>

<a id="when-to-skip-this-stage"></a>
<a id="where-should-i-start"></a>

## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> Where should I start?

New here? Read on. Used AI before? <a href="../tracks/personal/A1-read-messages.en.md">Sort a week of messages</a> or <a href="01-llm-basics.en.md"><strong>explore language models</strong></a>.

<a id="-learning-goals"></a>

## <img class="course-symbol" src="../resources/ui/course/goal.webp" width="28" height="28" align="absmiddle" alt=""> Learning goals

- Give an example of an agent changing plans.
- Name a **tool** that can check opening hours and explain who checks **permissions**.
- Explain why it should ask before buying a ticket.
- Check how much you spent on three meals and how much you can claim.

<a id="agent-types"></a><a id="is-a-personal-agent-an-ai-agent"></a>

## <img class="course-symbol" src="../resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> Is a personal assistant an AI agent?

Yes. **Meta Muse** and **Grok Bot** are two examples. Roles can overlap.

<div class="reader-table-picker agent-examples" markdown="1">

| Agent roles, examples and what to ask |
| :--- |
| <span class="agent-role"><strong>Personal Agent</strong></span><br /><span class="agent-task"><a class="agent-product" href="https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/"><img class="aaz-brand-icon" src="../resources/ui/brands/muse.webp" alt="" width="24" height="24" align="absmiddle" /> <strong>Meta Muse</strong></a><br class="product-break" /><a class="agent-product" href="https://docs.grok.com/grok-bot/overview"><img class="aaz-brand-icon" src="../resources/ui/brands/grok-bot.png" alt="" width="24" height="24" align="absmiddle" /> <strong>Grok Bot</strong></a><br />“If it rains, find two museums we can visit instead of the park.”</span> |
| <span class="agent-role"><strong>Conversational Agent</strong></span><br /><span class="agent-task"><a class="agent-product" href="https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> <strong>ChatGPT</strong></a><br />Once it finds two museums, ask “Which is closer to a station? I’d rather not walk far.”</span> |
| <span class="agent-role"><strong>Coding Agent</strong></span><br /><span class="agent-task"><a class="agent-product" href="https://antigravity.google/"><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Google Antigravity</strong></a><br class="product-break" /><a class="agent-product" href="https://openai.com/codex/"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Codex</strong></a><br />“Why did the app count this meal twice? Fix it and rerun the test.”</span> |
| <span class="agent-role"><strong>Business Workflow Agent</strong></span><br /><span class="agent-task"><a class="agent-product" href="https://trailhead.salesforce.com/content/learn/modules/agentforce-deployment-quick-look/set-up-the-messaging-connection"><img class="aaz-brand-icon" src="../resources/ui/brands/salesforce.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Salesforce Agentforce</strong></a><br />“If you can’t handle a refund request, pass it to a support rep.”</span> |

</div>

For Monday hours, ask ChatGPT’s <a href="https://openai.com/index/introducing-deep-research/">deep research</a> to compare museum notices and cite them. Here it acts as a **Research Agent**.

How might Meta Muse change your itinerary?

1. Check a nearby art gallery and find it’s closed that day.
2. Find a museum that’s open but charges admission.
3. Show you the ticket price and ask if you want to pay it.

Take a step, look at the result, decide what’s next. That’s an **agent loop**.

**Checking a price doesn’t authorize a purchase.** Even with booking access, it needs your approval to buy.

<a id="-core-terms"></a>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> Core terms

<div class="reader-core-terms" role="region" tabindex="0" aria-label="Five terms for planning a trip">
<table align="center">
  <thead><tr><th scope="col">First question</th><th scope="col">Core term</th><th scope="col">Plain meaning</th><th scope="col">In this example</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">What do you need?</th><td><strong>prompt</strong></td><td>The request you give the assistant.</td><td>“If it rains, find me somewhere indoors.”</td></tr>
    <tr><td><strong>language model</strong></td><td>Like the agent’s brain, it reads your request and suggests a next step.</td><td>It can suggest a gallery. Opening hours need a separate check.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">What can the agent do?</th><td><strong>tool</strong></td><td>A program that does a specific job for the agent.</td><td>A browser can check the gallery’s website for hours.</td></tr>
    <tr><td><strong>memory</strong></td><td>Like notes the agent can look up later.</td><td>With your consent, some assistants can remember that you like art shows.</td></tr>
    <tr><td><strong>permissions</strong></td><td>Rules for what the assistant can read or do.</td><td>Read-only access lets it check prices but prevents purchases.</td></tr>
  </tbody>
</table>
</div>

<a id="agent-harness"></a>

## <img class="course-symbol" src="../resources/ui/course/workflow.webp" width="28" height="28" align="absmiddle" alt=""> How do the model and tools work together?

The model suggests checking opening hours. The system checks permissions, runs the browser tool and gives the result to the model. If the gallery is closed, the model can suggest checking another venue.

The code and rules behind these steps form the **Agent Harness**. Saying “ask me first” isn’t enough. Turn permissions off in settings.

**AI Agent ≈ Model + Harness**

<div class="agent-parts" role="region" tabindex="0" aria-label="How the model and harness work together on a trip">
<table align="center">
<thead><tr><th scope="col">Which part?</th><th scope="col">What happens?</th></tr></thead>
<tbody>
<tr><td><img class="course-symbol" src="../resources/ui/course/model.webp" width="32" height="32" align="absmiddle" alt=""> <strong>Model</strong></td><td>Suggest checking hours <a href="01-llm-basics.en.md" target="_self">Stage 1</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/tools.webp" width="32" height="32" align="absmiddle" alt=""> <strong>Harness · Tools</strong></td><td>Check the website <a href="tools-and-skills.en.md" target="_self">Stage 3</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/check.webp" width="32" height="32" align="absmiddle" alt=""> <strong>Harness · Approval</strong></td><td>Wait for your approval to buy <a href="tools-and-skills.en.md#tool-or-ask" target="_self">Stage 3</a></td></tr>
</tbody>
</table>
</div>

Want it to remember your preferences? See the <a href="tools-and-skills.en.md#remember-and-forget" target="_self">memory exercise in Stage 3</a>.

### Does the assistant need my files?

The venue and date are enough to look up hours. Before you share your itinerary, check which files it can read.

<a id="expense-practice"></a>
<a id="practice-with-a-meal-expense-report"></a>
<a id="-practice-with-a-meal-expense-report"></a>
<a id="-make-an-expense-tracker"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""> Practice: Meal costs

Filing expenses after a trip? If you correct lunch, will the total be right? Try this in a new chat. A free account works. No receipts or bank account.

```text
Meals on my work trip
Breakfast TWD 80
Lunch TWD 120
Dinner TWD 150

Show a table and total.
```

80 + 120 + 150 = **TWD 350**. Now paste this into the same chat.

```text
I got lunch wrong.
Lunch cost TWD 130.
I can claim breakfast
and lunch.
Dinner was personal.
I can’t claim it.

Keep all three meals.
Mark what I can claim.
How much did I spend?
How much can I claim?
```

### How do I know the total is right?

| What to check | Do the math yourself |
| :--- | :--- |
| Total spent | 80 + 130 + 150 = **TWD 360** |
| Amount to claim | 80 + 130 = **TWD 210** |

**Got TWD 210?** Check that dinner still counts as spending.

If you haven’t said whether you can claim dinner, it should ask or mark it as unconfirmed.

<a id="-completion-check"></a>

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" align="absmiddle" alt=""> Completion check

- [ ] I can suggest what an agent could do when the gallery is closed.
- [ ] I can name a tool for checking hours and explain what the Harness checks.
- [ ] I can explain why a price check doesn’t authorize a purchase.
- [ ] I can explain why I spent TWD 360 but can only claim TWD 210.

<a id="whats-next"></a>

## <img class="course-symbol" src="../resources/ui/course/launch.webp" width="28" height="28" align="absmiddle" alt=""> What’s next?

- **Use one first:** On <a href="../tracks/personal/A1-read-messages.en.md">Track A</a>, sort next week’s messages on your phone (30 minutes).
- **Understand it first:** If you say “I got lunch wrong,” how does it know which number to change? See <a href="01-llm-basics.en.md" target="_self">Stage 1</a>. Tracks B and C start there too.

<a id="find-a-project"></a>
<a id="-find-an-open-source-tool"></a>
<a id="developer-tools"></a>
<a id="development-and-collaboration-terms"></a>
<a id="first-local-exercise"></a>
<a id="-hands-on-practice-build-a-small-github-data-tool"></a>
<a id="first-commit-author"></a>
<a id="program-check"></a>
<a id="share-changes"></a>
<a id="learning-resources"></a>
<a id="-curated-learning-resources"></a>

<a id="optional-guides"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> Optional: GitHub and Python

Using an app? Skip these.

- <a href="../resources/github-guide.en.md" target="_self">Getting started with GitHub</a>　Find instructions or suggest edits.
- <a href="../resources/first-python.en.md" target="_self">Run your first Python example</a>　Fetch data, save your work.

<a href="01-llm-basics.en.md" target="_self">Next chapter　Language models →</a>
