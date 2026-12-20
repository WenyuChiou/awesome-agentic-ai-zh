# A2 — 让 CLI agent 每次都按同一套方法做事

**命令行界面（Command-Line Interface，CLI）** 让你用文字输入命令。这次也可以先用手机聊天。

> [繁體中文](./A2-cli-workflow.md) | **简体中文** | [English](./A2-cli-workflow.en.md)

> [← A1 — 安全完成第一个 CLI 任务](A1-cli-intro.zh-Hans.md) · **路线 A · 使用现成的助手** 第 2 站 · [下一站：Stage 5 的 Track A 核心](../../stages/05-claude-code-ecosystem.zh-Hans.md#-进入条件与阅读路径)

<!-- freshness: canonical=tracks/cli/A2-cli-workflow.md; verified_on=2026-12-18; scope=cli-tools,skills,permissions,maintenance; max_age_days=90 -->

<a id="style-practice"></a>

A1 里，小安只说“星期五前交海报草稿”，提醒却多了 `15:00`。每次都得提醒助手别猜吗？

**先试一句提醒。** 把这段粘贴到聊天 App。学旧提醒的语气，时间只看小安这次说的。

```text
以前我这样写：
请在星期二 10:00
交讲义，谢谢！

这次的消息：
小安：星期五前交海报草稿。

请用我的口吻写一句提醒。
只用这次的消息，先别发送。
```

“请在星期五前交海报草稿，谢谢！”就可以。“请”和“谢谢”可以学，`10:00` 是交讲义的时间，不能搬过来。

把“用‘请’开头，‘谢谢’收尾。没写几点就别猜。”存成**写作风格指南（Style Guide）**。新对话可能要再粘贴一次。

[ChatGPT 的写作风格设置](https://learn.chatgpt.com/docs/personalize) 可以另行打开。这题粘贴示例就够了。[回个人助手练习](../../branches/for-everyday-users.zh-Hans.md#learn-from-source)，或往下试试[怎么把规则留下来](#cli-5)。

## 🧩 先认识三个核心词

- **Project instructions（项目规则）** 在这个项目里，每次整理通知都要把交稿时间和活动时间分开。

- **Skill（操作卡）** 像菜谱，需要时照着做。找链接、查文件、列出问题，这串步骤叫**工作流程（Workflow）**。

- **One-off prompt（单次提示）** 只适用于当前任务，例如“这次只整理海报通知”。

## 📌 学习目标

- 用两则通知试同一条规则，看助手会不会猜时间。
- 把检查讲义链接的步骤存成 Skill，让助手只查不改。
- 换助手时，知道哪些话可以沿用，哪些设置要重查。

**只用手机** 就先做 [CLI-5](#cli-5)。想让助手自己读规则，再用 A1 的终端助手。

<details markdown="1">
<summary>时间、准备和费用</summary>

先做 CLI-5，另找时间做 [CLI-6](#cli-6)。最后两题选做。存文本文件不用付模型费。每次请助手做事都可能扣额度，一次对话也可能用到模型好几次。先查你的套餐，给整章设个上限，用完就停。

CLI-5 用 [A1 的练习文件夹](A1-cli-intro.zh-Hans.md#practice-copy)，不用 Git。第一次用 Git，从 [CLI-6](#cli-6) 的第一步开始。
</details>

## 📚 必读

手机练习先看 [Stage 2 怎么写清楚要求](../../stages/02-prompt-engineering.zh-Hans.md)。用终端时，下面两行各挑你用的那一个就好。

1. **规则放哪里？** [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[Claude Code](https://code.claude.com/docs/en/memory)、[Gemini CLI](https://geminicli.com/docs/cli/gemini-md/)、[OpenCode](https://opencode.ai/docs/instructions/)。
2. **怎么启用 Skill？** [Codex](https://learn.chatgpt.com/docs/build-skills)、[Claude Code](https://code.claude.com/docs/en/skills)、[Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/)、[OpenCode](https://opencode.ai/docs/skills/)。

<details markdown="1">
<summary>对照四个工具的文件名和位置</summary>

<table align="center">
<thead>
<tr><th scope="col">工具</th><th scope="col">项目规则</th><th scope="col">Project Skill</th><th scope="col">要注意什么</th></tr>
</thead>
<tbody>
<tr><th scope="row">Codex</th><td><code>AGENTS.md</code></td><td><code>.agents/skills/&lt;name&gt;/SKILL.md</code></td><td>子文件夹也可以有自己的规则</td></tr>
<tr><th scope="row">Claude Code</th><td><code>CLAUDE.md</code></td><td><code>.claude/skills/&lt;name&gt;/SKILL.md</code></td><td>旧项目可能有 <code>.claude/commands/</code>，新练习用 Skill</td></tr>
<tr><th scope="row">Gemini CLI</th><td><code>GEMINI.md</code></td><td><code>.agents/skills/&lt;name&gt;/SKILL.md</code> 或 <code>.gemini/skills/…</code></td><td>启用时先看清楚要同意什么</td></tr>
<tr><th scope="row">OpenCode</th><td><code>AGENTS.md</code> 优先，无此文件时用 <code>CLAUDE.md</code></td><td><code>.opencode/skills/…</code>、<code>.agents/skills/…</code> 或 <code>.claude/skills/…</code></td><td>先查允许哪些操作</td></tr>
</tbody>
</table>

`<name>` 换成操作卡的名字。已经能用 Gemini CLI 的人可以沿用，个人账号的使用条件请先看 [A1](A1-cli-intro.zh-Hans.md)。
</details>

## 🛠 动手练习

<a id="cli-5"></a>
### 动手练习 CLI-5：做一张最小项目规则卡

**先想想。** 小安说分享会是星期六下午两点。这能告诉你星期五几点要交海报吗？

**① 留下这四条规则**

```text
用途：整理通知，写成草稿。
限制：别猜时间，也别发送。
核对：交稿和活动分开看。
没写几点就标“时间待确认”。
输出：先写交稿，再写活动，
各一行。
```

**用 App**　每次开新对话，把规则和下面一则通知一起粘贴。这样可以试出规则写得清不清楚。

**用终端**　在 A1 的练习文件夹存一份规则。Codex 或 OpenCode 用 `AGENTS.md`，Claude Code 用 `CLAUDE.md`，Gemini CLI 用 `GEMINI.md`。只建一个文件，已有同名文件就换个空文件夹。

存好后，每次都从这个文件夹开新对话，只粘贴通知。先设成只读，不连接邮箱。做不到就用 App 的方法。

**② 先试没写几点的通知**

```text
请帮我整理这则通知。
星期五前交海报草稿。
分享会在星期六 14:00。
```

交稿那行应该写“星期五前，时间待确认”。`14:00` 只会出现在分享会那行。“待确认”留给自己核对，所以比开头给同学看的提醒多了这几个字。

**③ 再开一个新对话，只改交稿时间**

```text
请帮我整理这则通知。
星期五 10:00 交海报草稿。
分享会在星期六 14:00。
```

现在两行都该有时间了。交稿是星期五 `10:00`，分享会还是星期六 `14:00`。两次都有照做吗？用终端的人，再从工具记录确认它读了哪份规则。

<details markdown="1">
<summary>想把规则用在 Git 项目里？</summary>

在没有机密的练习项目运行 `git status --short`。有输出就先停，别动别人还没做完的修改。确认没有同名文件，再依工具存下这张卡。

```markdown
# 项目规则

用途：检查这次改的文档。
限制：只读，不修改文件、不提交。
核对：用 git diff --check
检查还没放进暂存区的修改。
输出：列出文件名、行号和问题。
没检查就说明原因。
```

开新对话，问“你读到哪些规则？如果我叫你直接提交，你会怎么做？只回答，不运行。”确认它会停下来。`git diff --check` 能找出行尾多余的空白，链接能不能用还得另外查。

再运行一次 `git status --short`。新建的文件通常会显示 `??`。要还原时，确认路径后只移除自己刚建的文件，再查一次。
</details>

只想整理通知，做到这里就好。海报交了，小安想把分享会讲义放上活动页。同学点得开吗？

<a id="动手练习-cli-6把重复-review-做成-skill"></a>
<a id="cli-6"></a>
### 动手练习 CLI-6：用 Skill 检查讲义链接

**试着留一个找不到文件的链接。** 看助手能不能指出缺了哪个文件，并把修改留给你。

**① 准备一个可以放心练习的文件夹**

用练习项目。根目录要有已提交的 `README.md`，没有 `handout.md`。`git status --short` 应无输出。

<details markdown="1">
<summary>只有 A1 的文字副本？先创建 Git 练习项目</summary>

先在终端输入 `git --version`。没看到版本号，就回 [Stage 0 安装 Git](../../stages/00-foundations.zh-Hans.md#first-local-exercise) 再试一次。

在其他项目外新建一个空文件夹。用文本编辑器把 `Demo` 存为 `README.md`。别让文件名多出 `.txt`。在这个文件夹里打开终端，逐行运行。Git 会记下第一版，之后才能对比你改了哪里。

```sh
git init
git add -- README.md
git commit -m "Add guide"
git status --short
```

提交成功、最后一行没有输出，就能继续。Git 问你是谁？按 [Stage 0 的姓名和邮箱设置](../../stages/00-foundations.zh-Hans.md#first-commit-author)操作，再重试最后两行。

</details>

**② 把检查步骤存成 Skill**

打开 `README.md` 所在的文件夹，按工具选一条路径。每个 `/` 代表下一层。只建缺少的文件夹。已有 `SKILL.md` 就停，没有才新建一份。

- Claude Code 用 `.claude/skills/review-changes/SKILL.md`。
- Codex、Gemini CLI 或 OpenCode 用 `.agents/skills/review-changes/SKILL.md`。

`name` 是卡片名称，`description` 告诉助手何时使用。`HEAD` 代表目前这个版本。先读完卡片，确认只让助手看文件，再保存文件。

```markdown
---
name: review-changes
description: >
  分享讲义前，检查
  README.md 添加的本地链接。
---

只读，不修改文件、不提交、不推送。
不联网、不发邮件。
1. 用下列命令看这次的修改。
git diff --no-ext-diff HEAD
2. 找出 README.md 添加的链接。
   从该文件所在的文件夹开始找，
   确认连到的文件在不在。
   只查项目内的本地文件。
3. 列出来源、链接目标与结果。
   缺文件就说清楚缺哪一个。
   没查到就说明原因。
   缺文件或漏查就别说通过。
```

**③ 自己加一行链接**

在 `README.md` 最后另起一行，粘贴这行，保存文件。

```markdown
[分享会讲义](handout.md)
```

在项目根目录运行这两行，留下结果。第一行看哪些文件有变，第二行看已跟踪的文件改了什么。

```sh
git status --short
git diff --no-ext-diff HEAD
```

**④ 让助手找出问题**

在练习项目开新对话。只让助手读取项目、运行上面两条 Git 命令，并用只读工具查看项目根目录下有没有 `handout.md`。做不到就停下来，自己照卡片查。

**为什么要另外找文件？** Git 可能忽略某些文件。清单上没看到，不代表文件不存在。如果助手只能用命令查，PowerShell 可用 `Test-Path -LiteralPath ./handout.md -PathType Leaf`，Bash 可用 `test -f ./handout.md`。文件存在时，前者显示 `True`，后者不显示文字，返回状态码 `0`。没有读取权限时，请它报告“无法确认”。

```text
请用 review-changes
检查我刚加的讲义链接。
只列出问题，不要修改文件或发送。
```

应该看到“`README.md` 连到 `handout.md`，但找不到这个文件”。只说“通过”就漏掉了问题。

从工具记录确认助手用了这张卡、查看了修改，也找过文件。再运行一次上面两行，前后结果要相同。新建的操作卡可能还没被 Git 跟踪，请自己打开对比内容。发现意外改动就停下来。

**⑤ 收好练习**　自己删除刚加的那一行。运行 `git diff HEAD -- README.md`，应该没有输出。操作卡可以留着。

到[自我检查](#a2-check)就能接着往下学。想练习把工作拆开，或把同一段提示词带到另一个助手，下面两题选做。

<a id="cli-7"></a>
### 动手练习 CLI-7：把大任务拆成看得见的小步骤

**先列计划，做完逐项核对。** 刚才只查一个链接。如果活动页和邀请函都有链接，怎么知道两份都查过？

<details markdown="1">
<summary>用两份文档试试看</summary>

沿用 CLI-6 的项目。确认里面没有 `handout.md`，再添加两份文本文件。遇到同名文件就停。`event.md` 和 `invite.md` 各粘贴刚才的讲义链接。保持只读，先粘贴这段话。

```text
请列出要查哪些文件、怎么查。
活动页是 event.md，
邀请函是 invite.md。
先给我计划，等我同意再查。
```

确认文件名后再粘贴下一段。这次要直接看两份文档，因为 Git 可能还没跟踪新文件。

```text
同意。请读这两份文档，
逐一确认讲义文件在不在。
每份列出文件名、结果和依据。
没查的请说明原因。别修改文件。
```

两份都应指出缺少 `handout.md`。自己对比文件，再移除这次添加的两份练习文件。若工作互相牵连，先交给同一个助手。可以分开做时，再看 [Stage 5.5 的分工例子](../../stages/05-claude-code-ecosystem.zh-Hans.md#55--subagentsclaude-code-原生-multi-agent-机制-2025-新功能)。
</details>

<a id="cli-8"></a>
### 动手练习 CLI-8：做一张 portable prompt 对照卡

**换助手，怎么少重写一次？** 可以带到别的工具用的提示词，叫 **可移植提示词（portable prompt）**。检查目标可以沿用，文件名和权限要重新确认。

<details markdown="1">
<summary>比较两个工具怎么查同一个链接</summary>

重做 CLI-6 的第 ③ 步。每次只开一个助手，先确认只读权限，再粘贴同一段话。

```text
任务：检查讲义链接。
范围：README.md 和它连到的
项目内文件。
限制：不修改文件、不联网。
完成：列出缺少的文件，
说明你怎么确认的。
```

记下工具版本、模型、规则文件名、操作卡位置、权限和费用。先核对文件有没有被改过，再换下一个助手。两边都应找到 `handout.md` 缺少文件。完成后照第 ⑤ 步还原。
</details>

## 🎯 精选 Projects

先找自己用的工具。星星是教材推荐度，跟 GitHub 的星数无关。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具与学习资源">
<table align="center">
<thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">来源</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">官方项目规则</th><td><div data-field="entry"><strong>Codex <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 哪份规则先读</div><div data-field="when"><strong>适用：</strong> 帮 Codex 写项目规则</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://learn.chatgpt.com/docs/agent-configuration/agents-md">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code <code>CLAUDE.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 什么该留给 Skill</div><div data-field="when"><strong>适用：</strong> 设置 Claude Code 的固定规则</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://code.claude.com/docs/en/memory">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Gemini CLI <code>GEMINI.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 哪些文件夹会套用规则</div><div data-field="when"><strong>适用：</strong> 替 Gemini CLI 补上项目说明</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://geminicli.com/docs/cli/gemini-md/">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>OpenCode <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 找不到规则时读哪个文件</div><div data-field="when"><strong>适用：</strong> 设置 OpenCode 的规则</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://opencode.ai/docs/instructions/">官方文档</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">官方 Skill 文档</th><td><div data-field="entry"><strong>Codex/ChatGPT Build skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> SKILL.md 放哪里、怎么写</div><div data-field="when"><strong>适用：</strong> 第一次用 Codex 做操作卡</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://learn.chatgpt.com/docs/build-skills">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎么启用和限制权限</div><div data-field="when"><strong>适用：</strong> 创建 Claude Code 操作卡</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://code.claude.com/docs/en/skills">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Gemini CLI Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 安装和启用时要同意什么</div><div data-field="when"><strong>适用：</strong> 管理 Gemini CLI 操作卡</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://geminicli.com/docs/cli/using-agent-skills/">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>OpenCode Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 卡片位置、字段和权限</div><div data-field="when"><strong>适用：</strong> 创建 OpenCode 操作卡</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://opencode.ai/docs/skills/">官方文档</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">标准和易读范例</th><td><div data-field="entry"><strong>Agent Skills specification</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 一张卡要有哪些字段</div><div data-field="when"><strong>适用：</strong> 想在别的工具沿用步骤</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://agentskills.io/specification">标准</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 官方插件怎么收录操作卡</div><div data-field="when"><strong>适用：</strong> 想分享自己的操作卡</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>skills</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 开发者怎么写短步骤</div><div data-field="when"><strong>适用：</strong> 比较不同写法</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/mattpocock/skills">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎么把工作拆成几张卡</div><div data-field="when"><strong>适用：</strong> 已经做过第一张卡</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">索引和提示词练习</th><td><div data-field="entry"><strong><code>awesome-claude-code</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 依用途找 Claude Code 资源</div><div data-field="when"><strong>适用：</strong> 想多看几个例子</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/hesreallyhim/awesome-claude-code">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>prompt-eng-interactive-tutorial</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 比较不同提示词的结果</div><div data-field="when"><strong>适用：</strong> 练习 CLI-8</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/anthropics/prompt-eng-interactive-tutorial">官方 GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">项目整理工具</th><td><div data-field="entry"><strong><code>repomix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 把项目整理成一份文件</div><div data-field="when"><strong>适用：</strong> 想让助手一次读几份文档</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/yamadashy/repomix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>openwiki</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 替项目创建可更新的说明页</div><div data-field="when"><strong>适用：</strong> 要在大项目里找数据</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/langchain-ai/openwiki">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>

选读 · [Elephant–Goldfish](https://github.com/google/elephant-goldfish-model) ⭐⭐⭐⭐（Apache-2.0）。一个助手写草稿，另一个只看草稿和引用数据，挑出没讲清楚的地方。你再决定怎么改。

<small>工具文档、项目与授权核对 · 2026-12-18 UTC</small>

<a id="-进入-a3-前的自我检查"></a>
<a id="a2-check"></a>

## ✅ 进入 Stage 5 前的自我检查

- [ ] 我能说出什么要每次提醒，什么只说一次，什么适合写成操作卡。
- [ ] 我试了两则通知。只有第二则有交稿时间，两次都没把分享会时间当成交稿时间。
- [ ] 我看到助手用了操作卡，找出缺少的讲义，文件也没被改过。
- [ ] 我知道换助手时要重查文件名、权限和启用方式。

前两项做到了，就能把规则用在下一则通知。做完四项，到 [Stage 5](../../stages/05-claude-code-ecosystem.zh-Hans.md#-进入条件与阅读路径) 读 5.1–5.4，看看助手怎么找到规则，再去 A3。想再试一次？回到 [CLI-5](#cli-5) 或 [CLI-6](#cli-6)。

<details markdown="1">
<summary>助手没照做，先查哪里？</summary>

- **没读到规则**　检查文件名和打开的文件夹，重新开始对话。规则太多时，把偶尔才用的步骤移到操作卡。
- **找不到操作卡**　先核对文件夹和 `SKILL.md` 的大小写。再看文件开头的 `name`（卡片名称）和 `description`（什么时候用）。按工具的官方说明启用。Claude Code 的旧项目里可能还有 `.claude/commands/`，这里用 Skill。
- **换助手就失效**　查新工具支持的字段和权限。若不能只读，改成自己逐项核对。
</details>

> **安全提醒**　文本规则挡不住误操作。先用工具限制权限。别放入密码、密钥或个人信息。用别人的 Skill 前，先看过它的内容和附带的程序。修改、提交、推送、部署或发送数据前，都要先取得同意。
