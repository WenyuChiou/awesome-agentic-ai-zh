# B、C 共用 — 模型變強了，規則和檢查怎麼調？

> **繁體中文** | [简体中文](./review-and-trim.zh-Hans.md) | [English](./review-and-trim.en.md)

> [← 邊界、Harness 與 Loop](harness-and-loop.md) · **路線 B、C 共用** · 下一站：[B5 從需求跑到合併](../tracks/cli/A3-cli-production.md) · [C4 上線](07-multi-agent-production.md)

<!-- freshness: canonical=stages/review-and-trim.md; verified_on=2026-12-22; scope=agent-review,instruction-files,model-upgrades,licenses,pricing; max_age_days=90 -->

換了新模型，助手一次能改好幾個檔案，你看不完了。規則檔裡還留著半年前寫的「一步一步想，不要偷懶」。

這一頁做兩件事：**請另一個助手挑錯，再把過時的規則刪掉。** 助手越會做事，做法就可以少講一點，結果要多檢查一次。

## 📌 學習目標

- 請一個沒看過對話的助手挑錯，再自己試一次，確認是不是真的錯。
- 把找到的錯寫成考題，下次自動擋下來。
- 替規則檔瘦身，再用同一件事比比看有沒有變差。

## 🚪 進入條件

- 做完[上一頁](harness-and-loop.md)，看得懂紅燈和綠燈，會用 Git 存檔和還原。
- 沒有 Coding Agent？把內容貼到任何聊天助手，請它挑錯。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

大約一小時。測試和 Git 不收費。請助手看修改的部分，照你的方案計算額度。

</details>

## 🧩 先認識六個核心詞

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">先想什麼</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">誰來挑錯</th><td><strong>Agent Review（請 Agent 審查）</strong></td><td>一個助手做，另一個助手挑錯。</td><td>看看買菜清單哪裡會算錯。</td></tr>
<tr><td><strong>Diff（差異）</strong></td><td>只列出哪幾行改了。</td><td>把這份交給挑錯的助手看。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">它說得準嗎</th><td><strong>誤報（False Positive）</strong></td><td>它說有錯，其實沒有。</td><td>自己試一次，沒錯就不用改。</td></tr>
<tr><td><strong>漏抓（False Negative）</strong></td><td>真的有錯，它沒看到。</td><td>它說沒問題，測試還是要跑。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">規則還要嗎</th><td><strong>規則檔（AGENTS.md、CLAUDE.md）</strong></td><td>助手每次開工都會先讀的約定。</td><td>只留它自己看不出來的事。</td></tr>
<tr><td><strong>退步（Regression）</strong></td><td>改完以後，原本會的變不會了。</td><td>刪掉規則後，重做同一件事。</td></tr>
</tbody>
</table>
</div>

![請另一個助手挑錯，你來決定。做事的助手改好程式，測試全過。挑錯的助手開新對話，只看修改，再舉一個會錯的例子。你自己試一次，真的錯了就補一題考題，再請它修；沒有錯就不用改。](../resources/diagrams/agent-review-loop.png)

練習 1 照著圖走一遍。

## 📚 必修閱讀

