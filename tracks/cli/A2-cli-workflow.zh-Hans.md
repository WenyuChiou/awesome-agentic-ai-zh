# B2 — 改一次记账本，就要重新交代一次吗？

> [繁體中文](./A2-cli-workflow.md) | **简体中文** | [English](./A2-cli-workflow.en.md)

<a id="b3--每次都要重讲一次吗"></a>
<a id="a2--让-cli-agent-每次都按同一套方法做事"></a><a id="a2--换一则通知还要重讲一次吗"></a><a id="a2--让-cli-agent-每次都照同一套方法做事"></a>

> [← B1 改记账本](A1-cli-intro.zh-Hans.md) · **路线 B · 用 Coding Agent** · [下一站：B3 导入账单](../../stages/05-claude-code-ecosystem.zh-Hans.md)

<!-- freshness: canonical=tracks/cli/A2-cli-workflow.md; verified_on=2026-12-18; scope=cli-tools,skills,permissions,maintenance; max_age_days=90 -->

上一站，你已经能勾选要报销的费用了。现在买了一本 300 元的书，书店又退了 100 元。要怎么让网页算出你只花了 200 元？下次改版时，还要再跟助手解释一次吗？

## 📌 学习目标

- 分清楚这次要改的功能和每次都适用的规则。
- 加入分类和退款，核对净支出。
- 把检查步骤存成 **Skill**，开新对话试用。
- 看懂别人的 Skill 会读什么、运行什么。

## 🚪 进入条件

沿用 [B1](A1-cli-intro.zh-Hans.md) 的记账本。中途加入的话，把 `B1/index.html` 复制到空文件夹，以下用 `work` 称呼你的副本。开始前，可以先勾回早餐和午餐，确认能报 210 元。

[下载记账练习包](../../examples/ledger/ledger.zh-Hans.zip) · [从哪一版开始？](../../examples/ledger/README.zh-Hans.md)

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

约 45 分钟。存文件不花钱。请助手做事的部分，照你的方案计算额度，用完就停。

</details>

## 🧩 先认识三个核心词

<p align="center"><img src="../../resources/ui/course/prompt.webp" width="26" height="26" align="absmiddle" alt=""> 今晚的事 &nbsp; → &nbsp; <img src="../../resources/ui/course/reading.webp" width="26" height="26" align="absmiddle" alt=""> 项目规则 &nbsp; → &nbsp; <img src="../../resources/ui/course/tools.webp" width="26" height="26" align="absmiddle" alt=""> 买菜步骤</p>

- **单次提示（One-off Prompt）** 只说这次想改什么。例如“帮我加上分类”。
- **项目规则（Project Instructions）** 记下每次修改都适用的约定。像是“退款用负数，示例都用新台币”。
- **技能（Skill）** 像一份食谱，把步骤留到需要时再用。这次让助手照着核对金额。

## 📚 必读

