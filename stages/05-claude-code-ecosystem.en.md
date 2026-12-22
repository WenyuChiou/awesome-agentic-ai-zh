# B4 — Connect a tool: how can the assistant read data kept elsewhere?

> [繁體中文](./05-claude-code-ecosystem.md) | [简体中文](./05-claude-code-ecosystem.zh-Hans.md) | **English**

> [← B3 Save rules](../tracks/cli/A2-cli-workflow.en.md) · **Track B · Develop with a coding agent** · [Next: shared by B and C](harness-and-loop.en.md)

<!-- freshness: canonical=stages/05-claude-code-ecosystem.md; verified_on=2026-12-16; scope=claude-code,mcp,skills,plugins,subagents,workflows,agent-sdk,security; max_age_days=90 -->

<a id="stage-5--claude-code-ecosystem-"></a>
<a id="handout-check"></a>

Your family keeps a recipe folder with the amounts for tomato and egg stir-fry. But it isn’t in the `shopping-list` project, and a diary sits right next to it.

**Can the assistant read the recipes without getting to the diary?**

## 📌 Learning goals

- Use a read-only connection so the assistant can look things up outside the project.
- Confirm that files outside the folder can’t be read.
- Ask five questions before you connect any tool.
- Know when to use a rule, a Skill, a connection or a second assistant.

## 🚪 Entry requirements

You’ve finished [B3](../tracks/cli/A2-cli-workflow.en.md), and `shopping-list` has a rules file and `share-check`.

<a id="-entry-requirements-and-reading-paths"></a>
<details markdown="1">
<summary>What do I install? How long does it take? Does it cost anything?</summary>

