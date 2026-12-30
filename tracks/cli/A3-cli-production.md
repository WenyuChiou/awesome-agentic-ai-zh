# B5 — 交給朋友之前，怎麼確定真的能用？

> **繁體中文** | [简体中文](./A3-cli-production.zh-Hans.md) | [English](./A3-cli-production.en.md)

<!-- freshness: canonical=tracks/cli/A3-cli-production.md; verified_on=2026-12-30; scope=evaluation-resources; max_age_days=90 -->

<a id="b5--從一個需求跑到可以合併"></a><a id="b5--換台電腦記帳本還能接著用嗎"></a>
<a id="a3--讓-github-自動檢查連結"></a><a id="a3--把-cli-agent-接進安全的團隊流程"></a>

> [← B、C 共用](../../stages/review-and-trim.md) · **路線 B · 用 Coding Agent** · 下一站：[結業專題](../../CAPSTONE.md#track-a-project)

網頁在你手上一直很好用。朋友也想拿去約自己的局，可是他的朋友不一樣，日子也不一樣，還會準嗎？

這一站，你會準備六題考題，用 [Loop](../../stages/harness-and-loop.md#loop) 修到全部通過，再請朋友當一次主辦人。做完這一站，從 B1 開始的那個想法，就真的變成別人也能用的工具了。

## 📌 學習目標

- 把容易出錯的情況寫成考題，每改一版就全部重跑。
- 請助手照考題修，修到全過，或停下來問你。
- 寫一份簡單的說明，讓朋友不用問你也能用。
- 選做：放上 GitHub，跟別人一起改。

<a id="開始前助手可以讀哪些檔案"></a>
## 🚪 進入條件

接著用 [B4](code-and-test.md) 的 `dinner` 資料夾，網頁要能匯入回覆。中途加入的話，可以[下載約飯練習包](../../examples/dinner/dinner.zip)，解壓縮後把裡面的 `B3` 複製到桌面，改名成 `dinner`。

再把練習包 `B5` 的 `cases.csv` 和 `guide.txt` 複製進來。[前兩頁](../../stages/harness-and-loop.md)開的是 `loop`，記得讓助手換回 `dinner`。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

約一小時，再加上朋友試用的時間。不用裝東西。請助手做事的部分，照你的方案計算額度。

</details>

## 🧩 先認識四個核心詞

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什麼時候用</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>自己先考</th><td><strong>測試（Testing）</strong></td><td>先寫好題目和答案，再看網頁答得對不對。</td><td>六題都寫在 <code>cases.csv</code>。</td></tr>
<tr><td><strong>評測（Evaluation，簡稱 Eval）</strong></td><td>用同一組題目再考一次，看有沒有退步。</td><td>每改一版，六題全部重跑。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>請別人用</th><td><strong>審查（Review）</strong></td><td>請別人實際用一次，找出你沒想到的地方。</td><td>請朋友當一次主辦人，記下在哪裡卡住。</td></tr>
<tr><td><strong>交付（Delivery）</strong></td><td>你不在旁邊，對方也用得起來，才算交出去。</td><td>附上 <code>guide.txt</code>，寫好怎麼用。</td></tr>
</tbody>
</table>
</div>

## 📚 必修閱讀

1. <a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-TW/10-ai-agents-production/README.md">微軟：正式環境中的 AI 代理</a>　繁中，有影片。先看「離線評估」，就是這一站的六題考題。
2. [上一頁：請另一個助手挑錯](../../stages/review-and-trim.md)　看最上面路線 B 那段。考題沒考到的，靠審查補上。

<a id="ledger-b5"></a><a id="dinner-b5"></a>

## 🛠 動手練習

### 練習 1：把容易出錯的情況寫成考題

一路做到這裡，你已經遇過好幾種麻煩。把它們收成六題。

<table align="center">
<thead><tr><th scope="col">考題</th><th scope="col">網頁應該怎麼做</th></tr></thead>
<tbody>
<tr><th scope="row">一天最多人</th><td>推薦那一天</td></tr>
<tr><th scope="row">兩天一樣多</th><td>兩天都列出來</td></tr>
<tr><th scope="row">壽星那天沒空</th><td>那天不推薦</td></tr>
<tr><th scope="row">沒有人回覆</th><td>不要硬選一天</td></tr>
<tr><th scope="row">同一個人回兩次</th><td>看後面那次</td></tr>
<tr><th scope="row">看不懂的回覆</th><td>不能當成有空</td></tr>
</tbody>
</table>

題目都寫在 `cases.csv` 裡，每一題都有幾個朋友的回覆，還有應該推薦哪一天。先留一份舊的網頁，再請助手加一個按鈕。

```text
請只改 index.html，
這次只做一件事：
加一個按鈕，
叫做「跑考題」，
讓我選 cases.csv。

每一題都用網頁
原本的方式算一次，
列出「應該推薦」和
「網頁推薦」。
不要動到我的回覆。
```

按下去，看看對了幾題。沒有全對也沒關係，這就是考題的用處。

<a id="fix-until-pass"></a>
### 練習 2：用 Loop 修到六題全過

前面用 Loop 改過一份通知，這次換成改網頁。一樣先講好範圍、檢查和停止條件。

```text
目標：cases.csv
六題全部通過。

1. 只改 index.html，
   不要改考題。
2. 每改一次，
   六題全部重跑。
3. 最多改 3 次。

全過就停。
改滿 3 次沒過也停，
說明卡在哪一題。
你不能開網頁的話，
就請我按，
我把結果貼給你。
```

**最後自己再按一次。** 六題都對，才算完成。以前過的也要重跑，因為修好第六題時，可能不小心弄壞第二題。

<a class="aaz-live-demo" href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/examples/dinner/B5/index.html"><img src="../../examples/dinner/screens/B5.png" alt="跑考題的結果，六題全對，每一題都列出應該推薦和網頁推薦的日期。" width="560" /></a>

可以跟<a href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/examples/dinner/B5/index.html">做好的網頁</a>對照。想讓助手自己開網頁按按鈕，可以看 [Playwright CLI](https://github.com/microsoft/playwright-cli)。

<details markdown="1">
<summary>你的網頁一次就全過？來練習找錯</summary>

練習包的 `lab/index.html` 故意留了兩個錯，看起來卻很正常。用這個檔跑 `cases.csv`，只會對四題。先讓助手改開 `lab` 資料夾，做完再換回 `dinner`。

先自己猜猜看哪裡算錯，再請助手找。

```text
請先不要改檔。
第 5 題和第 6 題
為什麼會錯？
請指出是哪一段程式，
再用白話解釋給我聽。
```

第 5 題，阿哲回了兩次，網頁把兩次都算進去。第 6 題，「看情況」被當成有空。確認它說得有道理，再用上面的 Loop 請它修。

</details>

<a id="換個人試試看"></a><a id="練習-8交給另一個人試試"></a><a id="hand-over"></a>
### 練習 3：請朋友當一次主辦人

**① 準備三個檔案。** 給朋友 `index.html`、`guide.txt`，還有練習包 `B3` 裡的假回覆 `replies.csv`。真的回覆裡有大家的名字，先不要附上。三個檔案放進同一個資料夾，壓縮後傳給他，請他在電腦上解壓縮再打開。

說明可以像這樣，再改成你的話。

```text
哪天一起吃飯？使用說明

1. 用瀏覽器打開
   index.html。
2. 按「匯入回覆」，
   選回覆的 CSV 檔。
   第一列要有「名字」
   和日期，格子裡填
   「有空」「沒空」。
3. 有人一定要到，
   就從選單選他。

用之前先知道：
- 資料只存在這台電腦的
  瀏覽器，不會上傳。
- 沒回或寫得看不懂，
  都不算有空，
  會另外列出來。
- 同一個人回兩次，
  看後面那次。
```

**② 請他做三件事，你先不要說話。**

1. 照說明，匯入那份回覆。
2. 選一位一定要到的朋友。
3. 告訴你該約哪一天。

**③ 記下他停下來的地方。** 他在哪裡找不到按鈕、看不懂哪個字，都寫下來。這些是考題考不到的。

**④ 改一版，再跑一次六題。** 全過了，再給他新的版本。

<details markdown="1">
<summary>朋友的回覆，我看得到嗎？</summary>

看不到。資料只存在他自己的瀏覽器，不會傳給你，也不會上傳。

</details>

## 📦 回頭看看，這個資料夾長大了多少

<table align="center">
<thead><tr><th scope="col">在哪一站</th><th scope="col">多了什麼</th><th scope="col">解決了什麼</th></tr></thead>
<tbody>
<tr><td>B1</td><td><code>plan.txt</code>、草稿</td><td>說得清楚自己要什麼</td></tr>
<tr><td>B2</td><td>規則檔、<code>check-dinner</code></td><td>不用每次重講</td></tr>
<tr><td>B3</td><td>匯入回覆、連接器</td><td>不用一格一格抄</td></tr>
<tr><td>B4</td><td><code>flow.md</code></td><td>交代一次就做完</td></tr>
<tr><td>B、C 共用</td><td><code>check.py</code>、停止條件</td><td>它自己查、自己改</td></tr>
<tr><td>B5</td><td><code>cases.csv</code>、<code>guide.txt</code></td><td>別人也能用</td></tr>
</tbody>
</table>

換成別的題目，也可以照這個順序走一次。想練手的話，試試[記帳本](../../examples/ledger/README.md)，或想一個你自己的麻煩。

<a id="先走安全階梯"></a><a id="只記得這個-production-安全迴圈"></a><a id="要多開一項權限嗎先問三個問題"></a>
## 🔑 想讓它做更多？先問三個問題

- **它能碰到什麼？** 多開一個資料夾、一個帳號，都算。
- **從哪裡查它做過什麼？** 紀錄、考題結果和前一版的檔案，都查得到。
- **做錯了怎麼還原？**

有一題答不出來，就先維持原來的權限。助手升級後，也建議先重跑一次六題，再看看[規則能不能刪短](../../stages/review-and-trim.md#trim)。

<a id="先試試第二份早餐"></a><a id="練習-1把專案放上-github"></a><a id="練習-2請-github-也跑一次測試"></a><a id="練習-3先看計畫再同意動手"></a><a id="練習-4放手讓它做完再交給你"></a><a id="練習-5開-pr確認檢查真的有用"></a><a id="練習-6由你決定要不要合併"></a><a id="練習-7這次請助手幫忙花了多少時間"></a><a id="選做用另一個專案練習程式測試"></a><a id="選做讓-ai-也看一次-pr"></a><a id="選做跟別人一起改程式"></a><a id="github-practice"></a><a id="put-online"></a><a id="cli-10"></a><a id="plan-first"></a><a id="run-the-flow"></a><a id="open-pr"></a><a id="you-decide"></a><a id="cli-11"></a><a id="cli-12"></a><a id="ai-in-ci"></a><a id="cli-9"></a><a id="verify-list"></a><a id="borrow-accounts"></a><a id="動手練習-cli-11看一次執行的收據"></a><a id="練習-7留一張收據"></a><a id="動手練習-cli-12把-skill-安全交給隊友"></a><a id="動手練習-cli-10讓-pr-多一個只讀檢查員"></a><a id="-playbook-4派遣-subagent-跑獨立任務"></a><a id="動手練習-cli-9只連一個-mcp-server"></a><a id="-先認識三個核心詞"></a><a id="ledger-options"></a>
### 還想學什麼？

- [用 GitHub 跟別人一起改](github-lab.md)　每次有人送出修改，就自動跑測試，由你決定要不要收。
- [兩個助手怎麼分工](../../resources/coding-agent-reference.md#track-b-start) · [派工範例集](../../resources/subagent-cookbook.md)
- [比較多次執行的結果](../../stages/07-multi-agent-production.md)
- <a id="from-your-phone"></a>[離開電腦，用手機接著看](../../resources/coding-agent-reference.md#from-your-phone)

## 📖 想多懂一點？這些都免費

先挑一個就好。論文是英文的，看開頭的摘要就夠。

<table align="center">
<thead><tr><th scope="col">你可能會想問</th><th scope="col">可以看這個</th></tr></thead>
<tbody>
<tr><th scope="row">考題要從哪裡找？</th><td>文章　<a href="https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents">Anthropic：怎麼評測 AI Agent</a><br>英文。先看「Going from zero to one」那段。</td></tr>
<tr><th scope="row">考題可以自動跑嗎？</th><td>GitHub　<a href="https://github.com/promptfoo/promptfoo#readme">promptfoo 的入門說明</a><br>用文字檔寫題目，一次全部跑完。</td></tr>
<tr><th scope="row">別人說某個助手很強，是怎麼考的？</th><td>論文　<a href="https://arxiv.org/abs/2310.06770">SWE-bench</a><br>從 12 個開源專案，收集 2,294 個真實問題當考題。</td></tr>
</tbody>
</table>

<small>內容查核 · 2026-12-30 UTC</small>

<a id="b5-resources"></a>
## 🎯 精選 Projects

星號代表本教材的推薦度。五星是優先閱讀的入口。安裝前先確認來源和權限。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具與學習資源">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">來源</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">觀察與評估</th><td><div data-field="entry"><strong><code>langfuse</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 每次執行的步驟、用量和分數</div><div data-field="when"><strong>適用：</strong> 想把多次執行放在一起看</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/langfuse/langfuse">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>phoenix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎麼記錄步驟、怎麼打分數</div><div data-field="when"><strong>適用：</strong> 想在本機觀察執行過程</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/Arize-ai/phoenix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>helicone</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 請求會先經過它，看清楚資料送去哪裡</div><div data-field="when"><strong>適用：</strong> 想記錄每一次模型呼叫</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/Helicone/helicone">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>promptfoo</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎麼寫考題、怎麼每次自動跑</div><div data-field="when"><strong>適用：</strong> 比較修改前後有沒有退步</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/promptfoo/promptfoo">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">分享 Skill／plugin</th><td><div data-field="entry"><strong>Claude Code Plugins</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 外掛的結構、安裝和上架</div><div data-field="when"><strong>適用：</strong> 把 Skill 打包給 Claude Code 使用者</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://code.claude.com/docs/en/plugins/overview">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 官方管理的外掛目錄</div><div data-field="when"><strong>適用：</strong> 想看正式的範例</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers-marketplace</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 一個外掛市集最少要有什麼</div><div data-field="when"><strong>適用：</strong> 想自己整理外掛清單</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/obra/superpowers-marketplace">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">目錄與完整範例</th><td><div data-field="entry"><strong><code>awesome-mcp-servers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 照分類找，再逐一查來源和權限</div><div data-field="when"><strong>適用：</strong> 官方清單沒有你要的工具時</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/wong2/awesome-mcp-servers">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> Skill、規則和步驟怎麼搭在一起</div><div data-field="when"><strong>適用：</strong> 做完這一站，想看完整例子</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>

<a id="a3-check"></a>

<a id="-track-a-完成檢查"></a>

<a id="b5-check"></a>

## ✅ 路線 B 完成檢查

- [ ] 六題考題全部通過，改版後也重跑過。
- [ ] 朋友沒有問我，就用網頁說出該約哪一天。
- [ ] 我說得出測試、評測和審查各在做什麼。

接下來可以選一個方向。

- 想把整套流程用在工作上，就做[結業專題](../../CAPSTONE.md#track-a-project)「用助手比價」。
- 想讓助手操作網頁，看[選修：操作網頁](../../stages/08-agent-interfaces.md)。
- 想自己寫一個助手，從 [C1](../../stages/03-tool-use-and-hello-agent.md) 開始。
