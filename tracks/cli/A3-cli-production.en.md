# B5 — From one request to a change you can merge

> [繁體中文](./A3-cli-production.md) | [简体中文](./A3-cli-production.zh-Hans.md) | **English**

<a id="a3--check-links-with-github"></a>
<a id="a3--connect-a-cli-agent-to-a-safe-team-workflow"></a>

> [← Shared by B and C](../../stages/review-and-trim.en.md) · **Track B · Use a coding agent** · Next: [Capstone](../../CAPSTONE.en.md#track-a-project)

“The tomatoes expire tomorrow. Can the list remind us to use them first?”

A GitHub **pull request (PR)** lets your family see the changes before you merge.

**Request → plan → edit → test → check before sharing → open a PR → GitHub checks → you decide**

## 📌 Learning goals

- Turn a one-sentence request into a plan you can read and check.
- Have GitHub test every change.
- Read the results, then decide whether to merge.
- Share the project with the same rules and checks.

## 🚪 Entry requirements

- You’ve finished [Shared by B and C](../../stages/harness-and-loop.en.md), and `shopping-list` has a rules file, a Skill and a check before each save.
- You have a GitHub account. New to it? Read [Getting started with GitHub](../../resources/github-guide.en.md).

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

1. [GitHub: About pull requests](https://docs.github.com/en/pull-requests/get-started/about-pull-requests) — see what each tab on a PR page is for.
2. [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use) — start with granting only the permissions needed.

## 🛠 Hands-on exercises

<a id="put-online"></a>
### Exercise 1: Put the project on GitHub

**① Look at what you’re about to upload.** The folder should hold only the example. No passwords, phone numbers or addresses. You can also ask “Is this project ready to share?” and let the Skill from B3 check.

**② Create a new project on GitHub.** Name it `shopping-list` and choose **Private**. Leave the rest unchecked. The page then gives you a web address.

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

[Set your assistant to read-only](A1-cli-intro.en.md#permission-modes) and paste the request.

```text
My family wants this:
if food expires today
or tomorrow, the list
says "Use soon".
No reminder if it lasts
longer than that.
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

<a id="run-the-flow"></a>
### Exercise 4: Let it finish, then take over

Happy with the plan? [Switch back to a mode that can edit files](A1-cli-intro.en.md#switch-mode) and paste this in **the same chat**. If switching starts a new chat, copy the plan first and paste it in too.

```text
Follow the plan.
1. Create a branch
   named use-soon.
2. Add the tests first
   and see them fail.
3. Edit the code and
   run the tests.
   If they fail, change
   it 3 times at most.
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

The sharing check will flag two uncommitted files. That’s fine, because you haven’t checked them yet.

**When it stops, it’s your turn to check.** First run `python -m unittest`. Then open `shopping.py`, change the tomato’s expiry date to `2026-10-09`, save the file and run it.

```bash
python shopping.py
```

```text
Buy: egg x 3
Use soon: tomato
```

Your wording may differ. Just check for the tomato reminder. Then change the date back to `2026-10-12`. `git diff` should show only the new feature.

**All correct? Save and upload.** First run `git branch --show-current`. It should say `use-soon`. If it says `main`, run `git switch -c use-soon`.

```bash
git add shopping.py test_shopping.py
git commit -m "Remind me to use food soon"
git push -u origin use-soon
```

<details markdown="1">
<summary>Did the assistant already commit?</summary>

Then `git diff` is empty. Use `git diff origin/main` to see what it changed. If it’s all correct, run only the last line. Afterwards, go back to the rules in [B3](A2-cli-workflow.en.md#cli-5) and make it ask you before it commits.

</details>

<a id="open-pr"></a>
### Exercise 5: Open a PR and confirm the check really works

**① Open the PR.** On GitHub, click **Compare & pull request**. Write three things in the description, then click **Create pull request**.

```text
What changed:
Food that expires today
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
- **Green on your computer, red on GitHub.** Click in and see which test failed. A common cause is a file you forgot to save to Git.

</details>

**② Break it once on purpose.** On the PR page, click `use-soon` under the title and edit `shopping.py` right there. Add `oops` as the last line, with no spaces before it. Save to the same branch.

The check on your computer doesn’t cover the web page, so it saves. Soon the PR gets a **red cross**. Click it to find `NameError`.

**③ Change it back.** Edit the file again and delete `oops`. Wait for it to turn green.

**Seeing only green doesn’t prove the check works.** Once it has turned red, you can trust it.

<a id="you-decide"></a>
### Exercise 6: You decide whether to merge

Open **Files changed** in the PR and check each item before you decide.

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
### Exercise 7: Keep a receipt

To judge later whether this was worth it, you need a record to compare. Fill in this card once.

```text
Request:
Use-soon reminder
Tries before it passed:
Minutes I spent:
Allowance it used:
Problems I caught:
```

Can’t find a number? Write “unknown.” After three records, you’ll see which step takes longest.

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

- **Connect outside data** — Go back to [B4](../../stages/05-claude-code-ecosystem.en.md#connect-recipes) and practice reading just one folder.
- **Split work between two assistants** — One looks things up while the other edits files. See [5.5 in B4](../../stages/05-claude-code-ecosystem.en.md#track-b-start) and the [Subagent cookbook](../../resources/subagent-cookbook.en.md).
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
## ✅ Track B completion check

- [ ] I read the plan before I agreed to changes, and the final differences match it.
- [ ] I saw the PR turn red, and I saw it turn green again.
- [ ] I clicked merge myself. The assistant didn’t.
- [ ] In a different folder, a new chat could tell me the project rules and how to check a change.

If you did all four, you’ve finished Track B.

- To use the whole flow at work, do the [Capstone](../../CAPSTONE.en.md#track-a-project), with quotes and a weekly report.
- To have an assistant operate web pages, see [Operate web pages (optional)](../../stages/08-agent-interfaces.en.md).
- To write an assistant of your own, start with [C1](../../stages/03-tool-use-and-hello-agent.en.md).