**想先看别人怎么写？** 可以打开 [Anthropic 的范例](https://github.com/anthropics/skills)，在 `skills` 里选一个文件夹，读 `SKILL.md`。先看 `description` 说什么时候用，再看步骤会读哪些文件、运行哪些程序。遇到要上传数据或取得额外权限的步骤，建议先弄清楚用途。

可以比较 [Superpowers](https://github.com/obra/superpowers) 怎么拆解工作，再看 [Matt Pocock 的 Skills](https://github.com/mattpocock/skills) 怎么引导助手提问。这次只借用“少了数据先问”的做法，自己写进练习 2 就好。想跟着做，Hugging Face 有免费的 [Skills 入门](https://huggingface.co/learn/context-course/en/unit1/introduction) 和[第一个 Skill](https://huggingface.co/learn/context-course/en/unit1/building-skills)。

选你用的助手就好。先找出规则文件的名字，再看它会去哪个文件夹找 Skill。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude Code**　[规则](https://code.claude.com/docs/en/memory)、[Skill](https://code.claude.com/docs/en/skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> **Codex**　[规则](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[Skill](https://learn.chatgpt.com/docs/build-skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> **Grok Build（原 Cursor）**　[规则](https://docs.grok.com/build/agents-window/rules)、[Skill](https://docs.grok.com/build/agents-window/skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> **GitHub Copilot**　[VS Code 的规则](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)、[Copilot CLI 的规则](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> **OpenCode**　[规则](https://opencode.ai/docs/instructions/)、[Skill](https://opencode.ai/docs/skills/)
- **Google**　<img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> [Antigravity](https://antigravity.google/docs/customization-discovery/)、<img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/)

[Agent Skills 官方入门](https://agentskills.io/home)有一个 Skill 文件夹的示例。

<a id="ledger-b2"></a>

## 🛠 动手练习

<a id="cli-5"></a>
<a id="动手练习-cli-5做一张最小项目规则卡"></a>
<a id="cli-5整理两则通知"></a><a id="cli-5用同一条规则整理两则通知"></a>
### 练习 1：存一份规则，开新对话试试

**① 在下表找出你的助手。** 例如用 Codex，可以把规则放在 `work/AGENTS.md`。用 Claude Code 则是 `work/CLAUDE.md`。

<div class="reader-table-picker" align="center" markdown="1">

| 助手 | 规则文件 | Skill 文件夹（练习 2 用） |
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

**② 把这两行存进规则文件。** 可以自己加，或[让助手帮忙改文件](A1-cli-intro.zh-Hans.md#switch-mode)。如果里面已经有规则，加在最后就好。

```markdown
一律使用新台币。
退款以负数记录，
不要改动原始账单。
```

**③ 开新对话，加上退款与分类。**

```text
只改 index.html。
我想把消费分成餐饮、
书籍、交通和待分类。
请让我能输入退款。
一月买书花了 300，
后来退了 100，
两笔都不用报销。
打开就能看到这五笔，
缺省只勾早餐和午餐。
```

试着把买书和退款都归在书籍。书只花了 200 元，加上餐费，**净支出 560 元，可报销 210 元**。如果变成 760 元，看看退款那笔是不是少了一个负号。

![三餐加上买书和退款，明细中的 −100 元抵掉部分书款](../../examples/ledger/screens/B2.zh-Hans.png)

<details markdown="1">
<summary>开新对话后没照做，怎么查？</summary>

可以先确认开的是 `work`，再对照上表检查文件名和位置。有些助手需要重新打开项目才会读取规则。

</details>

<details markdown="1">
<summary>规则要写多长？</summary>

建议先写五条以内。每次开对话都会读一遍，写太长，重要的反而容易被忽略。

助手又犯同样的错，再补一条。那条规则很久没用到，就删掉。换了新模型，也可以[把规则变短](../../stages/review-and-trim.zh-Hans.md#trim)。

**规则只是提醒，不是门锁。** 一定要挡住的事，要靠权限设置。这部分在 [B、C 共用](../../stages/harness-and-loop.zh-Hans.md#boundaries)会练到。

</details>

<a id="shopping-skill"></a><a id="练习-2把分享前检查做成-skill"></a><a id="练习-2把列买菜清单的步骤做成-skill"></a>
### 练习 2：把记账本的检查步骤做成 Skill

只给助手网页和模拟账单，私人账单留在别处。挑出这次真正用得到的数据，就是**上下文工程（Context Engineering）** 的一种做法。

可以先读练习包里的 `check-ledger/SKILL.md`，再把整个 `check-ledger` 文件夹复制到上表的位置。找不到以点开头的文件夹？可以请助手在 `work` 里创建。以 Codex 为例，最后会有 `work/.agents/skills/check-ledger/SKILL.md`。

可以加上自己的检查，例如“取消午餐报销后，总额不变”。开新对话试试。

```text
我刚改了记账本。
可以用模拟数据，
核对退款和报销金额吗？
请列出检查过的项目，
也告诉我哪些得自己试。
```

在操作纪录找 `check-ledger`。只看到正确的数字，还不能确定它用了 Skill。助手不能加载 Skill 时，可以直接粘贴检查步骤。**网页自己算总额，Skill 则教助手怎么检查。**

下面两个选做练习沿用 B1 的买菜清单副本，练习用程序检查修改。只想做记账本，可以直接到练习 3。

<a id="test-rules"></a>
<details markdown="1">
<summary>选做｜改程序时，要怎么请助手自己跑测试？</summary>

做完 B4 的 Git 练习、修好到期日判断后，可以把下面五条加到规则文件。这几条只在请助手改程序时用。

```markdown
# 项目规则

1. 只改我说到的地方。
2. 没说要加考题，
   就不要动测试文件。
3. 改完执行
   python -m unittest
4. 没有全部通过就停，
   告诉我哪一题没过。
5. 不要自己提交，
   留给我看。
```

可以在练习副本中请它把原食谱改成 4 颗番茄、5 颗蛋。结果应该要买 2 颗番茄、5 颗蛋。看纪录里有没有跑测试，试完把原食谱改回来。

</details>

<a id="cli-6"></a>
<a id="动手练习-cli-6用-skill-检查讲义链接"></a><a id="动手练习-cli-6把重复-review-做成-skill"></a>

<details markdown="1">
<summary>选做｜用 Git 存好版本后，也可以做一个分享前检查的 Skill</summary>

做完 [B4 的 Git 练习](shopping-list-lab.zh-Hans.md#save-point)，确认没有其他改动，再试 `share-check`。

**① 创建技能文件。** 先按表中 Skill 路径建好缺少的文件夹。再建 `share-check`，打开后把下文存为 `SKILL.md`。

```markdown
---
name: share-check
description: >-
  要把项目分享给别人前，
  检查文件齐不齐、
  有没有个人信息。
---

只读，不改文件、不上传。

1. 读 README.txt。
   里面提到的文件，
   文件夹里都有吗？
2. 找找看有没有密码、
   电话或地址。
3. 执行
   git status --short
   还有哪些修改没提交？

每一项都写出结果，
附上文件名和行号。
有一项没过或没查到，
就不能说可以分享。
```

`name` 要和文件夹同名。`description` 说明**什么时候用**。

**② 只提交这份 Skill。** 示例用 `.agents/skills/`，请根据表格换成你的路径。

```bash
git add .agents/skills/share-check/SKILL.md
git commit -m "Add share-check skill"
```

接着试试助手能不能发现缺少的文件。在 `README.txt` 末尾加上这行，保存即可，先别提交。

```text
换菜单请看 menu.txt。
```

**③ 开新对话，问一句话。** 先不提 Skill 的名字，看它会不会自己用。

```text
这个文件夹
可以分享给家人了吗？
```

它应该说**还不行**，而且指出两件事。

- `README.txt` 第 5 行提到 `menu.txt`，但找不到这个文件。
- `README.txt` 有还没提交的修改。

**用到 Skill 了吗？** 看记录里有没有加载 `share-check` 或读取 `SKILL.md`。没记录就还不能确定。可以核对路径和两行 `---`，再指定 Skill 试试。

**④ 再试一次。** 运行 `git restore README.txt` 后，开新对话再问，三项都该通过。

</details>

<a id="动手练习-cli-8做一张-portable-prompt-对照卡"></a><a id="cli-8"></a>
### 练习 3：换一个助手，做法带着走

同一句话换个助手也能用，就叫**可移植提示词（Portable Prompt）**。

换个助手问问看，买书花 300 元，退了 100 元，书籍支出是多少？它有没有算成 400 元？

<details markdown="1">
<summary>两个工具要读不同的文件名，怎么只维护一份？</summary>

把规则写在 `AGENTS.md`，另一个文件只放一行，指过去就好。以 Claude Code 为例，`CLAUDE.md` 里写这一行：

```text
@AGENTS.md
```

以后只改 `AGENTS.md`，两边都会更新。

</details>

<a id="动手练习-cli-7把大任务拆成看得见的小步骤"></a><a id="动手练习-cli-7把大任务切成看得见的小步骤"></a><a id="选做让提醒更像自己写的"></a><a id="cli-7"></a>
## 🧭 还想学什么？

- **想先看计划**　[B5 的练习 3](A3-cli-production.zh-Hans.md#plan-first) 会先列计划，你同意了才动手。
- **想让助手用我的语气写消息**　看[路线 A 的选做题](../../branches/for-everyday-users.zh-Hans.md#learn-from-source)，用聊天 App 就能做。<a id="style-practice"></a>
- **规则写了，它还是不听**　到 [B、C 共用](../../stages/harness-and-loop.zh-Hans.md#harness)，加一道跑不掉的检查。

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
<tr><td><div data-field="entry"><strong><code>prompt-eng-interactive-tutorial</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 比较不同提示词的结果</div><div data-field="when"><strong>适用：</strong> 练习 3</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/anthropics/prompt-eng-interactive-tutorial">官方 GitHub repo</a></div></td></tr>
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
<a id="-进入-stage-5-前的自我检查"></a><a id="-进-stage-5-前的自我检查"></a>
<a id="-进-b4-前的自我检查"></a>
## ✅ 进 B3 前的自我检查

- [ ] 我知道退款为什么要填 −100，也能核对 560 和 210。
- [ ] 我能说明规则和 Skill 的差别，知道去哪里找运行纪录。

如果一个月有上百笔，还要自己一笔一笔输入吗？到 [B3](../../stages/05-claude-code-ecosystem.zh-Hans.md) 试试看导入账单。
