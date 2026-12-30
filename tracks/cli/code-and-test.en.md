# B4 — Build a monthly report to compare spending

> [繁體中文](./code-and-test.md) | [简体中文](./code-and-test.zh-Hans.md) | **English**

<a id="b2--you-changed-the-code-how-do-you-know-nothing-broke"></a>

> [← B3 Import statements](../../stages/05-claude-code-ecosystem.en.md) · **Track B · Use a coding agent** · [Next: Shared by B and C](../../stages/harness-and-loop.en.md)

<!-- freshness: canonical=tracks/cli/code-and-test.md; verified_on=2026-12-30; scope=licenses,project-status,availability; max_age_days=90 -->

You spent 560 in January. How much can you claim? Instead of copying entries to a separate sheet every month, you could add a “Download claim list” button to your page.

## 📌 Learning goals

- Connect imports, categories and calculations in a reusable workflow.
- List and download only the selected entries for the month.
- Decide when the assistant should stop.
- Switch months and check both net spending and claims.

<a id="-entry-conditions"></a>
## 🚪 Entry requirements

Continue with [B3](../../stages/05-claude-code-ecosystem.en.md#ledger-b3). Reloading resets the entries. If February is empty, import A and B once each. The page is free. Agent charges depend on your plan.

[Download Daybook](../../examples/ledger/ledger.en.zip) · [Which version?](../../examples/ledger/README.en.md)

<a id="ledger-b4"></a>

## One statement, two totals

**Net spending** is all expenses minus refunds. **Claims** include only checked items. Dinner still counts as spending when you pay for it yourself.

Picking a file, previewing it, importing it and adding up each month is a **workflow**. Known merchants get a category. Others still count but wait for you to sort them. Draw these two paths and you have a **graph**.

```text
Edit only index.html.
Chart each month by
category. Compare net
spending to last month
or flag missing data.
Show unknown shops as
unsorted. Count them.

List checked items for
that month by date,
name and amount. Add a
total and a text file
download. If empty,
show 0 and disable
the download button.
```

![January net spending is 560. Only breakfast at 80 and lunch at 130 are selected, so the downloaded list totals 210.](../../examples/ledger/screens/B4.en.png)

Compare your own page with `B4/index.html`.

1. Choose January and select “Download claim list.” The text file should contain only breakfast (80) and lunch (130), totaling **210**. Net spending is **560**.
2. Switch to February. Neither item is selected. Claims are **0** and the download is disabled. Net spending is **180**, down **380** from January. If you see just 60, check for the unsorted 120.

### Would a second opinion help?

You can do the arithmetic yourself. To try two agents, let only the first edit a copy. Give the second the five original January entries and their checkbox states. Leave out the page totals.

```text
Use my entries only.
List selected January
items and add them up.
Ask for missing data.
Do not edit files.
```

![One assistant edits a copy, another adds up selected January entries independently. Compare both the items and the total of 210.](../../resources/diagrams/ledger-team.en.png)

The **harness** controls what each agent can read or edit. Give the checker read-only access. If totals differ, find the first mismatched item, fix it and compare again. This cycle of acting, checking and deciding what to do next is a **loop**. Pause after three unsuccessful attempts. A **hook** can trigger a check automatically when a file is saved.

<details markdown="1">
<summary>Optional · How different tools divide the work</summary>

**Want to split the work?** See [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents), [Claude Code workflows](https://code.claude.com/docs/en/workflows), [Copilot CLI /fleet](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion) or the [B3 comparison](../../stages/05-claude-code-ecosystem.en.md#ecosystems).

Antigravity’s [/goal](https://antigravity.google/docs/commands/goal/) works toward an outcome without a built-in iteration cap. [/swarm](https://antigravity.google/docs/swarm/) adds a shared board. It is in preview and uses quota faster. Paid [/teamwork](https://antigravity.google/docs/teamwork/) suits multi-day projects.

In the [Codex CLI](https://developers.openai.com/codex/cli/slash-commands/), `/goal` lets you set, pause or resume a goal. A regular chat is enough for this report.

<small>Features and plan availability checked · 2026-12-30 UTC</small>

</details>

If the assistant tries to edit the source statements, should you let it? Continue to the [shared B and C lesson](../../stages/harness-and-loop.en.md).

Browse the [resources](#ledger-reading) or try finding a mistake that is easy to miss.

<a id="recipe-run"></a>

<a id="ledger-options"></a>
## Optional · Check the code change yourself

What if the total looks wrong? The kit includes `lab/index.html`, a practice copy with a deliberate month mix-up.

## 🧩 Five core terms first

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">When you use it</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">How you use it here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Find what is wrong</th><td><strong>Bug</strong></td><td>The program does what was written, but what was written isn’t what you want.</td><td>January’s breakfast shows up in February.</td></tr>
<tr><td><strong>Test</strong></td><td>An exam with the questions and correct answers written in advance.</td><td>Switch to February and expect 0 to claim.</td></tr>
<tr><td><strong>Red light, green light (fail/pass)</strong></td><td>One wrong answer means a red light. Only all correct means a green light.</td><td>For this check, 210 fails and 0 passes.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Keep a way back</th><td><strong>Git (version control)</strong></td><td>Like the save feature in a game.</td><td>Compare what changed, or go back to how things were.</td></tr>
<tr><td><strong>Commit</strong></td><td>A snapshot of the changes you selected.</td><td>Commit before editing and again when tests pass.</td></tr>
</tbody>
</table>
</div>

## 📚 Required reading

For the optional lab.

1. [Commit and compare versions in Git](../../resources/github-guide.en.md#share-changes). Find an earlier version.
2. [Claude Code: let the assistant check its own work](https://code.claude.com/docs/en/best-practices). See why it helps to give any assistant tests.
3. [Python unittest](https://docs.python.org/3/library/unittest.html) goes with the [optional shopping list lab](shopping-list-lab.en.md#recipe-run) if you want automated tests.

## 🛠 Hands-on exercises

Copy `lab/index.html` into a new empty folder. Open only that folder in your assistant. You can check all six steps in a browser. Git is optional.

<details markdown="1">
<summary>First time using Git?</summary>

Here is the [setup guide](../../resources/first-python.en.md#first-local-exercise). In a terminal type `cd` and a space, drag in your new folder and press Enter. With `ls`, check that you see only `index.html`. If this is inside another project, stick to an ordinary backup.

</details>

<a id="exercise-1-save-first-then-edit"></a>
<a id="save-point"></a>

### Exercise 1: Record the first version in Git

Keep the original `lab/index.html` so you can copy it again. If you use Git, the first commit should report `1 file changed`.

<details markdown="1">
<summary>How can I save the original version?</summary>

```bash
git init
git add index.html
git commit -m "Start"
```

If you see `Author identity unknown`, see [author setup](../../resources/first-python.en.md#first-commit-author).

</details>

<a id="red-light"></a>

<a id="exercise-2-run-the-tests-and-see-a-red-light"></a>
### Exercise 2: Find the February mistake

Open the copy in a browser. Choose February. Both entries are unchecked but “Claim this month” still shows 210. Look at the dates on those two claims.

<details markdown="1">
<summary>Why is net spending still correct?</summary>

The February entries are 60 and 120. They add up to 180. Only the claim list includes January’s breakfast and lunch by mistake.

</details>

<a id="ask-why"></a>

### Exercise 3: Ask for the cause first, and don’t change anything yet

Try [read-only mode](A1-cli-intro.en.md#permission-modes) and trace both numbers.

```text
No February expenses
are checked. Why can
I still claim 210?
Which two entries got
included? How does the
code pick a month?
Do not edit yet.
```

<details markdown="1">
<summary>Does the explanation hold up?</summary>

Match the dates and amounts the agent identified to the untouched sample entries.

</details>

<a id="fix-it"></a>

### Exercise 4: Let it fix the program

Once you understand the cause, [allow edits](A1-cli-intro.en.md#switch-mode) to this page.

```text
Edit only index.html.
List checked items
from the chosen month
only. Keep the data
and net spending math
unchanged.
```

<details markdown="1">
<summary>What if it just sets the total to 0?</summary>

Switch back to January. Ask how the program now picks items for each month before trying again.

</details>

<a id="check-it"></a>

### Exercise 5: Check four things yourself

Reload and check two numbers per month. January net spending is **560** and claims are **210**. February net spending is **180** and claims are **0**. This lab checks totals only. The finished version also offers a download.

<details markdown="1">
<summary>What changed in Git?</summary>

```bash
git diff -- index.html
```

Once you see that only the filter changed, you can save the new version.

```bash
git add index.html
git commit -m "Fix monthly claims"
```

</details>

<a id="try-another"></a>

<a id="exercise-6-try-another-food-then-undo-it"></a>
### Exercise 6: Switch months and reset

Choose February. Edit the February breakfast, tick the claim box and save. Claims should now be **60**. Net spending stays at 180. Switch to January and make sure claims are still 210.

<details markdown="1">
<summary>How do I start over?</summary>

Reload to reset the selection and keep your code fix. To practice fixing the bug again, copy the file from `lab` into another empty folder.

</details>

<a id="-stuck-see-which-kind-of-problem-it-is"></a>

## 🙋 Unexpected test results?

- Already see 0 for February? You might be looking at the completed `B4` page.
- Still seeing 210? Check the path in the browser to see whether you opened the edited copy.

<a id="ledger-reading"></a>

## 🎯 Curated projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Practice resources for tests and version control" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">Category</th><th scope="col">Project</th><th scope="col">Rating</th><th scope="col">Best for</th><th scope="col">Watch first</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Practice Git</th><td><a href="https://github.com/pcottle/learnGitBranching">learnGitBranching</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want to see save points in animations</td><td>MIT license. Start with the first two levels. Also in Chinese</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Write tests</th><td><a href="https://github.com/pytest-dev/pytest">pytest</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want to write more questions yourself</td><td>MIT license. Needs a separate install</td></tr>
</tbody>
</table>
</div>

<small>Data checked: 2026-12-30 UTC</small>

<a id="b2-check"></a>

<a id="-self-check-before-b3"></a>
## ✅ B4 self-check

- [ ] I can explain the monthly difference and where unsorted spending went.
- [ ] I know who may edit, who only reads and when to stop.

[Next: Who can edit a statement?](../../stages/harness-and-loop.en.md)
