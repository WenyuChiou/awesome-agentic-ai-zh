# 學習資源

<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

想用平常的聊天視窗試試看？從 A1 讀一封改期信開始就好。想自己寫程式，再看 Python 範例。

<a id="-你現在卡在哪裡"></a>

## 🧭 你想先試哪一件事？

<div class="reader-route-table" data-guide-index="true" role="region" tabindex="0" aria-label="你想做什麼">
<table align="center">
<thead><tr><th scope="col">你想做什麼</th><th scope="col">從這裡開始</th></tr></thead>
<tbody>
<tr><td align="left">試用助手</td><td align="left"><a href="../branches/for-everyday-users.md#reminder-practice">A1 讀一封改期信</a></td></tr>
<tr><td align="left">認識代理人</td><td align="left"><a href="../stages/00-foundations.md">Stage 0 入門</a></td></tr>
<tr><td align="left">讓助手教我</td><td align="left"><a href="study-plan.md">用番茄炒蛋練習列購物清單</a></td></tr>
<tr><td align="left">挑一門課</td><td align="left"><a href="courses.md">比較課程</a></td></tr>
<tr><td align="left">自己寫程式</td><td align="left"><a href="../resources/first-python.md">跑 Python 範例</a></td></tr>
</tbody>
</table>
</div>

教材裡常會連到 GitHub。想知道怎麼找範例、看專案說明，可以先讀[開源專案入門](../resources/github-guide.md)。

## 🧩 先分清楚五個詞

- **Reference（參考資料）**　遇到不熟的詞，或忘了某一步怎麼做，可以回來查。
- **Guide（指南）** 跟著步驟準備工具，再試著完成第一個小任務。
- **Cookbook（實作範例集）** 挑一個範例，跟著步驟做出成品，再對照說明檢查結果。
- **Catalog（目錄）** 把能做類似工作的工具放在一起，方便你挑選。
- **Glossary（詞典）** 先查一個詞的意思，再回到原來的章節繼續讀。

<a id="-全部-12-份參考資料"></a>

## 📚 依用途找教材

<div class="github-table-hint">用手機看 GitHub 時，左右滑動表格就能看到右邊的欄位。</div>

<div class="reader-reference-table" data-guide-index="true" role="region" tabindex="0" aria-label="分類">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">教材</th><th scope="col">你可以學到什麼</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">入門</th><td align="left"><a href="study-plan.md">請 AI 陪你練</a></td><td align="left">盤點家裡的食材，請助手幫你檢查還缺什麼。</td></tr>
<tr><td align="left"><a href="glossary.md">名詞表</a></td><td align="left">查一個看不懂的詞，回原章看例子。</td></tr>
<tr><td align="left"><a href="courses.md">課程地圖</a></td><td align="left">比較上課條件、費用和證書。</td></tr>
<tr><td align="left"><a href="setup-guide.md">環境設定</a></td><td align="left">選網頁版、桌面版，或設定開發工具。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">工具</th><td align="left"><a href="cli-agents-guide.md">工具比較</a></td><td align="left">OpenRouter 轉接模型，Ollama 在本機跑模型，OpenCode 和 Pi 能幫你改程式。開哪些權限、要不要付費，都由你決定。</td></tr>
<tr><td align="left"><a href="cookbook.md">實作範例集（Cookbook）</a></td><td align="left">用 Office 做摘要，或用 Gemini Notebook、Zotero 核對資料。</td></tr>
<tr><td align="left"><a href="mcp-skills-catalog.md">工具與技能</a></td><td align="left">用 MCP 接資料庫，用技能（Skill）讓助手照固定步驟做事。使用前先查風險和可用狀態。</td></tr>
<tr><td align="left"><a href="agent-security.md">權限與安全</a></td><td align="left">讓助手只能讀指定資料，對外送出前先問你。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">原理</th><td align="left"><a href="model-training-guide.md">模型訓練</a></td><td align="left">分清楚模型何時在學習、何時在回答。</td></tr>
<tr><td align="left"><a href="advanced-rag.md">進階檢索（RAG）</a></td><td align="left">答案漏了關鍵資料，先查哪一步沒找到原文。</td></tr>
<tr><td align="left"><a href="agent-memory.md">記憶</a></td><td align="left">決定哪些資訊下次可以沿用、哪些該刪掉。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">開發</th><td align="left"><a href="agent-paradigms.md">工具怎麼分</a></td><td align="left">看一個工具能做什麼、在哪裡用、在哪裡執行。</td></tr>
<tr><td align="left"><a href="schema-design-cheatsheet.md">工具說明</a></td><td align="left">助手選錯工具時，檢查名稱、用途和輸入。</td></tr>
<tr><td align="left"><a href="subagent-cookbook.md">分工範例</a></td><td align="left">試著把一項小任務交給子助手（Subagent）。</td></tr>
<tr><td align="left"><a href="subagent-advanced.md">進階分工</a></td><td align="left">兩個助手重複做同一件事時，重新劃分工作。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">協作</th><td align="left"><a href="style-guide.md">撰寫指南</a></td><td align="left">替這份教材補範例、翻譯或修改表格。</td></tr>
</tbody>
</table>
</div>

## 🔁 看完要回哪裡？

- 想先弄懂原理，從 [Stage 0](../stages/00-foundations.md) 開始。
- 用現成助手，從 [A1 讀一封改期信](../branches/for-everyday-users.md#reminder-practice)開始。
- 想和 Coding Agent 做一個自己的小工具，從 [B1](../tracks/cli/A1-cli-intro.md) 開始。
- 想自己做 Agent，到 [C1 接上第一個工具](../stages/03-tool-use-and-hello-agent.md)。
- 想讀更完整的中文教材，挑 [Hello-Agents](https://github.com/datawhalechina/hello-agents) 的對應章節。它從基本原理講到實作。
- <a href="../index.md#course-map">回到課程地圖</a>

## ✅ 30 秒完成檢查

- [ ] 我選好一份教材，知道第一步要試什麼。
- [ ] 我知道怎麼檢查結果，也找得到下一步。

<details markdown="1">
<summary>給維護者的收錄原則</summary>

新增教材前，先確認以下四點。

1. 它有一個既有檔案無法取代的工作。
2. 至少三個 stage、track 或 branch 會需要它。
3. 名詞、URL、限制與安全規則能維持三語一致。
4. 如果只服務一個章節，就留在那個章節，不另外開檔。

繁中是主版本：zh-TW 是 canonical。先用官方來源查證；找不到時明寫未知，不要猜。不要保存會一直改變的 GitHub stars、固定總數和行數。

送出修改前，再核對 [MCP／Skills 目錄](mcp-skills-catalog.md)、[Cookbook](cookbook.md)、[寫作規範](style-guide.md)與 [CONTRIBUTING](../CONTRIBUTING.md)。

</details>
