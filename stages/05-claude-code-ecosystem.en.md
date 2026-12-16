# Stage 5 — Claude Code Ecosystem ⭐⭐

> [Traditional Chinese](./05-claude-code-ecosystem.md) | [Simplified Chinese](./05-claude-code-ecosystem.zh-Hans.md) | **English**

<!-- freshness: canonical=stages/05-claude-code-ecosystem.md; verified_on=2026-12-16; scope=claude-code,mcp,skills,plugins,subagents,workflows,agent-sdk,security; max_age_days=90 -->

“I’m making scrambled eggs with tomatoes. I have eggs. What should I buy?”

Give **Claude Code** the two-ingredient recipe and tell it you have eggs. It can spot what’s missing. Tomatoes!

Whatever the dish, the steps are the same. Read the recipe, check what you have at home, then list what you need to buy. Save those steps as a **Skill** so the assistant can follow them next time.

You can check a project’s `README.md` the same way. List what a newcomer needs to know, then check each item against the instructions. We left out a step. Can your assistant spot where someone would get stuck?

## 📌 Learning goals

- Separate standing rules from steps for one task.
- Check a missing step against the original text.
- Distinguish a logged write request from a successful write.
- Decide when to connect a service or split up the work.

## 🧩 Meet the core terms first

<a id="stage5-terms"></a>

Start with three rows. Return for more when you need extra tools or help.

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">Question</th><th scope="col" nowrap="nowrap">Core term</th><th scope="col" nowrap="nowrap">Meaning</th><th scope="col" nowrap="nowrap">In this chapter</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Start here</th><td><a id="claude-code"></a><strong>Claude Code</strong></td><td>A terminal assistant that reads files, edits them and runs commands.</td><td>Have it read one practice file.</td></tr>
<tr><td><a id="claudemd"></a><strong>CLAUDE.md</strong></td><td>Standing project instructions, like a note on your desk.</td><td>Write “Report only.” Restrict write access too.</td></tr>
<tr><td><a id="skill-skillmd"></a><strong>Skill (SKILL.md)</strong></td><td>Steps saved in <code>SKILL.md</code> for reuse.</td><td>Save a checklist for reviewing guides.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Add tools</th><td><a id="mcp-model-context-protocol"></a><strong>MCP (Model Context Protocol)</strong></td><td>A standard connection to tools and data, like a socket.</td><td>Local files need no extra service.</td></tr>
<tr><td><a id="hook"></a><strong>Hook</strong></td><td>Code triggered by an event, like a doorbell.</td><td>Here it logs requests to write or edit files.</td></tr>
<tr><td><a id="plugin-and-marketplace"></a><strong>Plugin and Marketplace</strong></td><td>Plugins bundle tools and skills. A marketplace lists plugins.</td><td>For one skill, just share its file.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Share work</th><td><a id="subagent"></a><strong>Subagent</strong></td><td>A helper with its own conversation.</td><td>Ask it to search documents and return page numbers with reasons.</td></tr>
<tr><td><a id="worktree"></a><strong>Worktree</strong></td><td>A second working directory for one Git project, like another desk.</td><td>Edit separate copies. Compare before merging.</td></tr>
<tr><td><a id="claude-agent-sdk"></a><strong>Claude Agent SDK</strong></td><td>A software development kit for calling the assistant from code.</td><td>Use it for a “Check guide” button on a website.</td></tr>
</tbody>
</table>
</div>

![The top row covers project rules (CLAUDE.md), reusable steps (Skill), external data (MCP) and event checks (Hook). The bottom row covers delegation (Subagent), separate files (Worktree), packaging (Plugin) and app integration (Agent SDK).](../resources/diagrams/claude-code-extension-map.en.png)

## Choose the right component with one table

<a id="-7-layer-architecture-map-read-this-first-then-51-57"></a>

<div class="reader-table-picker" align="center" markdown="1">

| Need | Start with | Next step |
|:---|:---|:---|
| Review one guide | Ask “What’s missing for beginners?” | No setup |
| Preserve the original | Add a rule to `CLAUDE.md` | Restrict writes |
| Repeat four checks | Save a Skill | Run it on demand |
| Track write requests | Log them with a Hook | Check the file too |

</div>

> Claude Code, OpenCode and Pi help write code. OpenRouter routes requests. Ollama runs models locally. See [Track A1](../tracks/cli/A1-cli-intro.en.md).

## 🚪 Entry requirements and reading paths

