> [繁體中文](./cli-agents-guide.md) | [简体中文](./cli-agents-guide.zh-Hans.md) | **English**

# CLI agents guide

> [← Back to the main route](../README.en.md) · [B1: Plan it](../tracks/cli/A1-cli-intro.en.md)

Compare 11 command-line tools (CLIs) by task. Check the official docs for supported providers, sign-in options and permissions.

## First separate the roles: an agent is not a model or API

<table align="center">
<thead>
<tr><th scope="col">Type</th><th scope="col">What it does</th><th scope="col">Examples</th><th scope="col">Do not confuse it with</th></tr>
</thead>
<tbody>
<tr><th scope="row">LLM</th><td>Generates text, code, or tool calls</td><td>Claude, GPT, Gemini</td><td>The model does not automatically have access to files on your computer</td></tr>
<tr><th scope="row">Provider API</th><td>Handles model requests, authentication and billing</td><td>Anthropic API, OpenAI API, Gemini API</td><td>Programs use it to call a model. To type commands in a terminal, you also need a command-line tool.</td></tr>
<tr><th scope="row">Router</th><td>Forwards requests to multiple providers</td><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a></td><td>A Router does not manage files or command permissions on an agent’s behalf</td></tr>
<tr><th scope="row">Coding agent / harness</th><td>Reads files, edits, runs commands, and reports results in the terminal</td><td>Claude Code, Codex, OpenCode, Pi</td><td>Its approval, sandbox, and project trust settings need separate checking</td></tr>
<tr><th scope="row">Local runtime</th><td>Loads and runs a model locally</td><td><a href="https://ollama.com/">Ollama</a></td><td>It can be called by an agent, but it is not a coding agent</td></tr>
</tbody>
</table>

## Find an entry point from your situation

<table align="center">
<thead>
<tr><th scope="col">Your situation</th><th scope="col">What to check first</th><th scope="col">Differences to record</th></tr>
</thead>
<tbody>
<tr><th scope="row">You already have an account with a model service</th><td>A CLI from that ecosystem, such as Claude Code, Codex, or Antigravity CLI</td><td>Sign-in flow, approval, sandbox, and usage page</td></tr>
<tr><th scope="row">You need to switch providers</th><td>OpenCode, goose, Aider, Hermes Agent, or Pi</td><td>Supported endpoints, model IDs, and where API keys are stored</td></tr>
<tr><th scope="row">You want to route multiple providers through one place</th><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a> paired with an agent</td><td>The actual provider route, data policy, usage, and billing</td></tr>
<tr><th scope="row">You want to practice locally</th><td><a href="https://ollama.com/">Ollama</a> paired with an agent that supports a compatible API</td><td>Whether the model is local, and whether the agent can still run commands or write files</td></tr>
</tbody>
</table>

<a id="9-cli-tools"></a>
<a id="10-cli-tools"></a>
## 11 CLI tools

Note the date below next to your installed version. Official data checked on: **2026-08-30 UTC**.

