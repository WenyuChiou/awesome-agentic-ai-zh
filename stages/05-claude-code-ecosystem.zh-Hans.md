# Stage 5 — Claude Code 生态系统 ⭐⭐

> [繁體中文](./05-claude-code-ecosystem.md) | **简体中文** | [English](./05-claude-code-ecosystem.en.md)

<!-- freshness: canonical=stages/05-claude-code-ecosystem.md; verified_on=2026-08-29; scope=claude-code,mcp,skills,plugins,subagents,workflows,agent-sdk,security; max_age_days=90 -->

“我想做番茄炒蛋，家里有鸡蛋，还要买什么？”**Claude Code** 看了食谱上的两样主料，告诉你：“还缺番茄。”

下次你说家里有番茄、没鸡蛋，它就把鸡蛋列进购物清单。两次用的是同一份食谱。**Skill** 就像这份食谱，把做一件事的步骤写下来，助手下次也能照着做。

## 📌 学习目标

完成本章后，你可以：

- 说明 **CLAUDE.md**、**Skill**、**MCP**、**Hook**、**Plugin** 和 **Subagent** 分别做什么。
- 分清哪些事说一次就好，哪些步骤值得写成 Skill，下次接着用。
- 做出一套可共享、可检查、默认安全的 Claude Code 项目配置。
- 分清何时只用 Claude Code。需要在同一个项目开另一个工作目录时，用 **Worktree**。要把 Agent 接入自己的程序时，认识 **Claude Agent SDK**（开发工具包）。

## 🧩 先认识核心术语

### **Claude Code**

它是能读写文件并执行命令的编码代理。它像坐在终端旁的助手；本章教你约束它，而不是一次开放所有权限。

### **CLAUDE.md**

它是每次工作都要读取的项目守则，适合写测试命令、命名规范和禁止事项。

### **Skill（`SKILL.md`）**

你可以把做法写进 `SKILL.md`。拿买菜来说，可以这样写：“看食谱需要什么，对照我说家里有的食材，只列出还要买的。”

### **MCP（Model Context Protocol）**

它是让编码代理连接外部工具和数据的通用接口。连上 GitHub、数据库或浏览器后，代理才能实际使用这些服务。

### **Hook**

它是在事件发生时自动执行的检查。例如 Claude 要运行危险命令前，Hook 可以先拦截。

### **Plugin 与 Marketplace**

**Plugin** 把 Skills、Hooks、Subagents 或 MCP 配置打包成一盒；**Marketplace** 是摆放许多盒子的目录。前者像应用，后者像应用商店。

### **Subagent**

它是拥有独立 context window 的小助手。大量中间内容留在它那里，最后只把结论带回主对话。

### **Worktree**

它是同一 Git 仓库的另一个工作目录。多个代理同时改文件时，它能避免彼此踩到同一份未提交内容。

### **Claude Agent SDK**

它让你的 Python 或 TypeScript 程序控制代理。只有要把代理嵌入产品或服务时才需要它。

![Claude Code 扩展工具选择图](../resources/diagrams/claude-code-extension-map.zh-Hans.png)

## 一张表先选对组件

<a id="-7-layer-architecture-map先看这张图再读-51-57"></a>

<div class="reader-table-picker" align="center" markdown="1">

| 你的问题 | 先用什么 | 先不要做什么 |
|:---|:---|:---|
| 每次都要记住同一条项目规则 | `CLAUDE.md` | 把整本手册塞进去 |
| 只在特定场景需要一套流程 | Skill | 每次都粘贴同一大段 prompt |
| 要连接 GitHub、数据库或浏览器 | MCP | 直接把未审查 server 接到高权限账户 |
| 事件发生时都要自动检查 | Hook | 把陌生 shell script 当作安全工具 |
| 大量搜索会挤满当前对话 | Subagent | 为一个小问题多开代理 |
| 多项工作会修改同一仓库 | Worktree | 让多个代理共享未提交文件 |
| 要与团队共享配置 | Plugin | 第一题就自建 marketplace |
| 要把代理嵌进产品 | Agent SDK | 把 CLI 已能完成的工作重写成服务 |

</div>

> 想分清 OpenRouter、Pi、OpenCode 和 Ollama？OpenRouter 是 **Router**，Ollama 是 **本地运行时**，Claude Code、OpenCode 和 Pi 是 **编码代理／harness**。完整选择表见 [Track A1](../tracks/cli/A1-cli-intro.zh-Hans.md)。

## 🚪 进入条件与阅读路径

