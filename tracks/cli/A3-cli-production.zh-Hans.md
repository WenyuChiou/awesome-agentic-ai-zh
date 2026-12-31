# B5 — 交给朋友之前，怎么确定真的能用？

> [繁體中文](./A3-cli-production.md) | **简体中文** | [English](./A3-cli-production.en.md)

<!-- freshness: canonical=tracks/cli/A3-cli-production.md; verified_on=2026-12-30; scope=evaluation-resources; max_age_days=90 -->

<a id="b5--换台电脑记账本还能接着用吗"></a>
<a id="b5--从一个需求跑到可以合并"></a>
<a id="a3--把-cli-agent-接入安全的团队流程"></a>
<a id="a3--让-github-自动检查链接"></a>
<a id="a3--把-cli-agent-接进安全的团队流程"></a>

> [← B、C 共用](../../stages/review-and-trim.zh-Hans.md) · **路线 B · 用 Coding Agent** · 下一站：[结业专题](../../CAPSTONE.zh-Hans.md#track-a-project)

网页在你手上一直很好用。朋友也想拿去约自己的局，可是他的朋友不一样，日子也不一样，还会准吗？

这一站，你会准备六题考题，用 [Loop](../../stages/harness-and-loop.zh-Hans.md#loop) 修到全部通过，再请朋友当一次组织者。做完这一站，从 B1 开始的那个想法，就真的变成别人也能用的工具了。

## 📌 学习目标

- 把容易出错的情况写成考题，每改一版就全部重跑。
- 请助手照考题修，修到全过，或停下来问你。
- 写一份简单的说明，让朋友不用问你也能用。
- 选做：放上 GitHub，跟别人一起改。

<a id="开始前助手可以读哪些文件"></a>
## 🚪 进入条件

接着用 [B4](code-and-test.zh-Hans.md) 的 `dinner` 文件夹，网页要能导入回复。中途加入的话，可以[下载约饭练习包](../../examples/dinner/dinner.zh-Hans.zip)，解压后把里面的 `B3` 复制到桌面，改名成 `dinner`。

再把练习包 `B5` 的 `cases.csv` 和 `guide.txt` 复制进来。[前两页](../../stages/harness-and-loop.zh-Hans.md)开的是 `loop`，记得让助手换回 `dinner`。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

约一小时，再加上朋友试用的时间。不用装东西。请助手做事的部分，照你的套餐计算额度。

</details>

## 🧩 先认识四个核心词

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什么时候用</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>自己先考</th><td><strong>测试（Testing）</strong></td><td>先写好题目和答案，再看网页答得对不对。</td><td>六题都写在 <code>cases.csv</code>。</td></tr>
<tr><td><strong>评测（Evaluation，简称 Eval）</strong></td><td>用同一组题目再考一次，看有没有退步。</td><td>每改一版，六题全部重跑。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>请别人用</th><td><strong>审查（Review）</strong></td><td>请别人实际用一次，找出你没想到的地方。</td><td>请朋友当一次组织者，记下在哪里卡住。</td></tr>
<tr><td><strong>交付（Delivery）</strong></td><td>你不在旁边，对方也用得起来，才算交出去。</td><td>附上 <code>guide.txt</code>，写好怎么用。</td></tr>
</tbody>
</table>
</div>

## 📚 必读

1. <a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-CN/10-ai-agents-production/README.md">微软：生产环境中的 AI 智能体</a>　简体中文，有视频。先看“离线评估”，就是这一站的六题考题。
2. [上一页：请另一个助手挑错](../../stages/review-and-trim.zh-Hans.md)　看最上面路线 B 那段。考题没考到的，靠审查补上。

<a id="ledger-b5"></a><a id="先试试第二份早餐"></a><a id="dinner-b5"></a>

## 🛠 动手练习

### 练习 1：把容易出错的情况写成考题

一路做到这里，你已经遇过好几种麻烦。把它们收成六题。

<table align="center">
<thead><tr><th scope="col">考题</th><th scope="col">网页应该怎么做</th></tr></thead>
<tbody>
<tr><th scope="row">一天最多人</th><td>推荐那一天</td></tr>
<tr><th scope="row">两天一样多</th><td>两天都列出来</td></tr>
<tr><th scope="row">寿星那天没空</th><td>那天不推荐</td></tr>
<tr><th scope="row">没有人回复</th><td>不要硬选一天</td></tr>
<tr><th scope="row">同一个人回两次</th><td>看后面那次</td></tr>
<tr><th scope="row">看不懂的回复</th><td>不能当成有空</td></tr>
</tbody>
</table>

题目都写在 `cases.csv` 里，每一题都有几个朋友的回复，还有应该推荐哪一天。先留一份旧的网页，再请助手加一个按钮。

```text
请只改 index.html，
这次只做一件事：
加一个按钮，
叫做“跑考题”，
让我选 cases.csv。

每一题都用网页
原本的算法算一次，
列出“应该推荐”和
“网页推荐”。
不要动到我的回复。
```

按下去，看看对了几题。没有全对也没关系，这就是考题的用处。

<a id="fix-until-pass"></a>
### 练习 2：用 Loop 修到六题全过

前面用 Loop 改过一份通知，这次换成改网页。一样先讲好范围、检查和停止条件。

```text
目标：cases.csv
六题全部通过。

1. 只改 index.html，
   不要改考题。
2. 每改一次，
   六题全部重跑。
3. 最多改 3 次。

全过就停。
改满 3 次没过也停，
说明卡在哪一题。
你不能开网页的话，
就请我按，
我把结果贴给你。
```

**最后自己再按一次。** 六题都对，才算完成。以前过的也要重跑，因为修好第六题时，可能不小心弄坏第二题。

<a class="aaz-live-demo" href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/zh-Hans/examples/dinner/B5/index.html"><img src="../../examples/dinner/screens/B5.zh-Hans.png" alt="跑考题的结果，六题全对，每一题都列出应该推荐和网页推荐的日期。" width="560" /></a>

可以跟<a href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/zh-Hans/examples/dinner/B5/index.html">做好的网页</a>对照。想让助手自己开网页按按钮，可以看 [Playwright CLI](https://github.com/microsoft/playwright-cli)。

<details markdown="1">
<summary>你的网页一次就全过？来练习找错</summary>

练习包的 `lab/index.html` 故意留了两个错，看起来却很正常。用这个文件跑 `cases.csv`，只会对四题。先让助手改开 `lab` 文件夹，做完再换回 `dinner`。

先自己猜猜看哪里算错，再请助手找。

```text
请先不要改文件。
第 5 题和第 6 题
为什么会错？
请指出是哪一段程序，
再用白话解释给我听。
```

第 5 题，阿哲回了两次，网页把两次都算进去。第 6 题，“看情况”被当成有空。确认它说得有道理，再用上面的 Loop 请它修。

</details>

<a id="hand-over"></a>
### 练习 3：请朋友当一次组织者

**① 准备三个文件。** 给朋友 `index.html`、`guide.txt`，还有练习包 `B3` 里的假回复 `replies.csv`。真的回复里有大家的名字，先不要附上。三个文件放进同一个文件夹，压缩后传给他，请他在电脑上解压后再打开。

说明可以像这样，再改成你的话。

```text
哪天一起吃饭？使用说明

1. 用浏览器打开
   index.html。
2. 按“导入回复”，
   选回复的 CSV 文件。
   第一行要有“名字”
   和日期，格子里填
   “有空”“没空”。
3. 有人一定要到，
   就从菜单选他。

用之前先知道：
- 数据只存在这台电脑的
  浏览器，不会上传。
- 没回或写得看不懂，
  都不算有空，
  会另外列出来。
- 同一个人回两次，
  看后面那次。
```

**② 请他做三件事，你先不要说话。**

1. 照说明，导入那份回复。
2. 选一位一定要到的朋友。
3. 告诉你该约哪一天。

**③ 记下他停下来的地方。** 他在哪里找不到按钮、看不懂哪个字，都写下来。这些是考题考不到的。

**④ 改一版，再跑一次六题。** 全过了，再给他新的版本。

<details markdown="1">
<summary>朋友的回复，我看得到吗？</summary>

看不到。数据只存在他自己的浏览器，不会传给你，也不会上传。

</details>

## 📦 回头看看，这个文件夹长大了多少

<table align="center">
<thead><tr><th scope="col">在哪一站</th><th scope="col">多了什么</th><th scope="col">解决了什么</th></tr></thead>
<tbody>
<tr><td>B1</td><td><code>plan.txt</code>、草稿</td><td>说得清楚自己要什么</td></tr>
<tr><td>B2</td><td>规则文件、<code>check-dinner</code></td><td>不用每次重讲</td></tr>
<tr><td>B3</td><td>导入回复、连接器</td><td>不用一格一格抄</td></tr>
<tr><td>B4</td><td><code>flow.md</code></td><td>交代一次就做完</td></tr>
<tr><td>B、C 共用</td><td><code>check.py</code>、停止条件</td><td>它自己查、自己改</td></tr>
<tr><td>B5</td><td><code>cases.csv</code>、<code>guide.txt</code></td><td>别人也能用</td></tr>
</tbody>
</table>

换成别的题目，也可以照这个顺序走一次。想练手的话，试试[记账本](../../examples/ledger/README.zh-Hans.md)，或想一个你自己的麻烦。

<a id="只记住这个-production-安全循环"></a><a id="先走安全阶梯"></a><a id="只记得这个-production-安全循环"></a><a id="要多开一项权限吗先问三个问题"></a>
## 🔑 想让它做更多？先问三个问题

- **它能碰到什么？** 多开一个文件夹、一个账号，都算。
- **从哪里查它做过什么？** 记录、考题结果和前一版的文件，都查得到。
- **做错了怎么还原？**

有一题答不出来，就先维持原来的权限。助手升级后，也建议先重跑一次六题，再看看[规则能不能删短](../../stages/review-and-trim.zh-Hans.md#trim)。

<a id="github-practice"></a><a id="选做跟别人一起改程序"></a><a id="-先认识三个核心词"></a><a id="put-online"></a><a id="练习-1把项目放上-github"></a><a id="cli-10"></a><a id="练习-2请-github-也跑一次测试"></a><a id="plan-first"></a><a id="练习-3先看计划再同意动手"></a><a id="run-the-flow"></a><a id="练习-4放手让它做完再交给你"></a><a id="open-pr"></a><a id="练习-5开-pr确认检查真的有用"></a><a id="you-decide"></a><a id="练习-6由你决定要不要合并"></a><a id="动手练习-cli-11看一次运行的收据"></a><a id="cli-11"></a><a id="动手练习-cli-11看一次执行的收据"></a><a id="练习-7留一张收据"></a><a id="练习-7这次请助手帮忙花了多少时间"></a><a id="cli-12"></a><a id="动手练习-cli-12安全地把-skill-交给队友"></a><a id="动手练习-cli-12把-skill-安全交给队友"></a><a id="练习-8交给另一个人试试"></a><a id="ai-in-ci"></a><a id="动手练习-cli-10让-pr-多一个只读检查员"></a><a id="选做让-ai-也看一次-pr"></a><a id="-playbook-4派遣-subagent-跑独立任务"></a><a id="cli-9"></a><a id="动手练习-cli-9只连接一个-mcp-server"></a><a id="动手练习-cli-9只连一个-mcp-server"></a><a id="verify-list"></a><a id="borrow-accounts"></a><a id="换个人试试看"></a><a id="ledger-options"></a><a id="选做用另一个项目练习程序测试"></a>
### 还想学什么？

- [用 GitHub 跟别人一起改](github-lab.zh-Hans.md)　每次有人送出修改，就自动跑测试，由你决定要不要收。
- [两个助手怎么分工](../../resources/coding-agent-reference.zh-Hans.md#track-b-start) · [派工示例集](../../resources/subagent-cookbook.zh-Hans.md)
- [比较多次运行的结果](../../stages/07-multi-agent-production.zh-Hans.md)
- <a id="from-your-phone"></a>[离开电脑，用手机接着看](../../resources/coding-agent-reference.zh-Hans.md#from-your-phone)

## 📖 想多懂一点？这些都免费

先挑一个就好。论文是英文的，看开头的摘要就够。

<table align="center">
<thead><tr><th scope="col">你可能会想问</th><th scope="col">可以看这个</th></tr></thead>
<tbody>
<tr><th scope="row">考题要从哪里找？</th><td>文章　<a href="https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents">Anthropic：怎么评测 AI Agent</a><br>英文。先看“Going from zero to one”那段。</td></tr>
<tr><th scope="row">考题可以自动跑吗？</th><td>GitHub　<a href="https://github.com/promptfoo/promptfoo#readme">promptfoo 的入门说明</a><br>用文本文件写题目，一次全部跑完。</td></tr>
<tr><th scope="row">别人说某个助手很强，是怎么考的？</th><td>论文　<a href="https://arxiv.org/abs/2310.06770">SWE-bench</a><br>从 12 个开源项目，收集 2,294 个真实问题当考题。</td></tr>
</tbody>
</table>

<small>内容核查 · 2026-12-30 UTC</small>

<a id="b5-resources"></a>
## 🎯 精选 Projects

星号代表本教材的推荐度。五星是优先阅读的入口。安装前先确认来源和权限。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具与学习资源">
<table align="center">
<thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">来源</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">观察与评估</th><td><div data-field="entry"><strong><code>langfuse</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 每次执行的步骤、用量和分数</div><div data-field="when"><strong>适用：</strong> 想把多次执行放在一起看</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/langfuse/langfuse">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>phoenix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎么记录步骤、怎么打分数</div><div data-field="when"><strong>适用：</strong> 想在本机观察执行过程</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/Arize-ai/phoenix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>helicone</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 请求会先经过它，看清楚数据送去哪里</div><div data-field="when"><strong>适用：</strong> 想记录每一次模型调用</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/Helicone/helicone">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>promptfoo</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎么写考题、怎么每次自动跑</div><div data-field="when"><strong>适用：</strong> 比较修改前后有没有退步</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/promptfoo/promptfoo">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">分享 Skill／plugin</th><td><div data-field="entry"><strong>Claude Code Plugins</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 插件的结构、安装和上架</div><div data-field="when"><strong>适用：</strong> 把 Skill 打包给 Claude Code 用户</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://code.claude.com/docs/en/plugins/overview">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 官方管理的插件目录</div><div data-field="when"><strong>适用：</strong> 想看正式的示例</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers-marketplace</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 一个插件市场最少要有什么</div><div data-field="when"><strong>适用：</strong> 想自己整理插件清单</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/obra/superpowers-marketplace">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">目录与完整示例</th><td><div data-field="entry"><strong><code>awesome-mcp-servers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 照分类找，再逐一查来源和权限</div><div data-field="when"><strong>适用：</strong> 官方清单没有你要的工具时</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/wong2/awesome-mcp-servers">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> Skill、规则和步骤怎么搭在一起</div><div data-field="when"><strong>适用：</strong> 做完这一站，想看完整例子</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>

<a id="a3-check"></a><a id="-track-a-完成检查"></a>

<a id="b5-check"></a>

## ✅ 路线 B 完成检查

- [ ] 六题考题全部通过，改版后也重跑过。
- [ ] 朋友没有问我，就用网页说出该约哪一天。
- [ ] 我说得出测试、评测和审查各在做什么。

接下来可以选一个方向。

- 想把整套流程用在工作上，就做[结业专题](../../CAPSTONE.zh-Hans.md#track-a-project)“用助手比价”。
- 想让助手操作网页，看[选修：操作网页](../../stages/08-agent-interfaces.zh-Hans.md)。
- 想自己写一个助手，从 [C1](../../stages/03-tool-use-and-hello-agent.zh-Hans.md) 开始。
