# B、C 共用 — 模型变强了，规则和检查怎么调？

> [繁體中文](./review-and-trim.md) | **简体中文** | [English](./review-and-trim.en.md)

> [← 边界、Harness 与 Loop](harness-and-loop.zh-Hans.md) · **路线 B、C 共用** · 下一站：[B5 从需求跑到合并](../tracks/cli/A3-cli-production.zh-Hans.md) · [C4 上线](07-multi-agent-production.zh-Hans.md)

<!-- freshness: canonical=stages/review-and-trim.md; verified_on=2026-12-22; scope=agent-review,instruction-files,model-upgrades,licenses,pricing; max_age_days=90 -->

换了新模型，助手一次能改好几个文件，你看不完了。规则文件里还留着半年前写的“一步一步想，不要偷懒”。

这一页做两件事：**请另一个助手挑错，再把过时的规则删掉。** 助手越会做事，做法就可以少讲一点，结果要多检查一次。

## 📌 学习目标

- 请一个没看过对话的助手挑错，再自己试一次，确认是不是真的错。
- 把找到的错写成考题，下次自动拦下来。
- 替规则文件瘦身，再用同一件事比比看有没有变差。

## 🚪 进入条件

- 做完[上一页](harness-and-loop.zh-Hans.md)，看得懂红灯和绿灯，会用 Git 存档和还原。
- 没有 Coding Agent？把内容粘贴到任何聊天助手，请它挑错。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

大约一小时。测试和 Git 不收费。请助手看修改的部分，照你的方案计算额度。

</details>

## 🧩 先认识六个核心词

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">先想什么</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">谁来挑错</th><td><strong>Agent Review（请 Agent 审查）</strong></td><td>一个助手做，另一个助手挑错。</td><td>看看买菜清单哪里会算错。</td></tr>
<tr><td><strong>Diff（差异）</strong></td><td>只列出哪几行改了。</td><td>把这份交给挑错的助手看。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">它说得准吗</th><td><strong>误报（False Positive）</strong></td><td>它说有错，其实没有。</td><td>自己试一次，没错就不用改。</td></tr>
<tr><td><strong>漏抓（False Negative）</strong></td><td>真的有错，它没看到。</td><td>它说没问题，测试还是要跑。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">规则还要吗</th><td><strong>规则文件（AGENTS.md、CLAUDE.md）</strong></td><td>助手每次开工都会先读的约定。</td><td>只留它自己看不出来的事。</td></tr>
<tr><td><strong>退步（Regression）</strong></td><td>改完以后，原本会的变不会了。</td><td>删掉规则后，重做同一件事。</td></tr>
</tbody>
</table>
</div>

![请另一个助手挑错，你来决定。做事的助手改好程序，测试全过。挑错的助手开新对话，只看修改，再举一个会错的例子。你自己试一次，真的错了就补一道考题，再请它修；没有错就不用改。](../resources/diagrams/agent-review-loop.zh-Hans.png)

练习 1 照着图走一遍。

## 📚 必读

