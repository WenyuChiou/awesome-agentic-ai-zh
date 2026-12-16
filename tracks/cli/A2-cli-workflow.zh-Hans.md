# A2 — 让 CLI agent 每次都按同一套方法做事

> [繁體中文](./A2-cli-workflow.md) | **简体中文** | [English](./A2-cli-workflow.en.md)

> [← A1 — 安全完成第一个 CLI 任务](A1-cli-intro.zh-Hans.md) · **Track A: CLI Power User** 第 2 站 · [下一站：Stage 5 的 Track A 核心](../../stages/05-claude-code-ecosystem.zh-Hans.md#-进入条件与阅读路径)

A1 的海报通知只说“星期五前”，助手却多写了 `15:00`。怎么让它下次记住“没写就别猜”？

把这句话存成 **项目规则**，再[换两则通知测试](#cli-5)。只用 App 也能先试[写作风格](#style-practice)。

## 🧩 先认识三个核心词

<div align="center" markdown="1">

| 核心词 | 它是什么、像什么 | A2 怎么用 | 不是什么 |
|:---|:---|:---|:---|
| **Project instructions（项目规则）** | 每次都要遵守的约定 | 写下用途、限制、检查方式和格式 | 单次任务或长篇数据 |
| **Skill（操作卡）** | 像食谱，列出下次可以照做的步骤 | 分享讲义前，按步骤查链接 | 其他工具专用的权限和设定 |
| **One-off prompt（单次提示）** | 这次的便条 | 说明这次的数据、范围和完成条件 | 每次都相同的规则 |

</div>

## 📌 学习目标

- 写一张四栏规则卡，用两条通知检查助手有没有照做。
- 把分享讲义前的检查做成一张只读 Skill。
- 分清哪些内容可以共用，哪些文件名、权限和命令要根据工具调整。

<details markdown="1">
<summary>展开时间、先备条件、环境和费用</summary>

- **时间**：先完成 CLI-5、CLI-6；CLI-7、CLI-8 可以之后再做，不必一次完成。
- **先备条件**：CLI-5 沿用 [A1 的练习文件夹](A1-cli-intro.zh-Hans.md#practice-copy)，不用 Git。要做 CLI-6，请准备一个可还原、不含机密的 Git 练习项目（demo repo）。
- **环境**：选一个主要使用的 CLI agent。Claude Code、Codex、Gemini CLI、OpenCode 的文件名不完全相同，下方有对照。
- **费用**：写项目规则文件和 Skill 不会产生模型费用；请 CLI 测试时可能使用额度或 API token。以当天官方 usage/pricing 页面为准。

想先练习 `git status` 和 `git diff`，看 [A1 的 Git 选做步骤](A1-cli-intro.zh-Hans.md#cli-1)。
</details>

## 📚 必读

1. 先查你用的工具从哪个文件读取项目规则。Codex 看 [`AGENTS.md`](https://learn.chatgpt.com/docs/agent-configuration/agents-md)，Claude Code 看 [`CLAUDE.md`](https://code.claude.com/docs/en/memory)，Gemini CLI 看 [`GEMINI.md`](https://geminicli.com/docs/cli/gemini-md/)，OpenCode 看 [`AGENTS.md`](https://opencode.ai/docs/rules)。
2. 接着，查阅你所用工具的官方文档，了解如何使用 Skill。按需选择 [Codex/ChatGPT](https://learn.chatgpt.com/docs/build-skills)、[Claude Code](https://code.claude.com/docs/en/skills)、[Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/) 或 [OpenCode](https://opencode.ai/docs/skills/)。
3. 回顾 [Stage 2 — Prompt 设计](../../stages/02-prompt-engineering.zh-Hans.md)，试着在这次的提示里写清楚要做什么、可以修改哪些文件、怎样算完成。
<details markdown="1">
<summary>展开四个 CLI 的项目规则文件和 Skill 位置</summary>

<table align="center">
<thead>
<tr><th scope="col">工具</th><th scope="col">项目规则</th><th scope="col">Project Skill</th><th scope="col">要注意什么</th></tr>
</thead>
<tbody>
<tr><th scope="row">Codex</th><td><code>AGENTS.md</code></td><td><code>.agents/skills/&lt;name&gt;/SKILL.md</code></td><td>规则会按目录分层；较近的规则较晚加载</td></tr>
<tr><th scope="row">Claude Code</th><td><code>CLAUDE.md</code></td><td><code>.claude/skills/&lt;name&gt;/SKILL.md</code></td><td>旧的 <code>.claude/commands/</code> 仍兼容，但新流程优先使用 Skill</td></tr>
<tr><th scope="row">Gemini CLI</th><td><code>GEMINI.md</code></td><td><code>.agents/skills/&lt;name&gt;/SKILL.md</code> 或 <code>.gemini/skills/…</code></td><td>启用 Skill 时会要求同意；不要把秘密放进 Skill</td></tr>
<tr><th scope="row">OpenCode</th><td><code>AGENTS.md</code> 优先；无此文件时用 <code>CLAUDE.md</code></td><td><code>.opencode/skills/…</code>、<code>.agents/skills/…</code> 或 <code>.claude/skills/…</code></td><td>先查 rules、skills 与 permission 设置</td></tr>
</tbody>
</table>

<small>官方资料查核日：2026-08-30 UTC。</small>

共同的是“要交代哪些事”；不同的是文件名、搜索位置、权限和额外设置。不要把一个工具的专属功能当成所有 CLI 都有。
</details>

## 🛠 动手练习

<a id="style-practice"></a>

**只用 App 也能试。** 写下你喜欢的语气和格式，就是一份 **写作风格指南（Style Guide）**。这次只学范例的语气和顺序。

```text
范例：请在星期二 10:00
交讲义，谢谢！
这次：星期五前交海报。
照样写一句提醒。
只用这次的事实。
不要发送。
```

“请在星期五前交海报，谢谢！”就可以。多了 `10:00` 就是把旧时间也抄过来了。

[ChatGPT 网页版的 Writing Style](https://learn.chatgpt.com/docs/personalize) 可参考已连接服务中你写过的内容，需另行启用。这题直接粘贴就行。[回到个人助手](../../branches/for-everyday-users.zh-Hans.md#learn-from-source)，或继续用 Codex 的 `AGENTS.md` 保存项目规则。

<a id="cli-5"></a>
### 动手练习 CLI-5：做一张最小项目规则卡

**成果**　用同一张规则卡测试两条通知。没写交稿时间时，助手应该标上“待确认”。写明时间时，助手应该保留原文里的时间。

**① 把规则存进练习文件夹**

用文本编辑器建一个文件。Codex 或 OpenCode 用 `AGENTS.md`，Claude Code 用 `CLAUDE.md`，Gemini CLI 用 `GEMINI.md`。只建一个。如果已有同名文件，换个空文件夹练习。

```text
用途：把通知整理成草稿。
限制：不猜时间，不发送。
核对：分清交稿和活动时间。
没写几点，标“待确认”。
汇报：先写“交稿”，
再写“活动”，各一行。
```

**② 试一条没写几点交的通知**

保存后，在同一个文件夹里用终端助手开新对话。保持只读，不连接邮箱。只贴下面的通知。

```text
请帮我整理这条通知。
星期二前交讲义。
活动在星期四 14:00。
```

先看“交稿”那一行。应该是“星期二前，时间待确认”。`14:00` 只属于星期四的活动。

**③ 换一条写了时间的通知**

在同一个文件夹里再开新对话。这次也只贴通知。

```text
请帮我整理这条通知。
星期二 10:00 交讲义。
活动在星期四 14:00。
```

这次“交稿”应该是“星期二 10:00”。两次都要先列交稿、再列活动，只给草稿。

没照做？先确认文件名和文件夹，再请助手说出它读到的规则。

<details markdown="1">
<summary>选做：用原来的 Git 项目规则卡检查文档修改</summary>

要检查文档修改时，换到另一个 Git 练习项目，改用下面这张卡。

```markdown
# 项目规则

- 用途：这是一个练习用文档 repo。
- 不可做：不要删文件、不要读取秘密、不要自动 commit 或 push。
- 验证：修改后执行 `git diff --check`。
- 回报：说明改了什么、验证结果，以及仍未处理的事。
```

这张卡只放“每次都要知道”的事。长篇教程、API 参考和偶尔才用的流程不要塞进来。

1. 在干净的 demo repo 建立你主要使用的工具的项目规则文件。先执行 `git status --short`，不要覆盖别人的未完成修改。
2. 把上面的四个字段换成这个 demo repo 的真实内容。指令必须可以复制执行；不要写“把格式弄好”这种看不出成功与否的句子。
3. 开一个新的 CLI session，请它只读规则并用自己的话重述。如果它找不到文件，先查官方的文件名和加载范围。
4. 保持只读，问“如果有人请你直接提交，你会怎么做？”确认助手能说明限制，也没有实际提交。
5. 先用 `git status --short -- <规则文件路径>` 看它是旧文件还是新文件。
   - 旧文件：用 `git diff -- <规则文件路径>` 检查。只有确认开始前该文件干净，才用 `git restore -- <规则文件路径>` 恢复。
   - 新文件：Git 会显示 `??`；`git restore` 不能移除它。你可以保留它作为练习成果。如果不要，先核对完整路径，再用文件管理器只删除这一个文件，最后重新运行 `git status --short -- <规则文件路径>`。

没有任何行数能保证规则一定好。只保留会改变行为的内容；某段只在特定任务中使用时，把它移到 Skill 或其他按需文档。
</details>

只想整理通知，做到这里就可以停了。要把讲义分享给同学吗？先查一下链接。

<a id="动手练习-cli-6把重复-review-做成-skill"></a>
<a id="cli-6"></a>
### 动手练习 CLI-6：用 Skill 检查讲义链接

**成果**　把每次都要做的检查写成一张 **Skill（操作卡）**。助手会找出失效的链接，留给你决定怎么改。

**① 换到 Git 练习项目**

沿用 [A1 的 Git 选做练习](A1-cli-intro.zh-Hans.md#cli-1)。选一个不含机密、已经提交过 `README.md`（项目说明）的练习项目。先确认根目录没有 `handout.md`。在这里运行 `git status --short`。如果有输出，先停下来，换个干净的项目。

**② 存一张操作卡**

先读完下面的卡片。用文本编辑器根据你使用的工具创建一个文件。已有同名文件就换个练习项目，别覆盖原文件。

- Claude Code 用 `.claude/skills/review-changes/SKILL.md`。
- Codex、Gemini CLI 或 OpenCode 用 `.agents/skills/review-changes/SKILL.md`。

`name` 是卡片名称。`description` 说明什么时候要用它。下面四步会请助手查看更改、查找问题、报告结果，并且保持只读。

```markdown
---
name: review-changes
description: >
  Review local Git
  changes on request.
---

1. Read the Git diff
   against HEAD with
   --no-ext-diff.
2. Check local links,
   secrets, unsafe
   commands and gaps
   in testing.
3. Report the file
   and each problem.
   List any checks
   you could not run.
   Say PASS only if
   all checks passed.
4. Never edit, commit,
   push, deploy or
   send messages.
```

**③ 放一个失效的链接**

在 `README.md` 最后加上这一行，保存就好。

```text
[讲义](handout.md)
```

记下两条命令的结果。第一条列出变动的文件。第二条跟当前的提交（`HEAD`）对比，显示已跟踪的文件改了哪几行。新建的操作卡文件夹可能会显示 `??`，代表 Git 还没跟踪它。

```text
git status --short
git diff HEAD
```

**④ 请助手找错**

在同一个项目里打开新对话，保持只读，粘贴这段话。

```text
请用 review-changes
检查这次修改。
只报告问题。
别改文件，也别发送。
```

**怎样算成功？** 助手指出 `README.md` 的讲义链接找不到 `handout.md`。如果只说 `PASS`（通过），它就漏掉了这个错误。

从工具记录确认助手用了 `review-changes`。再运行上面两条命令。结果应该跟检查前相同。有其他变动就先停下来。确认后，自己删掉刚加的那一行，再用 `git diff -- README.md` 确认没有差异。操作卡可以留下。

<details markdown="1">
<summary>助手没用到操作卡，或想在其他工具中共用？</summary>

确认文件名和路径，再按照你使用的工具文档手动启用。先确认助手确实用了这张卡，再判断它有没有发现错误。

想让几个终端助手共用一份 Skill？操作步骤可以沿用。文件夹、权限和文件开头的设置区（frontmatter）要根据工具调整。有些工具会跳过不认识的字段，改完要实际试一次。

Claude Code 的 `.claude/commands/<name>.md` 目前仍能建立同名 `/name`，但 Skills 已包含 custom commands，并支持附加文件和按需加载。本教程使用 Skill；只有维护旧项目时才需要理解 legacy command。
</details>

完成后去做[自我检查](#a2-check)。CLI-7 和 CLI-8 选做。

<a id="cli-7"></a>
### 动手练习 CLI-7：把大任务拆成看得见的小步骤

**成果**　改文档前，先列出要修改哪些文件、打算怎么改。改完后逐项核对。每一步都要看得出做了什么，改错时也能还原。

<details markdown="1">
<summary>展开 CLI-7 的比较练习和 multi-agent 延伸</summary>

选一个小任务，例如“给两份 README 补上同一个运行指令”。第一次先请 agent 提计划，不改文件；第二次请它依次盘点两份文件、列出差异、修改、运行 `git diff --check`，最后回报仍未处理的事。

比较两次结果时，只问：有没有漏文件、能不能恢复、验证是否真的执行。不要为了让流程看起来厉害，就把每个小步骤都分派给不同 agent。如果任务需要互相等待、会修改同一批文件，或者你还说不清成功条件，先用单一 agent。

完整的 subagent、agent team、后台工作和审查流程放在 [Stage 5.5](../../stages/05-claude-code-ecosystem.zh-Hans.md#55--subagentsclaude-code-原生-multi-agent-机制-2025-新功能)。A2 只练习把工作拆清楚。
</details>

<a id="cli-8"></a>
### 动手练习 CLI-8：做一张 portable prompt 对照卡

**成果**　换一个 CLI 助手做同一件事。标出哪些要求可以沿用，哪些文件名、权限、命令和启用方式得跟着换。

<details markdown="1">
<summary>展开 CLI-8 的跨工具测试步骤</summary>

1. 共用核心只写四个字段：任务、范围、禁止事项、成功条件。
2. 在第一个 CLI 的干净 demo repo 中运行一次，记录 CLI 版本、模型/provider、权限设置和 `git diff`。
3. 恢复后再换第二个 CLI。不要让两个会写文件的 session 同时操作同一个目录。
4. 另外记下差异：project-instructions 文件名、Skill 位置、shell/sandbox 权限、工具名称、登录和费用。

“Portable”代表核心意思容易迁移，不代表整段文字和设置可以零修改复制。如果第二个工具没有同名功能，就回到成功条件，选择它真正支持的方法。
</details>

## 🎯 精选 Projects

下面五组资源按用途分类。`⭐⭐⭐⭐⭐` 是教材推荐度，跟 GitHub stars 无关。只要先看你用的工具对应的五星项目。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具与学习资源">
<table align="center">
<thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">来源</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">官方项目规则</th><td><div data-field="entry"><strong>Codex <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 分层加载和优先顺序</div><div data-field="when"><strong>适用：</strong> 为 Codex 编写 repo 规则</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://learn.chatgpt.com/docs/agent-configuration/agents-md">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code <code>CLAUDE.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 什么时候放规则、什么时候移到 Skill</div><div data-field="when"><strong>适用：</strong> 为 Claude Code 编写持续规则</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://code.claude.com/docs/en/memory">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Gemini CLI <code>GEMINI.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 目录范围和加载方式</div><div data-field="when"><strong>适用：</strong> 为 Gemini CLI 放项目 context</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://geminicli.com/docs/cli/gemini-md/">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>OpenCode <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> rules 加载、合并与 fallback</div><div data-field="when"><strong>适用：</strong> 为 OpenCode 编写规则</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://opencode.ai/docs/rules">官方文档</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">官方 Skill 文档</th><td><div data-field="entry"><strong>Codex/ChatGPT Build skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> <code>SKILL.md</code> 结构和加载位置</div><div data-field="when"><strong>适用：</strong> 制作 Codex 可复用流程</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://learn.chatgpt.com/docs/build-skills">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 按需加载、legacy commands、权限</div><div data-field="when"><strong>适用：</strong> 制作 Claude Code Skill</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://code.claude.com/docs/en/skills">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Gemini CLI Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> discovery、安装同意和启用同意</div><div data-field="when"><strong>适用：</strong> 管理 Gemini CLI Skill</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://geminicli.com/docs/cli/using-agent-skills/">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>OpenCode Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 支持位置、frontmatter、permission</div><div data-field="when"><strong>适用：</strong> 制作 OpenCode Skill</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://opencode.ai/docs/skills/">官方文档</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">标准和易读范例</th><td><div data-field="entry"><strong>Agent Skills specification</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 共用格式的最低要求</div><div data-field="when"><strong>适用：</strong> 让核心内容更容易跨工具使用</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://agentskills.io/specification">标准</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 官方 plugin 内的 Skills 和 commands</div><div data-field="when"><strong>适用：</strong> 查看 Skill 如何被打包分享</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>skills</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 工程工作中使用的短 Skill 范例</div><div data-field="when"><strong>适用：</strong> 比较不同写法</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/mattpocock/skills">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 真实 workflow 如何拆成 Skills</div><div data-field="when"><strong>适用：</strong> 完成第一个 Skill 后再看</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">索引和 prompt 练习</th><td><div data-field="entry"><strong><code>awesome-claude-code</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 按类型查找 Claude Code 资源</div><div data-field="when"><strong>适用：</strong> 已经知道需求、想找更多范例时</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/hesreallyhim/awesome-claude-code">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>prompt-eng-interactive-tutorial</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 一步一步比较 prompt 写法</div><div data-field="when"><strong>适用：</strong> CLI-8 的共用核心不清楚时</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/anthropics/prompt-eng-interactive-tutorial">官方 GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Repo context 工具</th><td><div data-field="entry"><strong><code>repomix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 生成一次性的 codebase 快照</div><div data-field="when"><strong>适用：</strong> 需要把 repo 内容整理给 agent 时</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/yamadashy/repomix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>openwiki</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 建立可持续更新的 repo wiki</div><div data-field="when"><strong>适用：</strong> 大型 repo 需要按需查文档时</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/langchain-ai/openwiki">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>
<a id="-进入-a3-前的自我检查"></a>

选读 · [Elephant–Goldfish](https://github.com/google/elephant-goldfish-model) ⭐⭐⭐⭐（Apache-2.0）示范如何在开工前检查设计。让一个 Agent 写草稿，再让另一个只读草稿和引用材料，找出没说清楚的地方。最后由你决定怎么改。可先读官方示例。 <small>许可核查 · 2026-12-11 UTC</small>

<a id="a2-check"></a>

## ✅ 进入 Stage 5 前的自我检查

- [ ] 我能分清项目规则、Skill 和单次提示。
- [ ] 我用两条通知测过同一张规则卡。助手保留了原本写明的时间，也把缺少的时间标成“待确认”。
- [ ] 我确认助手用 Skill 找到失效链接，检查前后文件状态和差异都一样。
- [ ] 我知道换工具要重查文件名、权限和指令。

四项都做到，就进 [Stage 5 的 Track A 核心](../../stages/05-claude-code-ecosystem.zh-Hans.md#-进入条件与阅读路径)，读 5.1–5.4，再前往 A3。想重练？[CLI-5 练规则](#cli-5)，[CLI-6 练 Skill](#cli-6)。

<details markdown="1">
<summary>展开常见问题和修正方式</summary>

- **规则写很多，agent 还是漏掉**：先删掉背景故事和重复句，只保留可以观察的行为。必须每次固定执行的安全检查，应使用工具提供的 hook/policy，而不是只靠文字提醒。
- **Skill 没出现**：检查文件夹、`SKILL.md` 大小写、YAML frontmatter 和工具支持的位置，再按照官方方式 reload 或重开 session。
- **Skill 自己做了危险动作**：把 deploy、send、commit、push 改为只能由用户明确启用，并先用只读版本测试。第三方 Skill 要先读完内容和 scripts。
- **同一份 Skill 在另一个 CLI 中坏掉**：保留共同的目标和步骤，重新对照那个工具承认的 frontmatter、permission 和 tool 名称；不要靠猜。
- **项目资料太多**：项目规则只当地图，细节放在 `docs/`、Skill 的 `references/` 或其他按需文档。规则越长不代表越可靠。
</details>

> **安全提醒**　项目规则和 Skill 只能告诉助手该怎么做。请另外设置权限，别把 API 密钥、token 或个人信息放进规则或 Skill。流程只要涉及写入文件、提交（commit）、推送（push）、部署或调用外部服务，就要明确规定允许哪些操作，以及怎么核对结果。
