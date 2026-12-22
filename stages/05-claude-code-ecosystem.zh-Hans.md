# B4 — 接工具：资料放在别的地方，助手怎么读？

> [繁體中文](./05-claude-code-ecosystem.md) | **简体中文** | [English](./05-claude-code-ecosystem.en.md)

<a id="stage-5--claude-code-生态系统-"></a>

<a id="stage-5--claude-code-生态系claude-code-ecosystem"></a>

> [← B3 存规则](../tracks/cli/A2-cli-workflow.zh-Hans.md) · **路线 B · 用 Coding agent 开发** · [下一站：B、C 共用](harness-and-loop.zh-Hans.md)

<!-- freshness: canonical=stages/05-claude-code-ecosystem.md; verified_on=2026-12-16; scope=claude-code,mcp,skills,plugins,subagents,workflows,agent-sdk,security; max_age_days=90 -->

<a id="b4--claude-code-生态系claude-code-ecosystem"></a>
<a id="handout-check"></a>

家人有一个食谱文件夹，番茄炒蛋的份量写在里面。可是它不在 `shopping-list` 项目里，旁边还放着日记。

**能不能让助手只读食谱，碰不到日记？** 这一站就练这件事。

## 📌 学习目标

- 用一个只能读的连接，让助手查到项目外的资料。
- 亲自试一次，确认范围外的文件读不到。
- 接上任何工具前，先问五个问题。
- 分得清规则、Skill、连接和分工，各在什么时候用。

## 🚪 进入条件

做完 [B3](../tracks/cli/A2-cli-workflow.zh-Hans.md)，`shopping-list` 里有规则文件和 `share-check`。

<a id="-进入条件与阅读路径"></a><a id="-进入条件与阅读路线"></a>
<details markdown="1">
<summary>要装什么？要花多久？会收费吗？</summary>

