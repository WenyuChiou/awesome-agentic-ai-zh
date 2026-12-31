# B1 — 想做一个自己的工具，怎么跟助手说？

> [繁體中文](./A1-cli-intro.md) | **简体中文** | [English](./A1-cli-intro.en.md)

<a id="b1--第一次用-coding-agent改出自己的记账本"></a>
<a id="b1--请助手改一行改错了怎么还原"></a>
<a id="a1--请助手改一行改错了怎么还原"></a>
<a id="a1--选一个-cli-agent安全地完成第一个小任务"></a>

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

> <a href="../../stages/tools-and-skills.zh-Hans.md">← Stage 3 工具与技能</a> · **路线 B · 用 Coding Agent** · [下一站：B2](A2-cli-workflow.zh-Hans.md)

想约朋友吃饭，在群里问“哪天有空？”大家陆续回复，最后还是得一条一条往回找，自己数哪天最多人能到。

如果有个小网页帮你数，会不会省事一点？想做东西的时候，最难的常常是说清楚自己要什么。这一站，你会请**程序开发助手（Coding Agent）** 陪你想清楚，再做一个草稿。

<a class="aaz-live-demo" href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/zh-Hans/examples/dinner/B1/index.html"><img src="../../examples/dinner/screens/B1.zh-Hans.png" alt="约饭网页的草稿。周五 1 人、周六 3 人、周日 2 人，建议约周六，大勇还没回复。" width="560" /></a>

**草稿大概长这样。** <a href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/zh-Hans/examples/dinner/B1/index.html">打开来点点看</a>，再[开始做自己的](#dinner-ask)。还没有助手，可以先[挑一个](#choose-cli)。

## 📌 学习目标

- 把想要的工具，说成助手听得懂的需求。
- 请助手先问问题，再整理成一份说明。
- 做出一个能打开的草稿，自己核对数字。
- 找出草稿还缺什么，留到下一站再改。

![B1 想清楚，B2 守规则，B3 接工具，B4 串流程，共用章节放手跑，B5 做完成。](../../resources/diagrams/dinner-roadmap.zh-Hans.png)

路线 B 都在做同一个约饭网页。这一站先有草稿，到 B5 才交给朋友用。

## 🚪 进入条件

做完 Stage 0–3，准备一台电脑，和一个能打开文件夹的助手。**不用会写代码，也不用输命令。** 只有手机或聊天 App？可以先走[路线 A](../../branches/for-everyday-users.zh-Hans.md)。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

- 第一次大约 40 分钟，不含安装助手。
- 登录和额度因助手而异。这里会用到十几次短对话，按量付费的话，建议先看一下余额。
- 草稿只在你的电脑上，用浏览器打开不收费，也不用联网。

</details>

<a id="你现在只要做这件事"></a>
<a id="choose-cli"></a>
<a id="根据已有条件选择入口"></a><a id="依现有条件选入口"></a><a id="你平常在哪里工作"></a>
## 🧭 你想在哪里用？

能打开文件夹、帮你创建文件的助手就可以。选手头有的就好。

