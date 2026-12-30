# Cookbook — 把概念变成真的成果

> [繁體中文](./cookbook.md) | **简体中文** | [English](./cookbook.en.md)

<!-- freshness: canonical=resources/cookbook.md; verified_on=2026-12-16; scope=skills,mcp,documents,gemini-notebook,zotero,local-runtime,cli-tools; max_age_days=90 -->

想先试试笔记里的步骤管不管用？在聊天窗口粘贴给助手就可以了。[A3](../branches/for-everyday-users.zh-Hans.md#make-a-skill) 用回复客户改期邮件做示范。想把步骤存在项目里，让助手下次也能照着做，就从下面第一个示例开始。

想接入工具，先看 [B3 的示范](../stages/05-claude-code-ecosystem.zh-Hans.md)。想比较 OpenRouter、Pi、OpenCode 和 Ollama，请看 [CLI 助手指南](cli-agents-guide.zh-Hans.md)。

## 📌 这份 Cookbook 帮你做什么

每个 **Recipe（实战示例）** 都会说明要做什么、第一步怎么做，以及完成后要检查什么。你可以选一项来试。

- 一份可以反复使用的工作步骤。
- 一个能被 Agent 调用的小工具。
- 一份文件、研究笔记或文献流程。
- 一个在自己电脑上运行的 CLI Agent。

**Skill（技能）** 告诉助手要按哪些步骤做。**MCP Server（MCP 服务器）** 让助手接入工具。**Coding Agent（程序开发助手）** 能帮你读文件、改文件和检查结果。

## 🧭 先选一份 recipe

<div align="center" markdown="1">

| 你想完成什么 | 从哪里开始 | 主要风险 |
|:---|:---|:---|
| 请 Claude 整理项目里改过的地方 | [1. 第一个 Skill](#1-写你的第一个-skill) | 规则写得太模糊 |
| 让 Agent 调用自己的 Python 工具 | [2. 第一个 MCP server](#2-写你的第一个-mcp-server) | 把不该开放的权限交出去 |
| 生成 Word／Excel／PowerPoint／PDF | [3. 生成文件](#3-生成-wordexcelpowerpoint-和-pdf) | 没有打开成品进行人工检查 |
| 从自己的资料得到有引用的答案 | [4. Gemini Notebook](#4-问自己的资料答案附出处gemini-notebook) | 社区集成可能突然失效 |
| 从 Zotero 搜索或整理文献 | [5. Zotero](#5-从-zotero-找文献整理文献) | 写入前没有预览变更 |
| 用本地模型协助修改程序 | [6. 本地模型](#6-用自己电脑上的模型改代码) | 模型能力或电脑内存不足 |

</div>

## 🧩 六个核心词

- **Recipe（实战示例）** 带你一步步完成一件事，最后还能自己检查结果。
- **Skill（技能）** 把可重复使用的步骤写进 `SKILL.md`，助手需要时才读取。
- **MCP Server（MCP 服务器）** 让助手用得上程序、数据或服务。它可以提供工具（tool）、资源（resource）或提示词（prompt）。
- **Community Integration（社区集成）**：不是产品官方提供的桥接工具。可以很好用，但上游一改就可能坏。
- **Model Runtime（模型运行环境）**：真正加载并运行模型的程序，例如 Ollama；它不是 Coding Agent。
- **Coding Agent（程序开发助手）**：读文件、改文件、运行命令，再反复检查结果的助手，例如 Claude Code、OpenCode、Pi 或 Aider。

<details markdown="1">
<summary>⏱️ 展开：时间、环境与安全底线</summary>

- 每份 recipe 约 20–50 分钟；先完成最短路径，再做进阶选项。
- 用到 Git、Python 3.11+ 或 Node.js 时再安装。Node.js 请选择仍受支持的 LTS（长期支持）版本。
- 练习只用测试资料。不要把密码、API key、未公开论文或私人文件贴进不信任的工具。
- 任何会删除、发送、发布或大量改文件的动作，都要先看 diff 或 preview。

</details>

---

## 1. 写你的第一个 Skill

**成果：** 写一份项目共用的 `SKILL.md`，请 Claude Code 照着做一次，列出还没提交的修改和可能的风险。

这个示例用 Git 比较文件改了哪些地方。先准备 Git 和 Claude Code，再用终端打开一个用 Git 管理的测试项目。在项目根目录运行下面的命令，创建文件夹。

```bash
mkdir -p .claude/skills/summarize-changes
```

<details markdown="1">
<summary>展开完整步骤、测试与常见问题</summary>

创建 `.claude/skills/summarize-changes/SKILL.md`：

```markdown
---
name: summarize-changes
description: Summarize uncommitted changes and flag risks. Use when the user asks what changed or requests a diff review.
---

## Instructions

1. Check git status --short, git diff and git diff --cached. Flag untracked files by name only.
2. Explain the change in three short bullets.
3. List risks, missing tests, and files that should not be committed.
4. If there is no diff, say so. Do not invent changes.
```

启动 Claude Code 后输入：

```text
/summarize-changes
```

也可以问“我刚刚改了什么？”测试自动触发。普通模式会在同一会话中读取新增或修改的 `SKILL.md`。找不到新技能时，先试 `/reload-skills`。

成功标准：回答真的根据当前 diff，而且说明了“哪里可能出错”。

常见问题：

<div align="center" markdown="1">

| 症状 | 先检查什么 |
|:---|:---|
| `/summarize-changes` 不存在 | 路径是否正好是 `.claude/skills/summarize-changes/SKILL.md` |
| 经常误触发 | `description` 是否清楚写出“何时使用” |
| 指令太长 | 把背景资料移到同一文件夹的参考文件，需要时再读 |

</div>

想先试用这个 Skill，可以只放在当前项目里。要在自己的其他项目沿用，再考虑放到个人目录 `~/.claude/skills/<name>/SKILL.md`（把 `<name>` 换成技能名称）。放在哪里都要先看过内容和需要的权限。

<div align="center" markdown="1">

| 容易混淆的东西 | 它解决什么 | 何时使用 |
|:---|:---|:---|
| 一次性 Prompt | 只交代眼前这一次任务 | 做法不会重复使用 |
| **Skill** | 保存“遇到这类工作该怎么做” | 同一做法会在项目里反复出现 |
| **MCP Server** | 提供新的 typed tool、数据或服务 | Agent 需要调用外部程序或 API |

</div>

Skill 可以指挥 Agent 使用已有工具，但 Skill 本身不是新的 API。不要再用“Skill 不能读文件、MCP 才能读文件”这种过度简化来区分两者。

想做正式 eval，可用固定的“应触发／不应触发”句子测试 description，再检查回答是否遵守四个步骤。

</details>

---

## 2. 写你的第一个 MCP server

**成果：** 做出一个两数相加的 MCP tool，并让 Claude Code 看见它。

这一页的 `python` 命令，都要先激活虚拟环境。还没有的话，先[安装 uv 和 Python 3.12](setup-guide.zh-Hans.md#install-python)，再[建立虚拟环境](setup-guide.zh-Hans.md#stage-3)。接着安装目前稳定的 MCP SDK：

```bash
python -m pip install "mcp>=2,<3"
```

<details markdown="1">
<summary>展开 server 程序、连接方式与错误排查</summary>

创建 `server.py`：

```python
from mcp.server import MCPServer

mcp = MCPServer("hello-mcp")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


if __name__ == "__main__":
    mcp.run()
```

为什么只要写这几行？示例中的 MCP v2 软件包会读取参数的**类型提示**（type hint），生成输入规范。它还会把函数的**说明文字**（docstring）当作工具介绍，并把结果转换成 MCP 的返回格式。名称、类型或说明写错，助手就可能选错工具或传错数据。

把这个本地 stdio server 加进 Claude Code：

```bash
claude mcp add --transport stdio hello-mcp -- python server.py
claude mcp get hello-mcp
```

进入 Claude Code 后问：“用 `add` 计算 27 + 15。”成功时应得到 `42`，而且你能在 tool call 记录中看见参数。

MCP v2 的高层 class 是 `MCPServer`，正确 import 是 `from mcp.server import MCPServer`。旧的 `FastMCP` 教程与旧 import 路径不要混用。

安全底线：

- tool 只收完成任务需要的参数。
- 文件工具要限制可读写目录。
- 写入、付款、发邮件或删除动作先要求人工批准。
- 第三方 MCP server 会接触你的资料；安装前先看来源与权限。

<div align="center" markdown="1">

| Transport | 适合哪里 | 验证提醒 |
|:---|:---|:---|
| **stdio** | 同一台电脑上的 Claude Code／desktop host | 第一个 server 用这条；通常不在 transport 内做 OAuth |
| **Streamable HTTP** | 远端、多人或服务化部署 | 按现行 MCP authorization 规范设计身份验证；不要照抄旧 HTTP＋SSE 教程 |

</div>

需要 API key 时，从环境变量读取；不要把 secret 写进 `server.py`、配置文件示例或 Git。

若 `claude mcp get` 显示失败，先直接跑 `python server.py` 看 import error，再确认 `--` 后面的启动指令与 Python 环境一致。

</details>

---

<a id="3-office-docs-workflow"></a>
## 3. 生成 Word、Excel、PowerPoint 和 PDF

**成果：** 用一份测试数据生成文件，再用真正的 Office／PDF 阅读器打开检查。

先取得 Anthropic 的官方参考实现：

```bash
git clone --depth 1 https://github.com/anthropics/skills.git anthropic-skills-reference
```

<details markdown="1">
<summary>展开 skill 安装、示例 prompt 与质量检查</summary>

`anthropics/skills` 的 `docx`、`xlsx`、`pptx`、`pdf` 四个文件夹各有一份 Apache-2.0 许可。先读你下载的版本中的 `LICENSE.txt` 和 `SKILL.md`，确认需要哪些程序。

要在项目内试一个 skill，请把那个 skill 本身放到正确层级，不要把整个 repo 多包一层：

```bash
mkdir -p .claude/skills
cp -R anthropic-skills-reference/skills/docx .claude/skills/docx
```

PowerShell 可改用：

```powershell
New-Item -ItemType Directory -Force .claude/skills
Copy-Item -Recurse anthropic-skills-reference/skills/docx .claude/skills/docx
```

四个文件夹不是同一件事。先只安装你要练习的那一个：

<div align="center" markdown="1">

| Skill | 第一个小任务 | 完成时要检查 |
|:---|:---|:---|
| `docx` | 把测试数据做成一页摘要 | 标题、段落、表格与分页 |
| `xlsx` | 算出一小张表的合计并保留公式 | 公式、单元格类型与数值 |
| `pptx` | 按 3 点大纲做 3 张幻灯片 | 文字不溢出，图片与来源正确 |
| `pdf` | 从公开 PDF 摘出 3 个主张 | 页码、引用与原文能对上 |

</div>

可直接复制的 DOCX 任务：

```text
用我提供的测试数据做一份一页 DOCX 摘要。
保留标题、三个重点与来源栏；没有资料就标“待补”，不要猜。
完成后重新打开文件，确认没有截字、空白页或坏掉的表格。
```

检查顺序：内容正确 → 公式／数字正确 → 版面没有溢出 → 文件能重新打开。只看到“文件已创建”不算完成。

如果 skill 没出现，确认路径是 `.claude/skills/docx/SKILL.md`。Claude 产品内置的文件能力与你 clone 下来的参考版本可能不同，所以不要声称两者一定生成完全相同的结果。

</details>

---

<a id="4-gemini-notebook-workflow"></a>
## 4. 问自己的资料，答案附出处（Gemini Notebook）

**成果：** 放入自己的来源，取得有引用、可以回头核对的答案。

Google 已把 NotebookLM 更名为 **Gemini Notebook**；部分依赖包和网址仍保留旧名。先从官方网页完成一次：

```bash
python -m webbrowser https://notebooklm.google.com
```

上传两份公开文件后问：“这两份来源同意什么？不同意什么？每点附来源。”先点开引用，确认真的对得上原文，再考虑自动化。

<details markdown="1">
<summary>展开社区 CLI 自动化路径：notebooklm-py</summary>

`notebooklm-py` 是社区工具，通过 Google 未公开的接口操作 Gemini Notebook。接口可能随时改变。先用测试数据练习，并保留网页操作的方法。

```bash
uv tool install "notebooklm-py[browser]"
notebooklm login
notebooklm auth check --test --json
notebooklm create "My Research"
notebooklm use NOTEBOOK_ID
notebooklm source add ./paper.pdf
notebooklm ask "列出三个主要主张，每点附来源。"
```

要让 Claude Code 或其他支持 Agent Skills 的工具使用它：

```bash
notebooklm skill install
```

登录会打开浏览器并保存验证状态。不要把 cookie、token 或个人浏览器资料提交进 Git。

</details>

<details markdown="1">
<summary>展开另一个浏览器 skill 与排错提醒</summary>

[`PleasePrompto/notebooklm-skill`](https://github.com/PleasePrompto/notebooklm-skill) 已归档（2026-09-10 UTC 查核），不再提供更新或支持。它展示用浏览器查询 notebook 的历史做法，并非 Google 官方集成；新流程请用官方网页，或另行评估上面的 `notebooklm-py`。

选择方式：

<div align="center" markdown="1">

| 需求 | 较适合的入口 |
|:---|:---|
| 只想可靠阅读与人工核对 | Gemini Notebook 官方网页 |
| 想批量新增来源、问答或导出 | `notebooklm-py` CLI |
| 想研究早期浏览器 Skill 设计 | `notebooklm-skill`（已归档，只作历史参考） |

</div>

遇到登录失效，先回官方网页确认账号能正常使用，再按社区项目自己的 auth 指令重新登录。不要用大量重试绕过 Google 的限制。

</details>

---

<a id="5-zotero-workflow"></a>
## 5. 从 Zotero 找文献、整理文献

**成果：** 从本地 Zotero 找到文献；需要写入时，先预览并批准变更。

在 Zotero 打开“Settings → Advanced → Allow other applications on this computer to communicate with Zotero”，再测试：

```bash
curl http://localhost:23119/api/
```

<details markdown="1">
<summary>展开搜索、Zotero 10+ 写入授权与安全做法</summary>

本地 API（`http://localhost:23119/api/`）离线可用，不受 Web API 速率限制。启用后，本机程序可以直接读取你的文献库。请勿向其他电脑开放这个端口。Zotero 10+ 支持 `POST`、`PUT`、`PATCH` 和 `DELETE`。

写入前，应用程序要从读取响应获取 `Zotero-Server-ID`，用这个请求头向 `/api/local/authorize` 请求授权，并在每次写入时带上它。你在 Zotero 窗口批准后，程序会得到一把独立于 Web API 的 **local API key**。这把密钥能改动你有权编辑的文献库。

1. 第一次只做读取与搜索。
2. 写入前列出预计新增、移动或删除的项目。
3. 让用户在 Zotero 窗口批准。
4. 练习后到 Settings → Advanced 按 **Clear Write Authorizations** 撤销 remembered key。

配合 [`WenyuChiou/zotero-skills`](https://github.com/WenyuChiou/zotero-skills) 时，可先复制这句：

```text
只搜索，不要修改：找出我 Zotero 里 2024 年后与 multi-agent evaluation 有关的文献。
列出 title、year、DOI 和 Zotero item key；找不到的字段标“未提供”。
```

第二次才试写入，而且先要求 preview：

```text
准备把刚才的结果加入“agent-evals”collection。
先列出要加入的 item key，保留原有分类。等我批准后再写入。
```

遇到 `403`，检查本地 API 是否启用。遇到 `401`，检查写入密钥。`428` 表示缺少 `Zotero-Server-ID`。如果因标识符不匹配收到 `412`，先停止写入，确认连接到正确的文献库，再重新读取数据。

</details>

---

<a id="6-本地-llm--cli-agent-快速-walkthrough"></a>
## 6. 用自己电脑上的模型改代码

**成果：** 让 Coding Agent 使用你电脑上的模型，完成一个可用 Git 撤销的小改动。

先安装 [Ollama](https://ollama.com/) 并下载目前的轻量模型：

```bash
ollama pull gemma4:e4b
```

先分清它们是什么：

<div align="center" markdown="1">

| 名称 | 它的工作 | 它不是什么 |
|:---|:---|:---|
| **Ollama** | 在本地加载并运行模型的 runtime | 不会自己读 repo、改文件或跑测试 |
| **OpenRouter** | 用一个 API 账号路由多家云端模型与 provider | 不是本地模型，也不是终端 Coding Agent |
| **OpenCode／Pi／Aider** | 读文件、改文件、运行命令的 Coding Agent | 本身不是模型；仍要接本地或云端模型 |
| **Claude Code** | 使用 Claude 的 Coding Agent | [Ollama 也能连接 Claude Code](https://docs.ollama.com/integrations/claude-code)。先确认选的是本地模型，并检查工具支持 |

</div>

<details markdown="1">
<summary>展开主要路径：OpenCode＋Ollama</summary>

先在终端中进入由 Git 管理的练习文件夹，用 `git status` 确认没有待处理的更改。启动 Ollama 后，安装并打开 OpenCode。已安装的人只运行第二行。在 Windows PowerShell 里，先装 [Node.js](https://nodejs.org/)，再把第一行换成 `npm install -g @opencode/cli`。

```bash
curl -fsSL https://opencode.ai/v2/install | bash
opencode
```

OpenCode 会到 `http://127.0.0.1:11434` 查找 Ollama。输入 `/models`，选择 `ollama/gemma4:e4b`，再粘贴这段。

```text
只修改 README.md：新增一行“Local agent test”。
先说你要改哪里；修改后显示 diff，不要 commit。
```

成功标准：只有 README 被改、diff 符合要求、`git status` 没有陌生文件。模型小时，任务也要小；一次只改一件事。

</details>

<details markdown="1">
<summary>展开 Aider 替代路径、Pi／OpenRouter 入口与排错</summary>

先[激活虚拟环境](setup-guide.zh-Hans.md#stage-3)。Aider 官方建议用 `aider-install` 安装。Ollama 的模型名称前面要加 `ollama_chat/`：

```bash
python -m pip install aider-install
aider-install
aider --model ollama_chat/gemma4:e4b
```

其他入口：

- [Pi](https://github.com/earendil-works/pi) 是可扩展的 Agent harness 与 Coding Agent；它默认继承启动者权限，敏感项目要另外使用 sandbox 或 container。
- [OpenRouter](https://openrouter.ai/docs/quickstart) 提供多模型统一 API 与 provider routing；它会产生云端费用，资料政策也取决于所选 provider。
- [CLI 助手指南](cli-agents-guide.zh-Hans.md)说明何时选 Claude Code、OpenCode、Pi、Aider、OpenRouter 或本地 runtime。

常见问题：

<div align="center" markdown="1">

| 症状 | 先做什么 |
|:---|:---|
| 找不到 Ollama model | 跑 `ollama list`，确认 tag 正好是 `gemma4:e4b` |
| 回答很慢或内存不足 | 改用 `gemma4:e2b`，并缩小任务与 context |
| Agent 改太多文件 | 立即停止，查看 `git diff`；把任务缩成一个文件的一处改动 |
| tool calling 不稳 | 改用 C1 建议、且确认支持 tool calling 的模型 |

</div>

</details>

---

## 📚 必读

这些是上面指令的事实来源，不需要一次读完；做哪份 recipe，就先读那一行。

<small>资料核查：2026-12-16 UTC</small>

<div align="center" markdown="1">

| 来源 | 先看什么 | 编辑评分 |
|:---|:---|:---|
| [Claude Code — Skills](https://code.claude.com/docs/en/skills) | 路径、触发方式与 live change detection | ⭐⭐⭐⭐⭐ |
| [MCP Python SDK v2 — What’s new](https://github.com/modelcontextprotocol/python-sdk/blob/main/docs/whats-new.md) | `MCPServer` import 与 v1→v2 差异 | ⭐⭐⭐⭐⭐ |
| [Anthropic Skills](https://github.com/anthropics/skills) | Skill 结构与文件 skill 的授权 | ⭐⭐⭐⭐⭐ |
| [Google — NotebookLM is now Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/) | 产品新名称与延续关系 | ⭐⭐⭐⭐⭐ |
| [Zotero Local API](https://www.zotero.org/support/dev/web_api/v3/local_api) | 本地 API、写入授权与撤销 | ⭐⭐⭐⭐⭐ |
| [OpenCode](https://opencode.ai/docs/) | 安装、`opencode` 指令与本地模型连接 | ⭐⭐⭐⭐⭐ |
| [Aider＋Ollama](https://aider.chat/docs/llms/ollama.html) | 正确安装与 `ollama_chat/` prefix | ⭐⭐⭐⭐⭐ |
| [Ollama — Gemma 4](https://ollama.com/library/gemma4) | `e2b`／`e4b` tag 与硬件选择 | ⭐⭐⭐⭐⭐ |

</div>

## ⭐ 精选 Projects 与学习资源

评分代表本项目的教学适用度，不是 GitHub stars，也不是永久分数。

<table align="center">
  <thead><tr><th scope="col">分类</th><th scope="col">Project／资源</th><th scope="col">适合做什么</th><th scope="col">限制</th><th scope="col">评分</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Skills</th><td><a href="https://agentskills.io">Agent Skills standard</a></td><td>理解跨工具共用的 skill 格式</td><td>各产品仍有自己的扩展字段</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/anthropics/skills">skills</a></td><td>阅读成熟 skill 示例</td><td>四个文档技能各附 Apache-2.0 许可</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">MCP</th><td><a href="https://modelcontextprotocol.io/specification">MCP specification</a></td><td>查 protocol 的正式定义</td><td>入门不用从头读完</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/modelcontextprotocol/python-sdk">MCP Python SDK</a></td><td>用 Python 写 server／client</td><td>注意 v1 与 v2 教程不可混用</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">文件</th><td><a href="https://github.com/anthropics/skills/tree/main/skills/docx">Anthropic DOCX skill</a></td><td>学复杂文件 skill 的结构</td><td>只示范一种文件，所以比上面整个 skills 项目少一星。先看授权和需要哪些程序</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/anthropics/skills/tree/main/skills/xlsx">Anthropic XLSX skill</a></td><td>学习电子表格分析与输出流程</td><td>同样少一星。成品仍要用电子表格软件检查</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Gemini Notebook</th><td><a href="https://github.com/teng-lin/notebooklm-py">notebooklm-py</a></td><td>批量来源、问答与 artifact 导出</td><td>非官方、未公开 API 可能改变</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/PleasePrompto/notebooklm-skill">notebooklm-skill</a></td><td>研究早期浏览器 Skill 设计</td><td>已归档；非官方，只作历史参考</td><td align="center" valign="middle">⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Zotero</th><td><a href="https://github.com/WenyuChiou/zotero-skills">zotero-skills</a></td><td>从 Agent 搜索与整理 Zotero</td><td>写入前一定先 preview</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/WenyuChiou/research-hub">research-hub</a></td><td>连接 Zotero、Obsidian 与研究流程</td><td>比单一 recipe 更进阶</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/MuiseDestiny/zotero-gpt">zotero-gpt</a></td><td>在 Zotero 内阅读时对话</td><td>plugin 路径和外部 Agent 不同</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">本地／CLI</th><td><a href="https://github.com/anomalyco/opencode">OpenCode</a></td><td>连接本地或云端模型修改程序</td><td>先检查 provider 和 permission 设置</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/earendil-works/pi">Pi</a></td><td>可扩展的 coding harness／CLI</td><td>默认没有内置权限隔离</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/Aider-AI/aider">Aider</a></td><td>以 Git 为中心结对编程</td><td>小模型的编码质量可能不足</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
  </tbody>
</table>

<small>四个文档技能的许可核查 · 2026-12-23 UTC</small>

## ✅ 完成检查与下一站

- [ ] 我完成至少一份 recipe，而且能指出生成的文件、tool 或回答。
- [ ] 我看过成功路径，也看过一次失败消息或错误输出。
- [ ] 我没有提交 token、cookie、个人文件或未公开资料。
- [ ] 我知道使用的是官方功能还是 Community Integration。
- [ ] 任何写入或大量改动都有 preview、diff 或人工批准。

接着回 [B3](../stages/05-claude-code-ecosystem.zh-Hans.md) 选下一个能力；要找更多工具，进入 [MCP／Skills 目录](mcp-skills-catalog.zh-Hans.md)。
