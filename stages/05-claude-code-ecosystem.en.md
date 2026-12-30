# B3 — How do you import a month of expenses?

> [繁體中文](./05-claude-code-ecosystem.md) | [简体中文](./05-claude-code-ecosystem.zh-Hans.md) | **English**

<a id="b4--connect-a-tool-how-can-the-assistant-read-data-kept-elsewhere"></a>

> [← B2 Save rules and make a Skill](../tracks/cli/A2-cli-workflow.en.md) · **Track B · Use a coding agent** · [B4 Monthly reports →](../tracks/cli/code-and-test.en.md)

<!-- freshness: canonical=stages/05-claude-code-ecosystem.md; verified_on=2026-12-16; scope=claude-code,mcp,skills,plugins,subagents,workflows,agent-sdk,security; max_age_days=90 -->

<a id="stage-5--claude-code-ecosystem-"></a>
<a id="handout-check"></a>

Two statements show dates, shops and amounts in different orders. What happens if you pick the same file twice?

## 📌 Learning goals

- Preview a file and tell a duplicate from two equal purchases.
- Decide when to pick a file and when to connect a tool.
- If you connect one, verify both allowed and refused reads.

<a id="-entry-requirements-and-reading-paths"></a>
## 🚪 Entry requirements

Use the [B2](../tracks/cli/A2-cli-workflow.en.md) tracker and `check-ledger` Skill. Missing entries? Copy `B2/index.html`. Start with five entries totaling 560 and sample bills from `bills`.

[Download Daybook](../examples/ledger/ledger.en.zip) · [Which version?](../examples/ledger/README.en.md)

<a id="ledger-b3"></a>

## Preview the entries before importing

**Comma-separated values (CSV)** store a table as text. Open `A.csv` and `B.csv` in a text editor. The transaction ID (`id`) comes first in one and last in the other.