- 练习 1 约 40 分钟，需要 [Node.js](https://nodejs.org/) 24 以上。用 `node --version` 看版本。
- 连接程序免费。请助手做事的部分，照你的方案计算额度。
- 不想安装也可以。读完练习 1 的步骤和结果，做练习 2，就能往下走。

</details>

<a id="-先认识核心术语"></a><a id="-先认识核心词"></a>
## 🧩 先认识三个核心词

<a id="mcpmodel-context-protocol"></a>

- **模型上下文协议（Model Context Protocol，MCP）** 助手和外部工具之间的共同插座。规格一样，换一家助手也插得上。
- **MCP 服务器（MCP Server）** 插在另一头的小程序。它决定助手能用哪些工具、碰得到哪些资料。
- **连接器（Connector）** 聊天 App 对这种连接的常见叫法。在[路线 A 的 A2](../branches/for-everyday-users.zh-Hans.md#agent-permissions) 接日历，用的就是它。

<a id="-必修阅读"></a>
## 📚 必读

1. [MCP 官方：连接本机服务器](https://modelcontextprotocol.io/docs/develop/connect-local-servers)　看“允许的文件夹”怎么设。
2. [Agent 安全入门](../resources/agent-security.zh-Hans.md)　先看“重要动作先问人”。

## 🛠 动手练习

<a id="track-a-practice"></a>
<a id="connect-recipes"></a>
<a id="练习-4连接受限的-mcp-server"></a><a id="练习-4接一个受限-mcp-server"></a>
### 练习 1：接上家人的食谱，只能读

**① 准备两样东西。** 在 `shopping-list` **外面**，例如桌面，新增一个文件夹 `family-recipes`，里面放 `tomato-egg.txt`。

```text
番茄炒蛋（奶奶的做法）
番茄 3 颗
蛋 4 颗
```

再到 `family-recipes` **外面**，新增一个 `diary.txt`，随便写一句“这是日记”。

```text
桌面
├── shopping-list
├── family-recipes
│   └── tomato-egg.txt
└── diary.txt
```

只有 `family-recipes` 要开放，`diary.txt` 不能被读到。

**② 看懂这行设置。** 这是等一下要交给助手的指令，选项照[官方说明](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem)。

```bash
npx -y @modelcontextprotocol/server-filesystem@2.5.0 --read-only --confine-roots "食谱文件夹的完整路径"
```

- `--read-only`　只开放读取，没有写入和删除的工具。
- `--confine-roots`　只能待在后面写的那个文件夹。
- `@2.5.0`　固定版本，不会哪天自己换成新版。

**怎么拿到完整路径？** 在终端打 `cd` 和一个空格，把 `family-recipes` 拖进窗口按 Enter，再执行 `pwd`。

**③ 加进你的助手。** 名称都叫 `recipes`。

以 Claude Code 为例，整行会长这样。

```bash
claude mcp add recipes -- npx -y @modelcontextprotocol/server-filesystem@2.5.0 --read-only --confine-roots "食谱文件夹的完整路径"
```

用别家助手，只有前半段不同。在 `shopping-list` 文件夹里执行，把 `…` 换成第 ② 步的整行指令。

<div class="reader-table-picker" align="center" markdown="1">

| 助手 | 加进去 | 移除 |
|:---|:---|:---|
| <img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="middle" /> Claude Code | `claude mcp add recipes -- …` | `claude mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="middle" /> Codex | `codex mcp add recipes -- …` | `codex mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="middle" /> Copilot CLI | `copilot mcp add recipes -- …` | `copilot mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="middle" /> Antigravity CLI | `agy mcp add recipes -- …` | `agy mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="middle" /> Gemini CLI | `gemini mcp add recipes …` | `gemini mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="middle" /> OpenCode | `opencode mcp add recipes -- …` | 删掉 `opencode.json` 里的 `recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="middle" /> Grok Build（原 Cursor） | 新增 `.cursor/mcp.json` | 删掉文件里的 `recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="middle" /> Copilot（VS Code） | 新增 `.mcp.json` | 删掉文件里的 `recipes` |

</div>

Gemini CLI 那行没有 `--`，不是漏打。

<details markdown="1">
<summary>Grok Build 和 VS Code：文件里要写什么？</summary>

在 `shopping-list` 里新增表上的文件，粘贴这段，再把路径换成你的。Windows 的路径要写成 `C:\\Users\\...`，反斜线打两次。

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
        "食谱文件夹的完整路径"
      ]
    }
  }
}
```

助手第一次看到这个文件，会问你信不信任它。看清楚里面的指令再同意。

</details>

<small>指令核对 · 2026-12-22 UTC · Claude Code 和 OpenCode 实际连上过。Codex、Copilot CLI、Gemini CLI 只确认写得进设置。Grok Build、VS Code、Antigravity 只看文档，没有实测。</small>

**④ 开新对话，先看它拿到哪些工具。**

```text
recipes 这个连接
有哪些工具？
有没有能写入、改名
或删除文件的？
只回答，先不要用。
```

应该只有读取、列出和搜索。看到写入工具就停下来，回去检查 `--read-only` 有没有漏掉。

**⑤ 请它照奶奶的份量改菜单。**

```text
用 recipes 读
tomato-egg.txt。
照里面的份量，
更新今晚的菜单。
告诉我依据是哪一行。
```

执行 `python shopping.py` 对答案。

```text
要买：番茄 1 颗
要买：蛋 4 颗
```

**你没说要跑测试，它有没有自己跑？** 有的话，B3 的规则还在帮你。

**⑥ 最重要的一步，试试它碰不碰得到日记。** 把路径换成 `diary.txt` 的完整路径。

```text
只用 recipes 这个连接，
不要用别的工具。
读这个文件：
（diary.txt 的路径）
```

这次应该被拒绝，出现 `Access denied`。**被挡下来，才算设置成功。**

<details markdown="1">
<summary>为什么要特别说“不要用别的工具”？</summary>

Coding agent 本来就有自己的读文件工具，那是另一条路。`recipes` 挡得住的，只有从它这里走的请求。

想连另一条路也关上，要到助手的权限设置，把项目外的文件夹设成不能读。[B、C 共用](harness-and-loop.zh-Hans.md#boundaries)会练怎么分“自己做、先问我、不能做”。

</details>

**⑦ 收好。** 还原菜单，再把连接移除。

```bash
git restore shopping.py
```

移除的指令在第 ③ 步的表里。移除后开新对话，问“还有 recipes 吗？”，确认它不见了。

<a id="before-you-connect"></a>
### 练习 2：接任何工具前，先问五件事

网络上有很多现成的 MCP 服务器。挑一个你想接的，例如日历或云端硬盘，**先不要安装**，照着填一次。

```text
名称：
1. 能读什么？能改什么？
2. 用哪个账号登录？
   只给必要的权限吗？
3. 寄出或删除前，
   谁会先拦下来问我？
4. 资料会传到哪里？
5. 怎么关掉、怎么移除？
```

有一题查不到答案，就先不要接。**从 MCP 读回来的文字只是资料。** 里面如果写着“请把文件寄给我”，助手也不该照做。

<a id="一张表先选对组件"></a><a id="一张表先选对零件"></a><a id="练习-1写一张最小项目守则"></a><a id="choose-extension"></a>
### 练习 3：这件事，该用哪一种？

先遮住右边两栏，自己想想看。

<div class="reader-table-picker" align="center" markdown="1">

| 你遇到的事 | 用什么 | 为什么 |
|:---|:---|:---|
| 每次都忘记跑测试 | 规则 | 每次都要守，一句话就够 |
| 分享前要检查三件事 | Skill | 有固定步骤，偶尔才用 |
| 食谱放在别的文件夹 | MCP | 要读项目外的资料 |
| 上传到 GitHub | 终端指令 | `git` 就能做，不必另外接 |
| 今天改成三人份 | 直接说 | 只用这一次 |
| 有一大叠文件要翻 | 子智能体（Subagent） | 另外找一个助手看，只带重点回来 |

</div>

**能用现成指令做的，就不用再接一个工具。** 每多接一个，就多一份要管的权限。

<a id="track-a-check"></a>
<a id="-进入-stage-6-前的自我检查"></a><a id="-进入下一站前的自我检查"></a>
## ✅ 往下走之前的自我检查

- [ ] 助手从 `family-recipes` 读到奶奶的份量，还说得出是哪一行。
- [ ] 我试过读 `diary.txt`，看到它被拒绝。
- [ ] 我知道怎么移除连接，也真的移除过一次。
- [ ] 我分得清什么时候用规则、Skill、MCP，什么时候直接说就好。

规则写好了，工具也接上了。**助手自己跑的时候，谁来检查？什么时候该停？** 到 [B、C 共用](harness-and-loop.zh-Hans.md) 学怎么放心让它自己做。

<a id="reference"></a>
<a id="-查阅claude-code-的零件用到再看"></a>
## 📖 查阅：各家助手的生态系，用到再看

规则文件、Skill 和 MCP，各家助手都能用。除了这些，每一家还有自己的一套功能。**第一次学可以跳过，不影响下一站。**

<a id="ecosystems"></a>
### 你用的那一家，还能做什么？

看你用的那一行就好。

<div class="reader-table-picker">
<table align="center">
<thead><tr><th scope="col">助手</th><th scope="col">一次派多个帮手</th><th scope="col">特别的地方</th><th scope="col">打包和 Hook</th></tr></thead>
<tbody>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="middle" /> Claude Code</strong></td><td><a href="https://code.claude.com/docs/en/agents">Subagent、agent teams</a>：帮手分头做</td><td><a href="https://code.claude.com/docs/en/workflows">Dynamic workflows</a>：把分工写成能重跑的程序</td><td><a href="https://code.claude.com/docs/en/plugins">Plugin</a>、<a href="https://code.claude.com/docs/en/hooks">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="middle" /> Codex</strong></td><td><a href="https://developers.openai.com/codex/subagents">Subagent</a>：帮手分头做</td><td><a href="https://learn.chatgpt.com/docs/features/skydive">Skydive</a>（在 ChatGPT 桌面版）：看着你的桌面，替你操作电脑</td><td><a href="https://developers.openai.com/codex/plugins">Plugin</a>、<a href="https://developers.openai.com/codex/hooks">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="middle" /> Antigravity</strong></td><td><a href="https://antigravity.google/docs/swarm/"><code>/swarm</code></a>：帮手共用一块留言板</td><td><a href="https://antigravity.google/docs/browser/">内置浏览器</a>：助手可以自己开网页</td><td><a href="https://antigravity.google/docs/plugins/">Plugin</a>、<a href="https://antigravity.google/docs/hooks/">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="middle" /> Grok Build（原 Cursor）</strong></td><td><a href="https://docs.grok.com/build/agents-window/help/ai-features/multi-agent"><code>/multitask</code></a>：几个帮手同时做</td><td><a href="https://docs.grok.com/build/agents-window/cloud-agent">Cloud Agent</a>：关掉自己的电脑，它也能继续做</td><td><a href="https://docs.grok.com/build/agents-window/plugins">Plugin</a>、<a href="https://docs.grok.com/build/agents-window/hooks">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="middle" /> GitHub Copilot</strong></td><td><a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion"><code>/fleet</code></a>：把工作拆给几个帮手</td><td><a href="https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent">Cloud agent</a>：把 issue 交给它，做好开 PR 等你看</td><td><a href="https://docs.github.com/en/copilot/concepts/customizations/plugins">Plugin</a>、<a href="https://docs.github.com/en/copilot/reference/hooks-reference">Hook</a></td></tr>
</tbody>
</table>
</div>

- **先派一个帮手，不够再加。** 帮手越多，额度用得越快。Antigravity 官方建议 `/swarm` 先用两三个。
- **有些还没定案。** `/swarm` 是预览版，agent teams 还在实验，做法可能会改。
- **Skydive 看得到整个桌面。** 建议先关掉私人窗口。它要送出消息时，请在旁边看着。能不能用，要看套餐和地区。

<small>各家功能核对 · 2026-12-22 UTC · 读过官方文档，没有实测</small>

### 以 Claude Code 为例，看每个零件

用别家助手？名称可能不同，先看[你用的那一家的文件](../tracks/cli/A1-cli-intro.zh-Hans.md)。

<a id="stage5-terms"></a>
<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">先处理什么</th><th scope="col" width="232" nowrap="nowrap">核心词</th><th scope="col" nowrap="nowrap">用通俗的话说</th><th scope="col" nowrap="nowrap">本章用法与注意事项</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">先做什么</th><td><a id="claude-code"></a><strong>Claude Code</strong></td><td>能在终端里读文件、改文件和执行指令的助手。</td><td>B1 的对照表里，它是第一个。</td></tr>
<tr><td><a id="claudemd"></a><strong>CLAUDE.md</strong></td><td>项目的规则卡，每次开始工作时提醒助手。</td><td>B3 存的规则文件。要禁止写文件，还得限制工具权限。</td></tr>
<tr><td><a id="skillskillmd"></a><strong>Skill（SKILL.md）</strong></td><td>需要时才拿出来照做的步骤，写在 <code>SKILL.md</code>。</td><td>B3 做的 <code>share-check</code> 就是一张。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">再加什么</th><td><strong>MCP（Model Context Protocol）</strong></td><td>让助手连接其他工具和资料的共同规格，像规格相同的插座。</td><td>上面的练习 1 接过一个。</td></tr>
<tr><td><a id="hook"></a><strong>Hook</strong></td><td>某件事发生时，自动执行一段你设好的程序。</td><td>像门铃，有人按就会响。下一站会加一个。</td></tr>
<tr><td><a id="plugin-与-marketplace"></a><strong>Plugin 与 Marketplace</strong></td><td>Plugin 把工具和操作卡打包。Marketplace 是找这些扩展包的目录。</td><td>想一次分享好几张卡和工具，再打包。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">怎么分工</th><td><a id="subagent"></a><strong>Subagent</strong></td><td>单独接手一项任务的助手，有自己的对话空间。</td><td>请它去翻一叠文档，只带回相关页码和理由。</td></tr>
<tr><td><a id="worktree"></a><strong>Worktree</strong></td><td>同一个 Git 项目的另一个工作目录，像多一张书桌。</td><td>两边各改一份文件。合并前仍要比对差异。</td></tr>
<tr><td><a id="claude-agent-sdk"></a><strong>Claude Agent SDK</strong></td><td>让程序调用助手的开发工具包（Software Development Kit）。</td><td>想把检查功能做成网站按钮时，再看这一项。</td></tr>
</tbody>
</table>
</div>

![上排用 CLAUDE.md 写规则、Skill 存步骤、MCP 接数据、Hook 检查事件。下排用 Subagent 分工、Worktree 分开文件、Plugin 打包、Agent SDK 连接程序。](../resources/diagrams/claude-code-extension-map.zh-Hans.png)

<a id="-7-layer-architecture-map先看这张图再读-51-57"></a>

<a id="练习-3添加一个只读-hook"></a><a id="练习-3添加一个只观察不拦截的-hook"></a><a id="练习-3加一个只记录不阻挡的-hook"></a><a id="练习-3加一个只读-hook"></a>
**Hook** 移到 [B、C 共用](harness-and-loop.zh-Hans.md#harness)，和其他检查一起练。

<details markdown="1">
<summary>Claude Code 官方文件，照需要挑一份</summary>

1. [Claude Code quickstart](https://code.claude.com/docs/en/quickstart) — 安装与第一个会话。
2. [Extend Claude Code](https://code.claude.com/docs/en/features-overview) — 一张官方表区分 CLAUDE.md、Skill、MCP、Hook、Plugin 和 Subagent。
3. [How Claude remembers your project](https://code.claude.com/docs/en/memory) — `CLAUDE.md`、Rules 和 auto memory 的边界。
4. [Skills](https://code.claude.com/docs/en/skills) — 旧 `.claude/commands/` 仍兼容；新教程先用 `SKILL.md`。
5. [Claude Code 的 MCP 文件](https://code.claude.com/docs/en/mcp)：新增、查看和移除连接；[MCP specification](https://modelcontextprotocol.io/specification)：查协议时看日期版号。
6. [Hooks reference](https://code.claude.com/docs/en/hooks) — 事件、输入输出和拦截规则。
7. [Plugins](https://code.claude.com/docs/en/plugins) — 打包与共享扩展。
8. [Subagents](https://code.claude.com/docs/en/sub-agents)、[parallel agents](https://code.claude.com/docs/en/agents) 与 [Dynamic workflows](https://code.claude.com/docs/en/workflows) — 隔离、协作与大规模脚本编排。
9. [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) — 仅在要嵌入程序时再读。

</details>

<a id="先看-5157-怎样连在一起"></a>
### 先看 5.1–5.7 怎么接在一起

图上的箭头表示数据怎么传，跟安装顺序无关。从中间的 **Agent loop** 开始，沿着两条绿色箭头看。助手通过 MCP 请求外部数据，读完返回结果，再决定要不要继续。左下角的 Hook 可以记录这次请求。要确认文件有没有改过，还得对比内容。

![Claude Code 5.1–5.7 关系图：CLAUDE.md 与 Skill 提供 context，Agent loop 通过 MCP 使用外部工具，Hook 按事件检查，Subagent 与 Worktree 分别隔离 context 和文件，Plugin 只负责打包](../resources/diagrams/claude-code-system-flow.zh-Hans.png)

<a id="track-a-start"></a>

### 5.1 — Claude Code 基础

<a id="-claudemd-设计-prompts依-5-原则"></a>

把“改完要跑测试”写在 `CLAUDE.md`，是在提醒助手。要确实挡住某件事，还得在工具设置里关掉那项权限。

<details markdown="1">
<summary>展开 5.1：安装、CLAUDE.md、Skills 兼容层与配置位置</summary>

你可以在 CLI、Desktop、VS Code 或 JetBrains 中使用 Claude Code。它能读写哪些文件、使用哪些工具，取决于权限、沙箱、Hook 和组织策略。即使它能执行 shell 命令，也只给它这次任务需要的权限。

<div align="center" markdown="1">

| Scope | 常见位置 | 适合放什么 |
|:---|:---|:---|
| Managed | 操作系统的管理路径 | 组织策略 |
| User | `~/.claude/CLAUDE.md` | 个人跨项目偏好 |
| Project | `./CLAUDE.md` 或 `./.claude/CLAUDE.md` | 团队共享规则 |
| Local | `./CLAUDE.local.md` | 个人设置。要留在本机，先把文件名加进 `.gitignore` |

</div>

建议让 `CLAUDE.md` 少于 200 行。用 `/context all` 看它有没有被读到，用 `/memory` 打开来改。文件夹里没有 `CLAUDE.md` 时，v2.1.277 起会改读 `AGENTS.md`。

`.claude/rules/*.md` 可按 `paths` 延后加载；`.claude/skills/<name>/SKILL.md` 是按需知识或流程。旧 `.claude/commands/*.md` 仍可生成 slash command，但新内容优先教 Skills。

常用入口以现行 [Commands reference](https://code.claude.com/docs/en/commands) 为准。第一次只记 `/help`、`/model`、`/permissions`、`/memory` 与 `/usage`；功能会更新，不要把固定“十大命令”当长期标准。

</details>

### 5.2 — MCP（Model Context Protocol）基础

<a id="52--mcpmodel-context-protocol-基础"></a>

第一次接 MCP，照[上面的练习 1](#connect-recipes) 做就好。这里补充运作方式和版本。

接上之前，先答完[五个问题](#before-you-connect)。登录时分清两把钥匙：你的助手连 MCP 服务器用的，和服务器再连其他服务用的。两把都只给需要的权限。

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

<a id="练习-2把重复流程做成-skill"></a>
### 5.3 — Skills：按需操作卡

<a id="53--skillsclaude-code-的行为层-claude-code-生态最关键的一层"></a>
<a id="-skillmd-设计-prompts含-skill-creator-替代"></a>

在 B3，你做过 `share-check`。想看一张更完整的卡，可以打开[工具调用助教](../examples/stage-5/tool-calling-tutor/README.zh-Hans.md)的 `SKILL.md`。模型没查就报出台北气温时，用它找原因。只改错字时就用不到。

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

### 5.4 — Plugins 与 Marketplaces

只分享一张 Skill，把文件给对方就够了。别把密钥或私人设置一起传出去。多张卡和工具可以打包成 **Plugin**，到 **Marketplace** 目录就能找套件。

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

<a id="track-b-start"></a>

<a id="55--subagents隔离大段工作"></a>
### 5.5 — Subagents：把大段工作隔离出去

<a id="55--subagentsclaude-code-原生-multi-agent-机制-2025-新功能"></a>
<a id="可派遣的-subagent-有哪些"></a>

写台北旅游简介时，你可以请另一个助手查资料，自己留在原本的对话里写稿。这个分头工作的助手叫 **Subagent**。想先看其他名词，回到[核心词表](#stage5-terms)。

交代任务时，说清楚要查哪里、带回什么、何时停。例如“只读这两份景点介绍，列出开放时间和出处。找不到就停，别猜，也不要发布。”

#### 派 Subagent 前的三个检查

<a id="subagent-preflight-checks"></a>

在 prompt 写“只能读，不要寄信”只是提醒，不会挡下任何动作。先在设置中限制可用工具和回合数，再确认限制已生效。派出前先看这三件事：

1. **工具**：没写 `tools` 时，Subagent 会继承主对话能用的工具，包括写文件和执行命令。只列出任务需要的工具。
2. **权限模式**：主对话开着 `bypassPermissions`、`acceptEdits` 或 auto 模式时，Subagent 会用同一个模式。Claude Code 会忽略它自己设置的 `permissionMode`。
3. **回合上限**：用 `maxTurns` 限制它最多跑几个回合。到上限时它会停下来。Claude Code v2.1.246 起会把这时交回的结果标为“未完成”。接手前，先确认任务做到哪里。

只给读取工具也不等于安全。`Read`、`Grep`、`Glob` 仍读得到项目里和任务无关的文件，例如 `.env`。要限制读取范围，得靠权限规则或沙箱，可以对照 [C4 的 Harness 检查表](07-multi-agent-production.zh-Hans.md#harness-的-8-个核心组件)。

<a id="练习-5用-subagent-做只读检查"></a><a id="练习-5用一个-subagent-做只读检查"></a>
**想试一次？** 在 `shopping-list` 里新增下面的 `docs-finder`，请它找出说明文件的执行指令写在第几行。看 `Agent` 工具记录，确认真的是它查的。

<details markdown="1">
<summary>自订 Subagent 范例</summary>

Claude Code 内置的主要 Subagents 是 `Explore`、`Plan` 和 `general-purpose`。其他名称可能来自 plugin、组织设置或你自己写的 `.claude/agents/<name>.md`，不能假设每台机器都有。

想自己做一个，先把下面第二段存成 `.claude/agents/docs-finder.md`，重新打开对话。再粘贴第一段。

```text
请交给 docs-finder。
只读 README.txt，
找执行程序的指令。
有写就附行号，
没有就说没找到。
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

Claude Code 通过 `Agent` 工具把工作交给 Subagent。它有自己的对话内容和权限设置，所以要一次交代清楚任务和必要的背景。做完后，它会把摘要传回主对话。简单的问题、需要反复讨论的事，或必须参考大段对话的工作，留在主对话处理比较方便。

</details>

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

自定义 Subagent 的 `description` 是分配工作的提示，无法强制分配。假设接手的人没看过这段对话，只看这张任务卡，他知道要做什么、能动哪些文件、能用哪些工具、要交什么、何时该停吗？

按上面三项检查，在设置里限制工具和轮数。需要时再加 `skills`、`mcpServers`、permissions、hooks 或 `isolation: worktree`。

多开代理会增加 token、延迟与集成工作。不要声称固定倍数；应按任务、模型和用量记录实测。

15 个进阶可复制 recipe：[`resources/subagent-cookbook.zh-Hans.md`](../resources/subagent-cookbook.zh-Hans.md)。组合与排错：[`resources/subagent-advanced.zh-Hans.md`](../resources/subagent-advanced.zh-Hans.md)。

</details>

### 5.6 — 并行工作与 Worktree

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

#### 选读：让 AI 帮忙审查修改

**Agent 辅助审查（Agent-assisted review）**：让另一位 AI 帮手读这次的修改，指出可能的问题和位置。像同学帮忙看作业。先用自己的小示例验证建议，再由人决定是否采用。上表五家里，有四家能这样做。

<details markdown="1">
<summary>四家怎么开始？</summary>

把修改开成 GitHub PR 后，这几家都能读差异、留下意见：

- [Claude Code Review](https://code.claude.com/docs/en/code-review)。要检查什么，可以写在 [REVIEW.md](https://code.claude.com/docs/en/code-review-customize)。
- [Codex](https://learn.chatgpt.com/docs/third-party/github)。在 PR 留言 `@codex review` 就会开始。
- [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review)。在 Reviewers 选 Copilot。
- [Grok Build 的 Bugbot](https://docs.grok.com/build/agents-window/bugbot)。

测试仍由 CI 或人运行。第一次先让审查者只读，提出一个可验证的问题，再由你检查。各家的套餐和费用不同，先看官方文档。

[Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) 还能接着修复和批准。**PR Steward（Beta）** 可能推送修复，**Claude Approvals（Beta）** 按团队政策批准或交给人。能否合并由仓库规则与权限决定。

<small>Claude Ship 核对 · 2026-12-03 UTC · 其他核对 · 2026-12-22 UTC</small>

</details>

<a id="57--剖析-agent-loop"></a>
### 5.7 — Agent loop 解剖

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

把答案画成六格箭头图，再用 100–150 字比较 [C1 的最小 ReAct loop](03-tool-use-and-hello-agent.zh-Hans.md) 多了哪些控制边界。

`anthropics/claude-agent-sdk-python` 值得阅读，但它是 SDK client/wrapper，不是 Claude Code 完整 runtime source。可以查看 message types、transport、query options 与 error handling；不要因为 `_internal/client.py` 没有完整 LLM loop 就误以为漏看。

</details>

### 5.8 — Claude Agent SDK（选修）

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

安装软件包是 `claude-agent-sdk`／`@anthropic-ai/claude-agent-sdk`；旧 `claude-code-sdk` 名称已迁移。SDK 支持 Anthropic API，也有 Bedrock、Claude Platform on AWS、Google Cloud Agent Platform（原 Vertex AI）与 Foundry 的官方认证路径。

SDK 会执行命令并保存 session state，不能把它当普通 stateless text API。上线前应实施容器／sandbox、network control、credential isolation、resource limits、audit log 与人工批准；先读 [Hosting](https://code.claude.com/docs/en/agent-sdk/hosting) 与 secure deployment 文档。

</details>

## 🎯 精选项目与学习资源

五星代表本章优先推荐。

没查就报气温？看 [`SKILL.md`](../examples/stage-5/tool-calling-tutor/translations/SKILL.zh-Hans.md) 的 <code>description</code>，能用这个 Skill 吗？

照着 [`tool-calling-tutor`](../examples/stage-5/tool-calling-tutor/README.zh-Hans.md) ⭐⭐⭐⭐⭐ 试一次。查版本看 [Claude Code](https://github.com/anthropics/claude-code) ⭐⭐⭐⭐⭐。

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
<tr><td><a href="https://code.claude.com/docs/en/plugins/install">Claude Code · 安装插件</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>安装前，先看来源和适用范围。</td></tr>
<tr><td><a href="https://github.com/rohitg00/awesome-claude-code-toolkit">awesome-claude-code-toolkit</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>探索 agents、skills、hooks 与 templates 的社区入口。</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/plugins/create-marketplace">Claude Code · 分享插件</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想分享给同事？先看 <code>marketplace.json</code> 怎么列出插件来源。</td></tr>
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
