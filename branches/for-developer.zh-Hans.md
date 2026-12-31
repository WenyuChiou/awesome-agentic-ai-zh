# 开发者延伸路线（For Developers）

> [繁體中文](./for-developer.md) | **简体中文** | [English](./for-developer.en.md)

[← 回到主路线](../README.zh-Hans.md)

<!-- freshness: canonical=branches/for-developer.md; verified_on=2026-12-16; scope=coding-agents,tool-identity,permissions,sandboxing,project-status; max_age_days=90 -->

<a id="使用场景开发场景-ai-怎么帮"></a>
## 📌 这条路帮你做什么

新同事读到项目说明文件 `README.md` 里的安装步骤，问你“这一步做完，接下来呢？”你可以请编程助手找出没说清楚的地方。试着只改一句，让同事知道下一步怎么做，并确认命令都没变。

<a id="choose-your-route"></a>
### 接下来走哪一条？

先做这一页的第一个练习。想再往下学，照你要做的事挑一条。

<div class="reader-table-picker" align="center" markdown="1">

| 你想做的事 | 走哪一条 | 从这里开始 |
|:---|:---|:---|
| 请助手改程序、修错、写测试 | **路线 B** | [B1 想清楚](../tracks/cli/A1-cli-intro.zh-Hans.md) |
| 让助手照团队的规则做事 | **路线 B** | [B2 存规则](../tracks/cli/A2-cli-workflow.zh-Hans.md)，再到 [B、C 共用](../stages/harness-and-loop.zh-Hans.md) |
| 自己写一个 Agent 给别人用 | **路线 C** | [C1 工具与循环](../stages/03-tool-use-and-hello-agent.zh-Hans.md) |
| 只想先写好消息和文件 | **路线 A** | [A1 交代事情](../tracks/personal/A1-read-messages.zh-Hans.md) |

</div>

