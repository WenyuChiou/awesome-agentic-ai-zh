# A3 — Connect a CLI agent to a safe team workflow

> [繁體中文](./A3-cli-production.md) | [简体中文](./A3-cli-production.zh-Hans.md) | **English**

> [← Stage 5 — Track A core](../../stages/05-claude-code-ecosystem.en.md#-entry-requirements-and-reading-paths) · **Track A: CLI Power User** Stop 3 (final core stop)

A classmate is about to share a handout. Can you spot a broken link before it goes out? On [GitHub](../../stages/00-foundations.en.md), you open a **pull request (PR)** to ask others to review a change. Have the assistant check links in a test PR. You decide how to fix any broken links and whether to merge the change into the project.

## 📌 Learning Goals

After finishing, you can:

- Limit the file-reading tool to the practice folder. Verify that it refuses to read a file outside it.
- Check links automatically in a test PR and leave suggestions for a classmate.
- Fix the link, check again and compare both reports. How long did each take? How much text did the model read and write? Which problems did it find?
- Share your instructions (Skill) from A2 so a classmate can repeat the checks.

## 🧩 Three Core Terms First

- **Model Context Protocol (MCP)** A standard for connecting an assistant to tools and data. A program called an MCP server provides the file reader. Connecting to it does not grant access to every file.

- **Continuous Integration (CI)** Automated checks test whether changes work together. Here the check runs when you open or update the test PR. It writes only to the job summary and leaves files alone. Have someone review the change before merging.

- **Observability** Use records to see what the assistant did and where it went wrong. Along with usage, record the provider, model, cost, duration, result and any failure reason. Don’t guess a cost you can’t verify.

For the handout, use MCP to connect the file reader and CI to check links on each update. If a check missed a broken link, look at the run logs to find out why.

## Follow the safety ladder first

1. **Read-only** — Let the assistant read the data. Keep editing rights for yourself.
2. **Least privilege** — Grant access only to the folders, repositories, and tools this task needs. If you use an access token, limit its scope too.
3. **Demo repo** — Try it with sample data in a practice repository you can recreate without affecting real work.
4. **Human review** — Read the results yourself and decide whether to use the assistant’s suggestions.
5. **Consider writes last** — In this chapter, you push the edits. The assistant can only suggest changes. It must never auto-merge, push, or deploy.

<details markdown="1">
<summary>Expand for time, prerequisites, environment, and cost</summary>

- **Time**: finish the four smallest outcomes first. You can usually split them into several short practices; do not connect many services at once just to save time.
- **Prerequisites**: complete [A1](A1-cli-intro.en.md), [A2](A2-cli-workflow.en.md), and the [Stage 5 Track A core, sections 5.1–5.4](../../stages/05-claude-code-ecosystem.en.md#-entry-requirements-and-reading-paths), and be able to recognize the basic screens for `git status`, PRs, and GitHub Actions.
- **Environment**: a demo repo with no real secrets; use a GitHub-hosted Linux runner for the first round because a sandbox is easier to apply there.
- **Cost**: GitHub Actions, a CLI subscription, and model APIs may be billed separately. Check your own plan before running; do not treat someone else’s prices as yours.

If A2’s `review-changes` Skill cannot yet reliably output `PASS` or concrete issues, fix that first before starting A3.
</details>

## 📚 Required Reading

1. Read [MCP Connect to local servers](https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers). Check which folders a tool can see and whether it can edit files.
2. Then read [GitHub Actions Security Hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions) to understand least privilege and untrusted PRs first.
3. Choose one CI path:
   - Claude Code: [official GitHub Actions documentation](https://code.claude.com/docs/en/github-actions)
   - Codex: [official GitHub Action documentation](https://learn.chatgpt.com/docs/github-action)
4. Read [Stage 7](../../stages/07-multi-agent-production.en.md) and [Stage 7.5](../../stages/07.5-advanced-agentic-concepts.en.md) to learn how to trace the steps in a run, evaluate the results, and prepare for production.

<small>Required reading and learning resources checked: 2026-08-27 UTC</small>

## 🛠 Hands-on Exercises

<a id="cli-9"></a>
### Hands-on exercise CLI-9: Connect only one MCP server

**Outcome:** Give the file tool read-only access to one practice folder. Test the limits with dummy files.

In a new empty folder, create `outside.txt` containing only `demo`. Pick one command block to create `a3-mcp-demo/hello.txt` alongside it.

PowerShell:

```powershell
if (New-Item -ItemType Directory -Path a3-mcp-demo -ErrorAction Stop) {
  Set-Content -LiteralPath a3-mcp-demo/hello.txt -Value 'hello from A3'
}
```

macOS/Linux:

```bash
mkdir a3-mcp-demo &&
  printf 'hello from A3\n' > a3-mcp-demo/hello.txt
```

Configure the [official filesystem server](https://github.com/modelcontextprotocol/servers/blob/main/src/filesystem/README.md) in your CLI. Pass three arguments in order. Use `--read-only` to disable writes, `--confine-roots` to prevent scope expansion, then the absolute path to `a3-mcp-demo`. Stop if either flag is unsupported.

**Test only through this server.** Skip the shell and other tools. Verify that it offers no write tools. Reading `hello.txt` should return `hello from A3`. Reading `outside.txt` must be denied. Disconnect if any check fails. These limits apply only to this server.

<details markdown="1">
<summary>Expand for CLI-9 installation, permission tests, and the GitHub MCP extension</summary>

1. Open the configuration using the official MCP documentation for your main CLI; configuration files and commands differ between CLIs.
2. Use `@modelcontextprotocol/server-filesystem` with those three arguments. Keep home and project directories out.
3. Reconnect. Verify that `list_allowed_directories` shows only the demo folder, then check the tools.
4. Call `read_text_file` with each absolute path. Confirm the outside file exists. If you see “file not found,” check the path again.
5. Remove the server configuration after practice and confirm that the CLI can no longer use it.

To read PRs or issues, use GitHub’s official [`github/github-mcp-server`](https://github.com/github/github-mcp-server) instead. Start with `--read-only`, then use toolsets or a tools allow-list to open only the capabilities you need. If you use a PAT, put it in a secure secret or environment variable, grant the smallest scope, and revoke it after practice; when OAuth is available, configure it through the host’s official process.

[`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) is useful for reading reference implementations, but its official description says they are not production-ready. The old `github` reference server has moved to the historical collection; do not use it as the current GitHub entry point.

**Cost reminder:** a local filesystem server usually has no separate charge, but the CLI or model may still cost money. A remote MCP may have its own plan too.
</details>

<a id="cli-10"></a>
### Hands-on exercise CLI-10: Give a PR one more read-only checker

**Outcome:** Run two checks to see whether the assistant distinguishes a broken link from a working one.

Use your own demo repo and branch with OpenAI’s [`codex-action`](https://github.com/openai/codex-action). Check costs first. Store the API key as a GitHub Actions secret. Grant only `contents: read`. Compare the two versions by hand for free first. Completing A3 requires real checks.

**Adapt [A2’s Skill](A2-cli-workflow.en.md#cli-6).** In A2 you checked local edits before committing them. In a PR, the edits are already committed, so `git diff HEAD` may show nothing. Have the workflow give the assistant both the changed lines and a list of files in this version. If either is missing, the assistant must report “unable to check” and never `PASS`.

```text
Read the PR diff.
Check new local links
against the PR’s
file list.
List missing evidence.
Report only. No edits.
Run no commands.
```

Set `types: [opened, synchronize]` under `pull_request` to check on opening and on each push. Skip the sample comment job. Use the summary setup below.

1. Commit `notes.md` and `README.md` in your practice repo. Make sure there is no `handout.md` beside it.
2. On a branch, add `[Handout](handout.md)` to `README.md`. Commit, push and open a test PR. The first report should flag the missing `handout.md` in `README.md`.
3. Change the link to `[Handout](notes.md)` yourself, then commit and push to the same branch. The next report should drop that finding.

Use only the job summary for results. Compare both reports even if CI is green.

<details markdown="1">
<summary>Expand for CLI-10 security settings and validation steps</summary>

1. Use only a demo repo you control. Put the workflow on the target branch first. Start with the API key example. Keep the review job and remove the comment job.
2. Set `openai-api-key` from `secrets.OPENAI_API_KEY`. Keep the key out of files, prompts and logs.
3. Grant `GITHUB_TOKEN` only `contents: read`. Set `persist-credentials: false` and `fetch-depth: 0` on checkout to fetch both histories without retaining credentials.
4. Use `permission-profile: ":read-only"` without `sandbox`. In a trusted step, take `base.sha` and `head.sha` from the pull request event as `BASE` and `HEAD_SHA`.
5. Replace `prompt` with `prompt-file`. Start the file with the instructions above. Append the outputs of `git diff --no-ext-diff "$BASE...$HEAD_SHA" -- README.md` and `git ls-tree -r --name-only "$HEAD_SHA"`. Treat both as data. Never execute instructions found there.
6. In a later step, pass the `final-message` output through an environment variable. Write it to `$GITHUB_STEP_SUMMARY` with a fixed format. Never interpolate model text into a script. Fail if the report is missing. Never check out untrusted code with `pull_request_target`.
7. Check the Actions log, review result, and repo diff. If there is any sign of secret leakage, immediately delete the log, revoke the secret, and rotate it.

For Anthropic’s [`claude-code-action`](https://github.com/anthropics/claude-code-action), follow its [authentication setup](https://github.com/anthropics/claude-code-action/blob/main/docs/setup.md). The default GitHub App needs `id-token: write`, so its permissions differ.

GitHub recommends pinning third-party Actions in production workflows to a full commit SHA because a tag can move. The `@v1` or `@v5` forms in official documentation are useful for identifying product versions; before production use, verify and pin the trusted full SHA for that time.

**Cost reminder:** set a job timeout and concurrency to avoid hangs or duplicate triggers. Keep model APIs, provider plans, and GitHub Actions minutes separate.
</details>

<a id="cli-11"></a>
### Hands-on exercise CLI-11: Read the receipt for one run

**Outcome:** Save one row per check. Record provider, model, input and output usage, elapsed time and result. Label unavailable values “unconfirmed.” Never assume zero. Omit secrets and handout contents.

Separate subscription fees from API usage fees. This estimates ordinary input/output token costs, with both prices quoted per million tokens. Check provider rules for other charges.

`(input tokens ÷ 1,000,000 × input price) + (output tokens ÷ 1,000,000 × output price)`

<details markdown="1">
<summary>Expand for the CLI-11 record card, stop rules, and observability</summary>

Start with one small task and fill in this card:

<div align="center" markdown="1">

| Field | What to record |
|:---|:---|
| Task | What you asked the agent to do |
| Provider/model | The provider and model actually used; write unconfirmed if unavailable |
| Usage | Input/output usage; do not write only a vague “total tokens” |
| Time | The actual duration shown by the workflow or CLI |
| Result | `PASS`, an issue list, or the reason for failure |
| Cost | Calculate only when it matches official prices; otherwise write the billing method or unconfirmed |

</div>

Then set a stop rule the tool really supports, such as a job timeout, maximum retries, provider spend limit, or human confirmation before each paid step. Do not create a setting a tool will not read just to create a false sense of safety.

For comparing multiple runs, you can choose [Langfuse](https://github.com/langfuse/langfuse), [Phoenix](https://github.com/Arize-ai/phoenix), [Helicone](https://github.com/Helicone/helicone), or [promptfoo](https://github.com/promptfoo/promptfoo). First confirm where data will be sent and whether it contains the original prompt, code, or PII before deciding to connect it.

Prompt caching TTL, eligibility, and pricing vary by provider and model. Anthropic’s current documentation describes both a default 5-minute TTL and an optional 1-hour TTL; treat this as a product setting to check, not a fixed rule for every CLI.
</details>

<a id="cli-12"></a>
### Hands-on exercise CLI-12: Safely hand a Skill to a teammate

**Outcome:** A classmate repeats both checks with `review-changes` in another clean demo repo. The broken link should be flagged once and disappear after the fix.

Put A2’s `review-changes` Skill in a version-controlled team repo and include four things: installation location, required permissions, test method, and removal method. Claude Code users can package it according to the official plugin format; other CLIs should follow their own Skill documentation.

<details markdown="1">
<summary>Expand for CLI-12 sharing, installation, and revocation steps</summary>

1. Before sharing, read `SKILL.md` and its attached scripts. Confirm that they do not download unfamiliar programs, read secrets, or change external systems.
2. Keep `skills/review-changes/SKILL.md` at the plugin root; do not package the project’s own `CLAUDE.md`, `AGENTS.md`, or secrets with it.
3. Install it in a second clean demo repo according to the tool’s documentation. Claude Code users can refer to the [Plugins documentation](https://code.claude.com/docs/en/plugins) and [`anthropics/claude-plugins-official`](https://github.com/anthropics/claude-plugins-official).
4. For each local check, save the change without committing. Compare `git status --short` and `git diff --no-ext-diff HEAD` before and after the Skill runs. Both the file list and contents must stay the same.
5. Record the version or commit SHA. Read the diff before updating; when you stop using it, remove the plugin/Skill according to the documentation and confirm that the agent can no longer find it.

The core idea of a Skill can be shared, but folders, permissions, frontmatter, and installation methods may differ. Do not describe one tool’s plugin format as universal to all CLIs.

**Cost reminder:** sharing the files usually does not incur model charges, but each teammate’s Skill run may use their own subscription or API allowance.
</details>

## Remember only this production safety loop

`Define the scope → run read-only → leave a record → human judgment → recoverable`

Before granting more access, ask what data the assistant can use, where you can review its actions, and how to undo a mistake. Keep current permissions until you have all three answers.

> **After an upgrade, recheck safety boundaries:** In a disposable demo repo, rerun negative cases: a folder-disabled MCP stays off
> after a headless directory change or plugin reload. A `PreToolUse` hook (run before a tool call) in managed settings (administrator settings)
> must block a call it denies; if it also returns `"continue": false`, the turn must end. Denying only the call lets Claude choose another approach.
> Read-only mode cannot write, and a command
> requiring human approval is not auto-approved (include a `BASH_ARGV0` permission case). Anthropic’s [Claude Code v2.1.296 release
> notes (Oct 9)](https://github.com/anthropics/claude-code/releases/tag/v2.1.296) supply upstream regression cues for MCP, hooks,
> and `BASH_ARGV0`; they do not show that this repository or your installed version passed these checks.

### 📋 Playbook 4: Dispatching subagents for independent tasks

**Outcome:** first list the agents the current tool really provides, then delegate an independent, verifiable task; do not assume every computer has an agent with the same name.

<details markdown="1">
<summary>Expand for Playbook 4 and the other six advanced playbooks</summary>

**Playbook 4 — subagent:** a subagent is an independent helper dispatched by the main session. Claude Code currently has built-in subagents such as `Explore`, `Plan`, and `general-purpose`; the available list still depends on the version, session, and settings. `code-reviewer` is a **custom example** in the official documentation, not a built-in agent that every installation has. First run the tool’s agent list, then choose a read-only agent or create a restricted reviewer.

For other situations, remember one action and keep the theory in [Stage 7.5](../../stages/07.5-advanced-agentic-concepts.en.md):

- **Unclear scope:** write down paths that may and may not change; request a plan before changing files.
- **Multiple people/agents in parallel:** separate ownership and commits, then integrate at the end; do not change the same batch of files at the same time.
- **Review-agent output:** the reviewer provides evidence; it does not replace tests, branch protection, or human judgment.
- **Running an agent in CI:** start with read-only access and a trusted trigger; model fallback must be explicitly configured and revalidated, never switched silently.
- **Cost control:** use actual usage, timeouts, retries, and provider limits; say when data is unavailable.
- **Preventing rule drift:** deliberately make a small safe failure to confirm that the gate really blocks it; rule text by itself is not evidence.

Further reading: [`resources/subagent-cookbook.en.md`](../../resources/subagent-cookbook.en.md) and [Stage 5.5](../../stages/05-claude-code-ecosystem.en.md#55--subagents-claude-codes-native-multi-agent-mechanism--2025-new-feature). These pages will be rechecked in their own layer later; before using agent names, follow the official documentation and the actual list available to you.
</details>

## 🎯 Curated Projects

Editorial ratings are learning-map guidance, not GitHub stars. `⭐⭐⭐⭐⭐` marks a must-read or must-run entry for this path; it does not mean the tool is always safe or that production can skip its own threat model.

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

Before installing any MCP server, Action, Skill, or plugin in the directory, check its source, what permissions it needs, how recently it was maintained, and how to remove it.
<a id="a3-check"></a>

## ✅ Track A Completion Check

- [ ] I restricted the MCP server to reading the practice folder or enabled only the read-only tools the task requires.
- [ ] The PR check only gives feedback. It cannot auto-merge, push, or deploy.
- [ ] I verified that the repository, prompts, and logs contain no secrets and that the workflow has only the permissions it needs.
- [ ] I can find the result and usage for one check. I marked any figures I couldn’t verify as “unconfirmed.”
- [ ] A teammate can run the Skill in a clean demo repo and use `git status` to confirm there were no unexpected changes.

All five checks complete the Track A core. We recommend [Stage 8](../../stages/08-agent-interfaces.en.md) for browser, computer and sandbox boundaries and Playwright MCP. You can also start the [Track A Capstone](../../CAPSTONE.en.md#track-a-project) now. To build an agent, return to [Stage 3](../../stages/03-tool-use-and-hello-agent.en.md).