<img src="../../resources/ui/course/developer.webp" width="28" height="28" alt="" align="absmiddle" /> **桌面版或编辑器（建议）**　可以试试 [ChatGPT 桌面版](https://learn.chatgpt.com/docs/app)里的 Codex，或 [Google Antigravity](https://antigravity.google/)。平常用 VS Code，里面就有 [GitHub Copilot](https://code.visualstudio.com/docs/agents/overview)。[Grok Build](https://docs.grok.com/build)（原 Cursor）也可以。

<img src="../../resources/ui/course/terminal.webp" width="28" height="28" alt="" align="absmiddle" /> **终端（可选）**　如果你习惯输命令，可以用**命令行界面（Command-Line Interface，CLI）**，例如 Claude Code、Codex CLI、OpenCode、Copilot CLI 或 Antigravity CLI。

<details markdown="1">
<summary>还没选工具，或没有这些账号？依手边条件挑一个</summary>

<table align="center">
<thead>
<tr><th scope="col">你手边有什么</th><th scope="col">先试哪个工具</th></tr>
</thead>
<tbody>
<tr><th scope="row">Anthropic 账号或应用程序接口（Application Programming Interface，API）</th><td><a href="https://code.claude.com/docs/en/quickstart"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code</a></td></tr>
<tr><th scope="row">ChatGPT 或 OpenAI API</th><td><a href="https://learn.chatgpt.com/docs/codex/cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex</a></td></tr>
<tr><th scope="row">GitHub 账号</th><td><a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> GitHub Copilot</a>，先确认你的套餐能不能用。</td></tr>
<tr><th scope="row">个人 Google 账号</th><td><a href="https://antigravity.google/product/antigravity-cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI</a><br>免费版、Plus、Google AI Pro 和 Ultra 都能选 <a href="https://antigravity.google/docs/models/">Gemini Helium</a>。先试默认的 High。</td></tr>
<tr><th scope="row">已有 Gemini CLI 使用权</th><td><a href="https://geminicli.com/docs/"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI</a><br>先确认公司的 Code Assist 授权，或原有的付费 API 密钥、Vertex AI 设置是否仍可用。</td></tr>
<tr><th scope="row">想自己选模型服务，或申请不到上面的账号</th><td><a href="https://opencode.ai/docs/">OpenCode</a>、<a href="https://goose-docs.ai/">goose</a>、<a href="https://aider.chat/docs/">Aider</a>、<a href="https://docs.pi.dev/latest">Pi</a></td></tr>
<tr><th scope="row">想在自己电脑跑模型</th><td><a href="https://ollama.com/">Ollama</a>，还要搭配上面的助手才能改文件。</td></tr>
</tbody>
</table>

<small>[Google 账号适用范围](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals) · 2026-12-18 UTC · Helium 2026-12-20 UTC</small>
</details>

## 🧩 先认识五个核心词

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什么时候用</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" nowrap>动手前</th><td><strong>Coding Agent（程序开发助手）</strong></td><td>能在你的电脑上读文件、写文件、运行程序的助手。</td><td>你说想要什么，它问问题、写出草稿。</td></tr>
<tr><td><strong>需求（Requirement）</strong></td><td>谁要用、遇到什么麻烦、怎样才算做好。</td><td>写进 <code>plan.txt</code>，后面几站都会用到。</td></tr>
<tr><td><strong>工作文件夹（Workspace）</strong></td><td>这次开给助手用的文件夹。</td><td>新建一个空的 <code>dinner</code>，别开整个桌面。</td></tr>
<tr><td><strong>权限（Permission）</strong></td><td>哪些事它可以直接做，哪些要先问你。</td><td>讨论时先不让它改文件，说好了再开放。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>动手时</th><td><strong>草稿（Prototype）</strong></td><td>先做出最简单、能试的样子，还不是成品。</td><td>一个网页文件，打开来核对三天的人数。</td></tr>
</tbody>
</table>
</div>

## 📚 必读

看你选的助手就好。先找怎么打开文件夹，还有改文件前会不会问你。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude Code**　<a href="https://code.claude.com/docs/en/quickstart">入门</a>、<a href="https://code.claude.com/docs/en/permission-modes">权限模式</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> **Codex**　<a href="https://learn.chatgpt.com/docs/app">桌面版</a>、<a href="https://learn.chatgpt.com/docs/codex/cli">CLI 入门与设置</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> **Grok Build（原 Cursor）**　<a href="https://docs.grok.com/build/agents-window/help/ai-features/agent">助手模式</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> **GitHub Copilot**　<a href="https://code.visualstudio.com/docs/agents/run/review-code-edits">在 VS Code 看改动</a>、<a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli">Copilot CLI</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> **OpenCode**　<a href="https://opencode.ai/docs/agents/">内置助手</a>
- **Google**　<img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <a href="https://antigravity.google/docs/plan">Antigravity 规划模式</a>、<a href="https://antigravity.google/docs/cli/modes/">Antigravity CLI 模式</a>、<img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> <a href="https://geminicli.com/docs/cli/plan-mode/">Gemini CLI 规划模式</a>

## 🛠 动手练习

> **安全提醒**　练习用假名就好。密码、密钥和朋友的电话别贴进对话，也别放进文件夹。

<a id="dinner-ask"></a>
<a id="practice-copy"></a><a id="练习-1先看不改"></a>
### 练习 1：先说想要什么，请它问你

直接说“帮我做一个约饭工具”，助手也会动手，只是很多事得用猜的。建议先聊几句。

**① 在桌面新建一个空文件夹，取名 `dinner`。** 接着用助手打开它，通常选“打开文件夹”就可以。

**② 粘贴这段话。** 现在只是讨论，可以先设成[只看不改](#permission-modes)。

```text
我想做一个小网页，
帮我找出哪一天
最多朋友有空吃饭。

先不要写代码。
请先问我三个问题，
一次问一个，
帮我想清楚要做什么。
```

**③ 照你的情况回答。** 每个助手问的不太一样，可以参考这张表。

<table align="center">
<thead><tr><th scope="col">它可能会问</th><th scope="col">这次可以这样回</th></tr></thead>
<tbody>
<tr><td>谁会用？</td><td>只有我自己。朋友在群里回复，我再输入。</td></tr>
<tr><td>有哪几天可以选？</td><td>先放周五、周六、周日。</td></tr>
<tr><td>还没回复的人怎么算？</td><td>不算有空，另外列出名字。</td></tr>
<tr><td>数据要存起来吗？</td><td>这次先不用。</td></tr>
</tbody>
</table>

**“还没回复”要特别说清楚。** 如果没讲，助手把它当成有空，算出来的日子就不一样了。

**④ 请它整理成一份说明。** 这一步会创建文件，先照[这张表](#switch-mode)开放修改。

```text
请把我们说好的事
存成 plan.txt。
分成四段：
谁会用、
想解决什么麻烦、
这次先不做什么、
怎样才算做好。
先不要做网页。
```

打开 `plan.txt` 看一次，写得不对就请它改。内容大概会像这样。

```text
谁会用：我自己
麻烦：要翻消息，
自己数谁哪天有空
先不做：存数据、
让朋友自己填
怎样算做好：
看得到每天几人有空，
没回的另外列名字
```

“先不做什么”很有用。少了它，助手可能一次做太多。

<a id="dinner-first"></a>
<a id="cli-1"></a>
<a id="动手练习-cli-1在-demo-repo-里先读取再做一个可撤销的小改动"></a><a id="动手练习-cli-1在-demo-repo-内先读取再做一个可复原的小改动"></a><a id="动手练习-cli-1改一行再还原副本"></a><a id="练习-2改一行再还原"></a>
### 练习 2：做一个草稿，自己数一次

**① 请它照着说明做。**

```text
请照 plan.txt
做一个草稿。
只要一个文件，
叫 index.html。
不用安装东西，
也不用联网，
用浏览器就能打开。
做好后告诉我怎么开。
```

如果它想安装东西，可以先按拒绝，提醒它“只要一个网页文件”。

`index.html` 就是这个网页。里面的程序看不懂没关系，先看打开以后对不对。

**② 打开 `dinner` 文件夹，双击 `index.html`。** 接着把这些回复填进去。

<table align="center">
<thead><tr><th scope="col">朋友</th><th scope="col">周五</th><th scope="col">周六</th><th scope="col">周日</th></tr></thead>
<tbody>
<tr><th scope="row">小安</th><td>有空</td><td>有空</td><td>没空</td></tr>
<tr><th scope="row">阿哲</th><td>没空</td><td>有空</td><td>有空</td></tr>
<tr><th scope="row">小雨</th><td>没空</td><td>有空</td><td>有空</td></tr>
<tr><th scope="row">大勇</th><td>还没回</td><td>还没回</td><td>还没回</td></tr>
</tbody>
</table>

**③ 先别看答案，自己数一次。** 周五 **1 人**、周六 **3 人**、周日 **2 人**，所以是周六。大勇要列在“还没回”。

跟你数的一样就对了。画面可以不同。

**数字不一样呢？** 把你数的和看到的都告诉它，比只说“算错了”有用。

```text
周日我数是 2 个人，
阿哲和小雨。
网页显示 3 个人。
请先说明为什么，
再修改。
```

<a id="dinner-change"></a>
<a id="ledger-b1"></a><a id="练习-3午餐可以报销晚餐呢"></a>
### 练习 3：多试几下，草稿还缺什么？

这次先找出问题，还不用急着改。

**① 大勇说他只有周日可以。** 改好他的三格，再数一次。周六 3 人，周日也是 **3 人**。草稿两天都有标出来吗？

**② 刷新网页。** 刚才改的还在吗？

**③ 想想这次的情况。** 小安是寿星，一定要到。草稿知道这件事吗？

**④ 把发现记下来。** 你的草稿可能不太一样，写自己看到的就好。

```text
先不要改网页。
请在 plan.txt 最后
加一段“还缺什么”：

1. 两天一样多时，
   只标出其中一天
2. 刷新后，
   填好的都不见了
3. 不能指定
   谁一定要到
```

**为什么不现在一次改完？** 三件事一起改，哪里坏了会很难找。下一站会先教你留一份旧的，再一次改一件。

## 🌱 换成自己的事

**群里也能投票，为什么还要自己做？** 只想知道哪天最多人，投票就够了。有“寿星一定要到”这种自己的条件，就适合自己做。

还有什么事，每次都要自己数、自己对？可以写下这三句，再做一次练习 1。

```text
我常常要：
麻烦的地方是：
做好的话，我会看到：
```

## 🔐 我的助手能读什么、改什么？

<a id="permission-modes"></a>
<details markdown="1">
<summary>怎么让助手先看不改？</summary>

找你在用的助手就好。用终端的话，先输入 `cd` 和一个空格，把 `dinner` 文件夹拖进去，按 Enter，再启动助手。

| 助手 | 这次练习可以怎么设置？ |
|:---|:---|
| <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | `claude --permission-mode plan` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI | `codex --sandbox read-only --ask-for-approval never` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> ChatGPT 桌面版的 Codex | 输入 `/plan`，打开 plan mode |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build（原 Cursor） | 对话框选 **Ask**（终端按 `Shift+Tab`） |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot（VS Code） | 助手选 **Ask** |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | 按 `Shift+Tab`，切到 plan mode |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | 按 `Shift+Tab`，切到 **Plan**（1.x 版按 `Tab`） |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity 桌面版 | 在提示词前面加 `/plan` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI | `agy --mode=plan` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | `gemini --approval-mode=plan` |

<small>设置方式核对 · 2026-12-22 UTC</small>

</details>

<details markdown="1">
<summary>只读也有漏洞吗？</summary>

- **Claude Code** 的 `plan` 会挡下改文件工具，但它查资料时运行的命令仍可能动到文件。它拿出计划问你要不要开始时，一同意就会离开只读。
- **Codex** 的只读挡得住写入，但它仍读得到其他文件夹。
- **OpenCode** 默认可以读写工作文件夹以外的地方。
- **ChatGPT 桌面版**和 **Antigravity** 的 `/plan` 是请它先提做法，再动手。[ChatGPT](https://learn.chatgpt.com/docs/reference/slash-commands) 和 [Antigravity](https://antigravity.google/docs/plan) 的说明都没有说会锁住文件。

**只打开这个文件夹，就只能读这里吗？** 还要看工具权限。练习文件夹只放示例，别放密码和真实数据。

</details>

[回练习 1，先说想要什么](#dinner-ask)

<a id="switch-mode"></a><a id="cli-2下次还要提醒它别猜时间吗"></a>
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
- Codex CLI 用 `codex --sandbox read-only --ask-for-approval on-request` 打开。命令核对自 0.180.0 的 `codex --help`。
- Antigravity CLI 想每次打开都先问你，就输入 `/config`，把 **Agent Mode** 设成 `default`。
- Grok Build 换模式时，会从新的对话开始。要接着谈的话，先复制它刚才的回答，换好再贴回去。

</details>

[回练习 1，整理成说明](#dinner-ask)

<a id="cli-2"></a><a id="动手练习-cli-2让项目规则被正确读取"></a><a id="动手练习-cli-2让项目规则被正确读到"></a>
<a id="cli-3"></a><a id="cli-3换个助手它也会先问我吗"></a><a id="动手练习-cli-3用第二个-harness-重跑同一个请求"></a><a id="cli-4登录了怎么还是不能修改文件"></a>
<a id="cli-4"></a><a id="cli-4登录了怎么还是不能改文件"></a><a id="动手练习-cli-4用假凭证观察认证失败"></a>

<a id="-助手没按预期做"></a><a id="-卡住了先看是哪一种"></a>
## 🙋 需要帮忙吗？

<details markdown="1">
<summary>网页打不开，或助手没照预期做？</summary>

- **打开是一堆代码**　你可能用文字编辑器开了。在文件上点右键，选“打开方式”，再选浏览器。
- **网页一片空白，或按了没反应**　告诉助手你按了哪里、看到什么，请它先找原因再改。
- **改了却没变**　先刷新网页，再确认打开的是 `dinner` 里的 `index.html`。
- **想传给朋友自己填**　这一版还不行。朋友打开的是另一份，填了你也看不到，先由你输入就好。
- **说“尚未登录”**　先检查账号，不用动权限。
- **说“不允许写入”**　你可能还在只看不改的模式。切到[可以改文件的模式](#switch-mode)就好，别急着全部开放。
- **做了一堆你没要的功能**　请它看 `plan.txt` 的“先不做什么”，把多的拿掉。
- **想读别的文件夹**　可以按拒绝，再确认你只开了 `dinner`。

</details>

## 📖 想多懂一点？这些都免费

先挑一个就好。论文是英文的，看开头的摘要就够。

<table align="center">
<thead><tr><th scope="col">你可能会想问</th><th scope="col">可以看这个</th></tr></thead>
<tbody>
<tr><th scope="row">一件大事，怎么拆小？</th><td>课程　<a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-CN/07-planning-design/README.md">微软：规划设计</a><br>简体中文，有视频。先看“任务分解”。</td></tr>
<tr><th scope="row">需求可以写到多完整？</th><td>GitHub　<a href="https://github.com/github/spec-kit">spec-kit</a><br>先写规格再动手的工具。看它分成哪几步。</td></tr>
<tr><th scope="row">没说清楚，会怎样？</th><td>论文　<a href="https://arxiv.org/abs/2505.13360">What Prompts Don't Say</a><br>没写的要求，模型约四成会自己猜到。换个模型，更容易出错。</td></tr>
</tbody>
</table>

<small>内容核查 · 2026-12-30 UTC</small>

## 🎯 精选 Projects

想比较各家助手，可以看 [CLI 助手指南](../../resources/cli-agents-guide.zh-Hans.md)。

星号是这份教材的推荐度，先看跟你有关的五颗星就好。**沙箱（Sandbox）** 会限制助手能碰哪些文件。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精选 Coding Agent" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分类</th><th scope="col">Project</th><th scope="col">推荐度</th><th scope="col">适合谁</th><th scope="col">先注意什么</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方工具</th><td><a href="https://github.com/anthropics/claude-code"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>使用 Anthropic 服务</td><td>启用操作前确认</td></tr>
<tr><td><a href="https://github.com/openai/codex"><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> codex</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>已有 ChatGPT 或 OpenAI 账号</td><td>先看它改文件前会不会问你</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> gemini-cli</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>已有 Gemini CLI 使用权</td><td>先查登录方式与沙箱</td></tr>
<tr><td><a href="https://github.com/xai-org/grok-build"><img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> grok-build</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想在终端里用 Grok Build</td><td>先在练习文件夹试用</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">可换模型服务的助手</th><td><a href="https://github.com/anomalyco/opencode"><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> opencode</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想切换模型服务</td><td>规则文件和权限分开设置</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose"><img class="aaz-brand-icon" src="../../resources/ui/brands/goose.svg" alt="" width="24" height="24" align="absmiddle" /> goose</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想在终端和桌面操作</td><td>只开需要的扩展</td></tr>
<tr><td><a href="https://github.com/Aider-AI/aider">aider</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>用 Git 比对修改</td><td>每次改完会自动用 Git 存一版</td></tr>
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

<a id="a1-check"></a><a id="-进-a2-前的自我检查"></a>

## ✅ 进 B2 前的自我检查

- [ ] 我的 `plan.txt` 写了谁会用、解决什么、先不做什么、怎样算做好。
- [ ] 我自己数过三天的人数，跟草稿一样。
- [ ] 还没回复的人有另外列出来，没有算成有空。
- [ ] 我记下了草稿还缺什么。

明天开新对话，请助手把缺的补上。它还记得“没回复不算有空”吗？到 [B2](A2-cli-workflow.zh-Hans.md) 看看怎么不用每次重讲。
