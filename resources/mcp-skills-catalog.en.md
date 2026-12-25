# MCP / Skills catalog

> [繁體中文](./mcp-skills-catalog.md) | [简体中文](./mcp-skills-catalog.zh-Hans.md) | **English**

> Should the assistant read a document or update a record? Find the category that matches your task and start with an official tool.

## 📌 How to use this catalog

1. First state whether you need to read data or write to a real service.
2. Start with an officially hosted service or reference implementation. Check who maintains it, what the license allows and which permissions it needs.
3. Use test data and grant only the read-only access you need. Require human approval before writing, sending or deleting data.

Installation and testing belong in [B4](../stages/05-claude-code-ecosystem.en.md); this page only helps you find candidates.

## 🧩 Five terms to separate first

- **MCP Server**: a program or hosted service that exposes data or actions as MCP tools.
- **Skill**: reusable instructions, scripts, templates, and references; loading differs by host.
- **Plugin**: a host-specific package that may bundle Skills, commands, hooks, or MCP configuration; it is not the MCP specification.
- **Remote MCP**: an MCP Server operated by a provider, usually using OAuth, so you do not run it locally.
- **Permission Boundary**: the range an Agent can actually read, write, send, or delete. A tool being capable does not mean every action should run.

## 📚 Five safe starting points

<div align="center" markdown="1">

