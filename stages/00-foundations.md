# Stage 0 — 認識 AI 代理人

> **繁體中文** | [简体中文](./00-foundations.zh-Hans.md) | [English](./00-foundations.en.md)

<a id="stage-0--基礎準備foundations"></a>

<div class="aaz-stage-start" markdown="1">

和朋友去東京玩五天四夜。第三天下雨，原訂的公園行程怎麼改？

**AI 代理人（AI Agent）** 是能照著你的目標，一步步幫你做事的 AI 系統。每做完一步，它會看結果，再決定要繼續、換個做法，還是停下來問你。

記錯一筆餐費，助手會怎麼改？你也能算算看。

<div class="aaz-start-actions">
<a class="aaz-primary" href="#expense-practice" target="_self">試一次餐費報帳</a>
</div>
</div>

<a id="何時可以跳過這個階段"></a>
<a id="我該從哪裡開始"></a>

## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> 我該從哪裡開始？

新手請往下讀。用過 AI 助手，可以先<a href="../tracks/personal/A1-read-messages.md">整理下週的訊息</a>，或<a href="01-llm-basics.md"><strong>認識語言模型</strong></a>。

<a id="-學習目標"></a>

## <img class="course-symbol" src="../resources/ui/course/goal.webp" width="28" height="28" align="absmiddle" alt=""> 學習目標

- 舉例說明個人助手怎麼根據結果改變做法。
- 說出助手用什麼 **工具** 查開館時間，誰來檢查 **權限**。
- 說明為什麼查完票價，買票前還得先問你。
- 用三筆餐費，核對實際花費和能報帳的金額。

<a id="agent-types"></a><a id="個人-ai-代理人也是-ai-agent-嗎"></a>

## <img class="course-symbol" src="../resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> 個人助手也算 AI Agent 嗎？

是。**Meta Muse** 和 **Grok Bot** 都能當你的個人助手。一個助手可以有好幾種用法。

<div class="reader-table-picker agent-examples" markdown="1">

| 常見用途、代表產品和問法 |
| :--- |
| <span class="agent-role"><strong>個人助手</strong> <span lang="en">Personal Agent</span></span><br /><span class="agent-task"><a class="agent-product" href="https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/"><img class="aaz-brand-icon" src="../resources/ui/brands/muse.webp" alt="" width="24" height="24" align="absmiddle" /> <strong>Meta Muse</strong></a><br class="product-break" /><a class="agent-product" href="https://docs.grok.com/grok-bot/overview"><img class="aaz-brand-icon" src="../resources/ui/brands/grok-bot.png" alt="" width="24" height="24" align="absmiddle" /> <strong>Grok Bot</strong></a><br />「如果下雨，就不去公園了。幫我找兩間博物館吧。」</span> |
| <span class="agent-role"><strong>聊天助手</strong> <span lang="en">Conversational Agent</span></span><br /><span class="agent-task"><a class="agent-product" href="https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> <strong>ChatGPT</strong></a><br />找到兩間博物館後，還可以接著問「但我不想走太遠，哪間離車站近？」</span> |
| <span class="agent-role"><strong>程式開發助手</strong> <span lang="en">Coding Agent</span></span><br /><span class="agent-task"><a class="agent-product" href="https://antigravity.google/"><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Google Antigravity</strong></a><br class="product-break" /><a class="agent-product" href="https://openai.com/codex/"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Codex</strong></a><br />「這筆餐費怎麼算了兩次？幫我找出原因，修好後再測一次。」</span> |
| <span class="agent-role"><strong>企業流程助手</strong> <span lang="en">Business Workflow Agent</span></span><br /><span class="agent-task"><a class="agent-product" href="https://trailhead.salesforce.com/content/learn/modules/agentforce-deployment-quick-look/set-up-the-messaging-connection"><img class="aaz-brand-icon" src="../resources/ui/brands/salesforce.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Salesforce Agentforce</strong></a><br />「如果客人的退款問題處理不了，就轉給真人客服。」</span> |

</div>

如果想知道週一哪些館有開，可以請 ChatGPT 用「<a href="https://openai.com/index/introducing-deep-research/">深度研究</a>」比對各館公告，附上來源。這時它扮演的就是**研究助手（Research Agent）**。

那麼，Meta Muse 會怎麼改行程？

1. 查了附近的美術館，發現那天休館。
2. 再查另一間博物館。當天有開，但要買票。
3. 列出票價，問你願不願意花這筆錢。

做一步、看結果，再決定下一步。這樣一圈一圈做下去，叫 **代理人迴圈（Agent Loop）**。

**查票價不等於買票。** 就算有購票權限，也要你同意才買。

<a id="-核心名詞"></a>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> 核心名詞

<div class="reader-core-terms" role="region" tabindex="0" aria-label="安排行程的五個名詞">
<table align="center">
  <thead><tr><th scope="col">先處理什麼</th><th scope="col">正式核心詞</th><th scope="col">白話說法</th><th scope="col">在這一章怎麼用</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">你想做什麼？</th><td><strong>提示詞（Prompt）</strong></td><td>你交代助手的話。</td><td>「下雨的話，幫我找室內景點。」</td></tr>
    <tr><td><strong>語言模型（Language Model）</strong></td><td>像代理人的大腦，讀懂你的話，想出下一步。</td><td>它能建議去美術館，開館時間還得另外查。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">助手能做什麼？</th><td><strong>工具（Tool）</strong></td><td>幫代理人做一件事的程式。</td><td>用瀏覽器查場館官網的開館公告。</td></tr>
    <tr><td><strong>記憶（Memory）</strong></td><td>像一本下次還能翻的筆記。</td><td>有些助手經你同意後，能記住你喜歡看展。</td></tr>
    <tr><td><strong>權限（Permission）</strong></td><td>規定助手可以讀什麼、做什麼。</td><td>只開放查詢，它就不能用你的帳號買票。</td></tr>
  </tbody>
