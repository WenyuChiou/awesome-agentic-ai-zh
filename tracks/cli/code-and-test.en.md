# B4 — Build a monthly report to compare spending

> [繁體中文](./code-and-test.md) | [简体中文](./code-and-test.zh-Hans.md) | **English**

<a id="b2--you-changed-the-code-how-do-you-know-nothing-broke"></a>

> [← B3 Import statements](../../stages/05-claude-code-ecosystem.en.md) · **Track B · Use a coding agent** · [Next: Shared by B and C](../../stages/harness-and-loop.en.md)

<!-- freshness: canonical=tracks/cli/code-and-test.md; verified_on=2026-12-30; scope=licenses,project-status,availability; max_age_days=90 -->

You spent 740 over two months. Did you spend less this month? Where did the money go?

## 📌 Learning goals

- Connect imports, categories and calculations in a reusable workflow.
- Find items on the chart that need your input.
- Decide when the assistant should stop.
- Check the chart against the entries.

<a id="-entry-conditions"></a>
## 🚪 Entry requirements

Continue with [B3](../../stages/05-claude-code-ecosystem.en.md#ledger-b3). Reloading resets the entries. If February is empty, import A and B once each. The page is free. Agent charges depend on your plan.

[Download Daybook](../../examples/ledger/ledger.en.zip) · [Which version?](../../examples/ledger/README.en.md)

<a id="ledger-b4"></a>

## Build a repeatable monthly report

A **workflow** sets the order. Preview a statement, confirm the import, then add up the entries. Recognize a shop? Categorize it. Otherwise count the amount and flag it. Draw these two paths and you have a **workflow graph**.

```text
Only edit index.html.
Let me pick a month.
Chart net spending by
category. Compare it
with last month.
Include spending at
unknown shops and
flag those entries.
Say when the previous
month is missing.
```

![Food 60 plus unsorted 120 makes 180 in February, down 380 from January](../../examples/ledger/screens/B4.en.png)

January was **560**, February **180**, a drop of **380**. If the report says 60, look for the missing 120. Change its category. The total should stay the same.

### Would another assistant help?

One agent is enough. For a second opinion, give a read-only agent the five entries and both sample bills. Only the first agent edits the page.

```text
Use the five January
entries and the two
February bills, A and
B. Show the math and
compare with the page.
Say if you cannot see
it. Do not edit files.
```

The **harness** limits access. Set the checker to read-only. Edit, check and decide whether to retry. That is a **loop**. Stop after three attempts. A **hook** can run an automatic check on an event such as saving a version.

<details markdown="1">
<summary>Optional · How different tools divide the work</summary>

**Want to split the work?** See [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents), [Claude Code workflows](https://code.claude.com/docs/en/workflows), [Copilot CLI /fleet](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion) or the [B3 comparison](../../stages/05-claude-code-ecosystem.en.md#ecosystems).

Antigravity’s [/goal](https://antigravity.google/docs/commands/goal/) works toward an outcome without a built-in iteration cap. [/swarm](https://antigravity.google/docs/swarm/) adds a shared board. It is in preview and uses quota faster. Paid [/teamwork](https://antigravity.google/docs/teamwork/) suits multi-day projects.

In the [Codex CLI](https://developers.openai.com/codex/cli/slash-commands/), `/goal` lets you set, pause or resume a goal. A regular chat is enough for this report.

<small>Features and plan availability checked · 2026-12-30 UTC</small>

</details>

If the assistant tries to edit the source statements, should you let it? Continue to the [shared B and C lesson](../../stages/harness-and-loop.en.md).

[See resources](#ledger-reading) or try the optional **Git** and Python lab.

<a id="recipe-run"></a>

<a id="ledger-options"></a>
## Optional · Check the code change yourself

[Unpack a fresh copy](A1-cli-intro.en.md). Keep the original recipe. Fix line 4 of `README.txt` to say `python shopping.py`.

## 🧩 Five core terms first

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">When you use it</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">How you use it here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Find what is wrong</th><td><strong>Bug</strong></td><td>The program does what was written, but what was written isn’t what you want.</td><td>It counts the eggs but doesn’t look at the expiry date.</td></tr>
<tr><td><strong>Test</strong></td><td>An exam with the questions and correct answers written in advance.</td><td>Four shopping questions. One command checks all the answers.</td></tr>
<tr><td><strong>Red light, green light (fail/pass)</strong></td><td>One wrong answer means a red light. Only all correct means a green light.</td><td>Red at first, then green after the fix.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Keep a way back</th><td><strong>Git (version control)</strong></td><td>Like the save feature in a game.</td><td>Compare what changed, or go back to how things were.</td></tr>
<tr><td><strong>Commit</strong></td><td>A snapshot of the changes you selected.</td><td>Commit before editing and again when tests pass.</td></tr>
</tbody>
</table>
</div>

## 📚 Required reading

For the optional lab.

1. [Commit and compare versions in Git](../../resources/github-guide.en.md#share-changes)
2. [Claude Code: let the assistant check its own work](https://code.claude.com/docs/en/best-practices). See why it helps to give any assistant tests.
3. [Python: unittest](https://docs.python.org/3/library/unittest.html). Just look at the first example.

## 🛠 Hands-on exercises

Open your editor’s terminal, PowerShell on Windows or Terminal on macOS. Type `cd` and a space, drag in `shopping-list` and press Enter.

No Python or Git yet? See [how to install them](../../resources/first-python.en.md#first-local-exercise). If your computer only has `python3`, use it in place of `python`. Installed it with `uv`? Type `uv run python` instead.

Run `ls` first. You should see `shopping.py`.

<a id="save-point"></a>
<a id="exercise-1-save-first-then-edit"></a>
### Exercise 1: Record the first version in Git

<details markdown="1">
<summary>Save the original practice files</summary>

Saving updates a file. A **commit** records a version in Git.

```bash
git init
git add .gitignore README.txt shopping.py test_shopping.py
git commit -m "Start"
```

Look for `4 files changed` in your first commit.

If you see `Author identity unknown`, follow [these steps](../../resources/first-python.en.md#first-commit-author) to fill in your name, then run the last line again.

</details>

<a id="red-light"></a>
### Exercise 2: Run the tests and see a red light

<details markdown="1">
<summary>Run the commands and find the failing test</summary>

First run the program.

```bash
python shopping.py
```

It says “You have enough. Nothing to buy.” Now let the tests check the answers.

```bash
python -m unittest
```

The output is long. Look for these lines first.

```text
FAIL: test_3_expired
- {}
+ {'egg': 3} : Expired, so buy again
FAILED (failures=1)
```

After `-` is the program’s answer. `{}` means buy nothing. After `+` is the correct answer: buy 3 eggs. One of the four questions is wrong, so the light is red.

</details>

<a id="ask-why"></a>
### Exercise 3: Ask for the cause first, and don’t change anything yet

<details markdown="1">
<summary>Ask about the error message</summary>

[Make the assistant read-only](A1-cli-intro.en.md#permission-modes), then paste this.

```text
Run this test. One
question will fail:
python -m unittest
Then read shopping.py
and test_shopping.py.
Give the cause in one
sentence. Then tell me
your plan.
Don't edit files yet.
```

It should say: **the program looks only at how many there are, not at the expiry date.** If it wants to change the tests, don’t agree yet. The exam is right. The program is wrong.

**Does it say it can’t run commands in read-only mode?** Paste the red-light message from Exercise 2 and ask again.

</details>

<a id="fix-it"></a>
### Exercise 4: Let it fix the program

<details markdown="1">
<summary>Fix the program without editing tests</summary>

[Switch back to a mode that can edit files](A1-cli-intro.en.md#switch-mode), and paste this in the **same chat**. If switching starts a new chat, copy its last answer first and paste that in too.

```text
Please apply the fix.
Edit only shopping.py.
Keep tests unchanged.
It must work for any
food, not just "egg".
Food is still fine on
its expiry date.
When you finish, run
python -m unittest
```

When it wants to run a command, check that it is `python -m unittest` before you approve.

**Still failing?** Share the error. Try up to three times. `HEAD` points to the last commit. Check `git diff HEAD -- shopping.py`. Run this only to discard all changes to that file, including staged edits.

```bash
git restore --staged --worktree -- shopping.py
```

</details>

<a id="check-it"></a>
### Exercise 5: Check four things yourself

<details markdown="1">
<summary>Check the changes and the output</summary>

**① Is the light really green?** Run `python -m unittest` yourself. The last line should be `OK`.

**② Did it change only the right file?**

```bash
git status --short
```

Expect only `shopping.py`. If the tests changed, review `git diff HEAD -- test_shopping.py`. Run this only if you want to discard **all edits to the test file**, including staged edits.

```bash
git restore --staged --worktree -- test_shopping.py
```

Check `git status --short` again. Once only `shopping.py` is listed, rerun the tests.

**③ What changed?**

```bash
git diff HEAD -- shopping.py
```

In `shopping.py`, `-` marks old lines and `+` marks new ones. Would this work for an expired tomato too?

**④ Is the list correct?** Run `python shopping.py`. You should see `Buy: egg x 3`.

If all four checks pass, you can commit the fix.

```bash
git add shopping.py
git commit -m "Rebuy expired food"
```

</details>

<a id="try-another"></a>
### Exercise 6: Try another food, then undo it

<details markdown="1">
<summary>Change the tomato date and undo it</summary>

A green light covers only the questions on the exam. Try one that wasn’t on it.

Open `shopping.py`, change the tomato’s expiry date to `2026-10-01`, save the file and run it again.

```text
Buy: tomato x 2
Buy: egg x 3
```

**Only eggs?** The fix may work for “egg” and nothing else. Undo your date change with `git restore shopping.py`. Ask for a fix that works for any expired food, not just “egg.” Then repeat Exercise 5.

When you’re done, undo the change with `git restore shopping.py`. Run the program again, and only `Buy: egg x 3` is left. Your fix is still there.

</details>

<details markdown="1">
<summary>Optional | Add a question first, then change the program</summary>

The recipe doesn’t say how many green onions you need. What should the shopping list do? The [checklist in Stage 3](../../stages/tools-and-skills.en.md#step-card) marks it “Needs confirmation.” This program can’t do that yet.

Ask the assistant to **add a fifth question first**, saying that green onions should be marked “Needs confirmation.” Run the tests once and see the red light. Then ask it to change the program until all five questions are green.

Writing the question before you change the program is called **test-driven development (TDD)**.

When you’re done, run `git restore --staged --worktree -- shopping.py test_shopping.py`. The next stops all start from four questions.

</details>

<a id="-stuck-see-which-kind-of-problem-it-is"></a>

## 🙋 Unexpected test results?

- **It says `Ran 0 tests`.** You may not be in the `shopping-list` folder.
- **`python` isn’t found.** Try `python3`, `py` or `uv run python`.
- **`git` isn’t found.** After you install it, close the terminal and open it again.
- **The light is green from the start.** The files may already have been changed. Unzip a fresh copy.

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

If the assistant tries to edit the source statements, should you let it? Continue to the [shared B and C lesson](../../stages/harness-and-loop.en.md).
