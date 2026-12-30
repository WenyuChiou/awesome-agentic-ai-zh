# Optional · Practice Git and automated tests with a shopping list

> [繁體中文](./shopping-list-lab.md) | [简体中文](./shopping-list-lab.zh-Hans.md) | **English**

This is an optional practice on Track B. Change one line of code. How do you check automatically that nothing else broke? Here you’ll practice Git and automated tests with a shopping list. If you only want to build the dinner page, [go back to B4](code-and-test.en.md).

## 📌 Learning goals

Change one line and check the quantities for the other ingredients.

## 🚪 Entry requirements

You need a computer, Python and Git. Setup instructions appear in the exercises.

<a id="recipe-run"></a>

<a id="ledger-options"></a>
## Optional · Check the code change yourself

[Download the shopping list](../../examples/shopping-list/shopping-list.en.zip) and unzip a copy to edit. Keep the original recipe. Fix line 4 of `README.txt` to say `python shopping.py`.

## 🧩 Five core terms first

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>When</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">Here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" nowrap>Find what is wrong</th><td><strong>Bug</strong></td><td>The program does what was written, but what was written isn’t what you want.</td><td>It counts the eggs but doesn’t look at the expiry date.</td></tr>
<tr><td><strong>Test</strong></td><td>An exam with the questions and correct answers written in advance.</td><td>Four shopping questions. One command checks all the answers.</td></tr>
<tr><td><strong>Red light, green light (fail/pass)</strong></td><td>One wrong answer means a red light. Only all correct means a green light.</td><td>Red at first, then green after the fix.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Keep a way back</th><td><strong>Git (version control)</strong></td><td>Like the save feature in a game.</td><td>Compare what changed, or go back to how things were.</td></tr>
<tr><td><strong>Commit</strong></td><td>A snapshot of the changes you selected.</td><td>Commit before editing and again when tests pass.</td></tr>
</tbody>
</table>
</div>

## 📚 Required reading

For the optional lab.

1. [Commit and compare versions in Git](../../resources/github-guide.en.md#share-changes). Find an earlier version.
2. [Claude Code: let the assistant check its own work](https://code.claude.com/docs/en/best-practices). See why it helps to give any assistant tests.
3. [Python: unittest](https://docs.python.org/3/library/unittest.html). Just look at the first example.

## 🛠 Hands-on exercises

Open your editor’s terminal, PowerShell on Windows or Terminal on macOS. Type `cd` and a space, drag in `shopping-list` and press Enter.

<details markdown="1">
<summary>Need Python or Git?</summary>

No Python or Git yet? See [how to install them](../../resources/first-python.en.md#first-local-exercise). If your computer only has `python3`, use it in place of `python`. Installed it with `uv`? Type `uv run python` instead.

</details>

Run `ls` first. You should see `shopping.py`.

<a id="save-point"></a>
<a id="exercise-1-save-first-then-edit"></a>
### Exercise 1: Record the first version in Git

Run this in your practice copy, then follow the steps below. Look for `4 files changed` after you commit.

```bash
git init
```

<details markdown="1">
<summary>Stage and commit the four files</summary>

Saving updates a file. A **commit** records a version in Git.

```bash
git add .gitignore README.txt shopping.py test_shopping.py
git commit -m "Start"
```

If you see `Author identity unknown`, follow [these steps](../../resources/first-python.en.md#first-commit-author) to fill in your name, then run the last line again.

</details>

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

Only the expired food test should fail.

<details markdown="1">
<summary>How do I read the failure?</summary>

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

The code counts items but ignores expiry dates.

If read-only mode blocks commands, paste the failure from exercise 2.

<a id="fix-it"></a>
### Exercise 4: Let it fix the program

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

All four tests should pass.

When it wants to run a command, check that it is `python -m unittest` before you approve.

<details markdown="1">
<summary>How do I retry or undo a change?</summary>

**Still failing?** Share the error. Try up to three times. `HEAD` points to the last commit. Check `git diff HEAD -- shopping.py`. Run this only to discard all changes to that file, including staged edits.

```bash
git restore --staged --worktree -- shopping.py
```

</details>

<a id="check-it"></a>
### Exercise 5: Check four things yourself

**①** Run `python -m unittest`. Look for `OK`.

Only `shopping.py` should change. The list should call for just 3 eggs.

<details markdown="1">
<summary>Check files and output before committing</summary>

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

Open `shopping.py`, change the tomato’s expiry date to `2026-10-01`, save the file and run it again.

```text
Buy: tomato x 2
Buy: egg x 3
```

Undo the change. The list should show just 3 eggs.

<details markdown="1">
<summary>Undo the change or check why only eggs appeared</summary>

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
## 🎯 Curated projects

[The shopping list](../../examples/shopping-list/shopping-list.en.zip) includes the whole program and four tests for your first debugging exercise.

## ✅ Self-check

- [ ] All four tests pass and I can explain why expired eggs do not count as stock.

[Back to B4](code-and-test.en.md) · [Next: work together on GitHub](github-lab.en.md)