</table>
</div>

<a id="agent-harness"></a>

## <img class="course-symbol" src="../resources/ui/course/workflow.webp" width="28" height="28" align="absmiddle" alt=""> 模型和工具怎麼分工？

模型建議查開館時間。系統先檢查權限，用瀏覽器查公告，再把結果交回模型。看到「休館」，模型就能提議再查別家。

安排這些步驟的程式和規則，合起來叫 **執行架構（Harness）**。只在對話裡說「先問我」不夠，權限要在設定裡關。

**AI Agent ≈ 模型 + Harness**

<div class="agent-parts" role="region" tabindex="0" aria-label="安排行程時，模型和執行架構怎麼分工？">
<table align="center">
<thead><tr><th scope="col">誰負責？</th><th scope="col">這一步做什麼？</th></tr></thead>
<tbody>
<tr><td><img class="course-symbol" src="../resources/ui/course/model.webp" width="32" height="32" align="absmiddle" alt=""> <strong>模型</strong></td><td>提議查開館時間 <a href="01-llm-basics.md" target="_self">Stage 1</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/tools.webp" width="32" height="32" align="absmiddle" alt=""> <strong>Harness · 工具</strong></td><td>用瀏覽器查公告 <a href="tools-and-skills.md" target="_self">Stage 3</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/check.webp" width="32" height="32" align="absmiddle" alt=""> <strong>Harness · 確認</strong></td><td>買票前等你同意 <a href="tools-and-skills.md#tool-or-ask" target="_self">Stage 3</a></td></tr>
</tbody>
</table>
</div>

想讓它記住偏好？看 <a href="tools-and-skills.md#remember-and-forget" target="_self">Stage 3 的記憶練習</a>。

### 要讓助手讀取我的檔案嗎？

查開館時間只要日期和館名。要給它行程檔，先確認它能讀哪些檔案。

<a id="expense-practice"></a>
<a id="動手練習試一次餐費報帳"></a>
<a id="-動手練習試一次餐費報帳"></a>
<a id="-動手練習做一個記帳本"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""> 動手練習：餐費報帳

午餐金額改了，助手會算對總額嗎？打開 ChatGPT、Gemini 等聊天 App，用免費版貼上這段，約 5 分鐘。不必上傳收據或連銀行帳戶。

```text
這是我出差一天的餐費。
早餐 80 元
午餐 120 元
晚餐 150 元

請列成表格，算出總額。
```

80 + 120 + 150 = **350 元**。在同一個對話再貼這段。

```text
午餐我記錯了，是 130 元。
早餐和午餐可以報帳。
晚餐是私人聚餐，不能報帳。

請保留三筆明細，
標出哪些可以報帳。
我總共花了多少錢？
其中多少可以報帳？
```

### 怎麼知道它算對了？

| 核對項目 | 你可以自己算一次 |
| :--- | :--- |
| 實際花費 | 80 + 130 + 150 = **360 元** |
| 可以報帳 | 80 + 130 = **210 元** |

**算出 210 元就對了嗎？** 晚餐 150 元不能報帳，還是要算進花費。

要是沒說晚餐能不能報，它應該先問，或標成「待確認」。

<a id="-完成檢查"></a>

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" align="absmiddle" alt=""> 完成檢查

- [ ] 我能說出個人助手查到休館後，下一步可以怎麼做。
- [ ] 我知道查開館時間能用什麼工具，執行架構（Harness）會檢查什麼。
- [ ] 我能說明為什麼有查票價的權限，買票還得先問我。
- [ ] 我能說明為什麼花了 360 元，卻只能報 210 元。

<a id="下一步"></a>

## <img class="course-symbol" src="../resources/ui/course/launch.webp" width="28" height="28" align="absmiddle" alt=""> 下一步

- **想先拿來用**　到<a href="../tracks/personal/A1-read-messages.md">路線 A</a>，用手機整理下週的訊息，約 30 分鐘。
- **想先弄懂它**　你說「午餐記錯了」，它怎麼知道改哪一筆？到 <a href="01-llm-basics.md" target="_self">Stage 1</a> 看看。路線 B、C 也走這裡。

<a id="find-a-project"></a>
<a id="-怎麼找現成的開源工具"></a>
<a id="developer-tools"></a>
<a id="開發工具與協作名詞"></a>
<a id="first-local-exercise"></a>
<a id="-動手練習做一個-github-資料小工具"></a>
<a id="first-commit-author"></a>
<a id="program-check"></a>
<a id="share-changes"></a>
<a id="learning-resources"></a>
<a id="-精選學習資源"></a>

<a id="需要時再看"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 選讀：GitHub 與 Python 入門

只用 App 可以跳過。

- <a href="../resources/github-guide.md" target="_self">開源專案入門</a>　找使用說明或一起改文件。
- <a href="../resources/first-python.md" target="_self">第一次跑 Python 範例</a>　練習查資料、保存版本。

<a href="01-llm-basics.md" target="_self">下一章　認識語言模型 →</a>
