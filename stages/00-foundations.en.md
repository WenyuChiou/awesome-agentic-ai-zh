# Stage 0 — What is an AI agent?

> [繁體中文](./00-foundations.md) | **English** | [简体中文](./00-foundations.zh-Hans.md)

<a id="stage-0--foundations"></a>

<div class="aaz-stage-start" markdown="1">

You ask an AI assistant to set up a meeting. Only two of the three people reply. Should it pick a time or ask the third person first?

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

- Explain what an AI agent is and give an everyday example.
- Explain how the assistant uses a calculator to add up meal costs.
- Explain why an assistant that can read receipts may still need permission to submit a claim.
- Check how much you spent on three meals and how much you can claim.

<a id="agent-types"></a>

## Is a personal agent an AI agent?

Yes. A **Personal Agent** is an AI agent that helps with daily tasks. It could summarize the replies and suggest how to ask the third person.

People often name agents after the work they do. One agent can fill several roles.

| Common use | What you could ask it to do |
| :--- | :--- |
| **Personal Agent** | List my meal expenses in a table and add them up. |
| **Coding Agent** | Fix this error and run the tests again. |
| **Research Agent** | Find studies that support this claim and link to the original papers. |
| **Business Workflow Agent** | Route each customer question to the right team. Ask a colleague if you’re unsure. |

<a id="-core-terms"></a>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" alt=""> Core Terms

You’re back from a business trip. How does your agent know which meals you can claim? How far can it go on your behalf?

<div class="reader-core-terms" role="region" tabindex="0" aria-label="Five terms for meal expenses">
<table align="center">
  <thead><tr><th scope="col">First question</th><th scope="col">Core term</th><th scope="col">Plain meaning</th><th scope="col">In this example</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">What do you need?</th><td><strong>prompt</strong></td><td>The request you give the assistant.</td><td>“How much did I spend on meals during this trip?”</td></tr>
    <tr><td><strong>language model</strong></td><td>Like the agent’s brain, it reads your request and suggests a next step.</td><td>It can tell you want a total. Prices alone don’t tell it which meal was personal.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">What can the agent do?</th><td><strong>tool</strong></td><td>A program that does a specific job for the agent.</td><td>A calculator adds up the costs. It can’t set company policy.</td></tr>
    <tr><td><strong>Memory</strong></td><td>Like notes the agent can look up later.</td><td>If you agree to save your report format, the agent can reuse it next time.</td></tr>
    <tr><td><strong>Permissions</strong></td><td>Rules for what the assistant can read or do.</td><td>Access to receipts doesn’t necessarily let it submit a claim.</td></tr>
  </tbody>
</table>
</div>

<a id="agent-harness"></a>

## <img class="course-symbol" src="../resources/ui/course/workflow.webp" width="28" height="28" alt=""> How do the model and tools work together?

The model picks out the meal expenses to add up. The system checks permissions, uses a calculator and sends the total back to the model. If your company requires your approval, the system waits for it before submitting the claim.

The code and rules that handle these steps form the **Agent Harness**.

**AI Agent ≈ Model + Harness**

<div class="agent-parts" role="region" tabindex="0" aria-label="How the model and harness work together on an expense report">
<table align="center">
<thead><tr><th scope="col">Which part?</th><th scope="col">What happens?</th></tr></thead>
<tbody>
<tr><td><img class="course-symbol" src="../resources/ui/course/model.webp" width="32" height="32" alt=""> <strong>Model</strong></td><td>Choose which meals to add <a href="01-llm-basics.en.md" target="_self">Stage 1</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/tools.webp" width="32" height="32" alt=""> <strong>Harness · Tools</strong></td><td>Get the total from a calculator <a href="03-tool-use-and-hello-agent.en.md" target="_self">Stage 3</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/check.webp" width="32" height="32" alt=""> <strong>Harness · Approval</strong></td><td>Wait for approval before submitting <a href="07-multi-agent-production.en.md#agent-harness" target="_self">Stage 7</a></td></tr>
</tbody>
</table>
</div>

Want it to remember your report format? Save <a href="06-memory-rag.en.md" target="_self">Stage 6 on memory</a> for later.

### Does the assistant need my files?

Paste the sample amounts. No receipts or bank account needed. For real claims, check the app settings for file access and submission rights.

<a id="expense-practice"></a>
<a id="practice-with-a-meal-expense-report"></a>
<a id="-practice-with-a-meal-expense-report"></a>
<a id="-make-an-expense-tracker"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" alt=""> Practice: Meal costs

Open a new chat in the AI assistant you normally use. A chat is all you need.

```text
Meals on my work trip
Breakfast NT$80
Lunch NT$120
Dinner NT$150

Show a table and total.
```

The total should be **NT$350**. Keep a copy of the original list. Then paste this into the same chat.

```text
I got the price wrong.
Lunch cost NT$130.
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
| Total spent | 80 + 130 + 150 = **NT$360** |
| Amount to claim | 80 + 130 = **NT$210** |

You spent NT$150 on dinner, so it stays on the list. You pay for it yourself and leave it out of the claim.

What if you said “I don’t know if I can claim dinner”? Check whether the assistant asks you or marks it as unconfirmed.

<a id="-completion-check"></a>

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" alt=""> Completion Check

- [ ] I can give an example of how a personal agent can help me.
- [ ] I can explain which amounts the model picks and how the Harness passes them to the calculator.
- [ ] I know how to check whether the agent has permission to submit a claim.
- [ ] I can explain why I spent NT$360 but can only claim NT$210.

## What’s next?

The price alone doesn’t tell you whether you can claim dinner. Can two replies tell you when all three people are free? See how a language model answers in <a href="01-llm-basics.en.md" target="_self">Stage 1</a>.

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
