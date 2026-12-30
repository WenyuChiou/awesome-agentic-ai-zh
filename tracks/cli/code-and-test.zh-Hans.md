# B4 — 每次约饭都要叫好几次，能一次交代完吗？

> [繁體中文](./code-and-test.md) | **简体中文** | [English](./code-and-test.en.md)

<a id="b4--二月比一月少花多少让记账本做一份月报"></a>
<a id="b2--改完程序怎么知道没弄坏"></a>

> [← B3 接工具](../../stages/05-claude-code-ecosystem.zh-Hans.md) · **路线 B · 用 Coding Agent** · [下一站：B、C 共用](../../stages/harness-and-loop.zh-Hans.md)

<!-- freshness: canonical=tracks/cli/code-and-test.md; verified_on=2026-12-30; scope=licenses,project-status,availability; max_age_days=90 -->

回复进得来了。可是每约一次饭，你还是要说“读回复”“算日期”“写通知”，它做完，你再说下一件。

这一站，你会把这些事排成一条流程，交代一次就好。遇到该由你决定的事，它会停下来问你。

B3 的网页给人点，流程给助手跑，会连通知一起写好。两边算出来的日期要一样。

## 📌 学习目标

- 把几件事排成一条流程，也写下遇到特别情况怎么走。
- 决定哪些事交给助手，哪些要先问你。
- 请第二个助手独立算一次，找出哪里不一样。
- 说得出 **Harness** 是由哪几样东西组成的。

## 🚪 进入条件

接着用 [B3](../../stages/05-claude-code-ecosystem.zh-Hans.md) 的 `dinner` 文件夹。中途加入的话，可以[下载约饭练习包](../../examples/dinner/dinner.zh-Hans.zip)，解压后把里面的 `B3` 复制到桌面，改名成 `dinner`。

再把练习包 `B4` 里，三个 `replies` 开头的文件复制进来。三种情况，等一下会轮流试。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

约一小时，不用装东西。请助手做事的部分，照你的套餐计算额度。

</details>

## 🧩 先认识四个核心词

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>先想什么</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>怎么走</th><td><strong>流程（Workflow）</strong></td><td>把要做的事排好顺序写下来，下次照着同一套走。</td><td>这次写成 <code>flow.md</code>。</td></tr>
<tr><td><strong>条件分支（Conditional Branch）</strong></td><td>看结果决定走哪条路。</td><td>两天一样多人，就停下来问你。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>谁来确认</th><td><strong>子助手（Subagent）</strong></td><td>另外开的一个助手。</td><td>请它独立算一次，不看第一个助手的答案。</td></tr>
<tr><td><strong>人工批准（Human Approval）</strong></td><td>重要的一步先停住，等你说“可以”才往下。</td><td>通知先给你看过。</td></tr>
</tbody>
</table>
</div>

## 📚 必读

1. <a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-CN/07-planning-design/README.md">微软：规划设计</a>　简体中文，有视频。看“任务分解”，练习 1 会用到。
2. <a href="https://www.anthropic.com/engineering/building-effective-agents">Anthropic：怎么做出有效的 Agent</a>　英文。先看固定流程和 Agent 差在哪里，不用读完。

<a id="ledger-b4"></a><a id="一张账单两个总数"></a><a id="dinner-b4"></a>

## 🛠 动手练习

### 练习 1：把步骤写成一张流程

整条流程长这样。蓝色是助手做的，橘色由你决定。

![助手先读回复、算日期、拟通知。没有一天可以，或两天一样多时，停下来问你。通知拟好后，也要等你说可以。](../../resources/diagrams/dinner-flow.zh-Hans.png)

把它存成 `dinner/flow.md`。可以改成你自己的顺序，但**每条路最后都要有去处**，不然助手会自己猜。

跟 Skill 差在哪？Skill 由助手判断何时用，`flow.md` 要你说才会用。