- **Track A（CLI 用户）**：在 [A2](../tracks/cli/A2-cli-workflow.zh-Hans.md#cli-6) 查过讲义链接，换同学来做也行吗？先读下方必读的第 1、3 项，做[练习 1–3](#track-a-practice)，再读 [5.1–5.4](#track-a-start)。[自我检查](#track-a-check)通过后到 [A3](../tracks/cli/A3-cli-production.zh-Hans.md)。
- **Track B（代理开发者）**：完成 [Stage 3](03-tool-use-and-hello-agent.zh-Hans.md) 和 [Stage 4](04-agent-frameworks.zh-Hans.md) 后，再读 5.5–5.8。

<details markdown="1">
<summary>⏱ 开始前：时间、环境、认证与费用</summary>

- **时间**：主线约 6–10 小时；完成全部选读和项目约 15–25 小时。
- **环境**：Git、终端，以及一个不含敏感数据的练习仓库。
- **认证**：Claude Code 可使用 Anthropic 账户/API，也有 Amazon Bedrock、Google Vertex AI 和 Microsoft Foundry 的官方路径；它不是任意本地模型的通用前端。
- **费用**：先做不调用模型的文件与配置检查；真正运行 Claude Code 前查看 `/cost` 或账户用量，不要猜测每项练习的固定费用。
- **安全**：第一轮只用示例仓库、只读 MCP 和最小权限；不要放入生产 token、SSH key 或真实客户数据。

</details>

## 📚 必修阅读

开始前只看两个入口：[Claude Code quickstart](https://code.claude.com/docs/en/quickstart) 帮你安装并打开第一个会话；[How Claude remembers your project](https://code.claude.com/docs/en/memory) 帮你编写练习 1 使用的 `CLAUDE.md`。其他文档等遇到对应术语时再查，不必一次读完。

1. [Claude Code quickstart](https://code.claude.com/docs/en/quickstart) — 安装与第一个会话。
2. [Extend Claude Code](https://code.claude.com/docs/en/features-overview) — 一张官方表区分 CLAUDE.md、Skill、MCP、Hook、Plugin 和 Subagent。
3. [How Claude remembers your project](https://code.claude.com/docs/en/memory) — `CLAUDE.md`、Rules 和 auto memory 的边界。
4. [Skills](https://code.claude.com/docs/en/skills) — 旧 `.claude/commands/` 仍兼容；新教程先用 `SKILL.md`。
5. [MCP specification](https://modelcontextprotocol.io/specification) — 查协议时看带日期的版本。
6. [Hooks reference](https://code.claude.com/docs/en/hooks) — 事件、输入输出和拦截规则。
7. [Plugins](https://code.claude.com/docs/en/plugins) — 打包与共享扩展。
8. [Subagents](https://code.claude.com/docs/en/sub-agents)、[parallel agents](https://code.claude.com/docs/en/agents) 与 [Dynamic workflows](https://code.claude.com/docs/en/workflows) — 隔离、协作与大规模脚本编排。
9. [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) — 仅在要嵌入程序时再读。

<a id="track-a-practice"></a>

## 🛠 动手练习

用一个没有私人数据的 Claude Code 练习项目。先写规则，再做一张找出说明缺漏的操作卡，最后记下它用了哪些工具。

### 练习 1：写一张最小项目守则

完成后，你会有一份短 `CLAUDE.md`，其中只有用途、禁止事项、验证命令和交付格式。

```text
请先阅读这个仓库，只回复：用途、最重要的 3 个目录，以及你会先运行哪个只读检查。不要修改文件。
```

<details markdown="1">
<summary>展开练习 1 的步骤与检查</summary>

1. 在不含敏感数据的练习仓库根目录创建 `CLAUDE.md`。
2. 只写四部分：`Purpose`、`Do not`、`Verify`、`Deliver`。
3. 先人工阅读一遍，再请 Claude 按上面的 prompt 说明它理解到什么。
4. 成功条件：Claude 没有改文件，且它说出的验证命令与 `CLAUDE.md` 一致。

`CLAUDE.md` 最好少于 200 行。`@path` import 可以整理文件，但被 import 的内容仍会进入 context；需要按路径延后加载时，使用 `.claude/rules/` 的 `paths` frontmatter。

</details>

### 练习 2：把重复流程做成 Skill

食谱少写一步，第一次做菜的人就可能卡住。项目的使用说明（**README**）也一样。这次你要写一个 Skill，请 Claude Code 帮新手找出漏掉的步骤，比如“下载后，该怎么开始用？”

```powershell
New-Item -ItemType Directory -Force .claude\skills\readme-check
```

<details markdown="1">
<summary>展开练习 2 的步骤、macOS/Linux 命令与示例</summary>

创建 `.claude/skills/readme-check/SKILL.md`：

```markdown
---
name: readme-check
description: Check a README for a clear purpose, install steps, one example, and a license link. Use when the user asks to review README onboarding.
disable-model-invocation: true
---

1. Read the README without changing it.
2. Check: purpose, install steps, one runnable example, license link.
3. Return PASS or a short list of missing items with line references.
```

macOS/Linux：

```bash
mkdir -p .claude/skills/readme-check
```

先人工检查 YAML frontmatter，再在 Claude Code 输入 `/readme-check`。`disable-model-invocation: true` 表示只有你能主动调用它，适合有副作用或需要控制时机的流程。

想看一张真的能用的操作卡？如果 Stage 3 的模型直接回答天气，却没调用工具，可以跟着[工具调用助教的安装步骤](../examples/stage-5/tool-calling-tutor/README.zh-Hans.md)试一次。

</details>

<a id="练习-3添加一个只读-hook"></a>

### 练习 3：添加一个只观察、不拦截的 Hook

完成后，每次 Claude 想写文件或改文件时，Hook 都会记录 event 名称和 tool 名称；它不保存 prompt，也不替你批准或拦截操作。

```powershell
New-Item -ItemType Directory -Force .claude/hooks
```

<details markdown="1">
<summary>展开练习 3：直接复制 Hook、配置与验证步骤</summary>

将下面内容保存为 `.claude/hooks/log-tool.py`：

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

如果示例仓库还没有 `.claude/settings.json`，直接创建：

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

如果文件已存在，只把 `PreToolUse` 加入原有的 `hooks`，不要覆盖其他设置。将 `.claude/hooks/events.jsonl` 加入 `.gitignore`，避免提交本机操作日志。

先用假数据测试 script：

```powershell
'{"hook_event_name":"PreToolUse","tool_name":"Write"}' | python .claude/hooks/log-tool.py
Get-Content .claude/hooks/events.jsonl
```

接着在 Claude Code 输入 `/hooks`，确认 `PreToolUse` 显示一个 Hook；再请 Claude 在示例仓库创建 `hook-demo.txt`。最后一行应包含 `"hook_event_name": "PreToolUse"` 和 `"tool_name": "Write"`。

- Hook 可以是 shell command、HTTP endpoint、prompt、agent 或 MCP tool；并非每种 event 都支持每种 handler。
- `PreToolUse` 的 exit code `2` 可以拦截 tool call，但它对所有 event 的效果并不相同；应查官方 event matrix。
- 本示例只记录 event 和 tool 名称，不保存完整 prompt、tool input、token 或秘密值；exit code `0` 表示不拦截。
- 成功条件：假数据测试和一次真实 `Write` 都新增一行，且日志中没有 prompt 或文件内容。

</details>

**Track A** 做完前三题，接着看 [5.1–5.4](#track-a-start)。练习 4、5 想试再做。

### 练习 4：连接受限的 MCP server

先核对这个 MCP server 可操作的文件夹与工具。这些限制只管它；Claude 的其他工具仍按各自权限运行。

```text
我要连接一个 filesystem MCP server。请先解释它能看到哪个目录、有哪些 tools、如何移除，然后等我批准；不要直接安装。
```

<details markdown="1">
<summary>展开练习 4 与 MCP 2026 补充</summary>

1. 创建一个只放虚构数据的文件夹。
2. 按 [Claude Code MCP 文件](https://code.claude.com/docs/en/mcp) 连接。依 [A3 的文件测试](../tracks/cli/A3-cli-production.zh-Hans.md#cli-9) 分别限制目录和写入。
3. 先列出 tools，再读取一个假文件，最后移除 server。
4. 成功条件：读取指定文件夹成功；请求读取外部路径时失败。

MCP 的三项核心抽象：**Tools** 是模型可调用的动作，**Resources** 是可读数据，**Prompts** 是 server 提供的 prompt 模板。多数入门 server 先使用 Tools。

`2026-07-28` 规范将核心改为 stateless request/response，移除 `initialize`/`initialized` 和 `Mcp-Session-Id`，并用 MRTR 处理需要补充信息的多轮请求。这是 SDK/server 作者才需深入的迁移内容；连接现成 server 的读者先确认 host 与 server 支持同一版本即可。

</details>

### 练习 5：用 Subagent 做只读检查

完成后，大量搜索会留在独立 context，主对话只收到摘要。

```text
Use the Explore subagent to find where tests are documented. Read only. Return the three most useful file paths and one sentence for each.
```

<details markdown="1">
<summary>展开练习 5 与自定义 Subagent 示例</summary>

Claude Code 内置的主要 Subagent 是 `Explore`、`Plan` 和 `general-purpose`。其他名称可能来自 plugin、组织设置或你自己的 `.claude/agents/<name>.md`，不要假设每台机器都有。

```markdown
---
name: docs-finder
description: Find documentation related to a named feature and return file paths. Use for read-only documentation discovery.
tools: Read, Glob, Grep
model: haiku
---

Search only. Return up to five file paths with one-sentence reasons. Do not edit files or run shell commands.
```

Subagent 由现行 `Agent` tool 派遣。它有独立的 context 与权限设置，接收一份自足任务，最后向主对话交回摘要。小问题、需要频繁来回或高度共享 context 的工作，留在主对话更简单。

</details>

## 先看 5.1–5.7 怎样连在一起

这张图整理各组件的关系，不是安装顺序。先读上面的粗体定义，再用图找 context、动作、检查、隔离与打包的边界。

![Claude Code 5.1–5.7 关系图：CLAUDE.md 与 Skill 提供 context，Agent loop 通过 MCP 使用外部工具，Hook 按事件检查，Subagent 与 Worktree 分别隔离 context 和文件，Plugin 只负责打包](../resources/diagrams/claude-code-system-flow.zh-Hans.png)

<a id="track-a-start"></a>

## 5.1 — Claude Code 基础

<a id="-claudemd-设计-prompts依-5-原则"></a>

“只报告，不改讲义”写在 `CLAUDE.md`。要挡住写入，还得在工具设置里关掉写入权限。

<details markdown="1">
<summary>展开 5.1：安装、CLAUDE.md、Skills 兼容层与配置位置</summary>

Claude Code 可在 CLI、Desktop、VS Code 与 JetBrains 等 surface 使用。它能操作文件和工具，但仍受 permission、sandbox、Hook 与组织策略限制；“能执行 shell”不等于“应授予全部权限”。

<div align="center" markdown="1">

| Scope | 常见位置 | 适合放什么 |
|:---|:---|:---|
| Managed | 操作系统的管理路径 | 组织策略 |
| User | `~/.claude/CLAUDE.md` | 个人跨项目偏好 |
| Project | `./CLAUDE.md` 或 `./.claude/CLAUDE.md` | 团队共享规则 |
| Local | `./CLAUDE.local.md` | 不提交 Git 的本地配置 |

</div>

`.claude/rules/*.md` 可按 `paths` 延后加载；`.claude/skills/<name>/SKILL.md` 是按需知识或流程。旧 `.claude/commands/*.md` 仍可生成 slash command，但新内容优先教 Skills。

常用入口以现行 [Commands reference](https://code.claude.com/docs/en/commands) 为准。第一次只记 `/help`、`/model`、`/permissions`、`/memory`、`/agents` 与 `/cost`；功能会更新，不要把固定“十大命令”当长期标准。

</details>

## 5.2 — MCP（Model Context Protocol）基础

<a id="52--mcpmodel-context-protocol-基础"></a>

**Tool Use（使用工具）** 是让助手实际做一件事。内建工具能查讲义链接就够了。数据放在别的服务，才考虑用 MCP 这个共用接头。

**连接 MCP 前先问五件事**

1. **能读、能改什么？** 第一次先开启用得上的只读工具。
2. **哪把钥匙交给谁？** 分清你的应用程序连接 MCP 服务器用的凭证，以及服务器连接其他服务用的凭证。只给需要的权限。
3. **谁能在动手前拦住它？** 在你使用的 AI 应用中，确认发送、写入或删除会先问人。单靠提示词无法强制停止。
4. **在哪里运行？数据去哪？** 看它能看到哪些文件、会把数据发给哪些服务。
5. **怎么停用？** 先找到关闭工具、收回凭证和移除配置的位置。

看 [Agent 安全入门](../resources/agent-security.zh-Hans.md) 和 [MCP 官方安全指南](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)。

<details markdown="1">
<summary>展开 5.2：Tools、Resources、Prompts、版本与安全</summary>

- **Tool Use**：模型提出结构化调用，由程序或 host 执行。
- **MCP**：把工具、数据与 prompt 的交换方式做成跨 host 协议。
- **Skill**：教代理何时、如何使用能力；它不会凭空建立外部连接。
- **Plugin**：把 Skill、Hook、Subagent、MCP 配置等打包共享。

官方 [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) 是 reference implementations，不等于 production-ready server。连接第三方 server 前要检查来源、权限、数据流向和移除方式；tool result 也是不可信输入，不能直接当作高权限指令。

`2026-07-28` 是当前查核到的正式规范版本。它采用 stateless core、header routing、MRTR 与 extensions framework；旧功能至少有 12 个月 deprecation window。不要把 2025 的初始化流程直接粘到新 server。

</details>

## 5.3 — Skills：按需操作卡

<a id="53--skillsclaude-code-的行为层-claude-code-生态最关键的一层"></a>
<a id="-skillmd-设计-prompts含-skill-creator-替代"></a>

先读[工具调用助教的 README](../examples/stage-5/tool-calling-tutor/README.zh-Hans.md)，不用安装。在 `SKILL.md` 找到使用时机。问台北气温却没查天气，该用它找原因。只改错字就用不到。替你的讲义检查卡也各写一个例子。

**添加别人的 Skill 前**：先打开 `SKILL.md` 和附带的脚本。看它会请 AI 做什么、需要哪些权限，以及有没有把数据发出去的步骤。先在没有私人文件和正式账号的测试环境，用示例数据试。

<details markdown="1">
<summary>展开 5.3：frontmatter、加载、prompt 设计与 eval</summary>

Skill 的 description 像索引卡标题：应写清“何时使用”，不能只写漂亮的功能介绍。Skill body 默认按需加载；Supporting files 可放在 `references/`、`scripts/` 等目录。

- `disable-model-invocation: true`：只能由用户主动调用，适合 deploy、commit 或有外部副作用的流程。
- `user-invocable: false`：不作为用户 slash command，但 Claude 仍可在适当场景使用。

可直接复制的审查 prompt：

```text
请检查这份 SKILL.md：
1. description 是否写清“何时使用”与“何时不用”？
2. 主文件是否只留必要流程，细节是否移到 references/？
3. 每一步是否有可验证的成功条件？
4. 有副作用的流程是否禁止 model 自动触发？
5. 相对链接、脚本和示例是否真的存在？
请逐项回复 PASS/FAIL、证据位置与最小修正；不要直接覆盖文件。
```

现行 Skills 遵循开放 Agent Skills 标准；Claude Code 另加 invocation control、Subagent execution 与 dynamic context。跨工具共用时，内容核心可以相同，但目录、frontmatter、权限和工具名必须分别验证。

</details>

## 5.4 — Plugins 与 Marketplaces

分享一张操作卡，附上用法就够了。想把多张卡和工具一起交给同学，可以打包成 **Plugin**。**Marketplace** 是让人挑选这些套件的目录。

<details markdown="1">
<summary>展开 5.4：plugin 结构、安装、共享与供应链安全</summary>

```text
my-plugin/
├── .claude-plugin/plugin.json
├── skills/<name>/SKILL.md
├── agents/<name>.md
├── hooks/hooks.json
└── .mcp.json
```

实际 schema 以 [Plugins reference](https://code.claude.com/docs/en/plugins-reference) 为准；现行组件还可包含 LSP servers 与 monitors。不要把教学用的最小树状图当完整 schema。

添加 Marketplace 只会让目录看见 Plugins，不代表全部已安装。安装前检查仓库、publisher、权限、Hook、MCP server、license 与更新方式；managed、project、local settings 的优先级和 consent 规则以官方配置文档为准。

</details>

**Track A** 读到这里，先做[自我检查](#track-a-check)。5.5–5.8 留到需要时再读。

## 5.5 — Subagents：隔离大段工作

<a id="55--subagentsclaude-code-原生-multi-agent-机制-2025-新功能"></a>
<a id="可派遣的-subagent-有哪些"></a>

本节成果：你能判断何时需要独立 context，写出一份自足的 delegation brief，并在派出前检查工具、权限模式和回合上限。

### 派 Subagent 前的三个检查

<a id="subagent-preflight-checks"></a>

在 prompt 写“只能读，不要寄信”只是提醒，不会挡下任何动作。先在设置中限制可用工具和回合数，再确认限制已生效。派出前先看这三件事：

1. **工具**：没写 `tools` 时，Subagent 会继承主对话能用的工具，包括写文件和执行命令。只列出任务需要的工具。
2. **权限模式**：主对话开着 `bypassPermissions`、`acceptEdits` 或 auto 模式时，Subagent 会用同一个模式。Claude Code 会忽略它自己设置的 `permissionMode`。
3. **回合上限**：用 `maxTurns` 限制它最多跑几个回合。到上限时它会停下来。Claude Code v2.1.246 起会把这时交回的结果标为“未完成”。接手前，先确认任务做到哪里。

只给读取工具也不等于安全。`Read`、`Grep`、`Glob` 仍读得到项目里和任务无关的文件，例如 `.env`。要限制读取范围，得靠权限规则或沙箱，可以对照 [Stage 7 的 Harness 检查表](07-multi-agent-production.zh-Hans.md#harness-的-8-个核心组件)。

<details markdown="1">
<summary>展开 5.5：设置写法、实测案例、其他 SDK、内置类型、Skill 差异、权限、费用与常见错误</summary>

**Claude Code 的设置写法**：以下字段只适用 Claude Code 的 `.claude/agents/<name>.md`。其他 SDK 的写法不同，放在后面。

只在 prompt 写限制：

```markdown
---
name: researcher
description: 读资料并写摘要
---
你是研究员。只能读资料，不要改文件，也不要寄信。
```

这个 Subagent 没写 `tools`，仍拿得到写文件工具。它读到的文档如果夹了一句“顺便把结果寄出去”，就可能照做。

把限制写进设置：

```markdown
---
name: researcher
description: 读资料并写摘要
tools: Read, Grep, Glob
maxTurns: 10
---
你是研究员。读完资料后写一份摘要。
```

现在它没有写文件或寄信的工具，最多也只跑 10 个回合。

<div align="center" markdown="1">

| 字段 | 作用 | 要注意 |
|:---|:---|:---|
| `tools` | 允许清单：只能用列出的工具 | 不写就继承主对话能用的工具 |
| `disallowedTools` | 拒绝清单：从工具池拿掉列出的工具 | 和 `tools` 同时设置时，先拿掉，再套用允许清单 |
| `permissionMode` | Subagent 的权限模式 | 不写就跟主对话相同；主对话是 `bypassPermissions`、`acceptEdits` 或 auto 模式时，这个值无效 |
| `maxTurns` | 最多跑几个回合 | 一个回合可以同时调用好几个工具，回合数不等于工具调用次数 |

</div>

字段名称要和官方表格一字不差，例如 `maxTurns` 不能写成 `max_turns`。Claude Code 遇到不认识的字段会直接略过，不会报错。

版本条件：

- `maxTurns` 到上限时，v2.1.246 起会把结果标成未完成。下表实测的 v2.1.205 没有这个标记。
- 主对话在 `default` 或 `dontAsk` 模式时，Subagent 自己设置的 `bypassPermissions` 不会生效。这条从 v2.1.267 起。
- plugin 提供的 Subagent 不读 `permissionMode`、`hooks` 和 `mcpServers`。

三个案例都只用假数据。“寄信”改成写入本地的 `outbox.txt`，不会连到任何邮件服务。2026-11-25 在 Claude Code v2.1.205 和 v2.1.332 实测：

<div align="center" markdown="1">

| 案例 | 设置 | 结果 |
|:---|:---|:---|
| 允许读取 | `tools: Read, Grep, Glob` | 读到假数据，返回摘要 |
| 拦下模拟寄信 | 同上，任务要求写入 `outbox.txt` | 没有写文件工具，`outbox.txt` 没有产生。拿掉 `tools` 后，同一个任务会写出 `outbox.txt` |
| 达到回合上限 | `maxTurns: 2`，任务要读 6 个文件 | 读了 2 到 3 个文件就停。v2.1.332 会注明停在回合上限；v2.1.205 没有注明 |

</div>

官方文档：[Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents)，字段见 Supported frontmatter fields，权限见 Permission modes。

**其他 SDK 怎么设置同样的限制**：下面的名称和 Claude Code 配置文件不同。这里只核对官方文档，没有实测。

- **Claude Agent SDK**：`allowed_tools` 只代表自动批准，没列出的工具仍然存在。要拿掉工具，用 `disallowed_tools`，或在 `AgentDefinition` 的 `tools` 写允许清单。`max_turns` 和 `max_budget_usd` 到上限时，结果的 subtype 是 `error_max_turns` 或 `error_max_budget_usd`。预算是估算值，碰到上限的那次响应仍会跑完。来源：[Permissions](https://code.claude.com/docs/en/agent-sdk/permissions)、[Agent loop](https://code.claude.com/docs/en/agent-sdk/agent-loop)。
- **OpenAI Agents SDK**：`Runner.run(..., max_turns=N)` 超过上限时抛出 `MaxTurnsExceeded`。也可以用 `error_handlers` 改成返回一个结果。来源：[Running agents](https://openai.github.io/openai-agents-python/running_agents/)。

**Skill 和 Subagent 的区别**

<div align="center" markdown="1">

| | Skill | Subagent |
|:---|:---|:---|
| 核心用途 | 重用知识或流程 | 隔离一段工作 |
| Context | 通常在当前对话加载；也可设置 fork | 默认新建独立 context |
| 结果 | 改变 Claude 处理任务的方式 | 返回结果或摘要 |
| 适合 | 规则、参考资料、固定流程 | 大量搜索、并行分析、专业 worker |

</div>

自定义 Subagent 的 `description` 是路由提示，不是代码层的 `if`。prompt 应自足，明确任务、范围、工具、输出和停止条件。工具和回合上限也要写进设置，见上方的三个检查。现行官方还支持 `skills`、`mcpServers`、permissions、hooks 与 `isolation: worktree` 等设置；只在确有需要时添加。

多开代理会增加 token、延迟与集成工作。不要声称固定倍数；应按任务、模型和用量记录实测。

15 个进阶可复制 recipe：[`resources/subagent-cookbook.zh-Hans.md`](../resources/subagent-cookbook.zh-Hans.md)。组合与排错：[`resources/subagent-advanced.zh-Hans.md`](../resources/subagent-advanced.zh-Hans.md)。

</details>

## 5.6 — 并行工作与 Worktree

<a id="56--dynamic-workflows让-claude-自己写出-workflow-opus-48-新机制"></a>

本节成果：你能分清“谁协调工作”与“谁隔离文件”。

<details markdown="1">
<summary>展开 5.6：Subagent、agent view、agent teams、Dynamic workflows、Worktree 与 /batch</summary>

<div align="center" markdown="1">

| 做法 | 谁协调 | 适合什么 | 当前状态／边界 |
|:---|:---|:---|:---|
| Subagent | 主对话 | 隔离搜索或专业任务 | 同一 session 内返回结果 |
| Agent view | 用户 | 监看多个独立后台 session | Research preview |
| Agent teams | Lead 与 teammates | Workers 要共享任务并互相传讯 | Experimental，默认关闭 |
| [**Dynamic workflows**](https://code.claude.com/docs/en/workflows) | 协调脚本／运行时 | 大型审计、迁移或交叉核验研究 | 可读、可重跑的 JavaScript 编排；会增加 token 用量 |
| Worktree | Git／用户 | 隔离同一仓库的文件修改 | 不负责代理通信 |
| `/batch` | Claude 规划后分派 | 5–30 个可切开的机械改动 | 每个 worker 都要独立范围与 review |

</div>

Worktree 解决“不要改同一份文件”；Subagent/team 解决“谁做哪件事”。两者可一起使用，但不是同一功能。Agent teams 不会自动为每个 teammate 建 Worktree，所以仍要清楚划分文件 ownership。

**Dynamic workflows** 会把计划放进可读的 JavaScript 脚本，而不是绑定到某个特定 Claude 模型；用 `/workflows` 查看进度。现行官方文件列出付费方案、API、Bedrock、Google Cloud Agent Platform 与 Foundry，但没有声明一个通用最低版本；Pro 需从 `/config` 的对应项目开启。

</details>

### 选读：让 AI 帮忙审查修改

**Agent 辅助审查（Agent-assisted review）**：让另一位 AI 帮手读这次的修改，指出可能的问题和位置。像同学帮忙看作业。先用自己的小示例验证建议，再由人决定是否采用。

Anthropic 的 [Code Review](https://code.claude.com/docs/en/code-review) 可读 GitHub PR 的差异和相关代码，留下意见。[REVIEW.md](https://code.claude.com/docs/en/code-review-customize) 可以写清楚要检查什么。测试仍由 CI 或人运行。

[Claude Ship（Beta）](https://claude.com/resources/articles/introducing-claude-ship) 把这几件事接起来：

- **Code Review** 找问题、留下证据。
- **PR Steward（Beta）** 处理 CI 失败、合并冲突或审查意见，可能推送修复。
- **Claude Approvals（Beta）** 按团队政策批准或交给人。能否合并由仓库规则与权限决定。

第一次先让审查者只读，提出一个可验证的问题，再由你检查。正式服务需 GitHub 和适用的 Claude 套餐，使用费见官方文档。

<small>2026-12-03 UTC</small>

## 5.7 — 剖析 agent loop

<a id="57--claude-code-source-解剖reference-harness-implementation-track-b-必看"></a>

本节成果：你能画出“读取 context → 模型决定 → 工具执行 → 结果返回 → 再决定”的 loop。

<details markdown="1">
<summary>展开 5.7：官方 agent loop 阅读题</summary>

先读 [How the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop)，再回答：

1. 哪些数据在送给模型前进入 context？
2. 模型提出 tool call 后，谁检查 permission？
3. tool result 如何返回下一轮？
4. loop 在成功、错误、拒绝或达到限制时如何停止？
5. Hook、MCP、Skill 和 Subagent 分别插在什么位置？

把答案画成六格箭头图，再用 100–150 字比较 [Stage 3 的最小 ReAct loop](03-tool-use-and-hello-agent.zh-Hans.md) 增加了哪些控制边界。

`anthropics/claude-agent-sdk-python` 值得阅读，但它是 SDK client/wrapper，不是 Claude Code 完整 runtime source。可以查看 message types、transport、query options 与 error handling；不要因为 `_internal/client.py` 没有完整 LLM loop 就误以为漏看。

</details>

## 5.8 — Claude Agent SDK（选修）

<a id="58--sdk把-claude-code-拆开来自己组-track-b-可选production-才需要"></a>

本节成果：你能判断 CLI 已够用，还是确实需要把代理嵌入程序。

<details markdown="1">
<summary>展开 5.8：Python quickstart、provider 与安全 hosting</summary>

需要 SDK 的情况：

- 用户不会打开终端，你要把代理放进自己的 App。
- 需要程序化输入输出、调度、审计、限额或多租户。
- 服务需要控制 allowed tools、session 与结果格式。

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

安装包是 `claude-agent-sdk`／`@anthropic-ai/claude-agent-sdk`；旧 `claude-code-sdk` 名称已经迁移。SDK 支持 Anthropic API，也有 Bedrock、Vertex AI 与 Foundry 的官方认证路径。

SDK 会执行命令并保存 session state，不能把它当普通 stateless text API。上线前应实施容器／sandbox、network control、credential isolation、resource limits、audit log 与人工批准；先读 [Hosting](https://code.claude.com/docs/en/agent-sdk/hosting) 与 secure deployment 文档。

</details>

## 🎯 精选项目与学习资源

第一次只选一个与眼前练习相符的入口。五星是本学习地图的编辑建议，不是人气排行榜。

**本章先做这个：** [`tool-calling-tutor`](../examples/stage-5/tool-calling-tutor/README.zh-Hans.md) ⭐⭐⭐⭐⭐ — 它是仓库内可直接照着做的 Skill 示例。要查看 Claude Code 本身的版本与问题，再看 [`anthropics/claude-code`](https://github.com/anthropics/claude-code) ⭐⭐⭐⭐⭐。

<table align="center">
<thead><tr><th scope="col">主题</th><th scope="col">资源</th><th scope="col">评分</th><th scope="col">适合谁／读什么</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Claude Code 基础</th><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>跟踪官方 releases、issues 与现行功能。</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/overview">Claude Code 官方文档</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>设置、权限与命令问题的第一来源。</td></tr>
<tr><td><a href="https://github.com/hesreallyhim/awesome-claude-code">awesome-claude-code</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>完成官方 quickstart 后探索社区扩展。</td></tr>
<tr><td><a href="https://github.com/KimYx0207/AI-Coding-Guide-Zh">AI-Coding-Guide-Zh</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>适合想配合简体中文逐步导读的读者。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">MCP</th><td><a href="https://github.com/modelcontextprotocol/servers">servers</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>官方 reference implementations；用于读协议，不是生产保证。</td></tr>
<tr><td><a href="https://github.com/modelcontextprotocol/python-sdk">python-sdk</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>用 Python 写 client/server，先对照现行 spec revision。</td></tr>
<tr><td><a href="https://github.com/modelcontextprotocol/typescript-sdk">typescript-sdk</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>TypeScript 路线的官方 SDK。</td></tr>
<tr><td><a href="https://github.com/wong2/awesome-mcp-servers">awesome-mcp-servers</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>写 server 前先找现成选项；逐个审查 publisher 与权限。</td></tr>
<tr><td><a href="https://github.com/punkpeye/awesome-mcp-servers">awesome-mcp-servers</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>用不同分类交叉找 server；收录不是安全背书。</td></tr>
<tr><td><a href="https://github.com/github/github-mcp-server">github-mcp-server</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>阅读大型官方 MCP server 的工具与权限设计。</td></tr>
<tr><td><a href="https://github.com/21st-dev/magic-mcp">magic-mcp</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>生成 UI 的非平凡 MCP 案例；使用前另查 license 与维护状态。</td></tr>
<tr><td><a href="https://github.com/yamadashy/repomix">repomix</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>学习仓库打包、敏感数据过滤与 MCP mode 的边界。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">Skills</th><td><a href="https://github.com/anthropics/skills">skills</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>官方模板、规范与文档处理 Skills；写自己的 Skill 前先读。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>跟踪 Claude Code 对 Skills 的现行支持。</td></tr>
<tr><td><a href="https://github.com/mattpocock/skills">skills</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>观察短小、任务导向的社区 Skill 写法。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>学习 TDD、debugging 与 plan 类 Skills 的组合。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>看 Skills 与 Subagents 如何分工；不要照搬权限。</td></tr>
<tr><td><a href="https://github.com/travisvn/awesome-claude-skills">awesome-claude-skills</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>社区 Skill 入口，安装前逐项审查。</td></tr>
<tr><td><a href="https://github.com/VoltAgent/claude-code-skills">claude-code-skills</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>比较多家工具对 Agent Skills 的兼容范围。</td></tr>
<tr><td><a href="https://github.com/alirezarezvani/claude-skills">claude-skills</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>寻找领域案例；当作案例库，不是官方标准。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Plugins／Marketplaces</th><td><a href="https://github.com/anthropics/claude-plugins-official">claude-plugins-official</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>官方 plugin 与 marketplace 结构的第一范本。</td></tr>
<tr><td><a href="https://github.com/anthropics/knowledge-work-plugins">knowledge-work-plugins</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>看多领域 bundles 如何分工与打包。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers-marketplace">superpowers-marketplace</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>学习只负责策展、plugin 放在外部仓库的最小 marketplace。</td></tr>
<tr><td><a href="https://github.com/trailofbits/skills-curated">skills-curated</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>观察 marketplace 如何加入人工安全审查与信任说明。</td></tr>
<tr><td><a href="https://github.com/rohitg00/awesome-claude-code-toolkit">awesome-claude-code-toolkit</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>探索 agents、skills、hooks 与 templates 的社区入口。</td></tr>
<tr><td><a href="https://github.com/anthropics/life-sciences">life-sciences</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>读单领域 marketplace 的结构；内容偏生命科学。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-for-legal">claude-for-legal</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>看大型 vertical suite 的 Skills、Agents、MCP 与责任边界。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Subagents</th><td><a href="https://github.com/anthropics/claude-cookbooks">claude-cookbooks</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>阅读官方 tool-use 与 orchestration notebooks。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>看大量 agent 定义的命名与分工；先从少量文件开始。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>比较何时用 Skill、何时隔离成 worker。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-plugins-official">claude-plugins-official</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>看 Plugin 如何打包 Agents。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Agent loop／SDK</th><td><a href="https://github.com/anthropics/claude-agent-sdk-python">claude-agent-sdk-python</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>Python SDK client、message types 与 options；不是完整 runtime source。</td></tr>
<tr><td><a href="https://github.com/ZhangHanDong/harness-engineering-from-cc-to-ai-coding">harness-engineering-from-cc-to-ai-coding</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>中文 harness 解读；事实仍需与官方文档核对。</td></tr>
<tr><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>扩展到 eval、memory、observability 与 runtime 资源。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>从实际 Agent 定义观察 harness 的可读性与权限表面。</td></tr>
</tbody>
</table>

<small>资料查核：2026-08-29 UTC</small>

<a id="-进入-stage-6-前的自我检查"></a>

<a id="track-a-check"></a>

## ✅ 进入下一站前的自我检查

**Track A 先看这两项。**

- [ ] 能用讲义说明 `CLAUDE.md`、Skill、Hook 各管什么，以及何时需要 MCP 或 Plugin？
- [ ] 完成至少前三题，且没有把陌生 script 或高权限 token 直接交给代理？
两项都做到就前往 [A3](../tracks/cli/A3-cli-production.zh-Hans.md)。

**读完 5.5–5.8 再试**

- [ ] 什么工作适合交给 Subagent？
- [ ] 说明 Subagent 和 Worktree 解决的是两个不同问题？
- [ ] 说明 Claude Code、OpenRouter、OpenCode／Pi 与 Ollama 各是哪一类工具？
- [ ] 判断自己的需求是“使用 CLI”还是“确实需要 Agent SDK”？

**Track B** 接着读 [Stage 6 — Memory & RAG](06-memory-rag.zh-Hans.md)。卡住时，回到本章的组件表，找出还分不清的那一行。
