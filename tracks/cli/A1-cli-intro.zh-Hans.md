# A1 — 选一个 CLI agent，安全地完成第一个小任务

**CLI**（Command-Line Interface，命令行接口）让你打字下指令。输入指令的窗口叫**终端**。第一个练习只要打开聊天窗口就能做。

> [繁體中文](./A1-cli-intro.md) | **简体中文** | [English](./A1-cli-intro.en.md)

> [← 回主线路 README](../../README.zh-Hans.md) · **路线 A · 使用现成的助手** 第 1 站 · [下一站：A2](A2-cli-workflow.zh-Hans.md)

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

上一章，小安还没答应开会，你请助手先问问他。这次，小安说了交稿期限。看看这则提醒，哪儿不太对？

## 你现在只要做这件事

把这段话发给你常用的 AI 助手。如果按用量付费，先查价格和剩余额度。

```text
小安：星期五前交海报草稿。
提醒：星期五 15:00 交稿。

对照小安的话，只改提醒。
没说几点就写“时间待确认”。
只回草稿，不要发送，
也不要打开日历。
```

**先看期限，再看时间。** 小安说的是“星期五前”，没说星期五下午三点。改好的提醒可以这样写：“星期五前交稿，时间待确认。”

**手机或电脑都可以。** 删掉多出来的下午三点，确认提醒还没发送，就完成第一个练习了。 想再试一次？换个场景[写一则提醒](../../branches/for-everyday-users.zh-Hans.md#reminder-practice)，或看看[连接日历前要确认什么](../../branches/for-everyday-users.zh-Hans.md#agent-permissions)。想让助手模仿你的语气，可以直接到 [A2 试写](A2-cli-workflow.zh-Hans.md#style-practice)。

**想改文件里的提醒？** 先让助手读一份副本，说说它打算怎么改。[选工具](#choose-cli)或[准备副本](#practice-copy)。

## 📌 学习目标

- 看出提醒里哪些事是小安说的，哪些是助手猜的。
- 分清楚谁想出改法、谁能动手改文件。
- 确认只改了一行，再把副本还原。

<details markdown="1">
<summary>要花多久？要什么账号？怎么收费？</summary>

- 只有几分钟就先改聊天里的提醒。改文件的部分可以下次再做。
- 想用终端，先学会切换文件夹。需要时回看 [Stage 0](../../stages/00-foundations.zh-Hans.md)。改副本用不到 Git。
- 登录方式和可用额度依工具与账号而定。一次请求的费用可能随模型和文本长度改变。整章要花多少，还得看你试了几次。
- 如果助手和模型都在本地运行，也没用到其他付费云服务，这次练习就不会产生云端费用。

</details>

## 🧩 先认识五个核心词

刚才你把两行字贴给助手。接下来，你想让它直接读文件。读句子靠**LLM**（Large Language Model，大型语言模型）。助手要连到云端服务，可以通过**API**（Application Programming Interface，应用程序接口）。那谁能动手改文件？

- **LLM（大型语言模型）** 模型读完两行字，能看出小安没提到 `15:00`，再写出建议。
- **Provider API（模型服务入口）** 助手通过这个入口把两行字送给云端模型，再取回建议。
- **Router（路由器）** [OpenRouter](https://openrouter.ai/docs/faq) 能把请求转给不同服务。只用一家就能跳过。
- **Coding agent（程序代理）** 像 Claude Code、Codex 这类助手能用工具读取和修改文件。它能操作哪些文件，要看工具有哪些权限。
- **Local runtime（本地模型引擎）** 想在自己的电脑上跑模型，可以用 [Ollama](https://github.com/ollama/ollama)。文件内容还是要由你粘贴，或让助手读给模型看。

<a id="choose-cli"></a>
## 根据已有条件选择入口

能读哪些文件？能关闭写入吗？**沙箱（sandbox）** 像练习室，限制助手能访问的文件。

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

## 📚 必读

只读你选的那一项。先找到怎么登录，再看它改文件前会不会问你。

- [Claude Code 入门](https://code.claude.com/docs/en/quickstart) 和[权限设置](https://code.claude.com/docs/en/permissions)
- [Codex CLI 入门与设置](https://learn.chatgpt.com/docs/codex/cli)
- [Antigravity CLI](https://antigravity.google/product/antigravity-cli) 或 [Gemini CLI 登录方式](https://geminicli.com/docs/get-started/authentication/)与[沙箱设置](https://geminicli.com/docs/cli/sandbox/)
- [OpenCode](https://opencode.ai/docs/) 和 [goose](https://goose-docs.ai/)
- [Aider](https://aider.chat/docs/)、[Hermes Agent](https://hermesagent.com/docs)、[Grok Build](https://github.com/xai-org/grok-build) 和 [Pi](https://docs.pi.dev/latest)
- [OpenRouter 常见问题](https://openrouter.ai/docs/faq) 和 [Ollama](https://ollama.com/)

## 🛠 动手练习

<a id="practice-copy"></a>

**先准备一份练习用的副本。** 开一个空文件夹，添加纯文本文件 `meeting-copy.txt`。把这两行粘贴进去，保存。

```text
小安：星期五前交海报草稿。
提醒：星期五 15:00 交稿。
```

**先把助手设成只读。** 说“先别改”只是交代任务，工具的权限要单独设置。[Pi](https://docs.pi.dev/latest/security) 没有内置沙箱。如果没把握能把助手限制在这个文件夹、只让它读，就用刚才的聊天方式，自己把答案粘回副本。

确认权限后，在练习文件夹打开助手，粘贴这段。

```text
只读 meeting-copy.txt
第二行多了什么？
列出原句和建议改法。
停下来，不要修改或删除文件。
```

看到它指出 `15:00` 了吗？打开文件，两行都应该还在原位。确认后再做 [CLI-1](#cli-1)。

<a id="cli-1"></a>
<a id="动手练习-cli-1在-demo-repo-里先读取再做一个可撤销的小改动"></a>
### 动手练习 CLI-1：改一行，再还原副本

**成果**　第二行改对了，第一行一字没动。你还能把副本还原。

刚才的改法合适吗？如果工具支持“每次修改前先问我”，切换到这个模式，再粘贴下面这段。预览里只有第二行变了，才点同意。如果只能开放整个文件夹，就保持只读，自己改第二行。

```text
只改 meeting-copy.txt
把第二行整行换成下面这句：
星期五前交稿，时间待确认。
列出改动就停，不要发送。
```

1. **比对差异（diff）**　打开 `meeting-copy.txt`。第一行要跟小安的原话一样。第二行要保留“星期五前”，把 `15:00` 换成“时间待确认”。
2. **还原副本**　把[原来的两行](#practice-copy)粘回去并保存。再打开一次，确认两行都跟原本一样。

<details markdown="1">
<summary>已经会用 Git？试着改一行项目说明，再还原</summary>

1. 只用一次性的练习项目（demo repo）。确认 Git 已追踪 `README.md`，而且 `git status --short` 没有输出。如果用 [Aider](https://aider.chat/docs/git.html)，启动时加 `--no-auto-commits`，避免自动提交。
2. 先让助手只读项目，找到测试指令，建议在 `README.md` 补一行说明。找不到指令就停。
3. 核对指令后，只改那一行。不要暂存或提交，也别让其他工具同时修改文件。
4. 运行 `git diff -- README.md`。只有这一行改过，而且没有暂存，才用 `git restore -- README.md` 还原。看到别的改动就停。
5. 再用 `git status --short` 确认没有输出。

</details>

**想把这次的写法留到下次？** 可以直接到 [A2](A2-cli-workflow.zh-Hans.md)。下面三题选做。

<a id="cli-2"></a>
### 动手练习 CLI-2：让项目规则被正确读取

**成果**　新建对话，不用再交代一次，助手就会标出没说清楚的时间。

<details markdown="1">
<summary>把这次的做法存成项目规则</summary>

在练习文件夹里，依工具选一个规则文件。Claude Code 用 `CLAUDE.md`，Codex 用 `AGENTS.md`，Gemini CLI 用 `GEMINI.md`。[OpenCode](https://opencode.ai/docs/instructions/) 默认先读同一目录下的 `AGENTS.md`，没有才读 `CLAUDE.md`。其他工具请查各自的文档。

把用途、禁止事项、检查方法和回复格式写进去。

```text
帮忙核对交稿提醒。
不要改文件，也不要发送。
对照原话，检查日期和时间。
只回一行修正版。
没写几点就写“时间待确认”。
```

新建对话，粘贴[原来的两行](#practice-copy)，请它核对提醒。看它有没有照规则回一行，并确认文件没变。如果没按要求做，先查规则文件的位置和工具加载的内容。

</details>

换个助手，批准方式会一样吗？把模型能用的工具、规则和权限合在一起，就是它的**运行环境（harness）**。

<a id="cli-3"></a>
### 动手练习 CLI-3：用第二个 harness 重跑同一个请求

**成果**　拿同一份副本试两个助手，说出它们在哪一步会先问你。

<details markdown="1">
<summary>怎么比较才看得出差别？</summary>

1. 各准备一份相同的副本，文件夹里只放副本。先查两边的费用和权限。
2. 一次只开一个助手，粘贴同一段[只读要求](#practice-copy)。记下日期、版本、模型、服务商和登录方式。别记密码或密钥。
3. 比一比沙箱范围、何时要批准、回复格式和文件有没有变。模型不同也会影响答案，别把所有差别都算在工具上。

</details>

<a id="cli-4"></a>
### 动手练习 CLI-4：用假凭证观察认证失败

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

## ✅ 进 A2 前的自我检查

- [ ] 我能说明为什么要留下“星期五前”、拿掉 `15:00`。
- [ ] 我知道模型能提出改法，助手拿到权限后才能改文件。
- [ ] 如果有练习改文件，我确认只有第二行变了，也把它还原了。

下次改提醒，还要再说一次“别猜时间”吗？到 [A2 把写法存起来](A2-cli-workflow.zh-Hans.md)。也可以回看 [CLI 助手指南](../../resources/cli-agents-guide.zh-Hans.md)。

> **安全提醒**　练习文件夹只放示例。密码、密钥和登录信息别贴进对话、问题反馈或日志，也别提交到 Git。
