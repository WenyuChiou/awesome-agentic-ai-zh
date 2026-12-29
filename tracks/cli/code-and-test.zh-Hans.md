# B2 — 改完程序，怎么知道没弄坏？

> [繁體中文](./code-and-test.md) | **简体中文** | [English](./code-and-test.en.md)

> [← B1 改一行，再还原](A1-cli-intro.zh-Hans.md) · **路线 B · 用 Coding Agent** · [下一站：B3](A2-cli-workflow.zh-Hans.md)

<!-- freshness: canonical=tracks/cli/code-and-test.md; verified_on=2026-12-22; scope=licenses,project-status; max_age_days=90 -->

家里有 6 颗蛋，10 月 5 日就到期了。今天是 10 月 8 日，买菜清单却说“都够了，不用买”。

可以请助手改程序。**不会编程**也能检查它有没有改对。

## 📌 学习目标

- 跑测试，看哪一题没通过。
- 先问原因，再让助手动手改。
- 对比修改，确认测试没变。
- 用 **Git** 保留原来的版本。

## 🚪 进入条件

做完 [B1](A1-cli-intro.zh-Hans.md)，桌面上有 `shopping-list` 文件夹。

<details markdown="1">
<summary>要装什么？要花多久？会收费吗？</summary>

- 用 Python 跑测试，用 Git 看助手改了哪里。[怎么装](../../resources/first-python.zh-Hans.md#first-local-exercise)
- 大约 40 分钟，不含安装。
- 测试和 Git 不收费。请助手做事的部分，照你的方案计算额度。

</details>

## 🧩 先认识五个核心词

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">什么时候用</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">找出哪里错</th><td><strong>Bug（程序错误）</strong></td><td>程序照着写的做，但写的不是你要的。</td><td>只数有几颗蛋，没看到期日。</td></tr>
<tr><td><strong>测试（Test）</strong></td><td>一张考卷，题目和正确答案都先写好。</td><td>四题买菜情况，跑一行指令就对完答案。</td></tr>
<tr><td><strong>红灯、绿灯（Fail／Pass）</strong></td><td>有一题答错就是红灯，全对才是绿灯。</td><td>一开始是红灯，修好后变绿灯。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">留一条后路</th><td><strong>Git（版本管理）</strong></td><td>像游戏的存档功能。</td><td>比对改了哪里，也能回到之前的样子。</td></tr>
<tr><td><strong>Commit（提交）</strong></td><td>把选好的修改记成一个版本。</td><td>修改前、测试通过后各提交一次。</td></tr>
</tbody>
</table>
</div>

## 📚 必读

1. [用 Git 提交和比较版本](../../resources/github-guide.zh-Hans.md#share-changes)
2. [Claude Code：让助手能自己检查](https://code.claude.com/docs/en/best-practices)　看为什么要给助手测试。
3. [Python：unittest](https://docs.python.org/3/library/unittest.html)　只看开头的示例。

## 🛠 动手练习

在终端或 PowerShell 输入 `cd` 和空格，拖入 `shopping-list`，按回车。

还没装 Python 或 Git？看[安装说明](../../resources/first-python.zh-Hans.md#first-local-exercise)。必要时把 `python` 换成 `python3` 或 `uv run python`。

先执行 `ls`，看到 `shopping.py` 再往下。

<a id="save-point"></a>
<a id="练习-1先保存再动手"></a>
<a id="练习-1先存档再动手"></a>
### 练习 1：用 Git 记下第一版

点“保存”会更新文件。**提交**才会把版本记到 Git。

```bash
git init
git add .
git commit -m "Start"
```

看到 `4 files changed`，第一版就提交好了。

出现 `Author identity unknown`？照[这里的说明](../../resources/first-python.zh-Hans.md#first-commit-author)填名字，再执行最后一行。

<a id="red-light"></a>
### 练习 2：跑测试，看见红灯

先执行程序。

```bash
python shopping.py
```

它说“都够了，不用买”。再让测试对答案。

```bash
python -m unittest
```

输出很长，先找这几行。

```text
FAIL: test_3_expired
- {}
+ {'蛋': 3} : 过期重买
FAILED (failures=1)
```

`-` 后面是程序给的答案，`{}` 表示什么都不买。`+` 后面是正确答案，要买 3 颗蛋。四题错了一题，就是红灯。

<a id="ask-why"></a>
### 练习 3：先问原因，还不要改

把助手[设成只读](A1-cli-intro.zh-Hans.md#permission-modes)，粘贴这段。

```text
请执行这行测试，
会有一题没过：
python -m unittest
再读 shopping.py
和 test_shopping.py。
用一句话说原因，
再说你打算改哪里。
先不要改文件。
```

**程序只看数量，没看日期。** 测试没错，改程序就好。

**它说只读时不能执行指令？** 把练习 2 的红灯消息贴给它，一样问原因。

<a id="fix-it"></a>
### 练习 4：让它修

[切回可修改文件的模式](A1-cli-intro.zh-Hans.md#switch-mode)，接着问。如果换了对话，请附上刚才的回答。

```text
照你刚才说的修。
只改 shopping.py，
不要改测试，
也不要写死“蛋”。
到期日当天还能用。
改完跑一次
python -m unittest
```

它要执行指令时，看清楚是 `python -m unittest` 再同意。

**没通过？** 贴回错误，最多试三次。`HEAD` 是上次提交。先看 `git diff HEAD -- shopping.py`，确定要放弃这个文件的所有修改再还原。

```bash
git restore --staged --worktree -- shopping.py
```

<a id="check-it"></a>
### 练习 5：自己验收四件事

**① 真的绿灯吗？** 自己跑 `python -m unittest`，最后一行要是 `OK`。

**② 只改了该改的文件吗？**

```bash
git status --short
```

应该只有 `shopping.py`。如果测试也变了，先看 `git diff HEAD -- test_shopping.py`。确定要放弃测试文件的修改，再执行下一行。

```bash
git restore --staged --worktree -- test_shopping.py
```

再看一次 `git status --short`，只剩 `shopping.py` 就重新跑测试。

**③ 改了什么？**

```bash
git diff HEAD -- shopping.py
```

行首 `-` 是旧写法，`+` 是新写法。番茄过期也会重新买吗？

**④ 清单对了吗？** 执行 `python shopping.py`，应该看到“要买：蛋 3 颗”。

四项都对就能提交。

```bash
git add shopping.py
git commit -m "Rebuy expired food"
```

<a id="try-another"></a>
### 练习 6：换一种食材，再还原

绿灯只代表考过的题目答对了。再试一题没考过的。

打开 `shopping.py`，把番茄的到期日改成 `2026-10-01`，保存后再执行。

```text
要买：番茄 2 颗
要买：蛋 3 颗
```

**只买蛋？** 可能只改了鸡蛋的判断。用 `git restore shopping.py` 还原，请助手也处理其他过期食材，再做练习 5。

试完用 `git restore shopping.py` 还原。再跑一次，应该只买 3 颗蛋。

<details markdown="1">
<summary>选做｜先加一题考题，再改程序</summary>

葱没写要几根，买菜清单该怎么办？[Stage 3 的步骤清单](../../stages/tools-and-skills.zh-Hans.md#step-card)会标“待确认”，这个程序还不会。

请助手**先加第五题考题**，写清楚葱要标“待确认”。跑一次测试，看它变红灯。再请它改程序，让五题都变绿灯。

先写考题再改程序，叫**测试驱动开发（Test-Driven Development，TDD）**。

试完执行 `git restore --staged --worktree -- shopping.py test_shopping.py`。后面几站都从四题开始。

</details>

<a id="-卡住了先看是哪一种"></a>

## 🙋 测试结果不对，怎么查？

- **`Ran 0 tests`**　你可能不在 `shopping-list` 里。
- **找不到 `python`**　改用 `python3`、`py` 或 `uv run python`。
- **找不到 `git`**　装好后，重开终端。
- **一开始就是绿灯**　文件可能改过了。重新解压一份。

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

<small>资料核查：2026-12-22 UTC</small>

<a id="b2-check"></a>
## ✅ 进 B3 前的自我检查

- [ ] 我看过红灯，说得出是哪一题错、为什么错。
- [ ] 我自己跑过测试，也确认测试文件没有被改。
- [ ] 我换了番茄的到期日，清单跟着变。
- [ ] 我还原过一次，修好的版本还在。

“不要改测试”“改完跑一次测试”，每次都要重讲吗？到 [B3](A2-cli-workflow.zh-Hans.md) 把规则存下来。
