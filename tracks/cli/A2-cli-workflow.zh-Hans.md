# B2 — 开新对话，助手怎么又忘了？

> [繁體中文](./A2-cli-workflow.md) | **简体中文** | [English](./A2-cli-workflow.en.md)

<a id="b2--改一次记账本就要重新交代一次吗"></a>
<a id="b3--每次都要重讲一次吗"></a>
<a id="a2--让-cli-agent-每次都按同一套方法做事"></a>
<a id="a2--换一则通知还要重讲一次吗"></a>
<a id="a2--让-cli-agent-每次都照同一套方法做事"></a>

> [← B1 想清楚](A1-cli-intro.zh-Hans.md) · **路线 B · 用 Coding Agent** · [下一站：B3 接工具](../../stages/05-claude-code-ecosystem.zh-Hans.md)

<!-- freshness: canonical=tracks/cli/A2-cli-workflow.md; verified_on=2026-12-18; scope=cli-tools,skills,permissions,maintenance; max_age_days=90 -->

草稿还缺三样东西。隔天你开一个新对话，请助手补上，它却把还没回复的大勇也算成有空。昨天明明说过了。

助手看得到的，主要是这次说的话、它打开的文件，还有它会自动读的规则。Claude Code 会自己记一些事，但记什么由它决定。这一站，你会把该记住的事存成文件，再把草稿补好。

## 📌 学习目标

- 知道助手这次看得到什么，还要补什么给它。
- 把每次都适用的约定，存成一份规则。
- 一次只改一件事，改坏了能回到上一版。
- 把核对的步骤存成 **Skill**，下次一句话就能用。

## 🚪 进入条件

接着用 [B1](A1-cli-intro.zh-Hans.md) 的 `dinner` 文件夹，里面要有 `plan.txt` 和 `index.html`。中途加入的话，可以[下载约饭练习包](../../examples/dinner/dinner.zh-Hans.zip)，解压后把里面的 `B1` 复制到桌面，改名成 `dinner`。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

约一小时。请助手做事的部分，照你的套餐计算额度。

</details>

## 🧩 先认识四个核心词

<p align="center"><img src="../../resources/ui/course/prompt.webp" width="26" height="26" align="absmiddle" alt=""> 这次说的话 &nbsp; ＋ &nbsp; <img src="../../resources/ui/course/reading.webp" width="26" height="26" align="absmiddle" alt=""> 规则 &nbsp; ＋ &nbsp; <img src="../../resources/ui/course/tools.webp" width="26" height="26" align="absmiddle" alt=""> 核对步骤</p>

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什么时候用</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" nowrap>交代时</th><td><strong>上下文（Context）</strong></td><td>助手这次看得到的所有东西。</td><td>挑出它真正需要的，就是<strong>上下文工程（Context Engineering）</strong>。</td></tr>
<tr><td><strong>项目规则（Project Instructions）</strong></td><td>每次都适用的约定，开新对话时会自动读。</td><td>像是“没回复的人不算有空”。</td></tr>
<tr><td><strong>技能（Skill）</strong></td><td>像一份食谱，把步骤留到需要时再用。</td><td>这次用来核对日期和人数。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>改坏时</th><td><strong>还原（Restore）</strong></td><td>改得不满意，就换回之前的版本。</td><td>先用复制文件来练习。</td></tr>
</tbody>
</table>
</div>

**该写在哪里？** 想想你下次还要不要再说一遍。

<table align="center">
<thead><tr><th scope="col">你想说的事</th><th scope="col">放在哪里</th></tr></thead>
<tbody>
<tr><td>这次加上“清空”按钮</td><td>直接说，用一次就好</td></tr>
<tr><td>没回复的人不算有空</td><td>规则，每次都要记得</td></tr>
<tr><td>改完要核对哪四件事</td><td>Skill，需要时再拿出来</td></tr>
</tbody>
</table>

## 📚 必读

选你用的助手就好。先找出规则文件的名字，再看它会去哪个文件夹找 Skill。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude Code**　<a href="https://code.claude.com/docs/en/memory">规则</a>、<a href="https://code.claude.com/docs/en/skills">Skill</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> **Codex**　<a href="https://learn.chatgpt.com/docs/agent-configuration/agents-md">规则</a>、<a href="https://learn.chatgpt.com/docs/build-skills">Skill</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> **Grok Build（原 Cursor）**　<a href="https://docs.grok.com/build/agents-window/rules">规则</a>、<a href="https://docs.grok.com/build/agents-window/skills">Skill</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> **GitHub Copilot**　<a href="https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference">VS Code 的规则</a>、<a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions">Copilot CLI 的规则</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> **OpenCode**　<a href="https://opencode.ai/docs/instructions/">规则</a>、<a href="https://opencode.ai/docs/skills/">Skill</a>
- **Google**　<img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <a href="https://antigravity.google/docs/customization-discovery/">Antigravity</a>、<img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> <a href="https://geminicli.com/docs/cli/gemini-md/">Gemini CLI</a>

