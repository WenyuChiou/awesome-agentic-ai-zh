# 相关资源

> [繁體中文](./RESOURCES.md) | **简体中文** | [English](./RESOURCES.en.md)

> [← 回到主路线](README.zh-Hans.md)

## 📌 先选你现在要做的事

需要时再看　[开源项目入门](resources/github-guide.zh-Hans.md) · [第一次运行 Python 示例](resources/first-python.zh-Hans.md)

不用把整份清单读完。先选择你现在要做的事：

<div align="center" markdown="1" class="reader-table-picker reader-table-picker--task" role="region" tabindex="0" aria-label="按需求选资源">

| 我现在想要…… | 从这里开始 |
|:---|:---|
| 从头学习 AI Agent | [Stage 0](stages/00-foundations.zh-Hans.md)<br>⭐⭐⭐⭐⭐ |
| 了解模型怎么学习、怎么回答问题 | [模型训练与调整指南](resources/model-training-guide.zh-Hans.md)<br>⭐⭐⭐⭐⭐ |
| 查一个不懂的词 | [术语表](resources/glossary.zh-Hans.md)<br>⭐⭐⭐⭐⭐ |
| 选择一个 CLI Agent | [CLI 助手指南](resources/cli-agents-guide.zh-Hans.md)<br>⭐⭐⭐⭐ |
| 把 Agent 接到外部工具 | [MCP／Skills 目录](resources/mcp-skills-catalog.zh-Hans.md)<br>⭐⭐⭐⭐⭐ |
| 跟着步骤做一个小项目 | [Cookbook](resources/cookbook.zh-Hans.md)<br>⭐⭐⭐⭐ |

</div>

<a id="三个核心用语mcp--skills--plugins"></a>
## 🧩 三个核心词：MCP、Skill、Plugin

**MCP**（Model Context Protocol，模型上下文协议）是一套公开的连接规则。不同的 AI 助手都能用同样的方式连接数据和工具。连接后能做什么，还要看服务器设置、账号权限和你同意的操作。

一份 **Skill**（技能）列出助手可以反复照做的步骤，还能附上脚本、模板和参考资料。不同助手存放和读取技能的方式可能不同。

有些助手可以安装 **Plugin**（插件），一次添加多项功能。插件可以包含技能、命令、遇到特定事件就执行的动作（hook）或 MCP 设置。MCP 规范没有规定插件格式，换个助手可能就得换一套插件。