第一次用 AI 助手？读完 [Stage 0](../stages/00-foundations.zh-Hans.md)，就能先试路线 A。走路线 B、C，建议先读完[共用基础 Stage 0–3](../README.zh-Hans.md#共用基础stage-03)，约一周。

已经天天在用 Coding Agent？直接看[加一道检查](../stages/harness-and-loop.zh-Hans.md#harness)和 [B5 的结果核对方法](../tracks/cli/A3-cli-production.zh-Hans.md)。

## 🎯 学习目标

读完这一页、做完练习，试着回答四个问题。

1. 你选了哪个工具？在哪里使用它？
2. 你怎么限制它能读的文件、能执行的命令和能访问的网站？
3. 你怎么对比修改前后的差异、运行测试、亲自检查，再撤销错误的修改？
4. 代码质量、助手做过的事和上线后的运行记录，分别要怎么查？

<a id="coding-agents"></a>
## 🧩 八个核心词

- **IDE／Surface（集成开发环境／操作界面）**：你可以在 IDE 中写代码、找错误。Surface 指你在哪里操作助手，比如终端、编辑器或网页。能在 IDE 中使用，不代表它只能在 IDE 中工作。
- **Coding Agent／Harness（程序开发助手／执行架构）**：程序开发助手会读取文件、用工具改代码，再看运行结果。Harness 把模型、工具和规则连在一起。只开放读取权限时，助手就不能写入文件。两者常在同一产品中，但含义不同。
- **Provider／Router（供应商／路由器）**：供应商提供模型服务。路由器负责把请求转给合适的供应商。项目的文件权限要另外设置。
- **Model／Runtime（模型／运行环境）**：模型生成文字或代码。运行环境让模型在你的电脑或服务器上运行。装好运行环境，还得另外接入工具才能修改文件。
- **Sandbox（沙箱）**：限制程序能读写哪些文件、能否联网。先看运行环境是否真的启用限制。只在提示词里写“请勿改文件”，程序可能仍有写入权限。
- **Approval（人工批准）**：测试通过后，推送（push）、合并（merge）或部署（deploy）前，仍要先征得同意。
- **Diff／Rollback（差异／回滚）**：先看 Diff，确认哪些文件改了什么。需要回滚时，先确认会撤销哪些更改，再执行 Rollback。
- **Eval／Observability（评测／可观测性）**：用同一组案例评测结果。想知道哪一步出了错，就查执行轨迹、日志、费用和错误信息。

### 不要混淆 OpenCode、Pi、OpenRouter 与 Ollama

<div align="center" markdown="1">

| 名称 | 核心身份 | 白话说法 |
|:---|:---|:---|
| OpenCode | Coding Agent／Harness | 在代码项目中读取、修改并测试 |
| Pi | Coding Agent／Harness | 先用基本功能，再按需添加扩展 |
| OpenRouter | API Router | 把模型请求发送给 Provider；不会修改 repo |
| Ollama | Local Model Runtime | 在本机运行模型和 API；本身不是 Coding Agent |

</div>

**OpenCode／Pi 负责做事，OpenRouter 负责带路，Ollama 负责运行本地模型。**

<a id="code-review"></a>

<a id="first-exercise"></a>
## 🛠 第一个练习：完成一次可回滚的小改

**没有练习项目？** 可以先安装 [Git](https://git-scm.com/install/)，在新文件夹里创建 `README.md`，写两三句安装说明。接着在这个文件夹里依次运行 `git init`、`git add README.md`、`git commit -m "Start"`。如果出现 `Author identity unknown`，可以先[设置作者姓名和邮箱](../resources/first-python.zh-Hans.md#first-commit-author)，再运行一次 `git commit -m "Start"`。

选一个已用 Git 管理 `README.md` 的练习项目。在项目文件夹里运行 `git status --short`。如果列出任何文件，先换一份干净的练习项目。

从[下表](#推荐工具)挑一个助手。按 [B1 的方法](../tracks/cli/A1-cli-intro.zh-Hans.md#permission-modes)只打开这个文件夹，设为只读，再粘贴这段。

```text
先只读 README.md。
找一句容易误会的说明。
列出原句和建议改法，
保留原意和所有命令。
怎么检查？怎么还原？

等我明确同意才能写文件。
只改我同意的那一句。
改完列出差异。
不要暂存或提交。
不要 push、merge
或 deploy。
```

**人工确认。** 先看助手的**修改计划**（read-only plan）。同意的话，允许编辑后回复“好，只改刚才那一句”。想保留只读模式，也可以自己改。改完后，自己运行这三行。

```powershell
git status --short
git diff -- README.md
git diff --check
```

第一行应该只列出 `README.md`。第二行用来逐字比对，尤其要看命令有没有变。第三行检查多余的空白等格式问题。项目如果有文档测试（test），也跑一次。

想**还原**（rollback）？确认没人接着改过这句，再用编辑器把原句放回去，保存后再次运行第一行。这次应该没有输出。不要清空整个工作区。

<a id="推荐工具"></a><a id="tier-升级路径"></a>
## 📚 先选一个入口

<div class="reader-route-table" role="region" tabindex="0" aria-label="开发者入口比较">
<table align="center">
<thead>
<tr>
<th scope="col" align="left">想做什么</th>
<th scope="col" align="left">先看什么</th>
<th scope="col" align="left">为什么</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">学完整的权限与 sandbox 流程</td>
<td align="left"><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> Claude Code</a></td>
<td align="left">文档把权限、隔离与多种 Surface 分开说明</td>
</tr>
<tr>
<td align="left">使用 app、CLI、IDE 或 cloud 工作</td>
<td align="left"><a href="https://github.com/openai/codex"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt='' width="24" height="24" align="absmiddle" /> OpenAI Codex</a></td>
<td align="left">同一 Coding Agent 可从多个入口工作</td>
</tr>
<tr>
<td align="left">把 GitHub issue 交给云端的 Copilot</td>
<td align="left"><a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github"><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt='' width="24" height="24" align="absmiddle" /> GitHub Copilot in the cloud</a></td>
<td align="left">说得出在云端跑和在编辑器里跑差在哪里</td>
</tr>
<tr>
<td align="left">有个人 Google 账号，想先看计划再改文件</td>
<td align="left"><a href="https://antigravity.google/docs/getting-started/"><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt='' width="24" height="24" align="absmiddle" /> Google Antigravity</a></td>
<td align="left">可以切到计划模式：先读文件、列步骤，你同意才改</td>
</tr>
<tr>
<td align="left">使用开源、可替换 Provider 的工具</td>
<td align="left"><a href="https://github.com/anomalyco/opencode"><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt='' width="24" height="24" align="absmiddle" /> OpenCode</a></td>
<td align="left">分开理解 Coding Agent、Provider 与 Router</td>
</tr>
<tr>
<td align="left">从 IDE 开始并逐步批准</td>
<td align="left"><a href="https://github.com/cline/cline"><img class="aaz-brand-icon" src="../resources/ui/brands/cline.svg" alt='' width="24" height="24" align="absmiddle" /> Cline</a></td>
<td align="left">练习逐步批准工具、文件与浏览器操作</td>
</tr>
</tbody>
</table>
</div>

不要只问“哪个最强”。先问它能看到哪些文件、能运行哪些命令、是否可联网、谁批准高风险操作，以及失败时如何回滚。

<a id="必修阅读"></a>
## 📖 必读

阅读下面六份文档时，每次先找一个问题的答案。

1. [Claude Code permissions](https://code.claude.com/docs/en/permissions)：`allow`、`ask`、`deny` 各代表什么？
2. [OpenAI Codex agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security)：Sandbox、Approval 与网络控制如何协同？
3. [GitHub Copilot in the cloud](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github)：在云端跑和在编辑器里跑，差在哪里？
4. [Pi — Permissions & Containerization](https://github.com/earendil-works/pi#permissions--containerization)：没有内置 permission sandbox 时，责任落在哪里？
5. [OpenRouter provider selection](https://openrouter.ai/docs/guides/routing/provider-selection)：Router 如何选择 Provider？
6. [Ollama docs](https://docs.ollama.com/)：Local Model Runtime 提供什么，又不提供什么？

<a id="精选-projects"></a><a id="社群备注"></a>
## ⭐ 精选工具与项目
<small>工具身份、Surface、授权与 repository 状态于 2026-12-16 UTC 依据官方文档与 GitHub API 核查。Google Antigravity 于 2026-12-22 核查。推荐度是本学习地图的编辑评分，不是 GitHub stars 或性能排名。</small>

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="资源表（分类、用途与限制）">
<table align="center"><thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
<tbody><tr><th scope="rowgroup" rowspan="5" align="center" valign="middle" width="80">官方／商业 Coding Agents</th><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://code.claude.com/docs/en/overview">Claude Code</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身份：</strong> coding agent</div><div data-field="surface"><strong>主要 Surface：</strong> CLI／IDE／desktop／cloud</div><div data-field="use">学习 permission、sandbox、project rules 与完整 workflow</div></td><td><div data-field="status">商业；保留 permission prompt，从小 repo 开始</div></td></tr><tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/openai/codex">codex</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身份：</strong> coding agent</div><div data-field="surface"><strong>主要 Surface：</strong> app／CLI／IDE／cloud</div><div data-field="use">比较本机与远端的工作方式</div></td><td><div data-field="status">活跃；repo 代码为 Apache-2.0，app／cloud 依服务条款；不要关闭必要 Approval 或扩大 workspace 权限</div></td></tr><tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github">GitHub Copilot</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身份：</strong> coding agent／code assistant</div><div data-field="surface"><strong>主要 Surface：</strong> GitHub／IDE／CLI／app</div><div data-field="use">从 IDE 协作走到 issue、branch 与 PR</div></td><td><div data-field="status">商业；云端和编辑器里的权限不同，产出仍需人工 review</div></td></tr><tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://docs.grok.com/build">Grok Build（原 Cursor）</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身份：</strong> coding agent + AI editor</div><div data-field="surface"><strong>主要 Surface：</strong> IDE／CLI／cloud／SDK</div><div data-field="use">比较 editor、background agent 与其他 Surface</div></td><td><div data-field="status">商业；分别确认各 Surface 的权限与数据边界</div></td></tr><tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://antigravity.google/docs/getting-started/">Google Antigravity</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身份：</strong> coding agent</div><div data-field="surface"><strong>主要 Surface：</strong> app／IDE／CLI／cloud</div><div data-field="use">先看计划再改文件，也能让多个助手分工</div></td><td><div data-field="status">商业；CLI 和云端版默认可能不问就改文件，先查权限设置</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="6" align="center" valign="middle" width="80">开源 Coding Agents／Harnesses</th><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/anomalyco/opencode">opencode</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身份：</strong> coding agent／harness</div><div data-field="surface"><strong>主要 Surface：</strong> terminal／desktop</div><div data-field="use">切换 Provider 或兼容 endpoint</div></td><td><div data-field="status">活跃；MIT；<code>AGENTS.md</code> 优先，缺少时才用 <code>CLAUDE.md</code></div></td></tr><tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/pi.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/earendil-works/pi">pi</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身份：</strong> coding agent／harness</div><div data-field="surface"><strong>主要 Surface：</strong> terminal／SDK／RPC</div><div data-field="use">按需添加扩展（extensions）、技能（skills）和自定义流程</div></td><td><div data-field="status">活跃；MIT；没有内置 sandbox，需自行隔离</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/Aider-AI/aider">aider</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身份：</strong> coding agent／pair programmer</div><div data-field="surface"><strong>主要 Surface：</strong> CLI</div><div data-field="use">用 Git diff、commit 与 undo 管理小改</div></td><td><div data-field="status">可用，更新较慢。Apache-2.0。自动提交时仍要保留 Git hook 和人工审核</div></td></tr><tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/goose.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/aaif-goose/goose">goose</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身份：</strong> coding／general agent</div><div data-field="surface"><strong>主要 Surface：</strong> CLI／desktop／API</div><div data-field="use">连接 Providers、MCP 与 extensions</div></td><td><div data-field="status">活跃；Apache-2.0；先从低权限 extension 开始</div></td></tr><tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/cline.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/cline/cline">cline</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身份：</strong> coding agent</div><div data-field="surface"><strong>主要 Surface：</strong> IDE／CLI／SDK</div><div data-field="use">逐步批准工具、文件与 browser 操作</div></td><td><div data-field="status">活跃；Apache-2.0；IDE Surface 不是安全保证</div></td></tr><tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/openhands.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/OpenHands/OpenHands">OpenHands</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身份：</strong> software-development agent platform</div><div data-field="surface"><strong>主要 Surface：</strong> web／CLI／SDK／cloud</div><div data-field="use">在隔离环境中处理较完整的 issue</div></td><td><div data-field="status">活跃；MIT；任务越大越需要 checkpoint 与人工 review</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Workflow 支持</th><td><div data-field="entry"><strong><a href="https://github.com/obra/superpowers">superpowers</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身份：</strong> workflow collection</div><div data-field="surface"><strong>主要 Surface：</strong> agent plugin／skills</div><div data-field="use">参考 planning、TDD、debug 与 review 流程</div></td><td><div data-field="status">活跃；MIT；模板要配合你项目自己的检查关卡</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/yamadashy/repomix">repomix</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身份：</strong> repo context packer</div><div data-field="surface"><strong>主要 Surface：</strong> CLI／MCP</div><div data-field="use">整理一次性的 codebase context</div></td><td><div data-field="status">活跃；MIT；输出前排除 secrets 与不必要文件</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" width="80">维护／历史</th><td><div data-field="entry"><strong><a href="https://github.com/continuedev/continue">continue</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身份：</strong> coding agent</div><div data-field="surface"><strong>主要 Surface：</strong> CLI／VS Code／JetBrains</div><div data-field="use">阅读开源 editor-agent 集成的历史设计</div></td><td><div data-field="status">read-only；Apache-2.0；官方 2.0.0 是最后版本，不再积极维护</div></td></tr></tbody></table>
</div>

<a id="必练流程按使用频率"></a><a id="3-个具体-workflow-recipe"></a>
## 🧪 更多开发用法

<details markdown="1"><summary>从每日小改走到团队 workflow</summary>

<a id="每日开发"></a>**每日开发**

`plan → 人工批准 → 小改 → diff → test → review → commit`。每一步都能停下来，才容易找到错在哪里。

<a id="pr-review"></a>**PR review**

助手说有问题时，可以请它指出问题在哪个文件、哪里不符合预期、怎么复现，以及该补哪个测试。还没查到证据，先别只凭猜测挡下 PR。

<a id="ci"></a>**CI**

让助手参与自动检查（CI）时，建议固定输入，使用只读令牌（token），只开放必要的项目权限。Issue、PR 和网页上的文字都当作数据，不能直接当命令执行。发布、合并或使用机密数据都要另外批准。

<a id="批量重构"></a>**批量重构**

可以先运行测试，记下原来的结果。接着一次改一个模块，每改完一批就看差异（Diff）、保存进度（Checkpoint），再确认能回到上一版（Rollback）。
</details>

## 🙋 时间、费用与常见问题

<details markdown="1"><summary>⏱ 时间、环境、费用与 secret 边界</summary>

第一个练习约需 20–40 分钟。可以用练习项目或新分支。先看 `git status`，避免覆盖同事或其他工具正在修改的文件。

- API 密钥可以保存在环境变量或工具提供的安全存储空间里。提示词、README 和 Git 提交记录里都不该出现密钥。
- 先关闭不需要的网络、外部目录与 shell 权限。
- 费用随 Model、Provider、输入量和重试次数变化；不要保存固定的单次价格猜测。
- 沙箱（Sandbox）可以限制程序能读写哪些文件。再检查它能连接哪些服务、能用谁的账号和凭证，以及哪些操作要等人批准。
</details>

<a id="常见踩坑anti-patterns"></a>
<details markdown="1">
<summary>🧯 常见错误、替代方案与 rollback</summary>

<div align="center" markdown="1">

| 问题 | 改成什么 |
|:---|:---|
| 看到 IDE 界面就以为工具只能在 IDE 用 | 分开看核心身份与所有 Surface |
| 把 OpenRouter、Ollama、OpenCode 当同一类 | Router、Runtime、Coding Agent 分开选 |
| 工具说 Test 绿就直接接受 | 自己读 Diff、确认覆盖需求，再人工批准 |
| 用固定行数判断安全 | 看范围、可测性、可回滚性与 Diff 是否可读 |
| Aider 自动 commit 就跳过 hook | 启用 repo 所需的 verify／hook，再走正常 review gate |
| 多个工具同时改同一文件 | 分清 ownership，使用独立 worktree，最后人工整合 |

</div>

撤销修改前，先用 `git status` 查看变动文件，再检查差异（Diff）。只撤销你自己确认过的修改，别动到别人的工作。

</details>

<a id="也适用其他分支"></a>
## ✅ 完成检查与下一站
- [ ] 我能说出 Coding Agent／Harness、Router 与 Local Model Runtime 的区别。
- [ ] 助手先提出改法，等我同意才改那一句。
- [ ] 我检查过修改前后的差异，也跑过格式检查。
- [ ] 我能只还原这一句。助手没有推送、合并或部署。

**下一站，挑一个。**

- 每次都要重讲规则：到 [B2](../tracks/cli/A2-cli-workflow.zh-Hans.md) 存规则、做 Skill。
- 想接数据库或文件：到 [B3](../stages/05-claude-code-ecosystem.zh-Hans.md)，先练只读的连接。
- 怕它改坏却没人发现：到 [B、C 共用](../stages/harness-and-loop.zh-Hans.md#harness)，加存档前检查，再[请另一个助手挑错](../stages/review-and-trim.zh-Hans.md#review)。
- 自己做的 Agent 要给别人用：到 [C4](../stages/07-multi-agent-production.zh-Hans.md) 做评测、记录和恢复。
- 还在挑工具：看 [CLI 助手指南](../resources/cli-agents-guide.zh-Hans.md)。