| Starting point | Learn first | Editorial rating |
|:---|:---|:---|
| [Official MCP Registry](https://registry.modelcontextprotocol.io/) | Find published MCP Servers; still check the maintainer, permissions, and source | ⭐⭐⭐⭐⭐ |
| [servers](https://github.com/modelcontextprotocol/servers) | See educational reference implementations; they are not a production recommendation | ⭐⭐⭐⭐⭐ |
| [Notion MCP](https://developers.notion.com/guides/mcp/overview) | See how a hosted OAuth MCP follows the user’s workspace permissions | ⭐⭐⭐⭐⭐ |
| [GitHub MCP Server](https://github.com/github/github-mcp-server) | Learn OAuth, tool groups, and repository permissions from an official implementation | ⭐⭐⭐⭐⭐ |
| [skills](https://github.com/anthropics/skills) | See how Agent Skill folders, instructions, and resources fit together | ⭐⭐⭐⭐⭐ |

</div>

> ⚠️ An MCP Server may touch real data. Even with an official source, confirm the signed-in account, scopes, writable tools, and approval screen.

### Choosing the new tool

<small>New entry verified: 2026-10-15 UTC</small>

<div align="center" markdown="1">

| Need | Suggested entry | Editorial rating | Check first |
|:---|:---|:---|:---|
| Find, install, or update Agent Skills | [Vercel Skills](#vercel-skills) | ⭐⭐⭐⭐ | It is not an MCP Server or model; inspect the source, permissions, and host support before installation |

</div>

### Index

1. [Notes / knowledge bases](#1-notes--knowledge-bases)
2. [Office documents (Word / Excel / PowerPoint / PDF)](#2-office-documents-word--excel--powerpoint--pdf)
3. [Google Workspace](#3-google-workspace)
4. [Microsoft 365](#4-microsoft-365)
5. [Dev collaboration (GitHub / Atlassian / Slack…)](#5-dev-collaboration-github--atlassian--slack)
6. [Databases](#6-databases)
7. [Browser automation / web scraping](#7-browser-automation--web-scraping)
8. [Design (Figma / Excalidraw)](#8-design-figma--excalidraw)
9. [Monitoring / observability](#9-monitoring--observability)
10. [Media / streaming (YouTube / Spotify)](#10-media--streaming-youtube--spotify)
11. [Chinese-language ecosystem](#11-chinese-language-ecosystem)
12. [Other common tools (Cloudflare / Stripe…)](#12-other-common-tools-cloudflare--stripe)
13. [Research workflow Skills (academic / paper / lit)](#13-research-workflow-skills-academic--paper--lit)
14. [Skills that hand work to other models](#14-skills-that-hand-work-to-other-models)
15. [Finance / trading agents](#15-finance--trading-agents)
16. [Web search / retrieval](#16-web-search--retrieval)
17. [Security / MCP governance](#17-security--mcp-governance)

<small>Licenses and archive status checked: 2026-12-22 UTC. Outlook MCP and Excalidraw MCP licenses checked: 2026-12-23 UTC</small>

---

<a id="1-notes--knowledge-base"></a>

## 1. Notes / knowledge bases

Before an Agent searches your notes or knowledge base, check which pages it can see and whether it really needs write access.

<details markdown="1">
<summary>Expand selected entries for category 1</summary>

### [Notion MCP](https://developers.notion.com/guides/mcp/overview) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| Delivery | Notion hosted remote MCP; OAuth |
| Rating | ⭐⭐⭐⭐⭐ (**official**) |

</div>

**What it does**: Notion’s official hosted MCP can search, read, create, and update content the user can already access.
**Audience**: People who use Notion for notes, projects, or a wiki and want an MCP-capable client.
**Notes**: OAuth follows user permissions; review the approval screen before writing. The older open-source `makenotion/notion-mcp-server` is no longer actively maintained and is not a default for new installs.

### [MarkusPfundstein/mcp-obsidian](https://github.com/MarkusPfundstein/mcp-obsidian) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ (community maintained) |

</div>

**What it does**: read/write your Obsidian vault via the Obsidian REST API community plugin.
**Audience**: heavy Obsidian users wanting Claude Code to organize daily notes, auto-link, search across files.
**Notes**: requires the [Local REST API](https://github.com/coddingtonbear/obsidian-local-rest-api) plugin in Obsidian.

### [PleasePrompto/notebooklm-skill](https://github.com/PleasePrompto/notebooklm-skill) ⭐⭐⭐

**Status (2026-09-10 UTC)**: archived; the author no longer provides updates or support. Kept as a historical learning example, not a starting point for new workflows.

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐ |

</div>

**What it does**: a Claude Code Skill that uses browser automation to query Gemini Notebook (formerly NotebookLM), with citation-backed answers.
**Audience**: people studying early browser-automation Skill design. For actual use, start with the official website or assess `notebooklm-py` below yourself.
**Notes**: requires Google account auth.

### [teng-lin/notebooklm-py](https://github.com/teng-lin/notebooklm-py) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it does**: unofficial Gemini Notebook (formerly NotebookLM) Python API, CLI, and agentic Skill.
**Audience**: people doing programmatic or batch operations in Gemini Notebook (formerly NotebookLM).
**Notes**: unofficial; may break with Google policy changes — check the issue tracker before relying on it.

### [ergut/mcp-logseq](https://github.com/ergut/mcp-logseq) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐ |

</div>

**What it does**: read/write Logseq graph via Logseq's Local HTTP API.
**Audience**: Logseq users automating daily journals, cross-page links, backlink queries.
**Notes**: enable Logseq's HTTP API (Settings → Features → HTTP API).

### skridlevsky/graphthulhu ⭐⭐⭐ (archived / historical example)

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Previously recorded as MIT; cannot currently reverify |
| Rating | ⭐⭐⭐ (historical rating; no longer publicly accessible) |

</div>

**What it does**: a broad tool set across navigation, search, analysis, writing, journals, flashcards, whiteboards.
**Audience**: people studying early Logseq + Obsidian MCP design; new projects should choose a maintained alternative.
**Notes (2026-09-10 UTC)**: the original GitHub address returns 404, so its dead link has been removed. We do not infer deletion, a private repository, or a move. Only the historical name and rating remain, not an available learning resource.

### [ankimcp/anki-mcp-server](https://github.com/ankimcp/anki-mcp-server) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐ |

</div>

**What it does**: create / query / batch-edit Anki decks via AnkiConnect.
**Audience**: people using Anki for languages / medicine / law — let the LLM auto-generate cards from study material.
**Notes**: requires Anki Desktop + the [AnkiConnect](https://ankiweb.net/shared/info/2055492159) addon.

</details>

---

## 2. Office documents (Word / Excel / PowerPoint / PDF)

Before an Agent creates or edits documents, back up the originals and check the output; correct formatting does not mean correct content.

<details markdown="1">
<summary>Expand selected entries for category 2</summary>

### [anthropics/skills](https://github.com/anthropics/skills) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | The `LICENSE.txt` files for docx, pdf, pptx and xlsx each specify Apache-2.0. Check each other skill’s folder for its license. |
| Rating | ⭐⭐⭐⭐⭐ (**official examples**) |

</div>

**What it does**: Anthropic's official Agent Skills examples include document workflows for docx, xlsx, pptx, and pdf files.
**Audience**: people who want to study how a standard Skill folder, `SKILL.md`, scripts, and resources work together.
**Notes**: this is a Skills collection, not MCP. Preloading, installation, and support differ across Claude / Agent surfaces; check the repository and current host documentation before use.

<small>Licenses for these four document skills checked · 2026-12-16 UTC</small>

### [haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐⭐ (community-maintained Excel MCP) |

</div>

**What it does**: Excel file manipulation MCP — read / write / modify cells, formulas, sheets.
**Audience**: people working with Excel reports daily who want LLM-driven data filling and cleanup.
**Notes**: Python-based, depends on openpyxl.

### [GongRzhe/Office-PowerPoint-MCP-Server](https://github.com/GongRzhe/Office-PowerPoint-MCP-Server) ⭐⭐⭐ (⚠️ archived 2025-12; use anthropics/skills pptx)

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐ (⚠️ archived) |

</div>

**What it does**: PPT manipulation via python-pptx — create decks, edit slides, insert images, change layouts.
**Audience**: people who want LLMs to auto-generate decks from outlines / Markdown (consultants, lecturers, students).
**Notes**: overlaps with `anthropics/skills`'s pptx skill; use this when the official one isn't enough.

### [open-slide/open-slide](https://github.com/open-slide/open-slide) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ (agent-native slide framework) |

</div>

**What it does**: a React slide framework built for coding agents — describe a deck in natural language and let Claude Code / Codex / Grok Build (formerly Cursor) write the React; ships two Claude Code Skills (`/create-slide`, `/slide-authoring`).
**Audience**: people who want agents to produce decks as code (git-versionable) — a different route from PowerPoint-MCP's .pptx output.
**Notes**: TypeScript / React / Vite; scaffold with `npx @open-slide/cli init`. It's an agent-native tool (agents author with it), not an agent-building / orchestration framework like the ones in C3.

### [tfriedel/claude-office-skills](https://github.com/tfriedel/claude-office-skills) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | NOASSERTION (no license file; use the official repo instead) |
| Rating | ⭐⭐⭐ (collected before the official release) |

</div>

**What it does**: shows the scripts and workflows Claude used for Word, Excel, PowerPoint, and PDF files.
**Audience**: people who want to compare this early version with the official one.
**Notes**: on 2026-04-01 the author's README began recommending the official `anthropics/skills`, which is more likely to get updates.

### [xberg-io/xberg](https://github.com/xberg-io/xberg) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it does**: Rust framework for parsing PDF, Office, image, and other common document formats. Provides an MCP server, REST API, and CLI.
**Audience**: cross-format batch parsing engineers who care about throughput.
**Notes**: covers obscure formats like HWP, ODT, etc., not just PDF / Office.

</details>

---

## 3. Google Workspace

Google Workspace reaches mail, Drive, and Calendar; start with a test account or read-only access.

<details markdown="1">
<summary>Expand selected entries for category 3</summary>

### [Google Workspace MCP](https://developers.google.com/workspace/guides/configure-mcp-servers) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| Delivery | Google hosted remote MCP; OAuth 2.0 |
| Rating | ⭐⭐⭐⭐ (**official**, **Developer Preview**) |

</div>

**What it does**: Google provides dedicated remote MCP servers for Gmail, Drive, Docs, Sheets, Slides, Calendar, Chat, and People.
**Audience**: people who want an official entry point for reading Workspace data or creating drafts, updating documents, and scheduling meetings.
**Notes**: this is a **Developer Preview**. OAuth 2.0 and user / organization governance apply; enable only the APIs and scopes the task needs.

### [taylorwilsdon/google_workspace_mcp](https://github.com/taylorwilsdon/google_workspace_mcp) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐⭐ (community-maintained broad Workspace MCP) |

</div>

**What it does**: Gmail, Calendar, Docs, Sheets, Slides, Drive, Chat, Forms, Tasks, Search — all in one MCP server.
**Audience**: people who need community features beyond the official Preview and are willing to maintain the OAuth setup.
**Notes**: community-maintained; broad coverage also means a broader permission surface. Start with read-only access and the smallest useful scope.

### [xing5/mcp-google-sheets](https://github.com/xing5/mcp-google-sheets) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ (Sheets-only) |

</div>

**What it does**: focused Google Sheets / Drive integration — create sheets, edit cells, query formulas.
**Audience**: people using only Google Sheets who don't want the full Workspace MCP.
**Notes**: narrower scope than `google_workspace_mcp`, but simpler setup.

</details>

---

## 4. Microsoft 365

Microsoft 365 integrations inherit your organization's permissions; for a work account, ask your administrator about the policy first.

<details markdown="1">
<summary>Expand selected entries for category 4</summary>

### [Softeria/ms-365-mcp-server](https://github.com/Softeria/ms-365-mcp-server) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ (full M365) |

</div>

**What it does**: M365 + Office services via Microsoft Graph API — Outlook, Teams, OneDrive, SharePoint.
**Audience**: enterprise M365 users wanting LLM-driven email replies, calendar lookups, OneDrive operations.
**Notes**: requires Azure AD app registration; corporate IT policies may block this.

### [ryaker/outlook-mcp](https://github.com/ryaker/outlook-mcp) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT (stated in `package.json`; no LICENSE file) |
| Rating | ⭐⭐⭐ (Outlook only) |

</div>

**What it does**: Outlook mail / calendar via Graph API.
**Audience**: people who only need Outlook, not the rest of M365.
**Notes**: narrower scope than `ms-365-mcp-server`.

### [merill/lokka](https://github.com/merill/lokka) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐ |

</div>

**What it does**: M365 + Microsoft Graph admin operations — Entra (AD), Intune, etc.
**Audience**: M365 system admins managing tenants / users / policies.
**Notes**: more useful for IT admins than end users.

</details>

---

## 5. Dev collaboration (GitHub / Atlassian / Slack…)

Collaboration tools may create issues, update PRs, or send messages; keep human approval for high-impact actions.

<details markdown="1">
<summary>Expand selected entries for category 5</summary>

### [github/github-mcp-server](https://github.com/github/github-mcp-server) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐⭐ (**official**) |

</div>

**What it does**: GitHub's official MCP — issues / PRs / repos / Actions / Codespaces.
**Audience**: GitHub users who need to look up repositories, organize issues, or assist with PR review.
**Notes**: prefer OAuth or a least-privilege token. Keep human approval before creating an issue, changing a PR, or triggering a workflow. To practice connecting an MCP server first, start with [B4 on Track B](../stages/05-claude-code-ecosystem.en.md).

### [sooperset/mcp-atlassian](https://github.com/sooperset/mcp-atlassian) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐⭐ (community-maintained Atlassian MCP) |

</div>

**What it does**: Connects Confluence and Jira through a community MCP server you can self-host.
**Audience**: teams that need self-hosting, custom authentication, or a deployment shape the official remote MCP does not support.
**Notes**: community maintained. Choose this or the official Atlassian remote MCP below after checking company IT policy and permission requirements.

### [Atlassian Rovo MCP](https://support.atlassian.com/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| Delivery | Atlassian hosted remote MCP; OAuth 2.1 |
| Rating | ⭐⭐⭐⭐⭐ (**Atlassian official**) |

</div>

**What it does**: Lets an MCP-capable client read and write Jira, Confluence, and Bitbucket Cloud according to user permissions.
**Audience**: teams using Atlassian Cloud.
**Notes**: OAuth 2.1 applies; review approval details before changing issues, pages, or repositories.

### [Slack MCP Server](https://docs.slack.dev/ai/mcp-overview/) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| Delivery | Slack official MCP Server |
| Rating | ⭐⭐⭐⭐⭐ (**Slack official**) |

</div>

**What it does**: Lets an AI app search Slack channels, send messages, manage canvases, and perform other Slack actions.
**Audience**: teams using Slack with an MCP-capable client.
**Notes**: this is not read-only; confirm organization policy and keep human approval before sending or changing content.

### [Linear MCP](https://linear.app/docs/mcp) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| Delivery | Linear hosted remote MCP; Streamable HTTP |
| Rating | ⭐⭐⭐⭐⭐ (**Linear official**) |

</div>

**What it does**: Queries or updates Linear issues, projects, and comments.
**Audience**: Linear users who manage sprints or backlogs.
**Notes**: use the official read-only option when needed; writes follow signed-in user permissions.

### [SaseQ/discord-mcp](https://github.com/SaseQ/discord-mcp) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐ |

</div>

**What it does**: Discord MCP — read/write channel messages, manage servers.
**Audience**: maintainers running OSS / community Discord servers.
**Notes**: requires Discord bot token; watch rate limits.

### [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐⭐ |

</div>

**What it does**: AI coding skill that turns codebases / SQL schemas / R scripts / shell scripts / docs / papers / images / videos into a queryable knowledge graph. Works across Claude Code, Codex, OpenCode, Grok Build, Gemini CLI.
**Audience**: engineers / researchers analyzing large codebases, tracking cross-file references, or asking questions across "app code + DB schema + infra" together.
**Notes**: cross-cutting tool — fits both dev collaboration (understanding existing codebases) and research workflow (turning any artifact into a graph). When stuck on a big codebase, use graphify to extract structure, then feed it back to Claude for reasoning.

### [upstash/context7](https://github.com/upstash/context7) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐⭐ (coding context) |

</div>

**What it does**: Finds documentation snippets by library and version, then puts them into the Agent's current context to reduce the chance of using an old API.
**Audience**: developers who write code across library versions and want to find relevant documentation before editing.
**Notes**: still check the version and original official documentation. It helps find material; it does not guarantee that every result is current or complete.

### [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐⭐ (code intelligence) |

</div>

**What it does**: Indexes a codebase into a queryable knowledge graph, so a coding agent can inspect structure, symbols, and call paths before returning to the actual code to verify them.
**Audience**: people running coding agents on large or unfamiliar repos who want fast orientation and lower token use.
**Notes**: re-index after big edits, since the graph can go stale; treat its answers as a fast first pass and verify load-bearing claims (who-calls-X / is-this-dead) against the actual code.

### [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Delivery | Local `stdio` (`npx -y claude-mem@17.18.1 mcp`); remote Streamable HTTP `https://cmem.ai/api/mcp` |
| Rating | ⭐⭐⭐⭐ (cross-session agent memory) |

</div>

**What it does**: Gives coding agents persistent cross-session memory via MCP. Uses 3-step progressive recall (`search` -> `timeline` -> `get_observations`) with per-project isolation to avoid context bloat. Configuring MCP alone lets any client query existing memories or invoke `save_memory` explicitly. Local `stdio` requires the one-time installer even for recall-only use; once installed, the MCP server starts the background local worker automatically, so you do not need to run a separate worker process. Selecting your host integration in the installer enables automatic session capture on Claude Code or OpenCode; on Codex, automatic capture additionally requires approving hooks via `/hooks` in an interactive session. For hosted recall over already-synced memories, connect directly via OAuth without running the local installer.
**Audience**: Developers using Claude Code or other MCP clients across long-running projects. Useful when you want prior decisions recalled without bloating context.
**Notes**: Local `stdio` uses SQLite Full-Text Search 5 (FTS5) with zero API key required. Requires Node.js `^20.19.0 || >=22.12.0` (excluding Node 21) and Bun `>=1.2.16`. Optional remote Streamable HTTP uses OAuth 2.1 Proof Key for Code Exchange (PKCE) and Dynamic Client Registration (DCR), with no static API key. Memory writes store session context locally or in your signed-in workspace, so review storage scope on sensitive repos.
**How to run**:

1. **Option A (Local `stdio`, Claude Code `.mcp.json`)**: First run the one-time installer in a terminal to initialize the local store and background worker (required even for local recall-only use; once installed, the MCP server starts the worker automatically, and Codex users only need to approve `/hooks` in an interactive session if they also want automatic session capture).
```bash
npx -y claude-mem@17.18.1 install
```
Then add this `mcpServers` JSON entry to Claude Code's `.mcp.json` (do not run `mcp` as a standalone terminal command). Other hosts use different config schemas: Codex uses `[mcp_servers.<name>]` in `config.toml`, and OpenCode uses its own `mcp` schema.
```json
{
  "mcpServers": {
    "claude-mem": {
      "command": "npx",
      "args": ["-y", "claude-mem@17.18.1", "mcp"]
    }
  }
}
```
2. **Option B (Hosted Streamable HTTP, Claude Code `.mcp.json`)**: If your memories are already synced, add this `mcpServers` JSON entry to Claude Code's `.mcp.json` (Codex and OpenCode require their own config schemas), then run `/mcp` in Claude Code and select `claude-mem` to complete browser sign-in via OAuth 2.1 PKCE + DCR — no local `install` needed.
```json
{
  "mcpServers": {
    "claude-mem": {
      "type": "http",
      "url": "https://cmem.ai/api/mcp"
    }
  }
}
```

<small>License and transport specs checked · 2026-12-24 UTC.</small>

</details>

---

## 6. Databases

Give database tools a read-only account first, limit the schema, and grant query and write access separately.

<details markdown="1">
<summary>Expand selected entries for category 6</summary>

### [googleapis/mcp-toolbox](https://github.com/googleapis/mcp-toolbox) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐⭐ (**Google official**, multi-DB) |

</div>

**What it does**: cross-DB MCP server — MySQL / PostgreSQL / Cloud SQL / Spanner / BigQuery.
**Audience**: engineers running databases on Google Cloud, or anyone needing multi-engine support.
**Notes**: open-source + Google-maintained; solid choice for production use.

### [bytebase/dbhub](https://github.com/bytebase/dbhub) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐⭐ (community multi-DB) |

</div>

**What it does**: zero-dependency, token-efficient multi-DB MCP — Postgres, MySQL, SQL Server, MariaDB, SQLite.
**Audience**: engineers who don't want the Google Cloud SDK and need cross-OSS-DB support.
**Notes**: overlaps with `googleapis/mcp-toolbox` but lighter weight.

### [supabase/mcp](https://github.com/supabase/mcp) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐⭐ (**Supabase official-community**) |

</div>

**What it does**: connect Supabase (Postgres, Auth, Storage, Edge Functions) to LLMs.
**Audience**: full-stack devs using Supabase as backend.
**Notes**: official community-maintained.

### [timescale/pg-aiguide](https://github.com/timescale/pg-aiguide) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐ (Postgres coding aid) |

</div>

**What it does**: MCP server + Claude plugin to help LLMs write better PostgreSQL code.
**Audience**: Postgres-heavy SQL writers / DBAs.
**Notes**: focused on "LLM writes better SQL", not just query execution.

### [benborla/mcp-server-mysql](https://github.com/benborla/mcp-server-mysql) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ (read-only MySQL) |

</div>

**What it does**: read-only MySQL MCP — let the LLM see schemas, run queries.
**Audience**: scenarios where the LLM should analyze production DBs but never modify them.
**Notes**: read-only is a safety feature, not a limitation.

### [mongodb-js/mongodb-mcp-server](https://github.com/mongodb-js/mongodb-mcp-server) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐ (**MongoDB official**) |

</div>

**What it does**: MongoDB and MongoDB Atlas Cluster MCP server.
**Audience**: engineers using MongoDB / Atlas.
**Notes**: `mongodb-js` is MongoDB's official GitHub org.

### [redis/mcp-redis](https://github.com/redis/mcp-redis) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ (**Redis official**) |

</div>

**What it does**: official Redis MCP — natural-language operations on Redis and Redis Stack (Vector / Search / JSON).
**Audience**: people using Redis as cache / vector DB / queue.
**Notes**: officially maintained; includes vector search.

### [awslabs/mcp](https://github.com/awslabs/mcp) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐ (**AWS official**) |

</div>

**What it does**: AWS's first-party MCP servers (Lambda / S3 / DynamoDB / CloudWatch / Cost Explorer and more).
**Audience**: teams on AWS who want agents to query / operate their cloud.
**Notes**: officially maintained by AWS; uses your existing AWS login (CLI profiles / IAM roles), no separate token to manage.

</details>

---

## 7. Browser automation / web scraping

Browser tools act on real websites; set extra limits for logins, payments, publishing, and file downloads.

<details markdown="1">
<summary>Expand selected entries for category 7</summary>

### [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐⭐ (**Microsoft official**) |

</div>

**What it does**: Playwright MCP server — let the LLM open browsers, click buttons, fill forms, scrape pages.
**Audience**: anyone doing E2E automation, cross-site integration, scraping behind logins.
**Notes**: Playwright is an official project; evaluate it alongside the browser permissions and login flows your task needs.

### [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | BSD-3-Clause |
| Rating | ⭐⭐⭐⭐⭐ (**Chrome official**) |

</div>

**What it does**: Let a coding assistant inspect page load times, network requests, and console messages.
**Audience**: Developers trying to find out why a page is slow or a button does nothing.
**Example**: On a test page, ask the assistant to use Chrome DevTools MCP to click Save. Have it check for a network request and any console errors.

<small>License checked · 2026-12-15 UTC</small>

### [firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐⭐ (**Firecrawl official**) |

</div>

**What it does**: Firecrawl's official MCP — large-scale web scraping + search + structured extraction.
**Audience**: people scraping large amounts of web data for training / RAG / research.
**Notes**: requires Firecrawl API key (has a free tier).

### [browserbase/mcp-server-browserbase](https://github.com/browserbase/mcp-server-browserbase) ⭐⭐⭐⭐ (⚠️ archived)

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐ (**Browserbase official**, ⚠️ archived) |

</div>

**What it does**: Browserbase's official MCP, paired with Stagehand for cloud-based browser automation.
**Audience**: people whose local browser automation is too heavy / who need parallel cloud sessions.
**Notes**: commercial service (free tier exists); complementary to Playwright MCP (local vs cloud).

</details>

---

## 8. Design (Figma / Excalidraw)

Design tools may change real assets; copy a test file first, then let the Agent edit it.

<details markdown="1">
<summary>Expand selected entries for category 8</summary>

### [Canva MCP](https://www.canva.dev/docs/mcp/) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| Delivery | Canva hosted remote MCP; `https://mcp.canva.com/mcp` |
| Rating | ⭐⭐⭐⭐⭐ (**Canva official**) |

</div>

**What it does**: Lets an AI assistant create, edit, search, and export Canva designs, and work with assets, brands, and comments.
**Audience**: people who want to operate Canva while following existing design permissions.
**Notes**: each user authenticates; operations follow asset and design permissions, and some features vary by plan. Review high-impact edits before approving them.

### [GLips/Figma-Context-MCP](https://github.com/GLips/Figma-Context-MCP) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐⭐ (community-maintained design-to-code MCP) |

</div>

**What it does**: feed Figma layout info to coding agents — read design files, expose component structure, let Grok Build (formerly Cursor) / Claude Code generate matching React components.
**Audience**: front-end devs going from Figma designs to component code.
**Notes**: requires a Figma access token. Start with a test file and least privilege while checking whether it fits your design-to-code workflow.

### [excalidraw/excalidraw-mcp](https://github.com/excalidraw/excalidraw-mcp) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT (stated in the README; no LICENSE file) |
| Rating | ⭐⭐⭐⭐⭐ (**Excalidraw official**) |

</div>

**What it does**: streamable Excalidraw MCP — let LLMs draw architecture diagrams and flowcharts directly.
**Audience**: anyone writing design docs / system architecture / flowcharts who wants Claude to draw from text.
**Notes**: official Excalidraw; output imports straight into Excalidraw for editing.

### [yctimlin/mcp_excalidraw](https://github.com/yctimlin/mcp_excalidraw) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ (alternative Excalidraw) |

</div>

**What it does**: MCP server + Claude Code Skill, real-time canvas sync, create / edit / export.
**Audience**: people who need real-time canvas sync and programmatic operation.
**Notes**: complementary to the official; community-maintained.

### [pbakaus/impeccable](https://github.com/pbakaus/impeccable) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐⭐ |

</div>

**What it does**: "**The design language that makes your AI harness better at design.**" A vocabulary / pattern set that helps AI agents produce UI / visual output that escapes the generic "AI-generated" feel.
**Audience**: developers using AI to generate UI / mockups / visual designs but getting generic results; front-end + AI workflows.
**Notes**: not an MCP server or Skill bundle — it's a **design language** reference. Feed AI the higher-quality design vocabulary and it produces better output.

</details>

---

## 9. Monitoring / observability

Observability tools can see traces and logs; do not send secrets, personal data, or full customer content to them directly.

<details markdown="1">
<summary>Expand selected entries for category 9</summary>

### [grafana/mcp-grafana](https://github.com/grafana/mcp-grafana) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐⭐ (**Grafana official**) |

</div>

**What it does**: Grafana's official MCP — query dashboards / metrics / alerts from the LLM.
**Audience**: SREs / DevOps using Grafana for metrics.
**Notes**: "why did this dashboard line drop?" — ask, and the LLM pulls metrics for the answer.

### [getsentry/toolkit](https://github.com/getsentry/toolkit) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | FSL-1.1-Apache-2.0 |
| Rating | ⭐⭐⭐⭐ (**Sentry official**) |

</div>

**What it does**: query Sentry error events / issues / traces from LLMs.
**Audience**: engineers using Sentry for production errors.
**Notes**: "show me last week's stack trace for this error" works directly in Claude Code.
The former `getsentry/sentry-mcp` repository is now `getsentry/toolkit`, the same project (checked 2026-10-02). Sentry MCP still uses the name `sentry-mcp` and package `@sentry/mcp-server`.
The license restricts Competing Use; it is not a blanket current Apache-2.0 license. Check the terms for the version used.

### [winor30/mcp-server-datadog](https://github.com/winor30/mcp-server-datadog) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐ (community Datadog) |

</div>

**What it does**: Datadog API MCP — monitors / logs / metrics.
**Audience**: Datadog users while there's no official Datadog MCP yet.
**Notes**: likely to be replaced once Datadog ships an official MCP.

</details>

---

## 10. Media / streaming (YouTube / Spotify)

Media tools are often limited by account, region, copyright, and API quotas; check the terms of service first.

<details markdown="1">
<summary>Expand selected entries for category 10</summary>

### [varunneal/spotify-mcp](https://github.com/varunneal/spotify-mcp) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it does**: connect LLMs to Spotify — play tracks, manage playlists, query history.
**Audience**: anyone integrating playback control or text → music workflows with Claude Code.
**Notes**: requires Spotify Premium (API restriction).

### [kimtaeyoon83/mcp-server-youtube-transcript](https://github.com/kimtaeyoon83/mcp-server-youtube-transcript) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ (YouTube transcripts) |

</div>

**What it does**: pull YouTube video transcripts into the LLM for summary / translation / RAG.
**Audience**: people using video as study material, batch-summarizing YouTube content.
**Notes**: depends on YouTube auto-captions; non-English transcripts are hit-or-miss.

### [ZubeidHendricks/youtube-mcp-server](https://github.com/ZubeidHendricks/youtube-mcp-server) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ (full YouTube API) |

</div>

**What it does**: full YouTube API MCP — beyond transcripts, also video management, Shorts, analytics.
**Audience**: YouTube creators automating channel management.
**Notes**: requires YouTube Data API key + OAuth.

</details>

---

## 11. Chinese-language ecosystem

Chinese-community projects meet local platform and language needs; check recent maintenance and the license, even for small projects.

<details markdown="1">
<summary>Expand selected entries for category 11</summary>

### [leemysw/feishu-docx](https://github.com/leemysw/feishu-docx) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐ |

</div>

**What it does**: bidirectional Feishu (Lark) docs / sheet / bitable ↔ Markdown, with OAuth 2.0, CLI, TUI, Claude Skills.
**Audience**: Chinese-language users on Feishu / Lark wanting to bridge Lark content with Claude Code.
**Notes**: community maintained. Lark APIs, OAuth scopes, and supported features can change; check the current documentation and start in a test space.

### [netease-youdao/LobsterAI](https://github.com/netease-youdao/LobsterAI) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it does**: NetEase Youdao's product-style Agent demonstrates workflow automation, cross-app coordination, and file processing.
**Audience**: people evaluating a Chinese interface and integrations with mainland Chinese services.
**Notes**: this is a complete Agent product, not a Skill or MCP server. Check the current project documentation for supported integrations, permissions, and deployment options.

### [QwenLM/Qwen-Agent](https://github.com/QwenLM/Qwen-Agent) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐⭐ |

</div>

**What it does**: Alibaba's official Qwen agent framework — RAG, tool use, code interpreter, multi-agent, MCP-compatible. Defaults to Qwen models but swappable to other LLMs.
**Audience**: developers using Qwen / Tongyi as primary LLM; teams that want a Chinese-native agent framework (examples + docs are bilingual but Chinese-first).
**Notes**: MCP compatibility and replaceable models are the main teaching points; check current releases, examples, and supported hosts before adopting it.

### [coze-dev/coze-studio](https://github.com/coze-dev/coze-studio) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐⭐ |

</div>

**What it does**: open-source release of ByteDance Coze — no-code agent builder (workflow / plugin / knowledge / memory), self-hosted or cloud.
**Audience**: teams building agents without writing code; engineers wanting a reference implementation of an enterprise agent platform (RAG, workflow, memory, plugin system).
**Notes**: built on Coze's in-house Eino framework; connects to OpenAI / Claude / Qwen / domestic Chinese LLMs. Powers both the international (coze.com) and mainland (coze.cn) products.

### [coze-dev/coze-loop](https://github.com/coze-dev/coze-loop) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it does**: Coze's agent observability + evaluation platform — trace, debug, eval, prompt management. The back half of the agent dev lifecycle.
**Audience**: teams whose agents are running in production and need monitoring; developers wanting to see how "agent eval / observability" can be designed.
**Notes**: peer to LangSmith / Arize Phoenix; OSS release is self-hostable.

### [liaokongVFX/LangChain-Chinese-Getting-Started-Guide](https://github.com/liaokongVFX/LangChain-Chinese-Getting-Started-Guide) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | unspecified |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it does**: Chinese-language LangChain getting-started guide — covers basics, prompts, memory, agents, chains, and applied examples. It is a structured Chinese learning resource.
**Audience**: Chinese-language users who want LangChain but find the English docs heavy; readers who want to understand LangChain's design before committing to the framework.
**Notes**: no formal license (content is openly readable); LangChain itself moves fast — some APIs in the guide may diverge from the latest version.

### [chatchat-space/Langchain-Chatchat](https://github.com/chatchat-space/Langchain-Chatchat) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it does**: LangChain-based open-source knowledge-base QA system — local deployment, supports multiple vector stores, end-to-end RAG example.
**Audience**: Chinese teams who want RAG without building it from scratch; scenarios requiring local-only deployment (no cloud LLM).
**Notes**: useful for reading the end-to-end structure of a locally deployed RAG system. Maintenance has slowed; before using it for a new project, check the current branch, dependencies, and issues, and treat it primarily as a reference implementation.

### [usewhale/whale](https://github.com/usewhale/whale) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐ |

</div>

**What it does**: Terminal AI coding assistant optimized for DeepSeek models — supports MCP server integration, Claude-style Skills, conversation caching, written in Go.
**Audience**: Chinese developers who use DeepSeek as their primary LLM; those who want a terminal tool without the full Claude Code stack.
**Notes**: One of the few open-source tools with DeepSeek-specific optimization; MCP + Skills dual support allows incremental capability expansion.

### [simonlin1212/a-stock-data](https://github.com/simonlin1212/a-stock-data) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it does**: China A-share data Skill that wraps mootdx, EastMoney, akshare, iwencai, and other sources as a data entry point an AI coding assistant can call.
**Audience**: Chinese developers using Claude Code / Codex / OpenClaw for investment research or quantitative analysis; those who don't want to build data-fetching logic from scratch.
**Notes**: community implementation. Data-source terms, stability, and fields can change; verify the original data and licenses before investment research. Check the project's current documentation for compatible hosts.

> Looking for WeChat / DingTalk integrations? Today the mainstream is chatbot frameworks (e.g., zhayujie/CowAgent), not pure MCP servers. Will add when proper MCPs emerge.

### [MoonshotAI/Kimi-K2](https://github.com/MoonshotAI/Kimi-K2) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Modified MIT |
| Rating | ⭐⭐⭐ |

</div>

**What it does**: Moonshot's Kimi K2 open-weight LLM series — open weights + OpenAI/Anthropic-compatible API, oriented toward agentic / coding / long-horizon tasks; usable as a backend model for an agent stack.
**Audience**: Chinese developers who want to run agent / coding workflows on a domestic open model, or to self-host open weights.
**Notes**: License is Modified MIT (standard MIT + added large-scale-commercial clauses) — read the original LICENSE before commercial use; weights are also available on Hugging Face.

### [zai-org/GLM-4.5](https://github.com/zai-org/GLM-4.5) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐ |

</div>

**What it does**: Zhipu (Z.ai)'s GLM-4.5 open model — positioned as Agentic, Reasoning, and Coding (ARC) foundation models; open weights + API, usable as a backend for agent / tool use / coding.
**Audience**: Chinese developers evaluating domestic open agentic models, or who need weights under a permissive license (Apache-2.0).
**Notes**: zai-org is Zhipu's open-source org; use the official repo and its Hugging Face organization page as the current entry points for the series and its weights.

</details>

---
<a id="12-other-common-cloudflare--stripe"></a>

## 12. Other common tools (Cloudflare / Stripe…)

This group spans many services; choose by task, and do not install them all at once just because they are 'common'.

<details markdown="1">
<summary>Expand selected entries for category 12</summary>

### [cloudflare/mcp-server-cloudflare](https://github.com/cloudflare/mcp-server-cloudflare) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐⭐ (**Cloudflare official**) |

</div>

**What it does**: Cloudflare's official MCP — Workers, Pages, R2, KV, D1, DNS, Zero Trust.
**Audience**: anyone running edge / serverless on Cloudflare.
**Notes**: officially maintained; compare its permissions and supported operations with the edge workflows you need.

### [stripe/ai](https://github.com/stripe/ai) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ (**Stripe official**) |

</div>

**What it does**: Stripe's official AI agent toolkit, includes an MCP server — handle payments, subscriptions, refunds, customers.
**Audience**: developers wiring payment / billing into agent flows.
**Notes**: ⚠️ this is real money. Test thoroughly in sandbox before going to production.

### [ComposioHQ/composio](https://github.com/ComposioHQ/composio) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐⭐ (many tool-integration hub) |

</div>

**What it does**: a platform (SDKs + MCP servers) that connects agents to many apps (Slack / GitHub / Gmail / Salesforce / Notion…) and handles the logins for you, so you don't build a separate connector for each one.
**Audience**: teams whose agents need broad API coverage without maintaining dozens of separate MCP servers.
**Notes**: provides MCP servers + Python / TypeScript SDKs; connect to Claude Code via MCP. A "tool aggregator" (compare with n8n / Zapier for automation).

<a id="vercel-skills"></a>

### [Vercel Skills](https://github.com/vercel-labs/skills) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it teaches**: a **command-line interface (CLI)** lets you control a program with text commands in a terminal.
Vercel Skills uses this interface to manage skills.
Use `npx skills find`, `add`, and `update` to find, install, and update Agent Skills.
This CLI manages skills; it is not an MCP Server or model.
**Who it is for**: people managing skills across supported coding agents who will inspect each source and permission boundary.
**Notes**: installation or update is not a safety review. It does not guarantee support in every host.
This page reviewed the following commit:
[`13e4063a1cf913f5606d57d42ab83a86f5001e04`](https://github.com/vercel-labs/skills/commit/13e4063a1cf913f5606d57d42ab83a86f5001e04).
Review again after updating.
The official README says the CLI collects anonymous usage records (usage telemetry).
Set `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` to opt out.

---

### [morluto/jacobian](https://github.com/morluto/jacobian) ⭐⭐⭐ (⚠️ submitted by its author)

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐ |

</div>

**What it teaches**: a directly installable math MCP server for practicing agent calls to composable, exact computations across polynomial maps, linear algebra, and graph algorithms.
**Who it's for**: researchers and developers who want to add mathematical computation to MCP workflows or have agents work with structured mathematical problems.
**Notes**: a Python project, but the launcher ships on npm, which is why it starts with `npx`. Provides an MCP server, CLI, and Python library. Start with a local MCP configuration and use the native Python API when needed.
**How to run**:
```bash
npx -y jacobian mcp
```

---

### [Heym](https://github.com/heymrun/heym) ⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | NOASSERTION (MIT + Commons Clause) |
| Rating | ⭐⭐ |

</div>

**What it teaches**: Expose selected workflows through a named MCP server and compare that workflow boundary with the broader authority of `heym_chat`.
**Who it's for**: Agent developers who want to serve workflow tools from their own infrastructure and study the permission boundary of an MCP integration.
**Notes**: Requires a self-hosted Heym instance and OAuth or an API key. Workflow tools may write to external services.
**Start with**: Create a named server, assign only the workflows needed for the task, and leave Heym Capabilities (`heym_chat`) disabled.
**Permissions**: The default server lists `get_user_memory` and `set_user_memory` even when `heym_chat` is off. Named servers do not list these standalone memory tools. Enabling `heym_chat` grants broader management operations beyond the selected workflow list. It can modify workflows and data, and its test runs have real side effects.
**License limits**: Source-available, subject to Commons Clause restrictions. Read the linked terms before use.
**Verification**: Tested on 2026-11-25 UTC by running the commands below in zsh on v0.0.165. The named server listed only `echo_text`, and the default server also listed the two memory tools. Cleanup left none of this run's containers, network or volumes. A second run, with an earlier demo's network, container and volume still present, stopped at the first step and left them in place. OAuth clients and `heym_chat` were not tested.
**How to run**: a throwaway instance pinned to v0.0.165 and reachable only from this machine.
```bash
# Each step runs only if the previous one worked. Containers get no fixed names,
# and cleanup removes only the IDs this run created. If heym-mcp-demo exists, nothing starts.
net= db= app=
net=$(docker network create heym-mcp-demo) &&
db=$(docker run -d --rm --network "$net" --network-alias db \
  -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=heym postgres:16-alpine) &&
for i in $(seq 1 60); do
  docker exec "$db" pg_isready -q -h 127.0.0.1 -U postgres 2>/dev/null && break
  sleep 1
done &&
docker exec "$db" pg_isready -q -h 127.0.0.1 -U postgres 2>/dev/null &&
app=$(docker run -d --rm --network "$net" -p 127.0.0.1:4017:4017 \
  -e DATABASE_URL=postgresql+asyncpg://postgres:postgres@db:5432/heym \
  -e SECRET_KEY="$(python3 -c 'import secrets; print(secrets.token_urlsafe(32))')" \
  -e ENCRYPTION_KEY="$(python3 -c 'import secrets; print(secrets.token_hex(32))')" \
  ghcr.io/heymrun/heym:0.0.165) ||
echo "Stopped before Heym started: a step failed, or Postgres was not ready within 60 s. Run the cleanup below."
```

Open `http://localhost:4017` in your browser and create a local test account. Create **Echo text**, connect **Input** to **Output**, and enter `$start.body.text` as the **Message Template**. In the **MCP / A2A** tab, create a named server and assign only Echo text. Keep **Heym Capabilities** off.

Copy the server’s **MCP Endpoint** and **API Key**. Replace the two placeholders below, then run the request.

```bash
curl -s "<MCP Endpoint>" -H "X-MCP-Key: <API Key>" -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

**Expected result**: the named server's `tools/list` returns only `echo_text`.

**Clean up the demo.** Use the terminal where you started Heym so the cleanup can find the containers and network created by this run.

```bash
# Cleanup: remove only this run's containers and network; --rm and -v also delete their anonymous volumes
vols=($(docker container inspect -f '{{range .Mounts}}{{if eq .Type "volume"}}{{.Name}} {{end}}{{end}}' $app $db 2>/dev/null))
[ -n "$app$db" ] && docker rm -f -v $app $db; [ -n "$net" ] && docker network rm "$net"
# Check: once this run's containers, network and volumes are gone, this line prints nothing
for id in $app $db $net "${vols[@]}"; do docker inspect "$id" >/dev/null 2>&1 && echo "still there: $id"; done
```
**Documentation and terms**: [MCP setup](https://github.com/heymrun/heym/blob/v0.0.165/frontend/src/docs/content/tabs/mcp-tab.md); [License terms](https://github.com/heymrun/heym/blob/main/LICENSE).

<small>Contributor tested v0.0.165 · 2026-11-25 UTC. License and documentation checked · 2026-12-07 UTC.</small>

</details>

---

<a id="13-research-workflow-skills-academic--paper--literature"></a>

## 13. Research workflow Skills (academic / paper / lit)

Research Skills can organize literature and writing workflows; the researcher remains responsible for citations, source data, and academic integrity.

<details markdown="1">
<summary>Expand selected entries for category 13</summary>

> ⚠️ **Maintainer's own projects**: these are research tools the repo maintainer [@WenyuChiou](https://github.com/WenyuChiou) uses and has published. Inclusion is based on the workflow problem solved, not popularity; evaluate them against your research requirements, data, and host.

### [WenyuChiou/ai-research-skills](https://github.com/WenyuChiou/ai-research-skills) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐⭐ (full research workflow) |

</div>

**What it does**: Uses a set of research Skills to cover literature triage, research design, project context, manuscript writing, and multi-AI delegation, distributed through a marketplace.
**Audience**: grad students / postdocs wanting a complete "research workflow" skill set in one drop.
**Notes**: marketplace format, aligns with the plugin/marketplace concept taught in 5.4 of B4.

### [WenyuChiou/academic-writing-skills](https://github.com/WenyuChiou/academic-writing-skills) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐ (narrow but deep) |

</div>

**What it does**: rigorous academic paper writing / revision / submission skill for Claude Code. Field-agnostic, customizable per-paper via journal_format.md and style_overrides.md.
**Audience**: researchers actively writing / revising papers who want to automate banned-word audit, figure-text coupling, submission checklists.
**Notes**: use it through the complete marketplace, or install it separately by following the current official instructions.

### [WenyuChiou/zotero-skills](https://github.com/WenyuChiou/zotero-skills) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it does**: Zotero CLI skill — programmatically search, add, classify, annotate references.
**Audience**: Zotero users wanting Claude Code to organize their library directly.
**Notes**: complementary to [`MuiseDestiny/zotero-gpt`](https://github.com/MuiseDestiny/zotero-gpt) — that one is a Zotero plugin (chat inside Zotero), this one is a CLI / Skill (operate Zotero from Claude Code).

### [WenyuChiou/research-hub](https://github.com/WenyuChiou/research-hub) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it does**: AI-operable research workspace integrating Zotero, Obsidian, and Gemini Notebook (formerly NotebookLM), with several interfaces.
**Audience**: researchers using Zotero, Obsidian, and Gemini Notebook (formerly NotebookLM) together.
**Notes**: complementary to single-tool MCPs (mcp-obsidian, notion-mcp, etc.) — this is a hub that integrates multiple tools.

</details>

---
<a id="14-multi-llm-delegation-skills"></a>

## 14. Skills that hand work to other models

Delegation tools need clear files, budgets, acceptance checks, and stop conditions. A second model does not automatically make an answer correct.

<details markdown="1">
<summary>Expand selected entries for category 14</summary>

> ⚠️ **Maintainer's own projects**: these delegation skills come from the maintainer's daily workflow. Inclusion depends on whether each entry can bound responsibility, inputs, outputs, and acceptance—not popularity. Multi-LLM tools change quickly; evaluate them with the production framework in C4.

<!-- not-an-entry -->

### How delegation skills compose

The skills below can work together, but each one needs a clear task boundary and acceptance check. One plans and writes the brief, one follows it, and one checks the result against the checklist. If an item fails, it goes back. To practice the checking step, [ask a second agent to find the mistake](../stages/review-and-trim.en.md#review).

Do not turn model names into permanent job titles. First check the current models, tools, and costs; then assign **design / review, implementation, and long-form synthesis** to the suitable executors. Use the same acceptance criteria for the final result.

### [WenyuChiou/codex-delegate](https://github.com/WenyuChiou/codex-delegate) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it does**　Claude Code plans the work, Codex CLI makes the changes and Claude Code checks them. For example, replace an old command in one guide. Check the change before applying it to nine more guides as a batch edit. This Skill also supports refactoring across files and generating boilerplate.
**Audience**: developers wanting to save tokens / accelerate large-scale mechanical edits; learners who want to verify "multi-agent isn't just a buzzword".
**Use it for**: applying one transform across many files, generating test scaffolds, porting an existing pattern, or writing migration scripts.
**Don't use for**: tasks without a clear responsibility boundary or acceptance criteria, or tasks that still need an independent security review.
**Notes**: treat it as a bounded executor, not a permanent job assigned to one model. Validate the result with the same acceptance criteria.

### [WenyuChiou/gemini-delegate-skill](https://github.com/WenyuChiou/gemini-delegate-skill) ⭐⭐⭐ (⚠️ archived 2026-07)

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐ (⚠️ archived) |

</div>

**What it does**: Historical Claude Code delegation skill that sent long-form, cross-document, or CJK tasks to another CLI executor.
**Audience**: maintainers of older setups and readers studying early multi-LLM delegation patterns.
**Use it for**: history and migration reference only.
**Don't use for**: new work; the repository is archived and is not a current installation starting point.
**Notes**: do not preserve its old fixed model roles. Use a maintained delegation entry that fits the current host and can be checked against explicit acceptance criteria.

### [WenyuChiou/agent-collab-skills](https://github.com/WenyuChiou/agent-collab-skills) ⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐ (experimental — treat as reference) |

</div>

**What it does**: Claude Code marketplace for multi-agent collaboration — task splitter, output reconciler, adversarial debate, shared memory, acceptance gate.
**Audience**: people coordinating multiple delegates who want to see one way of packaging multi-agent coordination into a marketplace.
**Notes**: **experimental** — don't treat this as a framework ready for production use. It's the maintainer's own setup made public as a reference. For multi-agent frameworks built for production, see LangGraph / Microsoft Agent Framework / CrewAI in C4.

</details>

---

## 15. Finance / trading agents

Finance tools may touch real assets and high-risk decisions; this catalog only offers research entry points and is not investment advice.

> ⚠️ **Application-domain section**: agents applied to quantitative trading, hedge-fund simulation, and automated order placement. The two entries here are Apache-2.0 and MIT, but licensing across this category varies widely — verify each repo before reuse. **Caveat**: real-money trading agents carry significant risk; listed here for agent-design study, not as investment advice.

<details markdown="1">
<summary>Expand selected entries for category 15</summary>

### [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐ |

</div>

**What it does**: a multi-agent LLM framework for financial trading decisions, with bull / bear / fundamentals / technicals / risk agents collaborating.
**Audience**: learners studying how multi-agent systems split analytical work; quant researchers experimenting with LLM augmentation of existing pipelines.
**Notes**: Apache-2.0 — modification and commercial use permitted (retain license notice). **Not investment advice — do not run on real funds directly.**

### [virattt/ai-hedge-fund](https://github.com/virattt/ai-hedge-fund) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐ |

</div>

**What it does**: a multi-role AI hedge-fund simulation where bull / bear / fundamentals / technicals / risk agents collaborate to produce trade recommendations.
**Audience**: C4 multi-agent learners wanting a complete application example; people interested in the agent × finance crossover.
**Notes**: MIT-licensed; same caveat as above. **Simulation only — not investment advice.**

</details>

---

## 16. Web search / retrieval

Search tools send your queries to outside services; think about sensitive terms, quotas, and source quality first.

<details markdown="1">
<summary>Expand selected entries for category 16</summary>

### [exa-labs/exa-mcp-server](https://github.com/exa-labs/exa-mcp-server) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ (**Exa official**) |

</div>

**What it does**: Exa's official MCP — LLM / agent-oriented web search (neural + keyword) that returns clean results to feed straight into prompts.
**Audience**: people doing research / fact-check / online RAG retrieval — semantic search shines for "concept-related" queries, less so for pure keyword lookups.
**Notes**: requires an Exa API key.

### [tavily-ai/tavily-mcp](https://github.com/tavily-ai/tavily-mcp) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT |
| Rating | ⭐⭐⭐⭐ (LLM search MCP) |

</div>

**What it does**: wraps the Tavily search API as MCP, giving an Agent search results and sources.
**Audience**: beginners who want an Agent to search the web and then verify the source content separately.
**Notes**: requires a Tavily API key. Plans and quotas can change; check the current official documentation.

### [last30days](https://github.com/mvanhorn/last30days-skill) ⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | MIT <small>(Verified 2026-11-25 UTC)</small> |
| Rating | ⭐⭐⭐ (Multi-source search skill) |

</div>

**What it does**: combines recent multi-source search, deduplication, and ranking in one skill. Compare the summary with the original links to see how ranking affects what you read first.
**Audience**: readers moving from a single search API to multi-source research.
**Notes**: Practise with a public topic. Start with the [v4.6.0 configuration guide](https://github.com/mvanhorn/last30days-skill/blob/64b1f006f800640022ce07f51de5ce56aad34b76/CONFIGURATION.md). In a clean environment, select only Hacker News and GitHub and disable browser cookies. Both sources receive your query. Check what the original links say before trusting popular results.<br><small>Tested 2026-11-25 in a Python 3.12 container with no keys or logins. A public search for “Python 3.15” returned 6 Hacker News and 2 GitHub results.</small>

</details>

---

## 17. Security / MCP governance

Security governance tools narrow an Agent's permissions and execution scope; build your own threat model before relying on them in production.

<details markdown="1">
<summary>Expand selected entries for category 17</summary>

### [trailofbits/skills](https://github.com/trailofbits/skills) ⭐⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | CC-BY-SA-4.0 |
| Rating | ⭐⭐⭐⭐⭐ (**official Trail of Bits**) |

</div>

**What it does**: the official Claude Code plugin marketplace from security firm Trail of Bits, carrying the skills they use themselves for security analysis, testing, and vulnerability research.
**Audience**: people who want an agent to help with code audits, vulnerability analysis, and security testing; also anyone curious how a professional security team encodes its own methodology as skills.
**Notes**: install with `/plugin marketplace add trailofbits/skills`; Codex supports the same marketplace directly. The license is **CC-BY-SA-4.0** (share-alike), so derivative work ships under the same terms; check that before commercial integration.

### [stacklok/toolhive](https://github.com/stacklok/toolhive) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it does**: runs every MCP server in an isolated container, replaces local credentials with a minimal permission file, and adds audit logs plus configurable identity and access policy. Ships a Kubernetes operator as well.
**Audience**: teams where everyone has installed their own pile of MCP servers and somebody now has to answer "who installed what, and which credentials can it reach".
**Notes**: Go project, available as a desktop app and a CLI. Open-source ToolHive and Stacklok's enterprise product are separate, so check which features sit on which side.

### [OpenShell](https://github.com/ai-openshell/openshell) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it does**: a sandboxed execution environment for autonomous agents, with declarative policy over files, network and processes. Claude Code and Codex run inside it unmodified; OpenClaw goes through NemoClaw, the next entry below.
**Audience**: people who want an agent to actually execute commands without handing it the whole machine.
**Notes**: Requires Docker, Podman, or host virtualization. The Windows WSL 2 path is experimental. Verify the isolation boundaries in a test environment before production use. The split against `toolhive`: toolhive governs MCP servers, this governs the Agent's own execution boundary.

### [nolabs-ai/nono](https://github.com/nolabs-ai/nono) ⭐⭐⭐⭐

<div align="center" markdown="1">

| Field | Value |
|:---|:---|
| License | Apache-2.0 |
| Rating | ⭐⭐⭐⭐ |

</div>

**What it does**: confines agents using the operating system's own isolation (Linux Landlock, macOS Seatbelt), with no daemon and no container.
**Audience**: people who want a sandbox without installing a whole container runtime for it.
**Notes**: Rust project, maintained by the team behind Sigstore. Going container-free is the main trade against OpenShell: faster to start, but the isolation is only as strong as what the OS provides.

</details>

---

## What’s not here?

If your integration isn't above, check these catalogs first:

- [Official MCP Registry](https://registry.modelcontextprotocol.io/) — find published MCP servers, then check the maintainer, permissions, license, and current status
- [`wong2/awesome-mcp-servers`](https://github.com/wong2/awesome-mcp-servers) — community MCP server catalog with many entries by category
- [`punkpeye/awesome-mcp-servers`](https://github.com/punkpeye/awesome-mcp-servers) — another MCP server catalog, complementary
- [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) — official reference implementations for learning how MCP works; not production recommendation material.
- [`travisvn/awesome-claude-skills`](https://github.com/travisvn/awesome-claude-skills) — Claude Skills catalog

### Want to add something?

1. Open an issue with the repo link, why it should be added, and which category it fits.
2. Or open a PR with its source, license or service status, editorial rating, purpose, audience, permissions, and limits.
3. Explain which learning gap it fills; popularity numbers alone do not prove quality or safety.

Read [`resources/style-guide.en.md`](style-guide.en.md) and [`CONTRIBUTING.en.md`](../CONTRIBUTING.en.md) before submitting.

---

## Notes for anyone helping out later

Not an SLA — just "do what you can" guidance:

- Treat vendor documentation or the canonical repo as the source for official status, licensing, permissions, and hosted endpoints.
- CI periodically scans repository redirects, archive status, HTTP errors, and freshness signals. A warning still needs human judgment; do not remove a stable tool only because it has not released recently.
- Define the reader's task and safety boundary before opening a new category, then add verifiable official or high-quality community entries.
- Apply the same rule to Chinese-community tools: a newly added third-party GitHub repo needs at least 1,000 stars, plus checks for learning value, maintenance, licensing, and permissions. Official documentation, standards, and irreplaceable canonical sources are exempt.
- Make each step clear to beginners. Keep the technical terms, limits and sources accurate.
