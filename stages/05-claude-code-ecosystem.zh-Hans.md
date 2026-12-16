# Stage 5 — Claude Code 生态系统 ⭐⭐

> [繁體中文](./05-claude-code-ecosystem.md) | **简体中文** | [English](./05-claude-code-ecosystem.en.md)

<!-- freshness: canonical=stages/05-claude-code-ecosystem.md; verified_on=2026-12-16; scope=claude-code,mcp,skills,plugins,subagents,workflows,agent-sdk,security; max_age_days=90 -->

“我想做番茄炒蛋，家里有蛋，还要买什么？”

这份食谱只列了番茄和蛋。把食谱和现有食材交给 **Claude Code**，它就能找出还缺番茄。

换一道菜，也可以照这三步做。先看食谱，再对照家里的食材，最后列出要买的东西。把这三步写成一张操作卡（**Skill**），助手下次就能照着做。

检查项目的使用说明也能用同样的方法。先列出新手需要知道的事，再逐项核对说明。这一章会用一份故意漏写一步的说明，看看助手能不能找出新手会卡在哪里。

## 📌 学习目标

- 分清楚每次都要遵守的规则，和做某件事才用得到的步骤。
- 让助手指出说明漏了什么，并回到原文核对。
- 从记录看出助手想用哪个工具，分清“想写入文件”和“写成功”。
- 判断什么时候需要接外部数据，什么时候才值得分工。

## 🧩 先认识核心术语

<a id="stage5-terms"></a>

先看前三行。等你想接别的服务，或找人分工，再回来查后面几行。

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">先处理什么</th><th scope="col" width="232" nowrap="nowrap">核心词</th><th scope="col" nowrap="nowrap">用通俗的话说</th><th scope="col" nowrap="nowrap">本章用法与注意事项</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">先做什么</th><td><a id="claude-code"></a><strong>Claude Code</strong></td><td>能在终端里读文件、修改文件和运行命令的助手。</td><td>先让它读一份练习文件，看看它找到了什么。</td></tr>
<tr><td><a id="claudemd"></a><strong>CLAUDE.md</strong></td><td>项目的规则卡，每次开始工作时提醒助手。</td><td>写下“只报告，不改原文”。要禁止写入文件，还得限制工具权限。</td></tr>
<tr><td><a id="skillskillmd"></a><strong>Skill（SKILL.md）</strong></td><td>需要时才拿出来照做的步骤，写在 <code>SKILL.md</code>。</td><td>把检查说明书的方法存一次，下次就能再用。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">再加什么</th><td><a id="mcpmodel-context-protocol"></a><strong>MCP（Model Context Protocol）</strong></td><td>让助手连接其他工具和数据的共同规格，像规格相同的插座。</td><td>说明书就在电脑里，先不用接外部服务。</td></tr>
<tr><td><a id="hook"></a><strong>Hook</strong></td><td>某件事发生时，自动运行一段你设好的程序。</td><td>像门铃，有人按就会响。这次只记录写文件的请求。</td></tr>
<tr><td><a id="plugin-与-marketplace"></a><strong>Plugin 与 Marketplace</strong></td><td>Plugin 把工具和操作卡打包。Marketplace 是找这些软件包的目录。</td><td>分享一张卡就够时，直接给同学那份文件。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">怎么分工</th><td><a id="subagent"></a><strong>Subagent</strong></td><td>单独接手一项任务的助手，有自己的对话空间。</td><td>请它去翻一叠文档，只带回相关页码和理由。</td></tr>
<tr><td><a id="worktree"></a><strong>Worktree</strong></td><td>同一个 Git 项目的另一个工作目录，像多一张书桌。</td><td>两边各改一份文件。合并前仍要比对差异。</td></tr>
<tr><td><a id="claude-agent-sdk"></a><strong>Claude Agent SDK</strong></td><td>让程序调用助手的开发工具包（Software Development Kit）。</td><td>想把检查功能做成网站按钮时，再看这一项。</td></tr>
</tbody>
</table>
</div>

