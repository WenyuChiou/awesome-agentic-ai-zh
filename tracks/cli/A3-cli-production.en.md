# B5 — From one request to a change you can merge

> [繁體中文](./A3-cli-production.md) | [简体中文](./A3-cli-production.zh-Hans.md) | **English**

<a id="a3--check-links-with-github"></a>
<a id="a3--connect-a-cli-agent-to-a-safe-team-workflow"></a>

> [← Shared by B and C](../../stages/harness-and-loop.en.md) · **Track B · Develop with a coding agent** · Next: [Capstone](../../CAPSTONE.en.md#track-a-project)

Someone at home says, “The tomatoes expire tomorrow. Can the list remind us to use them first?”

This stop joins the earlier steps into one flow, from a one-sentence request to a version everyone can use.

**Request → plan first → change → test → check before sharing → open a pull request (PR) → GitHub checks again → you decide**

## 📌 Learning Goals

- Turn a one-sentence request into a plan you can read and check.
- Have GitHub run the tests every time, even if you forget to on your computer.
- Look at the differences and check results, then decide whether to merge.
- Let someone else use the project with the same rules and checks.

## 🚪 Entry Requirements

- You’ve finished [Shared by B and C](../../stages/harness-and-loop.en.md), and `shopping-list` has a rules file, a Skill and a check before each save.
- You have a GitHub account. First time? Start with the [GitHub guide](../../resources/github-guide.en.md).

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

About an hour. The example is small, so each check usually takes less than a minute. A private project uses your free GitHub Actions minutes. Check how many are left on your account’s Billing page first. When you ask the assistant to do something, it uses your plan’s allowance.

</details>

## 🧩 Three Core Terms First

- **Pull request (PR)** — Shows a change to people. It joins the main version only after someone agrees.
- **Continuous integration (CI)** — Checks every submitted change automatically. Here **GitHub Actions** runs the tests.
- **Review** — Before merging, a person looks at the differences and check results, then decides whether to accept them.

## 📚 Required Reading

1. [GitHub: About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests) — see what each tab on a PR page is for.
2. [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use) — start with granting only the permissions needed.

## 🛠 Hands-on Exercises

<a id="put-online"></a>
### Exercise 1: Put the project on GitHub

**① Look at what you’re about to upload.** The folder should hold only the example. No passwords, phone numbers or addresses. You can also ask your assistant “Is this project ready to share?” and let the Skill from B3 check it.

**② Create a new project on GitHub.** Name it `shopping-list` and choose **Private**. Leave every other option unchecked. The page then gives you a web address.

**③ Send the folder up.** Replace `YOUR_URL` with that address.

```bash
git branch -M main
git remote add origin YOUR_URL
git push -u origin main
```

Refresh the page. If you see `shopping.py`, it worked.

<a id="cli-10"></a>
<a id="hands-on-exercise-cli-10-give-a-pr-one-more-read-only-checker"></a>
### Exercise 2: Ask GitHub to run the tests too

The check from the last stop runs only on your computer. It can’t catch edits made on another computer or on the web page.

**① Add the check file.** On the GitHub project page, choose **Add file → Create new file**. Name it `.github/workflows/tests.yml` and paste this.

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

**② Click Commit changes** and save it straight to `main`.

**③ Bring it back to your own computer.**

```bash
git pull
```

When someone opens a PR, this runs the tests on a clean computer. `contents: read` lets it only read files. `timeout-minutes` gives it five minutes at most.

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
- **Do you understand it?** If not, ask for it in plain words. Don’t rush to say yes.

<a id="run-the-flow"></a>
### Exercise 4: Let it finish, then take over

Happy with the plan? [Switch back to a mode that can edit files](A1-cli-intro.en.md#cli-1) and paste this in **the same chat**.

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

**When it stops, it’s your turn to check.** First run `python -m unittest`. Then open `shopping.py`, change the tomato’s expiry date to `2026-10-09`, save the file and run it.

```bash
python shopping.py
```

```text
Buy: egg x 3
Use soon: tomato
```

Your wording may differ. What matters is that it reminds you about the tomato. Then change the date back to `2026-10-12` and use `git diff` to confirm that only the new feature is left.

**All correct? Save and upload.**

```bash
git add shopping.py test_shopping.py
git commit -m "Remind me to use food soon"
git push -u origin use-soon
```

<a id="open-pr"></a>
### Exercise 5: Open a PR and confirm the check really works

**① Open the PR.** On GitHub, click **Compare & pull request**. Write three things in the description, then click **Create pull request**.

```text
What changed:
Food that expires today
or tomorrow now gets a
"Use soon" reminder.
How I checked:
Added one test.
All tests pass.
Please look at:
Is the reminder clear?
```

Scroll down and wait for a green check mark next to **Tests**.

**② Break it once on purpose.** On the PR page, switch to the `use-soon` branch and edit `shopping.py` right there. Add `oops` as the last line and save to the same branch.

The check on your computer doesn’t cover the web page, so the save goes through. Soon the PR gets a **red cross**. Click into it to find `NameError`.

**③ Change it back.** Edit the file again and delete `oops`. Wait for it to turn green.

**If you’ve only seen green, you don’t know whether the check works.** Once it has turned red, you can trust it.

<a id="you-decide"></a>
### Exercise 6: You decide whether to merge

Open **Files changed** in the PR and check each item before you decide.

- [ ] Only `shopping.py` and `test_shopping.py` changed.
- [ ] All the original tests are still there, with the same answers.
- [ ] I understand each new piece of code, or had the assistant explain it.
- [ ] The latest check is green, not just an earlier one.

All checked? Click **Merge pull request**. Unsure about one? Don’t merge yet. Leave a comment and ask.

Then get the merged version on your own computer.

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

If you can’t find a number, write “unknown.” Don’t guess. After three records of the same kind of work, you’ll see which step takes longest.

<a id="cli-12"></a>
<a id="hands-on-exercise-cli-12-safely-hand-a-skill-to-a-teammate"></a>
### Exercise 8: Hand it to someone else

The rules, Skill and checks are saved in the project, so anyone who gets it has the same set.

Ask a relative or colleague to help. First invite them under **Settings → Collaborators** in the GitHub project. On your own? Use a different folder and pretend you’re new.

```bash
git clone YOUR_URL new-friend
cd new-friend
git config core.hooksPath hooks
```

Run the third line yourself, once. To protect you, Git doesn’t turn on other people’s check files automatically.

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

If it answers all three, the handoff is done. If not, something is missing from the instructions. Go back and add it.

<a id="three-questions-before-you-grant-more-access"></a>
<a id="remember-only-this-production-safety-loop"></a>
<a id="which-files-can-the-assistant-read"></a>
<a id="follow-the-safety-ladder-first"></a>
## Want it to do more? Ask three questions first

- **What can it reach?** One more folder or one more account counts.
- **Where can I look up what it did?** Differences, test results and PRs are all records.
- **How do I undo a mistake?**

If you can’t answer one, keep the permissions as they are for now. After an assistant upgrade, try exercise 5 again in the practice project to confirm the check still blocks mistakes.

<a id="ai-in-ci"></a>
### Optional: let AI look at the PR too

Tests only catch what they ask about. Another assistant can read the differences and point out anything suspicious. It only gives an opinion. You still decide.

The simplest way is a separate, read-only chat.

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

Claude Code and Codex both have official GitHub Actions that can comment on a PR. For setup, see the [official Claude Code docs](https://code.claude.com/docs/en/github-actions) or the [official Codex docs](https://learn.chatgpt.com/docs/github-action). Check these points before you start.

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

- **Connect outside data** — Go back to [B4](../../stages/05-claude-code-ecosystem.en.md#connect-recipes) and open just one folder through the Model Context Protocol (MCP).
- **Split work between two assistants** — One looks things up while the other edits files. See [5.5 in B4](../../stages/05-claude-code-ecosystem.en.md#track-b-start) and the [Subagent cookbook](../../resources/subagent-cookbook.en.md).
- **Compare results from many runs** — Start with [evaluation and records in C4](../../stages/07-multi-agent-production.en.md), then pick a tool from the list below.

## 🎯 Curated Projects

Stars show this course’s recommendations. Start with five-star entries. Check sources and permissions before installing.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI tools and learning resources">
<table align="center">
<thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Sources</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Safe MCP connections</th><td><div data-field="entry"><strong>MCP Connect to local servers</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Allowed directories and explicit authorization</div><div data-field="when"><strong>When to use:</strong> Connecting a local server for the first time</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>MCP Security Best Practices</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Least privilege, scopes, and token handling</div><div data-field="when"><strong>When to use:</strong> Before connecting an account or remote service</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>github-mcp-server</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> <code>--read-only</code>, toolsets, and tools allow-list</div><div data-field="when"><strong>When to use:</strong> Reading GitHub PRs/issues</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/github/github-mcp-server">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>servers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Reference implementations and the not-production-ready warning</div><div data-field="when"><strong>When to use:</strong> Learning the protocol or reading example code</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/modelcontextprotocol/servers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle" width="80">Verification and review</th><td><div data-field="entry"><strong>GitHub Actions Secure Use</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Least privilege, untrusted input, and pinning SHAs</div><div data-field="when"><strong>When to use:</strong> Before writing any workflow with secrets</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://docs.github.com/en/actions/reference/security/secure-use">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code GitHub Actions</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Official setup, permissions, and troubleshooting</div><div data-field="when"><strong>When to use:</strong> Running Claude Code in CI</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/github-actions">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-code-action</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Official examples and action inputs</div><div data-field="when"><strong>When to use:</strong> Starting from an executable template</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/anthropics/claude-code-action">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Codex GitHub Action</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Permission profile, trigger, and output</div><div data-field="when"><strong>When to use:</strong> Running Codex in CI</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://learn.chatgpt.com/docs/github-action">OpenAI official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>codex-action</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> <code>:read-only</code> and safety strategy</div><div data-field="when"><strong>When to use:</strong> Checking the latest inputs and examples</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/openai/codex-action">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Playwright CLI</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Open a page, click a button, and take a screenshot from the terminal</div><div data-field="when"><strong>When to use:</strong> After editing a local test page, check that its button still works</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/microsoft/playwright-cli">GitHub repo</a> · Apache-2.0<br><small>Checked 2026-11-19 UTC</small></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Observability and evaluation</th><td><div data-field="entry"><strong><code>langfuse</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Traces, usage, and eval</div><div data-field="when"><strong>When to use:</strong> Viewing multiple runs together</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/langfuse/langfuse">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>phoenix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Tracing and evaluation</div><div data-field="when"><strong>When to use:</strong> Observing an AI system locally</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/Arize-ai/phoenix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>helicone</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Proxy/gateway data flow and privacy boundary</div><div data-field="when"><strong>When to use:</strong> Collecting request records from a gateway</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/Helicone/helicone">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>promptfoo</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Eval cases and CI regression</div><div data-field="when"><strong>When to use:</strong> Comparing whether a change made things worse</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/promptfoo/promptfoo">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">Sharing Skills/plugins</th><td><div data-field="entry"><strong>Claude Code Plugins</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Plugin structure, installation, and marketplace</div><div data-field="when"><strong>When to use:</strong> Packaging for Claude Code</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/plugins">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Officially managed plugin directory</div><div data-field="when"><strong>When to use:</strong> Finding readable official examples</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers-marketplace</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Minimal marketplace shell</div><div data-field="when"><strong>When to use:</strong> Understanding curator-only structure</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/obra/superpowers-marketplace">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Directories and complete examples</th><td><div data-field="entry"><strong><code>awesome-mcp-servers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> Classify first, then check sources and permissions one by one</div><div data-field="when"><strong>When to use:</strong> When official resources lack the server you need</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/wong2/awesome-mcp-servers">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read first:</strong> How Skills, rules, and workflows fit together</div><div data-field="when"><strong>When to use:</strong> Looking at a complete example after the minimal workflow works</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>

Found a tool you like? Don’t install it right away. Check each MCP server, Action, Skill and plugin yourself.

Before installing, confirm the source, the permissions it needs, recent updates and how to remove it.

<a id="a3-check"></a>

<a id="-track-a-completion-check"></a>
## ✅ Track B Completion Check

- [ ] I read the plan before I agreed to changes, and the final differences match it.
- [ ] I saw the PR turn red, and I saw it turn green again.
- [ ] I clicked merge myself. The assistant didn’t.
- [ ] In a different folder, a new chat could tell me the project rules and how to check a change.

If you did all four, you’ve finished Track B.

- To use the whole flow at work, do the [Capstone](../../CAPSTONE.en.md#track-a-project), with quotes and a weekly report.
- To have an assistant operate web pages, see [Operate web pages (optional)](../../stages/08-agent-interfaces.en.md).
- To write an assistant of your own, start with [C1](../../stages/03-tool-use-and-hello-agent.en.md).

<details markdown="1">
<summary>Stuck? See which one matches</summary>

- **`git push` asks you to sign in** — Follow the screen and sign in with your browser. Don’t paste passwords or keys to your assistant.
- **No Tests on the PR** — The check file must be in `main`, at `.github/workflows/tests.yml`. Save the check file first, then open the PR.
- **Green on your computer, red on GitHub** — Click in and see which test failed. A common cause is a file you forgot to save to Git.
- **The assistant committed on its own** — Go back to the rules in [B3](A2-cli-workflow.en.md#cli-5), then change commits to ask you first.

</details>
