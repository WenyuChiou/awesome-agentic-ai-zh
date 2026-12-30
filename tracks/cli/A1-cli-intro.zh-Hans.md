# B1 — 第一次用 Coding Agent，改出自己的记账本

> [繁體中文](./A1-cli-intro.md) | **简体中文** | [English](./A1-cli-intro.en.md)

<a id="b1--请助手改一行改错了怎么还原"></a>
<a id="a1--请助手改一行改错了怎么还原"></a><a id="a1--选一个-cli-agent安全地完成第一个小任务"></a>

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

> <a href="../../stages/tools-and-skills.zh-Hans.md">← Stage 3 工具与技能</a> · **路线 B · 用 Coding Agent** · [下一站：B2](A2-cli-workflow.zh-Hans.md)

月底报销时，能不能勾几笔费用，就下载一份明细？

[Stage 3](../../stages/tools-and-skills.zh-Hans.md) 讲了工具。B 路线用**编程助手（Coding Agent）** 做自己的报销网页。做完后，不开 AI 也能用。想开发智能体可以走 C。

[做报销工具](#ledger-b1) · [选助手](#choose-cli) · [买菜清单热身](#practice-copy)

## 📌 学习目标

- 请助手说明每个文件的用途。
- 先看懂它的建议，再让它改一行。
- 自己比对修改前后的内容。
- 在记账本加上报销金额，核对两个总数。

![勾选费用、处理退款、导入账单、下载当月报销明细，再请同事试用。](../../resources/diagrams/ledger-roadmap.zh-Hans.png)

## 🚪 进入条件

做完 Stage 0–3，准备一台电脑和一个能打开文件夹的助手。**用桌面版练习，不用装 Python，也不用输入命令。** 只有手机或聊天 App？可以先走[路线 A](../../branches/for-everyday-users.zh-Hans.md)。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

- 第一次大约 30 分钟，不含安装助手。
- 登录和额度因助手而异。这里只需几次简短对话，按量付费可先查余额。
- 助手和模型都在自己电脑上跑，就不会有云端费用。

</details>

<a id="你现在只要做这件事"></a>
<a id="choose-cli"></a>
<a id="根据已有条件选择入口"></a><a id="依现有条件选入口"></a><a id="你平常在哪里工作"></a>
## 🧭 你想在哪里用？

手头的助手能打开文件夹就能用。聊天工具里的**代码解释器（Code Interpreter）** 可以运行程序，但不一定能直接改你电脑里的文件。

<img src="../../resources/ui/course/developer.webp" width="28" height="28" alt="" align="absmiddle" /> **桌面版或编辑器**　第一次用，可以从 [ChatGPT 桌面版](https://learn.chatgpt.com/docs/app)里的 Codex 或 [Google Antigravity](https://antigravity.google/) 开始。平时用 VS Code，可以直接用里面的 [GitHub Copilot](https://code.visualstudio.com/docs/agents/overview)。[Grok Build](https://docs.grok.com/build)（原 Cursor）也可以。

**集成开发环境（Integrated Development Environment，IDE）** 可以让你在同一个窗口里打开文件、写代码和运行程序。

<img src="../../resources/ui/course/terminal.webp" width="28" height="28" alt="" align="absmiddle" /> **终端（选用）**　习惯输入命令的话，可以用**命令行界面（Command-Line Interface，CLI）**，例如 Claude Code、Codex CLI、OpenCode、Copilot CLI 或 Antigravity CLI。

## 🧩 先认识五个核心词

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">什么时候用</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">动手前</th><td><strong>Coding Agent（程序开发助手）</strong></td><td>能读写文件、执行命令的助手。</td><td>先请它介绍朋友的程序。</td></tr>
<tr><td><strong>工作文件夹（Workspace）</strong></td><td>这次开给助手用的文件夹。</td><td>只开 <code>shopping-list</code>，别开整个桌面。</td></tr>
<tr><td><strong>只读（Read-only）</strong></td><td>可以读文件，不能写入。</td><td>先请助手检查说明里的文件名。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">改完后</th><td><strong>差异（Diff）</strong></td><td>把修改前后的内容放在一起比对。</td><td>看看哪一行变了。</td></tr>
<tr><td><strong>还原（Restore）</strong></td><td>把文件换回原来的版本。</td><td>从压缩包取出原本的说明文件。</td></tr>
</tbody>
</table>
</div>

## 📚 必读

找到你的助手，看看它改文件前会不会先问你。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude Code**　[入门](https://code.claude.com/docs/en/quickstart)、[权限模式](https://code.claude.com/docs/en/permission-modes)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> **Codex**　[CLI 入门与设置](https://learn.chatgpt.com/docs/codex/cli)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> **Grok Build（原 Cursor）**　[助手模式](https://docs.grok.com/build/agents-window/help/ai-features/agent)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> **GitHub Copilot**　[在 VS Code 看改动](https://code.visualstudio.com/docs/agents/run/review-code-edits)、[Copilot CLI](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> **OpenCode**　[内置助手](https://opencode.ai/docs/agents/)
- **Google**　<img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> [Antigravity CLI 模式](https://antigravity.google/docs/cli/modes/)、<img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> [Gemini CLI 规划模式](https://geminicli.com/docs/cli/plan-mode/)

<details markdown="1">
<summary>还没选工具，或没有这些账号？依手边条件挑一个</summary>

<table align="center">
<thead>
<tr><th scope="col">你手边有什么</th><th scope="col">先试哪个工具</th></tr>
</thead>
<tbody>
<tr><th scope="row">Anthropic 账号或应用程序接口（Application Programming Interface，API）</th><td><a href="https://code.claude.com/docs/en/quickstart"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code</a></td></tr>
<tr><th scope="row">ChatGPT 或 OpenAI API</th><td><a href="https://learn.chatgpt.com/docs/codex/cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex</a></td></tr>
<tr><th scope="row">GitHub 账号</th><td><a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> GitHub Copilot</a>，先确认你的方案能不能用。</td></tr>
<tr><th scope="row">个人 Google 账号</th><td><a href="https://antigravity.google/product/antigravity-cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI</a><br>免费版、Plus、Google AI Pro 和 Ultra 都能选 <a href="https://antigravity.google/docs/models/">Gemini Helium</a>。先试默认的 High。</td></tr>
<tr><th scope="row">已有 Gemini CLI 使用权</th><td><a href="https://geminicli.com/docs/"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI</a><br>先确认公司的 Code Assist 授权，或原有的付费 API 密钥、Vertex AI 设置是否仍可用。</td></tr>
<tr><th scope="row">想自己选模型服务，或申请不到上面的账号</th><td><a href="https://opencode.ai/docs/">OpenCode</a>、<a href="https://goose-docs.ai/">goose</a>、<a href="https://aider.chat/docs/">Aider</a>、<a href="https://docs.pi.dev/latest">Pi</a></td></tr>
<tr><th scope="row">想在自己电脑跑模型</th><td><a href="https://ollama.com/">Ollama</a>，还要搭配上面的助手才能改文件。</td></tr>
</tbody>
</table>

<small>[Google 账号适用范围](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals) · 2026-12-18 UTC · Helium 2026-12-20 UTC</small>
</details>

## 🛠 动手练习

> **安全提醒**　密码、密钥和登录资料别贴进对话，也别存进项目。

<a id="practice-copy"></a>
### 练习 1：先看，不改

**① 下载 [shopping-list.zh-Hans.zip](../../examples/shopping-list/shopping-list.zh-Hans.zip)。** 解压后，把压缩包留着，等一下要用它还原。

**② 用助手打开 `shopping-list`。** 在桌面版或编辑器里选“打开文件夹”。还有同名文件夹就再点进去。这些文件组成一个小**项目（Project）**。

- `README.txt` 是使用说明，可以先看这份。
- `shopping.py` 是列买菜清单的程序。
- `test_shopping.py` 用来检查程序有没有算对，这次先放着。

可先选**只读**。**规划模式**仍可能改文件，助手要看其他文件夹时，可以拒绝。[权限设置](#permission-modes)

**③ 请助手介绍项目。** 可以粘贴这段话。

```text
今晚要做番茄炒蛋。
我想用这个程序列清单，
该先看哪个文件？
请介绍每个文件的用途。

README.txt 里的文件名
跟文件夹里的一样吗？
有写错的话，
请指出行号和原句。
先不要改文件，
也不要运行程序。
```

看 `README.txt` **第 4 行**。`shoping.py` 比文件名 `shopping.py` 少了一个 p。这行不用运行。

<a id="cli-1"></a>
<a id="动手练习-cli-1在-demo-repo-里先读取再做一个可撤销的小改动"></a><a id="动手练习-cli-1在-demo-repo-内先读取再做一个可复原的小改动"></a><a id="动手练习-cli-1改一行再还原副本"></a>
### 练习 2：改一行，再还原

**① 确认压缩包还在，再[允许修改](#switch-mode)。** 有些助手会直接改文件。

**② 请它修正说明。**

```text
请帮我修正
README.txt 第 4 行
写错的文件名。
其他地方都不要动。
改完请列出原来的写法
和改好的写法。
```

**③ 核对差异。** 只有 `README.txt` 第 4 行要变成 `python shopping.py`，其他文件都不该动。

**④ 还原。** 从压缩包取出 `README.txt` 覆盖练习用的那份，确认又是 `shoping.py`。这不能撤销已执行的命令。最后再把第 4 行改回 `python shopping.py`。

<a id="ledger-b1"></a>

### 练习 3：午餐可以报销，晚餐呢？

[下载记账练习包](../../examples/ledger/ledger.zh-Hans.zip) · [从哪一版开始？](../../examples/ledger/README.zh-Hans.md)

[Stage 0 的三餐](../../stages/00-foundations.zh-Hans.md#expense-practice)，哪些可以报销？

解压后，用浏览器开 `work/index.html`。试着增删一笔，刷新即可重置。让助手只打开 `work`。

```text
请先说说你打算怎么改。
只改 index.html。
我想勾选能报销的费用，
请分开列出花费总额
和能报销的金额。
请保留原来的功能。
```

确认做法后让它改。重开网页，勾早餐 80、午餐 130，晚餐 150 不勾。取消午餐，总额仍是 **360 元**，可报金额从 **210 元** 降为 **80 元**。

![勾选早餐和午餐后，总支出 360 元，其中 210 元可以报销](../../examples/ledger/screens/B1.zh-Hans.png)

每站都有完成版，本次是 `B1/index.html`。画面可以不同，数字要对。练习只用模拟数据，刷新会重设。网页可离线使用，不收费。

## 🔐 我的助手能读什么、改什么？

<a id="permission-modes"></a>
<details markdown="1">
<summary>怎么让助手先看文件？</summary>

找你在用的助手就好。用终端的话，先输入 `cd` 和一个空格，把练习文件夹拖进去，按 Enter，再启动助手。

| 助手 | 这次练习可以怎么设置？ |
|:---|:---|
| <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | `claude --permission-mode plan` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI | `codex --sandbox read-only --ask-for-approval never` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> ChatGPT 桌面版的 Codex | 输入 `/plan`，打开 plan mode |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build（原 Cursor） | 对话框选 **Ask**（终端按 `Shift+Tab`） |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot（VS Code） | 助手选 **Ask** |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | 按 `Shift+Tab`，切到 plan mode |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | 按 `Shift+Tab`，切到 **Plan**（1.x 版按 `Tab`） |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity 桌面版 | 在第 ③ 步的问题前面加 `/plan` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI | `agy --mode=plan` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | `gemini --approval-mode=plan` |

<small>设置方式核对 · 2026-12-22 UTC</small>

</details>

<details markdown="1">
<summary>只读也有漏洞吗？</summary>

- **Claude Code** 的 `plan` 会挡下改文件工具，但它查资料时执行的指令仍可能动到文件。它拿出计划问你要不要开始时，一同意就会离开只读。
- **Codex** 的只读挡得住写入，但它仍读得到其他文件夹。
- **OpenCode** 默认可以读写工作文件夹以外的地方。
- **ChatGPT 桌面版**和 **Antigravity** 的 `/plan` 是请它先提做法，再动手。[ChatGPT](https://learn.chatgpt.com/docs/reference/slash-commands) 和 [Antigravity](https://antigravity.google/docs/plan) 的说明都没有说会锁住文件。

**只打开这个文件夹，就只能读这里吗？** 还要看工具权限。练习文件夹只放示例，别放密码和真实数据。

</details>

[回练习 1，请助手介绍项目](#practice-copy)

<a id="switch-mode"></a>
<details markdown="1">
<summary>怎么切换到可以改文件的模式？</summary>

| 助手 | 怎么换 | 改文件前会先问你吗 |
|:---|:---|:---|
| <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | 它在问计划的话，先按 `Esc`。再按 `Shift+Tab`，直到出现 `manual mode on` | 会 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI | 输入 `/permissions`，选 **Read Only** | 会，只是名字像只读。一次可能改好几处 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> ChatGPT 桌面版的 Codex | 再输入一次 `/plan` | 不会 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build（原 Cursor） | 改选 **Agent** | 不会 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot（VS Code） | 改选 **Agent** | 不会 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | 按 `Shift+Tab` 回到一般模式，别停在 Autopilot | 会 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | 按 `Shift+Tab`，切到 **Build** | 不会 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity 桌面版 | 不加 `/plan`。看到计划就按 **Proceed** | 不会 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI | 重新启动 `agy --mode=default` | 会 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | 按 `Shift+Tab`，切到 Default | 会 |

</details>

<details markdown="1">
<summary>想重新开一个对话？</summary>

- Claude Code 用 `claude --permission-mode manual` 打开。
- Codex CLI 用 `codex --sandbox read-only --ask-for-approval on-request` 打开。指令核对自 0.180.0 的 `codex --help`。
- Antigravity CLI 想每次打开都先问你，就输入 `/config`，把 **Agent Mode** 设成 `default`。
- Grok Build 换模式时，会从新的对话开始。要接着谈的话，先复制它刚才的回答，换好再贴回去。

</details>

[回练习 2，改一行再还原](#cli-1)

<a id="cli-2下次还要提醒它别猜时间吗"></a><a id="cli-2"></a>
<a id="动手练习-cli-2让项目规则被正确读取"></a><a id="动手练习-cli-2让项目规则被正确读到"></a>
<a id="cli-3换个助手它也会先问我吗"></a><a id="cli-3"></a>
<a id="动手练习-cli-3用第二个-harness-重跑同一个请求"></a>
<a id="cli-4登录了怎么还是不能修改文件"></a><a id="cli-4登录了怎么还是不能改文件"></a><a id="cli-4"></a>
<a id="动手练习-cli-4用假凭证观察认证失败"></a>
<a id="-卡住了先看是哪一种"></a>

<a id="-助手没按预期做"></a>
## 🙋 需要帮忙吗？

<details markdown="1">
<summary>助手没按预期做？</summary>

- **说“尚未登录”**　先检查账号，不用动权限。
- **说“不允许写入”**　你可能还在只读。切回练习 2 的模式，别急着全部开放。
- **多改了别的地方**　先还原，把“只改哪个文件、哪一行”说清楚，再试一次。
- **想读别的文件夹**　按拒绝，确认你只开了 `shopping-list`。

</details>

- **每次都要重讲规则**　到 [B2](A2-cli-workflow.zh-Hans.md#cli-5) 把规则存下来。

## 🎯 精选 Projects

查看 [CLI 助手指南](../../resources/cli-agents-guide.zh-Hans.md)的[权限设置](../../resources/cli-agents-guide.zh-Hans.md#permission-rules)。想看开源项目，可以先读下表 Codex 的 README。

星级表示这份教材的推荐程度。先看跟你有关的五颗星就好。**沙箱**（Sandbox）会限制助手能碰哪些文件。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精选 Coding Agent" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分类</th><th scope="col">Project</th><th scope="col">推荐度</th><th scope="col">适合谁</th><th scope="col">先注意什么</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方工具</th><td><a href="https://github.com/anthropics/claude-code"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>使用 Anthropic 服务</td><td>启用操作前确认</td></tr>
<tr><td><a href="https://github.com/openai/codex"><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> codex</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>已有 ChatGPT 或 OpenAI 账号</td><td>查批准方式与沙箱</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> gemini-cli</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>已有 Gemini CLI 使用权</td><td>先查登录方式与沙箱</td></tr>
<tr><td><a href="https://github.com/xai-org/grok-build"><img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> grok-build</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想在终端里用 Grok Build</td><td>先在练习文件夹试用</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">可换模型服务的助手</th><td><a href="https://github.com/anomalyco/opencode"><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> opencode</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想切换模型服务</td><td>规则文件和权限分开设置</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose"><img class="aaz-brand-icon" src="../../resources/ui/brands/goose.svg" alt="" width="24" height="24" align="absmiddle" /> goose</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想在终端和桌面操作</td><td>只开需要的扩展</td></tr>
<tr><td><a href="https://github.com/Aider-AI/aider">aider</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>用 Git 比对修改</td><td>默认会自动提交</td></tr>
<tr><td><a href="https://github.com/earendil-works/pi"><img class="aaz-brand-icon" src="../../resources/ui/brands/pi.svg" alt="" width="24" height="24" align="absmiddle" /> pi</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想自己安装扩展</td><td>没有内置沙箱</td></tr>
<tr><td><a href="https://github.com/NousResearch/hermes-agent"><img class="aaz-brand-icon" src="../../resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24" align="absmiddle" /> hermes-agent</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想在聊天平台使用助手</td><td>逐项检查工具权限</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">编辑器里的助手</th><td><a href="https://docs.grok.com/build"><img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build（原 Cursor）</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想在编辑器里看着它改</td><td>先用 Ask 只看不改</td></tr>
<tr><td><a href="https://docs.github.com/en/copilot"><img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> GitHub Copilot</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>已有 GitHub 账号</td><td>Agent 会直接改文件</td></tr>
</tbody>
</table>
</div>

<small>工具与权限核对 · 2026-12-18 UTC</small>

<a id="a1-check"></a>

<a id="-进-a2-前的自我检查"></a>

## ✅ 进 B2 前的自我检查

- [ ] 我知道哪个文件是使用说明，哪个才是程序。
- [ ] 我比对过修改前后的内容，确认只有说明文件的第 4 行变了。
- [ ] 我能把说明文件换回原版，再留下修好的版本。

- [ ] 我取消午餐报销后，总花费没有变。

如果书店退了 100 元，记账本会把它算成另一笔消费吗？到 [B2](A2-cli-workflow.zh-Hans.md) 加上退款和分类。
