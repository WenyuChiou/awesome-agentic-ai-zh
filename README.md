<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

<div align="center" markdown="1">

![路線 A 可直接用個人助手 App。終端機課程和路線 B 的開發課程從 Stage 0–2 開始，也可直接選角色練習。](resources/diagrams/banner.svg)

# awesome-agentic-ai-zh

**一張引導初學者從零到一學習 AI Agent 的地圖。**

[![License](https://img.shields.io/badge/license-MIT-blue?style=flat)](LICENSE)
[![繁中](https://img.shields.io/badge/語言-繁體中文-red?style=flat)](README.md) [![简中](https://img.shields.io/badge/語言-简体中文-orange?style=flat)](README.zh-Hans.md) [![EN](https://img.shields.io/badge/lang-English-blue?style=flat)](README.en.md)
![GitHub stars](https://img.shields.io/github/stars/WenyuChiou/awesome-agentic-ai-zh?style=flat&logo=github)
[![線上文件站](https://img.shields.io/badge/線上閱讀-立即開始-2ea44f?style=flat)](https://wenyuchiou.github.io/awesome-agentic-ai-zh/)

[![Star History 全球排名](https://api.star-history.com/badge?repo=WenyuChiou/awesome-agentic-ai-zh&type=rank)](https://www.star-history.com/wenyuchiou/awesome-agentic-ai-zh)

</div>

> <img class="course-symbol" src="resources/ui/course/interface.webp" width="28" height="28" alt=""> 手機閱讀請使用[線上文件站](https://wenyuchiou.github.io/awesome-agentic-ai-zh/)。

<a id="-這份地圖幫你做什麼"></a><a id="這份地圖幫你做什麼"></a>
<a id="-這份地圖怎麼用"></a>
## <img class="course-symbol" src="resources/ui/course/goal.webp" width="28" height="28" alt=""> 這份地圖能幫你什麼？

跟著這份地圖，你可以一步步學會使用或打造 **AI Agent**。每章先用白話解釋一個概念，再帶你動手練習。

你可以參考精選的[**開源專案**](stages/04-agent-frameworks.md#-精選-projects)，或跟著網路上的[**免費課程**](resources/courses.md)，學著解決工作或生活中遇到的問題。

<a id="-現在就開始"></a>
## <img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" alt=""> 現在就開始

**想用現成的 AI Agent，還是自己做？**

<div class="reader-route-table" role="region" tabindex="0" aria-label="你的選擇">
<table align="center">
<thead><tr><th scope="col" width="130">你的選擇</th><th scope="col">第一步</th></tr></thead>
<tbody>
<tr><td><strong>A · 直接使用</strong></td><td>打開 AI App（例如 <a href="https://muse.ai/">Meta Muse</a>），試著<a href="branches/for-everyday-users.md#-第一個練習把虛構訊息變成可核對的提醒">把訊息整理成提醒草稿</a>，免寫程式。</td></tr>
<tr><td><strong>B · 自己打造</strong></td><td>想做助手或設計工作流程，沒寫過程式也可以。先在 <a href="stages/00-foundations.md#expense-practice">Stage 0 做個記帳本</a>。會一點 Python？直接到 <a href="stages/01-llm-basics.md">Stage 1</a>，寫幾行程式問模型一個問題。</td></tr>
</tbody>
</table>
</div>

- 想先試試 Python？[跟著 Stage 0 跑一次範例](stages/00-foundations.md#first-local-exercise)。
- 不知道從哪一章開始？[請 AI 幫你排一份學習計畫](resources/study-plan.md)

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" alt=""> 展開：下載到本機</summary>

```powershell
git clone https://github.com/WenyuChiou/awesome-agentic-ai-zh.git
cd awesome-agentic-ai-zh
```

</details>

<a id="從-stage-0-到-stage-8另有-stage-75-閱讀站"></a>
<a id="-課程地圖"></a>
## <img class="course-symbol" src="resources/ui/course/branches.webp" width="28" height="28" alt=""> 課程地圖

把目標告訴 **AI Agent**（AI 代理人），它會決定下一步，需要時會用工具。每做完一步，它會看結果，再決定要繼續、換個做法，還是停下來問你。比方說，你請它找時間開會。如果你只給它讀取行事曆的權限，就能找出空檔，卻不能寄出邀請。

Track A 有兩個起點。只用 App，先[核對提醒草稿](branches/for-everyday-users.md#reminder-practice)，或[挑個練習](#依工作或日常需要挑練習)。想讓助手用終端機改檔案，或選 Track B 自己做工具？從 Stage 0–2 開始。會用 Python 和 Git 的話，先做 Stage 0 的自我檢查。

### 共用基礎：Stage 0–2

<div class="reader-route-table" role="region" tabindex="0" aria-label="共用基礎路線比較">
<table align="center">
<thead><tr><th scope="col" width="260">Stage</th><th scope="col">想解決什麼？</th><th scope="col">你會做什麼？</th></tr></thead>
<tbody>
<tr><td><strong>0</strong> · <a href="stages/00-foundations.md">基礎準備</a></td><td>午餐改了，總額對嗎？</td><td>用三筆餐費試算。想寫程式，再用 Python 讀取 JavaScript Object Notation（JSON）格式的資料，再用 Git 保存版本。</td></tr>
<tr><td><strong>1</strong> · <a href="stages/01-llm-basics.md">語言模型</a></td><td>模型怎麼回答問題？</td><td>選本機或雲端模型，用程式問它一個問題</td></tr>
<tr><td><strong>2</strong> · <a href="stages/02-prompt-engineering.md">Prompt 設計</a></td><td>給範例，答案會更準嗎？</td><td>同一題試兩次，一次給範例，一次不給。再試分步推理 Chain-of-Thought（CoT）</td></tr>
</tbody>
</table>
</div>

<a id="track-a使用-cli-agent-把工作做完"></a>
### Track A：使用現成的 Agent

- **用 App 寫提醒。** 朋友傳來「星期五前交海報」。請助手寫一份提醒草稿。朋友沒說幾點，時間有沒有標成「待確認」？提醒是不是還沒送出？ [連接行事曆前，先看助手可以讀取或修改哪些資料](branches/for-everyday-users.md#agent-permissions)。
- **想讓助手改檔案？** 學完 Stage 0–2，[到 A1 用命令列介面（CLI）改一行再還原](tracks/cli/A1-cli-intro.md)。

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track A 路線比較">
<table align="center">
<thead><tr><th scope="col" width="260">順序</th><th scope="col">想解決什麼？</th><th scope="col">你會做什麼？</th></tr></thead>
<tbody>
<tr><td><strong>A1</strong> · <a href="tracks/cli/A1-cli-intro.md">選一個 CLI Agent</a></td><td>改錯了怎麼辦？</td><td>讓它先讀檔，再改一行，確認能還原</td></tr>
<tr><td><strong>A2</strong> · <a href="tracks/cli/A2-cli-workflow.md">建立可重複流程</a></td><td>每次都要重說規則嗎？</td><td>把規則寫進專案，換個任務再試一次</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.md">Claude Code 生態</a></td><td>怎麼讓它照步驟做？</td><td>像寫食譜一樣，把步驟寫成 <strong>Skill</strong>。先讀 5.1–5.4，5.5–5.8 選讀</td></tr>
<tr><td><strong>A3</strong> · <a href="tracks/cli/A3-cli-production.md">接進真實工作</a></td><td>怎麼讓它只看不改？</td><td>只給讀取權限，查看它做了哪些檢查</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.md">Agent 操作介面（選修）</a></td><td>怎麼讓它用瀏覽器？</td><td>請它開啟指定的示範頁，核對網址</td></tr>
</tbody>
</table>
</div>

### Track B：從零打造 Agent

讓助手先查氣溫，再寫一則天氣通知，等你確認後才寄出。這一連串步驟就是**工作流程（Workflow）**。

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track B 路線比較">
<table align="center">
<thead><tr><th scope="col">順序</th><th scope="col">想解決什麼？</th><th scope="col">你會做什麼？</th></tr></thead>
<tbody>
<tr><td><strong>3</strong> · <a href="stages/03-tool-use-and-hello-agent.md">工具使用與第一個 Agent Loop</a></td><td>台北現在幾度？</td><td>讓程式先檢查城市名稱，再查天氣。限制查詢次數</td></tr>
<tr><td><strong>4</strong> · <a href="stages/04-agent-frameworks.md">Workflow Graph 與 Agent 框架</a></td><td>寫草稿前要先查資料嗎？</td><td>畫出「先查再寫」和「直接寫」兩條路，再用框架實作。兩條路都要等人確認</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.md">Claude Code 生態</a></td><td>怎麼接上自己的工具？</td><td>用模型上下文協定（Model Context Protocol，<strong>MCP</strong>）接上工具，只開放這次要用的功能</td></tr>
<tr><td><strong>6</strong> · <a href="stages/06-memory-rag.md">記憶與文件檢索</a></td><td>週二幾點開館？答案在哪裡？</td><td>先找出開館公告，再按公告回答。這叫檢索增強生成，英文是 Retrieval-Augmented Generation（<strong>RAG</strong>）</td></tr>
<tr><td><strong>7</strong> · <a href="stages/07-multi-agent-production.md">Agent 上線工程：可測、可看、可停、可恢復</a></td><td>摘要可以直接寄出嗎？</td><td>檢查內容（<strong>Eval</strong>），等人批准才寄出。中斷後能接著做</td></tr>
<tr><td><strong>7.5</strong> · <a href="stages/07.5-advanced-agentic-concepts.md">進階設計（選修）</a></td><td>多加一道檢查有用嗎？</td><td>用同一批案例，比較加上檢查前後的錯誤</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.md">Agent 操作介面</a></td><td>怎麼避免點錯按鈕？</td><td>讓程式先核對網頁和動作，符合規則才執行</td></tr>
</tbody>
</table>
</div>

**什麼時候能開始做[結業專題（Capstone）](CAPSTONE.md)？**　[記錄學習進度](PROGRESS.md)

- **Track A** 用 App 核對一則提醒草稿，就能[整理報價和週報](CAPSTONE.md#track-a-project)。用終端機則先完成 Stage 0–2、A1、A2、Stage 5 核心和 A3，就能做同一個專題。想讓助手操作網頁，建議接著學 Stage 8（選修）。
- **Track B** 通過 Stage 0–8 主線的自我檢查，就能[做一個比價工具](CAPSTONE.md#track-b-project)。Stage 7.5 選修。

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" alt=""> 用「查天氣」看懂各章的名詞</summary>

- Stage 2 · 「查台北氣溫，用攝氏回答」就是工作說明（**Prompt**）。不給範例、給一個、給幾個，分別叫 Zero-Shot、One-Shot、Few-Shot。
- Stage 3 · 查一次、看結果，再決定要不要繼續。這是 **Agent Loop**。
- Stage 4 · 先畫工作流程圖（**Workflow Graph**），再用框架實作。知道城市就查天氣，沒寫城市就先問。
- Stage 5 · 可用的工具和必須遵守的規則，都是執行環境（**Harness**）的一部分。
- Stage 6 · 選出這次要給模型的資料，叫 **Context Engineering**。長期記憶（long-term memory）可以保存你偏好的單位。替文件片段補上地名再建立索引，是情境檢索（contextual retrieval）的一種做法。
- Stage 7 · 寄出天氣通知前，先等人確認（Human-in-the-loop）。
- Stage 7.5 · 可以先規劃、執行、回看結果（Plan–Act–Reflect，簡稱 PAR loop），也可以請另一個 Agent 按標準評分（agent-as-judge）。

查一次天氣，就能同時用到 Prompt、Context、Harness、Loop 和 Graph。它們各有用途，並不是五層固定的架構。
</details>

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/workflow.webp" width="28" height="28" alt=""> 查看時間估算（安排參考，不是截止日期）</summary>

- **Track A** 的終端機課程約 8–10 週。
- **Track B** 主線約 16–22 週。每週學 5–8 小時，通常要 5–7 個月。
- 全程有 10 個學習站，包含入門的 Stage 0、八個主題（Stage 1–8）和進階選讀的 Stage 7.5。

</details>

<a id="依你的身分繼續走"></a>
### 依工作或日常需要挑練習

寫文獻回顧時，可以請助手列出數字和出處，再自己對照原文。開完會，也可以請它把會議紀錄整理成待辦清單。

![你想先試哪件事？挑一個練習就好，不用等到 Stage 8。](resources/diagrams/branch-decision-tree.svg)

<div class="reader-route-table" role="region" tabindex="0" aria-label="你想先試哪件事？挑一個練習就好，不用等到 Stage 8。">
<table align="center">
<thead><tr><th scope="col">角色</th><th scope="col">第一個練習</th><th scope="col">做完檢查什麼？</th></tr></thead>
<tbody>
<tr><td>研究人員</td><td><a href="branches/for-researcher.md#-這條路幫你做什麼">核對文獻回顧裡的一個數字</a></td><td>原文的數字代表什麼？</td></tr>
<tr><td>開發者</td><td><a href="branches/for-developer.md#-第一個練習完成一次可回復的小改">改一句專案說明</a></td><td>只改了那一句嗎？</td></tr>
<tr><td>教師</td><td><a href="branches/for-teacher.md#-第一個練習做一份可檢查的課堂活動草稿">設計 15 分鐘的影子實驗</a></td><td>科學解釋正確嗎？</td></tr>
<tr><td>知識工作者</td><td><a href="branches/for-knowledge-worker.md#-第一個練習把會議紀錄變成可核對的行動表">從會議紀錄列出待辦事項</a></td><td>誰負責？何時完成？</td></tr>
<tr><td>日常使用者</td><td><a href="branches/for-everyday-users.md#-第一個練習把虛構訊息變成可核對的提醒">寫一則提醒草稿</a></td><td>有沒有猜測時間？</td></tr>
</tbody>
</table>
</div>

<a id="-怎麼學才不容易卡住"></a>
## <img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" alt=""> 怎麼學才不容易卡住？

1. **先看這一章要做什麼。** 看完範例，再讀核心詞和必讀資料。
2. **照著範例做一次。** 有程式的練習可以先跑離線測試。
3. **改一個地方再試。** 例如，在查天氣的練習裡，把台北換成高雄，看看程式查的是哪個城市。

<a id="-先收藏的學習入口"></a>
<a id="-常用學習資源"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> 常用學習資源

- 星星越多，越建議先讀。更多選擇見[完整資源清單](RESOURCES.md)。
- 要安裝終端機助手（CLI Agent），或透過[應用程式介面（API）](stages/00-foundations.md)向[大型語言模型（LLM）](stages/01-llm-basics.md)提問，請看[設定指南](resources/setup-guide.md)。

<div class="reader-reference-table" role="region" tabindex="0" aria-label="學習資源比較">
<table align="center">
  <thead><tr><th>用途</th><th>入口</th><th>什麼時候用？</th><th>重要性</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">開始</th><td><a href="resources/setup-guide.md">零基礎設定指南</a></td><td>第一次安裝工具</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="docs/HOW_TO_USE.md">如何使用這份教材</a></td><td>準備做第一個練習</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="PROGRESS.md">學習進度表</a></td><td>記下進度，找下一站</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">學習</th><td><a href="resources/glossary.md">核心名詞表</a></td><td>查不熟的名詞</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="examples/README.md">可執行範例入口</a></td><td>跑離線測試</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="resources/cookbook.md">實作 Cookbook</a></td><td>跟著範例做一個 Skill</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">查資料</th><td><a href="resources/README.md">資源工具櫃</a></td><td>按任務找指南或範例</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="RESOURCES.md">完整資源清單</a></td><td>找官方文件、課程和社群</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="resources/cli-agents-guide.md">CLI Agent 選擇指南</a></td><td>比較終端機工具</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="resources/courses.md">課程與認證地圖</a></td><td>找免費課程，分清完成證書、技能徽章與認證考試</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
</table>
</div>

### 認識這些 AI 工具與模型

<ul class="aaz-brand-links" role="list">
<li><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="resources/ui/brands/claude.svg" alt="" width="24" height="24"> <strong>Anthropic · Claude Code</strong></a> · 終端機程式助手。</li>
<li><a href="https://antigravity.google/"><img class="aaz-brand-icon" src="resources/ui/brands/antigravity.svg" alt="" width="24" height="24"> <strong>Google Antigravity</strong></a> · AI 程式工作環境。</li>
<li><a href="https://openai.com/codex/"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" src="resources/ui/brands/openai.svg" alt="" width="24" height="24"></picture> <strong>OpenAI</strong></a> · GPT 模型與 Codex。</li>
<li><a href="https://www.deepseek.com/"><img class="aaz-brand-icon" src="resources/ui/brands/deepseek.svg" alt="" width="24" height="24"> <strong>DeepSeek</strong></a> · 可用 API 呼叫的語言模型。</li>
<li><a href="https://hermes-agent.nousresearch.com/docs/"><img class="aaz-brand-icon" src="resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24"> <strong>Hermes Agent</strong></a> · 可在本機執行的 AI 助手。</li>
<li><a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="24" height="24" /> <strong>Meta Muse</strong></a> · 能連接不同 App 的個人助手。</li>
<li><a href="https://grok.com/product/bot"><img class="aaz-brand-icon" src="resources/ui/brands/grok-bot.png" alt="" width="24" height="24" /> <strong>Grok Bot</strong></a> · 可接手多步工作的 Agent。</li>
</ul>

<a id="-一起改進這張地圖"></a>
## <img class="course-symbol" src="resources/ui/course/integrate.webp" width="28" height="28" alt=""> 一起改進這張地圖

- 發現錯字、過時資訊或失效連結？可以先看[最近更新](CHANGELOG.md)，再[回報問題](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues)。
- 想推薦專案或教材，請說明它適合放在哪一章，讀者能跟著練習什麼。
- 想提交修改？先看[投稿指南](CONTRIBUTING.md)和[寫作規範](resources/style-guide.md)。

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/tools.webp" width="28" height="28" alt=""> 展開：完整貢獻方式與自動檢查</summary>

你可以修正文句、補翻譯，或參與[章節維護](CONTRIBUTORS.md)。推薦 GitHub 專案時，系統會檢查授權、封存狀態和最近更新。維護者會看它能幫讀者學到什麼，再決定是否收錄。

</details>

<a id="-重要啟發與相關專案"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> 重要啟發與相關專案

- [**Datawhale Hello-Agents**](https://github.com/datawhalechina/hello-agents) — 跟著章節做完整的 Agent 練習。
- [**Datawhale 社群**](https://github.com/datawhalechina) — 和其他讀者一起用中文學機器學習。
- [**liyupi/ai-guide**](https://github.com/liyupi/ai-guide) — 按主題找更多 AI 工具和學習資源。

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> 展開：貢獻者與引用格式</summary>

[![Contributors](https://contrib.rocks/image?repo=WenyuChiou/awesome-agentic-ai-zh)](https://github.com/WenyuChiou/awesome-agentic-ai-zh/graphs/contributors)

```bibtex
@misc{awesome_agentic_ai_zh_2026,
  title = {awesome-agentic-ai-zh: A Structured Learning Roadmap for Agentic AI},
  author = {Chiou, Wenyu},
  year = {2026},
  url = {https://github.com/WenyuChiou/awesome-agentic-ai-zh}
}
```

</details>

<a id="-支持與聯絡"></a>
## <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" alt=""> 支持與聯絡

這份學習地圖採 MIT 授權，會繼續免費公開。歡迎加 ⭐ Star，或開 Issue 回報教材問題。

[Buy Me a Coffee](https://buymeacoffee.com/wenyuchiou)（自願小額支持，不附帶回饋） · [企業贊助或有條件合作](mailto:wenyuchiou1234@gmail.com?subject=%E8%B4%8A%E5%8A%A9%E5%90%88%E4%BD%9C) · [贊助說明](resources/sponsorship.md)

[![Greptile: The War on Bugs](https://www.greptile.com/badge.svg)](https://www.greptile.com/?utm_source=oss_badge&utm_medium=readme&utm_campaign=greptile_for_open_source)

<a id="-star-歷史"></a>
## <img class="course-symbol" src="resources/ui/course/goal.webp" width="28" height="28" alt=""> Star 歷史

[![此專案的 GitHub Star 歷史圖](https://api.star-history.com/svg?repos=WenyuChiou/awesome-agentic-ai-zh&type=Date)](https://www.star-history.com/#WenyuChiou/awesome-agentic-ai-zh&Date)

## License

採用 MIT 授權，由 [@WenyuChiou](https://github.com/WenyuChiou) 維護。
