# B、C 共用 — 模型变强了，规则和检查怎么调？

> [繁體中文](./review-and-trim.md) | **简体中文** | [English](./review-and-trim.en.md)

> [← 边界、Harness 与 Loop](harness-and-loop.zh-Hans.md) · **路线 B、C 共用** · 下一站：[B5 做完成](../tracks/cli/A3-cli-production.zh-Hans.md) · [C4 上线](07-multi-agent-production.zh-Hans.md)

<!-- freshness: canonical=stages/review-and-trim.md; verified_on=2026-12-22; scope=agent-review,instruction-files,model-upgrades,licenses,pricing; max_age_days=90 -->

**路线 B**　上一页的 `check.py` 只看通知的前三行。给朋友的那段写错了，它会发现吗？

**先自己试一次。** 打开 `loop` 的 `notice.txt`，看下面那段。还写着周日，它就漏掉一个错了。已经改好，就把那段的“周六”改成“周日”，再检查一次。前三行没动，它还说“全部通过”。

自动检查只查得到你写进去的项目。其他的，请另一个助手看。开新的只读对话，粘贴这段。

```text
请只读这两个文件：
replies.csv
notice.txt
寿星是小安。
假设你是收到通知的人，
哪里会看错或看不懂？
每个问题都写出
是哪一句、为什么。
不要改文件。
没找到，就说没找到。
```