想让助手按照你的习惯回复客户的改期邮件，先试 [A3](branches/for-everyday-users.zh-Hans.md#make-a-skill)。想让助手读 Google 表格，跟着 [B3](stages/05-claude-code-ecosystem.zh-Hans.md) 做一次。想比较 App／Connector、CLI Agent 和 MCP Server，请看 [CLI 助手指南](resources/cli-agents-guide.zh-Hans.md)。

## 📚 五个安全起点

先从官方入口或完整教材开始，再评估社群项目。这里是本项目的编辑评分，不是 GitHub stars。

<div align="center" markdown="1" class="reader-table-picker reader-table-picker--source" role="region" tabindex="0" aria-label="按需求选资源">

| 起点 | 先学什么 |
|:---|:---|
| [Official MCP Registry](https://registry.modelcontextprotocol.io/)<br>⭐⭐⭐⭐⭐ | 找已发布的 MCP Server；安装前仍要检查维护者、权限和来源 |
| [servers](https://github.com/modelcontextprotocol/servers)<br>⭐⭐⭐⭐⭐ | 看 MCP 服务器如何工作。这些是教学示例，正式上线前仍需另行评估 |
| [skills](https://github.com/anthropics/skills)<br>⭐⭐⭐⭐⭐ | 看 Agent Skill 的文件夹、指令和资源如何组合 |
| [github-mcp-server](https://github.com/github/github-mcp-server)<br>⭐⭐⭐⭐⭐ | 看官方示例如何用 OAuth 授权、选择工具和管理代码库权限 |
| [hello-agents](https://github.com/datawhalechina/hello-agents)<br>⭐⭐⭐⭐⭐ | 用中文教材系统学习 Agent 原理和实现 |

</div>

> ⚠️ **先限制读取范围**。MCP Server 可能读取、创建、发送或删除真实数据。先在测试环境中，只开放必要的只读权限（read-only）。每次写入、发送或删除前，都要先获得 **Human Approval（人工批准）**。

<a id="daily-tool-integrations"></a>
<a id="接日常工具常用-mcp-server--skill"></a>
## 🔌 常用集成分类

下面直接显示精选项目和官方入口。从你需要的分类开始看；只有更长的补充清单才会折叠。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精选资源表">
<table align="center">
<thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">笔记 / 知识库</th><td><div data-field="entry"><strong><a href="https://developers.notion.com/guides/mcp/overview">Notion MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 搜索、创建和更新 Notion 内容</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 官方 hosted MCP；需要用户 OAuth，权限跟随登录用户</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/MarkusPfundstein/mcp-obsidian">mcp-obsidian</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 通过 Obsidian REST API 读写 vault</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 社群项目；只授予需要的 vault 和写入范围</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://support.google.com/gemininotebook/answer/16164461">Gemini Notebook（旧名 NotebookLM）</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 用自己的来源做摘要、提问和学习</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> Google 服务；地区、账号和功能可用性会变化</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/teng-lin/notebooklm-py">notebooklm-py</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 用 Python / CLI 操作 Gemini Notebook</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 非官方接口；Google 改版时可能失效</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">办公文件</th><td><div data-field="entry"><strong><a href="https://github.com/anthropics/skills">skills</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 阅读 Agent Skill 示例与文档工作流</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 官方示例；不同 Claude surface 可用的内建 Skill 不完全相同</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/tfriedel/claude-office-skills">claude-office-skills</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 参考 Office 文件自动化流程</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 早期社群整理；作者建议改看官方 Skills</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://developers.google.com/workspace/guides/configure-mcp-servers">Google Workspace MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 连接 Gmail、Drive、Docs、Sheets、Slides、Calendar 和 Chat</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 官方 <strong>Developer Preview</strong>；每个产品都有专用 server，并遵循 OAuth 2.0 和用户 / 组织治理</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">开发协作</th><td><div data-field="entry"><strong><a href="https://github.com/github/github-mcp-server">GitHub MCP Server</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 查询和处理 issue、PR 与 repository</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 官方 MCP；使用 OAuth 或最小权限 token，高影响写入需人工批准</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://support.atlassian.com/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/">Atlassian Rovo MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 搜索或更新 Jira、Confluence 和 Bitbucket 工作</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 官方 hosted remote MCP；使用 OAuth 2.1，权限跟随登录用户；写入真实数据前要人工批准</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://linear.app/docs/mcp">Linear MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 搜索和更新 Linear issue / project</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 官方 hosted remote MCP，使用 Streamable HTTP；提供官方只读选项</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://docs.slack.dev/ai/mcp-overview/">Slack MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 搜索 Slack、发送消息并管理 canvas</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 官方 MCP；它不只是读操作，发送或修改内容前要先确认</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">研究工作流</th><td><div data-field="entry"><strong><a href="https://github.com/WenyuChiou/ai-research-skills">ai-research-skills</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 把研究步骤整理成可复用的 Skill</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 社群项目；只安装与当前任务有关的 Skill</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/WenyuChiou/research-hub">research-hub</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 连接 Zotero、Obsidian 和研究工作流</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 社群 workspace；先检查数据位置、备份和权限</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/WenyuChiou/zotero-skills">zotero-skills</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 用 Skill 整理 Zotero 数据</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 社群 Skill；批量修改前先备份 library</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/WenyuChiou/codex-delegate">codex-delegate</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 把范围清楚的重复工作交给另一个 Agent</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 社群工具；委派前锁定文件、验收标准和停止条件</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" width="80">中文生态</th><td><div data-field="entry"><strong><a href="https://github.com/leemysw/feishu-docx">feishu-docx</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 在飞书（Lark）文档和 Markdown 之间转换</div></td><td><div data-field="limits"><strong>状态 / 限制：</strong> 社群工具；先确认文档分享和写入权限</div></td></tr>
</tbody>
</table>
</div>

<a id="research-workflow"></a>
<a id="研究工作流本-repo-维护者出品"></a>
<a id="topic-awesome-lists"></a>
<a id="同主题的清单型-awesome-lists"></a>
<details markdown="1">
<summary>展开更多清单、课程和设计工具</summary>

- [MCP Registry](https://registry.modelcontextprotocol.io/)：已发布 Server 的官方 discovery 入口。
- [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)：按分类浏览社群 Server；安装前自行审查。
- [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)：Claude Code 社群资源。
- [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills)：Agent Skills 社群清单。
- [Canva MCP](https://www.canva.dev/docs/mcp/)：官方 remote MCP；功能、方案和权限取决于账号，不写固定工具数。
- [课程清单](resources/courses.zh-Hans.md)：按学习目标挑课程，不把证书当成学位。
- [Agent 工具怎么分](resources/agent-paradigms.zh-Hans.md)：看一个工具能做什么、在哪里用、在哪里执行。

</details>

<a id="what-else"></a>
## ✅ 下一站

- 有词看不懂：查[术语表](resources/glossary.zh-Hans.md)。
- 想直接动手：从 [Cookbook](resources/cookbook.zh-Hans.md) 挑一个小作品来做。
- 想知道模型怎么训练出来：看[模型训练与调整指南](resources/model-training-guide.zh-Hans.md)。
- 想帮忙修改或翻译：先看[贡献指南](CONTRIBUTING.zh-Hans.md)和[写作规范](resources/style-guide.zh-Hans.md)。