Hugging Face 也有免费的 <a href="https://huggingface.co/learn/context-course/en/unit1/introduction">Skills 入门</a>和<a href="https://huggingface.co/learn/context-course/en/unit1/building-skills">第一个 Skill</a>，英文，会用到 Python。

<a id="ledger-b2"></a><a id="-先认识三个核心词"></a>

## 🛠 动手练习

<a id="cli-5"></a>
<a id="动手练习-cli-5做一张最小项目规则卡"></a>
<a id="cli-5整理两则通知"></a><a id="cli-5用同一条规则整理两则通知"></a>
### 练习 1：存一份规则，开新对话试试

**① 找出你的助手要读哪个文件名。** 用 Codex 是 `dinner/AGENTS.md`，用 Claude Code 是 `dinner/CLAUDE.md`。

<div class="reader-table-picker" align="center" markdown="1">

| 助手 | 规则文件 | Skill 文件夹（练习 3 用） |
|:---|:---|:---|
| <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | `CLAUDE.md` | `.claude/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build（原 Cursor） | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot（VS Code） | `AGENTS.md` | `.github/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | `GEMINI.md` | `.agents/skills/` |

</div>

<small>文件名和位置核对 · 2026-12-22 UTC · Grok Build 和 Antigravity 读过官方文档，没有实测</small>

