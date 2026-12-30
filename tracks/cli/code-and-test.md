# B4 — 二月比一月少花多少？讓記帳本做一份月報

> **繁體中文** | [简体中文](./code-and-test.zh-Hans.md) | [English](./code-and-test.en.md)

<a id="b2--改完程式怎麼知道沒弄壞"></a>

> [← B3 匯入帳單](../../stages/05-claude-code-ecosystem.md) · **路線 B · 用 Coding Agent** · [下一站：B、C 共用](../../stages/harness-and-loop.md)

<!-- freshness: canonical=tracks/cli/code-and-test.md; verified_on=2026-12-30; scope=licenses,project-status,availability; max_age_days=90 -->

一月花了 560 元，能報多少？可以加個「下載報帳明細」按鈕，省得每月重抄。

## 📌 學習目標

- 把匯入、分類和計算串成每個月能重用的流程。
- 讓網頁只列出當月勾選的項目，並下載明細。
- 決定哪些事交給助手，什麼時候請它停下來。
- 換個月份，確認淨支出和報帳金額都算對了。

## 🚪 進入條件

接著用 [B3](../../stages/05-claude-code-ecosystem.md#ledger-b3) 的記帳本。重新整理會重設明細，二月還沒資料時，再選 A 和 B 各一次。網頁免費，助手按方案計費。

[下載記帳練習包](../../examples/ledger/ledger.zip) · [從哪一版開始？](../../examples/ledger/README.md)

<a id="ledger-b4"></a>

## 一張帳單，兩個總數

**淨支出**是所有花費扣掉退款。**報帳金額**只算勾選的項目。自己付的晚餐也算支出，但不列入報帳明細。

選檔、預覽、匯入、按月加總，就是這次的**工作流程（Workflow）**。能認出店名就分類，否則留給你判斷。畫出這兩條路，就是**流程圖（Graph）**。

```text
請只改 index.html。
我想按月看分類圖表，
比較這個月和上個月
的淨支出。沒上月資料
就提醒我。陌生的店
先列待分類，照算金額。

另外列出當月勾選的
日期、項目和金額，
算出合計，
讓我下載成文字檔。
沒勾選時顯示 0，
停用下載按鈕。
```

![一月淨支出 560 元，只有早餐 80 元和午餐 130 元打勾，可下載的報帳明細合計 210 元。](../../examples/ledger/screens/B4.png)

可以用 `B4/index.html` 對照自己做的網頁。

1. 選一月，按「下載報帳明細」。文字檔裡應該只有早餐 80 元、午餐 130 元，合計 **210 元**。當月淨支出是 **560 元**。
2. 換到二月，兩筆都沒勾。可報 **0 元**，不能下載。淨支出是 **180 元**，比一月少 **380 元**。如果只看到 60 元，看看待分類的 120 元有沒有漏算。

### 想再找人核對一次嗎？

可以自己驗算，也可以讓第一個助手改網頁副本，第二個只看一月五筆明細和勾選狀態，另算一次。

```text
請只看我提供的明細，
列出一月勾選的項目，
逐筆加總。
缺資料時請問我。
不要改檔。
```

![一個助手改副本，另一個加總一月勾選的項目，由你確認明細是否相符。](../../resources/diagrams/ledger-team.png)

**執行環境（Harness）** 限制助手能讀寫哪些檔案。核對的助手可以設為唯讀。金額不同，先找出差在哪一筆，改完再比一次。看結果決定下一步，叫做**迴圈（Loop）**。三次還不對就停下來查。**掛鉤（Hook）** 讓特定動作觸發程式，例如存檔時自動核對金額。

<details markdown="1">
<summary>選做｜各家助手怎麼分工？</summary>

**想試分工？** 可以看 [Codex 子助手](https://learn.chatgpt.com/docs/agent-configuration/subagents)、[Claude Code 工作流程](https://code.claude.com/docs/en/workflows)、[Copilot CLI 的 /fleet](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion) 或 [B3 各家對照](../../stages/05-claude-code-ecosystem.md#ecosystems)。

Antigravity 的 [/goal](https://antigravity.google/docs/commands/goal/) 能持續朝目標工作，沒有內建輪數上限。[/swarm](https://antigravity.google/docs/swarm/) 讓幾個助手共用留言板，還在預覽中，額度用得較快。跨好幾天的大專案才需要考慮付費的 [/teamwork](https://antigravity.google/docs/teamwork/)。

在 [Codex CLI](https://developers.openai.com/codex/cli/slash-commands/) 也可以用 `/goal` 設定目標，過程中可以暫停或繼續。做這份月報，用一般對話就夠了。

<small>功能與方案查核 · 2026-12-30 UTC</small>

</details>

想保留一月原本的數字，助手卻想改原始 CSV 檔，該讓它改嗎？繼續看 [B、C 共用](../../stages/harness-and-loop.md)。

可以先看[精選資源](#ledger-reading)，或用下面的練習找出一個很容易漏掉的錯誤。

<a id="recipe-run"></a>

<a id="ledger-options"></a>
## 選做｜想自己看懂程式改了哪裡？

`lab/index.html` 是一份故意算錯月份的網頁，適合練習找錯。

## 🧩 先認識五個核心詞

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">什麼時候用</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">找出哪裡錯</th><td><strong>Bug（程式錯誤）</strong></td><td>程式照著寫的做，但寫的不是你要的。</td><td>一月勾選的早餐跑到二月。</td></tr>
<tr><td><strong>測試（Test）</strong></td><td>一張考卷，題目和正確答案都先寫好。</td><td>切到二月，預期可報 0 元。</td></tr>
<tr><td><strong>紅燈、綠燈（Fail／Pass）</strong></td><td>有一題答錯就是紅燈，全對才是綠燈。</td><td>看到 210 元就沒通過，看到 0 元才通過這一項。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">留一條後路</th><td><strong>Git（版本管理）</strong></td><td>像遊戲的存檔功能。</td><td>比對改了哪裡，也能回到之前的樣子。</td></tr>
<tr><td><strong>Commit（提交）</strong></td><td>把選好的修改記成一個版本。</td><td>修改前、測試通過後各提交一次。</td></tr>
</tbody>
</table>
</div>

## 📚 必修閱讀

這份書單搭配選做練習。

1. [用 Git 提交和比較版本](../../resources/github-guide.md#share-changes)　找回舊版。
2. [Claude Code：讓助手能自己檢查](https://code.claude.com/docs/en/best-practices)　看為什麼要給助手測試。
3. [Python：unittest](https://docs.python.org/3/library/unittest.html)　想試自動測試時，可以搭配[買菜清單選修](shopping-list-lab.md#recipe-run)。

## 🛠 動手練習

把 `lab/index.html` 複製到新的空資料夾，只讓助手開這個資料夾。下面六步用瀏覽器就能驗收，想看版本差異再用 Git。

<details markdown="1">
<summary>想第一次用 Git？</summary>

可以參考[安裝說明](../../resources/first-python.md#first-local-exercise)。在終端機輸入 `cd` 加空格，拖入剛建的資料夾，按 Enter。用 `ls` 確認只有 `index.html`。如果資料夾已在別的專案裡，可以改用一般備份。

</details>

<a id="練習-1先存檔再動手"></a>
<a id="save-point"></a>

### 練習 1：用 Git 記下第一版

先留著原本的 `lab/index.html`，隨時可以重新複製。選擇用 Git 的話，首次提交應該只看到一個檔案（`1 file changed`）。

<details markdown="1">
<summary>如何記下修改前的版本？</summary>

```bash
git init
git add index.html
git commit -m "Start"
```

出現 `Author identity unknown` 時，可以參考[設定作者](../../resources/first-python.md#first-commit-author)。

</details>

<a id="red-light"></a>

<a id="練習-2跑測試看見紅燈"></a>
### 練習 2：換到二月，看看哪裡算錯

用瀏覽器開啟副本，選二月。沒有勾選任何一筆，「本月可報帳」卻顯示 210 元。先看看那兩筆費用的日期。

<details markdown="1">
<summary>為什麼淨支出卻是對的？</summary>

二月的兩筆支出是 60 元和 120 元，加起來是 180 元。出錯的是報帳明細，多列了一月的早餐和午餐。

</details>

<a id="ask-why"></a>

### 練習 3：先問原因，還不要改

可以把助手[設成唯讀](A1-cli-intro.md#permission-modes)，請它查這兩個金額各自從哪裡來。

```text
二月沒勾任何一筆，
為什麼還能報 210 元？
請指出哪兩筆被算進來，
再解釋程式怎麼選月份。
先別改檔。
```

<details markdown="1">
<summary>怎麼判斷說明有沒有道理？</summary>

對照第一步的副本，看看助手指出的日期和金額是否都能在原始明細裡找到。

</details>

<a id="fix-it"></a>

### 練習 4：讓它修

確認原因後，可以[開放修改](A1-cli-intro.md#switch-mode)，只讓它改這個網頁。

```text
請只改 index.html。
報帳明細只列當月
已勾選的項目。
請保留原始資料和
淨支出的算法。
```

<details markdown="1">
<summary>如果只把總數改成 0 呢？</summary>

切回一月就知道了。可以請助手解釋每個月怎麼挑出要列的項目，再試一次。

</details>

<a id="check-it"></a>

### 練習 5：自己驗收四件事

重新整理後，一月、二月各查兩個數字。一月淨支出 **560**、可報 **210**。二月淨支出 **180**、可報 **0**。練習副本只驗算金額，下載功能留在完成版。

<details markdown="1">
<summary>用 Git 看它改了哪裡</summary>

```bash
git diff -- index.html
```

看過差異，確認只改了挑選報帳項目的方式，才考慮存成下一版。

```bash
git add index.html
git commit -m "Fix monthly claims"
```

</details>

<a id="try-another"></a>

<a id="練習-6換一種食材再還原"></a>
### 練習 6：換個月份，再還原

選二月，編輯二月的早餐，勾選可報帳並儲存。這時可報 **60 元**，淨支出仍是 180 元。回到一月，確認仍是 210 元。

<details markdown="1">
<summary>怎麼回到練習前的狀態？</summary>

重新整理會重設這次勾選的資料，修過的程式還在。要重做除錯練習，可以從 `lab` 再複製一份到另一個空資料夾。

</details>

<a id="-卡住了先看是哪一種"></a>

## 🙋 測試結果不對，怎麼查？

- 一開始二月就是 0 元？可能開到了 `B4` 的完成版。
- 改完仍是 210 元？可以對照瀏覽器的路徑，確認打開的是修改過的副本。

<a id="ledger-reading"></a>

## 🎯 精選 Projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="測試與版本管理的練習資源" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分類</th><th scope="col">Project</th><th scope="col">推薦度</th><th scope="col">適合誰</th><th scope="col">先注意什麼</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">練 Git</th><td><a href="https://github.com/pcottle/learnGitBranching">learnGitBranching</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想用動畫看懂存檔點</td><td>MIT 授權。先做前兩關，有繁體中文</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">寫測試</th><td><a href="https://github.com/pytest-dev/pytest">pytest</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想自己寫更多考題</td><td>MIT 授權。要另外安裝</td></tr>
</tbody>
</table>
</div>

<small>資料查核：2026-12-30 UTC</small>

<a id="b2-check"></a>

<a id="-進-b3-前的自我檢查"></a>
## ✅ B4 自我檢查

- [ ] 我能從兩個月的明細算出差額，也知道待分類的支出算在哪裡。
- [ ] 我知道誰可以改檔、誰只看資料，以及什麼時候該停。

[下一頁：誰可以改帳單？](../../stages/harness-and-loop.md)
