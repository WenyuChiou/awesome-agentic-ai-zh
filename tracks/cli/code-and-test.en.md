# B4 — Every dinner takes several requests. Can you ask just once?

> [繁體中文](./code-and-test.md) | [简体中文](./code-and-test.zh-Hans.md) | **English**

<a id="b4--build-a-monthly-report-to-compare-spending"></a>
<a id="b2--you-changed-the-code-how-do-you-know-nothing-broke"></a>

> [← B3 Connect tools](../../stages/05-claude-code-ecosystem.en.md) · **Track B · Use a coding agent** · [Next: the chapter B and C share](../../stages/harness-and-loop.en.md)

<!-- freshness: canonical=tracks/cli/code-and-test.md; verified_on=2026-12-30; scope=licenses,project-status,availability; max_age_days=90 -->

The replies come in now. But for every dinner you still ask the assistant to read them, work out the day and write the message, one request at a time.

Here you’ll put those steps in order as one **workflow**, so you only have to ask once. When something is yours to decide, it stops and asks you.

The page from B3 is for people to click. The workflow is for the assistant to run, and it writes the message too. Both should arrive at the same day.

## 📌 Learning goals

- Put several steps into one workflow, special cases included.
- Decide what the assistant has to ask you first.
- Ask a second assistant to count, and find where the two differ.
- Explain what a **harness** is made of.

<a id="-entry-conditions"></a>
## 🚪 Entry requirements

Keep using the `dinner` folder from [B3](../../stages/05-claude-code-ecosystem.en.md). Joining halfway? [Download the dinner practice kit](../../examples/dinner/dinner.en.zip), unzip it, copy its `B3` folder to your desktop and rename it `dinner`.

Then copy in the three `replies` files from the kit’s `B4` folder. Three situations to try.

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

About an hour, with nothing to install. What you ask the assistant to do counts toward your plan’s usage.

</details>

## 🧩 Four core terms first

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>Think about</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">Here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>The route</th><td><strong>Workflow</strong></td><td>The steps of a job, in order, so you can follow them again.</td><td>Saved as <code>flow.md</code>.</td></tr>
<tr><td><strong>Conditional branch</strong></td><td>The result decides which path to take.</td><td>If two days tie, it stops and asks you.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Who checks</th><td><strong>Subagent</strong></td><td>Another assistant that takes on one piece of work.</td><td>It counts alone, without seeing the first answer.</td></tr>
<tr><td><strong>Human approval</strong></td><td>An important step waits until you say “OK”.</td><td>You see the message first.</td></tr>
</tbody>
</table>
</div>

## 📚 Required reading

1. <a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/07-planning-design/README.md">Microsoft: Planning Design</a>. Includes a video. Read “Task Decomposition” for Exercise 1.
2. <a href="https://www.anthropic.com/engineering/building-effective-agents">Anthropic: Building effective agents</a>. Start with how fixed workflows and agents differ. You don’t need to finish it.

<a id="ledger-b4"></a><a id="one-statement-two-totals"></a><a id="dinner-b4"></a>

## 🛠 Hands-on exercises

### Exercise 1: Write the steps as one workflow

Here’s the whole workflow. The assistant does the blue steps. You decide at the orange ones.

![The assistant reads the replies, works out the day and drafts the message. If no day works, or two days tie, it stops and asks you. The draft also waits for your OK.](../../resources/diagrams/dinner-flow.en.png)

Save this as `dinner/flow.md`. You can change the order to suit you, but **every path has to lead somewhere**. Otherwise the assistant will guess.

How is this different from a Skill? The assistant decides when a Skill fits. It uses `flow.md` only when you say so.

```markdown
# Plan one dinner

1. Read the replies
   file I name.
2. Count who is free
   each day. Drop days
   when the birthday
   guest is busy.
3. Then pick a path:
   - One day wins:
     carry on.
   - Two days tie:
     stop and ask me,
     then carry on.
   - No day works:
     stop and ask me
     about new dates.
4. Write notice.txt.
   Start with 3 lines:
   Day:
   Free:
   No reply:
   Then the message.
5. Show me the draft.
   It's done only when
   I say OK.
   Don't send it.
```

<a id="recipe-run"></a><a id="would-a-second-opinion-help"></a>
### Exercise 2: Ask once, and see which path it takes

**① Try an ordinary case first.**

```text
Follow flow.md and
plan one dinner.
Replies are in
replies.csv.
Ann is the birthday
guest.
```

It should work all the way to a finished draft, then stop and show you. Open `notice.txt`. The first three lines look like this.

```text
Day: Sat
Free: 7
No reply: Ben
```

**② Try the other two files.** Open a new chat and paste the same request, changing only the file name.

<table align="center">
<thead><tr><th scope="col">Use this file</th><th scope="col">What’s in it</th><th scope="col">What it should do</th></tr></thead>
<tbody>
<tr><td><code>replies-tie.csv</code></td><td>Saturday and Sunday both have 4</td><td>Stop and ask which day you want</td></tr>
<tr><td><code>replies-none.csv</code></td><td>Ann, the birthday guest, is busy all three days</td><td>Stop and ask about new dates</td></tr>
</tbody>
</table>

Once it stops and asks, it worked. You don’t need to answer.

**It picked a day without asking?** Make that step in `flow.md` clearer and try again. Finish with `replies.csv` once more, so `notice.txt` goes back to Saturday.

<a id="second-helper"></a>
### Exercise 3: Ask a second assistant to count

An assistant that checks its own answer tends to think the same way again. Open another chat and give it only the original replies.