```markdown
# 约一次饭

1. 读我指定的回复。
2. 算每天几个人有空。
   寿星没空的日子
   先拿掉。
3. 看结果怎么走：
   - 只有一天最多：
     往下做。
   - 两天一样多：
     停下来问我哪天，
     选好再往下做。
   - 没有一天可以：
     停下来问我
     要不要换日期。
4. 写一份 notice.txt，
   前三行固定是
   日期：
   人数：
   还没回：
   下面再写通知。
5. 给我看草稿。
   我说可以才算完成，
   不要自己传出去。
```

<a id="recipe-run"></a><a id="想再找人核对一次吗"></a>
### 练习 2：交代一次，看它走哪条路

**① 先试平常的情况。**

```text
请照 flow.md
约一次饭。
回复在 replies.csv，
寿星是小安。
```

它应该一路做到写好草稿，再停下来给你看。打开 `notice.txt`，前三行会像这样。

```text
日期：周六
人数：7
还没回：志明
```

**② 换两份回复。** 开新对话，粘贴同一段话，只换文件名。

<table align="center">
<thead><tr><th scope="col">换成这份</th><th scope="col">里面的情况</th><th scope="col">它应该怎么做</th></tr></thead>
<tbody>
<tr><td><code>replies-tie.csv</code></td><td>周六、周日都是 4 人</td><td>停下来，问你选哪天</td></tr>
<tr><td><code>replies-none.csv</code></td><td>寿星小安三天都没空</td><td>停下来，问你要不要换日期</td></tr>
</tbody>
</table>

看到它停下来问，这次就成功了，不用回答。

**它没停，直接帮你选了一天？** 回到 `flow.md`，把那一步写得更清楚，再用同一份回复试一次。最后用 `replies.csv` 重跑一次，把 `notice.txt` 换回周六那份。

<a id="second-helper"></a>
### 练习 3：请第二个助手算一次

让同一个助手检查自己的答案，它很容易顺着刚才的想法再看一遍。可以另开一个对话，只给它原始的回复。

```text
请只读 replies.csv。
寿星是小安。
1. 每天几个人有空？
2. 该约哪一天？
3. 谁还没回？
不要看 notice.txt，
也不要改文件。
```

跟 `notice.txt` 比一比。都一样，再往下走。不一样，就请两边各列出那天算了哪些人，看差在谁身上。

<details markdown="1">
<summary>能不能让助手自己派第二个？</summary>

