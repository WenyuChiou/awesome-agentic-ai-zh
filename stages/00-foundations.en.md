# Stage 0 — What is an AI agent?

> [繁體中文](./00-foundations.md) | **English** | [简体中文](./00-foundations.zh-Hans.md)

<a id="stage-0--foundations"></a>

<div class="aaz-stage-start" markdown="1">

You and a friend are planning five days and four nights in Tokyo. Suppose it rains on day three. What could you do instead of going to the park?

An **AI agent** is a system that works toward a goal you give it. After each step, it looks at the result and decides whether to continue, try something else, or stop and ask you.

<div class="aaz-start-actions">
<a class="aaz-primary" href="#expense-practice" target="_self">Try a meal expense report</a>
</div>
</div>

<a id="when-to-skip-this-stage"></a>

## Where should I start?

Read on, [draft a reminder](../branches/for-everyday-users.en.md#reminder-practice), or [explore language models](01-llm-basics.en.md).

<a id="-learning-goals"></a>

## <img class="course-symbol" src="../resources/ui/course/goal.webp" width="28" height="28" alt=""> Learning Goals

- Give an example of a personal agent changing plans based on what it finds.
- Name a **tool** that can check opening hours and explain who checks **permissions**.
- Explain why the agent should ask before buying a ticket.
- Check how much you spent on three meals and how much you can claim.

<a id="agent-types"></a>

## Is a personal agent an AI agent?

Yes. A **Personal Agent** helps with everyday tasks. You ask it to find somewhere to go on a rainy day. If it can look up opening hours, here’s what it might do.

1. Check a nearby art gallery and find it’s closed that day.
2. Find a museum that’s open but charges admission.
3. Show you the ticket price and ask if you want to pay it.

**Checking a price and buying a ticket are two separate actions.** You only asked for ideas. Even with the tools and permission to buy tickets, the agent still needs your approval for this purchase.

These four roles can overlap.

| Common use | What you could ask it to do |
| :--- | :--- |
| **Personal Agent** | Find an indoor attraction for a rainy day. |
| **Coding Agent** | Fix this error and run the tests again. |
| **Research Agent** | Find studies that support this claim and link to the original papers. |
| **Business Workflow Agent** | Route each customer question to the right team. Ask a colleague if you’re unsure. |

<a id="-core-terms"></a>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" alt=""> Core Terms

How does the agent get from your request to a ticket price?

<div class="reader-core-terms" role="region" tabindex="0" aria-label="Five terms for planning a trip">
<table align="center">
  <thead><tr><th scope="col">First question</th><th scope="col">Core term</th><th scope="col">Plain meaning</th><th scope="col">In this example</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">What do you need?</th><td><strong>prompt</strong></td><td>The request you give the assistant.</td><td>“If it rains, find me somewhere indoors.”</td></tr>
    <tr><td><strong>language model</strong></td><td>Like the agent’s brain, it reads your request and suggests a next step.</td><td>It can suggest a gallery. Opening hours need a separate check.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">What can the agent do?</th><td><strong>tool</strong></td><td>A program that does a specific job for the agent.</td><td>A browser can check the gallery’s website for hours.</td></tr>
    <tr><td><strong>Memory</strong></td><td>Like notes the agent can look up later.</td><td>With your consent, some assistants can remember that you like art shows.</td></tr>
    <tr><td><strong>Permissions</strong></td><td>Rules for what the assistant can read or do.</td><td>Read-only access lets it check prices but prevents purchases.</td></tr>
  </tbody>
</table>
</div>

<a id="agent-harness"></a>

## <img class="course-symbol" src="../resources/ui/course/workflow.webp" width="28" height="28" alt=""> How do the model and tools work together?

The model suggests checking opening hours. The system checks permissions, runs the browser tool and gives the result to the model. If the gallery is closed, the model can suggest checking another venue.

The code and rules that coordinate these steps form the **Agent Harness**.

**AI Agent ≈ Model + Harness**

<div class="agent-parts" role="region" tabindex="0" aria-label="How the model and harness work together on a trip">
<table align="center">
<thead><tr><th scope="col">Which part?</th><th scope="col">What happens?</th></tr></thead>
<tbody>
<tr><td><img class="course-symbol" src="../resources/ui/course/model.webp" width="32" height="32" alt=""> <strong>Model</strong></td><td>Suggest checking hours <a href="01-llm-basics.en.md" target="_self">Stage 1</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/tools.webp" width="32" height="32" alt=""> <strong>Harness · Tools</strong></td><td>Check the website <a href="03-tool-use-and-hello-agent.en.md" target="_self">Stage 3</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/check.webp" width="32" height="32" alt=""> <strong>Harness · Approval</strong></td><td>Wait for your approval to buy <a href="07-multi-agent-production.en.md#agent-harness" target="_self">Stage 7</a></td></tr>
</tbody>
</table>
</div>

Want it to remember your preferences? See <a href="06-memory-rag.en.md" target="_self">Stage 6 on memory</a> for later.

### Does the assistant need my files?

The venue and date are enough to look up hours. Before sharing your itinerary, check which files the assistant can read.

<a id="expense-practice"></a>
<a id="practice-with-a-meal-expense-report"></a>
<a id="-practice-with-a-meal-expense-report"></a>
<a id="-make-an-expense-tracker"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" alt=""> Practice: Meal costs

After a work trip, you need to know what you spent and what you can claim. Paste this into a new chat with your usual assistant. No receipts or bank account needed.

```text
Meals on my work trip
Breakfast TWD 80
Lunch TWD 120
Dinner TWD 150

Show a table and total.
```

80 + 120 + 150 = **TWD 350**. Save the original list, then paste this into the same chat.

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

Dinner was personal. Keep its TWD 150 in the list and the total spent.

If you haven’t said whether you can claim dinner, the assistant should ask or mark it as unconfirmed.

<a id="-completion-check"></a>

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" alt=""> Completion Check

- [ ] I can suggest what a personal agent could do when the gallery is closed.
- [ ] I can name a tool for checking hours and explain what the Harness checks.
- [ ] I can explain why looking up prices doesn’t authorize a purchase.
- [ ] I can explain why I spent TWD 360 but can only claim TWD 210.

## What’s next?

A calculator can add. When you say “I got lunch wrong,” how does the assistant know which number to change? Explore language models in <a href="01-llm-basics.en.md" target="_self">Stage 1</a>.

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

## Optional guides

Using an app? Skip these.

- <a href="../resources/github-guide.en.md" target="_self">Getting started with GitHub</a>　Find instructions or contribute an edit.
- <a href="../resources/first-python.en.md" target="_self">Run your first Python example</a>　Fetch data and save your work.

<a href="01-llm-basics.en.md" target="_self">Next chapter　Language models →</a>
