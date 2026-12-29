# B3 — 每次都要重讲一次吗？

> [繁體中文](./A2-cli-workflow.md) | **简体中文** | [English](./A2-cli-workflow.en.md)

<a id="a2--让-cli-agent-每次都按同一套方法做事"></a><a id="a2--换一则通知还要重讲一次吗"></a><a id="a2--让-cli-agent-每次都照同一套方法做事"></a>

> [← B2 改程序，跑测试](code-and-test.zh-Hans.md) · **路线 B · 用 Coding Agent** · [下一站：B4 接工具](../../stages/05-claude-code-ecosystem.zh-Hans.md)

<!-- freshness: canonical=tracks/cli/A2-cli-workflow.md; verified_on=2026-12-18; scope=cli-tools,skills,permissions,maintenance; max_age_days=90 -->

你在 B2 交代过“不要改测试文件”“改完跑一次测试”。下次新建对话，还要再说一遍吗？

你可以把这两个要求写进项目的规则文件。

## 📌 学习目标

- 分清楚哪些话只讲一次，哪些值得存下来。
- 新建对话，确认助手有没有按规则运行测试。
- 把“分享前检查”做成 **Skill**，需要时才拿出来用。
- 换另一家助手，也能沿用同一套做法。

## 🚪 进入条件

[B2](code-and-test.zh-Hans.md) 的 `shopping-list` 有 4 项测试。建议等它们都通过，并用 Git 提交改动后再开始。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

约 45 分钟。存文件不花钱。请助手做事的部分，照你的方案计算额度，用完就停。

</details>

## 🧩 先认识三个核心词

- **单次提示（One-off Prompt）** 只交代这次的事，比如“今晚改成三人份”。
- **项目规则（Project Instructions）** 像厨房守则。可以在规则文件里写“改完代码就跑测试”。
- **技能（Skill）** 像食谱，需要时才用。比如，分享前可以按步骤检查有没有漏掉文件。

## 📚 必读

练习 1 可以先查助手读取哪个规则文件，练习 2 再查 Skill 的位置。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude Code**　[规则](https://code.claude.com/docs/en/memory)、[Skill](https://code.claude.com/docs/en/skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> **Codex**　[规则](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[Skill](https://learn.chatgpt.com/docs/build-skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> **Grok Build（原 Cursor）**　[规则](https://docs.grok.com/build/agents-window/rules)、[Skill](https://docs.grok.com/build/agents-window/skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> **GitHub Copilot**　[VS Code 的规则](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)、[Copilot CLI 的规则](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> **OpenCode**　[规则](https://opencode.ai/docs/instructions/)、[Skill](https://opencode.ai/docs/skills/)
- **Google**　<img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> [Antigravity](https://antigravity.google/docs/customization-discovery/)、<img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/)

[Agent Skills 官方入门](https://agentskills.io/home)有一个 Skill 文件夹的示例。

## 🛠 动手练习

<a id="cli-5"></a>
<a id="动手练习-cli-5做一张最小项目规则卡"></a>
<a id="cli-5整理两则通知"></a><a id="cli-5用同一条规则整理两则通知"></a>
### 练习 1：存一份规则，开新对话试试

**① 在表里找到你用的助手。**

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

**② 在 `shopping-list` 里创建对应的规则文件。** 已有文件的话，可以加在末尾。

```markdown
# 项目规则

1. 只改我说到的地方。
2. 没说要加考题，
   就不要动测试文件。
3. 改完执行
   `python -m unittest`
4. 没有全部通过就停，
   告诉我哪一题没过。
5. 不要自己提交，
   留给我看。
```

第 3 条里的 `python` 可换成你常用的命令。分享项目时，别人也能看到规则和 Skill，别写入密码或个人信息。

**③ 关掉对话，再开一个新的。** [切到可以改文件的模式](A1-cli-intro.zh-Hans.md#switch-mode)，只说今天的事，不要重讲规则。

```text
今晚改成三人份：
番茄要 4 颗，蛋要 5 颗。
```

**④ 对照结果。** 自己执行 `python shopping.py`。

```text
要买：番茄 2 颗
要买：蛋 5 颗
```

家里已有两颗番茄，还差两颗。鸡蛋都过期了，得买五颗。

**⑤ 数字对，还不够。** 先在对话里找它跑过哪些指令，再执行 `git status --short`。

- [ ] 它自己跑过测试，你没有提醒。
- [ ] 助手只改了 `shopping.py`。你新建的规则文件显示 `??`，改过的已跟踪文件显示 ` M`。
- [ ] 它没有自己提交。

少了哪一项？可以问“你读到了哪些项目规则？”再核对文件名和路径。

<details markdown="1">
<summary>还是没照做？</summary>

- **没读到规则**　检查文件名，再看是不是从 `shopping-list` 这一层打开助手。改完要重开对话。
- **读到了却没照做**　规则是不是太多，或两条互相打架？先删到五条再试。

</details>

**⑥ 撤销这次的食谱改动，只提交规则。** 以下用 `AGENTS.md` 举例，文件名请对照表格。

```bash
git restore shopping.py
git add AGENTS.md
git commit -m "Add project rules"
```

<details markdown="1">
<summary>规则要写多长？</summary>

建议先写五条以内。每次开对话都会读一遍，写太长，重要的反而容易被忽略。

助手又犯同样的错，再补一条。那条规则很久没用到，就删掉。换了新模型，也可以[把规则变短](../../stages/review-and-trim.zh-Hans.md#trim)。

**规则只是提醒，不是门锁。** 一定要挡住的事，要靠权限设置。这部分在 [B、C 共用](../../stages/harness-and-loop.zh-Hans.md#boundaries)会练到。

</details>

<a id="cli-6"></a>
<a id="动手练习-cli-6用-skill-检查讲义链接"></a><a id="动手练习-cli-6把重复-review-做成-skill"></a>
### 练习 2：把“分享前检查”做成 Skill

分享 `shopping-list` 前，可以先看文件是否齐全、有没有个人信息、修改是否都已提交。

这些步骤可以保存为 **Skill**。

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
想换菜单，看 menu.txt。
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

**⑤ 问“为什么要买三颗鸡蛋？”** 助手应该直接回答。这次不用分享文件，用不到这个 Skill。

<a id="动手练习-cli-8做一张-portable-prompt-对照卡"></a><a id="cli-8"></a>
### 练习 3：换一个助手，做法带着走

同一句话换个助手也能用，就叫**可移植提示词（Portable Prompt）**。

选做。路径不同才复制规则和 Skill。检查新文件后再提交。`git status --short` 没有列出文件时，把 `menu.txt` 那行加回 `README.txt`，保存后重做练习 2 的 ③、④。

- 两边都发现少了 `menu.txt` 吗？
- 都没有动到文件吗？
- 哪一个比较需要你提醒？

一次只开一个助手，才分得清是谁改的。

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
## ✅ 进 B4 前的自我检查

- [ ] 我能在对话里找到用餐人数，在规则文件里找到测试命令，在 Skill 里找到分享前的检查项。
- [ ] 开新对话后，我没重讲规则，助手还是自己跑了测试。
- [ ] `share-check` 找出了不存在的 `menu.txt`，也没有改动文件。
- [ ] 规则文件和 Skill 都用 Git 存好了。

食谱文件放在别的文件夹，助手读得到吗？能不能只让它读那一个？到 [B4](../../stages/05-claude-code-ecosystem.zh-Hans.md) 接上去。