它应该指出前后日期不同。改回来以后，在 [B2 的 check-dinner](../tracks/cli/A2-cli-workflow.zh-Hans.md#shopping-skill) 加一句“通知内文的日期要和前三行一样”，下次就会一起看。

路线 B 做到这里就可以到 [B5](../tracks/cli/A3-cli-production.zh-Hans.md)。下面的买菜清单是选做。只想学怎么删规则，看[练习 2](#trim)。

**路线 C**　上一页的 `check` 也只看你写进 `MUST` 的字。再跑一次 `python my_loop.py`，把“查到”那几行和最后的草稿，贴给 ChatGPT、DeepSeek 或 Kimi 这类聊天助手，前面加上这段。

```text
你是收到消息的朋友。
只看下面的资料，
这条消息哪里写错、
漏掉，或看不懂？
没找到，就说没找到。
```

它说的先自己核对。例如它说“没写要去看什么”，而查到的资料里有“看星星”，就把“星星”加进 `MUST`。资料没写的事，像在哪里集合，就不用加。

规则也一样，要试过才知道哪句不能少。接着[拿掉一句试试](#trim-rules-c)，再到 [C4](07-multi-agent-production.zh-Hans.md)。

<a id="dinner-review"></a>
## 📌 学习目标

- 开一个新对话请助手挑错，再自己试试它说的对不对。
- 把找到的错写成考题。规则删短以后，再考一次。

## 🚪 进入条件

路线 B 接着用上一页的通知。选做的买菜练习才用到 Python 和 Git。没有 Coding Agent，就把练习粘贴给聊天助手。

路线 C 带着 C3 的 `my_loop.py`、C2 的 `my_search.py`，再开一个聊天助手。核心词先看误报、漏报和退步就好。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

买菜练习约一小时，路线 C 约 20 分钟。测试和 Git 不收费。请助手挑错会用到你的套餐额度。

</details>

## 🧩 先认识六个核心词

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>先想什么</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>谁来挑错</th><td><strong>Agent Review（请 Agent 审查）</strong></td><td>一个助手做，另一个助手挑错。</td><td>看通知里有没有写错日期。</td></tr>
<tr><td><strong>Diff（差异）</strong></td><td>只列出哪几行改了。</td><td>把这份交给挑错的助手看。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>它说得准吗</th><td><strong>误报（False Positive）</strong></td><td>它说有错，其实没有。</td><td>自己试一次，没错就不用改。</td></tr>
<tr><td><strong>漏报（False Negative）</strong></td><td>真的有错，它没看到。</td><td>它说没问题，测试还是要跑。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>规则还要吗</th><td><strong>规则文件（AGENTS.md、CLAUDE.md）</strong></td><td>助手每次开工都会先读的约定。</td><td>只留它自己看不出来的事。</td></tr>
<tr><td><strong>退步（Regression）</strong></td><td>改完以后，原本会的变不会了。</td><td>删掉规则后，重做同一件事。</td></tr>
</tbody>
</table>
</div>

![开新对话请助手检查修改。自己能重现错误，就加一道会失败的测试，再请它修正。](../resources/diagrams/agent-review-loop.zh-Hans.png)

## 📚 必读

1. <a href="https://code.claude.com/docs/en/best-practices#what-you-can-stop-doing">Claude Code：哪些事可以不用做了</a>　对照自己的规则文件。
2. <a href="https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra">OpenAI：让 AGENTS.md 精简</a>　哪些规则可以删？
3. <a href="https://claude.dev/blog/solving-code-review-at-anthropic/">Claude Code 团队的审查流程</a>　读“Layer by layer”。

<a id="ledger-options"></a>
## 🛠 动手练习

<a id="review"></a>
### 练习 1：测试都过了，还会哪里错？

**选做｜买菜清单**　先看 [Git 练习](../tracks/cli/shopping-list-lab.zh-Hans.md#save-point)。四题都过了，还会漏买吗？

**① [下载买菜清单](../examples/shopping-list/shopping-list.zh-Hans.zip)**，在空文件夹解压缩，把 `shopping-list` 改名为 `review-practice`，在里面打开终端。

```bash
git init
git add .
git commit -m "Start"
```

看到 `Author identity unknown`？<a href="../resources/first-python.zh-Hans.md#first-commit-author">设置作者名称</a>。

假设助手改了 `shopping.py`。把 `def to_buy` 到 `return result` 换成下面这段，再保存。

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
文件已保存，还没提交。
请帮我检查修改。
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

用聊天助手，或它不能运行命令，就自己跑 `git diff`，把结果贴在后面。

新对话较不受前面的说法影响。没找到错，也建议自己试一次。

**④ 自己试一次，再决定信不信。** 它可能会说“冰箱没有的食材会被跳过”。把 `RECIPE` 那一行换成下面这行，加一颗洋葱，保存，再跑 `shopping.py`。

```python
RECIPE = {"番茄": 2, "蛋": 3, "洋葱": 1}
```

家里没有洋葱，清单却没叫你买。**这次它说对了。** 照它的例子试，结果没错，就是误报，不用改。

**⑤ 把这个错变成考题。** 下次测试会先拦下来。另开一个<a href="../tracks/cli/A1-cli-intro.zh-Hans.md#switch-mode">可以改文件</a>的对话，粘贴这段。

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

再跑两行命令。看到 `Ran 5 tests`、`OK`，清单也有洋葱，就能提交。

```bash
git add .
git commit -m "Buy food that is not at home"
```

<details markdown="1">
<summary>它没找到错，或是没有 Coding Agent 可以修？</summary>

**没找到**　这就是漏报。把提示词的“再找会算错的地方”换成“用冰箱是空的、过期、刚好到期三种情况各算一次”，再试一次。换个模型也可以。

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

会算错的先处理。**要不要照它说的改，由你决定。** 改完一样跑测试，三轮还没好就先停，换个做法。

<details markdown="1">
<summary>你的助手有现成的审查命令吗？</summary>

**在自己的电脑上**

- **Claude Code** 输入 [`/code-review`](https://code.claude.com/docs/en/code-review-local)。它会请一个没看过对话的帮手来看，加上 `--fix` 才会改文件。
- **Codex** 输入 [`/review`](https://learn.chatgpt.com/docs/code-review)，再选“Review uncommitted changes”。
- 其他助手用练习 1 的提示词，开新对话就能做。

**在 GitHub 的 PR 上**

- <a href="https://code.claude.com/docs/en/code-review">Claude Code Review</a>　Team 和 Enterprise 套餐可用。要检查什么，可以写在 <a href="https://code.claude.com/docs/en/code-review-customize">REVIEW.md</a>。
- <a href="https://learn.chatgpt.com/docs/third-party/github">Codex</a>　在 PR 留言 `@codex review` 就会开始。
- <a href="https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review">GitHub Copilot</a>　在 Reviewers 选 Copilot。
- <a href="https://docs.grok.com/build/agents-window/bugbot">Grok Build 的 Bugbot</a>

各家的套餐和费用不同，打开之前先看官方文档。要让它自动运行，先看 [这份风险清单](../tracks/cli/github-lab.zh-Hans.md#ai-in-ci)。

<small>功能核查 · 2026-12-22 UTC · 读过官方文档，没有逐一实测</small>

</details>

<a id="trim"></a>
### 练习 2：换了新模型，先把规则变短

规则越长，重点越容易被忽略。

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
- **搬到 Skill**　第 8 条。[“分享前检查”](../tracks/cli/github-lab.zh-Hans.md#share-check)就是这样做的。
- **改成权限或检查**　第 9 条。照[上一页的练习 1](harness-and-loop.zh-Hans.md#boundaries) 设置。

</details>

留下来的规则，顺手<a href="https://claude.dev/blog/rethinking-claude-code-best-practices/#remove-unnecessary-instructions">写上原因</a>，例如“日期要补零，不然会比错”。助手遇到没写到的情况，才知道怎么判断。

<a id="trim-rules-c"></a>
<details markdown="1">
<summary>走路线 C？拿掉 <code>RULES</code> 的一句试试看</summary>

规则在 [C2](06-memory-rag.zh-Hans.md#stage6-museum) 的 `my_search.py` 里。先回到 `C2` 文件夹，在最下面多加一题，前面空 4 格：`answer("在星光馆弄丢东西，去哪里找？")`。

1. 跑 `python my_search.py`，记下三题的答案。
2. 拿掉“只看下面的公告。”，再跑一次，哪几题变了？
3. 放回去，换成拿掉最后一句“公告没提到，……不要猜。”，再跑一次。
4. 全部放回去。C4 会用到这份规则。

实际试过，第 2 步后，开门时间那题变成“公告没写”。第 3 步后，弄丢东西那题说可以寄存行李，答非所问。少问那一题，就看不出来。[C4](07-multi-agent-production.zh-Hans.md) 会用六题一起看。

</details>

**② 回到练习 1 的 `review-practice`。** 没有规则文件就贴上前面九条，请助手直接看这些规则。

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

Claude Code 的 [`/doctor prompt-audit`](https://code.claude.com/docs/en/memory#audit-your-instruction-files) 能找出过时或矛盾的规则，你同意后才改。

**③ 一次试一条。** 用九条规则请助手把食谱改成 4 颗蛋。拿掉第 2 条“不要偷懒”，另开对话用剩下八条重试。用自己的规则文件的话，可以先拿掉重复的那一句。

- 它有没有自己跑测试？
- 有没有改到其他文件？
- 你纠正了几次？

每次试完确认只改了练习食谱，用 `git restore shopping.py` 还原。规则文件提交过的话，变差了就用 `git restore` 加上你的规则文件名还原。结果一样，而且只动到规则文件，再用 `git commit -am "Trim rules"` 存起来。

<a href="https://www.anthropic.com/research/harness-design-long-running-apps">Anthropic 的做法</a>是模型变强后，一次拿掉一步重测。

![重考同一组题。错误重现就保留步骤，否则可简化。保留权限、沙箱、操作记录、人工批准和还原方法。](../resources/diagrams/model-harness-fit.zh-Hans.png)

权限、人工批准和还原的方法，建议都留着。换了模型，或发现规则不管用了，再回来看一次。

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
| Anthropic<br />[Claude Code 的审查流程](https://claude.dev/blog/solving-code-review-at-anthropic/) | 有一次，两个助手一晚来回审了五十多轮。后来团队规定，三轮后就请作者重新考虑做法。 | 可以先约好最多审几轮，超过就请人判断。 |
| Anthropic<br />[每一步都查](https://claude.dev/blog/unhobbling-agent-harnesses/) | 小型客服测试里，每一步都请另一个模型检查，花费多约 89%，答案没有更准。 | 做完再检查一次，不用每一步都查。 |
| OpenAI<br />[写给审查的规则](https://developers.openai.com/blog/custom-code-review-rules-for-codex) | 写了专属规则，指定的问题找到 98%。没写是 58.3%。 | 把最怕的两三件事写给挑错的助手。 |

</div>

<details markdown="1">
<summary>🆕 2026 年 12 月的三份</summary>

<div align="center" markdown="1">

| 谁公开的 | 他们看到什么 | 你可以先学这招 |
|:---|:---|:---|
| OpenAI<br />[人还跟得上吗](https://openai.com/index/human-oversight-of-ai-research/) | “遇到这个选择时，Codex 是怎么做的？”研究员从三个答案中选一个。只看他们觉得最重要、也有作答的那些题，大约答对一半（51%）。 | 请它列出“你替我决定了哪些事”，再看成果。 |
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
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>审查</th><td><a href="https://github.com/anthropics/claude-quickstarts/tree/main/pr-review-crew">claude-quickstarts：PR review crew</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>做完 C4，想自己写一组审查 Agent</td><td>MIT 授权。要 Linux 和 API 密钥，示范跑一次约 US$1</td></tr>
<tr><td><a href="https://github.com/google/elephant-goldfish-model">Elephant–Goldfish</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想看两个助手互相挑错</td><td>Apache-2.0。一个写，另一个只看成品</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>规则文件</th><td><a href="https://github.com/agentsmd/agents.md">agents.md</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想用一份规则，给好几家助手读</td><td>MIT 授权。先看<a href="../tracks/cli/A2-cli-workflow.zh-Hans.md#cli-5">你的助手读哪个文件名</a></td></tr>
</tbody>
</table>
</div>

想写审查 Agent？先读<a href="https://platform.claude.com/cookbook/claude-agent-sdk-pr-review-crew-pr-review-crew">官方教程</a>，跑一次约 US$0.25。

<small>资料核查：2026-12-22 UTC</small>

<a id="shared-review-check"></a>
## ✅ 往下走之前的自我检查

- [ ] 我在新对话里请助手挑错，也自己核对过结果。
- [ ] 选做程序练习时，我加了第五题，并试过精简规则后的结果。
- [ ] 路线 C：我拿掉 `RULES` 的一句，说得出哪个答案变了。

**路线 B** 到 [B5](../tracks/cli/A3-cli-production.zh-Hans.md)，用六题考题看看网页还准不准。

**路线 C** 到 [C4](07-multi-agent-production.zh-Hans.md)，先出六题考考它，再看它断电重跑，会不会多发一条。