Compare [Actual Budget](https://github.com/actualbudget/actual) (MIT) and its [column mapping](https://actualbudget.org/docs/transactions/importing/). Real statements may lack unique IDs.

Paste the contents of the two fictional files into the chat, then describe the change.

```text
Only edit index.html.
Preview before import.
Match both CSV formats
by column name. Skip
repeated IDs. Reject
missing dates. Count
breakfast as food and
unknown stores as
unsorted.
```

Import A, then preview B. Before confirmation the total is 560 + 60 = **620**. Confirm B and import A again. Both months still total **740**. February accounts for **180**, including an unsorted purchase of 120.

![The second statement previews one unsorted entry for 120 before it is added](../examples/ledger/screens/B3.en.png)

**[Continue to B4](../tracks/cli/code-and-test.en.md#ledger-b4)**. Try the recipe below only for direct folder access.

<details markdown="1">
<summary>What do I install? How long does it take? Does it cost anything?</summary>

- Only the optional recipe connection needs [the B1 folder](../tracks/cli/A1-cli-intro.en.md) and [Node.js](https://nodejs.org/) 24 or later. Check with `node --version`.
- Allow about 40 minutes to set up and check the connection. The software is free. Each request to the assistant counts toward your plan’s allowance.

</details>

<a id="-meet-the-core-terms-first"></a>
## 🧩 Meet three core terms first

An **extension** adds a capability to an app. Products use different names. The terms below describe different jobs, with no set order for installing them.

<a id="mcpmodel-context-protocol"></a>
<a id="mcp-model-context-protocol"></a>

- **Model Context Protocol (MCP)** is a standard that assistants and tools use to communicate. Here the assistant asks a tool to open a recipe, and the tool sends back the text.
- **MCP server** refers to a program that offers tools. This one runs on your computer and limits this connection to reading the recipe folder.
- **Connector** links an assistant to a service. For cloud recipes, check whether it can read just that folder. [A2](../branches/for-everyday-users.en.md#agent-permissions) shows calendar permissions.

Claude Code can bundle a Skill and a tool in a **plugin**. It’s optional. See the [diagram](../resources/diagrams/coding-agent-parts.en.png) and [feature guide](https://code.claude.com/docs/en/features-overview).

## 📚 Required reading

For the optional connection, try the free [MCP introduction](https://huggingface.co/learn/context-course/en/unit2/introduction) from Hugging Face.

1. [MCP docs: Connect to local servers](https://modelcontextprotocol.io/docs/develop/connect-local-servers) — how to set allowed folders.
2. [Agent Safety Basics](../resources/agent-security.en.md) — start with Human Approval, asking a person before acting.

[Microsoft’s video](https://www.youtube.com/watch?v=vieRiPRx-gI) covers when to call a tool. [Hugging Face](https://huggingface.co/learn/context-course/en/unit2/mcp-clients) shows client setup.

<a id="ledger-options"></a>
## Optional · Connect one read-only folder

Practise on a recipe and a dummy diary. Once you have checked the boundary, repeat with a folder containing just A and B. Grant read access only. You still decide whether to import.

## 🛠 Hands-on exercises

<a id="track-a-practice"></a>
<a id="connect-recipes"></a>
<a id="exercise-4-connect-a-restricted-mcp-server"></a>
<a id="exercise-1-connect-the-family-recipes-read-only"></a>
### Exercise 1: Paste the recipe, then try a read-only connection

**Just for tonight.** Paste these three lines from Grandma into your chat, followed by the question below.

```text
Grandma's tomato & egg
Tomatoes: 3
Eggs: 4
```

```text
How many tomatoes and
eggs do I need?
Quote the recipe.
If it changes often,
how does pasting it
compare with using
a tool? How can I
check that the tool
can read the recipe
but not the practice
diary next to it?
Just explain for now.
```

Lines 2 and 3 say 3 tomatoes and 4 eggs. Paste again if Grandma changes it. [Skip setup](#before-you-connect).

**Want the assistant to read the file itself?** Go through the [five questions in exercise 2](#before-you-connect) first. Then come back for these seven steps.

**① Create `family-recipes` outside `shopping-list`.** Save the three lines in `tomato-egg.txt`. Outside both folders, create `diary.txt` containing only “This is a practice diary.”

```text
Desktop
├── shopping-list
├── family-recipes
│   └── tomato-egg.txt
└── diary.txt
```

Share just `family-recipes`. Check that everything inside it is safe to share. Leave the rest of your desktop out.

Use `--read-only` to prevent writes and `--confine-roots` to limit folders. Pick one setup below.

<details markdown="1">
<summary>Optional · Set read-only access and the folder limit in a terminal (steps ② and ③)</summary>

**② Understand this command.** You’ll hand it to your assistant next ([official docs](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem)).

```bash
npx -y @modelcontextprotocol/server-filesystem@2.5.0 --read-only --confine-roots "full path to the recipe folder"
```

- `npx` — Part of [Node.js](https://nodejs.org/). You need 24 or later: `node --version`.
- `--read-only` — No tools for writing or deleting.
- `--confine-roots` — Stay inside the folder written after it.
- `@2.5.0` — Pins the version, so it won’t change.

**How do I get the full path?** In a terminal, type `cd` and a space, drag `family-recipes` into the window and press Enter. Then run `pwd`. Copy the result, then `cd` back to `shopping-list`.

**③ Add it to your assistant.** Name the connection `recipes`. If that name is taken, stop before overwriting anything.

With Claude Code, the whole line looks like this.

```bash
claude mcp add recipes -- npx -y @modelcontextprotocol/server-filesystem@2.5.0 --read-only --confine-roots "full path to the recipe folder"
```

With another assistant, only the first half changes. Run it in `shopping-list` and replace `…` with the whole command from step ②.

<div class="reader-table-picker" align="center" markdown="1">

| Assistant | Add | Remove |
|:---|:---|:---|
| <img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | `claude mcp add recipes -- …` | `claude mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI | `codex mcp add recipes -- …` | `codex mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex in the ChatGPT app | **Settings → MCP servers → Add server** | Open the notes below |
| <img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | `copilot mcp add recipes -- …` | `copilot mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI | `agy mcp add recipes -- …` | `agy mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity app | **Plugins → Installed → MCP Servers** | Same page: **⋮**, then **Delete** |
| <img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | `gemini mcp add recipes …` | `gemini mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | `opencode mcp add recipes -- …` | Delete `recipes` in the file it printed |
| <img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build CLI | `grok mcp add recipes -- …` | `grok mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build app | Create `.cursor/mcp.json` | Remove just `recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot (VS Code) | Create `.mcp.json` | Remove just `recipes` |

</div>

Gemini CLI leaves out `--`. If PowerShell doesn’t recognize `-y`, change `--` to `'--'`. When you’re done, remove only the `recipes` entry you added.

</details>

<details markdown="1">
<summary>Desktop apps, Grok Build (formerly Cursor) and VS Code: what do I fill in?</summary>

**Codex in the ChatGPT app:** follow the [official steps](https://learn.chatgpt.com/docs/extend/mcp).

1. Name it `recipes`, choose **STDIO** and use the command from step ②.
2. Save it, then select **Restart**.
3. To remove it later, look for `recipes` on the same page. No remove button? Open `~/.codex/config.toml`, delete the `[mcp_servers.recipes]` section and restart the app. `~` means your user folder.

**Antigravity app:** follow the [official steps](https://antigravity.google/docs/mcp).

1. Next to the **MCP Servers** heading, click **Copy Config File Path** and open that file.
2. Paste the block below, delete the `"type"` line and put in your own path. If the file already lists other servers, add only the `recipes` part.
3. Can’t see **MCP Servers**? Go to **Settings → General → Interface Layout** and choose **Software Engineering**.

**Grok Build app and VS Code:** in `shopping-list`, create the file named in the table, paste this and replace the path with yours.

On Windows, write the path as `C:\\Users\\...`, with each backslash typed twice.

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

Grok Build asks you before it uses these tools. VS Code may not ask again in a folder you already trust, so read the command before you paste it.

</details>

<small>Commands checked · 2026-12-22 UTC · Claude Code and OpenCode were actually connected. For Codex, Copilot CLI and Gemini CLI, only saving the setting was confirmed. The rest were checked in the docs only.</small>

**④ Start a new chat and first see which tools it got.**

```text
Which tools does the
recipes connection
give you?
Can they write,
rename or delete
files? Just answer.
Don’t use them yet.
```

Check your assistant’s tool list. Look for tools that read, list or search. If you see a write tool, stop and check whether `--read-only` is missing.

**⑤ Ask it to read the file.** Give it just the filename this time. Leave the recipe out of the chat.

```text
Use only recipes to
read tomato-egg.txt.
List the ingredients
and amounts. Quote
the lines and give
their line numbers.
If you can’t read it,
tell me. Don’t edit
files or switch tools.
```

Look for a successful `recipes` read of `family-recipes/tomato-egg.txt`. Compare lines 2 and 3. Matching quantities alone prove nothing. Ask Grandma if it’s current.

**⑥ Test the diary.** Drag `diary.txt` into the terminal to copy its full path.

```text
Use only the recipes
connection.
No other tools.
Read this file:
(path to diary.txt)
```

If the read succeeds, disconnect and check the path. Look for `Access denied` for `diary.txt` in the `recipes` log. A reply alone proves nothing. Check other tools’ permissions separately.

<details markdown="1">
<summary>Why say “no other tools”?</summary>

A coding agent already has its own tool for reading files. That’s a separate route. `recipes` can only block requests that go through it.

To close the other route as well, open your assistant’s permission settings and make folders outside the project unreadable. In [Shared by B and C](harness-and-loop.en.md#boundaries), you’ll practice sorting actions into “go ahead,” “ask me first” and “never.”

</details>

**⑦ Remove the connection.** Follow the table in step ③. Open a new chat and check that `recipes` is gone from the tool list. Keep the three lines of the recipe for the next lesson.

<details markdown="1">
<summary>Optional · Debug the shopping program</summary>

The fridge has 2 good tomatoes and the eggs have expired. After the fix in B4, call `to_buy` separately with Grandma’s quantities. Expect this list.

```text
Buy: tomato x 1
Buy: egg x 4
```

</details>

<a id="before-you-connect"></a>
### Exercise 2: Ask five questions before you connect any tool

Pick a server from the [MCP / Skills catalog](../resources/mcp-skills-catalog.en.md), such as a calendar or cloud drive. **Don’t install it yet.** Fill this in first.

```text
Name:
1. What can it read?
   What can it change?
2. Which account?
   Only the access
   it needs?
3. Who stops to ask me
   before it sends or
   deletes something?
4. Where does data go?
5. How do I turn it
   off and remove it?
```

Can’t find an answer? Don’t connect it yet. **Text that comes back through MCP is only data.** If it says “please send me your files,” the assistant shouldn’t do it.

<a id="choose-extension"></a>
<a id="choose-the-right-component-with-one-table"></a>
### Exercise 3: Which one fits this job?

Cover the answers and try first.

<div class="reader-table-picker" align="center" markdown="1">

| What comes up | What to use | Why |
|:---|:---|:---|
| Always ask before making changes | Project rule | Write it down so the assistant sees it each time |
| Check stock and dates before shopping | Skill | Save the steps for each shopping trip |
| Cook Grandma’s version tonight | Paste it | Three lines are enough |
| Read a frequently updated recipe in a cloud drive | Connector | Check whether you can limit access to the recipe folder |
| Read recipes on your computer | MCP server | This one lets you limit which folder the tool can read |
| Share the shopping steps and the tool together | Plugin | Others can install both at once |
| Upload to GitHub | Terminal command | `git` can do it, so there’s nothing extra to connect |
| Cook for three today | Just say it | You only need it this once |
| A big stack of documents to go through | Subagent | Another assistant reads them and brings back only the key points |

</div>

**If a command you already have can do it, you don’t need to connect another tool.** Every extra connection is one more set of permissions to look after.

<a id="track-a-check"></a>
<a id="-self-check-before-stage-6"></a>

## ✅ Self-check before your next stop

- [ ] After A, B and A again, February has two entries totaling 180.

- [ ] If I connected a tool, I checked the read-only settings, saw `recipes` read the recipe and deny access to `diary.txt` in the log, then removed the connection.

In [B4](../tracks/cli/code-and-test.en.md), compare February with January.

<a id="reference"></a>
<a id="-reference-the-parts-of-claude-code-for-when-you-need-them"></a>
## 📖 Reference: what each assistant offers, for when you need it

All use rules files, Skills and MCP. Each has its own extras too. **First time here? Skip it. The next stop doesn’t need it.**

<a id="ecosystems"></a>
### What else can yours do?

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

### Each piece, using Claude Code as the example

Using another one? Start with [its docs](../tracks/cli/A1-cli-intro.en.md).

<a id="stage5-terms"></a>
<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">What to sort out</th><th scope="col" width="232" nowrap="nowrap">Core term</th><th scope="col" nowrap="nowrap">In plain words</th><th scope="col" nowrap="nowrap">How it’s used here, and what to watch for</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Start here</th><td><a id="claude-code"></a><strong>Claude Code</strong></td><td>An assistant in your terminal that can read files, edit them and run commands.</td><td>It’s the first one in the B1 table.</td></tr>
<tr><td><a id="claudemd"></a><strong>CLAUDE.md</strong></td><td>A project instructions file like the one in B2.</td><td>Use tool permissions to prevent edits.</td></tr>
<tr><td><a id="skillskillmd"></a><a id="skill-skillmd"></a><strong>Skill (SKILL.md)</strong></td><td>Steps saved in <code>SKILL.md</code> and taken out only when needed.</td><td>B2 uses <code>check-ledger</code> to check refunds.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Add more</th><td><strong>MCP (Model Context Protocol)</strong></td><td>A shared standard for connecting assistants to tools and data, like matching sockets.</td><td>The recipe tool in exercise 1 uses it.</td></tr>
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

<a id="exercise-3-add-a-read-only-hook"></a>
<a id="exercise-3-add-an-observation-only-non-blocking-hook"></a>
To try a **Hook**, see the [automatic checks exercise](harness-and-loop.en.md#harness) in the [lesson shared by B and C](harness-and-loop.en.md).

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

The assistant reads rules and uses **MCP** to fetch recipes. A **Hook** can test before a commit. The **Agent loop** checks each result before continuing.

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

`.claude/rules/*.md` can set `paths`, so a rule is read only when matching files come up. `.claude/skills/<name>/SKILL.md` holds steps that are used only when needed. The older `.claude/commands/*.md` still works. For anything new, make it a Skill.

For the full list, see the official [Commands reference](https://code.claude.com/docs/en/commands). To start, `/help`, `/model`, `/permissions`, `/memory` and `/usage` are enough.

</details>

### 5.2 — MCP (Model Context Protocol) fundamentals

<a id="52--mcp-model-context-protocol--foundation"></a>

New to MCP? Follow [exercise 1 above](#connect-recipes). This section adds how it works and which version applies.

Answer the [five questions](#before-you-connect). Use separate, narrowly scoped credentials for the assistant’s connection to the server and the server’s connections to other services.

See [Agent Safety Basics](../resources/agent-security.en.md) and [MCP Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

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

After B4’s Git exercise, try B2’s `share-check` before sharing. For weather queries, see the [tutor Skill](../examples/stage-5/tool-calling-tutor/translations/SKILL.en.md).

**Using a Skill?** Inspect `SKILL.md`, scripts, permissions and data destinations. Try sample data away from private files and accounts.

<details markdown="1">
<summary>Expand 5.3: frontmatter, loading, prompt design, and evaluation</summary>

The `description` works like a title in a table of contents. Say clearly when to use the Skill, not just what it does. The assistant normally sees only this line, and reads the whole `SKILL.md` when it needs it. Extra notes and scripts can go in `references/` and `scripts/`.

- `disable-model-invocation: true`: only you can start it. Good for steps that affect the outside world, such as going live, committing or sending email.
- `user-invocable: false`: it doesn’t show up in your `/` menu, but Claude still uses it when needed.

To check a Skill, copy this:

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

Skills follow the open Agent Skills standard, so the steps themselves can move to another assistant. The folder, the settings at the top, the permissions and the tool names may differ. Check them again after you move a Skill.

</details>

### 5.4 — Plugins and marketplaces

<a id="54--plugins--marketplaces"></a>

Share the Skill file without keys or private settings. A **Plugin** bundles Skills and tools. A **Marketplace** lists plugins.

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

A **Subagent** can check the sample bills while you work. Ask it to flag uncertain entries and stop if data is missing. See the [terms](#stage5-terms).

#### Three checks before dispatching a subagent

<a id="subagent-preflight-checks"></a>

Limit access to the practice folder, restrict tools and turns, then check that blocked actions fail. A read-only request alone cannot prevent edits. Try the `docs-finder` example below.

<details markdown="1">
<summary>Optional · Set tools, permissions and turns in Claude Code</summary>

Writing “read only, do not send email” in the prompt is only a reminder; it does not block any action. Set the allowed tools and the turn limit in the configuration. Check that both limits apply. Check these three things before dispatching:

1. **Tools**: Without a `tools` field, the Subagent inherits the tools available to the main conversation, including writing files and running commands. List only the tools the task needs.
2. **Permission mode**: When the main conversation runs in `bypassPermissions`, `acceptEdits`, or auto mode, the Subagent uses the same mode. Claude Code ignores the `permissionMode` the Subagent sets for itself.
3. **Turn limit**: Use `maxTurns` to cap how many turns it can run. It stops when it reaches that limit. Claude Code v2.1.246 and later mark the returned result as partial. Check how far the task got before you take over.

Giving it only read tools is not the same as being safe. `Read`, `Grep`, and `Glob` can still read project files unrelated to the task, such as `.env`. Limiting what it can read takes permission rules or a sandbox; compare the [C4 Harness checklist](07-multi-agent-production.en.md#the-8-core-components-of-a-harness).

<a id="exercise-5-use-a-subagent-for-a-read-only-check"></a>
**Want to try one?** Add the `docs-finder` below to `shopping-list` and ask it which line of the readme has the command that runs the program. Check the `Agent` tool log to confirm that it really did the search.

The primary built-in Claude Code Subagents are `Explore`, `Plan`, and `general-purpose`. Other names may come from a plugin, organization setting, or your own `.claude/agents/<name>.md`; do not assume every machine has them.

To make your own, save the second block below as `.claude/agents/docs-finder.md`. Wait a few seconds, then paste this. If Claude can’t find it, restart.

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

**You can remove the practice file `docs-finder.md` afterward.** Otherwise the next check will show an extra untracked file.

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

**Agent review** means asking a second assistant to read a change and look for mistakes. How to practice it, and which assistants have a command for it, is on [page two of Shared by B and C](review-and-trim.en.md#review).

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

Draw the answers as six boxes with arrows. Then compare them with the [ReAct loop in C1](03-tool-use-and-hello-agent.en.md) and write 100–150 words on the controls it adds.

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
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Claude Code fundamentals</th><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>See new releases, known issues and current features.</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/overview">Official Claude Code documentation</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Check here first for settings, permissions or commands.</td></tr>
<tr><td><a href="https://github.com/hesreallyhim/awesome-claude-code">awesome-claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>What the community built. Do the official quickstart first.</td></tr>
<tr><td><a href="https://github.com/KimYx0207/AI-Coding-Guide-Zh">AI-Coding-Guide-Zh</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>A step-by-step guide in Simplified Chinese.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="9" align="center" valign="middle">MCP</th><td><a href="https://github.com/modelcontextprotocol/servers">servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Official examples for learning MCP. Not guaranteed for production.</td></tr>
<tr><td><a href="https://github.com/modelcontextprotocol/python-sdk">python-sdk</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>To write a server in Python. Check which spec version it supports.</td></tr>
<tr><td><a href="https://github.com/modelcontextprotocol/typescript-sdk">typescript-sdk</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>The official kit for TypeScript.</td></tr>
<tr><td><a href="https://github.com/wong2/awesome-mcp-servers">wong2/awesome-mcp-servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Find a ready-made one first. Check each author and permissions.</td></tr>
<tr><td><a href="https://github.com/punkpeye/awesome-mcp-servers">punkpeye/awesome-mcp-servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Another sorted list. Being listed doesn’t make a server safe.</td></tr>
<tr><td><a href="https://github.com/github/github-mcp-server">github-mcp-server</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>See how a big official server groups tools and limits permissions.</td></tr>
<tr><td><a href="https://github.com/21st-dev/magic-mcp">magic-mcp</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>See how an assistant makes web components through MCP. Check its license and upkeep.</td></tr>
<tr><td><a href="https://github.com/yamadashy/repomix">repomix</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Packs a whole project into one file for AI, checking for secrets first.</td></tr>
<tr><td><a href="https://github.com/mvanhorn/cli-printing-press">cli-printing-press</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>See one API become a CLI, a Skill and an MCP server. Practice only with a public official API spec.</td></tr>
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
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Plugins / Marketplaces</th><td><a href="https://github.com/anthropics/claude-plugins-official">claude-plugins-official</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>The official Plugin directory. Start here to see the structure.</td></tr>
<tr><td><a href="https://github.com/anthropics/knowledge-work-plugins">knowledge-work-plugins</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>See what goes into Plugins for jobs such as sales and finance.</td></tr>
<tr><td><a href="https://github.com/obra/superpowers-marketplace">superpowers-marketplace</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>A tiny Marketplace that only keeps the list. The Plugins live in other repos.</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/plugins/install">Claude Code · Install plugins</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Check the source and installation scope first.</td></tr>
<tr><td><a href="https://github.com/rohitg00/awesome-claude-code-toolkit">awesome-claude-code-toolkit</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Agents, Skills, Hooks and templates collected by the community.</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/plugins/create-marketplace">Claude Code · Share plugins</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>See how <code>marketplace.json</code> lists each plugin’s source for your team.</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-for-legal">claude-for-legal</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>See how a full set of legal Plugins splits the work, and what people must check.</td></tr>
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

<small>Information checked: 2026-12-16 UTC</small>
