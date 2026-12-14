# 研究人員延伸路線（For Researchers）

> **繁體中文** | [简体中文](./for-researcher.zh-Hans.md) | [English](./for-researcher.en.md)

[← 回主路線](../README.md)

<!-- freshness: canonical=branches/for-researcher.md; verified_on=2026-08-29; scope=research-tools,citations,privacy,reproducibility,project-status; max_age_days=90 -->

<a id="使用情境研究階段-ai-怎麼幫"></a>

## 📌 這條路幫你做什麼

**AI 附了引用，就能相信它的回答嗎？**

從這個疑問出發，讀兩篇論文，做一張比較表。最後，把你想知道的事寫成一句能驗證的**研究問題**。

有瀏覽器就能[開始選題](#research-question)，不用寫程式或安裝工具。想把步驟串起來，再看 [Track A 的 A3](../tracks/cli/A3-cli-production.md) 或 [Track B 的 Stage 7](../stages/07-multi-agent-production.md)。

## 🎯 學習目標

1. 比較兩篇論文怎麼查證同一件事。
2. 寫出要比較的兩種做法，以及判斷結果的標準。
3. 回到原文，逐句核對 AI 的回答。
4. 確認資料能否上傳，記下來源和核對過程。

## 🧩 八個核心詞

- **Source（來源）**：你拿來查證的原始材料，例如 paper、資料集或研究紀錄。像答案後面的課本。
- **Claim（主張）**：一句可以被檢查的說法，例如「方法 A 在資料集 B 上比較好」。
- **Citation（引用）**：帶你回到來源位置的路標。它只說「去這裡看」，不保證那裡真的支持主張。
- **Source Verification（來源核對）**：打開原文，檢查作者寫的內容、範圍與限制是否和答案一致。
- **Literature RAG（文獻 RAG）**：先從你允許使用的文獻找片段，再把片段交給模型回答。像先翻書再作答。
- **Reproducibility（可重現性）**：別人拿到你的資料、步驟、版本與設定後，可以重新跑出可比較的結果。
- **Private Data（私人資料）**：不能任意公開或上傳的內容，例如受試者資料、病歷、未公開手稿與公司機密。
- **Human Review（人工審查）**：由人對 claim、citation、程式、表格與最後決定負責。AI 不能替你簽名或承擔責任。

<a id="research-question"></a>

## 🔎 從興趣找到研究問題

**1. 找線索。** 想知道 AI 的引用靠不靠得住，可以搜尋 `AI citation accuracy`（AI 引用準確度）。先用下面兩篇練習。

**2. 做一張比較表。** 先讀摘要，再打開論文，找到表中標示的小節。每篇寫一列，記下誰來檢查、怎麼判斷。寫完再對照下表。

| 論文 | 誰來檢查？怎麼判斷？ |
|---|---|
| [Liu 等人](https://aclanthology.org/2023.findings-emnlp.467/) §2.3–2.4 | **由人核對**。逐句讀回答，檢查引用的資料能否支持那句話。 |
| [Gao 等人](https://aclanthology.org/2023.emnlp-main.398/) §3.3 | **用模型自動檢查**。逐句比對回答和引用的段落，找出缺少根據的說法。 |

**3. 換個問法。** 兩篇研究都在檢查寫好的答案。換個角度想，如果請 AI 先找證據再回答，會有什麼不同？

> 用同一個模型、同一篇文章和相同的 10 題，比較「先找原句再回答」和「直接回答」，哪種做法能讓更多答案有原文支持？

換成你關心的題目，寫下一句話。讀者能看出你要**改變什麼**、**固定什麼**、**怎麼判斷結果**嗎？要知道是否已有人回答過這個問題，還得再查文獻。

### 想讓 AI 幫你整理？

**Skill（技能）** 是寫給 AI 助手的一套做事步驟。下面用本教材維護者開發的 [AI Research Skills 與 Zotero Skills](../resources/mcp-skills-catalog.md#13-研究工作流-skills學術--paper--文獻) 示範。用到哪一步，再選那個工具。

- 選題時，用 `gap-to-topic` 檢查問題是否值得追下去。
- 找資料時，用 `zotero-skills` 搜尋你已存進 Zotero 的論文。
- 閱讀時，用 `paper-summarize` 整理單篇重點，再用 `literature-triage-matrix` 比較兩篇。
- 要設計實驗時，用 `research-design-helper` 釐清怎麼測。

先確認論文授權和工具條款都允許分享。把兩篇論文的相關段落交給助手，再貼上這段。沒裝 Skill 也能用一般聊天工具試。

```text
請只根據我提供的段落，
比較 Liu 和 Gao 的研究。
每篇一列，列出誰來檢查、
怎麼判斷、證據在哪一節。
沒寫的地方填「未提及」。
```

回到原文核對每一列。只讀到摘要時，把無法確認的細節標成「待查」。

<a id="文獻-rag--qa"></a>
## 🛠 第一個練習：核對一篇 paper 的三個答案

還沒選好題目？可以先[比較兩篇研究](#research-question)。這一題練習核對單篇論文，請用能點開引用的工具。

上傳前先確認**授權或著作權**與**工具條款**都允許。論文公開可讀，不等於可以交給另一個服務。

這次用 [Attention Is All You Need](https://arxiv.org/abs/1706.03762)。把論文加進工具後，貼上這段。

```text
只根據這篇論文回答。
每題附上引用和對應的原句。
找不到根據就寫「未支持」。
請分清作者的話和你的推測。

1. 作者想解決什麼問題？
2. 方法有哪些主要部分？
3. 哪些實驗支持結果？
   作者提到哪些限制？
```

點開每個引用，對照原文的數字、資料集和適用範圍。原文無法支持的說法，標為**未支持**。

<a id="層級建議"></a>
## 📚 先選一個入口

<div class="reader-route-table" role="region" tabindex="0" aria-label="研究入口比較">
<table align="center">
<thead>
<tr>
<th scope="col" align="left">你現在想做的事</th>
<th scope="col" align="left" width="340">先用什麼</th>
<th scope="col" align="left">為什麼</th>
<th scope="col" align="left">推薦度</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">用瀏覽器問一篇 paper</td>
<td align="left"><a href="https://notebooklm.google.com/">Gemini Notebook</a>（原 NotebookLM）</td>
<td align="left">上傳來源後可從 citation 回到原文，最容易開始</td>
<td align="left">⭐⭐⭐⭐⭐</td>
</tr>
<tr>
<td align="left">整理自己的文獻庫</td>
<td align="left"><a href="https://www.zotero.org/">Zotero</a></td>
<td align="left">先把 PDF、作者、年份與筆記放好，再談 AI</td>
<td align="left">⭐⭐⭐⭐⭐</td>
</tr>
<tr>
<td align="left">用 Python 做可重跑的文獻 RAG</td>
<td align="left"><a href="https://github.com/Future-House/paper-qa">PaperQA2</a></td>
<td align="left">回答以科學文件和引用為中心，適合學程式化流程</td>
<td align="left">⭐⭐⭐⭐⭐</td>
</tr>
</tbody>
</table>
</div>

Gemini Notebook 是 Google 在 2026-07-16 對 NotebookLM 使用的現行名稱；舊名稱只保留來幫你辨識。citation 是查證入口，不是「答案一定正確」的保證。

<a id="必修閱讀"></a>
## 📖 必修閱讀

照這個順序讀。前兩份教你不要把 citation 當保證，後四份把來源、程式、資料與研究成果保存好：

1. [Gemini Notebook citation 說明](https://support.google.com/gemininotebook/answer/16179559)：點 citation 回到原文，讀完整上下文。
2. [Gemini Notebook 隱私與使用條款](https://support.google.com/gemininotebook/answer/17004255)：上傳前先知道資料會怎麼被處理。
3. [Zotero 快速入門](https://www.zotero.org/support/quick_start_guide)：先把作者、年份、PDF 與筆記整理好。
4. [PaperQA2 README](https://github.com/Future-House/paper-qa)：看程式化 literature RAG 怎麼把回答連回文件。
5. [DVC 常用流程](https://doc.dvc.org/command-reference)：用 Git 搭配資料版本與可重跑 pipeline。
6. [Zenodo 快速入門](https://help.zenodo.org/docs/get-started/quickstart/)：把可公開的資料、程式或材料保存成可引用的版本。

<a id="精選-projects"></a>
<a id="大綱與寫作"></a>
<a id="文獻管理整合"></a>
## ⭐ 精選研究工具與專案

<small>工具名稱、授權與 repository 狀態於 2026-08-29 UTC 依官方頁面與 GitHub API 查核。推薦度是本學習地圖的編輯評分，不是 GitHub stars 或排行榜。</small>

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="資源表（分類、用途與限制）">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">開始與整理</th><td><div data-field="entry"><strong><a href="https://notebooklm.google.com/">Gemini Notebook（原 NotebookLM）</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">用來源做問答並回到 citation</div></td><td><div data-field="status">正式可用；雲端服務</div><div data-field="limits">引用仍要逐條核對；私人資料先看政策</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://www.zotero.org/">Zotero</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">管理 PDF、metadata、筆記與引用</div></td><td><div data-field="status">正式可用；桌面／Web</div><div data-field="limits">它先解決來源管理，不會替你判斷研究品質</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/Future-House/paper-qa">paper-qa</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">用 Python 建立 citation-grounded literature RAG</div></td><td><div data-field="status">活躍；Apache-2.0</div><div data-field="limits">需要設定模型與文獻來源，品質仍要自己評測</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">探索與寫作</th><td><div data-field="entry"><strong><a href="https://github.com/assafelovic/gpt-researcher">gpt-researcher</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">多來源搜尋與 research brief</div></td><td><div data-field="status">活躍；Apache-2.0</div><div data-field="limits">適合找候選來源，不是引用正確性的最後裁判</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/stanford-oval/storm">storm</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">先整理多個觀點，再寫大綱與長文</div></td><td><div data-field="status">可用；MIT；更新較慢</div><div data-field="limits">使用前先確認依賴與資料來源仍相容</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/kaixindelele/ChatPaper">ChatPaper</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">中文 paper 摘要、翻譯與寫作輔助</div></td><td><div data-field="status">可用；CC BY-NC-ND 4.0</div><div data-field="limits">repository 授權禁止商業使用與改作，不是一般開源程式授權</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/MuiseDestiny/zotero-gpt">zotero-gpt</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">在 Zotero 閱讀時和文獻互動</div></td><td><div data-field="status">可用；AGPL-3.0</div><div data-field="limits">外掛與模型設定要另外維護</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle" width="80">可重現與證據</th><td><div data-field="entry"><strong><a href="https://github.com/asreview/asreview">asreview</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">用 active learning 協助系統性回顧的文獻篩選</div></td><td><div data-field="status">活躍；Apache-2.0</div><div data-field="limits">排序可以省時間；納入／排除理由仍需人工篩選並保存紀錄</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/treeverse/dvc">dvc</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">保存資料版本、模型與可重跑 pipeline</div></td><td><div data-field="status">活躍；Apache-2.0</div><div data-field="limits">需要 Git 與資料儲存位置；資料版本不會替你證明結論正確</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/mlflow/mlflow">mlflow</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">記錄每次 run 的參數、指標、資料與產物</div></td><td><div data-field="status">活躍；Apache-2.0</div><div data-field="limits">有紀錄不等於實驗有效；不要把密鑰或受試者資料寫進 tracking</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://zenodo.org/">Zenodo</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">保存並發表資料、程式與研究材料，取得 DOI</div></td><td><div data-field="status">正式可用；雲端服務</div><div data-field="limits">metadata 會公開；私人資料必須先依機構規則去識別或改用核准環境</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/jupyterhub/repo2docker">repo2docker</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">從 repository 設定重建可執行的研究環境</div></td><td><div data-field="status">活躍；BSD-3-Clause</div><div data-field="limits">container 能保存環境，仍要另外保存資料、硬體需求與外部服務</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">研究自動化</th><td><div data-field="entry"><strong><a href="https://github.com/flonat/flonat-research">flonat-research</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use">參考研究用 skills、agents、hooks 與 LaTeX 流程</div></td><td><div data-field="status">活躍；MIT</div><div data-field="limits">是基礎建設範例，不是每個領域都可直接套用</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/SakanaAI/AI-Scientist-v2">AI-Scientist-v2</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">研究端到端 multi-agent 實驗架構</div></td><td><div data-field="status">研究參考；自訂 source-code license</div><div data-field="limits">授權要求揭露機器產生的科學稿件；作者仍要人工審查與負責</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" width="80">歷史</th><td><div data-field="entry"><strong><a href="https://github.com/langchain-ai/open_deep_research">open_deep_research</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use">閱讀早期 deep-research agent 架構</div></td><td><div data-field="status">已封存；MIT</div><div data-field="limits">只作歷史參考；不是新專案的現行預設</div></td></tr>
</tbody>
</table>
</div>

## ✅ 完成檢查與下一站

- [ ] 我用一張表比較兩篇論文，寫出一句能驗證的研究問題。
- [ ] 我逐一核對了三個答案和引用的原文。
- [ ] 我至少找到一個「原文支持」或「未支持」的例子。
- [ ] 我沒有上傳未獲允許的私人資料。
- [ ] 我保存了來源、問題、工具名稱、日期與自己的判斷。

下一站：想做文獻 RAG，走 [Stage 6](../stages/06-memory-rag.md)；想學怎麼評測結果、讓人確認後再送出，走 [Stage 7](../stages/07-multi-agent-production.md)；想把流程接到外部工具，再看 [MCP／Skills catalog](../resources/mcp-skills-catalog.md)。

<details markdown="1">
<summary>⏱ 展開：時間、帳號、費用與資料安全</summary>

第一個練習約需 20–40 分鐘。私人資料先停下來確認 IRB、機構政策、合約、資料擁有者同意與工具條款。

[Gemini Notebook 隱私說明](https://support.google.com/gemininotebook/answer/17004255)指出，一般內容不會直接拿來訓練基礎模型，除非使用者選擇提供 feedback；feedback 可能連同內容交由人員檢視。這不等於你的研究資料自動獲准上傳。病歷、受試者資料、未公開稿件與公司機密仍要遵守自己的治理規則。

付費功能、配額與機構帳號規則會改變。開始前看官方頁面，不在教材保存容易過期的固定價格。

</details>

<a id="研究流程-marketplace"></a>
<a id="multi-llm-研究組合本-repo-維護者的研究-setup"></a>
<a id="multi-agent-for-research"></a>
<a id="必練流程按使用頻率"></a>
<details markdown="1">
<summary>🧪 展開：把單篇練習變成可重跑研究流程</summary>

### 文獻 inbox

1. 先保存 DOI、URL、作者、年份與取得日期。
2. 讓工具產生摘要，但把每個 claim 連回原文。
3. 人工決定「閱讀、排除、待確認」，並記下理由。

### 跨 paper synthesis

先問每篇 paper 各自說什麼，再比較它們在哪裡同意、衝突或使用不同條件。不要先要求模型寫一個看起來完整的故事，才回頭找引用。

### 程式與實驗

保存資料版本、environment、seed、prompt、模型／工具版本、輸出與人工修改。能重新執行不代表結論正確，但沒有這些紀錄，錯誤通常更難找到。

### 投稿前

逐一核對 claim、citation、表格、圖、程式與期刊規範。AI 可以提供第二雙眼睛；作者仍要做最後判斷並依期刊政策揭露使用方式。

</details>

<details markdown="1">
<summary>🧯 展開：常見錯誤、替代方案與排錯</summary>

<div align="center" markdown="1">

| 問題 | 先怎麼做 |
|:---|:---|
| citation 點開後沒有支持答案 | 把句子標成未支持；縮小問題；不要換一個看似相關的引用硬補 |
| 工具讀不到掃描 PDF | 先做 OCR，再抽查頁碼與公式有沒有壞掉 |
| 多篇 paper 的結論被混在一起 | 要求每個 claim 都列 paper 名稱、頁碼或段落，再做 synthesis |
| 資料不能上傳雲端 | 使用機構核准環境；必要時看 [Stage 6](../stages/06-memory-rag.md) 的本機 RAG 路線 |
| 自動化太複雜 | 回到「一篇 paper、三個問題、逐條核對」，確認小流程可靠後再加工具 |

</div>

沒有任何工具可以代替 IRB、資料治理、作者責任或領域專家的判斷。

</details>