1. [Claude Code：哪些事可以不用做了](https://code.claude.com/docs/en/best-practices#what-you-can-stop-doing)　看那張表，對照自己的規則檔有沒有同樣的句子。
2. [OpenAI：讓 AGENTS.md 精簡](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra)　看「Keep your AGENTS.md lean」那一段。
3. [Anthropic：Claude Code 團隊怎麼審查](https://claude.dev/blog/solving-code-review-at-anthropic/)　選讀。文章比較長，先看「Layer by layer」，知道每一層各抓什麼錯。

## 🛠 動手練習

<a id="review"></a>
### 練習 1：測試都過了，還會哪裡錯？

助手說：「過期的蛋會重買了，四題都過。」下面這份修改裡藏了一個錯，看看另一個助手找不找得到。

**① 準備一份練習。** [下載買菜清單](../examples/shopping-list/shopping-list.zip)，找個空資料夾解壓縮，再把 `shopping-list` 改名成 `review-practice`，在裡面開終端機。

```bash
git init
git add .
git commit -m "Start"
```

又出現 `Author identity unknown`？這是新資料夾，照<a href="../resources/first-python.md#first-commit-author">這裡</a>再填一次名字。

打開 `shopping.py`，把 `def to_buy` 到 `return result` 整段換成下面這段，按儲存。假裝這是助手交回來的。

```python
def to_buy(recipe, fridge, today):
    """回傳還要買的食材和數量。"""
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

**② 先看它有多像對的。** 找不到 `python`？這一頁都改用 `uv run python`。

```bash
python -m unittest
python shopping.py
```

四題都過，看到 `OK`。清單也印出「要買：蛋 3 顆」。**到這裡為止，看不出哪裡錯。**

**③ 在 `review-practice` 開新對話，請它挑錯。** 把助手設成[唯讀](../tracks/cli/A1-cli-intro.md#permission-modes)，貼上這段。

```text
請檢查還沒存檔的修改。
只看，不要改檔。
我要的是：過期的食材
要重買，其他都不變。
先看 git diff，
再找會算錯的地方。
寫法漂不漂亮不用管。
每個問題都要寫：
哪一行、什麼情況會錯、
現在的答案、正確答案。
沒找到，就說沒找到。
```

用聊天助手，或它說不能執行指令，就自己跑 `git diff`，把印出來的內容貼在後面。

為什麼要開新對話？原本的助手剛說服過自己「這樣寫沒問題」。新對話只看到修改，比較容易發現漏洞。

**④ 自己試一次，再決定信不信。** 它可能會說「冰箱裡沒有的食材會被跳過」。把 `RECIPE` 那一行換成下面這行，加上一顆洋蔥，按儲存，再跑一次 `shopping.py`。

```python
RECIPE = {"番茄": 2, "蛋": 3, "洋蔥": 1}
```

家裡沒有洋蔥，清單卻沒叫你買。**這次它說對了。** 如果照它的例子試，結果是對的，就是誤報，不用改。

**⑤ 把這個錯變成考題。** 下次再犯，測試會先擋下來。另開一個<a href="../tracks/cli/A1-cli-intro.md#switch-mode">可以改檔</a>的對話，貼上這段。

```text
冰箱沒有的食材會被
跳過，清單就漏買了。
1. 先加第五題考題：
   食譜要洋蔥 1 顆，
   冰箱沒有洋蔥，
   答案是買 1 顆。
2. 跑測試，看到紅燈。
3. 只改 shopping.py，
   五題都過就停。
```

自己再跑一次兩行指令。看到 `Ran 5 tests`、`OK`，清單也多了洋蔥，就存檔。

```bash
git add .
git commit -m "Buy food that is not at home"
```

<details markdown="1">
<summary>它沒找到錯，或是沒有 Coding Agent 可以修？</summary>

**沒找到**　這就是漏抓。把提示詞的「再找會算錯的地方」換成「用冰箱是空的、過期、剛好到期三種情況各算一次」，再試一次。換一個模型也可以。

**自己修**　打開 `test_shopping.py`，在 `if __name__` 上面加這一題。`def` 前面留四個空格，跟其他題一樣。

```python
    def test_5_not_at_home(self):
        self.assertEqual(to_buy({"洋蔥": 1}, {}, TODAY), {"洋蔥": 1}, "家裡沒有就要買")
```

先跑測試，看到紅燈。再把 `shopping.py` 裡 `if food not in fridge:` 到 `have = 0` 這五行，換成下面三行。

```python
        have = 0
        if food in fridge and fridge[food]["expires"] >= today:
            have = fridge[food]["count"]
```

</details>

**挑錯時記住四件事。**

- 你叫它找錯，它幾乎一定會找到一些。先修會讓結果算錯的，其他可以不理。
- 它說沒問題，不代表沒有錯。測試照樣要跑。
- 來回改了三輪還沒好，就停下來，換個做法。
- 要不要採用，由你決定。

<details markdown="1">
<summary>你的助手有現成的審查指令嗎？</summary>

**在自己的電腦上**

- **Claude Code** 輸入 [`/code-review`](https://code.claude.com/docs/en/code-review-local)。它會請一個沒看過對話的幫手來看，加上 `--fix` 才會改檔。
- **Codex** 輸入 [`/review`](https://learn.chatgpt.com/docs/code-review)，再選「Review uncommitted changes」。
- 其他助手用練習 1 的提示詞，開新對話就能做。

**在 GitHub 的 PR 上**

- [Claude Code Review](https://code.claude.com/docs/en/code-review)　Team 和 Enterprise 方案可用。要檢查什麼，可以寫在 [REVIEW.md](https://code.claude.com/docs/en/code-review-customize)。
- [Codex](https://learn.chatgpt.com/docs/third-party/github)　在 PR 留言 `@codex review` 就會開始。
- [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review)　在 Reviewers 選 Copilot。
- [Grok Build 的 Bugbot](https://docs.grok.com/build/agents-window/bugbot)

各家的方案和費用不同，打開之前先看官方文件。要讓它自動執行，先看 [B5 的風險清單](../tracks/cli/A3-cli-production.md#ai-in-ci)。

<small>功能查核 · 2026-12-22 UTC · 讀過官方文件，沒有逐一實測</small>

</details>

<a id="trim"></a>
### 練習 2：換了新模型，先把規則變短

規則檔每次開工都會整份讀一遍。寫得太長，真正重要的那幾條反而容易被忽略。以前要一直提醒的事，新模型多半會自己做。

**① 先拿這九條練習。** 哪些可以刪？哪些要留？

```text
1. 非常重要！！
   一步一步想
2. 不要偷懶，要做完
3. 清單的程式在
   shopping.py
4. 測試放在
   test_shopping.py
5. 到期日當天還能用
6. 日期要補零，
   寫成 2026-01-05
7. 改完執行
   python -m unittest
8. 分享前先查個資、
   更新說明、打包、
   再解壓縮試一次
9. 絕對不能刪檔案
```

<div align="center" markdown="1">

| 這一條是什麼 | 怎麼處理 | 為什麼 |
|:---|:---|:---|
| 加油打氣、用力強調 | **刪** | 新模型看得懂平常的說法。 |
| 打開專案就看得到 | **刪** | 它會自己去讀檔案。 |
| 只有你知道，或糾正過兩次的事 | **留** | 不寫，它猜不到。 |
| 好幾個步驟，偶爾才用 | **搬到 Skill** | 用到時再拿出來讀。 |
| 絕對不能出錯 | **改成權限或檢查** | 寫在規則裡只是提醒。 |

</div>

<details markdown="1">
<summary>對答案：九條剩三條</summary>

- **刪**　第 1、2、3、4 條。
- **留**　第 5、6、7 條。第 5 條考題裡也有，但這是你家的規矩，別人猜不到，留一句比較保險。第 6 條很容易漏掉：日期少了一個零，這支程式就可能比錯。
- **搬到 Skill**　第 8 條。[B3 的「分享前檢查」](../tracks/cli/A2-cli-workflow.md#cli-6)就是這樣做的。
- **改成權限或檢查**　第 9 條。照[上一頁的練習 1](harness-and-loop.md#boundaries) 設定。

</details>

**留下來的規則，加一句原因。** 例如「日期要補零，不然會比錯」。遇到沒寫到的情況，助手[比較知道怎麼判斷](https://claude.dev/blog/rethinking-claude-code-best-practices/#remove-unnecessary-instructions)。

**路線 C** 第 ②、③ 步改用你程式裡的提示，例如 [C2 星光館小專案](06-memory-rag.md#stage6-museum)的 `generate()`。一次拿掉一句，重問開館時間和票價，看答案有沒有變差。到了 [C4](07-multi-agent-production.md) 會做一份考卷，那時比得更準。

**② 換你自己的規則檔。** 先回到 `shopping-list`，再請助手列清單，先別讓它改。

```text
請讀這個專案的規則檔，
只列清單，不要改檔。
每一條標一種：
刪：看檔案就知道，
  或只是加油打氣
留：只有我知道的事
搬：偶爾才用的步驟
擋：絕對不能出錯的事
每條用一句話說原因。
```

用 Claude Code 的人，可以直接輸入 [`/doctor prompt-audit`](https://code.claude.com/docs/en/memory#audit-your-instruction-files)。它會找出替舊模型寫的、互相矛盾的、檔案已經不存在的規則，你同意了才改。

**③ 一次刪一種，做同一件事比比看。** 刪之前和刪之後，各開一個新對話，請它做同一件小事，例如 B3 的「今晚改成三人份」。

- 它有沒有自己跑測試？
- 有沒有改到不該改的檔案？
- 你糾正了幾次？

**一條都沒標「刪」？** B3 那五條本來就精簡。就拿第 1 條試：刪掉它，看助手會不會多改別的檔案。

每試完一次，先執行 `git restore shopping.py`，把食譜還原，再試下一次。

一樣好，就執行 `git commit -am "Trim rules"` 存起來。變差了，就用 `git restore 規則檔` 還原。`規則檔` 換成你的檔名。

Anthropic 的工程師發現，每多加一道步驟，都是在<a href="https://www.anthropic.com/research/harness-design-long-running-apps">補模型當時做不到的事</a>。模型變強了，就一次拿掉一道，再比比看。

![換了模型，這一步還需要嗎？挑一個步驟，拿掉或改簡單，再重考同一組題目。錯又回來就保留，少幾步也過關就簡化，沒變差就移除。權限、沙箱、操作紀錄、人工核准和還原方法一直留著。](../resources/diagrams/model-harness-fit.png)

**有些東西不能因為模型變強就拿掉。** 權限、人工核准、還原的方法，都要一直留著。

**什麼時候再檢查一次？** 換了新模型，或同一條規則寫了它還是不聽，就回來看一次。

<a id="reports"></a>
## 📊 公開的報告怎麼說？

數字大多由各公司自己測，你的專案不一定一樣。做法可以先學。

**規則越寫越多，有用嗎？**

<div align="center" markdown="1">

| 誰公開的 | 他們看到什麼 | 你可以先學這招 |
|:---|:---|:---|
| Anthropic<br />[替新模型刪規則](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/) | Claude Code 給新模型的內建規則刪掉八成以上，寫程式的考題沒有量到退步。 | 先有考題，才知道刪了有沒有變差。 |
| OpenAI<br />[規則檔當目錄](https://openai.com/index/harness-engineering/) | 寫成一大本，重點被蓋掉，內容也很快過期。後來只留約 100 行。 | 規則檔寫「去哪裡看」，細節放別的檔案。 |
| LangChain<br />[改版前先考試](https://www.langchain.com/blog/how-we-benchmark-deep-agents) | 以前需要的提示，現在可能多餘。他們用三組考題決定要不要拿掉。 | 同一題多跑幾次再比，只跑一次看不準。 |
| 論文<br />[規則檔有用嗎](https://arxiv.org/abs/2602.11988) | 加了規則檔，完成率大多沒有變高，花費平均多兩成以上。 | 只寫你的專案跟別人不一樣的地方。 |

</div>

**檢查要做到多細？**

<div align="center" markdown="1">

| 誰公開的 | 他們看到什麼 | 你可以先學這招 |
|:---|:---|:---|
| Anthropic<br />[審查紀錄](https://claude.com/resources/articles/code-review) | 超過 1,000 行的修改，84% 挑得出問題。50 行以下是 31%。 | 一次只改一小塊，比較好查。 |
| Anthropic<br />[審三輪就停](https://claude.dev/blog/solving-code-review-at-anthropic/) | 有一次修改，一個晚上來回審了五十多輪。現在三輪還沒好，就停下來重想做法。 | 先講好最多幾輪。 |
| Anthropic<br />[每一步都查](https://claude.dev/blog/unhobbling-agent-harnesses/) | 小型客服測試裡，每一步都請另一個模型檢查，花費多約 89%，答案沒有更準。 | 做完再檢查一次，不用每一步都查。 |
| OpenAI<br />[寫給審查的規則](https://developers.openai.com/blog/custom-code-review-rules-for-codex) | 寫了專屬規則，指定的問題找到 98%。沒寫是 58.3%。 | 把最怕的兩三件事寫給挑錯的助手。 |

</div>

<details markdown="1">
<summary>🆕 2026 年 12 月的三份</summary>

<div align="center" markdown="1">

| 誰公開的 | 他們看到什麼 | 你可以先學這招 |
|:---|:---|:---|
| OpenAI<br />[人還跟得上嗎](https://openai.com/index/human-oversight-of-ai-research/) | 「遇到這個選擇時，Codex 是怎麼做的？」研究員從三個答案中選一個。只算他們把重要性評為 7/7 且選了答案的題目，答對率是 51%。 | 請它列出「你替我決定了哪些事」，再看成果。 |
| OpenAI<br />[一次拿掉一條](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra) | GPT-6.3 的使用指南建議，格式、寫法這類籠統的規則，可以試著拿掉。 | 一次只拿掉一條，用同一組題目比。 |
| Anthropic<br />[先說要查幾次](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/) | Opus 5.6 會自己多檢查幾次，有些工作因此變久。 | 小修改就直接說：「改完查一次就停。」 |

</div>

<small>資料查核 · 2026-12-26 UTC</small>

</details>

## 🎯 精選 Projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Agent 審查與規則檔的學習資源" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分類</th><th scope="col">Project</th><th scope="col">推薦度</th><th scope="col">適合誰</th><th scope="col">先注意什麼</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">審查</th><td><a href="https://github.com/anthropics/claude-quickstarts/tree/main/pr-review-crew">claude-quickstarts：PR review crew</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>做完 C4，想自己寫一組審查 Agent</td><td>MIT 授權。要 Linux 和 API 金鑰，示範跑一次約 US$1</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">規則檔</th><td><a href="https://github.com/agentsmd/agents.md">agents.md</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想用一份規則，給好幾家助手讀</td><td>MIT 授權。先看<a href="../tracks/cli/A2-cli-workflow.md#cli-5">你的助手讀哪個檔名</a></td></tr>
</tbody>
</table>
</div>

想寫審查 Agent？先讀<a href="https://platform.claude.com/cookbook/claude-agent-sdk-pr-review-crew-pr-review-crew">官方教學</a>，跑一次約 US$0.25。

<small>資料查核：2026-12-22 UTC</small>

<a id="shared-review-check"></a>
## ✅ 往下走之前的自我檢查

- [ ] 我開新對話請助手挑錯，也自己試過它舉的例子。
- [ ] 我把找到的錯寫成第五題考題，五題都過。
- [ ] 我說得出三種不用寫進規則檔的話。
- [ ] 我刪掉一種規則，用同一件事比過前後的差別。

**路線 B** 到 [B5](../tracks/cli/A3-cli-production.md)，和家人一起看修改，再決定要不要合併。

**路線 C** 到 [C4](07-multi-agent-production.md)，測試助手出錯或中斷後能否安全繼續。
