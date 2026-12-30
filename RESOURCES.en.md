# Related Resources

> [繁體中文](./RESOURCES.md) | [简体中文](./RESOURCES.zh-Hans.md) | **English**

> [← Back to the main route](README.en.md)

## 📌 Choose what you want to do now

Optional guides　[Getting started with GitHub](resources/github-guide.en.md) · [Your first Python example](resources/first-python.en.md)

You do not need to read the whole list. Pick the task you want to do now:

<div align="center" markdown="1" class="reader-table-picker reader-table-picker--task" role="region" tabindex="0" aria-label="Choose resources by need">

| I want to… | Start here |
|:---|:---|
| Learn AI agents from the beginning | [Stage 0](stages/00-foundations.en.md)<br>⭐⭐⭐⭐⭐ |
| Understand how models learn and answer questions | [Model training guide](resources/model-training-guide.en.md)<br>⭐⭐⭐⭐⭐ |
| Look up an unfamiliar term | [Glossary](resources/glossary.en.md)<br>⭐⭐⭐⭐⭐ |
| Choose a CLI agent | [CLI agents guide](resources/cli-agents-guide.en.md)<br>⭐⭐⭐⭐ |
| Connect an Agent to external tools | [MCP / Skills catalog](resources/mcp-skills-catalog.en.md)<br>⭐⭐⭐⭐⭐ |
| Build a small project step by step | [Cookbook](resources/cookbook.en.md)<br>⭐⭐⭐⭐ |

</div>

<a id="three-core-terms-mcp--skills--plugins"></a>
## 🧩 Three core terms: MCP, Skill, and Plugin

**MCP (Model Context Protocol)** is an open standard that lets different AI assistants connect to data and tools in the same way. What an assistant can do depends on server settings, account permissions and the actions you approve.

A **Skill** lists steps an assistant can follow again. It can also include scripts, templates and references. Assistants may store and load Skills differently.

Some assistants let you install a **Plugin** to add several features at once. It can include Skills, commands, actions that run when an event occurs (hooks), or MCP settings. MCP does not define a plugin format, so another assistant may need a different plugin.

