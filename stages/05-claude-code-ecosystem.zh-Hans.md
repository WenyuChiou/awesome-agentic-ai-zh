# B3 — 每个月上百笔消费，怎么导入记账本？

> [繁體中文](./05-claude-code-ecosystem.md) | **简体中文** | [English](./05-claude-code-ecosystem.en.md)

<a id="b4--接工具资料放在别的地方助手怎么读"></a>
<a id="stage-5--claude-code-生态系统-"></a>

<a id="stage-5--claude-code-生态系claude-code-ecosystem"></a>

> [← B2 存规则，做 Skill](../tracks/cli/A2-cli-workflow.zh-Hans.md) · **路线 B · 用 Coding Agent** · [B4 做月报 →](../tracks/cli/code-and-test.zh-Hans.md)

<!-- freshness: canonical=stages/05-claude-code-ecosystem.md; verified_on=2026-12-16; scope=claude-code,mcp,skills,plugins,subagents,workflows,agent-sdk,security; max_age_days=90 -->

<a id="b4--claude-code-生态系claude-code-ecosystem"></a>
<a id="handout-check"></a>

两张账单上都有日期、店名和金额，可是列顺序不一样。如果把同一份文件选了两次，怎么避免多算一笔？

## 📌 学习目标

- 看懂导入预览，分辨重复交易和两笔同额消费。
- 判断什么时候选文件就够，什么时候值得接工具。
- 选做连接时，确认能读取指定文件，也能拒绝范围外的要求。

<a id="-进入条件与阅读路径"></a>
<a id="-进入条件与阅读路线"></a>
## 🚪 进入条件

沿用 [B2](../tracks/cli/A2-cli-workflow.zh-Hans.md) 的记账本和 `check-ledger` Skill。少了买书和退款？可以复制 `B2/index.html`。五笔共 560 元，另备 `bills` 模拟账单。

[下载记账练习包](../examples/ledger/ledger.zh-Hans.zip) · [从哪一版开始？](../examples/ledger/README.zh-Hans.md)

<a id="ledger-b3"></a>

## 先看明细，确认再导入

**逗号分隔值（Comma-Separated Values，CSV）** 是把表格存成文本的一种格式。用文本编辑器打开 `A.csv` 和 `B.csv`。交易编号 `id` 在第一份的开头，第二份却在最后。

