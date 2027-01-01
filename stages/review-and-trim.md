# B、C 共用 — 模型變強了，規則和檢查怎麼調？

> **繁體中文** | [简体中文](./review-and-trim.zh-Hans.md) | [English](./review-and-trim.en.md)

> [← 邊界、Harness 與 Loop](harness-and-loop.md) · **路線 B、C 共用** · 下一站：[B5 做完成](../tracks/cli/A3-cli-production.md) · [C4 上線](07-multi-agent-production.md)

<!-- freshness: canonical=stages/review-and-trim.md; verified_on=2026-12-22; scope=agent-review,instruction-files,model-upgrades,licenses,pricing; max_age_days=90 -->

**路線 B**　上一頁的 `check.py` 只看通知的前三行。寫給朋友的那段寫錯了，它會發現嗎？

**先自己試一次。** 打開 `loop` 的 `notice.txt`，看下面那段。還寫著週日，它就漏掉一個錯了。已經改好，就把那段的「週六」改成「週日」，再檢查一次。前三行沒動，它還說「全部通過」。

自動檢查只查得到你寫進去的項目。其他的，可以請另一個助手看。開一個新的唯讀對話，貼上這段。

```text
請只讀這兩個檔：
replies.csv
notice.txt
壽星是小安。
假設你是收到通知的人，
哪裡會看錯或看不懂？
每個問題都寫出
是哪一句、為什麼。
不要改檔。
沒找到，就說沒找到。
```