- **Track A · Use an assistant** — Can a classmate repeat your [A2](../tracks/cli/A2-cli-workflow.en.md#cli-6) handout link check? Read items 1 and 3, try [Exercises 1–3](#track-a-practice), then read [5.1–5.4](#track-a-start). Pass the [self-check](#track-a-check) before [A3](../tracks/cli/A3-cli-production.en.md).
- **Track B · Build an assistant** — After the [Stage 3](03-tool-use-and-hello-agent.en.md) weather lookup and [Stage 4](04-agent-frameworks.en.md) travel guide, go to [5.5](#track-b-start) for help with research. Read through 5.7. Add 5.8 for apps.

<details markdown="1">
<summary>⏱ Before you begin: time, environment, authentication, and cost</summary>

- **Time:** The main path takes about 6–10 hours; completing every optional item and project takes about 15–25 hours.
- **Environment:** Git, a terminal, and a practice repository without sensitive data.
- **Authentication** supports a Claude account or the Anthropic API. Cloud options include Amazon Bedrock, Claude Platform on AWS, Google Cloud Agent Platform (formerly Vertex AI) and Microsoft Foundry.
- **Cost** depends on usage. Start with file and configuration checks that need no model calls. Once you open Claude Code, check usage with `/usage` (alias `/cost`).
- **Safety:** For the first pass, use only a demo repository, read-only MCP, and least privilege. Do not put production tokens, SSH keys, or real customer data into practice work.

</details>

## 📚 Required reading

Start a session with the [quickstart](https://code.claude.com/docs/en/quickstart), then [write project rules](https://code.claude.com/docs/en/memory). Use the rest as needed.

1. [Claude Code quickstart](https://code.claude.com/docs/en/quickstart) — installation and your first session.
2. [Extend Claude Code](https://code.claude.com/docs/en/features-overview) — one official table distinguishing CLAUDE.md, Skills, MCP, Hooks, Plugins, and Subagents.
3. [How Claude remembers your project](https://code.claude.com/docs/en/memory) — the boundaries among `CLAUDE.md`, Rules, and auto memory.
4. [Skills](https://code.claude.com/docs/en/skills) — the older `.claude/commands/` remains compatible; new instruction starts with `SKILL.md`.
5. [MCP specification](https://modelcontextprotocol.io/specification) — check the dated revision when consulting the protocol.
6. [Hooks reference](https://code.claude.com/docs/en/hooks) — events, input/output, and blocking rules.
7. [Plugins](https://code.claude.com/docs/en/plugins) — packaging and sharing extensions.
8. [Subagents](https://code.claude.com/docs/en/sub-agents), [parallel agents](https://code.claude.com/docs/en/agents), and [Dynamic workflows](https://code.claude.com/docs/en/workflows) — isolation, collaboration, and large-scale scripted orchestration.
9. [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) — read only when you need to embed it in a program.

<a id="track-a-practice"></a>

## 🛠 Hands-on exercises

Save these lines as `README.md` in an empty folder with no personal data. A **README** shows newcomers how to use a project.

```text
Purpose: List missing ingredients for scrambled eggs with tomatoes.
Installation: Install Python 3. No other packages needed.
License: https://opensource.org/license/mit
```

Which command starts it? We left out the example. Check only the text. No need to install or run anything.

Try it by hand first. Check costs before using a model. Keep Exercises 1–3 in this folder.

### Exercise 1: Write a minimal project rulebook

Save these rules as `CLAUDE.md` beside the README.

```text
Purpose: Review README.md for a first-time user.
Do not: Never edit files or run examples during the review.
Verify: Check purpose, installation steps, a runnable example and a license link.
Deliver: List only missing items and say which lines you checked.
```

Open Claude Code here. Ask “Which four items will you check? What must you avoid?” Verify the answer and check that the file hasn’t changed.

<details markdown="1">
<summary>Expand Exercise 1 steps and checks</summary>

Keep `README.md` and `CLAUDE.md` in the same folder. If Claude gets the rules wrong, use `/memory` to check which file it loaded.

Try to keep `CLAUDE.md` under 200 lines. You can organize rules in separate files and import them with `@path`. Claude still loads the imported text into the conversation. To load a rule only when working with matching files, put it in `.claude/rules/` and set `paths` in the configuration at the top of the file (the frontmatter).

</details>

### Exercise 2: Turn a repeated workflow into a Skill

Save the four checks in `.claude/skills/readme-check/SKILL.md`. Create the folder in PowerShell. Expand below for the file and macOS/Linux command.

```powershell
New-Item -ItemType Directory -Force .claude\skills\readme-check
```

Run `/readme-check` in Claude Code. Only the example should be missing. If everything passes, ask which line shows the command to run.

<details markdown="1">
<summary>Expand Exercise 2 steps, macOS/Linux command, and example</summary>

Create `.claude/skills/readme-check/SKILL.md`:

```markdown
---
name: readme-check
description: Check a README for a clear purpose, install steps, one example, and a license link. Use when the user asks to review README onboarding.
disable-model-invocation: true
---

1. Read the README without changing it.
2. Check: purpose, install steps, one runnable example, license link.
3. Cite the lines that cover each item. Flag missing items without inventing line numbers. Return PASS only if all four are present.
```

macOS/Linux:

```bash
mkdir -p .claude/skills/readme-check
```

Check the YAML settings at the top of the file (the frontmatter), then type `/readme-check` in Claude Code. With `disable-model-invocation: true`, only you can start the Skill. That gives you control over when it runs, especially useful if a task changes files or affects an external service.

Want to try a working Skill? If your Stage 3 model answers the weather question without calling the tool, follow the [tool-calling tutor’s installation steps](../examples/stage-5/tool-calling-tutor/README.en.md) and try it.

</details>

<a id="exercise-3-add-a-read-only-hook"></a>

### Exercise 3: Add an observation-only, non-blocking Hook

So far, Claude hasn’t needed to write files. Log edit and write requests before a tool runs (`PreToolUse`). Create the folder in PowerShell and follow the setup below.

```powershell
New-Item -ItemType Directory -Force .claude/hooks
```

Send a test event, then ask Claude to create `hook-demo.txt` with `Write`. Expect two new entries. The Hook neither approves nor blocks writes. Open `hook-demo.txt` to check its contents. If access is denied, keep your current permissions.

<details markdown="1">
<summary>Expand Exercise 3: copy the Hook, configuration, and verification steps</summary>

On macOS or Linux, run `mkdir -p .claude/hooks` first. The commands below require Python 3.

Save this as `.claude/hooks/log-tool.py`:

```python
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


event = json.load(sys.stdin)
record = {
    "checked_at": datetime.now(timezone.utc).isoformat(),
    "hook_event_name": event.get("hook_event_name"),
    "tool_name": event.get("tool_name"),
}
log_path = Path(__file__).with_name("events.jsonl")
with log_path.open("a", encoding="utf-8") as handle:
    handle.write(json.dumps(record, ensure_ascii=False) + "\n")
```

If the demo repository does not yet have `.claude/settings.json`, create it:

The settings below use `python` on Windows. On macOS or Linux, check `python3 --version` and set `"command": "python3"` in the JSON.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python",
            "args": [
              "${CLAUDE_PROJECT_DIR}/.claude/hooks/log-tool.py"
            ]
          }
        ]
      }
    ]
  }
}
```

If the file already exists, add only `PreToolUse` to its existing `hooks`; do not overwrite other settings. Add `.claude/hooks/events.jsonl` to `.gitignore` so local operation logs are not committed.

Test the script with fake data first:

```powershell
'{"hook_event_name":"PreToolUse","tool_name":"Write"}' | python .claude/hooks/log-tool.py
Get-Content .claude/hooks/events.jsonl
```

On macOS or Linux, use

```bash
echo '{"hook_event_name":"PreToolUse","tool_name":"Write"}' | python3 .claude/hooks/log-tool.py
cat .claude/hooks/events.jsonl
```

Check the loaded settings with `/hooks`. Ask Claude to “Use only Write to create hook-demo.txt containing OK.” If the tool is denied, keep your permissions in place. Compare the log with what is on disk.

- A Hook can be a shell command, HTTP endpoint, prompt, agent, or MCP tool; not every event supports every handler type.
- Exit code `2` from `PreToolUse` can block a tool call, but exit code `2` does not have the same effect for every event; consult the official event matrix.
- This example records only the event and tool names, not full prompts, tool input, tokens, or secret values; exit code `0` means it does not block.
- Success condition: both the fake-data test and one real `Write` add a line, and the log contains neither a prompt nor file contents.

</details>

**Track A** continues at [5.1–5.4](#track-a-start). Exercises 4 and 5 are optional.

### Exercise 4: Connect a restricted MCP server

You can save this exercise for A3. If the guide moves, which folders can the file service read? Can it write? Other tools have separate permissions.

```text
I want to connect a filesystem MCP server. First explain which directory it will see, which tools it has, and how to remove it; then wait for my approval. Do not install it directly.
```

<details markdown="1">
<summary>Expand Exercise 4 and the MCP 2026 note</summary>

1. Create a directory containing only fake data.
2. Follow the [Claude Code MCP documentation](https://code.claude.com/docs/en/mcp). Limit folders and writes separately with [A3’s file test](../tracks/cli/A3-cli-production.en.md#cli-9).
3. List the tools first, then read one fake file, and finally remove the server.
4. Success condition: reading the specified directory succeeds; requesting a path outside it fails.

MCP has three core abstractions: **Tools** are actions the model can call, **Resources** are readable data, and **Prompts** are prompt templates supplied by a server. Most beginner servers start with Tools.

The `2026-07-28` specification makes the core stateless request/response, removes `initialize`/`notifications/initialized` and `Mcp-Session-Id`, and uses MRTR for multi-turn requests that need more information. This migration detail is primarily for SDK/server authors; readers connecting an existing server should first confirm that its host and server support the same version.

</details>

### Exercise 5: Use a Subagent for a read-only check

Check one guide yourself. For many guides, delegate the search for test instructions. Check whether `Explore` is available and inspect its tools. For just search and read access, try `docs-finder` below.

```text
Ask the configured read-only assistant to find instructions for running tests.
Give up to three paths with reasons. Say if none match. Do not edit files or run commands.
```

Check each file. Searching just our three-line `README.md` should return no test instructions.

<details markdown="1">
<summary>Expand Exercise 5 and the custom Subagent example</summary>

The primary built-in Claude Code Subagents are `Explore`, `Plan`, and `general-purpose`. Other names may come from a plugin, organization setting, or your own `.claude/agents/<name>.md`; do not assume every machine has them.

For a custom assistant, save this as `.claude/agents/docs-finder.md` and start a new session. Check its tools and file access before delegating.

```markdown
---
name: docs-finder
description: Find documentation related to a named feature and return file paths. Use for read-only documentation discovery.
tools: Read, Glob, Grep
model: haiku
---

Search only. Return up to three file paths with one-sentence reasons. If none match, say so. Do not edit files or run shell commands.
```

Claude Code uses the `Agent` tool to delegate a task to a Subagent. Each Subagent has its own conversation context and permission settings, so include the task and all the background it needs in your instructions. It sends a summary back to the main conversation. Keep simple questions and tasks that need frequent discussion or much of the conversation history in the main chat.

</details>

## See how 5.1–5.7 fit together

The arrows show how data moves. You can ignore installation order here. Start at the **Agent loop** and follow the two green arrows. The assistant requests external data through MCP, reads the result and decides whether to continue. The Hook at the lower left can log the request. To check whether a file changed, compare its contents.

![Claude Code 5.1–5.7 relationship map: CLAUDE.md and Skills supply context, the Agent loop uses external tools through MCP, Hooks check matching events, Subagents and Worktrees isolate context and files respectively, and Plugins only package extensions](../resources/diagrams/claude-code-system-flow.en.png)

<a id="track-a-start"></a>

## 5.1 — Claude Code fundamentals

<a id="51--claude-code-basics"></a>
<a id="-claudemd-design-prompts-using-the-5-principles"></a>

Back to your A2 handout. Write “Report broken links only. Leave the handout alone” in `CLAUDE.md`. To prevent edits, restrict write access in the tool settings.

<details markdown="1">
<summary>Expand 5.1: installation, CLAUDE.md, the Skills compatibility layer, and configuration locations</summary>

You can use Claude Code in the CLI, Desktop, VS Code, or JetBrains. Permissions, sandbox settings, Hooks, and your organization’s policies limit which files it can access and which tools it can use. Even when it can run shell commands, give it only the permissions the task requires.

<div align="center" markdown="1">

| Scope | Common location | What belongs there |
|:---|:---|:---|
| Managed | Operating-system managed path | Organization policy |
| User | `~/.claude/CLAUDE.md` | Personal cross-project preferences |
| Project | `./CLAUDE.md` or `./.claude/CLAUDE.md` | Team-shared rules |
| Local | `./CLAUDE.local.md` | Local configuration not committed to Git |

</div>

`.claude/rules/*.md` can be loaded later based on `paths`. `.claude/skills/<name>/SKILL.md` is knowledge or a workflow loaded on demand. The old `.claude/commands/*.md` can still create slash commands, but new material should teach Skills first.

Refer to the current [Commands reference](https://code.claude.com/docs/en/commands) for common entry points. At first, remember only `/help`, `/model`, `/permissions`, `/memory`, `/agents`, and `/usage`; features change, so do not treat a fixed “top ten commands” list as a lasting standard.

</details>

## 5.2 — MCP (Model Context Protocol) fundamentals

<a id="52--mcp-model-context-protocol--foundation"></a>

**Tool Use** lets the assistant act. A built-in tool can check local links. Consider MCP as a shared adapter when files live in another service.

**Five questions before connecting MCP**

1. **What can it read or change?** Start with only the read-only tools you need.
2. **Who gets which key?** Check the credential your app uses to connect to the MCP server and the separate credentials the server uses for other services. Give each only the permissions it needs.
3. **What stops it before it acts?** In your AI app, check that sending, writing, or deleting asks a person first. A prompt alone cannot enforce the pause.
4. **Where does it run and where does data go?** Check which files it sees and which services it sends data to.
5. **How do I turn it off?** Find where to disable the tool, revoke credentials, and remove the configuration.

See [Agent Safety Basics](../resources/agent-security.en.md) and [MCP Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

<details markdown="1">
<summary>Expand 5.2: Tools, Resources, Prompts, versions, and safety</summary>

- **Tool Use:** the model proposes a structured call, and your program or host executes it.
- **MCP:** a cross-host protocol for exchanging tools, data, and prompts.
- **Skill:** teaches an agent when and how to use a capability; it does not create an external connection by itself.
- **Plugin:** packages and shares Skills, Hooks, Subagents, MCP configuration, and more.

The official [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) repository contains reference implementations; it is not a guarantee that a server is production-ready. Before connecting a third-party server, inspect its source, permissions, data flow, and removal procedure. Tool results are also untrusted input and must not be treated directly as high-privilege instructions.

`2026-07-28` is the currently verified formal specification revision. It uses a stateless core, header routing, MRTR, and an extensions framework; older capabilities have a deprecation window of at least 12 months. Do not paste 2025 initialization flows directly into a new server.

</details>

## 5.3 — Skills: on-demand procedure cards

<a id="53--skills-claude-codes-behavior-layer--the-most-critical-layer-of-the-claude-code-ecosystem"></a>
<a id="-skillmd-design-prompts-including-skill-creator-as-the-alternative"></a>

Read the [tool-calling tutor’s README](../examples/stage-5/tool-calling-tutor/README.en.md) first. You can skip installation for now. Open `SKILL.md` and look for when to use the Skill. If the model guesses the temperature in Taipei without checking the weather, ask the tutor to help you find out why. Skip it if you’re just fixing a typo. For your own handout Skill, write one example of when to use it and one of when to skip it.

**Before adding someone else's Skill**, open its `SKILL.md` and any bundled scripts. Check what it asks AI to do, what permissions it needs, and whether any step sends data out. Try it with sample data in a test environment without private files or production accounts.

<details markdown="1">
<summary>Expand 5.3: frontmatter, loading, prompt design, and evaluation</summary>

A Skill’s description is like the title of an index card: state “when to use it,” not merely an attractive feature description. The Skill body loads on demand by default; supporting files can go in `references/`, `scripts/`, and other directories.

- `disable-model-invocation: true`: only a user can invoke it proactively; suitable for deployment, commits, or workflows that have external side effects.
- `user-invocable: false`: it does not appear as a user slash command, but Claude can still use it in an appropriate situation.

An audit prompt you can copy directly:

```text
Please inspect this SKILL.md:
1. Does its description clearly state “when to use” and “when not to use” it?
2. Does the main file contain only the necessary workflow, with details moved to references/?
3. Does every step have a verifiable success condition?
4. Do workflows with side effects prevent automatic model invocation?
5. Do relative links, scripts, and examples really exist?
For each item, reply PASS/FAIL, the evidence location, and the smallest fix; do not overwrite the file directly.
```

Current Skills follow the open Agent Skills standard; Claude Code additionally provides invocation control, Subagent execution, and dynamic context. The core content can be shared across tools, but directory layouts, frontmatter, permissions, and tool names must be verified separately.

</details>

## 5.4 — Plugins and Marketplaces

<a id="54--plugins--marketplaces"></a>

Share a single Skill with instructions. To share several Skills and tools, bundle them in a **Plugin**. A **Marketplace** lists the bundles.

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

Follow the actual schema in the [Plugins reference](https://code.claude.com/docs/en/plugins-reference); current components can also include LSP servers and monitors. Do not treat this minimal teaching tree as the complete schema.

Adding a Marketplace only makes Plugins visible in a directory; it does not install all of them. Before installing, inspect the repository, publisher, permissions, Hooks, MCP servers, license, and update path. Refer to the official configuration documentation for precedence and consent rules among managed, project, and local settings.

</details>

**Track A** readers can [check their progress](#track-a-check) here. Read 5.5–5.8 as needed.

<a id="track-b-start"></a>

## 5.5 — Subagents: isolate the bulky work

<a id="55--subagents-claude-codes-native-multi-agent-mechanism--2025-new-feature"></a>
<a id="which-subagents-can-you-dispatch"></a>

**From Stage 4?** Keep drafting the Taipei guide while a second assistant checks facts. That helper is a **Subagent**. See the [core terms](#stage5-terms) for other tools.

Specify sources, output and when to stop. Try “Read only these two attraction guides. List opening hours with sources. If missing, stop. Don’t guess or publish.”

### Three Checks Before Dispatching a Subagent

<a id="subagent-preflight-checks"></a>

Writing “read only, do not send email” in the prompt is only a reminder; it does not block any action. Set the allowed tools and the turn limit in the configuration. Check that both limits apply. Check these three things before dispatching:

1. **Tools**: Without a `tools` field, the Subagent inherits the tools available to the main conversation, including writing files and running commands. List only the tools the task needs.
2. **Permission mode**: When the main conversation runs in `bypassPermissions`, `acceptEdits`, or auto mode, the Subagent uses the same mode. Claude Code ignores the `permissionMode` the Subagent sets for itself.
3. **Turn limit**: Use `maxTurns` to cap how many turns it can run. It stops when it reaches that limit. Claude Code v2.1.246 and later mark the returned result as partial. Check how far the task got before you take over.

Giving it only read tools is not the same as being safe. `Read`, `Grep`, and `Glob` can still read project files unrelated to the task, such as `.env`. Limiting what it can read takes permission rules or a sandbox; compare the [Stage 7 Harness checklist](07-multi-agent-production.en.md#the-8-core-components-of-a-harness).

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
- When the main conversation is in `default` or `dontAsk` mode, a Subagent’s own `bypassPermissions` setting does not take effect. This applies from v2.1.267.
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
| Context | Usually loaded in the current conversation; can also be configured to fork | A new independent context by default |
| Result | Changes how Claude handles a task | Returns a result or summary |
| Best for | Rules, reference material, fixed workflows | Large searches, parallel analysis, specialist workers |

</div>

A custom Subagent’s `description` is a routing hint, not a code-level `if`. Make the prompt self-contained: state the task, scope, tools, output, and stopping condition. Tools and the turn limit also belong in the configuration; see the three checks above. The current official configuration also supports `skills`, `mcpServers`, permissions, hooks, and settings such as `isolation: worktree`; add them only when truly needed.

More agents increase token use, latency, and integration work. Do not claim a fixed multiplier; measure with your task, model, and usage records.

Fifteen advanced, reusable recipes: [`resources/subagent-cookbook.en.md`](../resources/subagent-cookbook.en.md). Composition and debugging: [`resources/subagent-advanced.en.md`](../resources/subagent-advanced.en.md).

</details>

## 5.6 — Parallel work and Worktrees

<a id="56--dynamic-workflows-when-claude-writes-its-own-workflow--opus-48-feature"></a>

Two researchers can report separately. If both edit the Taipei guide, give each a **Worktree** for a separate copy. Compare drafts and decide what to keep.

<details markdown="1">
<summary>Expand 5.6: Subagents, agent view, agent teams, Dynamic workflows, Worktrees, and /batch</summary>

<div align="center" markdown="1">

| Approach | Who coordinates | Best for | Current status/boundary |
|:---|:---|:---|:---|
| Subagent | Main conversation | Isolated search or specialist task | Returns results in the same session |
| Agent view | User | Monitoring multiple independent background sessions | Research preview |
| Agent teams | Lead and teammates | Workers need to share tasks and message one another | Experimental, disabled by default |
| [**Dynamic workflows**](https://code.claude.com/docs/en/workflows) | Coordinator script/runtime | Large audits, migrations, or cross-checked research | Readable, rerunnable JavaScript orchestration; uses extra tokens |
| Worktree | Git/user | Isolating file changes in the same repository | Does not coordinate agent communication |
| `/batch` | Claude plans, then delegates | 5–30 separable mechanical changes | Each worker needs its own scope and review |

</div>

When you use Subagents or a team, agree on who will edit which files. If several assistants need to edit the same file, you can give each a Worktree with its own copy. Agent teams don’t create a Worktree for each teammate automatically.

**Dynamic workflows** put the plan in a readable JavaScript script, not in a particular Claude model; use `/workflows` to see progress. Current official documentation lists access through paid plans, the API, Bedrock, Google Cloud Agent Platform, and Foundry without stating one general minimum version. On Pro, enable them from their row in `/config`.

</details>

### Optional: Let AI review a change

**Agent-assisted review** asks a separate AI helper to read a change and point to possible problems. Think of a classmate checking your work. Try the suggestion on a small example before a person decides whether to accept it.

Anthropic's [Code Review](https://code.claude.com/docs/en/code-review) reads a GitHub PR diff and related code and leaves findings. [REVIEW.md](https://code.claude.com/docs/en/code-review-customize) states what to check. CI or a person still runs the tests.

[Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) brings review, fixes and approval together.

- **Code Review** is generally available. It finds issues and provides evidence.
- **PR Steward (Beta)** responds to CI failures, merge conflicts, or review feedback and may push fixes.
- **Claude Approvals (Beta)** approves or hands off to a person under team policy. Repository rules and permissions control merging.

Start with read-only review. Ask for one verifiable finding and check it yourself. The hosted service requires GitHub and an eligible Claude plan. See the official docs for usage charges.

<small>2026-12-03 UTC</small>

## 5.7 — Dissecting the agent loop

<a id="57--dissecting-claude-code-source-reference-harness-implementation-track-b-must-read"></a>
<a id="57--dissecting-claude-code-source-reference-harness-implementation--a-must-read-for-track-b"></a>

The first guide lacks opening hours, so the assistant checks the second. Acting, checking the result and deciding what comes next form the **agent loop**. If neither lists hours, stop and mark them “unconfirmed.”

<details markdown="1">
<summary>Expand 5.7: official agent-loop reading exercise</summary>

First read [How the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop), then answer:

1. What data enters the context before it is sent to the model?
2. After the model proposes a tool call, who checks permissions?
3. How does a tool result return to the next turn?
4. How does the loop stop on success, error, refusal, or a reached limit?
5. Where do Hooks, MCP, Skills, and Subagents fit into the loop?

Draw the answers as a six-box arrow diagram, then compare it in 100–150 words with the minimal ReAct loop in [Stage 3](03-tool-use-and-hello-agent.en.md), explaining which control boundaries are added.

`anthropics/claude-agent-sdk-python` is useful reading, but it is an SDK client/wrapper, not the complete Claude Code runtime source. You can inspect its message types, transport, query options, and error handling; do not conclude you missed something when `_internal/client.py` does not contain a complete LLM loop.

</details>

## 5.8 — Claude Agent SDK (optional)

<a id="58--sdk-take-claude-code-apart-and-rebuild-it-your-way-track-b-optional-production-only"></a>

Review an occasional guide in the terminal. To let classmates click “Check guide” on a website, call the assistant with the **Claude Agent SDK**.

<details markdown="1">
<summary>Expand 5.8: Python quickstart, providers, and safe hosting</summary>

Situations that need the SDK:

- Users will not open a terminal, and you need to put an agent in your own app.
- You need programmatic input/output, scheduling, auditing, quotas, or multi-tenancy.
- A service must control allowed tools, sessions, and result formats.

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

The package names are `claude-agent-sdk` and `@anthropic-ai/claude-agent-sdk`; the old `claude-code-sdk` name has migrated. The SDK supports the Anthropic API and has official authentication paths for Bedrock, Claude Platform on AWS, Google Cloud Agent Platform, and Foundry.

The SDK can execute commands and retain session state, so it is not an ordinary stateless text API. Before deployment, implement containers/sandboxing, network controls, credential isolation, resource limits, audit logs, and human approval. Read [Hosting](https://code.claude.com/docs/en/agent-sdk/hosting) and the secure deployment documentation first.

</details>

## 🎯 Curated projects and learning resources

On your first pass, choose only one entry that matches the exercise at hand. Five stars are this learning map’s editorial guidance, not a popularity ranking.

**Start with this chapter project:** [`tool-calling-tutor`](../examples/stage-5/tool-calling-tutor/README.en.md) ⭐⭐⭐⭐⭐ — it is a Skill example in this repository that you can follow directly. For Claude Code releases and issues, use [`anthropics/claude-code`](https://github.com/anthropics/claude-code) ⭐⭐⭐⭐⭐.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Curated projects and learning resources" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">Topic</th><th scope="col">Resource</th><th scope="col">Rating</th><th scope="col">Who it is for / what to read</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Claude Code fundamentals</th><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Follow official releases, issues, and current features.</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/overview">Official Claude Code documentation</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>The primary source for configuration, permissions, or command questions.</td></tr>
<tr><td><a href="https://github.com/hesreallyhim/awesome-claude-code">awesome-claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Explore community extensions after completing the official quickstart.</td></tr>
<tr><td><a href="https://github.com/KimYx0207/AI-Coding-Guide-Zh">AI-Coding-Guide-Zh</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>For readers who want a step-by-step Simplified Chinese guide.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">MCP</th><td><a href="https://github.com/modelcontextprotocol/servers">servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Official reference implementations; read them for the protocol, not as a production guarantee.</td></tr>
<tr><td><a href="https://github.com/modelcontextprotocol/python-sdk">python-sdk</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Write a client/server in Python; compare it with the current specification revision first.</td></tr>
<tr><td><a href="https://github.com/modelcontextprotocol/typescript-sdk">typescript-sdk</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>The official SDK for the TypeScript path.</td></tr>
<tr><td><a href="https://github.com/wong2/awesome-mcp-servers">awesome-mcp-servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Look for an existing option before writing a server; review each publisher and permission.</td></tr>
<tr><td><a href="https://github.com/punkpeye/awesome-mcp-servers">awesome-mcp-servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Use a different classification to find servers; listing is not a safety endorsement.</td></tr>
<tr><td><a href="https://github.com/github/github-mcp-server">github-mcp-server</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Study the tool and permission design of a large official MCP server.</td></tr>
<tr><td><a href="https://github.com/21st-dev/magic-mcp">magic-mcp</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>See how an assistant uses MCP to generate web components. Check the license and whether the project is still maintained.</td></tr>
<tr><td><a href="https://github.com/yamadashy/repomix">repomix</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Learn repository packaging, sensitive-data filtering, and the boundaries of MCP mode.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">Skills</th><td><a href="https://github.com/anthropics/skills">skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Official templates, specification, and document-processing Skills; read these before creating your own Skill.</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Follow Claude Code’s current support for Skills.</td></tr>
<tr><td><a href="https://github.com/mattpocock/skills">skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Observe concise, task-oriented community Skill writing.</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Learn how TDD, debugging, and planning Skills can be combined.</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>See how Skills and Subagents divide work; do not copy permissions wholesale.</td></tr>
<tr><td><a href="https://github.com/travisvn/awesome-claude-skills">awesome-claude-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>An entry point to community Skills; review each one before installation.</td></tr>
<tr><td><a href="https://github.com/VoltAgent/claude-code-skills">claude-code-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Compare the compatible scope of Agent Skills across tools.</td></tr>
<tr><td><a href="https://github.com/alirezarezvani/claude-skills">claude-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Find domain examples; treat this as a case library, not an official standard.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Plugins / Marketplaces</th><td><a href="https://github.com/anthropics/claude-plugins-official">claude-plugins-official</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>The primary official example of Plugin and Marketplace structure.</td></tr>
<tr><td><a href="https://github.com/anthropics/knowledge-work-plugins">knowledge-work-plugins</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>See how bundles for multiple domains divide work and package components.</td></tr>
<tr><td><a href="https://github.com/obra/superpowers-marketplace">superpowers-marketplace</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Learn a minimal Marketplace that only curates while Plugins live in external repositories.</td></tr>
<tr><td><a href="https://github.com/trailofbits/skills-curated">skills-curated</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Observe how a Marketplace can add human security review and trust information.</td></tr>
<tr><td><a href="https://github.com/rohitg00/awesome-claude-code-toolkit">awesome-claude-code-toolkit</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>A community entry point for agents, Skills, Hooks, and templates.</td></tr>
<tr><td><a href="https://github.com/anthropics/life-sciences">life-sciences</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Study the structure of a single-domain Marketplace; the content itself is life-science focused.</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-for-legal">claude-for-legal</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>See a large vertical suite’s Skills, Agents, MCP, and responsibility boundaries.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Subagents</th><td><a href="https://github.com/anthropics/claude-cookbooks">claude-cookbooks</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Read official tool-use and orchestration notebooks.</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Study naming and division of work across many agent definitions; begin with a small number of files.</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Compare when to use a Skill and when to isolate a worker.</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-plugins-official">claude-plugins-official</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>See how a Plugin packages Agents.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Agent loop / SDK</th><td><a href="https://github.com/anthropics/claude-agent-sdk-python">claude-agent-sdk-python</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Python SDK client, message types, and options; not the complete Claude Code runtime source.</td></tr>
<tr><td><a href="https://github.com/ZhangHanDong/harness-engineering-from-cc-to-ai-coding">harness-engineering-from-cc-to-ai-coding</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>A Chinese explanation of harnesses; verify facts against official documentation.</td></tr>
<tr><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Expand into eval, memory, observability, and runtime resources.</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Read agent definitions to see what each agent can do and how clearly its permissions are defined.</td></tr>
</tbody>
</table>
</div>

<small>Information checked: 2026-12-16 UTC</small>

<a id="-self-check-before-stage-6"></a>

<a id="track-a-check"></a>

## ✅ Self-check before your next stop

**Track A**

- [ ] I finished Exercises 1–3. I can name the missing step and explain why I checked the file after a write request.
- [ ] I can explain `CLAUDE.md`, Skills and Hooks, when to connect a service with MCP and when to share a Plugin.

Try the check in your own work in [A3](../tracks/cli/A3-cli-production.en.md).

**Track B · Travel guide**

- [ ] I can split research with Subagents and separate edits with Worktrees.
- [ ] I can show where the opening hours came from. If two guides disagree, the assistant should stop and ask someone to check.
- [ ] I can distinguish coding assistants, model routers and local model runners.
- [ ] I know when a terminal is enough and when I need an SDK.

Hundreds of guides to reread? [Stage 6 — Memory & RAG](06-memory-rag.en.md) shows you how to find relevant passages and decide what to keep.
