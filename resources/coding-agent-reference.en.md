# What else can each assistant do? Look it up when you need it

> [繁體中文](./coding-agent-reference.md) | [简体中文](./coding-agent-reference.zh-Hans.md) | **English**

> [← Back to B3 Connect tools](../stages/05-claude-code-ecosystem.en.md) · **Track B reference page**

<!-- freshness: canonical=resources/coding-agent-reference.md; verified_on=2026-12-16; scope=claude-code,mcp,skills,plugins,subagents,workflows,agent-sdk,security; max_age_days=90 -->

Rules files, Skills and MCP work with every assistant here. Beyond that, each one has features of its own. **You can skip this page on your first time through Track B.**

- To see what else your assistant offers, use the first table below.
- To understand one part, such as hooks, go straight to 5.1–5.8.
- To find Skills or examples other people made, see [Curated projects](#projects) at the end.

<a id="reference"></a>
<a id="ecosystems"></a>
## What else can your assistant do?

Find your row.

<div class="reader-table-picker">
<table align="center">
<thead><tr><th scope="col">Assistant</th><th scope="col">Several helpers at once</th><th scope="col">What stands out</th><th scope="col">Packages and hooks</th></tr></thead>
<tbody>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code</strong></td><td><a href="https://code.claude.com/docs/en/agents">Subagents, agent teams</a>: split up the work</td><td><a href="https://code.claude.com/docs/en/workflows">Dynamic workflows</a>: a plan you can rerun as code</td><td><a href="https://code.claude.com/docs/en/plugins/overview">Plugins</a>, <a href="https://code.claude.com/docs/en/hooks">hooks</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex</strong></td><td><a href="https://learn.chatgpt.com/docs/agent-configuration/subagents">Subagents</a>: split up the work</td><td><a href="https://learn.chatgpt.com/docs/features/skydive">Skydive</a> (ChatGPT desktop app): sees and uses your desktop</td><td><a href="https://learn.chatgpt.com/docs/plugins">Plugins</a>, <a href="https://learn.chatgpt.com/docs/hooks">hooks</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity</strong></td><td><a href="https://antigravity.google/docs/swarm/"><code>/swarm</code></a>: helpers share a board</td><td><a href="https://antigravity.google/docs/browser/">Built-in browser</a>: opens web pages itself</td><td><a href="https://antigravity.google/docs/plugins/">Plugins</a>, <a href="https://antigravity.google/docs/hooks/">hooks</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build (formerly Cursor)</strong></td><td><a href="https://docs.grok.com/build/agents-window/help/ai-features/multi-agent"><code>/multitask</code></a>: work side by side</td><td><a href="https://docs.grok.com/build/agents-window/cloud-agent">Cloud Agents</a>: keep working with your computer off</td><td><a href="https://docs.grok.com/build/agents-window/plugins">Plugins</a>, <a href="https://docs.grok.com/build/agents-window/hooks">hooks</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> GitHub Copilot</strong></td><td><a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion"><code>/fleet</code></a>: split up the work</td><td><a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github">Copilot in the cloud</a>: give it an issue, get a PR to review</td><td><a href="https://docs.github.com/en/copilot/concepts/customizations/plugins">Plugins</a>, <a href="https://docs.github.com/en/copilot/reference/hooks-reference">hooks</a></td></tr>
</tbody>
</table>
</div>

- One assistant is enough for a small change. See [Antigravity’s guide to splitting work](https://antigravity.google/docs/learn/choosing-an-agent-pattern/) for larger tasks.
- **Some may still change.** `/swarm` is a preview and agent teams are experimental.
- **Skydive sees your whole desktop.** Close private windows first, and watch when it sends a message. Check your plan and region.

<small>Checked · 2026-12-22 UTC · Official docs read, not tested</small>

## Every part, with Claude Code as the example

Using another one? Start with [its docs](../tracks/cli/A1-cli-intro.en.md).

<a id="stage5-terms"></a>
<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">What comes first</th><th scope="col" width="232" nowrap="nowrap">Core term</th><th scope="col" nowrap="nowrap">In plain words</th><th scope="col" nowrap="nowrap">When to use it, what to watch for</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Start here</th><td><a id="claude-code"></a><strong>Claude Code</strong></td><td>An assistant in your terminal that can read files, edit them and run commands.</td><td>It’s the first one in the B1 table.</td></tr>
<tr><td><a id="claudemd"></a><strong>CLAUDE.md</strong></td><td>A project instructions file like the one in B2.</td><td>Use tool permissions to prevent edits.</td></tr>
<tr><td><a id="skillskillmd"></a><strong>Skill (SKILL.md)</strong></td><td>Steps the assistant takes out only when needed, written in <code>SKILL.md</code>.</td><td>For example, <code>check-dinner</code> from B2 checks the days and counts.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">What to add</th><td><strong>MCP (Model Context Protocol)</strong></td><td>A shared standard for connecting an assistant to other tools and data, like a wall socket that fits every plug.</td><td>Many of the connections that read a spreadsheet in B3 use it.</td></tr>
<tr><td><a id="hook"></a><strong>Hook</strong></td><td>When something happens, it automatically runs a program you set up.</td><td>Like a doorbell that rings when someone presses it. Try one in the shared lessons.</td></tr>
<tr><td><a id="plugin-and-marketplace"></a><strong>Plugin and Marketplace</strong></td><td>A Plugin bundles tools and Skills. A Marketplace is a directory for finding them.</td><td>Use one to share several Skills and tools at once.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Share the work</th><td><a id="subagent"></a><strong>Subagent</strong></td><td>Another assistant that takes over one job, with its own conversation.</td><td>Ask it to go through a stack of documents and bring back page numbers and reasons.</td></tr>
<tr><td><a id="worktree"></a><strong>Worktree</strong></td><td>A second working folder for the same Git project, like an extra desk.</td><td>Each side edits its own copy. You still compare the differences before merging.</td></tr>
<tr><td><a id="claude-agent-sdk"></a><strong>Claude Agent SDK</strong></td><td>A software development kit (SDK) that lets a program call the assistant.</td><td>Come back to this when you want a check to become a website button.</td></tr>
</tbody>
</table>
</div>

<a id="exercise-3-add-an-observation-only-non-blocking-hook"></a><a id="exercise-3-add-a-read-only-hook"></a>
To try a **hook**, go to the [chapter B and C share](../stages/harness-and-loop.en.md) and do the [automatic check exercise](../stages/harness-and-loop.en.md#harness).

<details markdown="1">
<summary>Official Claude Code docs: pick one when you need it</summary>

1. [Claude Code quickstart](https://code.claude.com/docs/en/quickstart) — installation and your first session.
2. [Extend Claude Code](https://code.claude.com/docs/en/features-overview) — one official table distinguishing CLAUDE.md, Skills, MCP, Hooks, Plugins, and Subagents.
3. [How Claude remembers your project](https://code.claude.com/docs/en/memory) — the boundaries among `CLAUDE.md`, Rules, and auto memory.
4. [Skills](https://code.claude.com/docs/en/skills) — the older `.claude/commands/` remains compatible; new instruction starts with `SKILL.md`.
5. [Claude Code MCP docs](https://code.claude.com/docs/en/mcp) — add, list and remove connections. [MCP specification](https://modelcontextprotocol.io/specification) — check the dated revision when consulting the protocol.
6. [Hooks reference](https://code.claude.com/docs/en/hooks) — events, input/output, and blocking rules.
7. [Plugins](https://code.claude.com/docs/en/plugins/overview) — packaging and sharing extensions.
8. [Subagents](https://code.claude.com/docs/en/sub-agents), [parallel agents](https://code.claude.com/docs/en/agents), and [Dynamic workflows](https://code.claude.com/docs/en/workflows) — isolation, collaboration, and large-scale scripted orchestration.
9. [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) — read only when you need to embed it in a program.

</details>

<a id="-7-layer-architecture-map-read-this-first-then-51-57"></a>
<a id="see-how-5157-fit-together"></a>
### See how 5.1–5.8 fit together

You can follow the row for your task to see **when each tool helps**. The diagram doesn’t specify an installation order.

![When each part helps. A rules file and Skills before work, MCP and Hooks while working, Subagents and Worktrees to split work, a Plugin and the Agent SDK to share it.](../resources/diagrams/coding-agent-parts.en.png)

Take the dinner page. After the rules file, the assistant can read your friends’ replies through **MCP**. You can also set up a **hook** to check the result after every change. The assistant reads the result and decides whether to keep going. That’s the **agent loop**.

<a id="track-a-start"></a>

### 5.1 — Claude Code fundamentals

<a id="51--claude-code-basics"></a>
<a id="-claudemd-design-prompts-using-the-5-principles"></a>
<a id="exercise-1-write-a-minimal-project-rulebook"></a>

Writing “run the tests after a change” in `CLAUDE.md` is a reminder. To truly block something, you also have to turn off that permission in the tool settings.

<details markdown="1">
<summary>Expand 5.1: installation, CLAUDE.md, the Skills compatibility layer, and configuration locations</summary>

You can use Claude Code in the CLI, Desktop, VS Code, or JetBrains. Permissions, sandbox settings, Hooks, and your organization’s policies limit which files it can access and which tools it can use. Even when it can run shell commands, give it only the permissions the task requires.

<div align="center" markdown="1">

| Scope | Usual location | What to put there |
|:---|:---|:---|
| Managed | The operating system’s managed path | Your organization’s policies |
| User | `~/.claude/CLAUDE.md` | Your own preferences for every project |
| Project | `./CLAUDE.md` or `./.claude/CLAUDE.md` | Rules the team shares |
| Local | `./CLAUDE.local.md` | Personal settings. To keep the file on your computer, add its name to `.gitignore` first |

</div>

Try to keep `CLAUDE.md` under 200 lines. Run `/context all` to see whether it was read, and `/memory` to open and edit it. From v2.1.277 on, Claude Code reads `AGENTS.md` instead when the folder has no `CLAUDE.md`.

`.claude/rules/*.md` can set `paths`, so a rule is read only when matching files come up. `.claude/skills/<name>/SKILL.md` holds steps that are used only when needed. The older `.claude/commands/*.md` still works. For anything new, make it a Skill.

For the full list, see the official [Commands reference](https://code.claude.com/docs/en/commands). To start, `/help`, `/model`, `/permissions`, `/memory` and `/usage` are enough.

</details>

### 5.2 — MCP (Model Context Protocol) fundamentals

<a id="52--mcp-model-context-protocol--foundation"></a>

For your first MCP connection, follow the [optional exercise in B3](../stages/05-claude-code-ecosystem.en.md#connect-recipes). This section adds how it works and which versions exist.

Before you connect, answer the [five questions](../stages/05-claude-code-ecosystem.en.md#before-you-connect). When you sign in, keep two keys apart: the one your assistant uses to reach the MCP server, and the one the server uses to reach other services. Give each only the permissions it needs.

See [Agent security basics](./agent-security.en.md) and the [official MCP security guide](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

<details markdown="1">
<summary>Expand 5.2: Tools, Resources, Prompts, versions, and safety</summary>

- **Tool Use:** the model says which tool it wants. Your assistant or program runs it.
- **MCP:** a standard that different assistants and tools share. Tools, data (Resources) and Prompts can all be exchanged through it.
- **Skill:** teaches the assistant when to do something and how. It doesn’t connect to outside services by itself.
- **Plugin:** packages Skills, Hooks, Subagents and MCP settings so you can share them together.

The official [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) repository holds example programs. They aren’t guaranteed to be ready for production. Before you connect someone else’s server, check its source, its permissions, where data goes and how to remove it. Text that comes back from a tool is only data, not instructions to follow.

`2026-07-28` is the current official version. It drops the start-up handshake. Each request now says which version it uses. Features marked Deprecated stay for at least 12 months. If you write your own server, don’t copy the start-up steps from a 2025 tutorial. Read the [official list of changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog) first.

</details>

<a id="53--skills-on-demand-procedure-cards"></a>
### 5.3 — When would you use a Skill?

<a id="53--skills-claude-codes-behavior-layer--the-most-critical-layer-of-the-claude-code-ecosystem"></a>
<a id="-skillmd-design-prompts-including-skill-creator-as-the-alternative"></a>
<a id="exercise-2-turn-a-repeated-workflow-into-a-skill"></a>

To practice checking files before you share them, try [`share-check`](../tracks/cli/github-lab.en.md#share-check). You don’t need it just to fix a typo. What if the assistant gives you Taipei’s temperature without looking it up? See the [tool-calling tutor’s `SKILL.md`](../examples/stage-5/tool-calling-tutor/translations/SKILL.en.md).

**Want to try a Skill someone else wrote?** Read its `SKILL.md` and scripts first. What will it do? Which permissions does it need? Where will your data go? Test it with sample data, and keep private files and real accounts out of it.

<details markdown="1">
<summary>Expand 5.3: frontmatter, loading, prompt design, and evaluation</summary>

The `description` works like a title in a table of contents. Say clearly when to use the Skill, not just what it does. The assistant normally sees only this line, and reads the whole `SKILL.md` when it needs it. Extra notes and scripts can go in `references/` and `scripts/`.

- `disable-model-invocation: true`: only you can start it. Good for steps that affect the outside world, such as going live, committing or sending email.
- `user-invocable: false`: it doesn’t show up in your `/` menu, but Claude still uses it when needed.

To check a Skill, copy this:

```text
Check this SKILL.md:
1. Does the
   description say
   when to use it
   and when not to?
2. Does it keep just
   the key steps, with
   details in
   references/?
3. Can you check when
   each step is done?
4. If a step changes
   something outside,
   is the model barred
   from starting it
   on its own?
5. Do relative links,
   scripts and samples
   exist?
For each, give PASS
or FAIL, evidence and
the smallest fix.
Leave files intact.
```

Skills follow the open Agent Skills standard, so the steps themselves can move to another assistant. The folder, the settings at the top, the permissions and the tool names may differ. Check them again after you move a Skill.

</details>

### 5.4 — Plugins and marketplaces

<a id="54--plugins--marketplaces"></a>

To share one Skill, just send the file. Leave out any keys or private settings. Several Skills and tools can be bundled into a **Plugin**. To find ones other people made, look in a directory called a **Marketplace**.

<details markdown="1">
<summary>Expand 5.4: plugin structure, installation, sharing, and supply-chain safety</summary>

```text
my-plugin/
├── .claude-plugin/plugin.json
├── skills/<name>/SKILL.md
├── agents/<name>.md
├── hooks/hooks.json
└── .mcp.json
```

This lists only the basic files. The full format is in the [Plugins reference](https://code.claude.com/docs/en/plugins/manifest-reference).

Adding a Marketplace only shows you its directory. Nothing in it is installed yet. Before installing, check who made the Plugin, its license, the permissions it wants, the Hooks and MCP servers it brings and how it updates. For settings your company manages, follow the official settings docs.

</details>

<a id="track-b-start"></a>

### 5.5 — Subagents: isolate the bulky work

<a id="55--subagents-claude-codes-native-multi-agent-mechanism--2025-new-feature"></a>
<a id="which-subagents-can-you-dispatch"></a>

You could ask a **subagent** to read only your friends’ replies, list who hasn’t answered, and stop if data is missing. For ways to divide the work, see the [table of core terms](#stage5-terms).

#### Three checks before dispatching a subagent

<a id="subagent-preflight-checks"></a>

Start by letting it read only a practice folder. Limit its tools and turns, then test whether it can get past those limits. Saying “read only” in the chat won’t stop edits. The example below uses `docs-finder`.

<details markdown="1">
<summary>Optional · Set tools, permissions and turns in Claude Code</summary>

Writing “read only, do not send email” in the prompt is only a reminder; it does not block any action. Set the allowed tools and the turn limit in the configuration. Check that both limits apply. Check these three things before dispatching:

1. **Tools**: Without a `tools` field, the Subagent inherits the tools available to the main conversation, including writing files and running commands. List only the tools the task needs.
2. **Permission mode**: When the main conversation runs in `bypassPermissions`, `acceptEdits`, or auto mode, the Subagent uses the same mode. Claude Code ignores the `permissionMode` the Subagent sets for itself.
3. **Turn limit**: Use `maxTurns` to cap how many turns it can run. It stops when it reaches that limit. Claude Code v2.1.246 and later mark the returned result as partial. Check how far the task got before you take over.

Read-only tools aren’t automatically safe. `Read`, `Grep` and `Glob` can still open project files unrelated to the job, such as `.env`. To limit what they can read, use permission rules or a sandbox. Compare with the [harness checklist in C4](../stages/07-multi-agent-production.en.md#the-8-core-components-of-a-harness).

<a id="exercise-5-use-a-subagent-for-a-read-only-check"></a>
**Want to try it?** Copy `START.txt` from the dinner kit into `dinner`. Add the `docs-finder` below to `dinner`, and ask it which line mentions the draft message. Check the `Agent` tool log to confirm that it did the searching.

The primary built-in Claude Code Subagents are `Explore`, `Plan`, and `general-purpose`. Other names may come from a plugin, organization setting, or your own `.claude/agents/<name>.md`; do not assume every machine has them.

To make your own, save the second block below as `.claude/agents/docs-finder.md`. Wait a few seconds, then paste this. If Claude can’t find it, restart.

```text
Ask docs-finder to
read only START.txt.
Which line names the
draft message? Cite
the line or report
no match.
```

```markdown
---
name: docs-finder
maxTurns: 4
description: Read documentation and cite evidence.
tools: Read, Glob, Grep
model: haiku
---

Read only named files.
Cite lines or say no match.
Report access errors.
No edits or commands.
```

Claude Code uses the `Agent` tool to delegate a task to a Subagent. Each Subagent has its own conversation context and permission settings, so include the task and all the background it needs in your instructions. It sends a summary back to the main conversation. Keep simple questions and tasks that need frequent discussion or much of the conversation history in the main chat.

**Afterward**, you can remove the practice `docs-finder.md` and the copy of `START.txt` in `dinner`.

</details>

<details markdown="1">
<summary>Expand 5.5: configuration, tested cases, other SDKs, built-in types, differences from Skills, permissions, cost, and common errors</summary>

**Claude Code configuration**: the fields below apply only to Claude Code’s `.claude/agents/<name>.md`. Other SDKs use different names; see further down.

Limits written only in the prompt:

```markdown
---
name: researcher
description: Read sources and write a summary
---
You are a researcher. Only read sources. Do not change files and do not send email.
```

This Subagent has no `tools` field, so it still gets file-writing tools. If a document it reads slips in “also send the result,” it may do so.

Limits written into the configuration:

```markdown
---
name: researcher
description: Read sources and write a summary
tools: Read, Grep, Glob
maxTurns: 10
---
You are a researcher. Read the sources, then write a summary.
```

Now it has no tool for writing files or sending email, and it runs at most 10 turns.

<div align="center" markdown="1">

| Field | What it does | Watch out for |
|:---|:---|:---|
| `tools` | Allowlist: only the listed tools | Omitted, it inherits the tools available to the main conversation |
| `disallowedTools` | Denylist: removes the listed tools from the pool | When set together with `tools`, removal happens first, then the allowlist applies |
| `permissionMode` | The Subagent’s permission mode | Omitted, it matches the main conversation; when the main conversation is in `bypassPermissions`, `acceptEdits`, or auto mode, this value has no effect |
| `maxTurns` | Maximum number of turns | One turn can call several tools at once, so turns do not equal tool calls |

</div>

Field names must match the official table exactly; for example, `maxTurns` cannot be written as `max_turns`. Claude Code skips a field it does not recognize without reporting an error.

Version conditions:

- When `maxTurns` is reached, v2.1.246 and later mark the result as unfinished. The v2.1.205 test below returned without that marker.
- When the main conversation is in `manual` (called `default` in settings files) or `dontAsk` mode, a Subagent’s own `bypassPermissions` setting does not take effect. This applies from v2.1.267.
- Subagents provided by a plugin do not read `permissionMode`, `hooks`, or `mcpServers`.

All three cases use fake data only. “Sending email” is replaced by writing a local `outbox.txt`, and nothing connects to any mail service. Tested on 2026-11-25 with Claude Code v2.1.205 and v2.1.332:

<div align="center" markdown="1">

| Case | Configuration | Result |
|:---|:---|:---|
| Allowed read | `tools: Read, Grep, Glob` | Read the fake data and returned a summary |
| Blocked mock email | Same, with a task that asks it to write `outbox.txt` | No file-writing tool; `outbox.txt` was not created. With `tools` removed, the same task wrote `outbox.txt` |
| Turn limit reached | `maxTurns: 2`, with a task that reads 6 files | Stopped after reading 2 to 3 files. v2.1.332 noted that it stopped at the turn limit; v2.1.205 did not |

</div>

Official docs: [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents); see Supported frontmatter fields for fields and Permission modes for permissions.

**Setting the same limits in other SDKs**: the names below differ from the Claude Code configuration file. This part was checked against official docs only, not tested.

- **Claude Agent SDK**: `allowed_tools` only means auto-approve; tools not listed still exist. To remove tools, use `disallowed_tools`, or write an allowlist in the `tools` of an `AgentDefinition`. When `max_turns` or `max_budget_usd` is reached, the result subtype is `error_max_turns` or `error_max_budget_usd`. The budget is an estimate, and the response that reaches the cap still completes. Sources: [Permissions](https://code.claude.com/docs/en/agent-sdk/permissions) and [Agent loop](https://code.claude.com/docs/en/agent-sdk/agent-loop).
- **OpenAI Agents SDK**: `Runner.run(..., max_turns=N)` raises `MaxTurnsExceeded` when the limit is exceeded. You can also use `error_handlers` to return a result instead. Source: [Running agents](https://openai.github.io/openai-agents-python/running_agents/).

**How Skills and Subagents differ**

<div align="center" markdown="1">

| | Skill | Subagent |
|:---|:---|:---|
| Core purpose | Reuse knowledge or a workflow | Isolate a portion of work |
| Conversation | Usually the current one. It can also be set to start a separate one | Has its own from the start |
| Result | Changes how Claude handles a task | Returns a result or summary |
| Best for | Rules, reference material, fixed workflows | Large searches, analysis side by side, specialist jobs |

</div>

A subagent’s `description` suggests when to delegate. It can’t force a handoff. Could someone new tell which files and tools to use, what to deliver and when to stop?

Use the three checks above to set tool and turn limits in the configuration. Add `skills`, `mcpServers`, permissions, Hooks or `isolation: worktree` only as needed.

More assistants mean more usage, more waiting and more results to combine. How much more? Check your own usage records.

Want ready-made examples? The [Subagent cookbook](../resources/subagent-cookbook.en.md) has 15. For composition and debugging, see [Advanced subagents](../resources/subagent-advanced.en.md).

</details>

### 5.6 — Parallel work and worktrees

<a id="56--dynamic-workflows-when-claude-writes-its-own-workflow--opus-48-feature"></a>

Two researchers can report separately. If both edit the Taipei guide, give each a **Worktree** for a separate copy. Compare drafts and decide what to keep.

<details markdown="1">
<summary>Expand 5.6: Subagents, agent view, agent teams, Dynamic workflows, Worktrees, and /batch</summary>

<div align="center" markdown="1">

| Approach | Who coordinates | Best for | Current status/boundary |
|:---|:---|:---|:---|
| Subagent | Main conversation | Looking things up separately, or one specialist job | Sends its result back to the same conversation |
| Agent view | You | Watching several conversations running in the background | Research preview |
| Agent teams | A lead and teammates | Assistants that share a task list and message each other | Experimental, off by default |
| [**Dynamic workflows**](https://code.claude.com/docs/en/workflows) | A script | Wide checks, large rewrites, cross-checked research | You can read the script and run it again. It uses more of your quota |
| Worktree | Git and you | Changing files separately in one project | Only separates files. It doesn’t handle messages between assistants |
| `/batch` | Claude plans, then delegates | 5–30 repeated changes that can be split up | Each assistant changes only its own part. Check every part afterward |

</div>

When you use Subagents or a team, agree on who will edit which files. If several assistants need to edit the same file, you can give each a Worktree with its own copy. Agent teams don’t create a Worktree for each teammate automatically.

**Dynamic workflows** write “what to do next” into a JavaScript script, whichever Claude model you use. Use `/workflows` to see progress. They work with paid plans, the Anthropic API, Amazon Bedrock, Google Cloud Agent Platform and Microsoft Foundry. On Pro, turn them on in `/config` first.

</details>

#### Optional: Let AI review a change

Asking another assistant to read your latest change and look for mistakes is called an **agent review**. For how to practice, and which assistants have a command for it, see the [second page B and C share](../stages/review-and-trim.en.md#review).

[Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) can also fix and approve. **PR Steward (Beta)** may push fixes. **Claude Approvals (Beta)** approves or asks a person. Repository rules and permissions decide what can merge.

<small>Claude Ship checked · 2026-12-03 UTC</small>

### 5.7 — Dissecting the agent loop

<a id="57--dissecting-claude-code-source-reference-harness-implementation-track-b-must-read"></a>
<a id="57--dissecting-claude-code-source-reference-harness-implementation--a-must-read-for-track-b"></a>

The first guide lacks opening hours, so the assistant checks the second. Acting, checking the result and deciding what comes next form the **agent loop**. If neither lists hours, stop and mark them “unconfirmed.”

<details markdown="1">
<summary>Expand 5.7: official agent-loop reading exercise</summary>

First read [How the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop), then answer:

1. What goes into the context before it’s sent to the model?
2. After the model asks for a tool, who checks permissions?
3. How does a tool’s result get back into the next turn?
4. How does the loop stop on success, an error, a refusal or a limit?
5. Where in the loop do Hooks, MCP, Skills and Subagents come in?

Draw your answers as six boxes joined by arrows. Compare them with the [ReAct loop in C1](../stages/03-tool-use-and-hello-agent.en.md), and write 100–150 words on the extra controls it has.

You can also read `anthropics/claude-agent-sdk-python` to see how it sends messages, sets options and handles errors. It’s only a kit for calling Claude Code and doesn’t hold the full Claude Code source. Not finding the whole loop there is normal.

</details>

### 5.8 — Claude Agent SDK (optional)

<a id="58--sdk-take-claude-code-apart-and-rebuild-it-your-way-track-b-optional-production-only"></a>

To check a guide now and then, the terminal is enough. To let classmates click “Check guide” on a website, call the assistant with the **Claude Agent SDK**.

<details markdown="1">
<summary>Expand 5.8: Python quickstart, providers, and safe hosting</summary>

Situations that need the SDK:

- Your users won’t open a terminal, and you want an agent inside your own app.
- You need schedules, records, usage limits or many users sharing it.
- Your service must decide which tools it can use, how conversations are kept and what format results come back in.

```python
import asyncio
from claude_agent_sdk import AssistantMessage, ClaudeAgentOptions, TextBlock, query


async def main() -> None:
    options = ClaudeAgentOptions(allowed_tools=["Read", "Glob"])
    async for message in query(prompt="Summarize this project without editing files.", options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text)


asyncio.run(main())
```

In this example, `allowed_tools` pre-approves `Read` and `Glob`. Other tools can still be available. Configure the tool list and file permissions separately.

The Python package is `claude-agent-sdk`. The TypeScript one is `@anthropic-ai/claude-agent-sdk`. The old name was `claude-code-sdk`. It works with the Anthropic API, and also with Bedrock, Claude Platform on AWS, Google Cloud Agent Platform (formerly Vertex AI) and Foundry.

The SDK runs commands and keeps conversation state, so it isn’t like an API that only returns text. Before going live, keep it in a container or sandbox, limit its network access and usage, store keys separately, keep records and have a person approve important actions. See [Hosting](https://code.claude.com/docs/en/agent-sdk/hosting) and the official [Secure deployment](https://code.claude.com/docs/en/agent-sdk/secure-deployment) guide.

</details>

## Leave your computer and follow along on your phone

Don’t approve what you can’t read clearly on a small screen. Decide back at your computer. The same goes for merging a PR.

<a id="from-your-phone"></a>
<details markdown="1">
<summary>Want to follow along from your phone?</summary>

You can leave your desk while the assistant works. From your phone, check its progress, add a message, or decide whether it may run something.

- **Claude Code** — Type `/remote-control` inside a Claude Code session and scan the QR code with the Claude app. It needs a paid plan; an API key alone won’t work. [Official guide](https://code.claude.com/docs/en/remote-control)
- **Codex** — In the ChatGPT desktop app, open **Settings → Connections → Control this Mac or PC** and scan the QR code with your phone. The official steps cover ChatGPT for iOS. [Official guide](https://learn.chatgpt.com/docs/mobile)
- **Antigravity** — In the desktop app, turn it on under **Settings → Environments → Remote Control** and scan the QR code with the phone app. In the CLI, type `/remote-control`, open the link it prints on your phone and keep the terminal window open. Sign in to the same Google Account on both. The phone app isn’t available in the European Economic Area, the UK or Switzerland. [Setup steps](https://antigravity.google/docs/remote-control/) · [Where it’s available](https://antigravity.google/docs/mobile/overview/)

**Keep your computer on and online.** All three do the work on your computer, so it stops when the computer sleeps. If you want to turn the computer off, use their cloud versions instead. The work then runs on the vendor’s machines. On a company account, an admin may need to turn this on first.

<small>Official docs checked · 2026-12-26 UTC · not run</small>

</details>

<a id="projects"></a>
## 🎯 Curated projects and learning resources

Five stars means try it first. For MCP and plugin projects that connect tools, see [B3](../stages/05-claude-code-ecosystem.en.md#projects).

An assistant gave you a temperature without checking? Read the <code>description</code> in [`SKILL.md`](../examples/stage-5/tool-calling-tutor/translations/SKILL.en.md). Could this Skill help? Follow [`tool-calling-tutor`](../examples/stage-5/tool-calling-tutor/README.en.md) ⭐⭐⭐⭐⭐ and try it once.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Selected projects and learning resources" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">Topic</th><th scope="col">Resource</th><th scope="col">Rating</th><th scope="col">Who it is for / what to read</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Claude Code fundamentals</th><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>See new releases, known issues and current features.</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/overview">Official Claude Code documentation</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Check here first for settings, permissions or commands.</td></tr>
<tr><td><a href="https://github.com/hesreallyhim/awesome-claude-code">awesome-claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>What the community built. Do the official quickstart first.</td></tr>
<tr><td><a href="https://github.com/KimYx0207/AI-Coding-Guide-Zh">AI-Coding-Guide-Zh</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>A step-by-step guide in Simplified Chinese.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">Skills</th><td><a href="https://github.com/anthropics/skills">anthropics/skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Official templates, the spec and document Skills. Read before writing your own.</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>See how Claude Code supports Skills today.</td></tr>
<tr><td><a href="https://github.com/mattpocock/skills">mattpocock/skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>See how short Skills for a single task are written.</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>See how Skills for testing, debugging and planning fit together.</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>See how Skills and Subagents share work. Don’t copy its permissions.</td></tr>
<tr><td><a href="https://github.com/travisvn/awesome-claude-skills">awesome-claude-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Find community Skills. Read each before installing.</td></tr>
<tr><td><a href="https://github.com/VoltAgent/claude-code-skills">claude-code-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>See which assistants run the same Skills.</td></tr>
<tr><td><a href="https://github.com/alirezarezvani/claude-skills">claude-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Examples for different jobs. Not an official standard.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Subagents</th><td><a href="https://github.com/anthropics/claude-cookbooks">claude-cookbooks</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Official notebooks on tool use and splitting work between agents.</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>See how many agents are named and divided. Start with a few files.</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>See when to use a Skill and when to hand work to another assistant.</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-plugins-official">claude-plugins-official</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>See how a Plugin packages agents.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Agent loop / SDK</th><td><a href="https://github.com/anthropics/claude-agent-sdk-python">claude-agent-sdk-python</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Calls Claude Code from Python. It doesn’t hold the full Claude Code source.</td></tr>
<tr><td><a href="https://github.com/ZhangHanDong/harness-engineering-from-cc-to-ai-coding">harness-engineering-from-cc-to-ai-coding</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Explains harnesses in Chinese. Check its facts against the official docs.</td></tr>
<tr><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>For going deeper: evaluation, memory and monitoring.</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>See how real agent files spell out the job and the permissions.</td></tr>
</tbody>
</table>
</div>

<small>Data verification: 2026-12-16 UTC</small>