> **Stable channels and a scoped check (2026-10-11 UTC):** Use an official stable release as the beginner baseline. Use alpha, preview,
> or nightly only to test a specific capability in an isolated demo repo; read release notes, pin the exact version, and keep a rollback path.
> The official release pages mark [Codex CLI `0.163.0-alpha.5`](https://github.com/openai/codex/releases/tag/rust-v0.163.0-alpha.5) and
> [Gemini CLI `0.65.0-nightly.20261010.g9b6e0265d`](https://github.com/google-gemini/gemini-cli/releases/tag/v0.65.0-nightly.20261010.g9b6e0265d) as pre-releases,
> so neither is a stable beginner baseline. This checks only release-channel labels; the full table’s last complete check remains 2026-08-30 UTC.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI tools and learning resources">
<table align="center">
<thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Use</th><th scope="col">Limits</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle" width="80">Official model ecosystems</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code</strong></div></td><td><div data-field="audience"><strong>Best for:</strong> People who want Claude in the terminal</div><div data-field="models"><strong>Models:</strong> Claude; Anthropic API</div></td><td><div data-field="auth"><strong>Sign-in:</strong> Claude account or Anthropic API key</div><div data-field="safety"><strong>Start safely:</strong> Use the practice folder, in <a href="../tracks/cli/A1-cli-intro.en.md#switch-mode">ask-first mode</a></div><div data-field="status"><strong>Status:</strong> Anthropic’s official agent; also desktop, IDE, cloud</div><div data-field="sources"><strong>Sources:</strong> <a href="https://code.claude.com/docs/en/overview">docs</a> · <a href="https://github.com/anthropics/claude-code">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI</strong></div></td><td><div data-field="audience"><strong>Best for:</strong> People who want to use OpenAI / ChatGPT sign-in in the terminal</div><div data-field="models"><strong>Models:</strong> GPT family; OpenAI API</div></td><td><div data-field="auth"><strong>Sign-in:</strong> ChatGPT sign-in or OpenAI API key</div><div data-field="safety"><strong>Start safely:</strong> Use the workspace sandbox; approve requests yourself (see below); check the diff first</div><div data-field="status"><strong>Status:</strong> OpenAI’s open-source terminal coding agent</div><div data-field="sources"><strong>Sources:</strong> <a href="https://learn.chatgpt.com/docs/codex/cli">docs</a> · <a href="https://github.com/openai/codex">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI</strong></div></td><td><div data-field="audience"><strong>Best for:</strong> People with a personal Google account</div><div data-field="models"><strong>Models:</strong> Mainly Gemini; list with <code>agy models</code></div></td><td><div data-field="auth"><strong>Sign-in:</strong> Google account, or a Gemini API key in settings</div><div data-field="safety"><strong>Start safely:</strong> Start with <code>agy --mode=plan</code>; it won’t edit</div><div data-field="status"><strong>Status:</strong> Google’s official terminal agent; also on desktop and <a href="https://antigravity.google/docs/mobile/overview/">phones</a></div><div data-field="sources"><strong>Sources:</strong> <a href="https://antigravity.google/product/antigravity-cli">overview</a> · <a href="https://antigravity.google/docs/cli/reference/">commands</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI</strong></div></td><td><div data-field="audience"><strong>Best for:</strong> Code Assist users and holders of old paid API or Vertex AI keys</div><div data-field="models"><strong>Models:</strong> Gemini; Google AI API or Vertex AI</div></td><td><div data-field="auth"><strong>Sign-in:</strong> Organization sign-in or an eligible legacy key</div><div data-field="safety"><strong>Start safely:</strong> Use approval mode; turn on <code>--sandbox</code> when needed</div><div data-field="status"><strong>Status:</strong> Google’s open-source terminal agent</div><div data-field="sources"><strong>Sources:</strong> <a href="https://geminicli.com/docs/">docs</a> · <a href="https://github.com/google-gemini/gemini-cli">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build</strong></div></td><td><div data-field="audience"><strong>Best for:</strong> Anyone trying Grok’s terminal agent or leaving Cursor CLI</div><div data-field="models"><strong>Models:</strong> Grok and others; account or API key</div></td><td><div data-field="auth"><strong>Sign-in:</strong> Browser at first launch; CI uses <code>XAI_API_KEY</code></div><div data-field="safety"><strong>Start safely:</strong> Use a demo repo; Auto is the default, so press <code>Shift+Tab</code> for <a href="https://docs.grok.com/build/features/permissions">Ask</a>; do not copy <code>~/.grok/auth.json</code></div><div data-field="status"><strong>Status:</strong> Open-source TUI; the desktop app was Cursor</div><div data-field="sources"><strong>Sources:</strong> <a href="https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/02-authentication.md">authentication</a> · <a href="https://github.com/xai-org/grok-build">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> GitHub Copilot CLI</strong></div></td><td><div data-field="audience"><strong>Best for:</strong> People who already have GitHub Copilot</div><div data-field="models"><strong>Models:</strong> Models from GitHub Copilot; your own API key or Ollama also works</div></td><td><div data-field="auth"><strong>Sign-in:</strong> GitHub account, with <code>/login</code></div><div data-field="safety"><strong>Start safely:</strong> Use a demo repo; press <code>Shift+Tab</code> for plan mode first</div><div data-field="status"><strong>Status:</strong> GitHub’s official terminal agent; Copilot also works in VS Code</div><div data-field="sources"><strong>Sources:</strong> <a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli">docs</a> · <a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools">permissions</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle" width="80">Provider-flexible</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode</strong></div></td><td><div data-field="audience"><strong>Best for:</strong> People who need to switch among multiple providers</div><div data-field="models"><strong>Models:</strong> Multiple providers; can connect to OpenRouter or a compatible endpoint</div></td><td><div data-field="auth"><strong>Sign-in:</strong> Set up the provider’s API key, OAuth or environment variable</div><div data-field="safety"><strong>Start safely:</strong> Check permission settings first; try outside folders only in a demo repo</div><div data-field="status"><strong>Status:</strong> Open-source terminal agent; reads <code>AGENTS.md</code> first, or <code>CLAUDE.md</code> if there is none</div><div data-field="sources"><strong>Sources:</strong> <a href="https://opencode.ai/docs/providers/">provider</a> · <a href="https://github.com/anomalyco/opencode">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/goose.svg" alt="" width="24" height="24" align="absmiddle" /> goose</strong></div></td><td><div data-field="audience"><strong>Best for:</strong> People who want to connect tools and data sources</div><div data-field="models"><strong>Models:</strong> 15+ providers, including Anthropic, OpenAI, Google, Ollama, and OpenRouter</div></td><td><div data-field="auth"><strong>Sign-in:</strong> Provider API key, or ACP sign-in through some existing subscriptions</div><div data-field="safety"><strong>Start safely:</strong> Start with low-privilege extensions and a sandbox; do not connect production data</div><div data-field="status"><strong>Status:</strong> AAIF’s open-source local agent, with CLI, desktop, and API</div><div data-field="sources"><strong>Sources:</strong> <a href="https://goose-docs.ai/">docs</a> · <a href="https://github.com/aaif-goose/goose">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Aider</strong></div></td><td><div data-field="audience"><strong>Best for:</strong> People who want to manage code changes with git diff / commit</div><div data-field="models"><strong>Models:</strong> Multiple cloud APIs, OpenRouter, OpenAI-compatible endpoints, and local models</div></td><td><div data-field="auth"><strong>Sign-in:</strong> Provider API key, config file, or environment variable</div><div data-field="safety"><strong>Start safely:</strong> Start in a clean demo repo; Aider commits changes by itself</div><div data-field="status"><strong>Status:</strong> Open-source terminal pair-programming tool</div><div data-field="sources"><strong>Sources:</strong> <a href="https://aider.chat/docs/">docs</a> · <a href="https://github.com/Aider-AI/aider">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/pi.svg" alt="" width="24" height="24" align="absmiddle" /> Pi</strong></div></td><td><div data-field="audience"><strong>Best for:</strong> People who want a small core to build on with extensions, skills or RPC</div><div data-field="models"><strong>Models:</strong> Subscription, API-key or custom providers; local endpoints also work</div></td><td><div data-field="auth"><strong>Sign-in:</strong> <code>/login</code> or a provider API key</div><div data-field="safety"><strong>Start safely:</strong> Pi has no built-in sandbox; use a disposable repo or container and review commands manually</div><div data-field="status"><strong>Status:</strong> An extensible minimal terminal coding harness</div><div data-field="sources"><strong>Sources:</strong> <a href="https://pi.dev/docs/latest/providers">provider</a> · <a href="https://github.com/earendil-works/pi">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24" align="absmiddle" /> Hermes Agent</strong></div></td><td><div data-field="audience"><strong>Best for:</strong> People who want one agent in a terminal, desktop app or chat platform</div><div data-field="models"><strong>Models:</strong> Nous Portal, OpenRouter, Anthropic, Google, and other providers</div></td><td><div data-field="auth"><strong>Sign-in:</strong> Set an API key or OAuth with <code>hermes model</code>; Nous Portal supports OAuth</div><div data-field="safety"><strong>Start safely:</strong> Start in a low-risk repo; enable skills, MCP, and provider permissions one at a time</div><div data-field="status"><strong>Status:</strong> Nous Research’s open-source agent</div><div data-field="sources"><strong>Sources:</strong> <a href="https://hermesagent.com/docs/integrations/providers/">provider</a> · <a href="https://github.com/NousResearch/hermes-agent">repo</a></div></td></tr>
</tbody>
</table>
</div>

<small>Google account eligibility checked · 2026-12-16 UTC · Antigravity CLI, Grok Build and Copilot CLI rows · 2026-12-22 UTC</small>

<a id="where-do-openrouter-and-ollama-fit"></a>
<details markdown="1">
<summary>Where do OpenRouter and Ollama fit?</summary>

OpenRouter is a Router, so it is not one of the 11 coding CLIs above; it provides a unified API, provider routing, and centralized usage. Ollama is a local runtime, not an agent; it can provide a compatible API at `http://localhost:11434/v1` for OpenCode, goose, Aider, or another client. Neither replaces an agent’s file permissions and sandbox design.
</details>

<a id="permission-rules"></a>
## Where do I set permissions?

A line in a rules file is only a reminder, and the assistant may miss it. To really block something, use the permission settings. They differ by tool, but usually cover what runs right away, what asks you first and what is blocked. Open the official page for yours:

<ul>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Claude Code</strong>　<a href="https://code.claude.com/docs/en/permissions">Permissions</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Codex</strong>　<a href="https://learn.chatgpt.com/docs/permission-modes">Permission modes</a> · <a href="https://learn.chatgpt.com/docs/agent-configuration/rules">Command rules</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Antigravity</strong>　<a href="https://antigravity.google/docs/permissions/">Permissions</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> <strong>Grok Build</strong>　<a href="https://docs.grok.com/build/features/permissions">Terminal</a> · <a href="https://docs.grok.com/build/agents-window/reference/permissions">Desktop</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>GitHub Copilot</strong>　<a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools">Copilot CLI</a> · <a href="https://code.visualstudio.com/docs/agents/run/approvals">VS Code</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>OpenCode</strong>　<a href="https://opencode.ai/docs/permissions/">Permissions</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Gemini CLI</strong>　<a href="https://geminicli.com/docs/reference/policy-engine/">Command rules</a></li>
</ul>

<a id="keep-four-things-when-moving-a-prompt-between-clis"></a>
## How can I try the same task in two CLIs?

1. Start with two copies of the same clean Git project, including `.git`. Note the starting commit ID from `git log -1 --oneline`.
2. Note the model, provider, sign-in method, approvals and file permissions. **Never copy keys into notes or chat.**
3. Give both the same goal and files to edit. Ask for a plan before approving edits. Use `/login` and `/permissions` only where supported.
4. Compare edits with `git diff START` (replace `START` with that ID). Check `git status --short` for new files. Compare tests and unfinished work.

<details markdown="1">
<summary>Expand rules files, sandbox, and common questions</summary>

- Claude Code’s project rules are in `CLAUDE.md`. Since [version 2.1.277](https://code.claude.com/docs/en/memory#agents-md), it reads `AGENTS.md` when there is no `CLAUDE.md` (checked 2026-12-31 UTC). Codex uses `AGENTS.md`. OpenCode gives `AGENTS.md` priority and uses `CLAUDE.md` as a compatibility fallback when it is absent; do not treat a nonexistent `OPENCODE.md` as a common format.
- Gemini CLI’s project context and `.gemini/` settings follow its official docs; `--sandbox`, approval mode, and `--yolo` have different risks, so do not skip confirmation on your first try.
- Since Codex CLI 0.180.0, some sessions that allow file edits (`workspace-write`) default to AI review. If policy allows, set `approvals_reviewer = "user"` in `config.toml` to review approval requests yourself. [Official guide](https://learn.chatgpt.com/docs/agent-approvals-security#automatic-approval-reviews) · checked 2026-12-26 UTC
- Pi’s project trust is not a sandbox. Its official safety docs explicitly warn that it runs with the permissions of the user who starts it; use a container or another OS-level boundary when isolation is needed.
- Aider’s official docs explain git integration and auto-commit after editing; start in a clean demo repo, inspect the commit, then bring it into a working repo.
- For goose, Hermes Agent, and other agents that can connect MCP / extensions, start with a low-privilege, read-only integration; do not use Gmail, Slack, or a production DB as your first external connection.
- Put API keys only in an officially supported credential store or environment variable; never put them in a repo, prompt, screenshot, or issue. Calculate cost from the day’s official price and actual usage, not from the model name.

<a id="official-verification-entry-points-2026-08-30-utc"></a>**Official verification entry points (2026-08-30 UTC)**

- [Claude Code overview](https://code.claude.com/docs/en/overview) · [permissions](https://code.claude.com/docs/en/permissions)
- [GitHub Copilot CLI](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli) <small>2026-12-22 UTC</small>
- [OpenAI Codex CLI](https://learn.chatgpt.com/docs/codex/cli)
- [OpenCode](https://opencode.ai/docs/) · [permission settings](https://opencode.ai/docs/permissions/) · [canonical repository](https://github.com/anomalyco/opencode)
- [Antigravity CLI](https://antigravity.google/product/antigravity-cli) · Use this for free accounts, Google AI Pro and Ultra. [Phone app](https://antigravity.google/docs/mobile/overview/) <small>2026-12-26 UTC</small>
- [Gemini CLI](https://geminicli.com/docs/) <small>Google account eligibility checked · 2026-12-16 UTC</small>
- [goose](https://goose-docs.ai/) · [canonical repository](https://github.com/aaif-goose/goose)
- [Aider](https://aider.chat/docs/)
- [Hermes Agent](https://hermesagent.com/docs/)
- [Grok Build](https://github.com/xai-org/grok-build) · [why Cursor was renamed](https://grok.com/news/cursor-is-now-grok-build)
- [Pi](https://pi.dev/docs/latest) · [canonical repository](https://github.com/earendil-works/pi)
- [OpenRouter FAQ](https://openrouter.ai/docs/faq) · [Ollama](https://ollama.com/)
</details>

<a id="return-to-track-a"></a>
## Return to Track B

- [B1](../tracks/cli/A1-cli-intro.en.md) Plan it and make a draft
- [B2](../tracks/cli/A2-cli-workflow.en.md) Rules and Skills
- [B3](../stages/05-claude-code-ecosystem.en.md) Connect tools
- [B4](../tracks/cli/code-and-test.en.md) Build a workflow
- [Shared by B and C](../stages/harness-and-loop.en.md) Automatic checks and the loop
- [B5](../tracks/cli/A3-cli-production.en.md) Test cases and handing it over

> For maintainers: tools, sign-in, prices and providers change. Recheck the official docs and update the checked-on date before editing the table. Keep it factual, with no popularity or personal ratings.