可以对照 [Actual Budget](https://github.com/actualbudget/actual)（MIT）的[列设置](https://actualbudget.org/docs/transactions/importing/)。只有练习数据保证每笔交易都有唯一编号。

<small>Actual Budget 许可核对 · 2026-12-30 UTC</small>

把两个模拟档的内容贴给助手，再说说你需要什么。

```text
只改 index.html。
先预览，确认后再导入。
请依栏名读两种 CSV。
编号相同才算重复。
少了日期请提醒我，
先不要导入。
早餐归餐饮，陌生的店
列待分类，也算进总额。
```

先导入 A，再预览 B。确认前只有 560 + 60 = **620**。按下确认后再导入一次 A，两个月合计仍是 **740 元**。其中二月花了 **180 元**，有一笔 120 元还不知道该归哪一类。

![第二张账单先显示 120 元的待分类交易，确认后才入账](../examples/ledger/screens/B3.zh-Hans.png)

**[接着做 B4 月报](../tracks/cli/code-and-test.zh-Hans.md#ledger-b4)**。想让助手直接读文件夹，才需要下面的食谱练习。

<details markdown="1">
<summary>要装什么？要花多久？会收费吗？</summary>

- 选做食谱连接时才需要 [B1 的练习文件夹](../tracks/cli/A1-cli-intro.zh-Hans.md) 和 [Node.js](https://nodejs.org/) 24 以上。用 `node --version` 看版本。
- 设置和检查连接约 40 分钟。连接程序免费，每次请助手做事都算在你的套餐额度里。

</details>

<a id="-先认识核心术语"></a><a id="-先认识核心词"></a>
## 🧩 先认识三个核心词

想替软件加功能，常会看到 **扩展功能（Extension）** 这个名称。各家叫法不同。下面这几个词讲的是不同用途，没有规定要照顺序安装。

<a id="mcpmodel-context-protocol"></a>

- **模型上下文协议（Model Context Protocol，MCP）** 是助手和工具沟通的通用标准。比方说，助手照这个标准请工具打开食谱，工具把内容传回来。
- **MCP 服务器（MCP Server）** 是提供工具的程序。这里它在你的电脑上运行，只允许这条连接读取食谱文件夹。
- **连接器（Connector）** 是助手里现成的连接选项。食谱放在网盘，就先看看有没有对应的连接器，能不能只开放那个文件夹。[路线 A 的 A2](../branches/for-everyday-users.zh-Hans.md#agent-permissions) 用日历演示怎么看权限。

**还要装插件吗？** 这次用不到。以 Claude Code 为例，想把买菜的 Skill 和读食谱的工具一起分享，可以把它们打包成**插件（Plugin）**。看[助手组成图](../resources/diagrams/coding-agent-parts.zh-Hans.png)和[官方功能对照表](https://code.claude.com/docs/en/features-overview)就能找到各自的用途。

<a id="-必修阅读"></a>
## 📚 必读

选做连接练习时，可以先读 Hugging Face 的免费 [MCP 入门](https://huggingface.co/learn/context-course/en/unit2/introduction)。

1. [MCP 官方：连接本机服务器](https://modelcontextprotocol.io/docs/develop/connect-local-servers)　看“允许的文件夹”怎么设。
2. [Agent 安全入门](../resources/agent-security.zh-Hans.md)　先看“重要动作先问人”。

想看示范？[Microsoft 的工具使用视频](https://www.youtube.com/watch?v=vieRiPRx-gI)讲什么时候要调用工具。[Hugging Face 的实操课](https://huggingface.co/learn/context-course/en/unit2/mcp-clients)带你从助手这一端接上工具。

<a id="ledger-options"></a>
## 选做｜让助手只读指定文件夹

下面用食谱和一份假的日记练习。确认工具只读得到食谱，再换成只放 A、B 的练习文件夹，重做同样的检查。只给助手读取权限，账单要不要导入，仍由你决定。

## 🛠 动手练习

<a id="track-a-practice"></a>
<a id="connect-recipes"></a>
<a id="练习-4连接受限的-mcp-server"></a><a id="练习-4接一个受限-mcp-server"></a>
<a id="练习-1接上家人的食谱只能读"></a>
### 练习 1：先贴食谱，再试试只读连接

**今晚只用一次。** 把奶奶写的这三行粘贴到对话里，再贴上下面的问题。

```text
番茄炒蛋（奶奶的做法）
番茄 3 颗
蛋 4 颗
```

```text
今晚需要几颗番茄、
几颗蛋？请附原文。
以后食谱常改的话，
直接粘贴和接工具，
各有什么好处？
怎么确认工具能读
食谱，却读不到
旁边的练习日记？
先回答，不要操作。
```

**对答案。** 原文第 2、3 行写着“番茄 3 颗、蛋 4 颗”。助手看到的是你发的这一版。奶奶又改了，就得再贴一次。先不接工具的话，跳到[练习 2](#before-you-connect)。

**想让助手自己读文件？** 先用[练习 2 的五个问题](#before-you-connect)检查权限，再回来做下面七步。

**① 准备练习文件。** 在 `shopping-list` 外面建一个 `family-recipes` 文件夹。在里面新建 `tomato-egg.txt`，粘贴奶奶的三行食谱。在两个文件夹外面另建 `diary.txt`，只写“这是练习日记”。请用新文件，别拿真的日记来试。

```text
桌面
├── shopping-list
├── family-recipes
│   └── tomato-egg.txt
└── diary.txt
```

只开放 `family-recipes`，里面的文件都要能分享。别选整个桌面。

这里要设两个限制。`--read-only` 只允许读取，`--confine-roots` 限制可以读取的文件夹。桌面版和终端选一种设置即可。

<details markdown="1">
<summary>选做｜用终端机设置唯读和文件夹范围（步骤 ②、③）</summary>

**② 看懂这行设置。** 这是等一下要交给助手的指令，选项照[官方说明](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem)。

```bash
npx -y @modelcontextprotocol/server-filesystem@2.5.0 --read-only --confine-roots "食谱文件夹的完整路径"
```

- `npx`　装了 [Node.js](https://nodejs.org/) 才有，要 24 以上。用 `node --version` 看版本。
- `--read-only`　只开放读取，没有写入和删除的工具。
- `--confine-roots`　只能待在后面写的那个文件夹。
- `@2.5.0`　固定版本，不会哪天自己换成新版。

**怎么拿到完整路径？** 在终端打 `cd` 和一个空格，把 `family-recipes` 拖进窗口按 Enter，再执行 `pwd`。记下结果，再用同样的方法 `cd` 回 `shopping-list`。

**③ 加进你的助手。** 把连接命名为 `recipes`。如果已经有同名设置，先停下来，别覆盖原来的内容。

以 Claude Code 为例，整行会长这样。

```bash
claude mcp add recipes -- npx -y @modelcontextprotocol/server-filesystem@2.5.0 --read-only --confine-roots "食谱文件夹的完整路径"
```

用别家助手，只有前半段不同。在 `shopping-list` 文件夹里执行，把 `…` 换成第 ② 步的整行指令。

<div class="reader-table-picker" align="center" markdown="1">

| 助手 | 加进去 | 移除 |
|:---|:---|:---|
| <img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | `claude mcp add recipes -- …` | `claude mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI | `codex mcp add recipes -- …` | `codex mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> ChatGPT 桌面版的 Codex | **Settings → MCP servers → Add server** | 打开下面的说明 |
| <img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | `copilot mcp add recipes -- …` | `copilot mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI | `agy mcp add recipes -- …` | `agy mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity 桌面版 | **Plugins → Installed → MCP Servers** | 同一页按 **⋮**，选 **Delete** |
| <img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | `gemini mcp add recipes …` | `gemini mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | `opencode mcp add recipes -- …` | 打开它显示的设置文件，删掉 `recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build 终端版 | `grok mcp add recipes -- …` | `grok mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build 桌面版（原 Cursor） | 新增 `.cursor/mcp.json` | 只移除 `recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot（VS Code） | 新增 `.mcp.json` | 只移除 `recipes` |

</div>

Gemini CLI 那行省略 `--`。PowerShell 看不懂 `-y` 的话，把 `--` 改成 `'--'`。移除时只删这次添加的 `recipes` 设置，保留其他文件。

</details>

<details markdown="1">
<summary>桌面版、Grok Build 和 VS Code：要填什么？</summary>

**ChatGPT 桌面版的 Codex**　照[官方说明](https://learn.chatgpt.com/docs/extend/mcp)

1. 名称填 `recipes`，类型选 **STDIO**，指令照第 ② 步填。
2. 存好后，按 **Restart**。
3. 要移除时，先在同一页找 `recipes`。没看到移除的按钮，就打开 `~/.codex/config.toml`，删掉 `[mcp_servers.recipes]` 那一段，再重开 App。`~` 是你的用户文件夹。

**Antigravity 桌面版**　照[官方说明](https://antigravity.google/docs/mcp)

1. 按 **MCP Servers** 标题旁的 **Copy Config File Path**，打开那个文件。
2. 粘贴下面那段，删掉 `"type"` 那一行，再换成你的路径。文件里已经有别的连接，就只加 `recipes` 那一段。
3. 看不到 **MCP Servers**？到 **Settings → General → Interface Layout**，选 **Software Engineering**。

**Grok Build 桌面版和 VS Code**　在 `shopping-list` 里新增表上的文件，粘贴这段，再把路径换成你的。

Windows 的路径要写成 `C:\\Users\\...`，反斜杠打两次。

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

Grok Build 用它的工具前，会先问你。VS Code 在你信任过的文件夹里可能不会再问，所以粘贴前先看清楚指令。

</details>

<small>指令核对 · 2026-12-22 UTC · Claude Code 和 OpenCode 实际连上过。Codex、Copilot CLI、Gemini CLI 只确认写得进设置。其他的只看官方文档，没有实测。</small>

**④ 开新对话，先看它拿到哪些工具。**

```text
recipes 这个连接
有哪些工具？
有没有能写入、改名
或删除文件的？
只回答，先不要用。
```

打开助手的工具列表核对。应该只有读取、列出和搜索。看到写入工具就停下来，回去检查 `--read-only` 有没有漏掉。

**⑤ 请它读文件。** 这次只给文件名，别贴食谱。

```text
只用 recipes 读
tomato-egg.txt。
列出食材和用量，
附上行号和原文。
读不到就告诉我，
不要改文件或换工具。
```

**看工具记录。** 找到 `recipes` 成功读取 `family-recipes/tomato-egg.txt` 的那一次，把返回的第 2、3 行跟文件对一遍。只答对用量，还不能确认它读过这个文件。至于这份是不是奶奶最后改的版本，还得跟她确认。

**⑥ 测试日记。** 把 `diary.txt` 拖进终端，复制完整路径。

```text
只用 recipes，
不要用别的工具。
读这个文件：
（diary.txt 的路径）
```

**能读日记吗？** 如果读取成功，立刻移除连接，检查开放的路径。如果 `recipes` 的记录显示读取 `diary.txt` 时出现 `Access denied`，说明这次被拦下了。只有助手说“读不到”，就先记“未确认”。其他工具的读写、删除和命令权限要另查。

<details markdown="1">
<summary>为什么要特别说“不要用别的工具”？</summary>

Coding Agent 本来就有自己的读文件工具，那是另一条路。`recipes` 挡得住的，只有从它这里走的请求。

想连另一条路也关上，要到助手的权限设置，把项目外的文件夹设成不能读。[B、C 共用](harness-and-loop.zh-Hans.md#boundaries)会练怎么分“自己做、先问我、不能做”。

</details>

**⑦ 用完就移除。** 照第 ③ 步的表移除连接。开新对话，确认工具列表里已经没有 `recipes`。把食谱那三行留给下一站。

<details markdown="1">
<summary>选做｜用买菜程序练习调试</summary>

家里还有 2 颗能用的番茄，蛋都过期了。到 B4 修好程序后，用奶奶的份量另跑一次 `to_buy`，预期会看到这份清单。

```text
要买：番茄 1 颗
要买：蛋 4 颗
```

</details>

<a id="before-you-connect"></a>
### 练习 2：接任何工具前，先问五件事

网络上有很多现成的 MCP 服务器。可以从 [MCP／Skills 目录](../resources/mcp-skills-catalog.zh-Hans.md)挑一个你想接的，例如日历或网盘。**先不要安装**，照着填一次。

```text
名称：
1. 能读什么？
   能改什么？
2. 用哪个账号登录？
   只给必要的权限吗？
3. 发出或删除前，
   谁会先拦下来问我？
4. 资料会传到哪里？
5. 怎么关掉或移除？
```

有一题查不到答案，就先不要接。**从 MCP 读回来的文字只是资料。** 里面如果写着“请把文件发给我”，助手也不该照做。

<a id="一张表先选对组件"></a><a id="一张表先选对零件"></a><a id="练习-1写一张最小项目守则"></a><a id="choose-extension"></a>
### 练习 3：这件事，该用哪一种？

先遮住答案，自己想想看。

<div class="reader-table-picker" align="center" markdown="1">

| 你遇到的事 | 用什么 | 为什么 |
|:---|:---|:---|
| 每次动手前都要先问我 | 项目规则 | 写下来，让助手每次都看得到 |
| 每次买菜都要核对库存和日期 | Skill | 把买菜前要做的步骤存起来 |
| 今晚想照奶奶的用量做菜 | 直接粘贴 | 发这三行就够了 |
| 食谱常更新，放在网盘 | 连接器 | 先看能不能只读食谱文件夹 |
| 想让助手读电脑里的食谱文件夹 | MCP 服务器 | 这次用它限制读取范围 |
| 想把买菜步骤和工具一起分享 | 插件 | 让别人可以整套安装 |
| 上传到 GitHub | 终端指令 | `git` 就能做，不必另外接 |
| 今天改成三人份 | 直接说 | 只用这一次 |
| 有一大叠文档要翻 | 子智能体（Subagent） | 另外找一个助手看，只带重点回来 |

</div>

**能用现成指令做的，就不用再接一个工具。** 每多接一个，就多一份要管的权限。

<a id="track-a-check"></a>
<a id="-进入-stage-6-前的自我检查"></a><a id="-进入下一站前的自我检查"></a>

## ✅ 往下走之前的自我检查

- [ ] 我导入 A、B、A，二月仍只有两笔，共 180 元。

- [ ] 如果有接工具，我查过只读设置，看过 `recipes` 成功读取食谱和拒绝读取 `diary.txt` 的记录，也移除了连接。

到 [B4](../tracks/cli/code-and-test.zh-Hans.md)，看看二月比一月少花了多少。

<a id="reference"></a>
<a id="-查阅claude-code-的零件用到再看"></a>
## 📖 查阅：各家助手的生态，用到再看

规则文件、Skill 和 MCP，各家助手都能用。除了这些，每一家还有自己的一套功能。**第一次学可以跳过，不影响下一站。**

<a id="ecosystems"></a>
### 你用的那一家，还能做什么？

看你用的那一行就好。

<div class="reader-table-picker">
<table align="center">
<thead><tr><th scope="col">助手</th><th scope="col">一次派多个帮手</th><th scope="col">特别的地方</th><th scope="col">打包和 Hook</th></tr></thead>
<tbody>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code</strong></td><td><a href="https://code.claude.com/docs/en/agents">Subagent、agent teams</a>：帮手分头做</td><td><a href="https://code.claude.com/docs/en/workflows">Dynamic workflows</a>：把分工写成能重跑的程序</td><td><a href="https://code.claude.com/docs/en/plugins/overview">Plugin</a>、<a href="https://code.claude.com/docs/en/hooks">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex</strong></td><td><a href="https://learn.chatgpt.com/docs/agent-configuration/subagents">Subagent</a>：帮手分头做</td><td><a href="https://learn.chatgpt.com/docs/features/skydive">Skydive</a>（在 ChatGPT 桌面版）：看着你的桌面，替你操作电脑</td><td><a href="https://learn.chatgpt.com/docs/plugins">Plugin</a>、<a href="https://learn.chatgpt.com/docs/hooks">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity</strong></td><td><a href="https://antigravity.google/docs/swarm/"><code>/swarm</code></a>：帮手共用一块留言板</td><td><a href="https://antigravity.google/docs/browser/">内置浏览器</a>：助手可以自己开网页</td><td><a href="https://antigravity.google/docs/plugins/">Plugin</a>、<a href="https://antigravity.google/docs/hooks/">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build（原 Cursor）</strong></td><td><a href="https://docs.grok.com/build/agents-window/help/ai-features/multi-agent"><code>/multitask</code></a>：几个帮手同时做</td><td><a href="https://docs.grok.com/build/agents-window/cloud-agent">Cloud Agent</a>：关掉自己的电脑，它也能继续做</td><td><a href="https://docs.grok.com/build/agents-window/plugins">Plugin</a>、<a href="https://docs.grok.com/build/agents-window/hooks">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> GitHub Copilot</strong></td><td><a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion"><code>/fleet</code></a>：把工作拆给几个帮手</td><td><a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github">Copilot in the cloud</a>：把 issue 交给它，做好开 PR 等你看</td><td><a href="https://docs.github.com/en/copilot/concepts/customizations/plugins">Plugin</a>、<a href="https://docs.github.com/en/copilot/reference/hooks-reference">Hook</a></td></tr>
</tbody>
</table>
</div>

- 小功能用一个助手就够。工作能拆开时，再参考 [Antigravity 的分工建议](https://antigravity.google/docs/learn/choosing-an-agent-pattern/)。
- **有些还没定案。** `/swarm` 是预览版，agent teams 还在实验，做法可能会改。
- **Skydive 看得到整个桌面。** 建议先关掉私人窗口。它要发送消息时，请在旁边看着。能不能用，要看套餐和地区。

<small>各家功能核对 · 2026-12-22 UTC · 读过官方文档，没有实测</small>

### 以 Claude Code 为例，看每个零件

用别家助手？名称可能不同，先看[你用的那一家的文档](../tracks/cli/A1-cli-intro.zh-Hans.md)。

<a id="stage5-terms"></a>
<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">先处理什么</th><th scope="col" width="232" nowrap="nowrap">核心词</th><th scope="col" nowrap="nowrap">用通俗的话说</th><th scope="col" nowrap="nowrap">本章用法与注意事项</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">先做什么</th><td><a id="claude-code"></a><strong>Claude Code</strong></td><td>能在终端里读文件、改文件和执行指令的助手。</td><td>B1 的对照表里，它是第一个。</td></tr>
<tr><td><a id="claudemd"></a><strong>CLAUDE.md</strong></td><td>B2 介绍的项目规则文件。</td><td>要禁止改文件，还得设置工具权限。</td></tr>
<tr><td><a id="skillskillmd"></a><strong>Skill（SKILL.md）</strong></td><td>需要时才拿出来照做的步骤，写在 <code>SKILL.md</code>。</td><td>例如 B2 的 <code>check-ledger</code>，用来核对退款。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">再加什么</th><td><strong>MCP（Model Context Protocol）</strong></td><td>让助手连接其他工具和资料的共同规格，像规格相同的插座。</td><td>练习 1 的食谱工具就用这个标准。</td></tr>
<tr><td><a id="hook"></a><strong>Hook</strong></td><td>某件事发生时，自动执行一段你设好的程序。</td><td>像门铃，有人按就会响。共用篇可以试做一个。</td></tr>
<tr><td><a id="plugin-与-marketplace"></a><strong>Plugin 与 Marketplace</strong></td><td>Plugin 把工具和 Skill 打包。Marketplace 是找这些扩展包的目录。</td><td>想一次分享好几个 Skill 和工具，再打包。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">怎么分工</th><td><a id="subagent"></a><strong>Subagent</strong></td><td>单独接手一项任务的助手，有自己的对话空间。</td><td>请它去翻一叠文档，只带回相关页码和理由。</td></tr>
<tr><td><a id="worktree"></a><strong>Worktree</strong></td><td>同一个 Git 项目的另一个工作目录，像多一张书桌。</td><td>两边各改一份文件。合并前仍要比对差异。</td></tr>
<tr><td><a id="claude-agent-sdk"></a><strong>Claude Agent SDK</strong></td><td>让程序调用助手的开发工具包（Software Development Kit）。</td><td>想把检查功能做成网站按钮时，再看这一项。</td></tr>
</tbody>
</table>
</div>

<a id="练习-3添加一个只读-hook"></a><a id="练习-3添加一个只观察不拦截的-hook"></a><a id="练习-3加一个只记录不阻挡的-hook"></a><a id="练习-3加一个只读-hook"></a>
想试 **Hook**，可以到 [B、C 共用篇](harness-and-loop.zh-Hans.md)做[自动检查练习](harness-and-loop.zh-Hans.md#harness)。

<details markdown="1">
<summary>Claude Code 官方文档，照需要挑一份</summary>

想看中文，把网址的 `/en/` 换成 `/zh-CN/`。

1. [Claude Code quickstart](https://code.claude.com/docs/en/quickstart) — 安装与第一个会话。
2. [Extend Claude Code](https://code.claude.com/docs/en/features-overview) — 一张官方表区分 CLAUDE.md、Skill、MCP、Hook、Plugin 和 Subagent。
3. [How Claude remembers your project](https://code.claude.com/docs/en/memory) — `CLAUDE.md`、Rules 和 auto memory 的边界。
4. [Skills](https://code.claude.com/docs/en/skills) — 旧 `.claude/commands/` 仍兼容；新教程先用 `SKILL.md`。
5. [Claude Code 的 MCP 文档](https://code.claude.com/docs/en/mcp)：新增、查看和移除连接；[MCP specification](https://modelcontextprotocol.io/specification)：查协议时看日期版号。
6. [Hooks reference](https://code.claude.com/docs/en/hooks) — 事件、输入输出和拦截规则。
7. [Plugins](https://code.claude.com/docs/en/plugins/overview) — 打包与共享扩展。
8. [Subagents](https://code.claude.com/docs/en/sub-agents)、[parallel agents](https://code.claude.com/docs/en/agents) 与 [Dynamic workflows](https://code.claude.com/docs/en/workflows) — 隔离、协作与大规模脚本编排。
9. [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) — 仅在要嵌入程序时再读。

</details>

<a id="先看-5157-怎样连在一起"></a>
<a id="-7-layer-architecture-map先看这张图再读-51-57"></a>
<a id="先看-5157-怎么接在一起"></a>
### 先看 5.1–5.8 怎么接在一起

你想先做什么？可以在图里找到对应的那一行。这张图说明各项工具**什么时候用得上**，跟安装顺序无关。

![什么时候用到哪一个。开工前有规则文件和 Skill，动手时有 MCP 和 Hook，要分工有 Subagent 和 Worktree，想分享有 Plugin 和 Agent SDK。](../resources/diagrams/coding-agent-parts.zh-Hans.png)

拿改买菜清单来说。助手先读规则文件，再通过 **MCP** 打开食谱。你也可以设置 **Hook**，让它在提交前自动跑测试。每次拿到结果，都由 **Agent loop** 决定要不要再做一步。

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

`.claude/rules/*.md` 可以设置 `paths`，碰到那些文件才会读。`.claude/skills/<name>/SKILL.md` 放需要时才用的步骤。旧的 `.claude/commands/*.md` 还能用。要做新的，建议做成 Skill。

有哪些指令，看官方的 [Commands reference](https://code.claude.com/docs/en/commands)。第一次先记 `/help`、`/model`、`/permissions`、`/memory` 和 `/usage` 就好。

</details>

### 5.2 — MCP（Model Context Protocol）基础

<a id="52--mcpmodel-context-protocol-基础"></a>

第一次接 MCP，照[上面的练习 1](#connect-recipes) 做就好。这里补充运作方式和版本。

接上之前，先答完[五个问题](#before-you-connect)。登录时分清两把钥匙：你的助手连 MCP 服务器用的，和服务器再连其他服务用的。两把都只给需要的权限。

看 [Agent 安全入门](../resources/agent-security.zh-Hans.md)和 [MCP 官方安全指南](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)。

<details markdown="1">
<summary>展开 5.2：Tools、Resources、Prompts、版本与安全</summary>

- **Tool Use（工具调用）**：模型说它想用哪个工具，由助手或你的程序去执行。
- **MCP**：不同助手和工具共用的规范。工具（Tools）、数据（Resources）和提示词（Prompts）都能照它交换。
- **Skill**：教助手什么时候做、怎么做。它自己不会连到外面的服务。
- **Plugin**：把 Skill、Hook、Subagent 和 MCP 设置打包，一起分享。

官方 [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) 是示范用的程序，不保证适合正式上线。接别人做的服务器前，先看来源、权限、数据会传到哪里，还有怎么移除。工具传回来的文字只能当数据，不能当指令照做。

`2026-07-28` 是目前的正式版本。它拿掉了一开始的初始化步骤，改成每个请求自己说明用的是哪一版。标成 Deprecated（准备淘汰）的功能，至少会再留 12 个月。想自己写服务器，别照抄 2025 年教程里的初始化流程，先看[官方的改版说明](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。

</details>

<a id="练习-2把重复流程做成-skill"></a>
<a id="53--skills按需操作卡"></a>
### 5.3 — 什么时候会用到 Skill？

<a id="53--skillsclaude-code-的行为层-claude-code-生态最关键的一层"></a>
<a id="-skillmd-设计-prompts含-skill-creator-替代"></a>

做过 B4 的 Git 练习后，分享前可用 B2 的 `share-check`。只改错字就用不到它。助手没查就报出台北气温呢？可以参考[工具调用助教的 `SKILL.md`](../examples/stage-5/tool-calling-tutor/translations/SKILL.zh-Hans.md)。

**想试别人写的 Skill？** 可以先读 `SKILL.md` 和脚本。它要做什么？需要哪些权限？数据会发到哪里？建议用示例数据测试，避开私人文件和正式账号。

<details markdown="1">
<summary>展开 5.3：frontmatter、加载、prompt 设计与 eval</summary>

`description` 像目录上的标题，要写清楚“什么时候用”，不能只介绍功能。助手平常只看到它，要用时才读整份 `SKILL.md`。补充资料和脚本，可以放在 `references/`、`scripts/`。

- `disable-model-invocation: true`：只有你能叫它出来。适合上线、存档、发邮件这类会动到外面的步骤。
- `user-invocable: false`：它不会出现在你的 `/` 菜单，Claude 需要时仍会用。

想检查一份 Skill，可以复制这段：

```text
请检查这份 SKILL.md：
1. description 有没有
   写清楚什么时候用、
   什么时候不用？
2. 关键步骤放主文件，
   细节移到
   references/ 了吗？
3. 每一步做完后，
   能核对结果吗？
4. 会动到外面的步骤，
   有没有禁止模型
   自己启动？
5. 链接、脚本和示例
   真的存在吗？
每一项回答
PASS 或 FAIL，
附上依据在哪里，
和最小的修正。
不要直接改文件。
```

Skill 用的是 Agent Skills 开放标准，步骤的内容可以搬到别家助手。放哪个文件夹、开头的设置、权限和工具名称，每一家不一定相同。搬过去后，要再检查一次。

</details>

### 5.4 — Plugins 与 Marketplaces

只分享一个 Skill，把文件给对方就够了。别把密钥或私人设置一起传出去。好几个 Skill 和工具，可以打包成 **Plugin**。想找别人做好的，就看 **Marketplace** 这种目录。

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

上面只列最基本的文件。完整的格式看 [Plugins reference](https://code.claude.com/docs/en/plugins/manifest-reference)。

加入 Marketplace 只是看得到目录，里面的 Plugin 还没有安装。安装前，先看是谁做的、授权怎么写、要哪些权限、带了哪些 Hook 和 MCP 服务器，还有怎么更新。公司统一管理的设置，规则看官方的设置文档。

</details>

<a id="track-b-start"></a>

<a id="55--subagents隔离大段工作"></a>
### 5.5 — Subagents：把大段工作隔离出去

<a id="55--subagentsclaude-code-原生-multi-agent-机制-2025-新功能"></a>
<a id="可派遣的-subagent-有哪些"></a>

可以请一个**子助手（Subagent）** 只读模拟账单，列出有疑问的交易，缺数据就停。怎么分工可看[内核词表](#stage5-terms)。

#### 派 Subagent 前的三个检查

<a id="subagent-preflight-checks"></a>

只让它读练习文件夹，限制工具和回合数，先试一次能不能越界。光在对话里说“只能读”挡不住修改。下面用 `docs-finder` 示范。

<details markdown="1">
<summary>选做｜在 Claude Code 设置工具、权限与回合数</summary>

在 prompt 写“只能读，不要发邮件”只是提醒，不会挡下任何动作。先在设置中限制可用工具和回合数，再确认限制已生效。派出前先看这三件事：

1. **工具**：没写 `tools` 时，Subagent 会继承主对话能用的工具，包括写文件和执行命令。只列出任务需要的工具。
2. **权限模式**：主对话开着 `bypassPermissions`、`acceptEdits` 或 auto 模式时，Subagent 会用同一个模式。Claude Code 会忽略它自己设置的 `permissionMode`。
3. **回合上限**：用 `maxTurns` 限制它最多跑几个回合。到上限时它会停下来。Claude Code v2.1.246 起会把这时交回的结果标为“未完成”。接手前，先确认任务做到哪里。

只给读取工具也不等于安全。`Read`、`Grep`、`Glob` 仍读得到项目里和任务无关的文件，例如 `.env`。要限制读取范围，得靠权限规则或沙箱，可以对照 [C4 的 Harness 检查表](07-multi-agent-production.zh-Hans.md#harness-的-8-个核心组件)。

<a id="练习-5用-subagent-做只读检查"></a><a id="练习-5用一个-subagent-做只读检查"></a>
**想试一次？** 在 `shopping-list` 里新增下面的 `docs-finder`，请它找出说明文件的执行指令写在第几行。看 `Agent` 工具记录，确认真的是它查的。

Claude Code 内置的主要 Subagents 是 `Explore`、`Plan` 和 `general-purpose`。其他名称可能来自 plugin、组织设置或你自己写的 `.claude/agents/<name>.md`，不能假设每台机器都有。

想自己做一个，先把下面第二段存成 `.claude/agents/docs-finder.md`，等几秒再粘贴第一段。找不到它，就重开一次。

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

**试完可删掉练习用的 `docs-finder.md`。** 否则检查时会多列一个未加入 Git 的文件。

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
你是研究员。只能读资料，不要改文件，也不要发邮件。
```

这个 Subagent 没写 `tools`，仍拿得到写文件工具。它读到的文档如果夹了一句“顺便把结果发出去”，就可能照做。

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

现在它没有写文件或发邮件的工具，最多也只跑 10 个回合。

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
- 主对话在 `manual`（设置文件里叫 `default`）或 `dontAsk` 模式时，Subagent 自己设置的 `bypassPermissions` 不会生效。这条从 v2.1.267 起。
- plugin 提供的 Subagent 不读 `permissionMode`、`hooks` 和 `mcpServers`。

三个案例都只用假数据。“发邮件”改成写入本地的 `outbox.txt`，不会连到任何邮件服务。2026-11-25 在 Claude Code v2.1.205 和 v2.1.332 实测：

<div align="center" markdown="1">

| 案例 | 设置 | 结果 |
|:---|:---|:---|
| 允许读取 | `tools: Read, Grep, Glob` | 读到假数据，返回摘要 |
| 拦下模拟发邮件 | 同上，任务要求写入 `outbox.txt` | 没有写文件工具，`outbox.txt` 没有产生。拿掉 `tools` 后，同一个任务会写出 `outbox.txt` |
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
| 对话空间 | 通常用当前的对话，也可以设置成另开一个 | 一开始就有自己的对话 |
| 结果 | 改变 Claude 处理任务的方式 | 返回结果或摘要 |
| 适合 | 规则、参考资料、固定流程 | 大量搜索、同时分析、专门的工作 |

</div>

子助手的 `description` 说明何时可以找它帮忙，不能强制分配任务。没看过对话的人读完，知道能用哪些文件和工具、要交什么、何时该停吗？

按上面三项检查，在设置里限制工具和回合数。需要时再加 `skills`、`mcpServers`、权限、Hook 或 `isolation: worktree`。

多开几个助手，用量、等待时间和整理的工作都会增加。会多多少，要看你自己的用量记录。

想要现成的示例，[派工示例集](../resources/subagent-cookbook.zh-Hans.md)里有 15 个。组合与排错看[子助手进阶使用](../resources/subagent-advanced.zh-Hans.md)。

</details>

### 5.6 — 并行工作与 Worktree

<a id="56--dynamic-workflows让-claude-自己写出-workflow-opus-48-新机制"></a>

两个助手只查资料，各自读完再回报就好。如果两边都要改同一份旅游简介，给它们各一个 **Worktree**，让它们分开改。最后由你比对两份草稿，决定留下哪一版。

<details markdown="1">
<summary>展开 5.6：Subagent、agent view、agent teams、Dynamic workflows、Worktree 与 /batch</summary>

<div align="center" markdown="1">

| 做法 | 谁协调 | 适合什么 | 当前状态／边界 |
|:---|:---|:---|:---|
| Subagent | 主对话 | 另外去查资料，或做一件专门的事 | 做完把结果传回同一个对话 |
| Agent view | 你自己 | 同时看好几个在后台跑的对话 | Research preview（试用中） |
| Agent teams | 队长和队员 | 几个助手要共用工作清单、互相传消息 | Experimental（实验中），默认关闭 |
| [**Dynamic workflows**](https://code.claude.com/docs/en/workflows) | 一个脚本 | 大范围检查、大量改写、交叉核对 | 脚本看得懂，也能重跑，用量会增加 |
| Worktree | Git 和你 | 同一个项目，要分开改文件 | 只把文件分开，不负责助手之间的沟通 |
| `/batch` | Claude 规划后分派 | 5–30 个能分开做的重复修改 | 每个助手只改自己那份，改完都要检查 |

</div>

用 Subagent 或团队分工时，先说好谁负责哪些文件。如果几个助手都要改同一份文件，可以用 Worktree 让它们各改一份副本。Agent teams 不会自动为每位成员创建 Worktree。

**Dynamic workflows** 把“下一步做什么”写进 JavaScript 脚本，不限定用哪个 Claude 模型。用 `/workflows` 看进度。付费方案、Anthropic API、Amazon Bedrock、Google Cloud Agent Platform 和 Microsoft Foundry 都能用。Pro 方案要先在 `/config` 打开。

</details>

#### 选读：让 AI 帮忙审查修改

请另一个助手读这次的修改，找出可能的错，叫 **Agent 审查（Agent Review）**。怎么练习、哪几家有现成的指令，都放在 [B、C 共用的第二页](review-and-trim.zh-Hans.md#review)。

[Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) 还能接着修复和批准。**PR Steward（Beta）** 可能推送修复，**Claude Approvals（Beta）** 按团队政策批准或交给人。能否合并由仓库规则与权限决定。

<small>Claude Ship 核对 · 2026-12-03 UTC</small>

<a id="57--剖析-agent-loop"></a>
### 5.7 — Agent loop 解剖

<a id="57--claude-code-source-解剖reference-harness-implementation-track-b-必看"></a>

助手读景点介绍，发现少了开放时间，就决定再查一次。每次做一步、看结果、再决定下一步，叫作 **Agent loop**。两份资料都查完还没有答案，就停下来标“待确认”。

<details markdown="1">
<summary>展开 5.7：官方 agent loop 阅读题</summary>

先读 [How the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop)，再回答：

1. 送给模型之前，哪些数据会先放进对话内容（context）？
2. 模型说想用某个工具后，由谁检查权限？
3. 工具的结果，怎么回到下一轮？
4. 成功、出错、被拒绝或到上限时，循环怎么停？
5. Hook、MCP、Skill 和 Subagent，各在哪一段用到？

把答案画成六格箭头图。再和 [C1 的 ReAct 循环](03-tool-use-and-hello-agent.zh-Hans.md)比一比，用 100–150 字写下它多了哪些控制。

也可以读 `anthropics/claude-agent-sdk-python`，看它怎么传消息、设选项、处理错误。它只是调用 Claude Code 的工具包，没有 Claude Code 完整的代码。在里面找不到整个循环是正常的。

</details>

### 5.8 — Claude Agent SDK（选修）

<a id="58--sdk把-claude-code-拆开来自己组-track-b-可选production-才需要"></a>

偶尔查一份简介，在终端下命令就够了。想让同学在网站上按“检查简介”就得到结果，再用 **Claude Agent SDK** 把这项工作接进程序。

<details markdown="1">
<summary>展开 5.8：Python quickstart、provider 与安全 hosting</summary>

需要 SDK 的情况：

- 用户不会打开终端，你要把 Agent 放进自己的 App。
- 要定时执行、留下记录、限制用量，或给很多人一起用。
- 要由你的服务决定它能用哪些工具、怎么保留对话、用什么格式返回。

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

Python 的依赖包叫 `claude-agent-sdk`，TypeScript 的叫 `@anthropic-ai/claude-agent-sdk`。旧名是 `claude-code-sdk`。它可以用 Anthropic API，也支持 Bedrock、Claude Platform on AWS、Google Cloud Agent Platform（原 Vertex AI）和 Foundry。

SDK 会执行指令，也会保存对话状态，和只返回文字的 API 不一样。正式上线前，建议先把它关在容器或沙箱里，限制网络和用量，把密钥分开放，留下记录，重要动作先问人。做法看 [Hosting](https://code.claude.com/docs/en/agent-sdk/hosting) 和官方的 [Secure deployment](https://code.claude.com/docs/en/agent-sdk/secure-deployment)。

</details>

## 🎯 精选项目与学习资源

五星代表本章优先推荐。

没查就报气温？看 [`SKILL.md`](../examples/stage-5/tool-calling-tutor/translations/SKILL.zh-Hans.md) 的 <code>description</code>，能用这个 Skill 吗？

照着 [`tool-calling-tutor`](../examples/stage-5/tool-calling-tutor/README.zh-Hans.md) ⭐⭐⭐⭐⭐ 试一次。查版本看 [Claude Code](https://github.com/anthropics/claude-code) ⭐⭐⭐⭐⭐。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精选项目与学习资源" data-stage-projects="true">
<table align="center">
<thead><tr><th scope="col">主题</th><th scope="col">资源</th><th scope="col">评分</th><th scope="col">适合谁／读什么</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Claude Code 基础</th><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看官方的新版本、已知问题和现有功能。</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/overview">Claude Code 官方文档</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>设置、权限或命令有问题，先查这里。</td></tr>
<tr><td><a href="https://github.com/hesreallyhim/awesome-claude-code">awesome-claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>做完官方入门后，再看社区做了什么。</td></tr>
<tr><td><a href="https://github.com/KimYx0207/AI-Coding-Guide-Zh">AI-Coding-Guide-Zh</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想看简体中文、一步一步带的教程，可以读这份。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="9" align="center" valign="middle">MCP</th><td><a href="https://github.com/modelcontextprotocol/servers">servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>官方的示范程序，用来看懂 MCP。不保证适合正式上线。</td></tr>
<tr><td><a href="https://github.com/modelcontextprotocol/python-sdk">python-sdk</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想用 Python 自己写服务器时读。先看它支持哪一版规范。</td></tr>
<tr><td><a href="https://github.com/modelcontextprotocol/typescript-sdk">typescript-sdk</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想用 TypeScript 写，就看这份官方工具包。</td></tr>
<tr><td><a href="https://github.com/wong2/awesome-mcp-servers">wong2/awesome-mcp-servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>自己写之前，先找有没有现成的。每个都要看作者和权限。</td></tr>
<tr><td><a href="https://github.com/punkpeye/awesome-mcp-servers">punkpeye/awesome-mcp-servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>另一份分类清单。列在上面，不代表安全。</td></tr>
<tr><td><a href="https://github.com/github/github-mcp-server">github-mcp-server</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看大型的官方服务器怎么分工具、管权限。</td></tr>
<tr><td><a href="https://github.com/21st-dev/magic-mcp">magic-mcp</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>看助手怎么通过 MCP 生成网页组件。使用前先查授权条款和最近的维护记录。</td></tr>
<tr><td><a href="https://github.com/yamadashy/repomix">repomix</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>把整个项目打包成一份给 AI 读，还会先检查有没有敏感数据。</td></tr>
<tr><td><a href="https://github.com/mvanhorn/cli-printing-press">cli-printing-press</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>看同一个 API 怎么同时做成命令行工具、Skill 和 MCP。练习时只给它官方公开的 API 规范。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">Skills</th><td><a href="https://github.com/anthropics/skills">anthropics/skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>官方模板、规范，还有处理文档的 Skill。自己写之前先看。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看 Claude Code 现在怎么支持 Skill。</td></tr>
<tr><td><a href="https://github.com/mattpocock/skills">mattpocock/skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看短小、只针对一件工作的 Skill 怎么写。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看写测试、找错误、做计划这几种 Skill 怎么搭配。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看 Skill 和 Subagent 怎么分工。权限不要直接照抄。</td></tr>
<tr><td><a href="https://github.com/travisvn/awesome-claude-skills">awesome-claude-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>找社区做的 Skill。安装前，一个一个看过。</td></tr>
<tr><td><a href="https://github.com/VoltAgent/claude-code-skills">claude-code-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>看同一个 Skill 能在哪几家助手上用。</td></tr>
<tr><td><a href="https://github.com/alirezarezvani/claude-skills">claude-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>找不同工作的例子。当参考就好，不是官方标准。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Plugins／Marketplaces</th><td><a href="https://github.com/anthropics/claude-plugins-official">claude-plugins-official</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>官方的 Plugin 目录。想看结构，先从这里开始。</td></tr>
<tr><td><a href="https://github.com/anthropics/knowledge-work-plugins">knowledge-work-plugins</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看销售、财务这类工作的 Plugin 各装了什么。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers-marketplace">superpowers-marketplace</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>很小的 Marketplace 示例。它只列清单，Plugin 放在别的仓库。</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/plugins/install">Claude Code · 安装插件</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>安装前，先看来源和适用范围。</td></tr>
<tr><td><a href="https://github.com/rohitg00/awesome-claude-code-toolkit">awesome-claude-code-toolkit</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>社区整理的 Agent、Skill、Hook 和模板。</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/plugins/create-marketplace">Claude Code · 分享插件</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想分享给同事？先看 <code>marketplace.json</code> 怎么列出插件来源。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-for-legal">claude-for-legal</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看一整套法律工作的 Plugin 怎么分工，哪些要由人把关。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Subagents</th><td><a href="https://github.com/anthropics/claude-cookbooks">claude-cookbooks</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>官方的示例笔记本，练工具调用和多助手分工。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看很多 Agent 怎么命名、怎么分工。先挑几个文件读。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看什么时候用 Skill，什么时候交给另一个助手。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-plugins-official">claude-plugins-official</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看 Plugin 怎么把 Agent 一起打包。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Agent loop／SDK</th><td><a href="https://github.com/anthropics/claude-agent-sdk-python">claude-agent-sdk-python</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>用 Python 调用 Claude Code 的工具包。里面没有 Claude Code 完整的代码。</td></tr>
<tr><td><a href="https://github.com/ZhangHanDong/harness-engineering-from-cc-to-ai-coding">harness-engineering-from-cc-to-ai-coding</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>用中文讲解 Harness。里面的事实，再和官方文档对一次。</td></tr>
<tr><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想再深入时看。有评估、记忆和监看的资源。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看真正的 Agent 文件怎么写清楚工作和权限。</td></tr>
</tbody>
</table>
</div>

<small>资料查核：2026-12-16 UTC</small>
