# Getting started with GitHub

> [繁體中文](./github-guide.md) | [简体中文](./github-guide.zh-Hans.md) | **English**

Learn to read a project page first. Then edit a document with others.

<a id="find-a-project"></a>
<a id="-find-an-open-source-tool"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> Optional: Is this tool right for me?

People share code and lessons on **GitHub**. You can browse public projects without an account.

Find a no-code path in the [**README**](../README.en.md). Before sharing an edit, check the [**License**](../README.en.md#license).

Just using a tool? [Return to Stage 0](../stages/00-foundations.en.md).

<a id="share-changes"></a>

## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> Optional: Edit a document with others

Found a typo? Here’s where to report it and how to suggest a fix.

<div class="reader-core-terms" role="region" tabindex="0" aria-label="GitHub terms">
<table align="center">
  <thead><tr><th scope="col">First question</th><th scope="col">Core term</th><th scope="col">Plain meaning</th><th scope="col">In this example</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Explore</th><td><strong>README</strong></td><td>What a project does and how to start.</td><td>Find a no-code path.</td></tr>
    <tr><td><strong>License</strong></td><td>Terms for use, changes and sharing.</td><td>Public code isn’t always open source.</td></tr>
    <tr><td><strong>Issue</strong></td><td>A place to report or discuss a problem.</td><td>Check for an existing report.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Edit together</th><td><strong>Branch</strong></td><td>A separate line of work.</td><td>Fix a typo off the main branch.</td></tr>
    <tr><td><strong>Commit</strong></td><td>A saved change with an author, date, message and ID.</td><td>Saving a file alone won’t do this.</td></tr>
    <tr><td><strong>Push</strong></td><td>Upload commits to a remote branch.</td><td>Your changes stay on that branch.</td></tr>
    <tr><td><strong>Pull Request (PR)</strong></td><td>A proposal to include your edits.</td><td>Others can discuss it first.</td></tr>
    <tr><td><strong>Merge</strong></td><td>Bring changes from one branch into another.</td><td>For example, into main.</td></tr>
  </tbody>
</table>
</div>

Choose a commit in **History**. Its **Diff** shows which lines changed. Anyone can set an author name in Git, so the name alone can’t prove identity.

![On your computer, create a branch and commit the change, then push it to GitHub. Open a pull request, merge it after a review, and pull the new main back to your computer.](diagrams/github-change-flow.en.png)

For more, see [GitHub's introduction](https://docs.github.com/en/get-started/using-github/hello-world), [licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository), and [Git version history](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History).

### Put your edited document on GitHub

The picture shows five key steps. Here they are split into seven.

1. <strong>Branch</strong>: create a branch so you can fix the typo without changing `main`.
2. <strong>Edit and save</strong>: change the document, save it, and check it.
3. <strong>git add / Staging Area</strong>: select changes for the next record.
4. <strong>Commit</strong>: save a version record on your computer.
5. <strong>Push</strong>: upload versions to a GitHub branch.
6. <strong>PR → Review → Merge</strong>: propose changes, check them, then merge into `main`.
7. <strong>Pull</strong>: bring GitHub updates back to your computer.

<details markdown="1">
<summary>Want to try it? See the commands</summary>

Use your own [practice repository](https://docs.github.com/en/get-started/using-github/hello-world). Follow [GitHub’s own guide](https://docs.github.com/en/get-started/git-basics/set-up-git) to install Git and connect to GitHub.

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

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> Curated learning resources

Stars show reading priority. ⭐⭐⭐⭐⭐ essential, ⭐⭐⭐⭐ recommended, ⭐⭐⭐ reference.

<table align="center">
  <thead><tr><th scope="col">Topic</th><th scope="col">Resource</th><th scope="col">Who it's for</th><th scope="col">Rating</th><th scope="col">Why recommended / Notes</th></tr></thead>
<tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Git</th><td><a href="https://git-scm.com/book/en/v2">Pro Git book</a></td><td>Want to understand Git fully</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Free, complete reference book.</td></tr>
    <tr><td><a href="https://www.atlassian.com/git/tutorials">Atlassian Git Tutorials</a></td><td>Want to understand branch, merge, and work order with pictures</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Common workflows explained with diagrams.</td></tr>
    <tr><td><a href="https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things">Pro Git — Undoing Things</a></td><td>Made a Git mistake and want to recover safely</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Explains which actions can lose data before showing how to recover.</td></tr>
    <tr><td><a href="https://github.com/k88hudson/git-flight-rules">git-flight-rules</a></td><td>Need more answers than the basics give</td><td align="center" valign="middle">⭐⭐⭐</td><td>Collects more Git problems and ways to handle them.</td></tr>
  </tbody>
</table>

<small>Learning resources checked: 2026-08-27 UTC</small>

<a id="whats-next"></a>
## 🚀 What’s next?

Want to look up data yourself? [Use Python to check a GitHub follower count](first-python.en.md#first-local-exercise). You can also [return to Stage 0](../stages/00-foundations.en.md) or see how an assistant uses a weather tool in [C1](../stages/03-tool-use-and-hello-agent.en.md).
