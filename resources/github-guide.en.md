# Read a GitHub project page and edit a document with others

> [繁體中文](./github-guide.md) | **English** | [简体中文](./github-guide.zh-Hans.md)

<a id="find-a-project"></a>
<a id="-find-an-open-source-tool"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" alt=""> Optional: Is this tool right for me?

Did you follow a link to a tool and find a long list of files? You may be on **GitHub**, where people share code, lessons, and tools. You can read a public project in a browser without installing software or creating an account.

Open [the home page for this guide](../README.en.md) and look for these two items. If you just want to try an existing assistant, start with the first.

1. The **README** usually explains what the project does and how to get started. Can you find a learning path that requires no coding?
2. The **License** tells you how you may use, change and share the work. Public code isn’t always open source. [Find this project’s license](../README.en.md#license).

Found a path that suits you? [Return to Stage 0](../stages/00-foundations.en.md). To see how to send a change to the author, continue with the example below.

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

![Git and GitHub change flow: Branch and Commit save local changes, Push uploads them, PR requests review, and Merge combines them; each Commit leaves a traceable record.](diagrams/github-change-flow.en.png)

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

If Git asks for your name or email, jump to [the author settings](first-python.en.md#first-commit-author) and expand the instructions. Once the commit succeeds, push the branch to GitHub.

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

![Commit: one version record](diagrams/github-commit-example.en.png)

- <strong>① Commit ID (SHA)</strong>: Find this recorded version.
- <strong>② Author / authored date</strong>: The author name and authored date.
- <strong>③ Commit message</strong>: What changed this time.
- <strong>④ Branch</strong>: This shows the main branch.
- <strong>⑤ Changed files</strong>: This record changes 10 files.
- <strong>⑥ Before/after differences (Diff)</strong>: Green + shows added text.

**2. PR: ask for changes to be checked.** [Original PR #343](https://github.com/WenyuChiou/awesome-agentic-ai-zh/pull/343)

![PR: ask for changes to be checked](diagrams/github-pr-example.en.png)

- <strong>① PR title and number</strong>: The number of this change proposal.
- <strong>② Source branch (from)</strong>: Changes come from this branch.
- <strong>③ Target branch (into)</strong>: Changes go into main.
- <strong>④ Discussion, commits, checks, files</strong> — Use the tabs to see what people discussed, which commits they made, whether checks passed, and which lines changed.
- <strong>⑤ Merged</strong> — The purple Merged badge tells you the changes are now in the target branch.

**3. Issue: report a problem.** [Original issue #314](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues/314)

![Issue: report a problem](diagrams/github-issue-example.en.png)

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

Want to learn Git? Pick one of these 4 optional resources to answer your question.

The `Recommendation` column tells you what to read first, regardless of GitHub popularity. We reserve ⭐⭐⭐⭐⭐ for material you need to complete an exercise. For the extra reading below, start with ⭐⭐⭐⭐ (strongly recommended) and use ⭐⭐⭐ (reference) when you have a question.

<table align="center">
  <thead><tr><th scope="col">Topic</th><th scope="col">Resource</th><th scope="col">Who it's for</th><th scope="col">Recommendation</th><th scope="col">Why recommended / Notes</th></tr></thead>
<tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Git</th><td><a href="https://git-scm.com/book/en/v2">Pro Git book</a></td><td>Want to understand Git fully</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Free, complete reference book.</td></tr>
    <tr><td><a href="https://www.atlassian.com/git/tutorials">Atlassian Git Tutorials</a></td><td>Want to understand branch, merge, and work order with pictures</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Common workflows explained with diagrams.</td></tr>
    <tr><td><a href="https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things">Pro Git — Undoing Things</a></td><td>Made a Git mistake and want to recover safely</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Explains which actions can lose data before showing how to recover.</td></tr>
    <tr><td><a href="https://github.com/k88hudson/git-flight-rules">git-flight-rules</a></td><td>Need more answers than the basics give</td><td align="center" valign="middle">⭐⭐⭐</td><td>Collects more Git problems and ways to handle them.</td></tr>
  </tbody>
</table>

<small>Learning resources checked: 2026-08-27 UTC</small>

## What’s next?

Want to look up data yourself? [Use Python to check a GitHub follower count](first-python.en.md#first-local-exercise). You can also [return to Stage 0](../stages/00-foundations.en.md) or see how an assistant uses a weather tool in [Stage 3](../stages/03-tool-use-and-hello-agent.en.md).
