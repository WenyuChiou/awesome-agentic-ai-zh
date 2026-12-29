# B1 — 请助手改一行，改错了怎么还原？

> [繁體中文](./A1-cli-intro.md) | **简体中文** | [English](./A1-cli-intro.en.md)

<a id="a1--请助手改一行改错了怎么还原"></a><a id="a1--选一个-cli-agent安全地完成第一个小任务"></a>

> <a href="../../stages/tools-and-skills.zh-Hans.md">← Stage 3 工具与技能</a> · **路线 B · 用 Coding Agent** · [下一站：B2](code-and-test.zh-Hans.md)

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

小安写了一个列买菜清单的程序。照着说明文件打指令，屏幕上却说找不到文件。哪里写错了？

请助手进文件夹找原因，只改一行，再练习还原。**不用会写程序。** 先[拿到练习文件夹](#practice-copy)，或先看[从哪里打开助手](#choose-cli)。

## 📌 学习目标

- 让助手只看一个文件夹，先不改文件。
- 看懂它的建议，再决定要不要让它改。
- 比对前后差异，确认只改了一行。
- 把文件还原，再打开检查一次。

## 🚪 进入条件

做完 Stage 0–3，有一台电脑就能开始。只有手机或聊天 App？建议走[路线 A](../../branches/for-everyday-users.zh-Hans.md)。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

- 第一次大约 30 分钟，不含安装助手。
- 登录方式和额度看你用的助手。这一站只有几次短对话，按用量付费的话，先看剩余额度。
- 助手和模型都在自己电脑上跑，就不会有云端费用。

</details>

<a id="你现在只要做这件事"></a>
<a id="choose-cli"></a>
<a id="根据已有条件选择入口"></a><a id="依现有条件选入口"></a><a id="你平常在哪里工作"></a>
## 🧭 你想在哪里用？

挑你有账号的那一家就好，做法都一样。

<img src="../../resources/ui/course/developer.webp" width="28" height="28" alt="" align="absmiddle" /> **桌面程序或编辑器**　例如 [ChatGPT 桌面版](https://learn.chatgpt.com/docs/app)里的 Codex、[Grok Build](https://docs.grok.com/build)（原 Cursor）、VS Code 里的 [GitHub Copilot](https://code.visualstudio.com/docs/agents/overview)、[Google Antigravity](https://antigravity.google/)。第一次用，建议从这里开始。

<img src="../../resources/ui/course/terminal.webp" width="28" height="28" alt="" align="absmiddle" /> **终端**　在窗口里打指令，叫**命令行界面（Command-Line Interface，CLI）**。例如 Claude Code、Codex CLI、OpenCode、Copilot CLI、Antigravity CLI。

## 🧩 先认识五个核心词

改文件前，可以先看助手能读哪些文件、改哪些内容。

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">什么时候用</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">动手前</th><td><strong>Coding Agent（程序开发助手）</strong></td><td>会进门动手的师傅，不只在电话里给建议。</td><td>它能读文件、改文件、执行指令。</td></tr>
<tr><td><strong>工作文件夹（Workspace）</strong></td><td>这次让它进哪个房间。</td><td>只开 <code>shopping-list</code>，别开整个桌面。</td></tr>
<tr><td><strong>只读（Read-only）</strong></td><td>可以看，不能动。</td><td>先让它找出错在哪一行。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">改完后</th><td><strong>差异（Diff）</strong></td><td>改前、改后摆在一起，看哪里不一样。</td><td>应该只有一行不同。</td></tr>
<tr><td><strong>还原（Restore）</strong></td><td>把文件放回原来的样子。</td><td>用留着的原文件盖回去。</td></tr>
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

**① 拿到练习文件夹。** 下载 [shopping-list.zh-Hans.zip](../../examples/shopping-list/shopping-list.zh-Hans.zip)，解压缩后放到桌面。**压缩包先别删**，还原要用。

打开要看得到说明文件 `README.txt`、程序 `shopping.py` 和测试 `test_shopping.py`。Windows 常多包一层文件夹，用里面那层。

<a id="permission-modes"></a>
**② 只打开 `shopping-list`。** 桌面版选“打开文件夹”。用终端的话，输入 `cd` 和一个空格，把文件夹拖进去，按回车。

**规划模式**让助手先说说打算怎么做，有些工具仍能改文件。这次只找错，有**只读**选项就先选它。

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

**③ 请它找原因。**

```text
读这个文件夹的文件。
README.txt 哪一行
照着打会找不到文件？
说出行号和原句，
再说你建议怎么改。
先不要改文件。
```

它应该说**第 4 行**。说明文件写 `shoping.py`，文件夹里的文件名是 `shopping.py`，少了一个 p。

助手能核对文件名，因为你让它读取了文件夹。

<details markdown="1">
<summary>只读也有漏洞吗？</summary>

- **Claude Code** 的 `plan` 会挡下改文件工具，但它查资料时执行的指令仍可能动到文件。它拿出计划问你要不要开始时，一同意就会离开只读。
- **Codex** 的只读挡得住写入，但它仍读得到其他文件夹。
- **OpenCode** 默认可以读写工作文件夹以外的地方。
- **ChatGPT 桌面版**和 **Antigravity** 的 `/plan` 是请它先提做法，再动手。[ChatGPT](https://learn.chatgpt.com/docs/reference/slash-commands) 和 [Antigravity](https://antigravity.google/docs/plan) 的说明都没有说会锁住文件。

**只打开这个文件夹，就只能读这里吗？** 还要看工具权限。练习文件夹只放示例，别放密码和真实数据。

</details>

<a id="cli-1"></a>
<a id="动手练习-cli-1在-demo-repo-里先读取再做一个可撤销的小改动"></a><a id="动手练习-cli-1在-demo-repo-内先读取再做一个可复原的小改动"></a><a id="动手练习-cli-1改一行再还原副本"></a>
### 练习 2：改一行，再还原

<a id="switch-mode"></a>
**① 切回可以改文件的模式。**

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
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI | 按 `Shift+Tab`，直到右下角没有模式的字 | 会 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | 按 `Shift+Tab`，切到 Default | 会 |

会先问的，看清楚只有一行再同意。不会先问的，改完照 ③ 检查，不对就照 ④ 还原。

<details markdown="1">
<summary>想重新开一个对话？</summary>

- Claude Code 用 `claude --permission-mode manual` 打开。
- Codex CLI 用 `codex --sandbox read-only --ask-for-approval on-request` 打开。指令核对自 0.180.0 的 `codex --help`。
- Antigravity CLI 想每次打开都先问你，就输入 `/config`，把 **Agent Mode** 设成 `default`。
- Grok Build 换模式时，会从新的对话开始。要接着谈的话，先复制它刚才的回答，换好再贴回去。

</details>

**② 粘贴这段。**

```text
只改 README.txt
第 4 行的文件名。
改成文件夹里
真正有的那个文件。
其他地方都不要动。
改完列出前后差异。
```

**③ 自己打开文件看。** 前三行跟原来一样，第 4 行变成 `python shopping.py`。助手说“改好了”不算数，看到才算。

**④ 练习还原。** 从压缩包再拿一份原来的 `README.txt`，盖掉改过的。打开看，第 4 行变回 `shoping.py`，就成功了。

文件能还原，执行过的指令不行。

**⑤ 再改一次，这次留着。** 重贴 ② 那段，再检查一次。下一站会接着用。

<a id="cli-2下次还要提醒它别猜时间吗"></a><a id="cli-2"></a>
<a id="动手练习-cli-2让项目规则被正确读取"></a><a id="动手练习-cli-2让项目规则被正确读到"></a>
<a id="cli-3换个助手它也会先问我吗"></a><a id="cli-3"></a>
<a id="动手练习-cli-3用第二个-harness-重跑同一个请求"></a>
<a id="cli-4登录了怎么还是不能修改文件"></a><a id="cli-4登录了怎么还是不能改文件"></a><a id="cli-4"></a>
<a id="动手练习-cli-4用假凭证观察认证失败"></a>
<a id="-卡住了先看是哪一种"></a>

## 🙋 助手没按预期做？

- **说“尚未登录”**　先检查账号，不用动权限。
- **说“不允许写入”**　你可能还在只读。切回练习 2 的模式，别急着全部开放。
- **多改了别的地方**　先还原，把“只改哪个文件、哪一行”说清楚，再试一次。
- **想读别的文件夹**　按拒绝，确认你只开了 `shopping-list`。
- **每次都要重讲规则**　到 [B3](A2-cli-workflow.zh-Hans.md#cli-5) 把规则存下来。

## 🎯 精选 Projects

能用哪家的模型、怎么设置权限，看 [CLI 助手指南](../../resources/cli-agents-guide.zh-Hans.md)。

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

- [ ] 我让助手只看 `shopping-list`，它说出了第 4 行的错。
- [ ] 我打开文件，确认只有第 4 行变了。
- [ ] 我还原过一次，再把正确的版本留下来。

说明文件修好了，程序算出来的清单对吗？到 [B2](code-and-test.zh-Hans.md) 用测试检查。
