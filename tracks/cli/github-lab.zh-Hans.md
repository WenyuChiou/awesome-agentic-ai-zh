# 选做｜用 GitHub 跟别人一起改

> [繁體中文](./github-lab.md) | **简体中文** | [English](./github-lab.en.md)

> [← 回到 B5 做完成](A3-cli-production.zh-Hans.md) · **路线 B 的选做练习** · [先做买菜清单](shopping-list-lab.zh-Hans.md)

<!-- freshness: canonical=tracks/cli/github-lab.md; verified_on=2026-12-30; scope=github-actions; max_age_days=90 -->

家人问“番茄明天就到期了，清单能不能提醒先用掉？”这次就拿这个需求，练习在 GitHub 一起看修改。

这一页会用到程序和 Git，**跳过也不影响完成路线 B**。

## 📌 学习目标

- 提交前、上传后，各自动跑一次测试。
- 先看计划，再让助手动手。
- 看过差异和检查结果，由你决定要不要收下修改。

## 🚪 进入条件

- 做完[买菜清单练习](shopping-list-lab.zh-Hans.md#save-point)，四项测试都通过。
- 有 GitHub 账号。第一次用？先看[开源项目入门](../../resources/github-guide.zh-Hans.md)。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

大约一到两小时。示例很小，每次检查通常不到一分钟。私有项目会用到 GitHub Actions 的免费分钟数，先到账号的 Billing 页看剩多少。请助手做事的部分，照你的套餐计算额度。

</details>

<a id="-先认识三个核心词"></a>
## 🧩 先认识四个核心词

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什么时候用</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>动手改</th><td><strong>分支（Branch）</strong></td><td>项目的一份分身。在上面改，不会动到正式版 <code>main</code>。</td><td>在 <code>use-soon</code> 加上到期提醒。</td></tr>
<tr><td><strong>合并请求（Pull Request，PR）</strong></td><td>把修改摊开来给人看，同意了才放进正式版本。</td><td>说明改了什么、怎么确认。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>合并前</th><td><strong>持续集成（Continuous Integration，CI）</strong></td><td>每次有人提交修改，就自动检查一次。</td><td>用 <strong>GitHub Actions</strong> 跑测试。</td></tr>
<tr><td><strong>审查（Review）</strong></td><td>由人看过差异和检查结果，再决定要不要收。</td><td>这次由你来看。</td></tr>
</tbody>
</table>
</div>

## 📚 必读

这份书单搭配选做练习。

1. [GitHub：关于合并请求](https://docs.github.com/en/pull-requests/get-started/about-pull-requests)　知道 PR 页面上每个标签页在看什么。
2. [GitHub Actions 安全使用](https://docs.github.com/en/actions/reference/security/secure-use)　先看“只给需要的权限”。

## 🎒 开始前，先准备两样

<a id="commit-check"></a>
### 让 Git 先挡一次

让 Git 在测试失败时拦下提交，保留修改。

**① 在 `shopping-list` 新建 `hooks` 文件夹**，里面新建无扩展名的 `pre-commit`。

```sh
#!/bin/sh
python -m unittest
```

第二行的 `python` 可以换成你平常用的命令。

**② 叫 Git 使用它。**

```bash
git config core.hooksPath hooks
```

macOS 和 Linux 再多跑一行，让文件可以执行。

```bash
chmod +x hooks/pre-commit
```

**③ 试试看。** 在 `shopping.py` 最后另起一行，顶格写 `oops` 再保存。

`-am` 会一起提交已跟踪文件的修改和删除。先用 `git status --short` 确认只改了 `shopping.py`。新的 `hooks` 文件夹下一步再加。

```bash
git commit -am "Break it"
```

`FAILED (errors=1)` 表示测试失败，提交应该被拦下。看到 `1 file changed`？可以看下方的排查说明。

**④ 还原，再提交检查文件。**

```bash
git restore shopping.py
git add hooks
git commit -m "Check before commit"
```

看到 `OK`，就能提交检查文件。

<details markdown="1">
<summary>测试没通过，为什么还是提交成功了？</summary>

- **出错的版本已经提交了？** 先照下面几点找出原因，修好检查文件。再打开 `shopping.py`，删掉最后一行的 `oops`，保存后执行 `git commit -am "Remove oops"`。看到 `OK` 才会提交。接着重做第 ③ 步，这次会被挡下来。
- `oops` 前面有空格？Python 会把它当成上一段的一部分，测试跑不到那里。把空格删掉，再做一次第 ③ 步。
- 文件名要是 `pre-commit`，不能多出 `.txt`。
- macOS 和 Linux 看到 `hook was ignored`，代表忘了执行 `chmod`。
- 看到 `python: not found`，把文件里的 `python` 改成 `python3`。用 `uv` 装 Python 的人，改成 `uv run python`。

加上 `--no-verify` 可以跳过这道检查。别让助手自动批准含有这个词的命令。等一下的练习 2，会请 GitHub 在每次开 PR 时再跑一次测试。本机漏掉了，那里还会亮红灯。

不想再检查了，就执行 `git config --unset core.hooksPath`。要再开，重跑第 ② 步的第一行。

</details>

<a id="share-check"></a>
### 做一个分享前检查的 Skill

**① 创建技能文件。** 先照 [B2 的表](A2-cli-workflow.zh-Hans.md#cli-5)找到 Skill 文件夹，把缺少的补上。再建 `share-check`，打开后把下文存成 `SKILL.md`。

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

**② 只提交这份 Skill。** 示例用 `.agents/skills/`，请换成你的路径。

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

## 🛠 动手练习

<a id="put-online"></a>
### 练习 1：把项目放上 GitHub

**① 先看一眼要上传什么。** 请只分享练习文件，确认没有密码、电话或地址。也可以用 [分享前检查](#share-check) 再看一次。

可以先建一个 **Private** 仓库。上传后，页面会出现 `shopping.py`。

<details markdown="1">
<summary>创建仓库并上传副本</summary>

**② 创建 GitHub 仓库。** 名称填 `shopping-list`，选 **Private**，其余留空。创建后选 **HTTPS**，复制以 `.git` 结尾的网址。

**③ 把文件夹送上去。** 把 `你的网址` 换成刚才那个网址。

```bash
git branch -M main
git remote add origin 你的网址
git push -u origin main
```

</details>

<details markdown="1">
<summary>要你登录？照这样做</summary>

- **跳出浏览器**　照页面提示登录就好。
- **终端问 Username 和 Password**　GitHub 不收账号密码。建议装 [GitHub CLI](https://cli.github.com/)，执行 `gh auth login` 照提示做，再 push 一次。

密码和密钥不要贴给助手。

</details>

<a id="cli-10"></a>
### 练习 2：请 GitHub 也跑一次测试

本地检查无法覆盖在其他电脑或网页上的修改。

**①** 在 GitHub 选 **Add file → Create new file**，填 `.github/workflows/tests.yml`，粘贴以下设置。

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

每个 PR 都会跑测试。`contents: read` 只允许读取，`timeout-minutes` 限时五分钟。

**② 按 Commit changes**，直接存到 `main`。

**③ 同步到电脑。**

```bash
git pull
```

<a id="plan-first"></a>
### 练习 3：先看计划，再同意动手

可以[设成只读](A1-cli-intro.zh-Hans.md#permission-modes)，先看计划。

```text
食材今天或明天到期，
才在清单上提醒
“先用掉”。不改文件。
请列出测试、要改的文件
和验收方法。
```

计划要涵盖已过期、今天、明天和后天，只改 `shopping.py` 和 `test_shopping.py`。看不懂的地方可以先问。

<a id="run-the-flow"></a>
### 练习 4：放手让它做完，再交给你

计划没问题，再[允许编辑](A1-cli-intro.zh-Hans.md#switch-mode)。换了对话的话，记得粘贴计划。

```text
请开分支 use-soon。
先写测试，确认没通过
再按计划改。每改一次
就重测，最多改三次。
全通过后做分享前检查。
列出修改、次数和疑问。
不要提交或上传。
```

测试应该全过，两个文件等你确认。

<details markdown="1">
<summary>核对提醒、还原日期，再提交和上传</summary>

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

**①** 按 **Compare & pull request**，写好说明，再按 **Create pull request**。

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

**②** 点 PR 标题下的 `use-soon`。在网页编辑 `shopping.py`，最后另起一行写 `oops`，不要缩进，存回同一分支。

本地检查不会拦下网页修改。点 PR 的**红色叉叉**，找 `NameError`。

**③** 删掉 `oops`，等检查变回绿灯。

看过它亮红灯，才知道它能发现这个错误。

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

等助手更久，还是自己检查更久？把两段时间都记下来，下次就能比较。

<details markdown="1">
<summary>记录时间和额度</summary>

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

<a id="ai-in-ci"></a>
## 🔎 选做｜让 AI 也看一次 PR

测试只会抓到考过的题目。可以再请另一个助手读差异，挑出可疑的地方。它只提供意见，决定的还是你。

最简单的做法，是另开一个只读的新对话，跟[挑错页的练习 1](../../stages/review-and-trim.zh-Hans.md#review) 一样。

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

Claude Code 和 Codex 都有官方的 GitHub Action，可以在 PR 上留言。设置方式请看 [Claude Code 官方文档](https://code.claude.com/docs/en/github-actions)或 [Codex 官方文档](https://learn.chatgpt.com/docs/github-action)。用 GitHub Copilot 或 Grok Build 的话，入口在[挑错页](../../stages/review-and-trim.zh-Hans.md#review)。动手前先确认这几件事。

- 只在自己的练习项目和自己开的分支测试。别人送来的 PR 可能藏着要助手照做的指令。
- 密钥存在 GitHub 的 **Secrets**，不写进文件、提示词或记录。
- 工作流程只给 `contents: read`。需要留言时，再单独加上那一项权限。
- 不要用 `pull_request_target` 去下载陌生人的程序来执行。
- 把第三方 Action 固定在完整的 commit SHA。版本标签可能会被移到别的内容。
- 设置时间上限和每月花费上限。模型费用和 GitHub Actions 分钟数要分开看。

</details>

<a id="verify-list"></a>
<details markdown="1">
<summary>选做｜改一下食材的到期日，清单会跟着变吗？</summary>

<p align="center"><img src="../../resources/ui/course/goal.webp" width="26" height="26" align="absmiddle" alt=""> 先算一次 &nbsp; → &nbsp; <img src="../../resources/ui/course/terminal.webp" width="26" height="26" align="absmiddle" alt=""> 请助手跑 &nbsp; → &nbsp; <img src="../../resources/ui/course/check.webp" width="26" height="26" align="absmiddle" alt=""> 对照结果</p>

**换一个日期试试**

**① 先算给自己看。** 奶奶要 3 颗番茄、4 颗蛋。假设今天是 10 月 8 日，蛋一样过期了。这次把番茄的到期日从 12 日改成 1 日。你觉得要买几颗？

**② 再让助手算一次。** 可以在 `shopping-list` 文件夹开个新对话，粘贴这段。

```text
请用 shopping.py 的
to_buy 算两次。
食谱要 3 颗番茄和
4 颗蛋。
第一次用原本的库存，
第二次只在试算时把
番茄到期日改成
2026-10-01。
请列出命令和两次结果，
不要改文件。
不能运行的话请告诉我。
```

| 番茄到期日 | 要买的番茄 | 要买的蛋 |
|:---|:---|:---|
| 10 月 12 日 | 1 颗 | 4 颗 |
| 10 月 1 日 | 3 颗 | 4 颗 |

**③ 对照运行记录。** 第二次多买 2 颗番茄，因为原本那 2 颗也过期了。若答案是 2 颗番茄、3 颗蛋，先看它是不是用了程序内置的食谱。

只看到一段解释，找不到运行记录？目前只能说数字算对了。可以用 [这行命令](shopping-list-lab.zh-Hans.md#red-light) 另查原食谱，奶奶这份仍要分开试。

**想自己用 Python 验算吗？**

可以在修好的 `shopping-list` 里新建 `check_recipe.py`，粘贴这段，运行 `python check_recipe.py`。程序只改内存里的副本，会依次打印出两份清单。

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

<a id="projects"></a>
## 🎯 精选 Projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具与学习资源">
<table align="center">
<thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">来源</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">练 Git</th><td><div data-field="entry"><strong><code>learnGitBranching</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 用动画学 Git，先玩前两关，有简体中文</div><div data-field="when"><strong>适用：</strong> 想看懂存档点和分支</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/pcottle/learnGitBranching">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>pre-commit</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎么把很多道检查放在一起</div><div data-field="when"><strong>适用：</strong> 每次存档前都想自动检查</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/pre-commit/pre-commit">GitHub repo</a></div></td></tr>
</tbody>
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
</table>
</div>

找到想用的工具后，先别急着安装。先确认来源、需要的权限、最近有没有更新，以及怎么移除。

## ✅ 自我检查

- [ ] 我看过测试从红灯变绿灯，也知道是哪一行造成的。
- [ ] 我看过修改才决定要不要合并。
- [ ] 别人拿到项目，助手也读得到同一套规则。

[回到 B5](A3-cli-production.zh-Hans.md)，或开始[结业专题](../../CAPSTONE.zh-Hans.md#track-a-project)。