可以。很多助手有**子助手**功能，你说“请派一个子助手，只看 replies.csv 独立算一次”，它就会另外开一个来做。各家做法看 [Codex 子助手](https://learn.chatgpt.com/docs/agent-configuration/subagents)、[Claude Code 工作流程](https://code.claude.com/docs/en/workflows)、[Copilot CLI 的 /fleet](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion) 或 [各家对照](../../resources/coding-agent-reference.zh-Hans.md#ecosystems)。

<small>功能与套餐核查 · 2026-12-30 UTC</small>

</details>

<a id="human-approval"></a>
### 练习 4：送出前，留给你决定

看草稿时，建议看这四件事。

- 日期和人数，跟第二个助手算的一样吗？
- 名字有没有写错，有没有漏掉还没回的人？
- 有没有写到不该让大家知道的事？
- 读起来像你说的话吗？

有问题就请它改，都对了再说“可以”。这次由你自己发到群里。

以后就算接了能传消息的工具，也建议保留这一步。**文件改错能还原，消息送出去就收不回来了。**

<a id="harness-name"></a>
## 🧩 这些加起来，就叫 Harness

回头看看文件夹，你已经准备了不少东西。

![模型负责读懂你的话。旁边有规则和 Skill、工具、流程、权限和批准，这些合起来就是 Harness。](../../resources/diagrams/dinner-harness.zh-Hans.png)

模型读懂你的话，决定下一步做什么。你替它准备的规则、工具、流程和权限，合起来就叫**执行架构（Harness）**。把模型想成厨师，Harness 就是整间厨房。

以后换了新模型，这些还是用得上，值得慢慢调。

<a id="ledger-options"></a><a id="选做想自己看懂程序改了哪里"></a><a id="-先认识五个核心词"></a>
## 🧭 选做｜用同一套方法，做第二个作品

- [做一个记账本](../../examples/ledger/README.zh-Hans.md)　导入账单、按月算总额，练习包里每一版都有。
- [修好一份买菜清单](shopping-list-lab.zh-Hans.md)　想看懂程序改了哪里、学 Git 和测试，从这里开始。
## 📖 想多懂一点？这些都免费

先挑一个就好。论文是英文的，看开头的摘要就够。

<table align="center">
<thead><tr><th scope="col">你可能会想问</th><th scope="col">可以看这个</th></tr></thead>
<tbody>
<tr><th scope="row">什么时候才需要第二个助手？</th><td>课程　<a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-CN/08-multi-agent/README.md">微软：多智能体设计模式</a><br>简体中文，有视频。先看“适用多智能体的场景”。</td></tr>
<tr><th scope="row">流程还有哪些排法？</th><td>GitHub　<a href="https://github.com/anthropics/claude-cookbooks/tree/main/patterns/agents">claude-cookbooks 的示例</a><br>跟必修阅读第 2 篇对照着看。</td></tr>
<tr><th scope="row">请它自己再检查一次，不行吗？</th><td>论文　<a href="https://arxiv.org/abs/2310.01798">LLMs Cannot Self-Correct Reasoning Yet</a><br>没有外面的反馈，模型很难自己改对，有时还越改越错。</td></tr>
</tbody>
</table>

<small>内容核查 · 2026-12-30 UTC</small>

<a id="save-point"></a><a id="练习-1先保存再动手"></a><a id="练习-1用-git-记下第一版"></a><a id="red-light"></a><a id="练习-2跑测试看见红灯"></a><a id="ask-why"></a><a id="练习-2换到二月看看哪里算错"></a><a id="练习-3先问原因还不要改"></a><a id="fix-it"></a><a id="练习-4让它修"></a><a id="check-it"></a><a id="练习-5自己验收四件事"></a><a id="try-another"></a><a id="练习-6换一种食材再还原"></a><a id="练习-6换个月份再还原"></a>
<a id="ledger-reading"></a><a id="-卡住了先看是哪一种"></a><a id="-测试结果不对怎么查"></a>

## 🎯 精选 Projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="流程与分工的学习资源" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分类</th><th scope="col">Project</th><th scope="col">推荐度</th><th scope="col">适合谁</th><th scope="col">先注意什么</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">排流程、分工</th><td><a href="https://github.com/anthropics/claude-cookbooks">claude-cookbooks</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想看固定流程和多个助手分工的官方示例</td><td>示例用 Python 写，先看说明就好</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想看规划、动手、检查怎么接成一条流程</td><td>内容很多，先挑一个 Skill 读</td></tr>
</tbody>
</table>
</div>

想看更多派工的写法，有一份[子助手示例集](../../resources/subagent-cookbook.zh-Hans.md)。

<small>资料核查：2026-12-30 UTC</small>

<a id="b2-check"></a><a id="-进-b3-前的自我检查"></a><a id="-b4-自我检查"></a>

## ✅ 往下走之前的自我检查

- [ ] 我只交代一次，助手就把 `replies.csv` 做成 `notice.txt`。
- [ ] 换成另外两份回复，它会停下来问我。
- [ ] 第二个助手算的，跟第一个一样。
- [ ] 我说得出 Harness 包含哪些东西。

还差一块。它改完，你还得自己核对。查到错，又要叫它再改一次。到 [B、C 共用](../../stages/harness-and-loop.zh-Hans.md)，让它自己查、自己改，也知道什么时候该停。