![上排用 CLAUDE.md 写规则、Skill 存步骤、MCP 接数据、Hook 检查事件。下排用 Subagent 分工、Worktree 分开文件、Plugin 打包、Agent SDK 连接程序。](../resources/diagrams/claude-code-extension-map.zh-Hans.png)

## 一张表先选对组件

<a id="-7-layer-architecture-map先看这张图再读-51-57"></a>

<div class="reader-table-picker" align="center" markdown="1">

| 遇到什么事 | 先怎么做 | 要加工具吗？ |
|:---|:---|:---|
| 只想查这一份说明 | 直接问“新手还缺哪一步？” | 先不用 |
| 每次都怕助手改掉原文 | 把规则写进 `CLAUDE.md` | 也要限制写入权限 |
| 每次都要检查相同的四项 | 写成 Skill | 需要时自己叫它 |
| 想知道助手有没有要求写入文件 | 设置 Hook 记录请求 | 再看文件有没有变 |

</div>

> Claude Code、OpenCode 和 Pi 都是能动手改代码的助手。OpenRouter 帮你把请求送到模型，Ollama 让你在自己的电脑跑模型。选工具时可回看 [Track A1](../tracks/cli/A1-cli-intro.zh-Hans.md)。

## 🚪 进入条件与阅读路径

