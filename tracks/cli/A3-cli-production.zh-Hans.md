# B5 — 换台电脑，记账本还能接着用吗？

> [繁體中文](./A3-cli-production.md) | **简体中文** | [English](./A3-cli-production.en.md)

<!-- freshness: canonical=tracks/cli/A3-cli-production.md; verified_on=2026-12-30; scope=firefly-iii-license; max_age_days=90 -->

<a id="b5--从一个需求跑到可以合并"></a>
<a id="a3--把-cli-agent-接入安全的团队流程"></a><a id="a3--让-github-自动检查链接"></a><a id="a3--把-cli-agent-接进安全的团队流程"></a>

> [← B、C 共用](../../stages/review-and-trim.zh-Hans.md) · **路线 B · 用 Coding Agent** · 下一站：[结业专题](../../CAPSTONE.zh-Hans.md#track-a-project)

下个月打开记账本，最怕上个月的明细不见了。这次加上备份和还原，再看看它分不分得出“重复导入”和“真的买了两次”。

## 📌 学习目标

- 导出备份，在另一个窗口还原。
- 核对同一份账单和另一笔同额消费。
- 分辨助手说它做了什么，和你实际看到的结果。
- 把不含私人数据的副本交给别人试用。
- 选做：用 GitHub 一起改程序。

<a id="开始前助手可以读哪些文件"></a>
## 🚪 进入条件

沿用 [B4](code-and-test.zh-Hans.md#ledger-b4) 的网页，先确认二月是 180 元。改完重开网页若少了二月，就把 A 和 B 各导入一次。网页免费，助手按方案计费。可以先看[权限设置](../../stages/harness-and-loop.zh-Hans.md)。

[下载记账练习包](../../examples/ledger/ledger.zh-Hans.zip) · [从哪一版开始？](../../examples/ledger/README.zh-Hans.md)

<a id="ledger-b5"></a>

## 先试试第二份早餐

**备份**会把明细另存为一个文件。**还原**时，你可以从这个文件找回明细。先看[练习包的数据说明](../../examples/ledger/README.zh-Hans.md)，再请助手加这两个功能。

```text
只改 index.html。
我想下载一份完整备份，
在另一个窗口加载。
取代明细前请先问我。
读不到时保留原数据。
请不要上传任何文件。
```

![下载完整备份，在新窗口加载，确认后才取代明细](../../examples/ledger/screens/B5.zh-Hans.png)

1. **核对（Verification）**　再选一次 `A.csv`。编号 F01 已经有了，二月还是 **180 元**。
2. **测试（Testing）**　再导入 `another.csv`。这次是 F03，同一天又买了一份 60 元的早餐，二月变成 **240 元**。选缺日期的 `missing.csv`，应有提示，金额不变。
3. 下载备份。在另一个窗口打开同一份网页，加载备份。先取消，确认原本的数据还在。再加载并确认，二月应回到 **240 元**，一月仍是 **560 元**。

**审查（Review）** 可以找另一个人或开新对话，看看自己漏了什么。把重复导入、退款、还原这几个例子留下来，每次改版都用同一组标准评估助手的成果，就是**评测（Evaluation，简称 Eval）**。

```text
请照 check-ledger
先看有没有 F03。
用模拟账单检查记账本。
列出预期和实际结果。
没测过的也请写清楚。
```

## 换个人试试看

可以只交给朋友 `index.html`、`LICENSE`、模拟账单和一份自己写的使用说明。先检查网页里没有私人明细，不附备份。朋友能不开助手就导入账单、看月报，再自己备份和还原吗？没有人方便试，可以自己另开空文件夹练一次。

想自己加功能？可以试着导出 Excel，或参考 [Firefly III](https://github.com/firefly-iii/firefly-iii) 如何管理多个账户。AGPL-3.0 license（传染性开源）— 修改后散布的衍生产品需遵守条款。做到这里就能看[精选资源](#b5-resources)和[完成条件](#b5-check)。

<small>Firefly III 许可核对 · 2026-12-30 UTC</small>

<a id="ledger-options"></a>
## 选做｜用另一个项目练习程序测试

以下使用 [B4 选做练习](code-and-test.zh-Hans.md#save-point) 修好的 `shopping-list`，不用动记账本。

<details markdown="1">
<summary>选做｜改一下食材的到期日，清单会跟着变吗？</summary>

<a id="verify-list"></a>

<p align="center"><img src="../../resources/ui/course/goal.webp" width="26" height="26" align="absmiddle" alt=""> 先算一次 &nbsp; → &nbsp; <img src="../../resources/ui/course/terminal.webp" width="26" height="26" align="absmiddle" alt=""> 请助手跑 &nbsp; → &nbsp; <img src="../../resources/ui/course/check.webp" width="26" height="26" align="absmiddle" alt=""> 对照结果</p>

**换一个日期试试**

**① 先算给自己看。** 奶奶要 3 颗番茄、4 颗蛋。假设今天是 10 月 8 日，蛋一样过期了。这次把番茄的到期日从 12 日改成 1 日。你觉得要买几颗？

**② 再让助手算一次。** 可以在 B4 的文件夹开个新对话，粘贴这段。

```text
请用 shopping.py 的
to_buy 算两次。
食谱要 3 颗番茄和
4 颗蛋。
第一次用原本的库存，
第二次只在试算时把
番茄到期日改成
2026-10-01。
请列出指令和两次结果，
不要改文件。
不能运行的话请告诉我。
```

| 番茄到期日 | 要买的番茄 | 要买的蛋 |
|:---|:---|:---|
| 10 月 12 日 | 1 颗 | 4 颗 |
| 10 月 1 日 | 3 颗 | 4 颗 |

**③ 对照运行记录。** 第二次多买 2 颗番茄，因为原本那 2 颗也过期了。若答案是 2 颗番茄、3 颗蛋，先看它是不是用了程序内置的食谱。

只看到一段解释，找不到运行记录？目前只能说数字算对了。可以用 [B4 的指令](code-and-test.zh-Hans.md#red-light) 另查原食谱，奶奶这份仍要分开试。

**想自己用 Python 验算吗？**

可以在 B4 修好的文件夹里添加 `check_recipe.py`，粘贴这段，运行 `python check_recipe.py`。程序只改内存里的副本，会依序打印两份清单。

```python
from copy import deepcopy
from shopping import FRIDGE, TODAY, to_buy

recipe = {"番茄": 3, "蛋": 4}
fridge = deepcopy(FRIDGE)
print(to_buy(recipe, fridge, TODAY))
fridge["番茄"]["expires"] = "2026-10-01"
print(to_buy(recipe, fridge, TODAY))
```


</details>

<a id="github-practice"></a>
## 选做｜跟别人一起改程序

家人问“番茄明天就到期了，清单能不能提醒先用掉？”这次就拿这个需求，练习在 GitHub 一起看修改。

这里改用程序内置的食谱。先完成 [B4 的 Git 练习](code-and-test.zh-Hans.md#save-point)和[提交前检查](../../stages/harness-and-loop.zh-Hans.md#harness)。确认 4 项测试通过，把要分享的规则文件和 Skill 逐一检查、提交，再往下做。

有 GitHub 账号。第一次用？先看[开源项目入门](../../resources/github-guide.zh-Hans.md)。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

大约一小时。示例很小，每次检查通常不到一分钟。私人项目会用到 GitHub Actions 的免费分钟数，先到账号的 Billing 页看剩多少。请助手做事的部分，照你的方案计算额度。

</details>

<a id="-先认识三个核心词"></a>
## 🧩 先认识四个核心词

- **分支（Branch）** 项目的一份分身。在上面改，不会动到正式版 `main`。
- **合并请求（Pull Request，PR）** 把修改摊开来给人看，同意了才放进正式版本。
- **持续集成（Continuous Integration，CI）** 每次有人提交修改，就自动检查一次。这里用 **GitHub Actions** 跑测试。
- **审查（Review）** 合并前，由人看过差异和检查结果，再决定要不要收。

## 📚 必读

这份书单搭配选做练习。

1. [GitHub：关于合并请求](https://docs.github.com/en/pull-requests/get-started/about-pull-requests)　知道 PR 页面上每个标签页在看什么。
2. [GitHub Actions 安全使用](https://docs.github.com/en/actions/reference/security/secure-use)　先看“只给需要的权限”。

## 🛠 动手练习

<a id="put-online"></a>
### 练习 1：把项目放上 GitHub

**① 先看一眼要上传什么。** 请只分享练习文件，确认没有密码、电话或地址。也可以用 [B2 的分享前检查](A2-cli-workflow.zh-Hans.md#cli-6) 再看一次。

**② 创建 GitHub 仓库。** 名称填 `shopping-list`，选 **Private**，其余留空。创建后选 **HTTPS**，复制以 `.git` 结尾的网址。

**③ 把文件夹送上去。** 把 `你的网址` 换成刚才那个网址。

```bash
git branch -M main
git remote add origin 你的网址
git push -u origin main
```

刷新页面，看到 `shopping.py` 就成功了。

<details markdown="1">
<summary>要你登录？照这样做</summary>

- **跳出浏览器**　照页面提示登录就好。
- **终端问 Username 和 Password**　GitHub 不收账号密码。建议装 [GitHub CLI](https://cli.github.com/)，执行 `gh auth login` 照提示做，再 push 一次。

密码和密钥不要贴给助手。

</details>

<a id="cli-10"></a>
### 练习 2：请 GitHub 也跑一次测试

上一站的检查只装在你的电脑上。换一台电脑，或在网页上直接改，它就管不到。

**① 新增检查文件。** 在 GitHub 项目页选 **Add file → Create new file**，文件名填 `.github/workflows/tests.yml`，粘贴这段。

```yaml
name: Tests
on: pull_request
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - run: python3 -m unittest
```

意思是：有人开 PR，就在一台干净的电脑上跑测试。`contents: read` 只让它读文件，`timeout-minutes` 让它最多跑五分钟。

**② 按 Commit changes**，直接存到 `main`。

**③ 抓回自己的电脑。**

```bash
git pull
```

<a id="plan-first"></a>
### 练习 3：先看计划，再同意动手

<details markdown="1">
<summary>看这次的需求和可以拷贝的提问</summary>

把助手[设成只读](A1-cli-intro.zh-Hans.md#permission-modes)，粘贴家人的需求。

```text
家人想要这个功能：
食材今天或明天到期，
清单就提醒“先用掉”。
后天以后的不用提醒，
已经过期的也不用。

先列计划：
1. 要加哪些考题
2. 要改哪些文件
3. 怎样算做完
先不要改文件。
```

看计划时，问自己三件事。

- **考题有没有分清楚四种日子？** 过期、今天、明天、后天，各有不同答案。
- **只动了该动的文件吗？** 应该只有 `shopping.py` 和 `test_shopping.py`。
- **看得懂吗？** 看不懂就请它用白话再说一次，别急着同意。

</details>

<a id="run-the-flow"></a>
### 练习 4：放手让它做完，再交给你

<details markdown="1">
<summary>核对修改和测试，再上传分支</summary>

计划没问题，就[切回可以改文件的模式](A1-cli-intro.zh-Hans.md#switch-mode)，在**同一个对话**粘贴这段。换模式会重开对话的话，先复制计划，再一起粘贴。

```text
照计划做。
1. 开新分支 use-soon。
2. 先加考题，确认
   测试亮红灯。
3. 改程序，跑测试。
   没过最多改 3 次。
4. 绿灯后，做一次
   分享前检查。
5. 列出改了哪些文件、
   改了几次、还有什么
   不确定的地方。
不要提交，也不要上传。
```

分享前检查可能会列出两个尚未提交的文件。刚才请助手把修改留给你看，所以这很正常。

**它停下来之后，换你验收。** 先执行 `python -m unittest`。再打开 `shopping.py`，把番茄的到期日改成 `2026-10-09`，保存后执行一次。

```bash
python shopping.py
```

```text
要买：蛋 3 颗
先用掉：番茄
```

用词和数量可能不太一样，有提醒番茄就好。看完把日期改回 `2026-10-12`，再用 `git diff` 确认差异里只剩新功能。

**都对了，再提交、上传。** 先执行 `git branch --show-current`，要看到 `use-soon`。看到 `main` 的话，先执行 `git switch -c use-soon`。

```bash
git add shopping.py test_shopping.py
git commit -m "Remind me to use food soon"
git push -u origin use-soon
```

</details>

<details markdown="1">
<summary>助手已经自己提交了？</summary>

这时 `git diff` 是空的，改用 `git diff origin/main` 看它改了什么。没问题就直接执行最后一行。之后回 [B2](A2-cli-workflow.zh-Hans.md#cli-5) 看规则，把提交改成要先问你。

</details>

<a id="open-pr"></a>
### 练习 5：开 PR，确认检查真的有用

**① 开 PR。** 回到 GitHub 页面，按 **Compare & pull request**。说明栏写清楚三件事，再按 **Create pull request**。

```text
改了什么：
今天或明天到期的食材，
会提醒先用掉。
怎么确认：
加了考题，全部通过。
请帮我看：
提醒的文字清楚吗？
```

往下卷，等到 **Tests** 旁边出现绿色勾勾。

<details markdown="1">
<summary>看不到 Tests，或它是红色的？</summary>

- **看不到**　检查文件要在 `main` 里，路径是 `.github/workflows/tests.yml`。先存好检查文件，再开 PR。
- **自己电脑上绿灯，GitHub 红灯**　点进去看是哪一题。常见原因是提交时漏了文件。

</details>

**② 故意弄坏一次。** 在 PR 页点标题下方的 `use-soon`，直接用网页编辑 `shopping.py`，最后加一行 `oops`，前面不要有空格，存到同一个分支。

你电脑上的检查管不到网页，所以存得进去。但是过一会儿，PR 会变成**红色叉叉**。点进去看，能找到 `NameError`。

**③ 改回来。** 再编辑一次，删掉 `oops`。等它变回绿灯。

**只看过绿灯，还不知道检查有没有用。** 看过它亮红灯，才能放心。

<a id="you-decide"></a>
### 练习 6：由你决定要不要合并

**绿灯就能合并吗？** 可以先在 PR 打开 **Files changed**，看看有没有改错地方。

- [ ] 只改了 `shopping.py` 和 `test_shopping.py`。
- [ ] 原本的考题都还在，也没有被改答案。
- [ ] 看得懂每一段新程序在做什么，或请助手解释过。
- [ ] 最后一次检查是绿灯，不是前面那次。

都打勾了，就按 **Merge pull request**。有一项不确定就先不要合并，留言问清楚。

最后回到自己的电脑，拿到合并后的版本。

```bash
git switch main
git pull
```

<a id="动手练习-cli-11看一次运行的收据"></a><a id="动手练习-cli-11看一次执行的收据"></a><a id="cli-11"></a>
<a id="练习-7留一张收据"></a>
### 练习 7：这次请助手帮忙，花了多少时间？

<details markdown="1">
<summary>比较自己做和请助手做花了多久</summary>

等助手更久，还是自己检查更久？把两段时间都记下来，下次就能比较。

```text
需求：提醒先用快到期的
改了几次才过：
等助手处理了几分钟：
我花了几分钟检查：
助手用了多少额度：
我发现了哪些问题：
```

查不到的可以写“未确认”。想知道省了多少时间，可以自己做一次类似的事，比较两次各花了多久。

</details>

<a id="动手练习-cli-12安全地把-skill-交给队友"></a><a id="动手练习-cli-12把-skill-安全交给队友"></a><a id="cli-12"></a>
### 练习 8：交给另一个人试试

规则、Skill 和检查都存在项目里，拿到项目的人就有同一套。

请家人或同事帮忙，先在 GitHub 项目的 **Settings → Collaborators** 邀请他。只有自己一个人？先执行 `cd ..` 离开这个文件夹，再假装是新来的人。

```bash
git clone 你的网址 new-friend
cd new-friend
git config core.hooksPath hooks
```

第三行要自己执行一次。Git 不会自动打开别人的检查文件，这是为了保护你。

打开助手，设成只读，问它：

```text
我第一次用这个项目。
请读项目规则和说明，
告诉我：
1. 这个项目做什么
2. 改文件要遵守什么
3. 怎么确认没改坏
只回答，不要改文件。
```

三题都答得出来，交接就完成了。答不出来，代表说明还缺了什么，回去补上。

<a id="只记住这个-production-安全循环"></a><a id="先走安全阶梯"></a><a id="只记得这个-production-安全循环"></a><a id="要多开一项权限吗先问三个问题"></a>
## 🔑 想让它做更多？先问三个问题

- **它能碰到什么？** 多开一个文件夹、一个账号，都算。
- **从哪里查它做过什么？** 差异、测试结果和 PR 都是记录。
- **做错了怎么还原？**

有一题答不出来，就先维持原来的权限。助手升级后，也建议先在练习项目重跑一次练习 5，确认检查还挡得住，再看看[规则能不能删短](../../stages/review-and-trim.zh-Hans.md#trim)。

<a id="动手练习-cli-10让-pr-多一个只读检查员"></a><a id="ai-in-ci"></a>
### 选做：让 AI 也看一次 PR

测试只会抓到考过的题目。可以再请另一个助手读差异，挑出可疑的地方。它只提供意见，决定的还是你。

最简单的做法，是另开一个只读的新对话，跟[上一页的练习 1](../../stages/review-and-trim.zh-Hans.md#review) 一样。

```text
请看 use-soon 分支
和 main 的差异。
找出可能出错的地方，
附上文件名和行号。
没有把握就说没把握。
不要改文件。
```

<details markdown="1">
<summary>想让 AI 在 GitHub 上自动审查？先看风险</summary>

Claude Code 和 Codex 都有官方的 GitHub Action，可以在 PR 上留言。设置方式请看 [Claude Code 官方文档](https://code.claude.com/docs/en/github-actions)或 [Codex 官方文档](https://learn.chatgpt.com/docs/github-action)。用 GitHub Copilot 或 Grok Build 的话，入口在[上一页](../../stages/review-and-trim.zh-Hans.md#review)。动手前先确认这几件事。

- 只在自己的练习项目和自己开的分支测试。别人送来的 PR 可能藏着要助手照做的指令。
- 密钥存在 GitHub 的 **Secrets**，不写进文件、提示词或记录。
- 工作流程只给 `contents: read`。需要留言时，再单独加上那一项权限。
- 不要用 `pull_request_target` 去下载陌生人的程序来执行。
- 把第三方 Action 固定在完整的 commit SHA。版本标签可能会被移到别的内容。
- 设置时间上限和每月花费上限。模型费用和 GitHub Actions 分钟数要分开看。

</details>

<a id="-playbook-4派遣-subagent-跑独立任务"></a>
<a id="动手练习-cli-9只连接一个-mcp-server"></a><a id="动手练习-cli-9只连一个-mcp-server"></a><a id="cli-9"></a>
### 还想学什么？

- **接外部资料**　回到 [B3](../../stages/05-claude-code-ecosystem.zh-Hans.md#connect-recipes)，练习只读一个文件夹。
- **请两个助手分工**　一个查资料、一个改文件，看 [B3 的 5.5](../../stages/05-claude-code-ecosystem.zh-Hans.md#track-b-start) 和[派工示例集](../../resources/subagent-cookbook.zh-Hans.md)。
- **比较很多次的结果**　先看 [C4 的评测和记录](../../stages/07-multi-agent-production.zh-Hans.md)，再挑下面的工具。
- **用手机接着看**　做法收在下面。小屏幕上看不懂的指令，先不要按同意。

<a id="from-your-phone"></a>
<details markdown="1">
<summary>想离开电脑，用手机接着看？</summary>

助手还在做，你可以先离开座位。用手机就能看进度、补一句话，或决定要不要让它执行。

- **Claude Code**　在 Claude Code 的对话里输入 `/remote-control`，用手机的 Claude App 扫 QR code。要有付费方案，只有 API 密钥不能用。[官方说明](https://code.claude.com/docs/en/remote-control)
- **Codex**　打开 ChatGPT 桌面版的 **Settings → Connections → Control this Mac or PC**，用手机扫 QR code。官方步骤写的是 iOS 版 ChatGPT。[官方说明](https://learn.chatgpt.com/docs/mobile)
- **Antigravity**　用桌面版，到 **Settings → Environments → Remote Control** 打开，再用手机 App 扫 QR code。用 CLI，输入 `/remote-control`，再用手机打开它打印出的链接，终端窗口不要关。手机和电脑要登录同一个 Google 账号。手机 App 在欧洲经济区、英国和瑞士还不能用。[设置步骤](https://antigravity.google/docs/remote-control/) · [适用地区](https://antigravity.google/docs/mobile/overview/)

**电脑要开着，也要联网。** 上面三种都是在你的电脑上做事，电脑一睡着就停住。想关掉电脑，就改用它们的云端版，工作会在厂商的机器上跑。用公司账号的话，可能要管理员先开启。

**小屏幕上，看清楚再按同意。** 指令看不懂，或差异没看完，就先不要同意，回到电脑再决定。合并 PR 也一样。

<small>官方文档核查 · 2026-12-26 UTC · 未实测</small>

</details>

<a id="b5-resources"></a>
## 🎯 精选 Projects

星号代表本教材的推荐度。五星是优先阅读的入口。安装前先确认来源和权限。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具与学习资源">
<table align="center">
<thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">来源</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">安全连接 MCP</th><td><div data-field="entry"><strong>MCP Connect to local servers</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎么只开放指定的文件夹</div><div data-field="when"><strong>适用：</strong> 第一次接自己电脑上的工具</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>MCP Security Best Practices</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 只给需要的权限，保护登录凭证</div><div data-field="when"><strong>适用：</strong> 要连账号或远程服务前</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>github-mcp-server</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> <code>--read-only</code>，还有怎么挑要开的工具</div><div data-field="when"><strong>适用：</strong> 让助手读 GitHub 的 PR 和 issue</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/github/github-mcp-server">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>servers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 官方示范用的服务器，写明不适合直接上线</div><div data-field="when"><strong>适用：</strong> 想看 MCP 服务器怎么写</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/modelcontextprotocol/servers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle" width="80">验证与审查</th><td><div data-field="entry"><strong>GitHub Actions Secure Use</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 权限给最少、小心外人写的内容、固定版本</div><div data-field="when"><strong>适用：</strong> 检查流程要用到密钥前</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://docs.github.com/en/actions/reference/security/secure-use">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code GitHub Actions</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎么设置、要给哪些权限</div><div data-field="when"><strong>适用：</strong> 在 GitHub 上用 Claude Code 检查</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://code.claude.com/docs/en/github-actions">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-code-action</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 官方示例和可以填的字段</div><div data-field="when"><strong>适用：</strong> 想从现成模板开始</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/anthropics/claude-code-action">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Codex GitHub Action</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 权限、什么时候启动、结果在哪里看</div><div data-field="when"><strong>适用：</strong> 在 GitHub 上用 Codex 检查</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://learn.chatgpt.com/docs/github-action">OpenAI 官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>codex-action</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> <code>:read-only</code> 和安全设置</div><div data-field="when"><strong>适用：</strong> 查最新的字段和示例</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/openai/codex-action">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Playwright CLI</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 从终端开网页、点按钮、截图</div><div data-field="when"><strong>适用：</strong> 改完网页，确认按钮还能用</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/microsoft/playwright-cli">GitHub repo</a> · Apache-2.0<br><small>核查：2026-11-19 UTC</small></div></td></tr>
</tbody>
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

找到想用的工具后，先别急着安装。先确认来源、需要的权限、最近有没有更新，以及怎么移除。

<a id="a3-check"></a>

<a id="-track-a-完成检查"></a>

<a id="b5-check"></a>

## ✅ 路线 B 完成检查

- [ ] 我能说明两份同额早餐为什么都该算，重复导入同一笔却不能算。
- [ ] 我还原过备份，核对二月 240 元，也知道怎么交给别人用。

- [ ] 选做 GitHub 练习时，我看过测试从红灯变绿灯，也看过修改才决定是否合并。

- 想把整套流程用在工作上，就做[结业专题](../../CAPSTONE.zh-Hans.md#track-a-project)“用助手比价”。
- 想让助手操作网页，看[选修：操作网页](../../stages/08-agent-interfaces.zh-Hans.md)。
- 想自己写一个助手，从 [C1](../../stages/03-tool-use-and-hello-agent.zh-Hans.md) 开始。
