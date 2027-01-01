# Optional: Work with others on GitHub

> [繁體中文](./github-lab.md) | [简体中文](./github-lab.zh-Hans.md) | **English**

> [← Back to B5 Finish it](A3-cli-production.en.md) · **Optional practice on Track B** · [Do the shopping list first](shopping-list-lab.en.md)

<!-- freshness: canonical=tracks/cli/github-lab.md; verified_on=2026-12-30; scope=github-actions; max_age_days=90 -->

“Those tomatoes expire tomorrow. Can the list remind us to use them first?” Try reviewing this change together on GitHub.

This page uses code and Git. **You can skip it and still finish Track B.**

## 📌 Learning goals

- Run the tests automatically twice: before you commit, and after you upload.
- Read a plan before the assistant starts.
- Look at the diff and the check results, then decide whether to accept the change.

<a id="-entry-conditions"></a>
## 🚪 Entry requirements

- You’ve finished the [shopping list practice](shopping-list-lab.en.md#save-point), and all four tests pass.
- You have a GitHub account. First time? Read [Getting started with open source](../../resources/github-guide.en.md).

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

About one to two hours. The example is small, so each check usually takes less than a minute. Private projects use your free GitHub Actions minutes, so check what’s left on your account’s Billing page. What you ask the assistant to do counts toward your plan’s usage.

</details>

<a id="-three-core-terms-first"></a>
## 🧩 Four core terms first

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>When</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">Here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Changing</th><td><strong>Branch</strong></td><td>A separate copy of the project. Changes there don’t touch the main version, <code>main</code>.</td><td>Add a reminder on <code>use-soon</code>.</td></tr>
<tr><td><strong>Pull request (PR)</strong></td><td>Shows a change to people. It joins <code>main</code> only after someone agrees.</td><td>Say what changed and how you checked.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Before merging</th><td><strong>Continuous integration (CI)</strong></td><td>Checks every submitted change automatically.</td><td><strong>GitHub Actions</strong> runs the tests.</td></tr>
<tr><td><strong>Review</strong></td><td>A person reads the changes and check results, then decides whether to accept them.</td><td>Here, that’s you.</td></tr>
</tbody>
</table>
</div>

## 📚 Required reading

For the optional lab.

1. [GitHub: About pull requests](https://docs.github.com/en/pull-requests/get-started/about-pull-requests) — PR tabs.
2. [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use) — permissions.

## 🎒 Before you start, set up two things

<a id="commit-check"></a>
### Let Git stop a bad commit

Git blocks the commit when tests fail. Your edits stay.

**① Create a `hooks` folder in `shopping-list`.** In it, create `pre-commit` with no file extension.

```sh
#!/bin/sh
python -m unittest
```

Use your usual Python command on line two.

**② Tell Git to use it.**

```bash
git config core.hooksPath hooks
```

On macOS and Linux, run one more line so the file can be executed.

```bash
chmod +x hooks/pre-commit
```

**③ Try it.** Add `oops` on a new line at the end of `shopping.py` with no indentation. Save it.

`-am` includes changes and deletions to tracked files. Check `git status --short` for changes beyond `shopping.py`. Add the new `hooks` folder in the next step.

```bash
git commit -am "Break it"
```

Expect `FAILED (errors=1)` and a blocked commit. See `1 file changed`? Check the troubleshooting notes below.

**④ Undo it, then commit the check itself.**

```bash
git restore shopping.py
git add hooks
git commit -m "Check before commit"
```

Look for `OK` before the commit goes through.

<details markdown="1">
<summary>Why did the commit go through even though the tests failed?</summary>

- **Did the broken version get committed?** First use the points below to find the cause and fix the check file. Then open `shopping.py`, delete `oops` on the last line, save the file, and run `git commit -am "Remove oops"`. It commits only after you see `OK`. Then repeat step ③. This time it gets blocked.
- Are there spaces before `oops`? Python treats it as part of the block above, so the tests never reach it. Delete the spaces and repeat step ③.
- The file name must be `pre-commit`, with no extra `.txt`.
- On macOS and Linux, `hook was ignored` means you still need to run `chmod`.
- If you see `python: not found`, change `python` in the file to `python3`. If you installed Python with `uv`, use `uv run python` instead.

Adding `--no-verify` skips this check, so don’t let the assistant approve commands with that option automatically. In Exercise 2 you’ll have GitHub run the tests on every pull request. If your computer misses something, you’ll still see red there.

To switch the check off, run `git config --unset core.hooksPath`. To switch it on again, rerun the first line from step ②.

</details>

<a id="share-check"></a>
### Make a Skill that checks before you share

**① Create the Skill file.** Find your Skills folder with [the table in B2](A2-cli-workflow.en.md#cli-5) and create any missing folders. Add `share-check`, open it, and save the text below as `SKILL.md`.

```markdown
---
name: share-check
description: >-
  Use before sharing
  the project. Checks
  for missing files and
  private information.
---

Read only. Don't edit
or upload anything.

1. Read README.txt.
   Is every file it
   mentions in this
   folder?
2. Look for passwords,
   phone numbers and
   addresses.
3. Run
   git status --short
   Which edits are
   still uncommitted?

Write a result for each
check, with file names
and line numbers.
If one check fails or
couldn't be done, don't
say it's OK to share.
```

`name` must match the folder name. `description` tells the assistant **when to use the Skill**.

**② Commit only this Skill.** The example uses `.agents/skills/`. Replace it with your path.

```bash
git add .agents/skills/share-check/SKILL.md
git commit -m "Add share-check skill"
```

Can the assistant spot a missing file? Save this line at the end of `README.txt` without committing it.

```text
Menus are in menu.txt.
```

**③ Open a new chat and ask one question.** Don’t name the Skill yet. See whether the assistant uses it on its own.

```text
Can I share this
folder with my family?
```

It should say **not yet**, and point out two things.

- Line 5 of `README.txt` mentions `menu.txt`, but there is no such file.
- `README.txt` has a change that isn’t committed yet.

**Did it use the Skill?** Look for `share-check` or a read of `SKILL.md` in the log. No record? It’s unverified. Check the path and both `---` lines, then try naming the Skill.

**④ Try again.** After `git restore README.txt`, ask the same question in a new chat. All three checks should pass.

## 🛠 Hands-on exercises

<a id="put-online"></a>
### Exercise 1: Put the project on GitHub

**① Look at what you’re about to upload.** Share only the practice files, and check that there are no passwords, phone numbers or addresses. You can also run the [check before sharing](#share-check) again.

Create a **Private** repository. Look for `shopping.py` after the upload.

<details markdown="1">
<summary>Set up the repository and upload your copy</summary>

**② Create a GitHub repository.** Name it `shopping-list`, choose **Private** and leave the rest blank. Copy the **HTTPS** URL ending in `.git`.

**③ Send the folder up.** Replace `YOUR_URL` with that address.

```bash
git branch -M main
git remote add origin YOUR_URL
git push -u origin main
```

</details>

<details markdown="1">
<summary>Asked to sign in? Do this</summary>

- **A browser opens.** Sign in there.
- **The terminal asks for Username and Password.** GitHub won’t accept your account password. Install [GitHub CLI](https://cli.github.com/), run `gh auth login`, follow the steps and push again.

Don’t paste passwords or keys to your assistant.

</details>

<a id="cli-10"></a>
<a id="hands-on-exercise-cli-10-give-a-pr-one-more-read-only-checker"></a>
### Exercise 2: Ask GitHub to run the tests too

Local checks miss edits made elsewhere, including on GitHub.

**①** Choose **Add file → Create new file**. Name it `.github/workflows/tests.yml` and paste this.

```yaml
name: Tests
on: pull_request
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - run: python3 -m unittest
```

Every PR runs the tests. `contents: read` limits access to reading. `timeout-minutes` sets a five-minute limit.

**② Click Commit changes** and save it straight to `main`.

**③ Sync your copy.**

```bash
git pull
```

<a id="plan-first"></a>
### Exercise 3: Read the plan before you say yes

[Use read-only mode](A1-cli-intro.en.md#permission-modes) to get a plan.

```text
If food expires today
or tomorrow, say "Use
this first" on the
list. Don't edit yet.
Name the tests, the
files to change, and
how to check it.
```

Check all four cases (expired, today, tomorrow, later). Only `shopping.py` and `test_shopping.py` should change. Ask about any unclear steps.

<a id="run-the-flow"></a>
### Exercise 4: Let it finish, then take over

Ready? [Allow edits](A1-cli-intro.en.md#switch-mode). In a new chat, paste the plan again.

```text
Make a branch called
use-soon. Write the
tests first and see
them fail. Then follow
the plan. Test after
each edit, three edits
at most. If all pass,
do the share check.
List the changes, the
tries and any doubts.
Don't commit or push.
```

Expect passing tests and two files to review.

<details markdown="1">
<summary>Check the reminder, reset the date, then commit and push</summary>

The two uncommitted files are expected. You asked to review them first.

**When it stops, it’s your turn to check.** First run `python -m unittest`. Then open `shopping.py`, change the tomato’s expiry date to `2026-10-09`, save the file and run it.

```bash
python shopping.py
```

```text
Buy: egg x 3
Use soon: tomato
```

Your wording may differ. Just check for the tomato reminder. Then change the date back to `2026-10-12`. `git diff` should show only the new feature.

**Ready? Commit and push.** First run `git branch --show-current`. It should say `use-soon`. If it says `main`, run `git switch -c use-soon`.

```bash
git add shopping.py test_shopping.py
git commit -m "Remind me to use food soon"
git push -u origin use-soon
```

</details>

<details markdown="1">
<summary>Did the assistant already commit?</summary>

Then `git diff` is empty. Use `git diff origin/main` to see what it changed. If it’s all correct, run only the last line. Afterwards, go back to the rules in [B2](A2-cli-workflow.en.md#cli-5) and make it ask you before it commits.

</details>

<a id="open-pr"></a>
### Exercise 5: Open a PR and confirm the check really works

**①** Choose **Compare & pull request**. Describe the change, then click **Create pull request**.

```text
What changed:
Food expiring today or
tomorrow is marked
"Use this first".
How I checked:
New tests, all passed.
Please look at:
Is the reminder clear?
```

Scroll down until **Tests** shows a green check mark.

<details markdown="1">
<summary>No Tests, or is it red?</summary>

- **You can’t see Tests.** The check file must be in `main`, at `.github/workflows/tests.yml`. Save the check file first, then open the PR.
- **Green on your computer, red on GitHub.** Click in and see which test failed. A common cause is a file missing from the commit.

</details>

**② Test the check.** Click `use-soon` under the PR title. Edit `shopping.py` online. Add `oops` on a new line at the end, with no indentation. Save on that branch.

Local checks miss web edits. Click the **red cross** on the PR to find `NameError`.

**③** Remove `oops` and wait for the check to pass.

It turned red when you added the error.

<a id="you-decide"></a>
### Exercise 6: You decide whether to merge

**Green?** Check the PR’s **Files changed** for unintended edits.

- [ ] Only `shopping.py` and `test_shopping.py` changed.
- [ ] All the original tests are still there, with the same answers.
- [ ] I understand each new piece of code, or had the assistant explain it.
- [ ] The latest check is green, not just an earlier one.

All checked? Click **Merge pull request**. Unsure about one? Don’t merge yet. Leave a comment and ask.

Then get the merged version on your computer.

```bash
git switch main
git pull
```

<a id="cli-11"></a>
<a id="hands-on-exercise-cli-11-read-the-receipt-for-one-run"></a>
<a id="exercise-7-keep-a-receipt"></a>
### Exercise 7: How long did it take with the assistant?

Did you spend more time waiting or reviewing? Record both to compare next time.

<details markdown="1">
<summary>Log time and usage</summary>

```text
Request: use up food
that expires soon
Edits until it passed:
Minutes I waited:
Minutes I spent
checking:
Usage it took:
Problems I found:
```

Mark unknowns. To estimate time saved, time yourself doing a similar task alone.

</details>

<a id="cli-12"></a>
<a id="hands-on-exercise-cli-12-safely-hand-a-skill-to-a-teammate"></a>
### Exercise 8: Hand it to someone else

The rules, Skill and checks travel with the project.

Ask a relative or colleague to help. First invite them under **Settings → Collaborators** in the GitHub project. On your own? Run `cd ..` to leave this folder, then pretend you’re new.

```bash
git clone YOUR_URL new-friend
cd new-friend
git config core.hooksPath hooks
```

Run the third line yourself, once. For safety, Git doesn’t turn on other people’s check files.

Open an assistant, set it to read-only and ask:

```text
I'm new here. Read the
project's rules and
instructions. Tell me:
1. What does it do?
2. What rules apply
   when I edit?
3. How do I check that
   nothing broke?
Just answer.
Don't edit files.
```

If it answers all three, the handoff is done. If not, add what’s missing to the instructions.

<a id="ai-in-ci"></a>
## 🔎 Optional: Have AI look at the pull request too

Tests only catch what they ask about. Another assistant can point out anything suspicious. You still decide. Use a separate, read-only chat, as in [Exercise 1 on the previous page](../../stages/review-and-trim.en.md#review).

The easiest way is to open a new read-only chat, as in [Exercise 1 on the review page](../../stages/review-and-trim.en.md#review).

```text
Compare the use-soon
branch with main.
Find what could go
wrong. Give the file
name and line number.
If you aren't sure,
say so.
Don't edit files.
```

<details markdown="1">
<summary>Want AI to review automatically on GitHub? Look at the risks first</summary>

Claude Code and Codex both have an official GitHub Action that can comment on pull requests. For setup, see the [Claude Code docs](https://code.claude.com/docs/en/github-actions) or the [Codex docs](https://learn.chatgpt.com/docs/github-action). For GitHub Copilot or Grok Build, start from the [review page](../../stages/review-and-trim.en.md#review). Check these points first.

- Test only in your own practice project and on branches you created. A PR from someone else may hide instructions meant for your assistant.
- Keep keys in GitHub **Secrets**, never in files, prompts or logs.
- Give the workflow only `contents: read`. If it needs to comment, add just that one permission.
- Don’t use `pull_request_target` to download and run a stranger’s code.
- Pin third-party Actions to a full commit SHA. A version tag can be moved to different content.
- Set a time limit and a monthly spending limit. Look at model fees and GitHub Actions minutes separately.

</details>

<a id="verify-list"></a>
<details markdown="1">
<summary>Optional · What changes if the tomatoes expire earlier?</summary>

<p align="center"><img src="../../resources/ui/course/goal.webp" width="26" height="26" align="absmiddle" alt=""> Predict &nbsp; → &nbsp; <img src="../../resources/ui/course/terminal.webp" width="26" height="26" align="absmiddle" alt=""> Run &nbsp; → &nbsp; <img src="../../resources/ui/course/check.webp" width="26" height="26" align="absmiddle" alt=""> Compare</p>

**Try a different date**

**① Work out your answer first.** Grandma needs 3 tomatoes and 4 eggs. It’s October 8. The eggs are still expired. What if the tomatoes expired on October 1 instead of October 12?

**② Now ask the assistant.** Open a new chat in the `shopping-list` folder and paste this.

```text
Use to_buy from
shopping.py twice.
The recipe needs
3 tomatoes and 4 eggs.
First, use the stock
as it is.
Second, only for the
calculation, change
the tomatoes' expiry
date to 2026-10-01.
Show the command and
both results.
Don't change files.
If you can't run it,
tell me.
```

| Tomatoes expire | Tomatoes to buy | Eggs to buy |
|:---|:---|:---|
| October 12 | 1 | 4 |
| October 1 | 3 | 4 |

**③ Check the activity log.** The second list needs 2 more tomatoes because the 2 in the fridge expired. If you see 2 tomatoes and 3 eggs, check whether it used the built-in recipe.

You only got an explanation, with no run in the log? Then all you know is that the numbers are right. You can check the original recipe with [this command](shopping-list-lab.en.md#red-light), but Grandma’s recipe still needs its own test.

**Want to run both checks yourself in Python?**

In your fixed `shopping-list`, add `check_recipe.py`, paste this and run `python check_recipe.py`. It changes only a copy in memory and prints both lists in order.

```python
from copy import deepcopy
from shopping import FRIDGE, TODAY, to_buy

recipe = {"tomato": 3, "egg": 4}
fridge = deepcopy(FRIDGE)
print(to_buy(recipe, fridge, TODAY))
fridge["tomato"]["expires"] = "2026-10-01"
print(to_buy(recipe, fridge, TODAY))
```

</details>

<a id="projects"></a>
## 🎯 Curated projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI tools and learning resources">
<table align="center">
<thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Sources</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Practice Git</th><td><div data-field="entry"><strong><code>learnGitBranching</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Learn Git with animations. Start with the first two levels</div><div data-field="when"><strong>Use for:</strong> Seeing how save points and branches work</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/pcottle/learnGitBranching">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>pre-commit</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How to run many checks together</div><div data-field="when"><strong>Use for:</strong> Checking every time before you save a version</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/pre-commit/pre-commit">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Safe MCP connections</th><td><div data-field="entry"><strong>MCP Connect to local servers</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How to open only certain folders</div><div data-field="when"><strong>Use for:</strong> Connecting your first local tool</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>MCP Security Best Practices</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Granting few permissions, protecting sign-ins</div><div data-field="when"><strong>Use for:</strong> Connecting an account or remote service</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>github-mcp-server</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> <code>--read-only</code> and choosing tools</div><div data-field="when"><strong>Use for:</strong> Reading GitHub PRs and issues</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/github/github-mcp-server">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>servers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Official samples, not meant for production</div><div data-field="when"><strong>Use for:</strong> Seeing how an MCP server is written</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/modelcontextprotocol/servers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle" width="80">Verification and review</th><td><div data-field="entry"><strong>GitHub Actions Secure Use</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Fewest permissions, untrusted input, pinned versions</div><div data-field="when"><strong>Use for:</strong> Any workflow that uses keys</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://docs.github.com/en/actions/reference/security/secure-use">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code GitHub Actions</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Setup and permissions</div><div data-field="when"><strong>Use for:</strong> Running Claude Code on GitHub</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/github-actions">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-code-action</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Official examples and settings</div><div data-field="when"><strong>Use for:</strong> Starting from a working template</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/anthropics/claude-code-action">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Codex GitHub Action</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Permissions, triggers and output</div><div data-field="when"><strong>Use for:</strong> Running Codex on GitHub</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://learn.chatgpt.com/docs/github-action">OpenAI official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>codex-action</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> <code>:read-only</code> and safety settings</div><div data-field="when"><strong>Use for:</strong> Latest settings and examples</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/openai/codex-action">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Playwright CLI</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Opening pages, clicking and taking screenshots</div><div data-field="when"><strong>Use for:</strong> Checking a button after you edit a page</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/microsoft/playwright-cli">GitHub repo</a> · Apache-2.0<br><small>Checked 2026-11-19 UTC</small></div></td></tr>
</tbody>
</table>
</div>

Before you install a tool, check its source, permissions, recent updates and how to remove it.

## ✅ Self-check

- [ ] I saw the tests go from red to green, and I know which line caused it.
- [ ] I read the change before I decided whether to merge it.
- [ ] Someone else can open the project, and their assistant reads the same rules.

[Go back to B5](A3-cli-production.en.md), or start the [capstone project](../../CAPSTONE.en.md#track-a-project).
