# B4 — 二月比一月少花多少？让记账本做一份月报

> [繁體中文](./code-and-test.md) | **简体中文** | [English](./code-and-test.en.md)

<a id="b2--改完程序怎么知道没弄坏"></a>

> [← B3 导入账单](../../stages/05-claude-code-ecosystem.zh-Hans.md) · **路线 B · 用 Coding Agent** · [下一站：B、C 共用](../../stages/harness-and-loop.zh-Hans.md)

<!-- freshness: canonical=tracks/cli/code-and-test.md; verified_on=2026-12-30; scope=licenses,project-status,availability; max_age_days=90 -->

一月花了 560 元，能报多少？可以加个“下载报销明细”按钮，省得每月重抄。

## 📌 学习目标

- 把导入、分类和计算串成每个月能重用的流程。
- 让网页只列出当月勾选的项目，并下载明细。
- 决定哪些事交给助手，什么时候请它停下来。
- 换个月份，确认净支出和报销金额都算对了。

## 🚪 进入条件

接着用 [B3](../../stages/05-claude-code-ecosystem.zh-Hans.md#ledger-b3) 的记账本。刷新会重设明细，二月还没数据时，再选 A 和 B 各一次。网页免费，助手按方案计费。

[下载记账练习包](../../examples/ledger/ledger.zh-Hans.zip) · [从哪一版开始？](../../examples/ledger/README.zh-Hans.md)

<a id="ledger-b4"></a>

## 一张账单，两个总数

**净支出**是所有花费扣掉退款。**报销金额**只算勾选的项目。自己付的晚餐也算支出，但不列入报销明细。

选文件、预览、导入、按月合计，就是这次的**工作流程（Workflow）**。能认出店名就分类，否则留给你判断。画出这两条路，就是**流程图（Graph）**。

```text
请只改 index.html。
我想按月看分类图表，
比较这个月和上个月
的净支出。没上月数据
就提醒我。陌生的店
先列待分类，照算金额。

另外列出当月勾选的
日期、项目和金额，
算出合计，
让我下载成文本文件。
没勾选时显示 0，
停用下载按钮。
```

![一月净支出 560 元，只有早餐 80 元和午餐 130 元打勾，可下载的报销明细合计 210 元。](../../examples/ledger/screens/B4.zh-Hans.png)

可以用 `B4/index.html` 对照自己做的网页。

1. 选一月，按“下载报销明细”。文本文件里应该只有早餐 80 元、午餐 130 元，合计 **210 元**。当月净支出是 **560 元**。
2. 换到二月，两笔都没勾。可报 **0 元**，不能下载。净支出是 **180 元**，比一月少 **380 元**。如果只看到 60 元，看看待分类的 120 元有没有漏算。

### 想再找人核对一次吗？

可以自己验算，也可以让第一个助手改网页副本，第二个只看一月五笔明细和勾选状态，另算一次。

```text
请只看我提供的明细，
列出一月勾选的项目，
算出合计。
缺数据时请问我。
不要改文件。
```

![一个助手改副本，另一个合计一月勾选的项目，由你确认明细是否相符。](../../resources/diagrams/ledger-team.zh-Hans.png)

**运行环境（Harness）** 限制助手能读写哪些文件。核对的助手可以设为只读。金额不同，先找出差在哪一笔，改完再比一次。看结果决定下一步，叫做**循环（Loop）**。三次还不对就停下来查。**挂钩（Hook）** 让特定动作触发程序，例如存盘时自动检查。

<details markdown="1">
<summary>选做｜各家助手怎么分工？</summary>

**想试分工？** 可以看 [Codex 子助手](https://learn.chatgpt.com/docs/agent-configuration/subagents)、[Claude Code 工作流程](https://code.claude.com/docs/en/workflows)、[Copilot CLI 的 /fleet](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion) 或 [B3 各家对照](../../stages/05-claude-code-ecosystem.zh-Hans.md#ecosystems)。

Antigravity 的 [/goal](https://antigravity.google/docs/commands/goal/) 能持续朝目标工作，没有内置轮数上限。[/swarm](https://antigravity.google/docs/swarm/) 让几个助手共用留言板，还在预览中，额度用得较快。跨好几天的大项目才需要考虑付费的 [/teamwork](https://antigravity.google/docs/teamwork/)。

在 [Codex CLI](https://developers.openai.com/codex/cli/slash-commands/) 里也可以用 `/goal` 设置目标，过程中可以暂停或继续。做这份月报，用普通对话就够了。

<small>功能与套餐核查 · 2026-12-30 UTC</small>

</details>

想保留一月原本的数字，助手却想改原始 CSV 文件，该让它改吗？继续看 [B、C 共用](../../stages/harness-and-loop.zh-Hans.md)。

可以先看[精选资源](#ledger-reading)，或用下面的练习找出一个很容易漏掉的错误。

<a id="recipe-run"></a>

<a id="ledger-options"></a>
## 选做｜想自己看懂程序改了哪里？

`lab/index.html` 是一份故意算错月份的网页，适合练习找错。

## 🧩 先认识五个核心词

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">什么时候用</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">找出哪里错</th><td><strong>Bug（程序错误）</strong></td><td>程序照着写的做，但写的不是你要的。</td><td>一月勾选的早餐跑到二月。</td></tr>
<tr><td><strong>测试（Test）</strong></td><td>一张考卷，题目和正确答案都先写好。</td><td>切到二月，预期可报 0 元。</td></tr>
<tr><td><strong>红灯、绿灯（Fail／Pass）</strong></td><td>有一题答错就是红灯，全对才是绿灯。</td><td>看到 210 元就没通过，看到 0 元才通过这一项。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">留一条后路</th><td><strong>Git（版本管理）</strong></td><td>像游戏的存档功能。</td><td>比对改了哪里，也能回到之前的样子。</td></tr>
<tr><td><strong>Commit（提交）</strong></td><td>把选好的修改记成一个版本。</td><td>修改前、测试通过后各提交一次。</td></tr>
</tbody>
</table>
</div>

## 📚 必读

这份书单搭配选做练习。

1. [用 Git 提交和比较版本](../../resources/github-guide.zh-Hans.md#share-changes)　找回旧版。
2. [Claude Code：让助手能自己检查](https://code.claude.com/docs/en/best-practices)　看为什么要给助手测试。
3. [Python：unittest](https://docs.python.org/3/library/unittest.html)　想试自动测试时，可以搭配[买菜清单选修](shopping-list-lab.zh-Hans.md#recipe-run)。

## 🛠 动手练习

把 `lab/index.html` 复制到新的空文件夹，只让助手开这个文件夹。下面六步用浏览器就能验收，想看版本差异再用 Git。

<details markdown="1">
<summary>想第一次用 Git？</summary>

可以参考[安装说明](../../resources/first-python.zh-Hans.md#first-local-exercise)。在终端输入 `cd` 加空格，拖入刚建的文件夹，按 Enter。用 `ls` 确认只有 `index.html`。如果文件夹已在别的项目里，可以改用一般备份。

</details>

<a id="练习-1先保存再动手"></a>
<a id="save-point"></a>

### 练习 1：用 Git 记下第一版

先留着原本的 `lab/index.html`，随时可以重新复制。选择用 Git 的话，首次提交应该只看到一个文件（`1 file changed`）。

<details markdown="1">
<summary>如何记下修改前的版本？</summary>

```bash
git init
git add index.html
git commit -m "Start"
```

出现 `Author identity unknown` 时，可以参考[设置作者](../../resources/first-python.zh-Hans.md#first-commit-author)。

</details>

<a id="red-light"></a>

<a id="练习-2跑测试看见红灯"></a>
### 练习 2：换到二月，看看哪里算错

用浏览器打开副本，选二月。没有勾选任何一笔，“本月可报销”却显示 210 元。先看看那两笔费用的日期。

<details markdown="1">
<summary>为什么净支出却是对的？</summary>

二月的两笔支出是 60 元和 120 元，加起来是 180 元。出错的是报销明细，多列了一月的早餐和午餐。

</details>

<a id="ask-why"></a>

### 练习 3：先问原因，还不要改

可以把助手[设成唯读](A1-cli-intro.zh-Hans.md#permission-modes)，请它查这两个金额各自从哪里来。

```text
二月没勾任何一笔，
为什么还能报 210 元？
请指出哪两笔被算进来，
再解释程序怎么选月份。
先别改文件。
```

<details markdown="1">
<summary>怎么判断说明有没有道理？</summary>

对照第一步的副本，看看助手指出的日期和金额是否都能在原始明细里找到。

</details>

<a id="fix-it"></a>

### 练习 4：让它修

确认原因后，可以[开放修改](A1-cli-intro.zh-Hans.md#switch-mode)，只让它改这个网页。

```text
请只改 index.html。
报销明细只列当月
已勾选的项目。
请保留原始数据和
净支出的算法。
```

<details markdown="1">
<summary>如果只把总数改成 0 呢？</summary>

切回一月就知道了。可以请助手解释每个月怎么挑出要列的项目，再试一次。

</details>

<a id="check-it"></a>

### 练习 5：自己验收四件事

刷新后，一月、二月各查两个数字。一月净支出 **560**、可报 **210**。二月净支出 **180**、可报 **0**。练习副本只验算金额，下载功能留在完成版。

<details markdown="1">
<summary>用 Git 看它改了哪里</summary>

```bash
git diff -- index.html
```

看过差异，确认只改了挑选报销项目的方式，才考虑存成下一版。

```bash
git add index.html
git commit -m "Fix monthly claims"
```

</details>

<a id="try-another"></a>

<a id="练习-6换一种食材再还原"></a>
### 练习 6：换个月份，再还原

选二月，编辑二月的早餐，勾选可报销并保存。这时可报 **60 元**，净支出仍是 180 元。回到一月，确认仍是 210 元。

<details markdown="1">
<summary>怎么回到练习前的状态？</summary>

刷新会重设这次勾选的数据，修过的程序还在。要重做调试练习，可以从 `lab` 再复制一份到另一个空文件夹。

</details>

<a id="-卡住了先看是哪一种"></a>

## 🙋 测试结果不对，怎么查？

- 一开始二月就是 0 元？可能开到了 `B4` 的完成版。
- 改完仍是 210 元？可以对照浏览器的路径，确认打开的是修改过的副本。

<a id="ledger-reading"></a>

## 🎯 精选 Projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="测试与版本管理的练习资源" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分类</th><th scope="col">Project</th><th scope="col">推荐度</th><th scope="col">适合谁</th><th scope="col">先注意什么</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">练 Git</th><td><a href="https://github.com/pcottle/learnGitBranching">learnGitBranching</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想用动画看懂存档点</td><td>MIT 授权。先做前两关，有简体中文</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">写测试</th><td><a href="https://github.com/pytest-dev/pytest">pytest</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想自己写更多考题</td><td>MIT 授权。要另外安装</td></tr>
</tbody>
</table>
</div>

<small>资料核查：2026-12-30 UTC</small>

<a id="b2-check"></a>

<a id="-进-b3-前的自我检查"></a>
## ✅ B4 自我检查

- [ ] 我能从两个月的明细算出差额，也知道待分类的支出算在哪里。
- [ ] 我知道谁可以改文件、谁只看数据，以及什么时候该停。

[下一页：谁可以改账单？](../../stages/harness-and-loop.zh-Hans.md)
