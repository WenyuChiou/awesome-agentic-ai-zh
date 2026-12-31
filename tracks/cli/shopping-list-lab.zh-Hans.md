# 选做｜用买菜清单练习 Git 和自动测试

> [繁體中文](./shopping-list-lab.md) | **简体中文** | [English](./shopping-list-lab.en.md)

这是路线 B 的选做练习。想知道程序改了一行，怎么自动检查其他地方有没有跟着出错？这里用一份买菜清单，练习 Git 和自动测试。只想做约饭网页，可以[回到 B4](code-and-test.zh-Hans.md)。

## 📌 学习目标

改一行程序，看看其他食材的数量有没有跟着变。

## 🚪 进入条件

这里需要电脑、Python 和 Git。安装说明在下面的练习里。

<a id="recipe-run"></a>

<a id="ledger-options"></a>
## 选做｜想自己看懂程序改了哪里？

可以[下载买菜清单](../../examples/shopping-list/shopping-list.zh-Hans.zip)，解压一份来改，保留原食谱。先把 `README.txt` 第 4 行改成 `python shopping.py`。

## 🧩 先认识五个核心词

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什么时候用</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" nowrap>找出哪里错</th><td><strong>Bug（程序错误）</strong></td><td>程序照着写的做，但写的不是你要的。</td><td>只数有几颗蛋，没看到期日。</td></tr>
<tr><td><strong>测试（Test）</strong></td><td>一张考卷，题目和正确答案都先写好。</td><td>四题买菜情况，跑一行指令就对完答案。</td></tr>
<tr><td><strong>红灯、绿灯（Fail／Pass）</strong></td><td>有一题答错就是红灯，全对才是绿灯。</td><td>一开始是红灯，修好后变绿灯。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>留一条后路</th><td><strong>Git（版本管理）</strong></td><td>像游戏的存档功能。</td><td>比对改了哪里，也能回到之前的样子。</td></tr>
<tr><td><strong>Commit（提交）</strong></td><td>把选好的修改记成一个版本。</td><td>修改前、测试通过后各提交一次。</td></tr>
</tbody>
</table>
</div>

## 📚 必读

这份书单搭配选做练习。

1. [用 Git 提交和比较版本](../../resources/github-guide.zh-Hans.md#share-changes)　找回旧版。
2. [Claude Code：让助手能自己检查](https://code.claude.com/docs/en/best-practices)　看为什么要给助手测试。
3. [Python：unittest](https://docs.python.org/3/library/unittest.html)　只看开头的示例。

## 🛠 动手练习

在终端或 PowerShell 输入 `cd` 和空格，拖入 `shopping-list`，按回车。

<details markdown="1">
<summary>还没安装 Python 或 Git？</summary>

还没装 Python 或 Git？看[安装说明](../../resources/first-python.zh-Hans.md#first-local-exercise)。必要时把 `python` 换成 `python3` 或 `uv run python`。

</details>

先执行 `ls`，看到 `shopping.py` 再往下。

<a id="save-point"></a>
<a id="练习-1先保存再动手"></a>
<a id="练习-1先存档再动手"></a>
### 练习 1：用 Git 记下第一版

在练习副本运行这行，再展开下面的步骤。提交后会看到 `4 files changed`。

```bash
git init
```

<details markdown="1">
<summary>选取四个文件并提交</summary>

点“保存”会更新文件。**提交**才会把版本记到 Git。

```bash
git add .gitignore README.txt shopping.py test_shopping.py
git commit -m "Start"
```

出现 `Author identity unknown`？照[这里的说明](../../resources/first-python.zh-Hans.md#first-commit-author)填名字，再执行最后一行。

</details>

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

只有过期那题会错。

<details markdown="1">
<summary>怎么读这段错误消息？</summary>

输出很长，先找这几行。

```text
FAIL: test_3_expired
- {}
+ {'蛋': 3} : 过期重买
FAILED (failures=1)
```

`-` 后面是程序给的答案，`{}` 表示什么都不买。`+` 后面是正确答案，要买 3 个鸡蛋。四题错了一题，就是红灯。

</details>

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

程序只算数量，没看日期。

只读时不能运行？可以粘贴练习 2 的错误消息。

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

四题都要通过。

它要运行命令时，看清楚是 `python -m unittest` 再同意。

<details markdown="1">
<summary>没通过，怎么重试或还原？</summary>

**没通过？** 贴回错误，最多试三次。`HEAD` 是上次提交。先看 `git diff HEAD -- shopping.py`，确定要放弃这个文件的所有修改再还原。

```bash
git restore --staged --worktree -- shopping.py
```

</details>

<a id="check-it"></a>
### 练习 5：自己验收四件事

**①** `python -m unittest` 最后应该是 `OK`。

应该只改了 `shopping.py`，清单上只有 3 个鸡蛋。

<details markdown="1">
<summary>查看文件、比对结果，再提交</summary>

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

</details>

<a id="try-another"></a>
### 练习 6：换一种食材，再还原

打开 `shopping.py`，把番茄的到期日改成 `2026-10-01`，保存后再执行。

```text
要买：番茄 2 颗
要买：蛋 3 颗
```

试完记得还原，清单上应该只剩 3 个鸡蛋。

<details markdown="1">
<summary>怎么还原？如果只买蛋呢？</summary>

**只买蛋？** 可能只改了鸡蛋的判断。用 `git restore shopping.py` 还原，请助手也处理其他过期食材，再做练习 5。

试完用 `git restore shopping.py` 还原。再跑一次，应该只买 3 个鸡蛋。

</details>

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

[买菜清单](../../examples/shopping-list/shopping-list.zh-Hans.zip) 附上完整程序和四项测试，适合第一次练习调试。

## ✅ 自我检查

- [ ] 四项测试都通过，而且我能说明为什么过期的蛋不能算进库存。

[回到 B4](code-and-test.zh-Hans.md) · [接着用 GitHub 一起改](github-lab.zh-Hans.md)
