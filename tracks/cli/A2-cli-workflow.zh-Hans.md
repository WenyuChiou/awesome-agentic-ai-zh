# A2 — 换一则通知，还要重讲一次吗？

<a id="a2--让-cli-agent-每次都按同一套方法做事"></a>

> [繁體中文](./A2-cli-workflow.md) | **简体中文** | [English](./A2-cli-workflow.en.md)

> [← A1 改一行，再还原](A1-cli-intro.zh-Hans.md) · **路线 A · 使用现成的助手** 第 2 站 · [下一站：Stage 5 的 Track A 核心](../../stages/05-claude-code-ecosystem.zh-Hans.md#-进入条件与阅读路径)

<!-- freshness: canonical=tracks/cli/A2-cli-workflow.md; verified_on=2026-12-18; scope=cli-tools,skills,permissions,maintenance; max_age_days=90 -->

上次，小安只说星期五前交海报草稿。这次通知里还写了“星期六下午两点发表”。如果助手把两点也填进交件那一行，该怎么办？

把“交件和活动分开写”保存下来，换一则通知试试。只用手机也能[直接试两则通知](#cli-5)。已经会存规则，想请助手查文件？[从讲义链接开始](#cli-6)。

## 📌 学习目标

- 分清楚哪些要求只说一次，哪些值得留下来。
- 指出通知里没写的时间，确认助手没有猜。
- 用同一条规则整理两则通知，核对哪个时间变了。
- 如果用终端，再试着让助手找出讲义链接打不开的原因。

<details markdown="1">
<summary>时间、准备和费用</summary>

先整理通知，有空再检查讲义。存文本文件不用付模型费。每次请助手做事都可能扣额度，一次对话也可能用到模型好几次。先查你的套餐，给整章设个上限，用完就停。

第一次用 Git？请看[讲义练习](#cli-6)的第一步。
</details>

## 🧩 先认识三个核心词

- **One-off prompt（单次提示）** 只用于当前任务，例如“这次只整理海报通知”。
- **Project instructions（项目规则）** 把每次都要遵守的要求存在项目里，例如“交件和活动各写一行”。
- **Skill（操作卡）** 像菜谱，需要时才拿出来用。找链接、查文件、列出问题，这一连串步骤叫**工作流程（Workflow）**。

## 📚 必读

只用聊天 App，回看 [Stage 2 怎么写清楚要求](../../stages/02-prompt-engineering.zh-Hans.md)。想把规则或操作卡保存为文件，再看你用的工具。这里的 **命令行界面（Command-Line Interface，CLI）** 就是在终端输入命令的操作方式。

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
<a id="动手练习-cli-5做一张最小项目规则卡"></a>
<a id="cli-5用同一条规则整理两则通知"></a>
### CLI-5：整理两则通知

**① 保存这段话。** 用聊天 App 就把它保存在笔记里。每次开新对话，把它和一则通知一起粘贴。不用连邮箱。

```text
用途：把通知写成草稿。
第一行写交件。
第二行写活动。
保留日期和时间。
没写几点就标
“时间待确认”。
核对：逐项比对原文的
日期和时间。
只回复，不要发送。
```

<details markdown="1">
<summary>用终端的话，怎么让助手自己读规则？</summary>

在 [A1 的练习文件夹](A1-cli-intro.zh-Hans.md#practice-copy)只存一份规则。Codex 或 OpenCode 用 `AGENTS.md`，Claude Code 用 `CLAUDE.md`，Gemini CLI 用 `GEMINI.md`。如果已有同名文件，先看是不是上次存的规则。内容相同就沿用，否则另开空文件夹，保留原文件。

从练习文件夹开新对话，[设成只读](A1-cli-intro.zh-Hans.md#permission-modes)，只粘贴通知。再查工具记录，看它读了哪份规则。如果没办法限制权限，就用上面的聊天方式。

</details>

**② 试第一则。** 小安没说几点交海报。

```text
请帮我整理这则通知。
海报草稿
星期五前交。
分享会在星期六 14:00。
```

交件那行应该写“星期五前，时间待确认”。星期六 `14:00` 只出现在分享会那行。

**③ 开新对话。** 规则照旧，这次只改交件时间。

```text
请帮我整理这则通知。
海报草稿
星期五 10:00 交。
分享会在星期六 14:00。
```

现在交件是星期五 `10:00`。分享会还是星期六 `14:00`。如果两行都变了，回头看看助手把哪个时间放错了。

**只用聊天 App，做到这里就可以了。** 你可以[检查成果](#a2-check)，或[试着让提醒更像自己写的](#style-practice)。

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

<a id="动手练习-cli-6把重复-review-做成-skill"></a>
<a id="cli-6"></a>
### 动手练习 CLI-6：用 Skill 检查讲义链接

海报交了，小安想把讲义分享给同学。万一链接指向的文件根本没放进去呢？这次把检查步骤保存为操作卡，请助手找出缺少的文件，留给你处理。

**① 准备一个可以放心练习的文件夹**

另开一个练习项目，用 **Git** 记下文件版本。最上层要有已提交的说明文件 `README.md`，先别放讲义 `handout.md`。输入 `git status --short`，应该没有输出。

<details markdown="1">
<summary>只有 A1 的文字副本？先创建 Git 练习项目</summary>

先在终端输入 `git --version`。没看到版本号，就先[查看 Git 安装说明](https://git-scm.com/downloads) 再试一次。

在其他项目外新建一个空文件夹。用文本编辑器把 `Demo` 存为 `README.md`。别让文件名多出 `.txt`。在这个文件夹里打开终端，逐行运行。Git 会记下第一版，之后才能对比你改了哪里。

```sh
git init
git add -- README.md
git commit -m "Add guide"
git status --short
```

提交成功、最后一行没有输出，就能继续。Git 问你是谁？按 [姓名和邮箱设置](../../resources/first-python.zh-Hans.md#first-commit-author)操作，再重试最后两行。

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

找到缺少的文件了吗？[到 Stage 5 看看同学能不能照着讲义做](../../stages/05-claude-code-ecosystem.zh-Hans.md#handout-check)。下面的练习选做。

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

还没做过讲义练习？先到 [CLI-6](#cli-6) 创建独立的练习项目。

<details markdown="1">
<summary>比较两个工具怎么查同一个链接</summary>

重做 CLI-6 的第 ③ 步。每次只开一个助手，先[确认只读权限](A1-cli-intro.zh-Hans.md#permission-modes)，再粘贴同一段话。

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

<a id="style-practice"></a>
### 选做：让提醒更像自己写的

如果要把提醒写给同学，可以学旧消息里的“请”和“谢谢”，但时间要看这次的通知。

```text
以前我这样写：
请在星期二 10:00
交讲义，谢谢！

小安这次说：
星期五前交海报草稿。

用我的语气写一句提醒。
只用新消息，先别发送。
```

“请在星期五前交海报草稿，谢谢！”就可以。星期二 `10:00` 是上次交讲义的时间。

把“用‘请’开头，‘谢谢’收尾”记成**写作风格指南（Style Guide）**，下次就能再用。也可以看看 [ChatGPT 的写作风格设置](https://learn.chatgpt.com/docs/personalize)。[回个人助手练习](../../branches/for-everyday-users.zh-Hans.md#learn-from-source) · [回两则通知](#cli-5)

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

- [ ] 我能分清楚一次性的要求、每次用的规则和需要时才用的操作卡。
- [ ] 第一则交件时间待确认，第二则是星期五 `10:00`。两次分享会都是星期六 `14:00`。

**如果也做了讲义练习**

- [ ] 我确认助手用了操作卡，找出缺少的 `handout.md`，也没改到文件。
- [ ] 换助手时，我知道要重查文件名、权限和启用方式。

整理通知可以停在前两项。做完讲义练习，再到 [Stage 5](../../stages/05-claude-code-ecosystem.zh-Hans.md#handout-check) 看小安补上讲义后，同学还遇到了什么问题。跟着路线 A 读完 5.1–5.4，再到 A3。

<details markdown="1">
<summary>助手没照做，先查哪里？</summary>

- **没读到规则**　检查文件名和打开的文件夹，重新开始对话。规则太多时，把偶尔才用的步骤移到操作卡。
- **找不到操作卡**　先核对文件夹和 `SKILL.md` 的大小写。再看文件开头的 `name`（卡片名称）和 `description`（什么时候用）。按工具的官方说明启用。Claude Code 的旧项目里可能还有 `.claude/commands/`，这里用 Skill。
- **换助手就失效**　查新工具支持的字段和权限。若不能只读，改成自己逐项核对。
</details>

> **安全提醒**　文本规则挡不住误操作。先用工具限制权限。别放入密码、密钥或个人信息。用别人的 Skill 前，先看过它的内容和附带的程序。修改、提交、推送、部署或发送数据前，都要先取得同意。
