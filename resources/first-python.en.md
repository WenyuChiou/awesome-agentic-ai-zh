# Use Python to look up a public GitHub account

> [繁體中文](./first-python.md) | [简体中文](./first-python.zh-Hans.md) | **English**

<a id="developer-tools"></a>

<a id="optional-run-a-program-on-your-computer"></a><a id="-optional-run-a-program-on-your-computer"></a>
## <img class="course-symbol" src="../resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> Before you code: Run a program on your computer

Follower counts on **GitHub** change over time. Use **Python** to look up a count, save it to a file, and compare the number on screen with the one in the file.

The lookup needs an internet connection. You can complete the exercise without an account, payment, or upload. If you just want to use an existing assistant, [return to Stage 0](../stages/00-foundations.en.md).

<a id="development-and-collaboration-terms"></a>

### What will the example use?

Know these tools? [Run the example](#first-local-exercise). Look up terms as you go.

<div class="reader-core-terms" role="region" tabindex="0" aria-label="Foundations core terms">
<table align="center">
  <thead><tr><th scope="col">Group</th><th scope="col">Term</th><th scope="col">Plain explanation</th><th scope="col">How this page uses it</th></tr></thead>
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

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""> Hands-on practice: build a small GitHub data tool

Look up the follower count for the public account `torvalds`, save it in `result.txt`, then record a version with Git. You can make this request without an API token.

Open a terminal first. Search for “PowerShell” in the Windows Start menu, or “Terminal” in macOS Spotlight. Type `python --version` and `git --version` to check your tools. If you only have `python3`, use it in place of `python`.

Need Python? Follow [Step 2 of the setup guide](setup-guide.en.md#install-python) to install it with `uv`, then return here. You can also install it from the [Python website](https://www.python.org/downloads/). Step 3 uses [Git](https://git-scm.com/install/).

A **commit** records a version on your computer. After your next edit, you can compare the two versions.

### 1. Create the program

Create a new folder. Paste the following into a text editor such as VS Code and save it in that folder. Name it `github_profile.py`, without `.txt`.

```python
import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

url = "https://api.github.com/users/torvalds"
request = Request(url, headers={"User-Agent": "first-python-practice"})

with urlopen(request, timeout=10) as response:
    profile = json.load(response)

result = f"{profile['login']} has {profile['followers']} followers"
print(result)
Path("result.txt").write_text(result + "\n", encoding="utf-8")
```

GitHub returns JSON. The program reads `login` (the account name) and `followers` (the follower count).

### 2. Run the program

In the terminal, type `cd` and a space, drag the folder into the window, and press Enter. Then run:

```bash
python github_profile.py
```

If you installed Python with `uv` in the setup guide, run `uv run --python 3.12 python github_profile.py` instead.

The screen and `result.txt` show the account and follower count. The count can change.

<details markdown="1">
<summary>Seeing <code>HTTP Error 403</code>?</summary>

GitHub blocks requests for a while when one network sends too many in a short time. Try again in an hour, or use a different network. Wait until `result.txt` is in the folder before you start step 3.

</details>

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

The first exercise uses public data. You don’t need to sign in or use a token. Try this optional exercise to see how GitHub identifies your account. A token is a secret string that proves your identity.

Choose one set of commands below. For Bash, use the first set. If you use PowerShell on Windows, enter `$PSVersionTable.PSVersion` and read the `Major` and `Minor` columns. The second set requires PowerShell 7.1 or later. You can skip this exercise if your version is older.

1. Follow [GitHub's official guide](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) to create a fine-grained personal access token. “Fine-grained” means you can grant only the permissions you need.
2. Use the shortest useful expiration. Add no extra permissions. `GET /user` does not require a permission for a fine-grained token.
3. Put the token in the `GITHUB_TOKEN` environment variable. An environment variable is a temporary place where a computer holds data for a program. Never write the token in Python, Markdown, screenshots, terminal history, or a Git commit.
4. Call `https://api.github.com/user` twice. The first call has no token and should return `401`, meaning you are not signed in. The second call has the token and should return `200`, meaning GitHub accepted the request.
5. When finished, revoke the token in GitHub settings and clear the environment variable.

In **Bash**, these commands hide the token as you type it.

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

Check that you have **PowerShell 7.1 or later** before using these commands.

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

For other unfamiliar words, check the [glossary](glossary.en.md). To see why an agent may appear in a terminal, a chat app, or a device, read [How to classify Agent tools](agent-paradigms.en.md). Neither is required before the coding exercise.

</details>

<a id="learning-resources"></a>

<a id="-curated-learning-resources"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> Curated learning resources

All 14 resources are optional. Pick a topic you want to practice and try one resource in that group.

The `Rating` column tells you what to read first, regardless of GitHub popularity. We reserve ⭐⭐⭐⭐⭐ for material you need to complete an exercise. For the extra reading below, start with ⭐⭐⭐⭐ (strongly recommended) and use ⭐⭐⭐ (reference) when you have a question.

<table align="center">
  <thead><tr><th scope="col">Topic</th><th scope="col">Resource</th><th scope="col">Who it's for</th><th scope="col">Rating</th><th scope="col">Why recommended / Notes</th></tr></thead>
<tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Python</th><td><a href="https://github.com/ehmatthes/pcc_3e">Python Crash Course</a></td><td>Want to follow a book from the beginning</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Code and exercises are free; the complete book must be purchased.</td></tr>
    <tr><td><a href="https://realpython.com/">Real Python</a></td><td>Know a little and want to look up one topic</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Articles are grouped by topic, so they are easy to find when needed.</td></tr>
    <tr><td><a href="https://www.youtube.com/c/Coreyms">Corey Schafer YouTube</a></td><td>Like English videos</td><td align="center" valign="middle">⭐⭐⭐</td><td>Uses videos to move from basic syntax to practical use.</td></tr>
    <tr><td><a href="https://www.boot.dev/">Boot.dev</a></td><td>Like learning by doing</td><td align="center" valign="middle">⭐⭐⭐</td><td>Some content is free; the complete backend path is paid.</td></tr>
    <tr><td><a href="https://docs.python.org/3/tutorial/">Python official tutorial</a></td><td>Finished the first exercise and want correct syntax</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Official reference material; it expects some programming knowledge.</td></tr>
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

<a id="whats-next"></a>
## 🚀 What’s next?

Want to edit a document with others? Learn [how to share a change on GitHub](github-guide.en.md#share-changes). Came from Stage 1? Go back to [Exercise 1](../stages/01-llm-basics.en.md#exercise-1-ask-a-model-from-code). When you’re ready to build an assistant, try writing a weather tool in [C1](../stages/03-tool-use-and-hello-agent.en.md).
