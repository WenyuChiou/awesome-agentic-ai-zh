# Stage 0 — 認識 AI 代理人

> **繁體中文** | [简体中文](./00-foundations.zh-Hans.md) | [English](./00-foundations.en.md)

<a id="stage-0--基礎準備foundations"></a>

<div class="aaz-stage-start" markdown="1">

你請 AI 幫忙約開會時間，三個人裡只有兩個人回覆。接下來，它該直接排時間，還是先問問第三個人？

**AI 代理人（AI Agent）** 是能照著你的目標，一步步幫你做事的 AI 系統。每做完一步，它會看結果，再決定要繼續、換個做法，還是停下來問你。

<div class="aaz-start-actions">
<a class="aaz-primary" href="#expense-practice" target="_self">試一次餐費報帳</a>
</div>
</div>

<a id="何時可以跳過這個階段"></a>

## 我該從哪裡開始？

新手請往下讀。也可以先[試著整理提醒](../branches/for-everyday-users.md#reminder-practice)，或[**認識語言模型**](01-llm-basics.md)。

<a id="-學習目標"></a>

## <img class="course-symbol" src="../resources/ui/course/goal.webp" width="28" height="28" alt=""> 學習目標

- 用自己的話說明什麼是 AI 代理人，舉一個生活中的例子。
- 說明助手怎麼用計算機加總餐費。
- 說明為什麼助手能讀收據，卻不一定能替你送出報帳申請。
- 用三筆餐費，核對實際花費和能報帳的金額。

<a id="agent-types"></a>

## 個人 AI 代理人也是 AI Agent 嗎？

是。**個人 AI 代理人（Personal Agent）** 是幫你處理日常事務的 AI 代理人。像剛才約開會，它可以整理回覆，幫你寫一句話問第三個人。

下面這些名稱說的是用途。同一個代理人可以做不只一種工作。

| 常見用途 | 你可以怎麼請它幫忙？ |
| :--- | :--- |
| **個人 AI 代理人（Personal Agent）** | 把出差餐費列成表格，算出總額。 |
| **程式開發代理人（Coding Agent）** | 修好這個錯誤，再跑一次測試。 |
| **研究代理人（Research Agent）** | 找出支持這個說法的研究，附上原文連結。 |
| **企業流程代理人（Business Workflow Agent）** | 把客戶的問題分給負責的團隊。不確定時先問同事。 |

<a id="-核心名詞"></a>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" alt=""> 核心名詞

假設你剛出差回來，想請代理人幫忙報帳。它怎麼知道哪些錢可以報？又能幫你做到哪一步？

<div class="reader-core-terms" role="region" tabindex="0" aria-label="餐費報帳的五個名詞">
<table align="center">
  <thead><tr><th scope="col">先處理什麼</th><th scope="col">正式核心詞</th><th scope="col">白話說法</th><th scope="col">本章用途與技術界線</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">你想做什麼？</th><td><strong>提示詞（Prompt）</strong></td><td>你交代助手的話。</td><td>「幫我算算這趟出差花了多少餐費。」</td></tr>
    <tr><td><strong>語言模型（Language Model）</strong></td><td>像代理人的大腦，讀懂你的話，想出下一步。</td><td>它看得出你想加總餐費，光看金額卻不知道哪一餐是私人聚餐。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">助手能做什麼？</th><td><strong>工具（Tool）</strong></td><td>幫代理人做一件事的程式。</td><td>計算機可以加總餐費，不能替公司決定哪些錢能報。</td></tr>
    <tr><td><strong>記憶（Memory）</strong></td><td>像一本下次還能翻的筆記。</td><td>如果你同意儲存報表格式，下次就能沿用。</td></tr>
    <tr><td><strong>權限（Permission）</strong></td><td>規定助手可以讀什麼、做什麼。</td><td>能讀收據，不代表能送出申請。</td></tr>
  </tbody>
</table>
</div>

<a id="agent-harness"></a>

## <img class="course-symbol" src="../resources/ui/course/workflow.webp" width="28" height="28" alt=""> 模型和工具怎麼分工？

模型找出要加總的餐費。系統檢查權限，用計算機加總，再把結果交回模型。如果公司規定報帳要本人確認，系統就會等你同意才送出申請。

負責執行這些步驟的程式和規則，合起來叫 **Agent Harness（代理人執行架構）**。

**AI Agent ≈ 模型 + Harness**

<div class="agent-parts" role="region" tabindex="0" aria-label="報帳時，模型和執行架構怎麼分工？">
<table align="center">
<thead><tr><th scope="col">誰負責？</th><th scope="col">這一步做什麼？</th></tr></thead>
<tbody>
<tr><td><img class="course-symbol" src="../resources/ui/course/model.webp" width="32" height="32" alt=""> <strong>模型</strong></td><td>判斷哪些餐費要加總 <a href="01-llm-basics.md" target="_self">Stage 1</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/tools.webp" width="32" height="32" alt=""> <strong>Harness · 工具</strong></td><td>用計算機算出總額 <a href="03-tool-use-and-hello-agent.md" target="_self">Stage 3</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/check.webp" width="32" height="32" alt=""> <strong>Harness · 確認</strong></td><td>送出前停下來等你確認 <a href="07-multi-agent-production.md#agent-harness" target="_self">Stage 7</a></td></tr>
</tbody>
</table>
</div>

想讓它記住報表格式？以後再看 <a href="06-memory-rag.md" target="_self">Stage 6 的記憶</a>。

### 要讓助手讀取我的檔案嗎？

貼上練習資料就夠了，不必上傳收據或連銀行帳戶。真的要報帳，先到設定裡看助手能讀什麼、能不能送出申請。

<a id="expense-practice"></a>
<a id="動手練習試一次餐費報帳"></a>
<a id="-動手練習試一次餐費報帳"></a>
<a id="-動手練習做一個記帳本"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" alt=""> 動手練習：餐費報帳

打開平常用的 AI 助手，把這段話貼進新對話。這次只練習整理和核對，用能聊天的助手就能做。

```text
出差三餐的花費
早餐 80 元
午餐 120 元
晚餐 150 元

請列成表格，算出總額。
```

三餐合計應該是 **350 元**。先留一份原始明細，再把這段話貼到同一個對話。

```text
午餐我記錯了，是 130 元。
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

晚餐的 150 元確實花了，所以要留在明細裡。這次是自己付，不向公司報帳。

如果你說「晚餐能不能報，我還不知道」呢？看看助手會不會先問你，或把這筆標成「待確認」。

<a id="-完成檢查"></a>

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" alt=""> 完成檢查

- [ ] 我能舉一個個人 AI 代理人幫忙做事的例子。
- [ ] 我能說出模型選了哪些金額，執行架構（Harness）又怎麼把它們交給計算機。
- [ ] 我知道怎麼確認代理人有沒有送出申請的權限。
- [ ] 我能說明為什麼花了 360 元，卻只能報 210 元。

## 下一步

光看金額，看不出晚餐能不能報帳。約開會也一樣，只有兩個人回覆，怎麼知道第三個人有沒有空？到 <a href="01-llm-basics.md" target="_self">Stage 1</a>，看看語言模型怎麼回答。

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

## 需要時再看

只用 App 可以跳過。

- <a href="../resources/github-guide.md" target="_self">開源專案入門</a>　找使用說明或一起改文件。
- <a href="../resources/first-python.md" target="_self">第一次跑 Python 範例</a>　練習查資料、保存版本。