Try [A3](branches/for-everyday-users.en.md#make-a-skill) to reply in your own style when a customer asks to reschedule. Follow [B3](stages/05-claude-code-ecosystem.en.md) to import a sample statement into the expense tracker. To compare Apps, Connectors, CLI Agents and MCP Servers, see the [CLI agents guide](resources/cli-agents-guide.en.md).

## 📚 Five safe starting points

Start with official entry points or complete learning materials, then evaluate community projects. These are editorial ratings, not GitHub stars.

<div align="center" markdown="1" class="reader-table-picker reader-table-picker--source" role="region" tabindex="0" aria-label="Choose resources by need">

| Starting point | Learn first |
|:---|:---|
| [Official MCP Registry](https://registry.modelcontextprotocol.io/)<br>⭐⭐⭐⭐⭐ | Find published MCP Servers; still check the maintainer, permissions, and source |
| [servers](https://github.com/modelcontextprotocol/servers)<br>⭐⭐⭐⭐⭐ | See how MCP servers work. Evaluate these teaching examples before using them in production. |
| [skills](https://github.com/anthropics/skills)<br>⭐⭐⭐⭐⭐ | See how Agent Skill folders, instructions, and resources fit together |
| [github-mcp-server](https://github.com/github/github-mcp-server)<br>⭐⭐⭐⭐⭐ | See how to authorize access with OAuth, choose tools and control repository permissions |
| [hello-agents](https://github.com/datawhalechina/hello-agents)<br>⭐⭐⭐⭐⭐ | Learn Agent principles and implementation chapter by chapter, in Chinese or English |

</div>

> ⚠️ **Limit read access first.** An MCP Server may read, create, send or delete real data. Start in a test workspace with only the read-only access you need. Require **Human Approval** before each write, send or delete action.

<a id="daily-tool-integrations"></a>
<a id="daily-tool-integrations-mcp-servers--skills"></a>
## 🔌 Common integration groups

The table below shows selected projects and official entry points directly. Start with the group you need; only the longer supplemental list is collapsed.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Selected resources table">
<table align="center">
<thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Limits</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Notes / Knowledge Bases</th><td><div data-field="entry"><strong><a href="https://developers.notion.com/guides/mcp/overview">Notion MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Search, create, and update Notion content</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Official hosted MCP; user OAuth required and permissions follow the signed-in user</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/MarkusPfundstein/mcp-obsidian">mcp-obsidian</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Read and write an Obsidian vault</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Community project; grant only the vault and write scope needed</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://support.google.com/gemininotebook/answer/16164461">Gemini Notebook (formerly NotebookLM)</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Summarize and ask questions about your own sources</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Google service; availability varies by region, account, and feature</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/teng-lin/notebooklm-py">notebooklm-py</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Operate Gemini Notebook through Python / CLI</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Unofficial interface; Google changes may break it</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">Office Documents</th><td><div data-field="entry"><strong><a href="https://github.com/anthropics/skills">skills</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Read Agent Skill examples and document workflows</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Official examples; built-in Skills vary by Claude surface</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/tfriedel/claude-office-skills">claude-office-skills</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> See how Office document workflows are built</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Early community collection; its author now recommends the official Skills</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://developers.google.com/workspace/guides/configure-mcp-servers">Google Workspace MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Connect Gmail, Drive, Docs, Sheets, Slides, Calendar, and Chat</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Official <strong>Developer Preview</strong>; each product has a dedicated server, with OAuth 2.0 and user / organization governance</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Dev teamwork</th><td><div data-field="entry"><strong><a href="https://github.com/github/github-mcp-server">GitHub MCP Server</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Query and work with issues, PRs, and repositories</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Official MCP; use OAuth or a least-privilege token and approve high-impact writes</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://support.atlassian.com/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/">Atlassian Rovo MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Search or update Jira, Confluence, and Bitbucket</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Official hosted remote MCP; OAuth 2.1 and signed-in user permissions apply; require human approval before writing real data</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://linear.app/docs/mcp">Linear MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Search and update Linear issues / projects</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Official hosted remote MCP over Streamable HTTP; an official read-only option exists</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://docs.slack.dev/ai/mcp-overview/">Slack MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Search Slack, send messages, and manage canvases</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Official MCP; it is not read-only, so confirm before sending or changing content</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Research Workflow</th><td><div data-field="entry"><strong><a href="https://github.com/WenyuChiou/ai-research-skills">ai-research-skills</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Turn research steps into reusable Skills</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Community project; install only Skills relevant to the current task</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/WenyuChiou/research-hub">research-hub</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Connect Zotero, Obsidian, and research workflows</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Community workspace; check data location, backups, and permissions</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/WenyuChiou/zotero-skills">zotero-skills</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Organize Zotero data with Skills</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Community Skill; back up the library before batch changes</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/WenyuChiou/codex-delegate">codex-delegate</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Delegate clearly scoped repetitive work to another Agent</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Community tool; lock files, acceptance criteria, and stop conditions first</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" width="80">Chinese Ecosystem</th><td><div data-field="entry"><strong><a href="https://github.com/leemysw/feishu-docx">feishu-docx</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use"><strong>Use:</strong> Convert between Feishu (Lark) documents and Markdown</div></td><td><div data-field="limits"><strong>Status / limits:</strong> Community tool; confirm sharing and write permissions</div></td></tr>
</tbody>
</table>
</div>

<a id="research-workflow"></a>
<a id="research-workflow-by-the-repo-maintainer"></a>
<a id="topic-awesome-lists"></a>
<a id="topic-based-awesome-lists"></a>
<details markdown="1">
<summary>Expand more lists, courses, and design tools</summary>

- [MCP Registry](https://registry.modelcontextprotocol.io/): the official discovery entry point for published Servers.
- [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers): browse community Servers by category; review before installing.
- [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code): Claude Code community resources.
- [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills): Agent Skills community list.
- [Canva MCP](https://www.canva.dev/docs/mcp/): official remote MCP; features, plans, and permissions depend on the account, so no fixed tool count is stated.
- [Course list](resources/courses.en.md): choose courses by learning goal; a certificate is not a degree.
- [How to classify Agent tools](resources/agent-paradigms.en.md): see what a tool does, where you use it and where it runs.

</details>

<a id="what-else"></a>
## ✅ Next stop

- Don’t know a word? Look it up in the [glossary](resources/glossary.en.md).
- Want to start building? Pick one small project from the [Cookbook](resources/cookbook.en.md).
- Curious how models are trained? Read the [model training guide](resources/model-training-guide.en.md).
- Want to help or translate? Start with the [contributing guide](CONTRIBUTING.en.md) and the [style guide](resources/style-guide.en.md).