**② 把这几行存进规则文件。** 建议[请助手保存](A1-cli-intro.zh-Hans.md#switch-mode)。用记事本保存，文件名常多出 `.txt`，助手读不到。

```markdown
没回复的人不算有空，
另外列出名字。
两天一样多就都列出，
由我决定。
一次只改我说的那件事。
```

**③ 开一个新对话，先考考它。**

```text
先不要改文件。
1. 两天一样多人时，
   谁来决定？
2. 没回复的人怎么算？
3. 你从哪个文件
   知道的？
```

你没有再提醒，它也该回答“由你决定”，还说得出是规则文件写的。

<details markdown="1">
<summary>开新对话后没照做，怎么查？</summary>

先确认开的是 `dinner`，再对照上表检查文件名和位置。有些助手要重新打开文件夹才会读规则。也可以直接问它“这次读到了哪些规则文件？”用 Claude Code 的话，输入 `/memory` 就能看规则文件，也能看它自己记了什么。

<small><a href="https://code.claude.com/docs/en/memory">Claude Code 官方说明</a>核查 · 2026-12-31 UTC · 没有实测</small>

</details>

<details markdown="1">
<summary>规则要写多长？</summary>

建议先写五条以内。每次开对话都会读一遍，写太长，重要的反而容易被忽略。

助手又犯同样的错，再补一条。那条规则很久没用到，就删掉。换了新模型，也可以[把规则变短](../../stages/review-and-trim.zh-Hans.md#trim)。

**规则只是提醒，不是门锁。** 一定要挡住的事，要靠权限设置。这部分在 [B、C 共用](../../stages/harness-and-loop.zh-Hans.md#boundaries)会练到。

</details>

<a id="one-change"></a>
### 练习 2：把草稿补好，一次改一件

**① 先留一份旧的。** 复制 `index.html`，把副本改名成 `index-1.html`。接下来每补好一样，就再留一份，数字往上加。

**② 先补上保存。**

```text
请只改 index.html，
这次只做一件事：
刷新后，
填好的回复还要在。
也请加一个
“清空”按钮。
```

表格空了，先照 [B1 的表](A1-cli-intro.zh-Hans.md#dinner-first)填好。改一格再刷新。还在就改回来，换下一件。

**③ 再补同票。** 把大勇改成只有周日有空，周六和周日就都是 **3 人**。

```text
请只改 index.html，
这次只做一件事：
两天一样多人时，
两天都要标出来。
```

**④ 最后补寿星。**

```text
请只改 index.html，
这次只做一件事：
让我选一位
“一定要到”的朋友。
他没空的日子
就不要推荐。
```

选小安，应该只剩**周六**，因为他周日没空。取消选择，两天又都会标出来。

<a class="aaz-live-demo" href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/zh-Hans/examples/dinner/B2/index.html"><img src="../../examples/dinner/screens/B2.zh-Hans.png" alt="周六和周日都是 3 人，两天都标成推荐，由你决定。下面可以选一位一定要到的朋友。" width="560" /></a>

可以跟<a href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/zh-Hans/examples/dinner/B2/index.html">补好的网页</a>对照，画面不同没关系。

**改坏了呢？** 把现在的 `index.html` 删掉，复制前一份，改名回 `index.html`，再刷新。建议现在就试一次，之后就不会慌。

<details markdown="1">
<summary>回复存在哪里？</summary>

存在这台电脑的浏览器里。换一台电脑、换一个浏览器，或清除浏览记录，就看不到了。要把回复给别人，会用到 B3 的文件。

</details>

<a id="shopping-skill"></a><a id="练习-2把分享前检查做成-skill"></a><a id="练习-2把列买菜清单的步骤做成-skill"></a><a id="练习-2把记账本的检查步骤做成-skill"></a>

### 练习 3：把核对步骤做成 Skill

刚才改了三次，每次都要自己数、自己比。写下步骤，下次请助手照着做。

**① 创建文件夹。** 照练习 1 的表，在 Skill 文件夹里新建 `check-dinner`。以 Codex 为例，文件会放在 `dinner/.agents/skills/check-dinner/SKILL.md`。找不到用点开头的文件夹？请助手创建。

**② 把这段存成 `SKILL.md`。**

```markdown
---
name: check-dinner
description: >-
  改完约饭网页，
  或换了一批回复后，
  核对日期和人数。
---

只核对，不改文件。

1. 从原始回复自己数，
   每天几个人有空？
2. 哪几天可以推荐？
   一样多就都列出来。
3. 谁还没回复？
4. 跟网页上的比，
   哪里不一样？

用表格列出
“我数的”和“网页”。
看不到网页的话，
请我把数字贴给你。
```

`description` 要说明**什么时候用**，助手会靠它决定要不要拿出来。

**③ 开新对话，用一句话试试。** 先不提 Skill 的名字。

```text
我刚改了约饭网页，
帮我核对一下。

小安：周五、周六有空
阿哲：周六、周日有空
小雨：周六、周日有空
大勇：周日有空

网页显示周五 1、
周六 3、周日 3。
```

往上翻，看它列出的动作里有没有 `check-dinner`。只看到正确的数字，还不能确定它用了 Skill。没出现的话，先核对文件夹名称和两行 `---`，再指名请它用一次。

<a id="动手练习-cli-8做一张-portable-prompt-对照卡"></a><a id="cli-8"></a><a id="练习-3换一个助手做法带着走"></a>

### 练习 4：换一个助手，做法带着走

换个助手前，先照练习 1 的表，看它的规则文件和 Skill 要放哪里。位置不同就各复制一份过去。再用它打开同一个 `dinner`，问练习 1 的三个问题，答案应该一样。

<details markdown="1">
<summary>两个助手要读不同的文件名，怎么只维护一份？</summary>

把规则写在 `AGENTS.md` 就好。Claude Code 从 2.1.277 版起，找不到 `CLAUDE.md` 就会改读 `AGENTS.md`。

<small><a href="https://code.claude.com/docs/en/memory#agents-md">官方说明</a>核查 · 2026-12-31 UTC · 没有实测</small>

版本比较旧，或已经有 `CLAUDE.md`，就在 `CLAUDE.md` 里加这一行，指过去：

```text
@AGENTS.md
```

以后只改 `AGENTS.md`，两边都会更新。

</details>

<a id="动手练习-cli-7把大任务拆成看得见的小步骤"></a><a id="动手练习-cli-7把大任务切成看得见的小步骤"></a><a id="选做让提醒更像自己写的"></a><a id="cli-7"></a>
<a id="test-rules"></a><a id="cli-6"></a>
<a id="动手练习-cli-6用-skill-检查讲义链接"></a><a id="动手练习-cli-6把重复-review-做成-skill"></a>
## 🧭 还想学什么？

- **复制文件有点麻烦**　可以改用 [Git 记下每一版](shopping-list-lab.zh-Hans.md#save-point)。
- **想做一个分享前检查的 Skill**　看 [GitHub 选做练习](github-lab.zh-Hans.md#share-check)。
- **想让助手用我的语气写消息**　看[路线 A 的 A3](../personal/A3-save-the-method.zh-Hans.md#skill-tone)。<a id="style-practice"></a>
- **规则写了，它还是不听**　到 [B、C 共用](../../stages/harness-and-loop.zh-Hans.md#harness)，加一道每次都会跑的检查。

## 📖 想多懂一点？这些都免费

先挑一个就好。论文是英文的，看开头的摘要就够。

<table align="center">
<thead><tr><th scope="col">你可能会想问</th><th scope="col">可以看这个</th></tr></thead>
<tbody>
<tr><th scope="row">助手还会看哪些东西？</th><td>课程　<a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-CN/12-context-engineering/README.md">微软：上下文工程</a><br>简体中文，有视频。先看“上下文类型”。</td></tr>
<tr><th scope="row">别人的 Skill 怎么写？</th><td>GitHub　<a href="https://github.com/anthropics/skills">anthropics/skills</a><br>挑一个，打开它的 <code>SKILL.md</code>。</td></tr>
<tr><th scope="row">规则写越多越好吗？</th><td>论文　<a href="https://arxiv.org/abs/2602.11988">Evaluating AGENTS.md</a><br>完成率大多没变高，花费多两成以上。</td></tr>
</tbody>
</table>

<small>内容核查 · 2026-12-30 UTC</small>

## 🎯 精选 Projects

先找自己用的工具。星星是教材推荐度，不是 GitHub 星数。

> **安全提醒**　用别人的 Skill 前，先看过 `SKILL.md` 和附带的程序。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具与学习资源">
<table align="center">
<thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">来源</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">官方项目规则</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 哪份规则先读</div><div data-field="when"><strong>适用：</strong> 帮 Codex 写项目规则</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://learn.chatgpt.com/docs/agent-configuration/agents-md">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code <code>CLAUDE.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 什么该留给 Skill</div><div data-field="when"><strong>适用：</strong> 设置 Claude Code 的固定规则</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://code.claude.com/docs/en/memory">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI <code>GEMINI.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 哪些文件夹会套用规则</div><div data-field="when"><strong>适用：</strong> 替 Gemini CLI 补上项目说明</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://geminicli.com/docs/cli/gemini-md/">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 找不到规则时读哪个文件</div><div data-field="when"><strong>适用：</strong> 设置 OpenCode 的规则</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://opencode.ai/docs/instructions/">官方文档</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">官方 Skill 文档</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex/ChatGPT Build skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> SKILL.md 放哪里、怎么写</div><div data-field="when"><strong>适用：</strong> 第一次帮 Codex 写 Skill</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://learn.chatgpt.com/docs/build-skills">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎么启用和限制权限</div><div data-field="when"><strong>适用：</strong> 创建 Claude Code 的 Skill</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://code.claude.com/docs/en/skills">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 安装和启用时要同意什么</div><div data-field="when"><strong>适用：</strong> 管理 Gemini CLI 的 Skill</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://geminicli.com/docs/cli/using-agent-skills/">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 文件位置、字段和权限</div><div data-field="when"><strong>适用：</strong> 创建 OpenCode 的 Skill</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://opencode.ai/docs/skills/">官方文档</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">标准和易读示例</th><td><div data-field="entry"><strong>Agent Skills specification</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 一个 Skill 要有哪些字段</div><div data-field="when"><strong>适用：</strong> 想在别的工具沿用步骤</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://agentskills.io/specification">标准</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 官方插件怎么收录 Skill</div><div data-field="when"><strong>适用：</strong> 想分享自己的 Skill</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>skills</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 开发者怎么写短步骤</div><div data-field="when"><strong>适用：</strong> 比较不同写法</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/mattpocock/skills">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎么把工作拆成几个 Skill</div><div data-field="when"><strong>适用：</strong> 已经做过第一个 Skill</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">索引和提示词练习</th><td><div data-field="entry"><strong><code>awesome-claude-code</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 依用途找 Claude Code 资源</div><div data-field="when"><strong>适用：</strong> 想多看几个例子</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/hesreallyhim/awesome-claude-code">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>prompt-eng-interactive-tutorial</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 比较不同提示词的结果</div><div data-field="when"><strong>适用：</strong> 想把提示词写得更清楚</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/anthropics/prompt-eng-interactive-tutorial">官方 GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">项目整理工具</th><td><div data-field="entry"><strong><code>repomix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 把项目整理成一份文件</div><div data-field="when"><strong>适用：</strong> 想让助手一次读几份文档</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/yamadashy/repomix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>openwiki</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 替项目创建可更新的说明页</div><div data-field="when"><strong>适用：</strong> 要在大项目里找数据</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/langchain-ai/openwiki">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>

<small>工具文档、项目与授权核对 · 2026-12-18 UTC</small>

<a id="-进入-a3-前的自我检查"></a>
<a id="a2-check"></a>
<a id="-进入-stage-5-前的自我检查"></a><a id="-进-stage-5-前的自我检查"></a>
<a id="-进-b4-前的自我检查"></a>
## ✅ 进 B3 前的自我检查

- [ ] 开新对话时不用我提醒，助手也知道没回复不算有空。
- [ ] 刷新后回复还在，一样多的两天都会标出来。
- [ ] 选小安一定要到，只剩周六。
- [ ] 我试过回到上一版，也说得出规则和 Skill 差在哪里。

这次要约十个人，还要自己一格一格填吗？到 [B3](../../stages/05-claude-code-ecosystem.zh-Hans.md) 看看怎么把朋友的回复接进来。