它應該指出前後的日期不一樣。改回來以後，在 [B2 的 check-dinner](../tracks/cli/A2-cli-workflow.md#shopping-skill) 加一句「通知內文的日期要和前三行一樣」，下次就會一起看。

路線 B 做到這裡就可以到 [B5](../tracks/cli/A3-cli-production.md)。下面的買菜清單是選做。只想學怎麼刪規則，看[練習 2](#trim)。

**路線 C**　上一頁的 `check` 也只看你寫進 `MUST` 的字。再跑一次 `python my_loop.py`，把「查到」那幾行和最後的草稿，貼給 ChatGPT、Claude 或 Gemini 這類聊天助手，前面加上這段。

```text
你是收到訊息的朋友。
只看下面的資料，
這則訊息哪裡寫錯、
漏掉，或看不懂？
沒找到，就說沒找到。
```

它說的先自己核對。例如它說「沒寫要去看什麼」，而查到的資料裡有「看星星」，就把「星星」加進 `MUST`。資料沒寫的事，像在哪裡集合，就不用加。

規則也一樣，要試過才知道哪句不能少。接著[拿掉一句試試](#trim-rules-c)，再到 [C4](07-multi-agent-production.md)。

<a id="dinner-review"></a>
## 📌 學習目標

- 開一個新對話請助手挑錯，再自己試試它說的對不對。
- 把找到的錯寫成考題。規則刪短以後，再考一次。

## 🚪 進入條件

路線 B 接著用上一頁的通知。選做的買菜練習才用到 Python 和 Git。沒有 Coding Agent，就把練習貼給聊天助手挑錯。

路線 C 帶著 C3 的 `my_loop.py`、C2 的 `my_search.py`，再開一個聊天助手。核心詞先看誤報、漏抓和退步就好。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

買菜練習約一小時，路線 C 約 20 分鐘。測試和 Git 不收費。請助手挑錯會用到你的方案額度。

</details>

## 🧩 先認識六個核心詞

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>先想什麼</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>誰來挑錯</th><td><strong>Agent Review（請 Agent 審查）</strong></td><td>一個助手做，另一個助手挑錯。</td><td>看通知裡有沒有寫錯日期。</td></tr>
<tr><td><strong>Diff（差異）</strong></td><td>只列出哪幾行改了。</td><td>把這份交給挑錯的助手看。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>它說得準嗎</th><td><strong>誤報（False Positive）</strong></td><td>它說有錯，其實沒有。</td><td>自己試一次，沒錯就不用改。</td></tr>
<tr><td><strong>漏抓（False Negative）</strong></td><td>真的有錯，它沒看到。</td><td>它說沒問題，測試還是要跑。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>規則還要嗎</th><td><strong>規則檔（AGENTS.md、CLAUDE.md）</strong></td><td>助手每次開工都會先讀的約定。</td><td>只留它自己看不出來的事。</td></tr>
<tr><td><strong>退步（Regression）</strong></td><td>改完以後，原本會的變不會了。</td><td>刪掉規則後，重做同一件事。</td></tr>
</tbody>
</table>
</div>

![開新對話請助手檢查修改。自己能重現錯誤，就加一道會失敗的測試，再請它修正。](../resources/diagrams/agent-review-loop.png)

## 📚 必修閱讀

1. <a href="https://code.claude.com/docs/en/best-practices#what-you-can-stop-doing">Claude Code：哪些事可以不用做了</a>　對照自己的規則檔。
2. <a href="https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra">OpenAI：讓 AGENTS.md 精簡</a>　哪些規則可以刪？
3. <a href="https://claude.dev/blog/solving-code-review-at-anthropic/">Claude Code 團隊的審查流程</a>　讀「Layer by layer」。

<a id="ledger-options"></a>
## 🛠 動手練習

<a id="review"></a>
### 練習 1：測試都過了，還會哪裡錯？

**選做｜買菜清單**　先看 [Git 練習](../tracks/cli/shopping-list-lab.md#save-point)。四題都過了，還會漏買嗎？

**① [下載買菜清單](../examples/shopping-list/shopping-list.zip)**，在空資料夾解壓縮，把 `shopping-list` 改名為 `review-practice`，在裡面開終端機。

```bash
git init
git add .
git commit -m "Start"
```

看到 `Author identity unknown`？<a href="../resources/first-python.md#first-commit-author">設定作者名稱</a>。

假設助手改了 `shopping.py`。把 `def to_buy` 到 `return result` 換成下面這段，再儲存。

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
檔案已儲存，還沒提交。
請幫我檢查修改。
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

用聊天助手，或它說不能執行指令，就自己跑 `git diff`，把結果貼在後面。

新對話比較不受前面的說法影響。沒找到錯，也建議自己試一次。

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

再跑兩行指令。看到 `Ran 5 tests`、`OK`，清單也列出洋蔥，就能提交。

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

會算錯的先處理。**要不要照它說的改，由你決定。** 改完一樣跑測試，三輪還沒好就先停，換個做法。

<details markdown="1">
<summary>你的助手有現成的審查指令嗎？</summary>

**在自己的電腦上**

- **Claude Code** 輸入 [`/code-review`](https://code.claude.com/docs/en/code-review-local)。它會請一個沒看過對話的幫手來看，加上 `--fix` 才會改檔。
- **Codex** 輸入 [`/review`](https://learn.chatgpt.com/docs/code-review)，再選「Review uncommitted changes」。
- 其他助手用練習 1 的提示詞，開新對話就能做。

**在 GitHub 的 PR 上**

- <a href="https://code.claude.com/docs/en/code-review">Claude Code Review</a>　Team 和 Enterprise 方案可用。要檢查什麼，可以寫在 <a href="https://code.claude.com/docs/en/code-review-customize">REVIEW.md</a>。
- <a href="https://learn.chatgpt.com/docs/third-party/github">Codex</a>　在 PR 留言 `@codex review` 就會開始。
- <a href="https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review">GitHub Copilot</a>　在 Reviewers 選 Copilot。
- <a href="https://docs.grok.com/build/agents-window/bugbot">Grok Build 的 Bugbot</a>

各家的方案和費用不同，打開之前先看官方文件。要讓它自動執行，先看 [這份風險清單](../tracks/cli/github-lab.md#ai-in-ci)。

<small>功能查核 · 2026-12-22 UTC · 讀過官方文件，沒有逐一實測</small>

</details>

<a id="trim"></a>
### 練習 2：換了新模型，先把規則變短

規則越長，重點越容易被忽略。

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
- **搬到 Skill**　第 8 條。[「分享前檢查」](../tracks/cli/github-lab.md#share-check)就是這樣做的。
- **改成權限或檢查**　第 9 條。照[上一頁的練習 1](harness-and-loop.md#boundaries) 設定。

</details>

留下來的規則，順手<a href="https://claude.dev/blog/rethinking-claude-code-best-practices/#remove-unnecessary-instructions">寫上原因</a>，例如「日期要補零，不然會比錯」。助手遇到沒寫到的情況，才知道怎麼判斷。

<a id="trim-rules-c"></a>
<details markdown="1">
<summary>走路線 C？拿掉 <code>RULES</code> 的一句試試看</summary>

規則在 [C2](06-memory-rag.md#stage6-museum) 的 `my_search.py` 裡。先回到 `C2` 資料夾，再做這三步。

1. 拿掉「只看下面的公告。」這一句，跑 `python my_search.py`，看兩題的答案有沒有變。
2. 放回去，換成拿掉最後一句「公告沒提到，……不要猜。」，再跑一次。
3. 全部放回去。C4 會用到這份規則。

實際試過，第一句拿掉沒差。拿掉最後一句，「幾點開門」那題就把關門時間說錯了。只看兩題不太夠，[C4](07-multi-agent-production.md) 會用六題一起看。

</details>

**② 回到練習 1 的 `review-practice`。** 沒有規則檔就貼上前面九條，請助手直接看這些規則。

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

Claude Code 的 [`/doctor prompt-audit`](https://code.claude.com/docs/en/memory#audit-your-instruction-files) 能找出過時或矛盾的規則，你同意後才改。

**③ 一次試一條。** 用九條規則請助手把食譜改成 4 顆蛋。拿掉第 2 條「不要偷懶」，另開對話用剩下八條重試。用自己的規則檔的話，可以先拿掉重複的那一句。

- 它有沒有自己跑測試？
- 有沒有改到其他檔案？
- 你糾正了幾次？

每次試完確認只改了練習食譜，用 `git restore shopping.py` 還原。規則檔提交過的話，變差了就用 `git restore` 加上你的規則檔名還原。結果一樣，而且只動到規則檔，再用 `git commit -am "Trim rules"` 存起來。

<a href="https://www.anthropic.com/research/harness-design-long-running-apps">Anthropic 的做法</a>是模型變強後，一次拿掉一步重測。

![重考同一組題。錯誤重現就保留步驟，否則可簡化。保留權限、沙箱、操作紀錄、人工核准和還原方法。](../resources/diagrams/model-harness-fit.png)

權限、人工核准和還原的方法，建議都留著。換了模型，或發現規則不管用了，再回來看一次。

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
| Anthropic<br />[Claude Code 的審查流程](https://claude.dev/blog/solving-code-review-at-anthropic/) | 有一次，兩個助手一晚來回審了五十多輪。後來團隊規定，三輪後就請作者重新考慮做法。 | 可以先約好最多審幾輪，超過就請人判斷。 |
| Anthropic<br />[每一步都查](https://claude.dev/blog/unhobbling-agent-harnesses/) | 小型客服測試裡，每一步都請另一個模型檢查，花費多約 89%，答案沒有更準。 | 做完再檢查一次，不用每一步都查。 |
| OpenAI<br />[寫給審查的規則](https://developers.openai.com/blog/custom-code-review-rules-for-codex) | 寫了專屬規則，指定的問題找到 98%。沒寫是 58.3%。 | 把最怕的兩三件事寫給挑錯的助手。 |

</div>

<details markdown="1">
<summary>🆕 2026 年 12 月的三份</summary>

<div align="center" markdown="1">

| 誰公開的 | 他們看到什麼 | 你可以先學這招 |
|:---|:---|:---|
| OpenAI<br />[人還跟得上嗎](https://openai.com/index/human-oversight-of-ai-research/) | 「遇到這個選擇時，Codex 是怎麼做的？」研究員從三個答案中選一個。只看他們覺得最重要、也有作答的那些題，大約答對一半（51%）。 | 請它列出「你替我決定了哪些事」，再看成果。 |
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
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>審查</th><td><a href="https://github.com/anthropics/claude-quickstarts/tree/main/pr-review-crew">claude-quickstarts：PR review crew</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>做完 C4，想自己寫一組審查 Agent</td><td>MIT 授權。要 Linux 和 API 金鑰，示範跑一次約 US$1</td></tr>
<tr><td><a href="https://github.com/google/elephant-goldfish-model">Elephant–Goldfish</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想看兩個助手互相挑錯</td><td>Apache-2.0。一個寫，另一個只看成品</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>規則檔</th><td><a href="https://github.com/agentsmd/agents.md">agents.md</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想用一份規則，給好幾家助手讀</td><td>MIT 授權。先看<a href="../tracks/cli/A2-cli-workflow.md#cli-5">你的助手讀哪個檔名</a></td></tr>
</tbody>
</table>
</div>

想寫審查 Agent？先讀<a href="https://platform.claude.com/cookbook/claude-agent-sdk-pr-review-crew-pr-review-crew">官方教學</a>，跑一次約 US$0.25。

<small>資料查核：2026-12-22 UTC</small>

<a id="shared-review-check"></a>
## ✅ 往下走之前的自我檢查

- [ ] 我在新對話請助手挑錯，也自己核對過結果。
- [ ] 選做程式練習時，我加了第五題，並試過精簡規則後的結果。
- [ ] 路線 C：我拿掉 `RULES` 的一句，說得出哪個答案變了。

**路線 B** 到 [B5](../tracks/cli/A3-cli-production.md)，用六題考題看看網頁還準不準。

**路線 C** 到 [C4](07-multi-agent-production.md)，先出六題考考它，再看它斷電重跑，會不會多寄一則。