1. [Claude Code：哪些事可以不用做了](https://code.claude.com/docs/en/best-practices#what-you-can-stop-doing)　看那张表，对照自己的规则文件有没有同样的句子。
2. [OpenAI：让 AGENTS.md 精简](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra)　看“Keep your AGENTS.md lean”那一段。
3. [Anthropic：Claude Code 团队怎么审查](https://claude.dev/blog/solving-code-review-at-anthropic/)　选读。文章比较长，先看“Layer by layer”，知道每一层各抓什么错。

## 🛠 动手练习

<a id="review"></a>
### 练习 1：测试都过了，还会哪里错？

助手说：“过期的蛋会重买了，四道题都过。”下面这份修改里藏了一个错，看看另一个助手找不找得到。

**① 准备一份练习。** [下载买菜清单](../examples/shopping-list/shopping-list.zh-Hans.zip)，找个空文件夹解压缩，再把 `shopping-list` 改名成 `review-practice`，在里面打开终端。

```bash
git init
git add .
git commit -m "Start"
```

又出现 `Author identity unknown`？这是新文件夹，照<a href="../resources/first-python.zh-Hans.md#first-commit-author">这里</a>再填一次名字。

打开 `shopping.py`，把 `def to_buy` 到 `return result` 整段换成下面这段，保存。假装这是助手交回来的。

```python
def to_buy(recipe, fridge, today):
    """返回还要买的食材和数量。"""
    result = {}
    for food, need in recipe.items():
        if food not in fridge:
            continue
        have = fridge[food]["count"]
        if fridge[food]["expires"] < today:
            have = 0
        if have < need:
            result[food] = need - have
    return result
```

**② 先看它有多像对的。** 找不到 `python`？这一页都改用 `uv run python`。

```bash
python -m unittest
python shopping.py
```

四道题都过，看到 `OK`。清单也显示“要买：蛋 3 颗”。**到这里为止，看不出哪里错。**

**③ 在 `review-practice` 开新对话，请它挑错。** 把助手设成[只读](../tracks/cli/A1-cli-intro.zh-Hans.md#permission-modes)，粘贴这段。

```text
请检查还没存档的修改。
只看，不要改文件。
我要的是：过期的食材
要重买，其他都不变。
先看 git diff，
再找会算错的地方。
写法漂不漂亮不用管。
每个问题都要写：
哪一行、什么情况会错、
现在的答案、正确答案。
没找到，就说没找到。
```

用聊天助手，或它说不能执行指令，就自己跑 `git diff`，把输出的内容贴在后面。

为什么要开新对话？原本的助手刚说服过自己“这样写没问题”。新对话只看到修改，更容易发现漏洞。

**④ 自己试一次，再决定信不信。** 它可能会说“冰箱里没有的食材会被跳过”。把 `RECIPE` 那一行换成下面这行，加上一颗洋葱，保存，再跑一次 `shopping.py`。

```python
RECIPE = {"番茄": 2, "蛋": 3, "洋葱": 1}
```

家里没有洋葱，清单却没叫你买。**这次它说对了。** 如果照它的例子试，结果是对的，就是误报，不用改。

**⑤ 把这个错变成考题。** 下次再犯，测试会先拦下来。另开一个<a href="../tracks/cli/A1-cli-intro.zh-Hans.md#switch-mode">可以改文件</a>的对话，粘贴这段。

```text
冰箱没有的食材会被
跳过，清单就漏买了。
1. 先加第五道考题：
   食谱要洋葱 1 颗，
   冰箱没有洋葱，
   答案是买 1 颗。
2. 跑测试，看到红灯。
3. 只改 shopping.py，
   五道都过就停。
```

自己再跑一次两行指令。看到 `Ran 5 tests`、`OK`，清单也多了洋葱，就存档。

```bash
git add .
git commit -m "Buy food that is not at home"
```

<details markdown="1">
<summary>它没找到错，或是没有 Coding Agent 可以修？</summary>

**没找到**　这就是漏抓。把提示词的“再找会算错的地方”换成“用冰箱是空的、过期、刚好到期三种情况各算一次”，再试一次。换一个模型也可以。

**自己修**　打开 `test_shopping.py`，在 `if __name__` 上面加这一道。`def` 前面留四个空格，跟其他题一样。

```python
    def test_5_not_at_home(self):
        self.assertEqual(to_buy({"洋葱": 1}, {}, TODAY), {"洋葱": 1}, "家里没有就要买")
```

先跑测试，看到红灯。再把 `shopping.py` 里 `if food not in fridge:` 到 `have = 0` 这五行，换成下面三行。

```python
        have = 0
        if food in fridge and fridge[food]["expires"] >= today:
            have = fridge[food]["count"]
```

</details>

**挑错时记住四件事。**

- 你叫它找错，它几乎一定会找到一些。先修会让结果算错的，其他可以不管。
- 它说没问题，不代表没有错。测试照样要跑。
- 来回改了三轮还没好，就停下来，换个做法。
- 要不要采用，由你决定。

<details markdown="1">
<summary>你的助手有现成的审查指令吗？</summary>

**在自己的电脑上**

- **Claude Code** 输入 [`/code-review`](https://code.claude.com/docs/en/code-review-local)。它会请一个没看过对话的帮手来看，加上 `--fix` 才会改文件。
- **Codex** 输入 [`/review`](https://learn.chatgpt.com/docs/code-review)，再选“Review uncommitted changes”。
- 其他助手用练习 1 的提示词，开新对话就能做。

**在 GitHub 的 PR 上**

- [Claude Code Review](https://code.claude.com/docs/en/code-review)　Team 和 Enterprise 套餐可用。要检查什么，可以写在 [REVIEW.md](https://code.claude.com/docs/en/code-review-customize)。
- [Codex](https://learn.chatgpt.com/docs/third-party/github)　在 PR 留言 `@codex review` 就会开始。
- [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review)　在 Reviewers 选 Copilot。
- [Grok Build 的 Bugbot](https://docs.grok.com/build/agents-window/bugbot)

各家的套餐和费用不同，打开之前先看官方文档。要让它自动执行，先看 [B5 的风险清单](../tracks/cli/A3-cli-production.zh-Hans.md#ai-in-ci)。

<small>功能查核 · 2026-12-22 UTC · 读过官方文档，没有逐一实测</small>

</details>

<a id="trim"></a>
### 练习 2：换了新模型，先把规则变短

规则文件每次开工都会整份读一遍。写得太长，真正重要的那几条反而容易被忽略。以前要一直提醒的事，新模型多半会自己做。

**① 先拿这九条练习。** 哪些可以删？哪些要留？

```text
1. 非常重要！！
   一步一步想
2. 不要偷懒，要做完
3. 清单的程序在
   shopping.py
4. 测试放在
   test_shopping.py
5. 到期日当天还能用
6. 日期要补零，
   写成 2026-01-05
7. 改完执行
   python -m unittest
8. 分享前先查隐私、
   更新说明、打包、
   再解压缩试一次
9. 绝对不能删文件
```

<div align="center" markdown="1">

| 这一条是什么 | 怎么处理 | 为什么 |
|:---|:---|:---|
| 加油打气、用力强调 | **删** | 新模型看得懂平常的说法。 |
| 打开项目就看得到 | **删** | 它会自己去读文件。 |
| 只有你知道，或纠正过两次的事 | **留** | 不写，它猜不到。 |
| 好几个步骤，偶尔才用 | **搬到 Skill** | 用到时再拿出来读。 |
| 绝对不能出错 | **改成权限或检查** | 写在规则里只是提醒。 |

</div>

<details markdown="1">
<summary>对答案：九条剩三条</summary>

- **删**　第 1、2、3、4 条。
- **留**　第 5、6、7 条。第 5 条考题里也有，但这是你家的规矩，别人猜不到，留一句比较保险。第 6 条很容易漏掉：日期少了一个零，这个程序就可能比错。
- **搬到 Skill**　第 8 条。[B3 的“分享前检查”](../tracks/cli/A2-cli-workflow.zh-Hans.md#cli-6)就是这样做的。
- **改成权限或检查**　第 9 条。照[上一页的练习 1](harness-and-loop.zh-Hans.md#boundaries) 设置。

</details>

**留下来的规则，加一句原因。** 例如“日期要补零，不然会比错”。遇到没写到的情况，助手[比较知道怎么判断](https://claude.dev/blog/rethinking-claude-code-best-practices/#remove-unnecessary-instructions)。

**路线 C** 第 ②、③ 步改用你程序里的提示，例如 [C2 星光馆小项目](06-memory-rag.zh-Hans.md#stage6-museum)的 `generate()`。一次拿掉一句，重问开馆时间和票价，看答案有没有变差。到了 [C4](07-multi-agent-production.zh-Hans.md) 会做一份考卷，那时比得更准。

**② 换你自己的规则文件。** 先回到 `shopping-list`，再请助手列清单，先别让它改。

```text
请读项目的规则文件，
只列清单，不要改文件。
每一条标一种：
删：看文件就知道，
  或只是加油打气
留：只有我知道的事
搬：偶尔才用的步骤
挡：绝对不能出错的事
每条用一句话说原因。
```

用 Claude Code 的人，可以直接输入 [`/doctor prompt-audit`](https://code.claude.com/docs/en/memory#audit-your-instruction-files)。它会找出替旧模型写的、互相矛盾的、文件已经不存在的规则，你同意了才改。

**③ 一次删一种，做同一件事比比看。** 删之前和删之后，各开一个新对话，请它做同一件小事，例如 B3 的“今晚改成三人份”。

- 它有没有自己跑测试？
- 有没有改了不该改的文件？
- 你纠正了几次？

**一条都没标“删”？** B3 那五条本来就精简。就拿第 1 条试：删掉它，看助手会不会多改别的文件。

每试完一次，先执行 `git restore shopping.py`，把食谱还原，再试下一次。

一样好，就执行 `git commit -am "Trim rules"` 存起来。变差了，就用 `git restore 规则文件` 还原。`规则文件` 换成你的文件名。

Anthropic 的工程师发现，每多加一道步骤，都是在<a href="https://www.anthropic.com/research/harness-design-long-running-apps">补模型当时做不到的事</a>。模型变强了，就一次拿掉一道，再比比看。

![换了模型，这一步还需要吗？挑一个步骤，拿掉或改简单，再重考同一组题目。错又回来就保留，少几步也过关就简化，没变差就移除。权限、沙箱、操作记录、人工批准和还原方法一直留着。](../resources/diagrams/model-harness-fit.zh-Hans.png)

**有些东西不能因为模型变强就拿掉。** 权限、人工批准、还原的方法，都要一直留着。

**什么时候再检查一次？** 换了新模型，或同一条规则写了它还是不听，就回来看一次。

<a id="reports"></a>
## 📊 公开的报告怎么说？

数字大多由各公司自己测，你的项目不一定一样。做法可以先学。

**规则越写越多，有用吗？**

<div align="center" markdown="1">

| 谁公开的 | 他们看到什么 | 你可以先学这招 |
|:---|:---|:---|
| Anthropic<br />[替新模型删规则](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/) | Claude Code 给新模型的内置规则删掉八成以上，写程序的考题没有量到退步。 | 先有考题，才知道删了有没有变差。 |
| OpenAI<br />[规则文件当目录](https://openai.com/index/harness-engineering/) | 写成一大本，重点被盖掉，内容也很快过期。后来只留约 100 行。 | 规则文件写“去哪里看”，细节放别的文件。 |
| LangChain<br />[改版前先考试](https://www.langchain.com/blog/how-we-benchmark-deep-agents) | 以前需要的提示，现在可能多余。他们用三组考题决定要不要拿掉。 | 同一题多跑几次再比，只跑一次看不准。 |
| 论文<br />[规则文件有用吗](https://arxiv.org/abs/2602.11988) | 加了规则文件，完成率大多没有变高，花费平均多两成以上。 | 只写你的项目跟别人不一样的地方。 |

</div>

**检查要做到多细？**

<div align="center" markdown="1">

| 谁公开的 | 他们看到什么 | 你可以先学这招 |
|:---|:---|:---|
| Anthropic<br />[审查记录](https://claude.com/resources/articles/code-review) | 超过 1,000 行的修改，84% 挑得出问题。50 行以下是 31%。 | 一次只改一小块，比较好查。 |
| Anthropic<br />[审三轮就停](https://claude.dev/blog/solving-code-review-at-anthropic/) | 有一次修改，一个晚上来回审了五十多轮。现在三轮还没好，就停下来重想做法。 | 先讲好最多几轮。 |
| Anthropic<br />[每一步都查](https://claude.dev/blog/unhobbling-agent-harnesses/) | 小型客服测试里，每一步都请另一个模型检查，花费多约 89%，答案没有更准。 | 做完再检查一次，不用每一步都查。 |
| OpenAI<br />[写给审查的规则](https://developers.openai.com/blog/custom-code-review-rules-for-codex) | 写了专属规则，指定的问题找到 98%。没写是 58.3%。 | 把最怕的两三件事写给挑错的助手。 |

</div>

<details markdown="1">
<summary>🆕 2026 年 12 月的三份</summary>

<div align="center" markdown="1">

| 谁公开的 | 他们看到什么 | 你可以先学这招 |
|:---|:---|:---|
| OpenAI<br />[人还跟得上吗](https://openai.com/index/human-oversight-of-ai-research/) | “遇到这个选择时，Codex 是怎么做的？”研究员从三个答案中选一个。只算他们把重要性评为 7/7 且选了答案的题目，答对率是 51%。 | 请它列出“你替我决定了哪些事”，再看成果。 |
| OpenAI<br />[一次拿掉一条](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra) | GPT-6.3 的使用指南建议，格式、写法这类笼统的规则，可以试着拿掉。 | 一次只拿掉一条，用同一组题目比。 |
| Anthropic<br />[先说要查几次](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/) | Opus 5.6 会自己多检查几次，有些工作因此变久。 | 小修改就直接说：“改完查一次就停。” |

</div>

<small>资料核查 · 2026-12-26 UTC</small>

</details>

## 🎯 精选 Projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Agent 审查与规则文件的学习资源" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分类</th><th scope="col">Project</th><th scope="col">推荐度</th><th scope="col">适合谁</th><th scope="col">先注意什么</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">审查</th><td><a href="https://github.com/anthropics/claude-quickstarts/tree/main/pr-review-crew">claude-quickstarts：PR review crew</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>做完 C4，想自己写一组审查 Agent</td><td>MIT 授权。要 Linux 和 API 密钥，示范跑一次约 US$1</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">规则文件</th><td><a href="https://github.com/agentsmd/agents.md">agents.md</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想用一份规则，给好几家助手读</td><td>MIT 授权。先看<a href="../tracks/cli/A2-cli-workflow.zh-Hans.md#cli-5">你的助手读哪个文件名</a></td></tr>
</tbody>
</table>
</div>

想写审查 Agent？先读<a href="https://platform.claude.com/cookbook/claude-agent-sdk-pr-review-crew-pr-review-crew">官方教程</a>，跑一次约 US$0.25。

<small>资料核查：2026-12-22 UTC</small>

<a id="shared-review-check"></a>
## ✅ 往下走之前的自我检查

- [ ] 我开新对话请助手挑错，也自己试过它举的例子。
- [ ] 我把找到的错写成第五道考题，五道都过。
- [ ] 我说得出三种不用写进规则文件的话。
- [ ] 我删掉一种规则，用同一件事比过前后的差别。

**路线 B** 到 [B5](../tracks/cli/A3-cli-production.zh-Hans.md)，把改、查、交接成一条流程。

**路线 C** 到 [C4](07-multi-agent-production.zh-Hans.md)，替你写的助手出一份考卷，再放心交给别人用。
