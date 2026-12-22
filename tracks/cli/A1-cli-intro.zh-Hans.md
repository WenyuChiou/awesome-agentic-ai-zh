# A1 — 请助手改一行，改错了怎么还原？

<a id="a1--选一个-cli-agent安全地完成第一个小任务"></a>

> [繁體中文](./A1-cli-intro.md) | **简体中文** | [English](./A1-cli-intro.en.md)

> [← 回主线路 README](../../README.zh-Hans.md) · **路线 A · 使用现成的助手** 第 1 站 · [下一站：A2](A2-cli-workflow.zh-Hans.md)

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

小安说海报草稿星期五前交，提醒却写成下午三点。你想请助手改掉这个时间，又怕它把别的地方也改了。怎么办？

先留着原文，拿一份**副本**试试。已经有惯用的助手，就[直接改副本](#practice-copy)。还在挑工具，可以先看[从哪里打开助手](#choose-cli)。

## 📌 学习目标

- 选择粘贴文字，或让助手读取副本，并说明原因。
- 分清楚助手是在建议改法，还是真的改了文件。
- 比对修改前后的两行字，确认只改了第二行。
- 把副本还原，再打开检查一次。

<details markdown="1">
<summary>要花多久？要什么账号？怎么收费？</summary>

- 想试试终端？如果当前文件夹里有个名为 `practice` 的练习文件夹，输入 `cd practice` 就能进入。修改副本用不到 Git。
- 登录方式和可用额度依工具与账号而定。一次请求的费用可能随模型和文本长度改变。整章要花多少，还得看你试了几次。
- 如果助手和模型都在本地运行，也没用到其他付费云服务，这次练习就不会产生云端费用。

</details>

<a id="你现在只要做这件事"></a>
<a id="choose-cli"></a>
<a id="根据已有条件选择入口"></a>
## 你平常在哪里工作？

先挑一种就好。按用量付费的话，先看价格和剩余额度。

<img src="../../resources/ui/course/everyday-users.webp" width="28" height="28" alt="" align="middle" /> **聊天 App**　把两行字粘贴到对话，自己把改好的句子放回副本。只用手机也能做。

<img src="../../resources/ui/course/developer.webp" width="28" height="28" alt="" align="middle" /> **桌面应用或编辑器**　可以用 [ChatGPT 桌面版](https://learn.chatgpt.com/docs/app)、[Google Antigravity](https://antigravity.google/)，或在 IntelliJ IDEA 里打开 [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode?tool=jetbrains)。先只打开练习文件夹。

<img src="../../resources/ui/course/terminal.webp" width="28" height="28" alt="" align="middle" /> **终端**　在窗口里输入命令，就用到了**命令行界面（Command-Line Interface，CLI）**。可以试试 Codex CLI 或 Claude Code。

## 🧩 先认识五个核心词

助手能写出正确的句子，为什么文件没变？

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">问题</th><th scope="col">核心词</th><th scope="col">通俗解释</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">谁负责？</th><td><strong>Coding agent（编程智能体）</strong></td><td>会用工具改文件的助手。</td><td>Codex 需要工具和权限才能改文件。</td></tr>
<tr><td><strong>大型语言模型（Large Language Model，LLM）</strong></td><td>根据上下文，建议怎么改。</td><td>小安没说几点，模型建议删掉时间。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">怎么用模型？</th><td><strong>Provider API</strong> （Application Programming Interface）</td><td>模型供应商提供的应用程序接口，让助手连接模型服务。</td><td>助手发出通知文字，取回建议。要改文件还得有权限。</td></tr>
<tr><td><strong>Router（路由器）</strong></td><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a> 能把请求转给不同的模型服务。</td><td>只用一家就能跳过。</td></tr>
<tr><td><strong>Local runtime（本地模型引擎）</strong></td><td><a href="https://github.com/ollama/ollama">Ollama</a> 能在自己的电脑上运行模型。</td><td>仍要粘贴文字，或让助手读文件。</td></tr>
</tbody>
</table>
</div>

## 📚 必读

只读你用的那一项。用聊天 App 就看[怎么核对提醒](../../branches/for-everyday-users.zh-Hans.md#reminder-practice)和[日历权限](../../branches/for-everyday-users.zh-Hans.md#agent-permissions)。要让助手读取文件，先查它能开哪些文件夹，修改文件前会不会问你。

- [Claude Code 入门](https://code.claude.com/docs/en/quickstart) 和[权限设置](https://code.claude.com/docs/en/permissions)
- [Codex CLI 入门与设置](https://learn.chatgpt.com/docs/codex/cli)
- [Antigravity CLI](https://antigravity.google/product/antigravity-cli) 或 [Gemini CLI 登录方式](https://geminicli.com/docs/get-started/authentication/)与[沙箱设置](https://geminicli.com/docs/cli/sandbox/)
- [OpenCode](https://opencode.ai/docs/) 和 [goose](https://goose-docs.ai/)
- [Aider](https://aider.chat/docs/)、[Hermes Agent](https://hermesagent.com/docs)、[Grok Build](https://github.com/xai-org/grok-build) 和 [Pi](https://docs.pi.dev/latest)
- [OpenRouter 常见问题](https://openrouter.ai/docs/faq) 和 [Ollama](https://ollama.com/)

<details markdown="1">
<summary>想用终端？依账号挑工具</summary>

<table align="center">
<thead>
<tr><th scope="col">你手边有什么</th><th scope="col">先试哪个工具</th></tr>
</thead>
<tbody>
<tr><th scope="row">Anthropic 账号或 API</th><td><a href="https://code.claude.com/docs/en/quickstart">Claude Code</a><br>先看哪些操作会请你确认。</td></tr>
<tr><th scope="row">ChatGPT 或 OpenAI API</th><td><a href="https://learn.chatgpt.com/docs/codex/cli">Codex CLI</a><br>先确认工作文件夹和沙箱范围。</td></tr>
<tr><th scope="row">个人 Google 账号</th><td><a href="https://antigravity.google/product/antigravity-cli">Antigravity CLI</a><br>免费版、Plus、Google AI Pro 和 Ultra 都能选 <a href="https://antigravity.google/docs/models/">Gemini Helium</a>。先试默认的 High。</td></tr>
<tr><th scope="row">已有 Gemini CLI 使用权</th><td><a href="https://geminicli.com/docs/">Gemini CLI</a><br>先确认公司的 Code Assist 授权，或原有的付费 API 密钥、Vertex AI 设置是否仍可用。</td></tr>
<tr><th scope="row">想自己选模型服务</th><td><a href="https://opencode.ai/docs/">OpenCode</a>、<a href="https://goose-docs.ai/">goose</a>、<a href="https://aider.chat/docs/">Aider</a>、<a href="https://docs.pi.dev/latest">Pi</a><br>先查能用哪些模型，再看文件权限。</td></tr>
<tr><th scope="row">想转发请求或在自己电脑跑模型</th><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a> 或 <a href="https://ollama.com/">Ollama</a><br>前者帮你转发，后者能在本地跑模型。改文件还要搭配助手。</td></tr>
</tbody>
</table>

<small>[Google 账号适用范围](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals) · 2026-12-18 UTC · Helium 2026-12-20 UTC</small>
</details>

## 🛠 动手练习

<a id="practice-copy"></a>

**① 留一份原文。** 第一行是小安的原话。把两行复制到新笔记，这就是副本。用电脑练习读取文件的话，在空文件夹里保存为 `meeting-copy.txt`。

```text
星期五前交海报草稿。
提醒：星期五 15:00
```

**② 请助手找出问题。** 用聊天 App 就把上面两行和这句话一起粘贴。

```text
用“提醒：”开头。
照第一行写清楚
要交什么、哪天交。
没说几点就写
“时间待确认”。
只回一行，不要发送，
也不要打开日历。
```

**如果要让助手读取文件**，先[设成**只读**](#permission-modes)，只准它读练习文件夹。限制它能碰哪些文件的环境叫**沙箱（sandbox）**。[Pi](https://docs.pi.dev/latest/security) 没有内置沙箱。若无法限制范围，就用上面的聊天方式。光说“先别改”挡不住写入。

```text
只读这个文件：
meeting-copy.txt
第二行多了什么？
列出原句和建议改法。
不要修改文件。
```

<a id="permission-modes"></a>
<details markdown="1">
<summary>用终端的话，怎么设成只读？怎么让它改文件前先问？</summary>

权限在启动助手时就决定了，所以先切换到练习文件夹，再选一行启动。

| 你想要 | 助手 | 启动命令 |
|:---|:---|:---|
| 只读，不改文件 | Claude Code | `claude --permission-mode plan` |
| 只读，不改文件 | Codex | `codex --sandbox read-only --ask-for-approval never` |
| 改文件前先问你 | Claude Code | `claude --permission-mode manual` |
| 要离开只读时先问你，同意一次可能改好几处 | Codex | `codex --sandbox read-only --ask-for-approval on-request` |

- **Claude Code 新版默认用 `auto`**，改文件时不会每次都问你，所以启动时要自己指定。开始后也能按 `Shift+Tab` 切换，切完先看屏幕上显示哪个模式。
- **`plan` 会挡下改文件的工具**，但它查资料时运行的命令仍可能动到文件。它拿出计划问你要不要开始时，选择继续规划。一旦同意就会离开只读、开始改文件，这时按 `Shift+Tab` 也算同意。
- **Codex 要超出只读范围时才会问你**，不是每改一行问一次。屏幕没列出要改的内容，就不要同意，自己改副本。

用别的助手，就先查它的官方权限说明。命令核对日 2026-12-22：[Claude Code 权限模式](https://code.claude.com/docs/en/permission-modes)、Codex 0.179.0 的 `codex --help`。

</details>

**设成只读，也只用副本练习。** Claude Code 运行的命令仍可能动到文件，Codex 仍读得到其他文件夹。一次同意可能包含好几处修改，先看清楚再点。

小安没说 `15:00`。确认副本还没变，再来[改第二行](#cli-1)。

<a id="cli-1"></a>
<a id="动手练习-cli-1在-demo-repo-里先读取再做一个可撤销的小改动"></a>
### 动手练习 CLI-1：改一行，再还原副本

**成果**　只改副本第二行，再把它还原。

**用聊天 App** 就把核对过的提醒粘贴回副本，只换第二行。例如“提醒：星期五前交海报草稿，时间待确认。”

**想让助手动手？** 先[让它改文件前都要问你](#permission-modes)，再粘贴下面这段。预览里只有第二行变了才同意。要是必须开放整个文件夹写入，就保持只读，自己改。

```text
请打开这份副本：
meeting-copy.txt
只改第二行。
保留“提醒：”开头。
照第一行写清楚
要交什么、哪天交。
没说几点就写
“时间待确认”。
列出改动，不要发送。
```

1. **比对差异（diff）**　助手说改好了，还是要自己打开副本。第一行要跟原文一样。第二行保留“星期五前”，把 `15:00` 换成“时间待确认”。
2. **还原副本**　把[原来的两行](#practice-copy)粘贴回去。保存后再打开，确认两行都跟原文一样。

<details markdown="1">
<summary>已经会用 Git？试着改一行项目说明，再还原</summary>

1. 只用一次性的练习项目（demo repo）。确认 Git 已追踪 `README.md`，而且 `git status --short` 没有输出。如果用 [Aider](https://aider.chat/docs/git.html)，启动时加 `--no-auto-commits`，避免自动提交。
2. 先让助手只读项目，找到测试指令，建议在 `README.md` 补一行说明。找不到指令就停。
3. 核对指令后，只改那一行。不要暂存或提交，也别让其他工具同时修改文件。
4. 运行 `git diff -- README.md`。只有这一行改过，而且没有暂存，才用 `git restore -- README.md` 还原。看到别的改动就停。
5. 再用 `git status --short` 确认没有输出。

</details>

做到这里就能[检查成果](#a1-check)。下面三个问题遇到时再看。

<a id="cli-2"></a>
<a id="动手练习-cli-2让项目规则被正确读取"></a>
### CLI-2：下次还要提醒它别猜时间吗？

**成果**　把“没说几点就标待确认”留给下次用。

到 [A2 换两则通知试试](A2-cli-workflow.zh-Hans.md#cli-5)，看助手有没有读到规则。

<a id="cli-3"></a>
<a id="动手练习-cli-3用第二个-harness-重跑同一个请求"></a>
### CLI-3：换个助手，它也会先问我吗？

**成果**　看助手改文件前会不会先问你。

工具、规则和权限合起来，就是助手的**执行环境（Harness）**。换助手时，先看它能读哪些文件、每次修改前会不会请你确认。看不到修改预览，就保持只读，自己改副本。

想比较两个助手怎么读文件？可以到 [A2 查同一个讲义链接](A2-cli-workflow.zh-Hans.md#cli-8)。

<a id="cli-4"></a>
<a id="动手练习-cli-4用假凭证观察认证失败"></a>
### CLI-4：登录了，怎么还是不能修改文件？

**成果**　读懂“登录失败”和“不准改文件”的差别。这题只看示例，不用登录或测试密钥。

<details markdown="1">
<summary>看四则模拟提示，找出该检查哪里</summary>

- 显示“尚未登录”就先看账号。
- 假密钥 `not-a-real-key` 被拒绝，表示服务商不接受这把密钥。
- 显示“找不到模型”就查模型名称和账号能用的清单。
- 显示“不允许写入”就查文件夹权限和沙箱设置。保留限制，自己改副本。

</details>

## 🎯 精选 Projects

想知道工具能用哪家的模型，或怎么设置权限？从 [CLI 助手指南](../../resources/cli-agents-guide.zh-Hans.md)找你选的工具。

星级表示这份教材的推荐程度。先看跟你有关的 `⭐⭐⭐⭐⭐` 项目就好。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精选助手与模型工具" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分类</th><th scope="col">Project</th><th scope="col">推荐度</th><th scope="col">适合谁</th><th scope="col">先注意什么</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方工具</th><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>使用 Anthropic 服务</td><td>启用操作前确认</td></tr>
<tr><td><a href="https://github.com/openai/codex">codex</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>已有 ChatGPT 或 OpenAI API</td><td>检查审批方式和沙箱</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli">gemini-cli</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>已有 Gemini CLI 使用权</td><td>先查登录方式与沙箱</td></tr>
<tr><td><a href="https://github.com/xai-org/grok-build">grok-build</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想试试 xAI 的开发工具</td><td>先在练习文件夹试用</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">可换模型服务的助手</th><td><a href="https://github.com/anomalyco/opencode">opencode</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想切换模型服务</td><td>单独设置文件权限</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose">goose</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想在终端和桌面操作</td><td>只开需要的扩展</td></tr>
<tr><td><a href="https://github.com/Aider-AI/aider">aider</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>用 Git 比对修改</td><td>默认会自动提交</td></tr>
<tr><td><a href="https://github.com/earendil-works/pi">pi</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想自己安装扩展</td><td>没有内置沙箱</td></tr>
<tr><td><a href="https://github.com/NousResearch/hermes-agent">hermes-agent</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想在聊天平台使用助手</td><td>逐项检查工具权限</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">转发与运行模型</th><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想从同一入口换模型服务</td><td>文件权限要单独设置</td></tr>
<tr><td><a href="https://github.com/ollama/ollama">ollama</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想在电脑上跑模型</td><td>确认选的是本地模型</td></tr>
</tbody>
</table>
</div>

<small>工具与权限核对 · 2026-12-18 UTC</small>

<a id="a1-check"></a>

## ✅ 进 A2 前的自我检查

- [ ] 我知道谁改了这一行，也知道助手有哪些权限。
- [ ] 我保留了“星期五前”，删掉了没人提过的 `15:00`。
- [ ] 我把副本还原了，两行都跟原文一样。

接着到 [A2 重复使用规则](A2-cli-workflow.zh-Hans.md)。如果想让助手学你的语气，试试[用旧提醒当范例](A2-cli-workflow.zh-Hans.md#style-practice)。[CLI 助手指南](../../resources/cli-agents-guide.zh-Hans.md)可随时查阅。

> **安全提醒**　练习文件夹只放示例。密码、密钥和登录信息别贴进对话、问题反馈或日志，也别提交到 Git。
