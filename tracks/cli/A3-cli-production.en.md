# B5 — Can you take your tracker to another computer?

> [繁體中文](./A3-cli-production.md) | [简体中文](./A3-cli-production.zh-Hans.md) | **English**

<!-- freshness: canonical=tracks/cli/A3-cli-production.md; verified_on=2026-12-30; scope=firefly-iii-license; max_age_days=90 -->

<a id="b5--from-one-request-to-a-change-you-can-merge"></a>
<a id="a3--check-links-with-github"></a>
<a id="a3--connect-a-cli-agent-to-a-safe-team-workflow"></a>

> [← Shared by B and C](../../stages/review-and-trim.en.md) · **Track B · Use a coding agent** · Next: [Capstone](../../CAPSTONE.en.md#track-a-project)

What survives a reload? Add backups, then check for double counting.

## 📌 Learning goals

- Save a backup and restore it in another window.
- Tell a duplicate from another purchase at the same price.
- Compare the agent’s claims with what you saw.
- Share a clean copy.
- Optional · Collaborate on GitHub.

## 🚪 Entry requirements

Use [B4](code-and-test.en.md#ledger-b4). February missing after reload? Import A and B for 180. The app is free. Check plan costs and [permissions](../../stages/harness-and-loop.en.md).

[Download Daybook](../../examples/ledger/ledger.en.zip) · [Which version?](../../examples/ledger/README.en.md)

<a id="ledger-b5"></a>

## Try a second breakfast

A **backup** saves your entries. **Restore** reads them back. See the [samples](../../examples/ledger/README.en.md).

```text
Edit only index.html.
Add backup and restore
across windows. Ask
before replacing data.
Keep entries on error.
Never upload files.
```

![Download a backup and confirm before replacing entries in another window](../../examples/ledger/screens/B5.en.png)

1. **Verification.** Reimport `A.csv`. F01 counts once. February stays at **180**.
2. **Testing.** Import `another.csv`. F03 adds a second breakfast (60) that day. February reaches **240**. Try `missing.csv`. Expect a date warning and unchanged totals.
3. Save a backup. Load it in a new window. Cancel. Nothing should change. Load again and confirm. Check February (**240**) and January (**560**).

A friend or a new chat can **review** your work. For **evaluation (Eval)**, repeat the same import, refund and restore checks after each edit.

```text
Use check-ledger.
Check for F03 first.
Compare expected and
actual results. Flag
anything untested.
```

## Hand it to someone else

Remove personal data. Share `index.html`, `LICENSE`, sample bills and instructions. No backups. Can a friend import bills, read the report, back up and restore without AI? Try it solo, too.

Try exporting to Excel or see how [Firefly III](https://github.com/firefly-iii/firefly-iii) handles accounts. AGPL-3.0 license (copyleft) — derivative products that ship modifications must follow the terms. [Resources](#b5-resources) · [Finish](#b5-check)

<small>Firefly III license checked · 2026-12-30 UTC</small>

<a id="ledger-options"></a>
## Optional · Test a different project

Use the repaired `shopping-list` from [the B4 optional exercise](code-and-test.en.md#save-point). Keep it separate from your tracker.

<details markdown="1">
<summary>Optional · What changes if the tomatoes expire earlier?</summary>

<a id="verify-list"></a>

<p align="center"><img src="../../resources/ui/course/goal.webp" width="26" height="26" align="absmiddle" alt=""> Predict &nbsp; → &nbsp; <img src="../../resources/ui/course/terminal.webp" width="26" height="26" align="absmiddle" alt=""> Run &nbsp; → &nbsp; <img src="../../resources/ui/course/check.webp" width="26" height="26" align="absmiddle" alt=""> Compare</p>

**Try a different date**

**① Work out your answer first.** Grandma needs 3 tomatoes and 4 eggs. It’s October 8. The eggs are still expired. What if the tomatoes expired on October 1 instead of October 12?

**② Ask for a second run.** Start a new chat in the B4 folder.

```text
Run to_buy twice
from shopping.py.
Use 3 tomatoes and
4 eggs for the recipe.
Use the fridge as is,
then change just the
tomato expiry date to
2026-10-01 in memory.
Show both commands
and their results.
Don’t edit files.
Tell me if you can’t
run the code.
```

| Tomatoes expire | Tomatoes to buy | Eggs to buy |
|:---|:---|:---|
| October 12 | 1 | 4 |
| October 1 | 3 | 4 |

**③ Check the activity log.** The second list needs 2 more tomatoes because the 2 in the fridge expired. If you see 2 tomatoes and 3 eggs, check whether it used the built-in recipe.

Only an explanation and no record of a run? You can confirm the arithmetic. [B4’s commands](code-and-test.en.md#red-light) check the original recipe. Grandma’s recipe still needs a separate run.

**Want to run both checks yourself in Python?**

Save this as `check_recipe.py` in the folder you fixed in B4. Run `python check_recipe.py`. It changes a copy in memory and prints both lists.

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

<a id="github-practice"></a>
## Optional · Work on the code together

“Those tomatoes expire tomorrow. Can the list remind us to use them first?” Try reviewing this change together on GitHub.

Use the built-in recipe after [B4’s Git lab](code-and-test.en.md#save-point) and [the pre-commit check](../../stages/harness-and-loop.en.md#harness). Verify all 4 tests. Inspect and commit only instructions and Skills you intend to share.

Need an account? [Start with GitHub](../../resources/github-guide.en.md).

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

About an hour. The example is small, so each check usually takes less than a minute. A private project uses your free GitHub Actions minutes. Check how many are left on your account’s Billing page first. When you ask the assistant to do something, it uses your plan’s allowance.

</details>

<a id="-three-core-terms-first"></a>
## 🧩 Four core terms first

- **Branch** — A separate copy of the project. Changes there don’t touch the main version, `main`.
- **Pull request (PR)** — Shows a change to people. It joins the main version only after someone agrees.
- **Continuous integration (CI)** — Checks every submitted change automatically. Here **GitHub Actions** runs the tests.
- **Review** — Before merging, a person reads the changes and check results, then decides whether to accept them.

## 📚 Required reading

For the optional lab.

1. [GitHub: About pull requests](https://docs.github.com/en/pull-requests/get-started/about-pull-requests) — PR tabs.
2. [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use) — permissions.

## 🛠 Hands-on exercises

<a id="put-online"></a>
### Exercise 1: Put the project on GitHub

**① Check what you’ll upload.** Share only practice files. Look for passwords, phone numbers and addresses. You can also try [B2’s pre-sharing check](A2-cli-workflow.en.md#cli-6).

**② Create a GitHub repository.** Name it `shopping-list`, choose **Private** and leave the rest blank. Copy the **HTTPS** URL ending in `.git`.

**③ Send the folder up.** Replace `YOUR_URL` with that address.

```bash
git branch -M main
git remote add origin YOUR_URL
git push -u origin main
```

Refresh the page. If you see `shopping.py`, it worked.

<details markdown="1">
<summary>Asked to sign in? Do this</summary>

- **A browser opens.** Sign in there.
- **The terminal asks for Username and Password.** GitHub won’t accept your account password. Install [GitHub CLI](https://cli.github.com/), run `gh auth login`, follow the steps and push again.

Don’t paste passwords or keys to your assistant.

</details>

<a id="cli-10"></a>
<a id="hands-on-exercise-cli-10-give-a-pr-one-more-read-only-checker"></a>
### Exercise 2: Ask GitHub to run the tests too

The check from the last stop runs only on your computer. It misses edits made on another computer or on the web page.

**① Add the check file.** On the project page, choose **Add file → Create new file**. Name it `.github/workflows/tests.yml` and paste this.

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

Each PR runs the tests on a clean computer. `contents: read` lets it only read files. `timeout-minutes` gives it five minutes at most.

**② Click Commit changes** and save it straight to `main`.

**③ Bring it to your own computer.**

```bash
git pull
```

<a id="plan-first"></a>
### Exercise 3: Read the plan before you say yes

<details markdown="1">
<summary>See the request and copy the prompt</summary>

[Set your assistant to read-only](A1-cli-intro.en.md#permission-modes) and paste the request.

```text
My family wants this:
if food expires today
or tomorrow, the list
says "Use soon".
No reminder for later
expiry dates.
None if it has already
expired.

Plan first:
1. Which tests to add
2. Which files
   to change
3. How to tell
   it's done
Don't edit files yet.
```

Ask yourself three things as you read.

- **Do the tests tell four kinds of dates apart?** Expired, today, tomorrow and the day after each have their own answer.
- **Does it touch only the files it should?** Just `shopping.py` and `test_shopping.py`.
- **Do you understand it?** If not, ask for plain words before you say yes.

</details>

<a id="run-the-flow"></a>
### Exercise 4: Let it finish, then take over

<details markdown="1">
<summary>Check the change and the tests, then push the branch</summary>

Happy with the plan? [Switch back to a mode that can edit files](A1-cli-intro.en.md#switch-mode) and paste this in **the same chat**. If switching starts a new chat, copy the plan first and paste it in too.

```text
Follow the plan.
1. Create a branch
   named use-soon.
2. Add the tests first
   and see them fail.
3. Edit the code and
   run the tests.
   If tests fail, try
   at most 3 fixes.
4. Once they pass,
   check if it's ready
   to share.
5. List the files you
   changed, how many
   tries it took and
   anything you're
   unsure about.
Don't commit or push.
```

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

**① Open the PR.** On GitHub, click **Compare & pull request**. Write three things in the description, then click **Create pull request**.

```text
What changed:
Food expiring today
or tomorrow now gets a
"Use soon" reminder.
How I checked:
Added tests.
All tests pass.
Please look at:
Is the reminder clear?
```

Scroll down until **Tests** shows a green check mark.

<details markdown="1">
<summary>No Tests, or is it red?</summary>

- **You can’t see Tests.** The check file must be in `main`, at `.github/workflows/tests.yml`. Save the check file first, then open the PR.
- **Green on your computer, red on GitHub.** Click in and see which test failed. A common cause is a file missing from the commit.

</details>

**② Break it once on purpose.** On the PR page, click `use-soon` under the title and edit `shopping.py` right there. Add `oops` as the last line, with no spaces before it. Save to the same branch.

The check on your computer doesn’t cover the web page, so it saves. Soon the PR gets a **red cross**. Click it to find `NameError`.

**③ Change it back.** Edit the file again and delete `oops`. Wait for it to turn green.

**Seeing only green doesn’t prove the check works.** Once it has turned red, you can trust it.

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

<details markdown="1">
<summary>Compare how long it took with and without help</summary>

Did you spend more time waiting or reviewing? Record both to compare next time.

```text
Request:
Use-soon reminder
Tries until it passed:
Minutes waiting:
Minutes reviewing:
Usage:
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
I'm new here.
Read the project rules
and the readme.
Tell me:
1. What it does
2. Which rules apply
   when I edit files
3. How to check that
   nothing broke
Just answer.
Don't edit files.
```

If it answers all three, the handoff is done. If not, add what’s missing to the instructions.

<a id="three-questions-before-you-grant-more-access"></a>
<a id="remember-only-this-production-safety-loop"></a>
<a id="which-files-can-the-assistant-read"></a>
<a id="follow-the-safety-ladder-first"></a>
## 🔑 Want it to do more? Ask three questions first

- **What can it reach?** One more folder or one more account counts.
- **Where can I look up what it did?** Differences, test results and PRs are all records.
- **How do I undo a mistake?**

If you can’t answer one, keep the permissions as they are for now. After an assistant upgrade, try exercise 5 again in the practice project to confirm the check still blocks mistakes. Then see [which rules you can delete](../../stages/review-and-trim.en.md#trim).

<a id="ai-in-ci"></a>
### Optional: let AI look at the PR too

Tests only catch what they ask about. Another assistant can point out anything suspicious. You still decide. Use a separate, read-only chat, as in [Exercise 1 on the previous page](../../stages/review-and-trim.en.md#review).

```text
Compare the use-soon
branch with main.
Look for anything that
could go wrong.
Give file names and
line numbers.
If you're not sure,
say so.
Don't edit files.
```

<details markdown="1">
<summary>Want AI to review automatically on GitHub? Look at the risks first</summary>

Claude Code and Codex both have official GitHub Actions that can comment on a PR. For setup, see the [official Claude Code docs](https://code.claude.com/docs/en/github-actions) or the [official Codex docs](https://learn.chatgpt.com/docs/github-action). For GitHub Copilot or Grok Build, start from [the previous page](../../stages/review-and-trim.en.md#review). Check these points before you start.

- Test only in your own practice project and on branches you created. A PR from someone else may hide instructions meant for your assistant.
- Keep keys in GitHub **Secrets**, never in files, prompts or logs.
- Give the workflow only `contents: read`. If it needs to comment, add just that one permission.
- Don’t use `pull_request_target` to download and run a stranger’s code.
- Pin third-party Actions to a full commit SHA. A version tag can be moved to different content.
- Set a time limit and a monthly spending limit. Look at model fees and GitHub Actions minutes separately.

</details>

<a id="-playbook-4-dispatching-subagents-for-independent-tasks"></a>
<a id="cli-9"></a>
<a id="hands-on-exercise-cli-9-connect-only-one-mcp-server"></a>
### What else would you like to learn?

- **Connect outside data** — Go back to [B3](../../stages/05-claude-code-ecosystem.en.md#connect-recipes) and practice reading just one folder.
- **Split work between two assistants** — One looks things up while the other edits files. See [5.5 in B3](../../stages/05-claude-code-ecosystem.en.md#track-b-start) and the [Subagent cookbook](../../resources/subagent-cookbook.en.md).
- **Compare results from many runs** — Start with [evaluation and records in C4](../../stages/07-multi-agent-production.en.md), then pick a tool below.
- **Follow along by phone** — Steps are below. Don’t approve a command you can’t follow.

<a id="from-your-phone"></a>
<details markdown="1">
<summary>Want to follow along from your phone?</summary>

You can leave your desk while the assistant works. From your phone, check its progress, add a message, or decide whether it may run something.

- **Claude Code** — Type `/remote-control` inside a Claude Code session and scan the QR code with the Claude app. It needs a paid plan; an API key alone won’t work. [Official guide](https://code.claude.com/docs/en/remote-control)
- **Codex** — In the ChatGPT desktop app, open **Settings → Connections → Control this Mac or PC** and scan the QR code with your phone. The official steps cover ChatGPT for iOS. [Official guide](https://learn.chatgpt.com/docs/mobile)
- **Antigravity** — In the desktop app, turn it on under **Settings → Environments → Remote Control** and scan the QR code with the phone app. In the CLI, type `/remote-control`, open the link it prints on your phone and keep the terminal window open. Sign in to the same Google Account on both. The phone app isn’t available in the European Economic Area, the UK or Switzerland. [Setup steps](https://antigravity.google/docs/remote-control/) · [Where it’s available](https://antigravity.google/docs/mobile/overview/)

**Keep your computer on and online.** All three do the work on your computer, so it stops when the computer sleeps. If you want to turn the computer off, use their cloud versions instead. The work then runs on the vendor’s machines. On a company account, an admin may need to turn this on first.

**Read carefully before you approve on a small screen.** If a command isn’t clear, or you haven’t seen the whole diff, don’t approve it. Decide when you’re back at your computer. The same goes for merging a PR.

<small>Official docs checked · 2026-12-26 UTC · not run</small>

</details>

<a id="b5-resources"></a>
## 🎯 Curated projects

Stars show this course’s recommendations. Start with five-star entries.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI tools and learning resources">
<table align="center">
<thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Sources</th></tr></thead>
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
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Observability and evaluation</th><td><div data-field="entry"><strong><code>langfuse</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Steps, usage and scores for each run</div><div data-field="when"><strong>Use for:</strong> Viewing many runs together</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/langfuse/langfuse">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>phoenix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Recording steps and scoring runs</div><div data-field="when"><strong>Use for:</strong> Watching runs locally</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/Arize-ai/phoenix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>helicone</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Requests pass through it, so see where data goes</div><div data-field="when"><strong>Use for:</strong> Recording every model call</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/Helicone/helicone">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>promptfoo</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Writing test cases and running them automatically</div><div data-field="when"><strong>Use for:</strong> Seeing if a change made results worse</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/promptfoo/promptfoo">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">Sharing Skills/plugins</th><td><div data-field="entry"><strong>Claude Code Plugins</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Structure, installation and marketplaces</div><div data-field="when"><strong>Use for:</strong> Packaging Skills for Claude Code</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/plugins/overview">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> The official plugin directory</div><div data-field="when"><strong>Use for:</strong> Finding real examples</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers-marketplace</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> The least a plugin marketplace needs</div><div data-field="when"><strong>Use for:</strong> Making your own plugin list</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/obra/superpowers-marketplace">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Directories and complete examples</th><td><div data-field="entry"><strong><code>awesome-mcp-servers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Browse by category, then check each source</div><div data-field="when"><strong>Use for:</strong> When official lists lack what you need</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/wong2/awesome-mcp-servers">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How Skills, rules and steps fit together</div><div data-field="when"><strong>Use for:</strong> A complete example after this stop</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>

Before you install a tool, check its source, permissions, recent updates and how to remove it.

<a id="a3-check"></a>

<a id="-track-a-completion-check"></a>

<a id="b5-check"></a>

## ✅ Track B completion check

- [ ] I can explain why both breakfasts count and a duplicate import does not.
- [ ] I restored a backup, verified February at 240 and prepared a clean copy.

- [ ] For the optional GitHub exercise, I saw tests go from red to green and reviewed the changes before deciding whether to merge.

- To use the whole flow at work, do the [Capstone](../../CAPSTONE.en.md#track-a-project), with quotes and a weekly report.
- To have an assistant operate web pages, see [Operate web pages (optional)](../../stages/08-agent-interfaces.en.md).
- To write an assistant of your own, start with [C1](../../stages/03-tool-use-and-hello-agent.en.md).
