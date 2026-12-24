# Extension Path: For Developers

> [繁體中文](./for-developer.md) | [简体中文](./for-developer.zh-Hans.md) | **English**

[← Back to the main route](../README.en.md)

<!-- freshness: canonical=branches/for-developer.md; verified_on=2026-12-16; scope=coding-agents,tool-identity,permissions,sandboxing,project-status; max_age_days=90 -->

<a id="use-cases-developer-scenarios--how-ai-helps"></a>
## 📌 What this path helps you do

A teammate gets stuck following the installation steps in `README.md`, the file that explains the project. Ask your AI coding assistant to spot one confusing sentence. Can you make it clearer and keep every command intact?

<a id="choose-your-route"></a>
### Which track next?

Try the first exercise on this page. To learn more after that, pick a track for what you want to do.

<div class="reader-table-picker" align="center" markdown="1">

| What you want to do | Track | Start here |
|:---|:---|:---|
| Have an assistant change code, fix bugs or write tests | **Track B** | [B1 Change one line, then undo it](../tracks/cli/A1-cli-intro.en.md) |
| Have an assistant follow your team’s rules | **Track B** | [B3 Save rules](../tracks/cli/A2-cli-workflow.en.md), then [Shared by B and C](../stages/harness-and-loop.en.md) |
| Write your own agent for other people to use | **Track C** | [C1 Tools and the loop](../stages/03-tool-use-and-hello-agent.en.md) |
| Just get messages and documents right first | **Track A** | [A1 Hand over a task](./for-everyday-users.en.md#reminder-practice) |

</div>

New to AI assistants? Whichever track you pick, try the [shared foundation, Stages 0–3](../README.en.md#shared-foundation-stages-03) first. It takes about a week.

Already use a coding agent every day? Go straight to [adding a check](../stages/harness-and-loop.en.md#harness) and [the full flow in B5](../tracks/cli/A3-cli-production.en.md).

## 🎯 Learning goals

Read the page, do the exercise, then try answering four questions.

1. Which tool did you choose, and where do you use it?
2. How do you limit the files it can read, commands it can run and sites it can reach?
3. How do you compare changes, run tests, review the result yourself and undo a mistake?
4. How do you check code quality, the assistant’s actions and the logs from a live service separately?

<a id="coding-agents"></a>
## 🧩 Eight core terms

- **IDE/Surface (Integrated Development Environment / interface)**: You write and debug code in an IDE. A surface is where you interact with the assistant, such as a terminal, editor, or web page. Seeing it in an IDE does not mean it only works in an IDE.
- **Coding Agent/Harness**: The agent reads files, edits code with tools, and checks the result. The harness connects the model and tools and enforces rules such as read-only access. They may be in one product but are not the same thing.
- **Provider/Router**: The provider runs a model service. The router forwards requests to a suitable provider. You set file permissions separately.
- **Model/Runtime**: The model generates text or code. The runtime runs it on your computer or a server. Editing files requires tools too.
- A **Sandbox** can limit file access and network connections. Check what the environment enforces. A program may still have write access even if the prompt says “read only.”
- **Approval**: Even when tests pass, get permission before you push, merge, or deploy.
- **Diff/Rollback**: Read the diff to see what changed in each file. Before rolling back, check which changes you would undo.
- **Eval/Observability**: Evaluate results with the same set of test cases. To find where something went wrong, check traces, logs, costs, and errors.

### Do not mix up OpenCode, Pi, OpenRouter, and Ollama

<div align="center" markdown="1">

| Name | Core identity | Plain-language description |
|:---|:---|:---|
| OpenCode | Coding Agent/Harness | Reads, edits, and tests in a code project |
| Pi | Coding Agent/Harness | Adds extensions, skills, or RPC to a small core |
| OpenRouter | API Router | Sends model requests to Providers; does not edit your repo |
| Ollama | Local Model Runtime | Runs models and an API locally; is not itself a Coding Agent |

</div>

**OpenCode/Pi do the work, OpenRouter routes requests, and Ollama runs local models.**

<a id="code-review"></a>
<a id="first-exercise"></a>
## 🛠 First exercise: make one small, reversible change

**No practice project or assistant yet?** Install [Git](https://git-scm.com/install/). In a new folder, write a `README.md` with two or three setup sentences. Then run `git init`, `git add README.md` and `git commit -m "Start"`, in that order. If you see `Author identity unknown`, [set the author name first](../resources/first-python.en.md#first-commit-author). Pick an assistant from [the table below](#recommended-tools).

Use a practice Git repository that already tracks `README.md`. Run `git status --short` in the project folder. If it lists any files, switch to a clean practice copy. Then paste this into your assistant.

```text
Read only README.md.
Find a vague sentence.
Show it and your edit.
Keep the meaning and
every command intact.
How can I test it
and undo the change?

Wait for my explicit
approval to write.
Edit only the sentence
I approve.
Show the diff.
Do not stage or commit.
Do not push, merge,
or deploy.
```

Give the **read-only plan** a human review. If the revision works for you, reply “Yes, change only that sentence.” Run these checks yourself.

```powershell
git status --short
git diff -- README.md
git diff --check
```

The first line should list only `README.md`. Use the second to compare the wording and check every command. The third checks for formatting issues such as trailing spaces. If the project has a documentation test, run that too.

To **undo the change** (rollback), check that nobody else has edited that sentence. Put the original wording back in your editor, save and rerun the first command. Expect no output. Never clear the whole worktree.

<a id="recommended-tools"></a><a id="tier-progression"></a>
## 📚 Choose an entry point

<div class="reader-route-table" role="region" tabindex="0" aria-label="Developer entry points">
<table align="center">
<thead>
<tr>
<th scope="col" align="left">What you want</th>
<th scope="col" align="left">Start with</th>
<th scope="col" align="left">Why</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">Learn permission and sandbox workflows</td>
<td align="left"><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> Claude Code</a></td>
<td align="left">Its docs separate permissions, isolation, and Surfaces</td>
</tr>
<tr>
<td align="left">Work through app, CLI, IDE, or cloud</td>
<td align="left"><a href="https://github.com/openai/codex"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt='' width="24" height="24" align="absmiddle" /> OpenAI Codex</a></td>
<td align="left">One Coding Agent works across multiple entry points</td>
</tr>
<tr>
<td align="left">Give a GitHub issue to Copilot in the cloud</td>
<td align="left"><a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github"><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt='' width="24" height="24" align="absmiddle" /> GitHub Copilot in the cloud</a></td>
<td align="left">Learn how cloud runs differ from runs in your editor</td>
</tr>
<tr>
<td align="left">Use a personal Google account and see a plan first</td>
<td align="left"><a href="https://antigravity.google/docs/getting-started/"><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt='' width="24" height="24" align="absmiddle" /> Google Antigravity</a></td>
<td align="left">Plan mode reads files and lists steps; it edits after you agree</td>
</tr>
<tr>
<td align="left">Use an open-source, Provider-flexible tool</td>
<td align="left"><a href="https://github.com/anomalyco/opencode"><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt='' width="24" height="24" align="absmiddle" /> OpenCode</a></td>
<td align="left">Keep Agent, Provider, and Router distinct</td>
</tr>
<tr>
<td align="left">Start in an IDE with step-by-step Approval</td>
<td align="left"><a href="https://github.com/cline/cline"><img class="aaz-brand-icon" src="../resources/ui/brands/cline.svg" alt='' width="24" height="24" align="absmiddle" /> Cline</a></td>
<td align="left">Practice approving tools, files, and browser actions</td>
</tr>
</tbody>
</table>
</div>

Do not ask only “which is strongest?” Ask what files and commands it can access, whether it can connect to the network, who approves high-risk actions, and how failure is reversed.

## 📖 Required reading

Read these six guides in order. Look for the answer to one question in each.

1. [Claude Code permissions](https://code.claude.com/docs/en/permissions): what do `allow`, `ask`, and `deny` mean?
2. [OpenAI Codex agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security): how do Sandbox, Approval, and network controls work together?
3. [GitHub Copilot in the cloud](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github): what changes when work runs in the cloud, not in your editor?
4. [Pi — Permissions & Containerization](https://github.com/earendil-works/pi#permissions--containerization): who is responsible without a built-in permission Sandbox?
5. [OpenRouter provider selection](https://openrouter.ai/docs/guides/routing/provider-selection): how does a Router select a Provider?
6. [Ollama docs](https://docs.ollama.com/): what does a Local Model Runtime provide, and what does it not provide?

<a id="curated-projects"></a><a id="community-note"></a>
## ⭐ Curated tools and projects
<small>Tool identity, Surface, license, and repository status were checked against official documentation and the GitHub API on 2026-12-16 UTC. Google Antigravity was checked on 2026-12-22. Ratings are editorial ratings for this map, not GitHub stars or performance rankings.</small>

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Resources by category, use and limits">
<table align="center">
<thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Limits</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle" width="80">Official / commercial Coding Agents</th><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://code.claude.com/docs/en/overview">Claude Code</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>Core identity:</strong> coding agent</div><div data-field="surface"><strong>Main Surface:</strong>  CLI/IDE/desktop/cloud</div><div data-field="use">Permissions, sandbox, project rules, and workflow</div></td><td><div data-field="status">Commercial; keep permission prompts and start with a small repo</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/openai/codex">codex</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>Core identity:</strong> coding agent</div><div data-field="surface"><strong>Main Surface:</strong>  app/CLI/IDE/cloud</div><div data-field="use">Compare local and remote operation</div></td><td><div data-field="status">Active; repository code is Apache-2.0, while app/cloud follow their service terms; do not disable required Approval or expand workspace permissions</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github">GitHub Copilot</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>Core identity:</strong> coding agent/code assistant</div><div data-field="surface"><strong>Main Surface:</strong>  GitHub/IDE/CLI/app</div><div data-field="use">Move from IDE collaboration to issues, branches, and PRs</div></td><td><div data-field="status">Commercial; permissions differ between the cloud and your editor; output needs human review</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://docs.grok.com/build">Grok Build (formerly Cursor)</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>Core identity:</strong> coding agent + AI editor</div><div data-field="surface"><strong>Main Surface:</strong>  IDE/CLI/cloud/SDK</div><div data-field="use">Compare editor, background agent, and other Surfaces</div></td><td><div data-field="status">Commercial; check permissions and data boundaries per Surface</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://antigravity.google/docs/getting-started/">Google Antigravity</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>Core identity:</strong> coding agent</div><div data-field="surface"><strong>Main Surface:</strong> app/IDE/CLI/cloud</div><div data-field="use">See a plan before edits; split work across agents</div></td><td><div data-field="status">Commercial; the CLI and cloud agents may edit files without asking by default, so check permissions first</div></td></tr>
</tbody><tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle" width="80">Open-source Coding Agents/Harnesses</th><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/anomalyco/opencode">opencode</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>Core identity:</strong> coding agent/harness</div><div data-field="surface"><strong>Main Surface:</strong>  terminal/desktop</div><div data-field="use">Switch Provider or compatible endpoint</div></td><td><div data-field="status">Active; MIT; <code>AGENTS.md</code> has priority, with <code>CLAUDE.md</code> used only when absent</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/pi.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/earendil-works/pi">pi</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>Core identity:</strong> coding agent/harness</div><div data-field="surface"><strong>Main Surface:</strong>  terminal/SDK/RPC</div><div data-field="use">Add extensions, skills, and custom workflows to a small core</div></td><td><div data-field="status">Active; MIT; no built-in Sandbox, so isolate it yourself</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/Aider-AI/aider">aider</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>Core identity:</strong> coding agent/pair programmer</div><div data-field="surface"><strong>Main Surface:</strong>  CLI</div><div data-field="use">Manage small changes with Git diff, commit, and undo</div></td><td><div data-field="status">Usable, with slower updates. Apache-2.0. Keep Git hooks and review automated commits.</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/goose.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/aaif-goose/goose">goose</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>Core identity:</strong> coding/general agent</div><div data-field="surface"><strong>Main Surface:</strong>  CLI/desktop/API</div><div data-field="use">Connect Providers, MCP, and extensions</div></td><td><div data-field="status">Active; Apache-2.0; start with low-privilege extensions</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/cline.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/cline/cline">cline</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>Core identity:</strong> coding agent</div><div data-field="surface"><strong>Main Surface:</strong>  IDE/CLI/SDK</div><div data-field="use">Approve tools, files, and browser actions step by step</div></td><td><div data-field="status">Active; Apache-2.0; an IDE Surface is not a safety guarantee</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/openhands.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/OpenHands/OpenHands">OpenHands</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>Core identity:</strong> software-development agent platform</div><div data-field="surface"><strong>Main Surface:</strong>  web/CLI/SDK/cloud</div><div data-field="use">Handle a fuller issue in an isolated environment</div></td><td><div data-field="status">Active; MIT; larger tasks need checkpoints and human review</div></td></tr>
</tbody><tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Workflow support</th><td><div data-field="entry"><strong><a href="https://github.com/obra/superpowers">superpowers</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>Core identity:</strong> workflow collection</div><div data-field="surface"><strong>Main Surface:</strong>  agent plugin/skills</div><div data-field="use">Planning, TDD, debugging, and review workflows</div></td><td><div data-field="status">Active; MIT; adapt templates to your repo gate</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/yamadashy/repomix">repomix</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>Core identity:</strong> repo context packer</div><div data-field="surface"><strong>Main Surface:</strong>  CLI/MCP</div><div data-field="use">Prepare one-time codebase context</div></td><td><div data-field="status">Active; MIT; exclude secrets and unnecessary files before output</div></td></tr>
</tbody><tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" width="80">Maintenance / history</th><td><div data-field="entry"><strong><a href="https://github.com/continuedev/continue">continue</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>Core identity:</strong> coding agent</div><div data-field="surface"><strong>Main Surface:</strong>  CLI/VS Code/JetBrains</div><div data-field="use">Study the history of open-source editor-agent integration</div></td><td><div data-field="status">Read-only; Apache-2.0; official 2.0.0 is the last version and it is no longer actively maintained</div></td></tr>
</tbody></table>
</div>

<a id="workflows-to-master-by-frequency"></a><a id="3-concrete-workflow-recipes"></a>
## 🧪 More uses in development

<details markdown="1"><summary>From daily changes to team workflows</summary>

<a id="daily-development"></a>**Daily development**

`plan → human Approval → small change → diff → test → review → commit`. You can stop at every step, so it is easy to find where something went wrong.

<a id="pr-review"></a>**PR review**

Treat agent advice as candidate findings; require files, behavior, reproduction, and a suggested Test. A guess without evidence is no reason to block the PR.

<a id="ci"></a>**CI**

Use read-only tokens, minimum repository permissions, and fixed inputs. Do not turn Issue, PR, or web text directly into executable commands. Keep releases, merges, and secrets behind extra Approval.

<a id="batch-refactoring"></a>**Batch refactoring**

Build baseline tests, then work by module. Each batch gets a checkpoint, Diff, and Rollback; don’t hand over the whole repo at once just because the tool can change many files.
</details>

## 🙋 Time, costs, and help

<details markdown="1"><summary>⏱ Time, environment, cost, and secret boundaries</summary>

The first exercise takes about 20–40 minutes. Use a disposable repo or a new branch, and check `git status` first. Don’t let an agent overwrite files that a colleague or another tool is editing.

- Keep API keys in environment variables or a secret store your tool supports, not in prompts, README files or commits.
- Turn off network, external-directory and shell access you don’t need.
- Cost varies with the model, provider, input size and retries. Don’t save a guess at a fixed price per run.
- A sandbox can limit which files a program can read or change. Check which services it can reach, whose account and credentials it can use, and which actions need human approval.
</details>

<a id="common-pitfalls-anti-patterns"></a>
<details markdown="1">
<summary>🧯 Common mistakes, alternatives, and rollback</summary>

<div align="center" markdown="1">

| Problem | Use this instead |
|:---|:---|
| An IDE screen makes you think the tool only works in an IDE | Separate core identity from every Surface |
| Treating OpenRouter, Ollama, and OpenCode as one category | Choose Router, Runtime, and Coding Agent separately |
| Accepting a green Test immediately | Read the Diff, confirm coverage, then approve |
| Judging safety by line count | Check scope, testability, reversibility, and readable Diff |
| Skipping hooks because Aider auto-commits | Enable required verification/hooks and follow the review gate |
| Multiple tools edit one file simultaneously | Clarify ownership, use separate worktrees, and integrate manually |

</div>

Before undoing changes, check `git status` and review the Diff. Undo only your own confirmed changes, and leave everyone else's work untouched.

</details>

<a id="other-branches-also-apply"></a>
## ✅ Completion check and next stop
- [ ] I can explain Coding Agent/Harness, Router, and Local Model Runtime.
- [ ] The assistant proposed a change and waited for my approval before editing that sentence.
- [ ] I checked the diff and ran the formatting check.
- [ ] I can undo just that edit. The assistant did not push, merge or deploy.

**Next stop: pick one.**

- You explain the same rules every time. Go to [B3](../tracks/cli/A2-cli-workflow.en.md) to save them and make a Skill.
- You want to connect a database or documents. Go to [B4](../stages/05-claude-code-ecosystem.en.md) and practice with a read-only connection first.
- You worry it could break something and nobody would notice. Go to [Shared by B and C](../stages/harness-and-loop.en.md#harness) and add a check before each commit. Then [ask a second assistant to find mistakes](../stages/review-and-trim.en.md#review).
- You want other people to use the agent you built. Go to [C4](../stages/07-multi-agent-production.en.md) for evaluation, logs and recovery.
- You’re still choosing a tool. See the [CLI agents guide](../resources/cli-agents-guide.en.md).