- Exercise 1 takes about 40 minutes and needs [Node.js](https://nodejs.org/) 24 or later. Check your version with `node --version`.
- The connection program is free. When you ask the assistant to do something, it uses your plan’s allowance.
- Prefer not to install anything? That’s fine. Read the steps and results in exercise 1, do exercise 2, then move on.

</details>

<a id="-meet-the-core-terms-first"></a>
## 🧩 Meet three core terms first

<a id="mcpmodel-context-protocol"></a>
<a id="mcp-model-context-protocol"></a>

- **Model Context Protocol (MCP)** — A shared socket between assistants and outside tools. The standard is the same, so a different assistant can plug in too.
- **MCP server** — The small program at the other end of the plug. It decides which tools the assistant can use and which data it can reach.
- **Connector** — What chat apps usually call this kind of connection. The calendar in [A2 on Track A](../branches/for-everyday-users.en.md#agent-permissions) uses one.

## 📚 Required reading

1. [MCP docs: Connect to local servers](https://modelcontextprotocol.io/docs/develop/connect-local-servers) — how to set allowed folders.
2. [Agent Safety Basics](../resources/agent-security.en.md) — start with Human Approval, asking a person before acting.

## 🛠 Hands-on exercises

<a id="track-a-practice"></a>
<a id="connect-recipes"></a>
<a id="exercise-4-connect-a-restricted-mcp-server"></a>
### Exercise 1: Connect the family recipes, read-only

**① Get two things ready.** **Outside** `shopping-list`, for example on your desktop, create a folder named `family-recipes`. Put `tomato-egg.txt` inside.

```text
Grandma's tomato & egg
Tomatoes: 3
Eggs: 4
```

Then, **outside** `family-recipes`, create `diary.txt` with a short line, such as “This is my diary.”

```text
Desktop
├── shopping-list
├── family-recipes
│   └── tomato-egg.txt
└── diary.txt
```

Only `family-recipes` should be open. `diary.txt` must stay unreadable.

**② Understand this command.** You’ll hand it to your assistant next ([official docs](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem)).

```bash
npx -y @modelcontextprotocol/server-filesystem@2.5.0 --read-only --confine-roots "full path to the recipe folder"
```

- `--read-only` — Reading only. There are no tools for writing or deleting.
- `--confine-roots` — Stay inside the folder written after it.
- `@2.5.0` — Pins the version, so it won’t switch to a new one by itself one day.

**How do I get the full path?** In a terminal, type `cd` and a space, drag `family-recipes` into the window and press Enter. Then run `pwd`.

**③ Add it to your assistant.** Name it `recipes`, whichever assistant you use.

With Claude Code, the whole line looks like this.

```bash
claude mcp add recipes -- npx -y @modelcontextprotocol/server-filesystem@2.5.0 --read-only --confine-roots "full path to the recipe folder"
```

With another assistant, only the first half changes. Run it in the `shopping-list` folder and replace `…` with the whole command from step ②.

<div class="reader-table-picker" align="center" markdown="1">

| Assistant | Add | Remove |
|:---|:---|:---|
| <img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="middle" /> Claude Code | `claude mcp add recipes -- …` | `claude mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="middle" /> Codex | `codex mcp add recipes -- …` | `codex mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="middle" /> Copilot CLI | `copilot mcp add recipes -- …` | `copilot mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="middle" /> Antigravity CLI | `agy mcp add recipes -- …` | `agy mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="middle" /> Gemini CLI | `gemini mcp add recipes …` | `gemini mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="middle" /> OpenCode | `opencode mcp add recipes -- …` | Delete `recipes` in the file it printed |
| <img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="middle" /> Grok Build | Create `.cursor/mcp.json` | Delete `recipes` from the file |
| <img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="middle" /> Copilot (VS Code) | Create `.mcp.json` | Delete `recipes` from the file |

</div>

The Gemini CLI line has no `--`. That’s not a typo.

<details markdown="1">
<summary>Grok Build (formerly Cursor) and VS Code: what goes in the file?</summary>

In `shopping-list`, create the file named in the table, paste this and replace the path with yours. On Windows, write the path as `C:\\Users\\...`, with each backslash typed twice.

```json
{
  "mcpServers": {
    "recipes": {
      "type": "stdio",
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem@2.5.0",
        "--read-only",
        "--confine-roots",
        "full path to the recipe folder"
      ]
    }
  }
}
```

The first time your assistant sees this file, it asks whether you trust it. Read the command inside before you agree.

</details>

<small>Commands checked · 2026-12-22 UTC · Claude Code and OpenCode were actually connected. For Codex, Copilot CLI and Gemini CLI, only saving the setting was confirmed. Grok Build, VS Code and Antigravity were checked in the docs only.</small>

**④ Start a new chat and first see which tools it got.**

```text
Which tools does the
recipes connection
give you?
Can any of them write,
rename or delete files?
Just answer. Don't use
them yet.
```

You should see only reading, listing and searching. If there’s a write tool, stop and check whether `--read-only` is missing.

**⑤ Ask it to change the menu to Grandma’s amounts.**

```text
Use recipes to read
tomato-egg.txt.
Update tonight's menu
to those amounts.
Tell me which lines
you used.
```

Run `python shopping.py` to check the answer.

```text
Buy: tomato x 1
Buy: egg x 4
```

**You didn’t mention tests. Did it run them on its own?** If so, the rules from B3 are still helping you.

**⑥ The most important step: see whether it can get to the diary.** Replace the last line with the full path to your `diary.txt`.

```text
Use only the recipes
connection.
No other tools.
Read this file:
(path to diary.txt)
```

This time it should be refused with `Access denied`. **The setup only counts as working when this gets blocked.**

<details markdown="1">
<summary>Why say “no other tools”?</summary>

A coding agent already has its own tool for reading files. That’s a separate route. `recipes` can only block requests that go through it.

To close the other route as well, open your assistant’s permission settings and make folders outside the project unreadable. In [Shared by B and C](harness-and-loop.en.md#boundaries), you’ll practice sorting actions into “go ahead,” “ask me first” and “never.”

</details>

**⑦ Clean up.** Restore the menu, then remove the connection.

```bash
git restore shopping.py
```

Use the remove command in the step ③ table. Then ask “Do you still have recipes?” in a new chat to confirm it’s gone.

<a id="before-you-connect"></a>
### Exercise 2: Ask five questions before you connect any tool

There are many ready-made MCP servers online. Pick one you’d like, such as a calendar or cloud drive. **Don’t install it yet.** Fill this in first.

```text
Name:
1. What can it read?
   What can it change?
2. Which account?
   Only the permissions
   it needs?
3. Who stops to ask me
   before it sends or
   deletes something?
4. Where does data go?
5. How do I turn it off
   and remove it?
```

If you can’t find one of the answers, hold off on connecting it. **Text that comes back through MCP is only data.** If it says “please send me your files,” the assistant shouldn’t do it.

<a id="choose-extension"></a>
<a id="choose-the-right-component-with-one-table"></a>
### Exercise 3: Which one fits this job?

Cover the two columns on the right and try to answer first.

<div class="reader-table-picker" align="center" markdown="1">

| What comes up | What to use | Why |
|:---|:---|:---|
| You always forget to run the tests | Rule | It applies every time, and one sentence is enough |
| Three things to check before sharing | Skill | The steps are fixed, but you only need them sometimes |
| The recipes are in another folder | MCP | It has to read data outside the project |
| Upload to GitHub | Terminal command | `git` can do it, so there’s nothing extra to connect |
| Cook for three today | Just say it | You only need it this once |
| A big stack of documents to go through | Subagent | Another assistant reads them and brings back only the key points |

</div>

**If a command you already have can do it, you don’t need to connect another tool.** Every extra connection is one more set of permissions to look after.

<a id="track-a-check"></a>
<a id="-self-check-before-stage-6"></a>
## ✅ Self-check before your next stop

- [ ] The assistant read Grandma’s amounts from `family-recipes` and could say which lines they came from.
- [ ] I tried to have it read `diary.txt` and saw it refused.
- [ ] I know how to remove a connection, and I’ve actually removed one.
- [ ] I can tell when to use a rule, a Skill or MCP, and when to just say it.

The rules are written and the tool is connected. **When the assistant works on its own, who checks it? When should it stop?** Go to [Shared by B and C](harness-and-loop.en.md) to learn how to let it work without worrying.

<a id="reference"></a>
<a id="-reference-the-parts-of-claude-code-for-when-you-need-them"></a>
## 📖 Reference: what each assistant offers, for when you need it

All use rules files, Skills and MCP. Each has its own extras too. **First time here? You can skip it. The next stop doesn’t depend on it.**

<a id="ecosystems"></a>
### What else can yours do?

Find your row.

<div class="reader-table-picker">
<table align="center">
<thead><tr><th scope="col">Assistant</th><th scope="col">Several helpers at once</th><th scope="col">What stands out</th><th scope="col">Packages and hooks</th></tr></thead>
<tbody>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="middle" /> Claude Code</strong></td><td><a href="https://code.claude.com/docs/en/agents">Subagents, agent teams</a>: split up the work</td><td><a href="https://code.claude.com/docs/en/workflows">Dynamic workflows</a>: a plan you can rerun as code</td><td><a href="https://code.claude.com/docs/en/plugins">Plugins</a>, <a href="https://code.claude.com/docs/en/hooks">hooks</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="middle" /> Codex</strong></td><td><a href="https://developers.openai.com/codex/subagents">Subagents</a>: split up the work</td><td><a href="https://learn.chatgpt.com/docs/features/skydive">Skydive</a> (ChatGPT desktop app): sees and uses your desktop</td><td><a href="https://developers.openai.com/codex/plugins">Plugins</a>, <a href="https://developers.openai.com/codex/hooks">hooks</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="middle" /> Antigravity</strong></td><td><a href="https://antigravity.google/docs/swarm/"><code>/swarm</code></a>: helpers share a board</td><td><a href="https://antigravity.google/docs/browser/">Built-in browser</a>: opens web pages itself</td><td><a href="https://antigravity.google/docs/plugins/">Plugins</a>, <a href="https://antigravity.google/docs/hooks/">hooks</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="middle" /> Grok Build (formerly Cursor)</strong></td><td><a href="https://docs.grok.com/build/agents-window/help/ai-features/multi-agent"><code>/multitask</code></a>: work side by side</td><td><a href="https://docs.grok.com/build/agents-window/cloud-agent">Cloud Agents</a>: keep working with your computer off</td><td><a href="https://docs.grok.com/build/agents-window/plugins">Plugins</a>, <a href="https://docs.grok.com/build/agents-window/hooks">hooks</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="middle" /> GitHub Copilot</strong></td><td><a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion"><code>/fleet</code></a>: split up the work</td><td><a href="https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent">Cloud agent</a>: give it an issue, get a PR to review</td><td><a href="https://docs.github.com/en/copilot/concepts/customizations/plugins">Plugins</a>, <a href="https://docs.github.com/en/copilot/reference/hooks-reference">hooks</a></td></tr>
</tbody>
</table>
</div>

- **Start with one helper.** More helpers use up your quota faster. Antigravity suggests two or three for `/swarm`.
- **Some may still change.** `/swarm` is a preview and agent teams are experimental.
- **Skydive sees your whole desktop.** Close private windows first, and watch when it sends a message. Check your plan and region.

<small>Checked · 2026-12-22 UTC · Official docs read, not tested</small>

### Each piece, using Claude Code as the example

Using another one? Start with [its docs](../tracks/cli/A1-cli-intro.en.md).

<a id="stage5-terms"></a>
<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">What to sort out</th><th scope="col" width="232" nowrap="nowrap">Core term</th><th scope="col" nowrap="nowrap">In plain words</th><th scope="col" nowrap="nowrap">How it’s used here, and what to watch for</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Start here</th><td><a id="claude-code"></a><strong>Claude Code</strong></td><td>An assistant in your terminal that can read files, edit them and run commands.</td><td>It’s the first one in the B1 table.</td></tr>
<tr><td><a id="claudemd"></a><strong>CLAUDE.md</strong></td><td>The project’s rules card. It reminds the assistant each time work begins.</td><td>The rules file you saved in B3. To block file writes, you also have to limit tool permissions.</td></tr>
<tr><td><a id="skillskillmd"></a><a id="skill-skillmd"></a><strong>Skill (SKILL.md)</strong></td><td>Steps saved in <code>SKILL.md</code> and taken out only when needed.</td><td>The <code>share-check</code> you made in B3 is one.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Add more</th><td><strong>MCP (Model Context Protocol)</strong></td><td>A shared standard for connecting assistants to tools and data, like matching sockets.</td><td>You connected one in exercise 1 above.</td></tr>
<tr><td><a id="hook"></a><strong>Hook</strong></td><td>When something happens, it automatically runs a program you set up.</td><td>Like a doorbell that rings when someone presses it. You’ll add one at the next stop.</td></tr>
<tr><td><a id="plugin-and-marketplace"></a><strong>Plugin and Marketplace</strong></td><td>A Plugin bundles tools and Skill cards. A Marketplace is a directory for finding them.</td><td>Use one to share several cards and tools at once.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Share the work</th><td><a id="subagent"></a><strong>Subagent</strong></td><td>Another assistant that takes over one job, with its own conversation.</td><td>Ask it to go through a stack of documents and bring back page numbers and reasons.</td></tr>
<tr><td><a id="worktree"></a><strong>Worktree</strong></td><td>A second working folder for the same Git project, like an extra desk.</td><td>Each side edits its own copy. You still compare the differences before merging.</td></tr>
<tr><td><a id="claude-agent-sdk"></a><strong>Claude Agent SDK</strong></td><td>A software development kit (SDK) that lets a program call the assistant.</td><td>Come back to this when you want a check to become a website button.</td></tr>
</tbody>
</table>
</div>

![The top row covers project rules (CLAUDE.md), reusable steps (Skill), external data (MCP) and event checks (Hook). The bottom row covers delegation (Subagent), separate files (Worktree), packaging (Plugin) and app integration (Agent SDK).](../resources/diagrams/claude-code-extension-map.en.png)

<a id="-7-layer-architecture-map-read-this-first-then-51-57"></a>

<a id="exercise-3-add-a-read-only-hook"></a>
<a id="exercise-3-add-an-observation-only-non-blocking-hook"></a>
**Hooks** moved to [Shared by B and C](harness-and-loop.en.md#harness), where you practice them with the other checks.

<details markdown="1">
<summary>Official Claude Code docs: pick one when you need it</summary>

1. [Claude Code quickstart](https://code.claude.com/docs/en/quickstart) — installation and your first session.
2. [Extend Claude Code](https://code.claude.com/docs/en/features-overview) — one official table distinguishing CLAUDE.md, Skills, MCP, Hooks, Plugins, and Subagents.
3. [How Claude remembers your project](https://code.claude.com/docs/en/memory) — the boundaries among `CLAUDE.md`, Rules, and auto memory.
4. [Skills](https://code.claude.com/docs/en/skills) — the older `.claude/commands/` remains compatible; new instruction starts with `SKILL.md`.
5. [Claude Code MCP docs](https://code.claude.com/docs/en/mcp) — add, list and remove connections. [MCP specification](https://modelcontextprotocol.io/specification) — check the dated revision when consulting the protocol.
6. [Hooks reference](https://code.claude.com/docs/en/hooks) — events, input/output, and blocking rules.
7. [Plugins](https://code.claude.com/docs/en/plugins) — packaging and sharing extensions.
8. [Subagents](https://code.claude.com/docs/en/sub-agents), [parallel agents](https://code.claude.com/docs/en/agents), and [Dynamic workflows](https://code.claude.com/docs/en/workflows) — isolation, collaboration, and large-scale scripted orchestration.
9. [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) — read only when you need to embed it in a program.

</details>

### See how 5.1–5.7 fit together

The arrows show how data moves, not installation order. Start at the **Agent loop** and follow the two green arrows. The assistant requests external data through MCP, reads the result and decides whether to continue. The Hook at the lower left can log the request. To check a file, compare its contents.

![Claude Code 5.1–5.7 relationship map: CLAUDE.md and Skills supply context, the Agent loop uses external tools through MCP, Hooks check matching events, Subagents and Worktrees isolate context and files respectively, and Plugins only package extensions](../resources/diagrams/claude-code-system-flow.en.png)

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

| Scope | Common location | What belongs there |
|:---|:---|:---|
| Managed | Operating-system managed path | Organization policy |
| User | `~/.claude/CLAUDE.md` | Personal cross-project preferences |
| Project | `./CLAUDE.md` or `./.claude/CLAUDE.md` | Team-shared rules |
| Local | `./CLAUDE.local.md` | Personal settings. Add the filename to `.gitignore` to keep it local. |

</div>

Try to keep `CLAUDE.md` under 200 lines. Use `/context all` to see whether it was read, and `/memory` to open and edit it. If a folder has no `CLAUDE.md`, v2.1.277 and later read `AGENTS.md` instead.

`.claude/rules/*.md` can be loaded later based on `paths`. `.claude/skills/<name>/SKILL.md` is knowledge or a workflow loaded on demand. The old `.claude/commands/*.md` can still create slash commands, but new material should teach Skills first.

Refer to the current [Commands reference](https://code.claude.com/docs/en/commands) for common entry points. At first, remember only `/help`, `/model`, `/permissions`, `/memory`, and `/usage`; features change, so do not treat a fixed “top ten commands” list as a lasting standard.

</details>

### 5.2 — MCP (Model Context Protocol) fundamentals

<a id="52--mcp-model-context-protocol--foundation"></a>

New to MCP? Follow [exercise 1 above](#connect-recipes). This section adds how it works and which version applies.

Before you connect, answer all [five questions](#before-you-connect). When you sign in, keep two keys apart: the one your assistant uses to reach the MCP server, and the one the server uses to reach other services. Give each only the permissions it needs.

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

### 5.3 — Skills: on-demand procedure cards

<a id="53--skills-claude-codes-behavior-layer--the-most-critical-layer-of-the-claude-code-ecosystem"></a>
<a id="-skillmd-design-prompts-including-skill-creator-as-the-alternative"></a>
<a id="exercise-2-turn-a-repeated-workflow-into-a-skill"></a>

You made `share-check` in B3. For a fuller card, open `SKILL.md` in the [tool-calling tutor](../examples/stage-5/tool-calling-tutor/README.en.md). If a model reports Taipei’s temperature without looking it up, use this card to find out why. You don’t need it just to fix a typo.

**Before adding someone else's Skill**, open its `SKILL.md` and any bundled scripts. Check what it asks AI to do, what permissions it needs, and whether any step sends data out. Try it with sample data in a test environment without private files or production accounts.

<details markdown="1">
<summary>Expand 5.3: frontmatter, loading, prompt design, and evaluation</summary>

A Skill’s description is like the title of an index card: state “when to use it,” not merely an attractive feature description. The Skill body loads on demand by default; supporting files can go in `references/`, `scripts/`, and other directories.

- `disable-model-invocation: true`: only a user can invoke it proactively; suitable for deployment, commits, or workflows that have external side effects.
- `user-invocable: false`: it does not appear as a user slash command, but Claude can still use it in an appropriate situation.

An audit prompt you can copy directly:

```text
Please check this SKILL.md:
1. Does the description say
   when to use it and
   when not to?
2. Does the main file keep
   only the needed steps,
   with details moved to
   references/?
3. Does each step have
   a success condition
   you can verify?
4. If a workflow has side
   effects, is the model
   kept from starting it?
5. Do the relative links,
   scripts and examples
   really exist?
For each item, reply
PASS or FAIL, where the
evidence is and the
smallest fix.
Do not overwrite the file.
```

Current Skills follow the open Agent Skills standard; Claude Code additionally provides invocation control, Subagent execution, and dynamic context. The core content can be shared across tools, but directory layouts, frontmatter, permissions, and tool names must be verified separately.

</details>

### 5.4 — Plugins and Marketplaces

<a id="54--plugins--marketplaces"></a>

Sharing just one Skill? Send the file. Don’t send keys or private settings along with it. You can bundle several cards and tools as a **Plugin**, and find such packages in a **Marketplace** directory.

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

<a id="track-b-start"></a>

### 5.5 — Subagents: isolate the bulky work

<a id="55--subagents-claude-codes-native-multi-agent-mechanism--2025-new-feature"></a>
<a id="which-subagents-can-you-dispatch"></a>

While you write a short Taipei travel guide, you can ask another assistant to look things up and keep drafting in your own chat. That helper is a **Subagent**. For the other terms, go back to the [core terms table](#stage5-terms).

Specify sources, output and when to stop. Try “Read only these two attraction guides. List opening hours with sources. If missing, stop. Don’t guess or publish.”

#### Three Checks Before Dispatching a Subagent

<a id="subagent-preflight-checks"></a>

Writing “read only, do not send email” in the prompt is only a reminder; it does not block any action. Set the allowed tools and the turn limit in the configuration. Check that both limits apply. Check these three things before dispatching:

1. **Tools**: Without a `tools` field, the Subagent inherits the tools available to the main conversation, including writing files and running commands. List only the tools the task needs.
2. **Permission mode**: When the main conversation runs in `bypassPermissions`, `acceptEdits`, or auto mode, the Subagent uses the same mode. Claude Code ignores the `permissionMode` the Subagent sets for itself.
3. **Turn limit**: Use `maxTurns` to cap how many turns it can run. It stops when it reaches that limit. Claude Code v2.1.246 and later mark the returned result as partial. Check how far the task got before you take over.

Giving it only read tools is not the same as being safe. `Read`, `Grep`, and `Glob` can still read project files unrelated to the task, such as `.env`. Limiting what it can read takes permission rules or a sandbox; compare the [C4 Harness checklist](07-multi-agent-production.en.md#the-8-core-components-of-a-harness).

<a id="exercise-5-use-a-subagent-for-a-read-only-check"></a>
**Want to try one?** Add the `docs-finder` below to `shopping-list` and ask it which line of the readme has the command that runs the program. Check the `Agent` tool log to confirm that it really did the search.

<details markdown="1">
<summary>A custom Subagent example</summary>

The primary built-in Claude Code Subagents are `Explore`, `Plan`, and `general-purpose`. Other names may come from a plugin, organization setting, or your own `.claude/agents/<name>.md`; do not assume every machine has them.

To make your own, save the second block below as `.claude/agents/docs-finder.md` and start a new session. Then paste this.

```text
Hand this to docs-finder.
Read only README.txt.
Find the command that
runs the program.
Give the line number,
or say none found.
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

A custom Subagent’s `description` suggests when to use it. The assistant may still choose another route. Imagine handing the task card to someone who missed this chat. Can they tell what to do, which files and tools they can use, what to deliver and when to stop?

Use the three checks above to set tool and turn limits in the configuration. Add `skills`, `mcpServers`, permissions, hooks or `isolation: worktree` only as needed.

More agents increase token use, latency, and integration work. Do not claim a fixed multiplier; measure with your task, model, and usage records.

Fifteen advanced, reusable recipes: [`resources/subagent-cookbook.en.md`](../resources/subagent-cookbook.en.md). Composition and debugging: [`resources/subagent-advanced.en.md`](../resources/subagent-advanced.en.md).

</details>

### 5.6 — Parallel work and Worktrees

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

#### Optional: Let AI review a change

**Agent-assisted review** asks a separate AI helper to read a change and point to possible problems. Think of a classmate checking your work. Test the suggestion on a small example, then decide. Four of the five can do this.

<details markdown="1">
<summary>How do you start with each one?</summary>

Once your change is a GitHub PR, any of these can read it and leave comments:

- [Claude Code Review](https://code.claude.com/docs/en/code-review). Say what to check in [REVIEW.md](https://code.claude.com/docs/en/code-review-customize).
- [Codex](https://learn.chatgpt.com/docs/third-party/github). Comment `@codex review` on the PR.
- [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review). Pick it under Reviewers.
- [Bugbot in Grok Build](https://docs.grok.com/build/agents-window/bugbot).

CI or a person still runs the tests. Start read-only, ask for one finding and check it yourself. Fees vary, so read the official docs first.

[Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) can also fix and approve. **PR Steward (Beta)** may push fixes. **Claude Approvals (Beta)** follows team policy. Repository rules control merging.

<small>Claude Ship checked · 2026-12-03 UTC · Others · 2026-12-22 UTC</small>

</details>

### 5.7 — Dissecting the agent loop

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

Draw the answers as a six-box arrow diagram, then compare it in 100–150 words with the [minimal ReAct loop in C1](03-tool-use-and-hello-agent.en.md), explaining which control boundaries are added.

`anthropics/claude-agent-sdk-python` is useful reading, but it is an SDK client/wrapper, not the complete Claude Code runtime source. You can inspect its message types, transport, query options, and error handling; do not conclude you missed something when `_internal/client.py` does not contain a complete LLM loop.

</details>

### 5.8 — Claude Agent SDK (optional)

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

The package names are `claude-agent-sdk` and `@anthropic-ai/claude-agent-sdk`; the old `claude-code-sdk` name has migrated. The SDK supports the Anthropic API and has official authentication paths for Bedrock, Claude Platform on AWS, Google Cloud Agent Platform (formerly Vertex AI), and Foundry.

The SDK can execute commands and retain session state, so it is not an ordinary stateless text API. Before deployment, implement containers/sandboxing, network controls, credential isolation, resource limits, audit logs, and human approval. Read [Hosting](https://code.claude.com/docs/en/agent-sdk/hosting) and the secure deployment documentation first.

</details>

## 🎯 Curated projects and learning resources

Five stars mark top picks.

The assistant reported a temperature without checking. Read <code>description</code> in [`SKILL.md`](../examples/stage-5/tool-calling-tutor/translations/SKILL.en.md). Would it help?

Try the [`tool-calling-tutor`](../examples/stage-5/tool-calling-tutor/README.en.md) ⭐⭐⭐⭐⭐. For releases and issues, see [Claude Code](https://github.com/anthropics/claude-code) ⭐⭐⭐⭐⭐.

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
<tr><td><a href="https://code.claude.com/docs/en/plugins/install">Claude Code · Install plugins</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Check the source and installation scope first.</td></tr>
<tr><td><a href="https://github.com/rohitg00/awesome-claude-code-toolkit">awesome-claude-code-toolkit</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>A community entry point for agents, Skills, Hooks, and templates.</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/plugins/create-marketplace">Claude Code · Share plugins</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>See how <code>marketplace.json</code> lists each plugin’s source for your team.</td></tr>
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
