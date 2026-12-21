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
- Tell the difference between permission to prepare a draft and permission to submit it.
- Check how much you spent on three meals and how much you can claim.

<a id="agent-types"></a>

## Is a personal agent an AI agent?

Yes. A **Personal Agent** is an AI agent that helps with daily tasks. It could summarize the replies and draft a message for the third person.

People often name agents after the work they do. One agent can fill several roles.

| Common use | What you could ask it to do |
| :--- | :--- |
| **Personal Agent** | Organize my meal expenses. Show me a draft before submitting anything. |
| **Coding Agent** | Fix this error and run the tests again. |
| **Research Agent** | Find studies that support this claim and link to the original papers. |
| **Business Workflow Agent** | Route each customer question to the right team. Ask a colleague if you’re unsure. |

<a id="-core-terms"></a>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" alt=""> Core Terms

You’re back from a business trip. How does your agent know which meals you can claim? How far can it go on your behalf?

- A **prompt** is what you ask the agent to do, such as “List my meal expenses. Don’t submit anything yet.”
- A **language model** is like the agent’s brain. It reads the request and the expenses, then suggests what to do next.
- A **tool** is a function the agent can use, such as a calculator that adds up expenses.
- **Memory** lets an agent reuse information you agreed to save, such as your preferred report format.
- **Permissions** determine what the agent can read or do. Access to receipts doesn’t necessarily let it submit a claim.

<a id="agent-harness"></a>

## <img class="course-symbol" src="../resources/ui/course/workflow.webp" width="28" height="28" alt=""> How do the model and tools work together?

Suppose an expense assistant has a calculator and needs your approval to submit claims. The model picks the meals. The system checks permissions, runs the calculator, returns the total to the model and waits for you to approve the draft.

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

Paste the sample amounts. No receipts or bank account needed. For real claims, check the app settings for file access and submission rights. Saying “don’t submit yet” leaves those permissions unchanged.

<a id="expense-practice"></a>
<a id="-make-an-expense-tracker"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" alt=""> Practice with a meal expense report

Open a new chat in the AI assistant you normally use. A chat is all you need.

```text
On a business trip, I spent NT$80 on breakfast, NT$120 on lunch and NT$150 on dinner.
Put the three meals in a table and calculate the total.
Show me the draft here. Don’t submit anything.
```

The total should be **NT$350**. Keep a copy of the original list. Then paste this into the same chat.

```text
I got lunch wrong. It was NT$130. Dinner was personal, so I can’t claim it.
Keep all three meals in the list and mark which ones I can claim.
Show me the total spent and the amount I can claim separately. Draft only.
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
- [ ] I can explain why I spent NT$360 but can only claim NT$210.
- [ ] I know how to check whether the agent has permission to submit a claim.

## What’s next?

You told the assistant dinner was personal. What if a key fact is missing? In <a href="01-llm-basics.en.md" target="_self">Stage 1</a>, see what the language model can tell from two replies.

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