- **Track A｜使用助手**　在 [A2](../tracks/cli/A2-cli-workflow.zh-Hans.md#cli-6) 查过讲义的链接，现在试着让同学也能照做。先看必修阅读第 1、3 项，做[练习 1–3](#track-a-practice)，再读 [5.1–5.4](#track-a-start)。通过[自我检查](#track-a-check)就到 [A3](../tracks/cli/A3-cli-production.zh-Hans.md)。
- **Track B｜打造助手**　在 [Stage 3](03-tool-use-and-hello-agent.zh-Hans.md) 学过查天气，也在 [Stage 4](04-agent-frameworks.zh-Hans.md) 写过旅游简介。直接到 [5.5](#track-b-start) 看怎么把查资料交给另一个助手。读到 5.7，想把助手接进程序再读 5.8。

<details markdown="1">
<summary>⏱ 开始前：时间、环境、认证与费用</summary>

- **时间**：主线约 6–10 小时；完成全部选读和项目约 15–25 小时。
- **环境**：Git、终端，以及一个不含敏感数据的练习仓库。
- **认证**可用 Claude 账户或 Anthropic API。云平台包括 Amazon Bedrock、Claude Platform on AWS、Google Cloud Agent Platform（原 Vertex AI）和 Microsoft Foundry。
- **费用**取决于用量。先做不调用模型的文件和设置检查。打开 Claude Code 后，用 `/usage`（别名 `/cost`）查看用量。
- **安全**：第一轮只用示例仓库、只读 MCP 和最小权限；不要放入生产 token、SSH key 或真实客户数据。

</details>

## 📚 必修阅读

先用 [quickstart](https://code.claude.com/docs/en/quickstart) 开始第一次对话，再看[项目规则怎么写](https://code.claude.com/docs/en/memory)。其他文档用到再查。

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

先新建一个不含个人信息的空文件夹。把下面三行保存为 `README.md`。**README** 是给第一次打开项目的人看的使用说明。

```text
用途：列出做番茄炒蛋还缺的食材。
安装：装好 Python 3，不需要其他软件包。
许可证：https://opensource.org/license/mit
```

读完后，你知道要输入哪一行命令吗？这份说明故意少了运行示例。只查文本，不用安装或运行程序。

还没用过 Claude Code，也可以先用纸笔找缺项。要实际调用模型，先确认账户用量和费用。前三题都在这个练习文件夹里做。

### 练习 1：写一张最小项目守则

把下面四行保存为同一个文件夹里的 `CLAUDE.md`。先让助手说出它打算怎么查。

```text
Purpose：帮初次使用的人检查 README.md。
Do not：检查时不修改文件、不运行示例。
Verify：对照用途、安装步骤、运行示例、许可证链接。
Deliver：只列缺项，并说明你看了哪些行。
```

在这个文件夹里打开 Claude Code，问它“你要检查哪四项？哪些事不能做？”核对它有没有答对，确认原文件没变。

<details markdown="1">
<summary>展开练习 1 的步骤与检查</summary>

`CLAUDE.md` 和 `README.md` 放在同一个文件夹。若助手答错，用 `/memory` 确认加载了哪份规则。

建议让 `CLAUDE.md` 少于 200 行。用 `@path` 引用其他文件，方便分开整理规则，但引用的内容仍会加载到对话中。如果只想在处理特定路径下的文件时才加载规则，请把规则放在 `.claude/rules/`，并在文件开头的配置区（frontmatter）填写 `paths`。

</details>

### 练习 2：把重复流程做成 Skill

把刚才的四项检查写进项目的 `.claude/skills/readme-check/SKILL.md`。在 PowerShell 先建文件夹。下方有完整文件和 macOS／Linux 命令。

```powershell
New-Item -ItemType Directory -Force .claude\skills\readme-check
```

存好后在 Claude Code 输入 `/readme-check`。它应该只指出“缺少运行示例”。如果它说全部通过，请它指出哪一行教了你怎么运行。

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
3. Cite the lines that cover each item. Flag missing items without inventing line numbers. Return PASS only if all four are present.
```

macOS/Linux：

```bash
mkdir -p .claude/skills/readme-check
```

先核对文件开头的 YAML 配置（frontmatter），再到 Claude Code 输入 `/readme-check`。设置了 `disable-model-invocation: true`，就得由你亲自启动这个 Skill。这样你就能决定它何时运行，尤其适合会修改文件或影响外部服务的任务。

想看一张真的能用的操作卡？如果 Stage 3 的模型直接回答天气，却没调用工具，可以跟着[工具调用助教的安装步骤](../examples/stage-5/tool-calling-tutor/README.zh-Hans.md)试一次。

</details>

<a id="练习-3添加一个只读-hook"></a>

### 练习 3：添加一个只观察、不拦截的 Hook

前两题都没请助手写入文件。现在设置一个 Hook，让它在工具动手前（`PreToolUse`）记下写入文件或修改文件的请求。先用 PowerShell 建文件夹，再照下方步骤设置。

```powershell
New-Item -ItemType Directory -Force .claude/hooks
```

先发一条测试数据，再请助手用 `Write` 新建 `hook-demo.txt`。记录应多两行。这个 Hook 不会批准或挡下操作。请打开 `hook-demo.txt` 确认内容。若写入被拒，保留原本的权限。

<details markdown="1">
<summary>展开练习 3：直接复制 Hook、配置与验证步骤</summary>

用 macOS 或 Linux，先运行 `mkdir -p .claude/hooks`。以下命令需要 Python 3。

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

下面的配置用 Windows 的 `python`。在 macOS 或 Linux 上，先用 `python3 --version` 确认版本，再把配置改成 `"command": "python3"`。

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

macOS／Linux 可改用

```bash
echo '{"hook_event_name":"PreToolUse","tool_name":"Write"}' | python3 .claude/hooks/log-tool.py
cat .claude/hooks/events.jsonl
```

在 Claude Code 用 `/hooks` 确认设置已加载。请它“只用 Write 创建 hook-demo.txt，内容写 OK”。若工具被拒绝，保留原本的权限，回头比对请求记录和实际文件。

- Hook 可以是 shell command、HTTP endpoint、prompt、agent 或 MCP tool；并非每种 event 都支持每种 handler。
- `PreToolUse` 的 exit code `2` 可以拦截 tool call，但它对所有 event 的效果并不相同；应查官方 event matrix。
- 本示例只记录 event 和 tool 名称，不保存完整 prompt、tool input、token 或秘密值；exit code `0` 表示不拦截。
- 成功条件：假数据测试和一次真实 `Write` 都新增一行，且日志中没有 prompt 或文件内容。

</details>

**Track A** 做完前三题，接着看 [5.1–5.4](#track-a-start)。练习 4、5 想试再做。

### 练习 4：连接受限的 MCP server

这题可以到 A3 再做。假设说明书搬到另一个文件夹，先问清楚外部文件服务能读哪里、能不能写。这些限制只管这个服务，其他工具要分开设置。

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

`2026-07-28` 规范将核心改为 stateless request/response，移除 `initialize`/`notifications/initialized` 和 `Mcp-Session-Id`，并用 MRTR 处理需要补充信息的多轮请求。这是 SDK/server 作者才需深入的迁移内容；连接现成 server 的读者先确认 host 与 server 支持同一版本即可。

</details>

### 练习 5：用 Subagent 做只读检查

只有一份说明时，自己看最快。文档多了，再让另一个助手找出哪里写了测试方法。先确认 `Explore` 可用，并检查它能用的工具。想限制成只能搜索和读文件，可用下方的 `docs-finder`。

```text
请把这项工作交给已设置好的只读助手。找出哪些文档说明了怎么测试。
最多列出三个文件路径，各附一句理由。找不到就说找不到。不要修改文件或运行命令。
```

逐一打开它列的文件核对。如果只查刚才的 `README.md`，答“没找到测试方法”就对了。

<details markdown="1">
<summary>展开练习 5 与自定义 Subagent 示例</summary>

Claude Code 内置的主要 Subagent 是 `Explore`、`Plan` 和 `general-purpose`。其他名称可能来自 plugin、组织设置或你自己的 `.claude/agents/<name>.md`，不要假设每台机器都有。

需要自定义助手时，把这段保存为 `.claude/agents/docs-finder.md`，重新打开对话。请它接手前先核对工具和读取范围。

```markdown
---
name: docs-finder
description: Find documentation related to a named feature and return file paths. Use for read-only documentation discovery.
tools: Read, Glob, Grep
model: haiku
---

Search only. Return up to three file paths with one-sentence reasons. If none match, say so. Do not edit files or run shell commands.
```

Claude Code 通过 `Agent` 工具把任务交给 Subagent。它有自己的对话上下文和权限设置，所以要一次说清楚任务和必要的背景。完成后，它会把摘要发回主对话。简单的问题、需要反复讨论的事，或必须参考大段对话的任务，留在主对话里处理更方便。

</details>

## 先看 5.1–5.7 怎样连在一起

图上的箭头表示数据怎么传，跟安装顺序无关。从中间的 **Agent loop** 开始，沿着两条绿色箭头看。助手通过 MCP 请求外部数据，读完返回结果，再决定要不要继续。左下角的 Hook 可以记录这次请求。要确认文件有没有改过，还得对比内容。

![Claude Code 5.1–5.7 关系图：CLAUDE.md 与 Skill 提供 context，Agent loop 通过 MCP 使用外部工具，Hook 按事件检查，Subagent 与 Worktree 分别隔离 context 和文件，Plugin 只负责打包](../resources/diagrams/claude-code-system-flow.zh-Hans.png)

<a id="track-a-start"></a>

## 5.1 — Claude Code 基础

<a id="-claudemd-设计-prompts依-5-原则"></a>

回到 A2 的讲义。想让助手找出失效链接，可以在 `CLAUDE.md` 写“只报告，不改讲义”。要挡住写入，还得在工具设置里关掉写入权限。

<details markdown="1">
<summary>展开 5.1：安装、CLAUDE.md、Skills 兼容层与配置位置</summary>

你可以在 CLI、Desktop、VS Code 或 JetBrains 中使用 Claude Code。它能读写哪些文件、使用哪些工具，取决于权限、沙箱、Hook 和组织策略。即使它能执行 shell 命令，也只给它这次任务需要的权限。

<div align="center" markdown="1">

| Scope | 常见位置 | 适合放什么 |
|:---|:---|:---|
| Managed | 操作系统的管理路径 | 组织策略 |
| User | `~/.claude/CLAUDE.md` | 个人跨项目偏好 |
| Project | `./CLAUDE.md` 或 `./.claude/CLAUDE.md` | 团队共享规则 |
| Local | `./CLAUDE.local.md` | 不提交 Git 的本地配置 |

</div>

`.claude/rules/*.md` 可按 `paths` 延后加载；`.claude/skills/<name>/SKILL.md` 是按需知识或流程。旧 `.claude/commands/*.md` 仍可生成 slash command，但新内容优先教 Skills。

常用入口以现行 [Commands reference](https://code.claude.com/docs/en/commands) 为准。第一次只记 `/help`、`/model`、`/permissions`、`/memory`、`/agents` 与 `/usage`；功能会更新，不要把固定“十大命令”当长期标准。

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

先读[工具调用助教的 README](../examples/stage-5/tool-calling-tutor/README.zh-Hans.md)，暂时不用安装。打开 `SKILL.md`，看看什么时候该用这个 Skill。如果模型没查天气就回答台北的气温，可以请助教找原因。只想改错字时，就用不到它。换成你写的讲义检查卡，什么时候该用？什么时候用不到？各写一个例子。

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

<a id="track-b-start"></a>

## 5.5 — Subagents：隔离大段工作

<a id="55--subagentsclaude-code-原生-multi-agent-机制-2025-新功能"></a>
<a id="可派遣的-subagent-有哪些"></a>

**从 Stage 4 接着读**　写台北旅游简介时，你可以请另一个助手查资料，自己留在原本的对话里写稿。这个分头工作的助手叫 **Subagent**。想先看其他名词，回到[核心词表](#stage5-terms)。

交代任务时，说清楚要查哪里、带回什么、何时停。例如“只读这两份景点介绍，列出开放时间和出处。找不到就停，别猜，也不要发布。”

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

两个助手只查资料，各自读完再回报就好。如果两边都要改同一份旅游简介，给它们各一个 **Worktree**，让它们分开改。最后由你比对两份草稿，决定留下哪一版。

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

用 Subagent 或团队分工时，先说好谁负责哪些文件。如果几个助手都要改同一份文件，可以用 Worktree 让它们各改一份副本。Agent teams 不会自动为每位成员创建 Worktree。

**Dynamic workflows** 会把计划放进可读的 JavaScript 脚本，而不是绑定到某个特定 Claude 模型；用 `/workflows` 查看进度。现行官方文件列出付费方案、API、Bedrock、Google Cloud Agent Platform 与 Foundry，但没有声明一个通用最低版本；Pro 需从 `/config` 的对应项目开启。

</details>

### 选读：让 AI 帮忙审查修改

**Agent 辅助审查（Agent-assisted review）**：让另一位 AI 帮手读这次的修改，指出可能的问题和位置。像同学帮忙看作业。先用自己的小示例验证建议，再由人决定是否采用。

Anthropic 的 [Code Review](https://code.claude.com/docs/en/code-review) 可读 GitHub PR 的差异和相关代码，留下意见。[REVIEW.md](https://code.claude.com/docs/en/code-review-customize) 可以写清楚要检查什么。测试仍由 CI 或人运行。

[Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) 把审查、修复和批准串在一起。

- **Code Review** 已正式推出，负责找问题并留下证据。
- **PR Steward（Beta）** 处理 CI 失败、合并冲突或审查意见，可能推送修复。
- **Claude Approvals（Beta）** 按团队政策批准或交给人。能否合并由仓库规则与权限决定。

第一次先让审查者只读，提出一个可验证的问题，再由你检查。正式服务需 GitHub 和适用的 Claude 套餐，使用费见官方文档。

<small>2026-12-03 UTC</small>

## 5.7 — 剖析 agent loop

<a id="57--claude-code-source-解剖reference-harness-implementation-track-b-必看"></a>

助手读景点介绍，发现少了开放时间，就决定再查一次。每次做一步、看结果、再决定下一步，叫作 **Agent loop**。两份资料都查完还没有答案，就停下来标“待确认”。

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

偶尔查一份简介，在终端下命令就够了。想让同学在网站上按“检查简介”就得到结果，再用 **Claude Agent SDK** 把这项工作接进程序。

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

示例中的 `allowed_tools` 会预先批准 `Read` 和 `Glob`。其他工具仍可能可用，请另设工具清单和文件权限。

安装包是 `claude-agent-sdk`／`@anthropic-ai/claude-agent-sdk`；旧 `claude-code-sdk` 名称已经迁移。SDK 支持 Anthropic API，也有 Bedrock、Claude Platform on AWS、Google Cloud Agent Platform 与 Foundry 的官方认证路径。

SDK 会执行命令并保存 session state，不能把它当普通 stateless text API。上线前应实施容器／sandbox、network control、credential isolation、resource limits、audit log 与人工批准；先读 [Hosting](https://code.claude.com/docs/en/agent-sdk/hosting) 与 secure deployment 文档。

</details>

## 🎯 精选项目与学习资源

第一次只选一个与眼前练习相符的入口。五星是本学习地图的编辑建议，不是人气排行榜。

**本章先做这个：** [`tool-calling-tutor`](../examples/stage-5/tool-calling-tutor/README.zh-Hans.md) ⭐⭐⭐⭐⭐ — 它是仓库内可直接照着做的 Skill 示例。要查看 Claude Code 本身的版本与问题，再看 [`anthropics/claude-code`](https://github.com/anthropics/claude-code) ⭐⭐⭐⭐⭐。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精选项目与学习资源" data-stage-projects="true">
<table align="center">
<thead><tr><th scope="col">主题</th><th scope="col">资源</th><th scope="col">评分</th><th scope="col">适合谁／读什么</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Claude Code 基础</th><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>跟踪官方 releases、issues 与现行功能。</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/overview">Claude Code 官方文档</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>设置、权限与命令问题的第一来源。</td></tr>
<tr><td><a href="https://github.com/hesreallyhim/awesome-claude-code">awesome-claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>完成官方 quickstart 后探索社区扩展。</td></tr>
<tr><td><a href="https://github.com/KimYx0207/AI-Coding-Guide-Zh">AI-Coding-Guide-Zh</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>适合想配合简体中文逐步导读的读者。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">MCP</th><td><a href="https://github.com/modelcontextprotocol/servers">servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>官方 reference implementations；用于读协议，不是生产保证。</td></tr>
<tr><td><a href="https://github.com/modelcontextprotocol/python-sdk">python-sdk</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>用 Python 写 client/server，先对照现行 spec revision。</td></tr>
<tr><td><a href="https://github.com/modelcontextprotocol/typescript-sdk">typescript-sdk</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>TypeScript 路线的官方 SDK。</td></tr>
<tr><td><a href="https://github.com/wong2/awesome-mcp-servers">awesome-mcp-servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>写 server 前先找现成选项；逐个审查 publisher 与权限。</td></tr>
<tr><td><a href="https://github.com/punkpeye/awesome-mcp-servers">awesome-mcp-servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>用不同分类交叉找 server；收录不是安全背书。</td></tr>
<tr><td><a href="https://github.com/github/github-mcp-server">github-mcp-server</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>阅读大型官方 MCP server 的工具与权限设计。</td></tr>
<tr><td><a href="https://github.com/21st-dev/magic-mcp">magic-mcp</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>看助手怎么通过 MCP 生成网页组件。使用前先查许可条款和最近的维护记录。</td></tr>
<tr><td><a href="https://github.com/yamadashy/repomix">repomix</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>学习仓库打包、敏感数据过滤与 MCP mode 的边界。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">Skills</th><td><a href="https://github.com/anthropics/skills">skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>官方模板、规范与文档处理 Skills；写自己的 Skill 前先读。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>跟踪 Claude Code 对 Skills 的现行支持。</td></tr>
<tr><td><a href="https://github.com/mattpocock/skills">skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>观察短小、任务导向的社区 Skill 写法。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>学习 TDD、debugging 与 plan 类 Skills 的组合。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看 Skills 与 Subagents 如何分工；不要照搬权限。</td></tr>
<tr><td><a href="https://github.com/travisvn/awesome-claude-skills">awesome-claude-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>社区 Skill 入口，安装前逐项审查。</td></tr>
<tr><td><a href="https://github.com/VoltAgent/claude-code-skills">claude-code-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>比较多家工具对 Agent Skills 的兼容范围。</td></tr>
<tr><td><a href="https://github.com/alirezarezvani/claude-skills">claude-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>寻找领域案例；当作案例库，不是官方标准。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Plugins／Marketplaces</th><td><a href="https://github.com/anthropics/claude-plugins-official">claude-plugins-official</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>官方 plugin 与 marketplace 结构的第一范本。</td></tr>
<tr><td><a href="https://github.com/anthropics/knowledge-work-plugins">knowledge-work-plugins</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看多领域 bundles 如何分工与打包。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers-marketplace">superpowers-marketplace</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>学习只负责策展、plugin 放在外部仓库的最小 marketplace。</td></tr>
<tr><td><a href="https://github.com/trailofbits/skills-curated">skills-curated</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>观察 marketplace 如何加入人工安全审查与信任说明。</td></tr>
<tr><td><a href="https://github.com/rohitg00/awesome-claude-code-toolkit">awesome-claude-code-toolkit</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>探索 agents、skills、hooks 与 templates 的社区入口。</td></tr>
<tr><td><a href="https://github.com/anthropics/life-sciences">life-sciences</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>读单领域 marketplace 的结构；内容偏生命科学。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-for-legal">claude-for-legal</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看大型 vertical suite 的 Skills、Agents、MCP 与责任边界。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Subagents</th><td><a href="https://github.com/anthropics/claude-cookbooks">claude-cookbooks</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>阅读官方 tool-use 与 orchestration notebooks。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看大量 agent 定义的命名与分工；先从少量文件开始。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>比较何时用 Skill、何时隔离成 worker。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-plugins-official">claude-plugins-official</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看 Plugin 如何打包 Agents。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Agent loop／SDK</th><td><a href="https://github.com/anthropics/claude-agent-sdk-python">claude-agent-sdk-python</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Python SDK client、message types 与 options；不是完整 runtime source。</td></tr>
<tr><td><a href="https://github.com/ZhangHanDong/harness-engineering-from-cc-to-ai-coding">harness-engineering-from-cc-to-ai-coding</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>中文 harness 解读；事实仍需与官方文档核对。</td></tr>
<tr><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>扩展到 eval、memory、observability 与 runtime 资源。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>从实际 Agent 定义观察 harness 的可读性与权限范围。</td></tr>
</tbody>
</table>
</div>

<small>资料查核：2026-12-16 UTC</small>

<a id="-进入-stage-6-前的自我检查"></a>

<a id="track-a-check"></a>

## ✅ 进入下一站前的自我检查

**Track A 先看这两项。**

- [ ] 做完前三题，能指出说明漏了哪一步，也能说明为什么要另外确认文件有没有写入。
- [ ] 能说出 `CLAUDE.md`、Skill 和 Hook 各做了什么。接外部服务或分享整套设置时，知道何时要用 MCP 或 Plugin。

两项都做到，就到 [A3](../tracks/cli/A3-cli-production.zh-Hans.md) 试着把检查用在自己的工作上。

**Track B 用旅游简介试试看。**

- [ ] 要分头查资料或分开修改文件时，能选对 Subagent 或 Worktree。
- [ ] 我能指出景点开放时间的来源。两份介绍说法不同时，助手应该先停下来，请人确认。
- [ ] 能分清编程助手、转送请求的服务和在本机跑模型的工具。
- [ ] 能说出什么时候用终端就够了，什么时候才需要 SDK。

景点介绍有几百份，每次都要从头翻吗？到 [Stage 6 — Memory & RAG](06-memory-rag.zh-Hans.md) 学怎么找出相关段落，并决定哪些信息值得留下来。
