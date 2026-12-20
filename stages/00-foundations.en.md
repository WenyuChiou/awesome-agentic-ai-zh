# Stage 0 — What to know before using an AI agent

> [繁體中文](./00-foundations.md) | **English** | [简体中文](./00-foundations.zh-Hans.md)

<a id="stage-0--foundations"></a>

<div class="aaz-stage-start" markdown="1">

You ask an assistant to add up three meals. It asks for access to your bank account. Would you agree?

Try three made-up expenses on your phone. What data does it need? What may it do? How can you check the total?

<div class="aaz-start-actions">
<a class="aaz-primary" href="#expense-practice">Check three expenses</a>
</div>
</div>

<a id="when-to-skip-this-stage"></a>

## Where should I start?

- Trying an assistant for the first time? [Turn a message into a draft reminder](../branches/for-everyday-users.en.md#reminder-practice).
- Looking for an open-source tool? [Find the instructions](#find-a-project).
- Want to run a program on your computer? [Meet the tools](#developer-tools) or [run the example](#first-local-exercise).
- Curious how AI answers questions? [Stage 1](01-llm-basics.en.md) introduces language models.

<a id="-learning-goals"></a>

## <img class="course-symbol" src="../resources/ui/course/goal.webp" width="28" height="28" alt=""> Learning Goals

- Explain what you want the assistant to do.
- Check the total as you add, edit and delete expenses.
- Decide whether the assistant needs access to the data it requests.
- Keep a copy of the original list in case an edit goes wrong.

<a id="-core-terms"></a>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" alt=""> Core Terms

- A **prompt** tells the assistant what you want. For example, “List today’s expenses.”
- **Test data** lets you try something out. We’ll use three fictional meal costs.
- **Permissions** control what the assistant can see and do, such as reading a file you choose.
- A **backup** is a copy you keep in case you need to restore the original.

<a id="expense-practice"></a>
<a id="-make-an-expense-tracker"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" alt=""> Practice checking three expenses

Open a new chat in the assistant you normally use. Paste this request.

```text
Make an expense tracker.
Let me add, edit and delete
expenses. After each change,
list them and total the day.

Start with these expenses:
Breakfast NT$80
Lunch NT$120
Dinner NT$150

If I can't try it here,
use a table in this chat.
Use only the data I give you.
Don't connect other accounts.
```

If you see a working tracker, try it. A table works too. If you only see code, reply “Show all three expenses and the total in a table here in the chat.”

### How do I know the total is right?

Check that the three meals total NT$350. Copy the original list into a note as a backup.

Check each new total. In chat, send one request at a time.

<div align="center" markdown="1">

| Try this | Total |
|:---|---:|
| Check that all three meals are listed | NT$350 |
| Change lunch from NT$120 to NT$130 | NT$360 |
| Delete dinner | NT$210 |

</div>

Wrong total? Count the entries. You should still see three after editing lunch. If both prices are there, say “Keep only the NT$130 lunch and recalculate.”

### Does the assistant need my files?

The three amounts are enough. Decline requests to connect your bank account or read an entire folder. Keep real statements out of this exercise.

Want a file? Ask “Put the two remaining expenses in a file I can open in a spreadsheet.” If you can download it, find the folder you saved it in and open the file to check the total.

<details markdown="1">
<summary>What do the letters at the end of a filename mean?</summary>

- **CSV (Comma-Separated Values)** files open in a spreadsheet so you can check each entry.
- **HTML (HyperText Markup Language)** describes a page your browser can display.
- **PDF (Portable Document Format)** keeps a report’s layout intact.
- **Markdown** uses plain text to mark headings and lists. The filename usually ends in `.md`.

</details>

<a id="-completion-check"></a>

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" alt=""> Completion Check

- [ ] After deleting dinner, I see only breakfast and lunch, totaling NT$210.
- [ ] I can explain why this exercise needs no bank connection.
- [ ] If an edit goes wrong, I know where to find the original list.

Using an app? Go to [Stage 1](01-llm-basics.en.md). Only two of three people replied. Can the assistant tell when everyone can meet?

Choose an optional topic or [browse the learning resources](#learning-resources).

[Read a project page](#find-a-project) · [Run a program](#developer-tools) · [Edit a document together](#share-changes)

<a id="find-a-project"></a>
<a id="-find-an-open-source-tool"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" alt=""> Optional: Is this tool right for me?

Many tools in this guide link to **GitHub**, where people share code, lessons and tools. A project page often opens with a list of files.

Try [our home page](../README.en.md). App users can stop after the first item.

1. The **README** introduces the project. Find “Where should I start?” Which path lets you skip coding?
2. The **License** tells you how you may use, change and share the work. Public code isn’t always open source. [Find this project’s license](../README.en.md#license).

<a id="developer-tools"></a>

## <img class="course-symbol" src="../resources/ui/course/terminal.webp" width="28" height="28" alt=""> Optional: Run a program on your computer

If you want to build an assistant, try fetching data with a program. Stage 3 uses a weather example. Here, look up a public account’s follower count on GitHub and check what your program receives and saves.

<a id="development-and-collaboration-terms"></a>

### What will the example use?

Know these tools? [Run the example](#first-local-exercise). Look up terms as you go.

<div class="reader-core-terms" role="region" tabindex="0" aria-label="Foundations core terms">
<table align="center">
  <thead><tr><th scope="col">Group</th><th scope="col">Term</th><th scope="col">Plain explanation</th><th scope="col">Use or boundary in this chapter</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Programs and execution</th><td><strong>Python</strong></td><td>A programming language used to write instructions and run programs.</td><td>The coding exercise uses Python to get data.</td></tr>
    <tr><td><strong>Terminal</strong></td><td>A window for entering and viewing text commands.</td><td>Run the coding exercise here.</td></tr>
    <tr><td><strong>CLI (Command-Line Interface)</strong></td><td>An interface for interacting with a program using text commands.</td><td>For example, enter a Python command.</td></tr>
    <tr><td><strong>Shell</strong></td><td>A command interpreter, such as PowerShell or Bash, that interprets and runs commands.</td><td>It usually runs in a terminal.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Data and interfaces</th><td><strong>API (Application Programming Interface)</strong></td><td>An interface that lets programs interact with another program or service according to rules.</td><td>Not limited to websites.</td></tr>
    <tr><td><strong>JSON (JavaScript Object Notation)</strong></td><td>A text format for structured data.</td><td>The exercise reads API data in JSON; it is not a script.</td></tr>
    <tr><td><strong>YAML (YAML Ain’t Markup Language)</strong></td><td>Another text data format, often used for configuration.</td><td>Indentation matters; it is not a script.</td></tr>
    <tr><td><strong>API token</strong></td><td>A secret credential, like a key, that lets a program prove its identity.</td><td>Do not publish or upload it; the coding exercise needs none.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Platform and project</th><td><strong>GitHub</strong></td><td>A platform for sharing code, tools, teaching materials, and online resources; many open-source projects collaborate there.</td><td>Public does not always mean open source; check the license.</td></tr>
    <tr><td><strong>Git</strong></td><td>A tool that records file versions and can run on your own computer.</td><td>Git and GitHub are different things.</td></tr>
    <tr><td><strong>Repository (Repo)</strong></td><td>A repository stores the files in a project and their version history.</td><td>This guide is one of the files in a repository.</td></tr>
  </tbody>
</table>
</div>

<a id="first-local-exercise"></a>

<a id="-hands-on-practice-build-a-small-github-data-tool"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" alt=""> Hands-on Practice: Build a Small GitHub Data Tool

Look up the follower count for `torvalds`, save it in `result.txt`, then record a version with Git. You won't need an account, payment, or upload.

Install [Python](https://www.python.org/downloads/) and [Git](https://git-scm.com/install/). Check `python --version` and `git --version`. If your computer only has `python3`, use it in place of `python` throughout this exercise.

A **commit** records a version on your computer. After your next edit, you can compare the two versions.

Open the [project history](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commits/main/) and find the author, date, and changes for one commit. Soon you'll have one of your own.

### 1. Create the program

Create a new folder. Save the following as `github_profile.py`:

```python
import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

url = "https://api.github.com/users/torvalds"
request = Request(url, headers={"User-Agent": "stage-0-practice"})

with urlopen(request, timeout=10) as response:
    profile = json.load(response)

result = f"{profile['login']} has {profile['followers']} followers"
print(result)
Path("result.txt").write_text(result + "\n", encoding="utf-8")
```

GitHub returns JSON. The program reads `login` (the account name) and `followers` (the follower count).

### 2. Run the program

In a terminal, enter that folder and run:

```bash
python github_profile.py
```

The screen and `result.txt` show the account and follower count. The count can change.

### 3. Save the result with Git

```bash
git init
git add github_profile.py result.txt
git commit -m "Add GitHub profile checker"
```

<a id="first-commit-author"></a>

<details markdown="1">
<summary>If Git says <code>Author identity unknown</code></summary>

Run the two commands in the Git repository where your commit failed. Replace the example name and email with your own. These settings apply only to this project.

Git stores this email address in the commit. Anyone can look it up after you push the commit to a public repository. To keep your personal email private, use your GitHub `noreply` address from Settings → Emails in the command below. [GitHub email settings](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address)

```bash
git config --local user.name "Lin"
git config --local user.email "lin@example.com"
```

Go back to the step that failed and run the same `git commit` command again.

</details>

After the commit succeeds, run `git log -1 --oneline`. You’ll see a short commit ID and the message you just wrote.

<a id="program-check"></a>

### Check your program

- [ ] The terminal shows a GitHub account and follower count.
- [ ] `result.txt` contains the same result.
- [ ] `git log --oneline` shows the commit you just made.
- [ ] The program and commit contain no password or API token.

Does the count on screen match `result.txt`? If it doesn't, check that you're in the folder where you ran the program.

<details markdown="1">
<summary>What do I need for the coding exercise?</summary>

**Time:** If all of this is new, allow 1–2 weeks, about 5–15 hours. If you already know some parts, practice only what is new.

**Environment:** Prepare a supported Python 3, Git, a text editor, and a terminal. A terminal is a window for typing text commands. On Windows, use PowerShell. On macOS or Linux, use the system terminal.

First check that the tools run:

```bash
python --version
git --version
```

When you're ready to contribute to an open source project, try copying it (clone), starting a branch, and uploading your work (push). If two people edit the same line, Git may ask you which changes to keep. That's a **merge conflict**.

</details>

<details markdown="1">
<summary>Extra practice: Python, Git, command line, and YAML/JSON</summary>

Do only the items you do not know yet:

1. **Python:** Replace `torvalds` in the main-practice URL with your own GitHub account or another public account. Check that the program still reads `login` and `followers`.
2. **Git** practice. Create a branch, change the output text and make another commit. Set your own remote repository as `origin`. For the first push of this branch, use `git push -u origin HEAD`.
3. **Command line:** Create `src`, `tests`, and `docs` folders. Run the coding exercise from different paths and find where `result.txt` was actually written.
4. **JSON:** Save the API response to a file. Find the `name`, `public_repos`, and `followers` fields.
5. **YAML** In a configuration file, put `username: Xiaomei`, `output_file: notes.txt` and `send_reminder: false` on separate lines. The first two values are strings (text). The third is a Boolean, either `true` or `false`. Use spaces for indentation and avoid tabs.

When an error appears, read the last line first. Then check the current folder, file name, and Python version. Change one thing at a time so you know which change helped.

</details>

<details markdown="1">
<summary>Optional: try GitHub API authentication safely</summary>

The coding exercise needs no token. A token is secret text that lets GitHub recognize you. Do this only if you want to understand a signed-in API.

1. Follow [GitHub's official guide](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) to create a fine-grained personal access token. “Fine-grained” means you can grant only the permissions you need.
2. Use the shortest useful expiration. Add no extra permissions. `GET /user` does not require a permission for a fine-grained token.
3. Put the token in the `GITHUB_TOKEN` environment variable. An environment variable is a temporary place where a computer holds data for a program. Never write the token in Python, Markdown, screenshots, terminal history, or a Git commit.
4. Call `https://api.github.com/user` twice. The first call has no token and should return `401`, meaning you are not signed in. The second call has the token and should return `200`, meaning GitHub accepted the request.
5. When finished, revoke the token in GitHub settings and clear the environment variable.

Bash can avoid showing the input on screen:

```bash
read -s GITHUB_TOKEN && export GITHUB_TOKEN
curl -sS -o /dev/null -w "No token: %{http_code}\n" \
  -H "Accept: application/vnd.github+json" \
  https://api.github.com/user
curl -sS -o /dev/null -w "With token: %{http_code}\n" \
  -H "Authorization: Bearer $GITHUB_TOKEN" \
  -H "Accept: application/vnd.github+json" \
  https://api.github.com/user
unset GITHUB_TOKEN
```

PowerShell 7.1 and later can do this:

```powershell
$env:GITHUB_TOKEN = Read-Host -MaskInput "Paste token"
$withoutToken = Invoke-WebRequest -Uri https://api.github.com/user `
  -Headers @{ Accept = "application/vnd.github+json" } `
  -SkipHttpErrorCheck
$withToken = Invoke-WebRequest -Uri https://api.github.com/user -Headers @{
  Authorization = "Bearer $env:GITHUB_TOKEN"
  Accept = "application/vnd.github+json"
} -SkipHttpErrorCheck
"No token: $($withoutToken.StatusCode)"
"With token: $($withToken.StatusCode)"
Remove-Item Env:GITHUB_TOKEN
```

A token is like a temporary key used by a program. Anyone who gets it may act as you. Fewer permissions and a shorter expiration are safer.

</details>

<details markdown="1">
<summary>Terms and the agent landscape</summary>

- **CLI (command-line interface):** Type text commands in a terminal to control a computer.
- **API (application programming interface):** An entry that lets two programs exchange data using fixed rules.
- **JSON/YAML:** Two text formats for structured data. JSON is common in APIs. YAML is common in configuration files.
- **Git:** A tool that records file versions. A commit is one version snapshot with a note.

For other unfamiliar words, check the [glossary](../resources/glossary.en.md). To see why an agent may appear in a terminal, a chat app, or a device, read the [Agent Landscape](../resources/agent-paradigms.en.md). Neither is required before the coding exercise.

</details>

<a id="share-changes"></a>

## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" alt=""> Optional: Edit a document with others

Found a typo in this guide? You can report it in a project **Issue**. Follow the steps below if you want to fix it yourself and ask the author to review the change.

<details markdown="1">
<summary>Terms for reading a project page and sharing changes</summary>

<div class="reader-core-terms" role="region" tabindex="0" aria-label="Terms for reading a project page and sharing changes">
<table align="center">
  <thead><tr><th scope="col">Group</th><th scope="col">Term</th><th scope="col">Plain explanation</th><th scope="col">Use or boundary in this chapter</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Explore a project</th><td><strong>README</strong></td><td>An introductory document that usually explains a project and how to start.</td><td>Read it first to find your starting point.</td></tr>
    <tr><td><strong>License</strong></td><td>A document explaining how others may use, change, or share a work.</td><td>Check its terms and whether it is open source.</td></tr>
    <tr><td><strong>Issue</strong></td><td>A project page for discussing a problem, suggestion, or task.</td><td>Observe first; you need not post.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Changes and collaboration</th><td><strong>Branch</strong></td><td>Your own branch lets you edit files without changing the shared branch, usually called <strong>main</strong>.</td><td>Try fixing a typo on your own branch first.</td></tr>
    <tr><td><strong>Commit</strong></td><td>Like a labeled project snapshot: it saves selected changes with an author, time, message, and identifier (hash).</td><td>Saving in an editor is not a commit; history can branch.</td></tr>
    <tr><td><strong>Push</strong></td><td>Upload your commits to the matching branch on GitHub.</td><td>Pushing to your own branch leaves main unchanged.</td></tr>
    <tr><td><strong>Pull Request (PR)</strong></td><td>Propose changes for others to review and discuss whether to accept.</td><td>Opening a PR does not mean it has been merged.</td></tr>
    <tr><td><strong>Merge</strong></td><td>Bring changes from one branch into another.</td><td>Merge your edits into main once the team has reviewed and approved them.</td></tr>
  </tbody>
</table>
</div>

**History** lists saved versions and shows where branches split. Open a commit to see its **Diff**, which shows the lines that changed. The author, date, message and ID help you find that change again. An author name alone cannot verify someone’s identity.

</details>

![Git and GitHub change flow: Branch and Commit save local changes, Push uploads them, PR requests review, and Merge combines them; each Commit leaves a traceable record.](../resources/diagrams/github-change-flow.en.png)

For more, see [GitHub's introduction](https://docs.github.com/en/get-started/using-github/hello-world), [licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository), and [Git version history](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History).

### Put your edited document on GitHub

Suppose you fixed a typo in a document. How do you ask others to check the change?

1. <strong>Branch</strong> — Create a branch so you can fix the typo without changing `main`.
2. <strong>Edit and save</strong>: change the document, save it, and check it.
3. <strong>git add / Staging Area</strong>: select changes for the next record.
4. <strong>Commit</strong>: save a version record on your computer.
5. <strong>Push</strong>: upload versions to a GitHub branch.
6. <strong>PR → Review → Merge</strong>: propose changes, check them, then merge into `main`.
7. <strong>Pull</strong>: bring GitHub updates back to your computer.

<details markdown="1">
<summary>Want to try it? See the commands</summary>

Use your own [practice repository](https://docs.github.com/en/get-started/using-github/hello-world). Follow the [setup guide](https://docs.github.com/en/get-started/git-basics/set-up-git) to install Git and connect to GitHub.

<strong>Clone</strong>: download the files and version history to your computer; follow the [official steps](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository).

<strong>origin</strong> names the GitHub repository in this example. In your terminal, enter the project folder and start on `main`.

```bash
git switch -c docs/my-first-update
```

After creating the branch, edit and save `README.md`, then run:

```bash
git status
git diff
git add README.md
git commit -m "docs: clarify the introduction"
```

If Git asks for your name or email, jump to [the author settings](#first-commit-author) and expand the instructions. Once the commit succeeds, push the branch to GitHub.

```bash
git push -u origin docs/my-first-update
```

On GitHub, open a PR from `docs/my-first-update` into `main`. <strong>Review</strong> means checking the changes. You can check your own practice project yourself; follow the approval rules for a shared project.

After the PR is merged, use `git status` to check for uncommitted changes. If there are none, run:

```bash
git switch main
git pull --ff-only
```

No write permission on someone else’s project? <strong>Fork</strong> it to create a copy under your account; see the [official guide](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project).

</details>

### Read a real change

Find the numbered red boxes in our project screenshots. On a phone, open the full-size image to zoom.

**1. Commit: one version record.** [Original commit](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commit/2956dc0b4960f6fecf5d3ab00f8b89bacc886e18)

![Commit: one version record](../resources/diagrams/github-commit-example.en.png)

- <strong>① Commit ID (SHA)</strong>: Find this recorded version.
- <strong>② Author / authored date</strong>: The author name and authored date.
- <strong>③ Commit message</strong>: What changed this time.
- <strong>④ Branch</strong>: This shows the main branch.
- <strong>⑤ Changed files</strong>: This record changes 10 files.
- <strong>⑥ Before/after differences (Diff)</strong>: Green + shows added text.

**2. PR: ask for changes to be checked.** [Original PR #343](https://github.com/WenyuChiou/awesome-agentic-ai-zh/pull/343)

![PR: ask for changes to be checked](../resources/diagrams/github-pr-example.en.png)

- <strong>① PR title and number</strong>: The number of this change proposal.
- <strong>② Source branch (from)</strong>: Changes come from this branch.
- <strong>③ Target branch (into)</strong>: Changes go into main.
- <strong>④ Discussion, commits, checks, files</strong> — Use the tabs to see what people discussed, which commits they made, whether checks passed, and which lines changed.
- <strong>⑤ Merged</strong> — The purple Merged badge tells you the changes are now in the target branch.

**3. Issue: report a problem.** [Original issue #314](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues/314)

![Issue: report a problem](../resources/diagrams/github-issue-example.en.png)

- <strong>① Issue title and number</strong>: Name the problem in one sentence.
- <strong>② Status (Closed)</strong>: Tracking ended; not always fixed.
- <strong>③ Problem description</strong>: What did you do? What happened?
- <strong>④ Affected files</strong>: Name the affected files.

<details markdown="1">
<summary>A few useful differences</summary>

- The <strong>Author</strong> wrote the change; the <strong>Committer</strong> recorded the version. They may be different.
- Commit time is not push time.
- Red boxes are teaching marks; a red minus in a diff means deletion.
- Checks shows automated results; Conversation shows discussion; Files changed shows differences.
- A PR number and a commit ID identify different things.

</details>

<a id="learning-resources"></a>

<a id="-curated-learning-resources"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" alt=""> Curated Learning Resources

All 18 resources are optional. Pick a topic you want to practice and try one resource in that group.

The `Recommendation` column tells you what to read first, regardless of GitHub popularity. We reserve ⭐⭐⭐⭐⭐ for material you need to complete an exercise. For the extra reading below, start with ⭐⭐⭐⭐ (strongly recommended) and use ⭐⭐⭐ (reference) when you have a question.

<table align="center">
  <thead><tr><th scope="col">Topic</th><th scope="col">Resource</th><th scope="col">Who it's for</th><th scope="col">Recommendation</th><th scope="col">Why recommended / Notes</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Python</th><td><a href="https://github.com/ehmatthes/pcc_3e">Python Crash Course</a></td><td>Want to follow a book from the beginning</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Code and exercises are free; the complete book must be purchased.</td></tr>
    <tr><td><a href="https://realpython.com/">Real Python</a></td><td>Know a little and want to look up one topic</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Articles are grouped by topic, so they are easy to find when needed.</td></tr>
    <tr><td><a href="https://www.youtube.com/c/Coreyms">Corey Schafer YouTube</a></td><td>Like English videos</td><td align="center" valign="middle">⭐⭐⭐</td><td>Uses videos to move from basic syntax to practical use.</td></tr>
    <tr><td><a href="https://www.boot.dev/">Boot.dev</a></td><td>Like learning by doing</td><td align="center" valign="middle">⭐⭐⭐</td><td>Some content is free; the complete backend path is paid.</td></tr>
    <tr><td><a href="https://docs.python.org/zh-tw/3/tutorial/">Python official Traditional Chinese tutorial</a></td><td>Finished the first exercise and want correct syntax</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Official reference material; it expects some programming knowledge.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Git</th><td><a href="https://git-scm.com/book/en/v2">Pro Git book</a></td><td>Want to understand Git fully</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Free, complete reference book.</td></tr>
    <tr><td><a href="https://www.atlassian.com/git/tutorials">Atlassian Git Tutorials</a></td><td>Want to understand branch, merge, and work order with pictures</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Common workflows explained with diagrams.</td></tr>
    <tr><td><a href="https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things">Pro Git — Undoing Things</a></td><td>Made a Git mistake and want to recover safely</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Explains which actions can lose data before showing how to recover.</td></tr>
    <tr><td><a href="https://github.com/k88hudson/git-flight-rules">git-flight-rules</a></td><td>Need more answers than the basics give</td><td align="center" valign="middle">⭐⭐⭐</td><td>Collects more Git problems and ways to handle them.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">CLI / Shell</th><td><a href="https://github.com/jlevy/the-art-of-command-line">The Art of Command Line</a></td><td>Want to learn the command line in order</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Goes from beginner commands to more advanced use.</td></tr>
    <tr><td><a href="https://learn.microsoft.com/en-us/training/modules/introduction-to-powershell/">Microsoft Learn — PowerShell</a></td><td>Use Windows and want to start from the first step</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Microsoft's official PowerShell beginner course.</td></tr>
    <tr><td><a href="https://github.com/tldr-pages/tldr">tldr pages</a></td><td>Only want to see how one command is used</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Short, copyable examples explain common commands.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">REST API</th><td><a href="https://developer.mozilla.org/en-US/docs/Web/HTTP">MDN — HTTP</a></td><td>Want to know how an API sends data</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Mozilla's maintained reference for HTTP.</td></tr>
    <tr><td><a href="https://learning.postman.com/">Postman Learning Center</a></td><td>Want to try an API with a graphical tool</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>See sent requests and received data without writing code first.</td></tr>
    <tr><td><a href="https://github.com/httpie/cli">HTTPie</a></td><td>Want to call an API from the command line</td><td align="center" valign="middle">⭐⭐⭐</td><td>Commands are often easier to read than raw curl commands.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">YAML / JSON</th><td><a href="https://yaml.org/">YAML official site</a></td><td>Need to check the correct YAML syntax</td><td align="center" valign="middle">⭐⭐⭐</td><td>Official entry point for syntax and the formal specification.</td></tr>
    <tr><td><a href="https://www.json.org/json-en.html">JSON introduction</a></td><td>Meeting JSON for the first time</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Short examples explain how JSON holds data.</td></tr>
    <tr><td><a href="https://github.com/jqlang/jq">jq</a></td><td>Want to organize JSON from the command line</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Filters and organizes data returned by an API.</td></tr>
  </tbody>
</table>

<small>Learning resources and GitHub verification guidance checked: 2026-08-27 UTC</small>

## What’s next?

An expense tracker follows a rule to add up costs. How would you find a time to meet from three people’s messages? Try it in [Stage 1](01-llm-basics.en.md).