```text
Read only replies.csv.
Ann is the birthday
guest.
1. How many are free
   each day?
2. Which day is best?
3. Who hasn't replied?
Don't open notice.txt.
Don't edit files.
```

Compare the answer with `notice.txt`. If they match, carry on. If they don’t, ask both to list who they counted for that day, and see whose name differs.

<details markdown="1">
<summary>Can an assistant send out a second one by itself?</summary>

Yes. Many assistants have **subagents**. Say “ask a subagent to read only replies.csv and count on its own”, and it will open another one for the job. See [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents), [Claude Code workflows](https://code.claude.com/docs/en/workflows), [/fleet in Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion) or the [comparison of assistants](../../resources/coding-agent-reference.en.md#ecosystems).

<small>Features and plan availability checked · 2026-12-30 UTC</small>

</details>

<a id="human-approval"></a>
### Exercise 4: Before it goes out, you decide

Read the draft and check four things.

- Do the day and the count match what the second assistant found?
- Are the names right? Is everyone who hasn’t replied listed?
- Does it mention anything the group shouldn’t know?
- Does it sound like you?

Ask for changes if something is off. Say “OK” only when it’s right, then post it to the group yourself.

Keep this step, even if you later connect a tool that sends messages. **You can restore a file. You can’t take back a message.**

<a id="harness-name"></a>
## 🧩 Put together, this is called a harness

Look back at your folder. You’ve already prepared quite a lot.

![The model reads what you say. Around it are rules and Skills, tools, a workflow, and permissions and approval. Together they are the harness.](../../resources/diagrams/dinner-harness.en.png)

The model reads your words and decides what to do next. The rules, tools, workflow and permissions you set up around it are together called the **harness**. If the model is the cook, the harness is the whole kitchen.

Move to a newer model, and you still have all of this. It’s worth improving bit by bit.

<a id="ledger-options"></a><a id="optional--check-the-code-change-yourself"></a><a id="-five-core-terms-first"></a>
## 🧭 Optional: Make a second project the same way

- [Build an expense tracker](../../examples/ledger/README.en.md). Import statements and total them by month. The practice kit has every version.
- [Fix a shopping list](shopping-list-lab.en.md). Start here to see what changed in the code, and to learn Git and testing.
## 📖 Want to know more? These are all free

Pick one. For the paper, the abstract is enough.

<table align="center">
<thead><tr><th scope="col">You might wonder</th><th scope="col">Try this</th></tr></thead>
<tbody>
<tr><th scope="row">When do I need a second assistant?</th><td>Course: <a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/08-multi-agent/README.md">Microsoft: Multi-Agent Design Patterns</a><br>Includes a video. Start with “Scenarios Where Multi-Agents Are Applicable”.</td></tr>
<tr><th scope="row">What other ways are there to arrange a workflow?</th><td>GitHub: <a href="https://github.com/anthropics/claude-cookbooks/tree/main/patterns/agents">examples in claude-cookbooks</a><br>Read them next to the second required reading.</td></tr>
<tr><th scope="row">Can’t it just check itself again?</th><td>Paper: <a href="https://arxiv.org/abs/2310.01798">LLMs Cannot Self-Correct Reasoning Yet</a><br>Without outside feedback, models struggle to fix their own answers, and sometimes make them worse.</td></tr>
</tbody>
</table>

<small>Checked · 2026-12-30 UTC</small>

<a id="save-point"></a><a id="exercise-1-save-first-then-edit"></a><a id="exercise-1-record-the-first-version-in-git"></a><a id="red-light"></a><a id="exercise-2-run-the-tests-and-see-a-red-light"></a><a id="ask-why"></a><a id="exercise-2-find-the-february-mistake"></a><a id="exercise-3-ask-for-the-cause-first-and-dont-change-anything-yet"></a><a id="fix-it"></a><a id="exercise-4-let-it-fix-the-program"></a><a id="check-it"></a><a id="exercise-5-check-four-things-yourself"></a><a id="try-another"></a><a id="exercise-6-try-another-food-then-undo-it"></a><a id="exercise-6-switch-months-and-reset"></a>
<a id="ledger-reading"></a><a id="-stuck-see-which-kind-of-problem-it-is"></a><a id="-unexpected-test-results"></a>

## 🎯 Curated projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Resources for workflows and dividing work" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">Category</th><th scope="col">Project</th><th scope="col">Rating</th><th scope="col">Good for</th><th scope="col">Know first</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Workflows and dividing work</th><td><a href="https://github.com/anthropics/claude-cookbooks">claude-cookbooks</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>You want official examples of workflows and teamwork</td><td>The code is Python. Read the explanations first</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want to see planning, building and checking joined into one workflow</td><td>There’s a lot in it. Read one Skill first</td></tr>
</tbody>
</table>
</div>

For more ways to hand out work, see the [subagent cookbook](../../resources/subagent-cookbook.en.md).

<small>Data checked: 2026-12-30 UTC</small>

<a id="b2-check"></a><a id="-self-check-before-b3"></a><a id="-b4-self-check"></a>

## ✅ Self-check before you move on

- [ ] I asked once, and the assistant turned `replies.csv` into `notice.txt`.
- [ ] With the other two sets of replies, it stopped and asked me.
- [ ] The second assistant’s numbers matched the first one’s.
- [ ] I can say what a harness includes.

One piece is missing. After each change, you still check by hand, and ask again if something is wrong. In the [chapter B and C share](../../stages/harness-and-loop.en.md), let it check, fix its own work, and know when to stop.
