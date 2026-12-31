# 研究人員延伸路線（For Researchers）

> **繁體中文** | [简体中文](./for-researcher.zh-Hans.md) | [English](./for-researcher.en.md)

[← 回主路線](../README.md)

<!-- freshness: canonical=branches/for-researcher.md; verified_on=2026-12-16; scope=research-tools,citations,privacy,reproducibility,project-status; max_age_days=90 -->

<a id="使用情境研究階段-ai-怎麼幫"></a>

## 📌 這條路幫你做什麼

**這句話，能寫進文獻回顧嗎？**

明天要交文獻回顧。AI 找來兩篇論文，還寫了一句話。

> ⚠️ 待核對的草稿「AI 的回答正確率只有 51.5%。」

兩篇論文都找得到，數字也抄對了。可是，作者算的真是「答對幾題」嗎？

[找文獻](#research-question) · [做閱讀筆記](#research-notes) · [核對一句話](#research-check)

![五步：找論文、查書目、做筆記、對原文、寫段落。找不到論文就先標「待查」。原文不支持這句話，就改寫或刪掉。](../resources/diagrams/research-citation.png)

**第 4 步「對原文」**，先圈出 51.5%，再看作者數的是「題目」還是「句子」。

<a id="choose-your-route"></a>
### 接下來走哪一條？

可以先做[第一個練習](#first-exercise)，查清楚 51.5% 在算什麼，再按需求選路線。

<div class="reader-table-picker" align="center" markdown="1">

| 你想做的事 | 走哪一條 | 從這裡開始 |
|:---|:---|:---|
| 整理開會訊息、投稿期限 | **路線 A** | [A1 交代事情](../tracks/personal/A1-read-messages.md) |
| 整理資料檔、改分析程式 | **路線 B** | [B1 想清楚](../tracks/cli/A1-cli-intro.md) |
| 對幾百篇論文提問 | **路線 C** | [C1 工具與迴圈](../stages/03-tool-use-and-hello-agent.md)，再到 [C2](../stages/06-memory-rag.md) |

</div>

第一次用 AI 助手？讀完 [Stage 0](../stages/00-foundations.md)，就能先試路線 A。走路線 B、C，建議先讀完[共用基礎 Stage 0–3](../README.md#共用基礎stage-03)，約一週。

## 🎯 學習目標

1. 用瀏覽器找到兩篇論文，核對篇名、作者和年份。
2. 各做一張筆記，記下方法、結果和原文位置。
3. 查清楚 51.5% 的意思，寫一段有出處的文獻回顧。
4. 從兩篇研究的差異，提出一句能驗證的研究問題。

## 🧩 八個核心詞

- **Source（來源）**：你拿來查證的原始材料，例如 paper、資料集或研究紀錄。像答案後面的課本。
- **Claim（主張）**：一句可以被檢查的說法，例如「方法 A 在資料集 B 上比較好」。
- **Citation（引用）**：帶你回到來源位置的路標。它只說「去這裡看」，不保證那裡真的支持主張。
- **Source Verification（來源核對）**：打開原文，檢查作者寫的內容、範圍與限制是否和答案一致。
- **Literature RAG（文獻 RAG）**：先從你允許使用的文獻找片段，再把片段交給模型回答。像先翻書再作答。
- **Reproducibility（可重現性）**：別人拿到同樣的資料、步驟和設定，能重新跑出差不多的結果。
- **Private Data（私人資料）**：不能任意公開或上傳的內容，例如受試者資料、病歷、未公開手稿與公司機密。
- **Human Review（人工審查）**：由人檢查文字、引用、程式和表格，也由人負責。AI 不能替你簽名。

<a id="research-question"></a>

## 🔎 從興趣找到研究問題

### 1. 找兩篇做法不同的論文

先點開下表兩篇免費論文。找找看，誰負責核對引用？

| 論文 | 怎麼查引用？ |
|---|---|
| [Liu](https://aclanthology.org/2023.findings-emnlp.467/) | §2.3–2.4 由人逐句核對。§4.2 報告四個搜尋引擎的結果。 |
| [Gao](https://aclanthology.org/2023.emnlp-main.398/) | [§3.3](https://aclanthology.org/2023.emnlp-main.398.pdf#page=4) 用模型比對句子和引用段落，判斷證據是否足夠。 |

### 2. 查書目，確認找對了論文

**書目**會列出論文的篇名、作者和出版年。**DOI（數位物件識別碼）** 是論文的固定編號。沒有 DOI？用篇名和作者查 [Google Scholar](https://scholar.google.com/)。

可以對照上表 Liu 的論文和 [Crossref](https://api.crossref.org/works/10.18653/v1/2023.findings-emnlp.467) 的紀錄。請核對篇名（`title`）、第一位作者（`author` 中的 `given` Nelson、`family` Liu）和出版年（`published` → `date-parts`，2023）。

<a id="research-notes"></a>

### 3. 做兩張能回查的筆記

讀完摘要，再找方法和結果。只有摘要時，無法核對的細節先記「待查」。

下方提示詞適用於一般聊天工具。

**Skill（技能）** 讓助手重用步驟。支援時可依 [技能目錄](../resources/mcp-skills-catalog.md#13-研究工作流-skills學術--paper--文獻) 的說明安裝或載入 `paper-summarize` 整理摘要。

查本機文獻需載入 `zotero-skills`，開啟 Zotero 並允許本機存取。

先看授權和工具條款，只貼能分享的段落。未公開的資料只留在獲准的環境。

```text
只讀我提供的段落。
Liu 和 Gao 的論文
請各做一張筆記。
作者想知道什麼？
誰來檢查？怎麼判斷？
結果和限制是什麼？
說明每個數字的意思，
附上小節或表格編號。
缺資料就寫「待查」。
```

把筆記並排，或用 `literature-triage-matrix` 做比較表。每個結果都要能回到原文。

<a id="first-exercise"></a>
<a id="research-check"></a>

### 4. 對原文，找出草稿錯在哪裡

打開 [Liu 等人的論文 §4.2](https://aclanthology.org/2023.findings-emnlp.467.pdf#page=7)，搜尋 `51.5%`。作者在數「答對的題目」，還是「有充分證據的陳述」？

**看的是每一句話有沒有根據。** 一份回答裡可能有十句話，每句都要分開查。

用 Google Antigravity 的 [Citation Checker](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/) 時，請把**草稿、書目和原文**一起交給它。只給書目，工具無法判斷你有沒有用對數字。

<details markdown="1">
<summary>選讀：自己找文獻、請助手核對草稿</summary>

想自己找？用 [Undermind](https://www.undermind.ai/) 或能搜尋的 AI 助手，試試這段。

```text
找兩篇研究，看看
AI 的說法有沒有
引用資料支持。
一篇請人查，
另一篇用模型查。
列出篇名、作者、年份、
原文連結和入選理由。
缺哪一種也請註明。
```

在 [Science 專區](https://antigravity.google/use-cases/science/)安裝 **Scientific Literature** 外掛。有篇名或 DOI 後，請 **Paper Finder** 找公開全文。

查引用時，附上可分享的原文與書目，再貼這段。

```text
草稿「AI 的回答正確率
只有 51.5%。」
（Liu 等人，2023）
先核對書目，再讀原文。
哪一節提到這個數字？
作者在算什麼？
草稿哪幾個字需要改？
讀不到就寫「待查」。
```

<small>Google Antigravity 的 Scientific Literature 安裝與使用說明查核 · 2026-12-14 UTC</small>

</details>

### 5. 把兩篇寫成一段

**文獻回顧示範**

> Liu 等人（2023）請人逐句檢查四個生成式搜尋引擎的回答。平均有 51.5% 的陳述得到引用資料的完整支持。Gao 等人（2023）則用模型比對句子與引用段落。

這個百分比只描述第一篇研究測試的四個系統。它無法說明今天的 AI 能答對幾題。

<a id="想讓-ai-幫你整理"></a>

### 接下來，你還想知道什麼？

兩篇研究的做法不同，剛好能帶出一個**研究問題**。下面是可以試的設計，還沒有實驗結果。

> 拿同樣的 10 句話和相同的引用資料，讓人和模型分開判斷證據是否充分。有幾句判斷一致？哪些句子有分歧？

先查是否有人做過。需要協助時，用 `gap-to-topic` 整理還沒解答的問題，再用 `research-design-helper` 設計比較方式。

<a id="文獻-rag--qa"></a><a id="-第一個練習核對一篇-paper-的三個答案"></a>
## 🛠 再練一次：核對一篇 paper 的三個答案

想複習「51.5% 在算什麼」，可以[回看兩篇研究](#research-question)。這次用瀏覽器打開 [Attention Is All You Need](https://arxiv.org/abs/1706.03762)，點開 PDF，找出作者報告實驗結果的段落。

想請助手一起讀？從下表挑一個能回答論文問題的工具。論文公開可讀，不等於可以交給另一個服務。先確認**授權或著作權**和**工具條款**都允許，再把論文加進你選的工具，貼上這段。

```text
只根據這篇論文回答。
每題附上引用和原句。
沒根據就寫「未支持」。
請分清原文和你的推測。

1. 作者想解決什麼問題？
2. 方法有哪些主要部分？
3. 各項實驗的結果如何？
```

點開引用，核對數字、資料集和適用範圍。再問「作者提到哪些限制？請附原句。」回到論文逐一查證。找不到依據的地方，標為**未支持**。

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

引用只是查證的入口。點回原文，確認它真的支持答案。

<a id="必修閱讀"></a>
## 📖 必修閱讀

上傳檔案前，建議先讀前兩份。

1. [Gemini Notebook citation 說明](https://support.google.com/gemininotebook/answer/16179559)：點引用回原文讀上下文。
2. [Gemini Notebook 隱私與使用條款](https://support.google.com/gemininotebook/answer/17004255)：上傳前了解資料用途。
3. [Zotero 快速入門](https://www.zotero.org/support/quick_start_guide)：先把作者、年份、PDF 與筆記整理好。
4. [PaperQA2 README](https://github.com/Future-House/paper-qa)：看文獻 RAG 如何連回原文。
5. [DVC 常用流程](https://doc.dvc.org/command-reference)：搭配 Git 追蹤資料版本、重跑流程。
6. [Zenodo 快速入門](https://help.zenodo.org/docs/get-started/quickstart/)：讓公開資料與程式有可引用的版本。

<a id="精選-projects"></a>
<a id="大綱與寫作"></a>
<a id="文獻管理整合"></a>
## ⭐ 精選研究工具與專案

<small>工具名稱、授權與 repository 狀態於 2026-12-16 UTC 依官方頁面與 GitHub API 查核。推薦度是編輯評分，不是 GitHub stars。</small>

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="資源表（分類、用途與限制）">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">開始與整理</th><td><div data-field="entry"><strong><a href="https://notebooklm.google.com/">Gemini Notebook（原 NotebookLM）</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">用來源做問答並回到 citation</div></td><td><div data-field="status">正式可用；雲端服務</div><div data-field="limits">引用仍要逐條核對；私人資料先看政策</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://www.zotero.org/">Zotero</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">管理 PDF、metadata、筆記與引用</div></td><td><div data-field="status">正式可用；桌面／Web</div><div data-field="limits">它先解決來源管理，不會替你判斷研究品質</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/Future-House/paper-qa">paper-qa</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">用 Python 建立 citation-grounded literature RAG</div></td><td><div data-field="status">活躍；Apache-2.0</div><div data-field="limits">需要設定模型與文獻來源，品質仍要自己評測</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">探索與寫作</th><td><div data-field="entry"><strong><a href="https://github.com/assafelovic/gpt-researcher">gpt-researcher</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">多來源搜尋與 research brief</div></td><td><div data-field="status">活躍；Apache-2.0</div><div data-field="limits">適合找候選來源；引用仍要自己核對</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/stanford-oval/storm">storm</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">先整理多個觀點，再寫大綱與長文</div></td><td><div data-field="status">可用；MIT；更新較慢</div><div data-field="limits">使用前先確認依賴與資料來源仍相容</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/kaixindelele/ChatPaper">ChatPaper</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">中文 paper 摘要、翻譯與寫作輔助</div></td><td><div data-field="status">可用；自訂授權 MITNC-1.0</div><div data-field="limits">不授權給 Anthropic；使用前先讀條款（2026-12-23 查核）</div></td></tr>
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

<a id="研究流程-marketplace"></a>
<a id="multi-llm-研究組合本-repo-維護者的研究-setup"></a>
<a id="multi-agent-for-research"></a>
<a id="必練流程按使用頻率"></a>
## 🧪 更多研究用法

<details markdown="1">
<summary>把單篇練習變成可重跑研究流程</summary>

<a id="文獻-inbox"></a>**文獻 inbox**

1. 先保存 DOI、URL、作者、年份與取得日期。
2. 讓工具產生摘要，但把每個 claim 連回原文。
3. 人工決定「閱讀、排除、待確認」，並記下理由。

<a id="跨-paper-synthesis"></a>**跨 paper synthesis**

先問每篇 paper 各自說什麼，再比較它們在哪裡同意、衝突或使用不同條件。不要先要求模型寫一個看起來完整的故事，才回頭找引用。

<a id="程式與實驗"></a>**程式與實驗**

明天換同學重跑，他需要哪版資料、執行環境、工具、模型和提示詞？如果程式會隨機抽樣，也記下隨機種子（seed）。保留原始輸出，另記你手動改過的地方。重跑後，仍要核對結論。

<a id="投稿前"></a>**投稿前**

逐一核對 claim、citation、表格、圖、程式與期刊規範。AI 可以提供第二雙眼睛；作者仍要做最後判斷並依期刊政策揭露使用方式。

</details>

## 🙋 時間、費用與常見問題

<details markdown="1">
<summary>⏱ 時間、帳號、費用與資料安全</summary>

查 51.5% 只要幾分鐘，再練一次約需 20–40 分鐘。使用私人資料前，請先確認機構審查委員會（Institutional Review Board，IRB）的要求、機構政策、合約和工具條款，並確認資料擁有者已同意。

[Gemini Notebook 隱私說明](https://support.google.com/gemininotebook/answer/17004255)指出，個人帳號的內容預設不直接用於訓練基礎模型。送出意見回饋時，相關提問、檔案與回答可能交由人員檢視並用於訓練。Google Workspace 和教育版帳號的上傳內容、提問與回答另受保護。這不等於你的研究資料自動獲准上傳。病歷、受試者資料、未公開稿件與公司機密仍要遵守自己的治理規則。

付費功能、配額與機構帳號規則會改變。開始前看官方頁面，不在教材保存容易過期的固定價格。

</details>

<details markdown="1">
<summary>🧯 常見錯誤、替代方案與排錯</summary>

<div align="center" markdown="1">

| 問題 | 先怎麼做 |
|:---|:---|
| citation 點開後沒有支持答案 | 把句子標成未支持；縮小問題；不要換一個看似相關的引用硬補 |
| 工具讀不到掃描 PDF | 先做 OCR，再抽查頁碼與公式有沒有壞掉 |
| 多篇 paper 的結論被混在一起 | 要求每個 claim 都列 paper 名稱、頁碼或段落，再做 synthesis |
| 資料不能上傳雲端 | 使用機構核准的環境；必要時看 [C2](../stages/06-memory-rag.md) 的本機 RAG 路線 |
| 自動化太複雜 | 回到「一篇 paper、三個問題、逐條核對」，確認小流程可靠後再加工具 |

</div>

工具可以協助整理資料。你仍要遵守 IRB 和資料管理規定，用專業知識判斷研究結論，並為自己署名的內容負責。

</details>

## ✅ 完成檢查與下一站

- [ ] 我能說明 51.5% 在算什麼，並指出原文位置。
- [ ] 我用一張表比較兩篇論文，寫出一句能驗證的研究問題。
- [ ] 我逐一核對了三個答案和引用的原文。
- [ ] 我能分出哪些是作者說的，哪些只是助手的推測。
- [ ] 我沒有上傳未獲允許的私人資料。
- [ ] 我保存了來源、問題、工具、日期與自己的判斷。

**下一站，挑一個。**

- 每週都有新論文：把核對步驟[做成 Skill](../tracks/personal/A3-save-the-method.md)。
- 文獻太多：走路線 C，從 [C1](../stages/03-tool-use-and-hello-agent.md) 學到 [C2](../stages/06-memory-rag.md)。
- 想知道答對幾題：看 [C4 的評測](../stages/07-multi-agent-production.md)。
- 想接書目軟體：先問[五個問題](../stages/05-claude-code-ecosystem.md#before-you-connect)，再查 [MCP／Skills 目錄](../resources/mcp-skills-catalog.md)。
