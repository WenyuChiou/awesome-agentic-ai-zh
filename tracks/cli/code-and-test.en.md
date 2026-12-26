# B2 — You changed the code. How do you know nothing broke?

> [繁體中文](./code-and-test.md) | [简体中文](./code-and-test.zh-Hans.md) | **English**

> [← B1 Change one line, then undo it](A1-cli-intro.en.md) · **Track B · Use a coding agent** · [Next: B3](A2-cli-workflow.en.md)

<!-- freshness: canonical=tracks/cli/code-and-test.md; verified_on=2026-12-22; scope=licenses,project-status; max_age_days=90 -->

There are 6 eggs at home, but they expired on October 5. Today is October 8, and the shopping list still says “You have enough. Nothing to buy.”

At this stop, you ask an assistant to fix it. **You don’t need to know how to code.** What you learn is how to check that the fix really works.

## 📌 Learning goals

- Run the tests once and understand what they complain about.
- Ask for the cause first, then let the assistant edit.
- Use the tests and the diff to check that it didn’t quietly change the exam.
- Save your work with **Git**, so you can go back to the last save point if something breaks.

<a id="-entry-conditions"></a>
## 🚪 Entry requirements

You finished [B1](A1-cli-intro.en.md), and the `shopping-list` folder is on your desktop.

<details markdown="1">
<summary>What do I install? How long does it take? Does it cost anything?</summary>

- Python runs the tests. Git shows what changed. See [how to install them](../../resources/first-python.en.md#first-local-exercise).
- About 40 minutes, not counting the installation.
- The tests and Git are free. When you ask an assistant to do the work, it counts toward your plan’s usage.

</details>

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
<tr><td><strong>Commit</strong></td><td>One save point.</td><td>Save once before the fix, and once more after it.</td></tr>
</tbody>
</table>
</div>

## 📚 Required reading

1. [How Git keeps versions](../../resources/github-guide.en.md#share-changes). First understand save points and diffs.
2. [Claude Code: let the assistant check its own work](https://code.claude.com/docs/en/best-practices). See why it helps to give any assistant tests.
3. [Python: unittest](https://docs.python.org/3/library/unittest.html). Just look at the first example.

## 🛠 Hands-on exercises

Run all the commands in the `shopping-list` folder. If you use an editor, open its “Terminal” tab. If not, open PowerShell on Windows or Terminal on macOS. Type `cd` and a space, drag the folder in, and press Enter.

No Python or Git yet? See [how to install them](../../resources/first-python.en.md#first-local-exercise). If your computer only has `python3`, use it in place of `python`. Installed it with `uv`? Type `uv run python` instead.

Run `ls` first. You should see `shopping.py`.

<a id="save-point"></a>
### Exercise 1: Save first, then edit

```bash
git init
git add .
git commit -m "Start"
```

When you see `4 files changed`, it’s saved.

If you see `Author identity unknown`, follow [these steps](../../resources/first-python.en.md#first-commit-author) to fill in your name, then run the last line again.

<a id="red-light"></a>
### Exercise 2: Run the tests and see a red light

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

<a id="ask-why"></a>
### Exercise 3: Ask for the cause first, and don’t change anything yet

[Make the assistant read-only](A1-cli-intro.en.md#permission-modes), then paste this.

```text
Run this test. One
question will fail:
python -m unittest
Then read shopping.py
and test_shopping.py.
Give the cause in one
sentence. Then say what
you plan to change.
Don't edit files yet.
```

It should say: **the program looks only at how many there are, not at the expiry date.** If it wants to change the tests, don’t agree yet. The exam is right. The program is wrong.

**Does it say it can’t run commands in read-only mode?** Paste the red-light message from Exercise 2 and ask again.

<a id="fix-it"></a>
### Exercise 4: Let it fix the program

[Switch back to a mode that can edit files](A1-cli-intro.en.md#switch-mode), and paste this in the **same chat**. If switching starts a new chat, copy its last answer first and paste that in too.

```text
Go ahead with that fix.
Edit only shopping.py.
Don't change the tests.
It must work for any
food, not just "egg".
Food is still fine on
its expiry date.
When you finish, run
python -m unittest
```

When it wants to run a command, check that it is `python -m unittest` before you approve.

**Still red?** Paste the error message back and ask it to fix it again. **A good limit is three tries.** If all three fail, stop. Go back to the save point with the line below, then ask in a different way.

```bash
git restore shopping.py
```

This line throws away any changes in `shopping.py` that you haven’t committed. Check the file name before you run it.

<a id="check-it"></a>
### Exercise 5: Check four things yourself

“The tests passed” from the assistant isn’t enough. Look for yourself.

**① Is the light really green?** Run `python -m unittest` yourself. The last line should be `OK`.

**② Did it change only the right file?**

```bash
git status --short
```

It should list only `shopping.py`. If `test_shopping.py` is there too, the assistant changed the exam. Run `git restore test_shopping.py`, then run the tests again.

**③ What changed?**

```bash
git diff
```

Can’t read the code? Ask the assistant to explain it line by line in plain words. Then see whether any new line mentions “egg.”

**④ Is the list correct?** Run `python shopping.py`. You should see `Buy: egg x 3`.

If all four are right, save your work.

```bash
git add shopping.py
git commit -m "Rebuy expired food"
```

<a id="try-another"></a>
### Exercise 6: Try another food, then undo it

A green light covers only the questions on the exam. Try one that wasn’t on it.

Open `shopping.py`, change the tomato’s expiry date to `2026-10-01`, save the file and run it again.

```text
Buy: tomato x 2
Buy: egg x 3
```

**Only eggs?** The fix may work for “egg” and nothing else. Undo your date change with `git restore shopping.py`. Ask for a fix that works for any expired food, not just “egg.” Then repeat Exercise 5.

When you’re done, undo the change with `git restore shopping.py`. Run the program again, and only `Buy: egg x 3` is left. Your fix is still there.

<details markdown="1">
<summary>Optional | Add a question first, then change the program</summary>

The recipe doesn’t say how many green onions you need. What should the shopping list do? The [step card in Stage 3](../../stages/tools-and-skills.en.md#step-card) marks it “Needs confirmation.” This program can’t do that yet.

Ask the assistant to **add a fifth question first**, saying that green onions should be marked “Needs confirmation.” Run the tests once and see the red light. Then ask it to change the program until all five questions are green.

Writing the question before you change the program is called **test-driven development (TDD)**.

When you’re done, run `git restore shopping.py test_shopping.py`. The next stops all start from four questions.

</details>

## 🙋 Stuck? See which kind of problem it is

- **It says `Ran 0 tests`.** You may not be in the `shopping-list` folder.
- **`python` isn’t found.** Try `python3`, `py` or `uv run python`.
- **`git` isn’t found.** After you install it, close the terminal and open it again.
- **The light is green from the start.** The files may already have been changed. Unzip a fresh copy.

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

<small>Data checked: 2026-12-22 UTC</small>

<a id="b2-check"></a>
## ✅ Self-check before B3

- [ ] I saw the red light, and I can say which question failed and why.
- [ ] I ran the tests myself and checked that the test file wasn’t changed.
- [ ] I changed the tomato’s expiry date, and the list changed with it.
- [ ] I undid that change once, and the fixed version is still there.

“Don’t change the tests.” “Run the tests when you finish.” Do you have to say it every time? Go to [B3](A2-cli-workflow.en.md) to save the rules.
