<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

<div align="center" markdown="1">

![路線 A 可直接用個人助手 App。終端機課程和路線 B 的開發課程從 Stage 0–2 開始，也可直接選角色練習。](resources/diagrams/banner.svg)

# awesome-agentic-ai-zh

**用好 AI 助手，或自己打造一個。**

[![License](https://img.shields.io/badge/license-MIT-blue?style=flat)](LICENSE)
[![繁中](https://img.shields.io/badge/語言-繁體中文-red?style=flat)](README.md)
[![简中](https://img.shields.io/badge/語言-简体中文-orange?style=flat)](README.zh-Hans.md)
[![EN](https://img.shields.io/badge/lang-English-blue?style=flat)](README.en.md)
![GitHub stars](https://img.shields.io/github/stars/WenyuChiou/awesome-agentic-ai-zh?style=flat&logo=github)
[![線上文件站](https://img.shields.io/badge/線上閱讀-立即開始-2ea44f?style=flat)](https://wenyuchiou.github.io/awesome-agentic-ai-zh/)

[![Star History 全球排名](https://api.star-history.com/badge?repo=WenyuChiou/awesome-agentic-ai-zh&type=rank)](https://www.star-history.com/wenyuchiou/awesome-agentic-ai-zh)

</div>

> <img class="course-symbol" src="resources/ui/course/interface.webp" width="28" height="28" alt=""> 手機閱讀請使用[線上文件站](https://wenyuchiou.github.io/awesome-agentic-ai-zh/)。

<a id="-這份地圖幫你做什麼"></a>
## <img class="course-symbol" src="resources/ui/course/goal.webp" width="28" height="28" alt=""> 這份地圖幫你做什麼？

**AI Agent**（AI 代理人）能依照你的目標，在你允許的範圍內，自己判斷下一步並採取行動。

學會**交代任務**、**核對結果**，讓 AI 分擔重複的工作。哪些事要先問過你，由你決定。

<a id="-現在就開始"></a>
## <img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" alt=""> 現在就開始

<div class="reader-route-table" role="region" tabindex="0" aria-label="你想做什麼？">
<table align="center">
<thead><tr><th scope="col" width="130">路線</th><th scope="col">第一步</th></tr></thead>
<tbody>
<tr><td><strong>A · 使用助手</strong></td><td>用 AI App <a href="branches/for-everyday-users.md#-第一個練習把虛構訊息變成可核對的提醒">把訊息整理成提醒草稿</a>，免寫程式。</td></tr>
<tr><td><strong>B · 打造助手</strong></td><td>到 <a href="stages/01-llm-basics.md">Stage 1</a>，寫程式向 AI 提問。</td></tr>
</tbody>
</table>
</div>

> **提醒寫對了嗎？** 「星期五前交」沒說幾點。檢查時間是否標為「待確認」，草稿是否還沒送出。 想有人帶著練？[讓 AI 幫你排學習計畫](resources/study-plan.md)。

- 連接行事曆前，[先看個人助手能讀什麼、改什麼](branches/for-everyday-users.md#agent-permissions)。
- 想用終端機改檔案？[到 A1 用命令列介面（CLI）改一行再還原](tracks/cli/A1-cli-intro.md)。
- 第一次寫程式？先看 [Stage 0](stages/00-foundations.md)，[用 Python 從公開 API 讀取資料](stages/00-foundations.md#first-local-exercise)。
- 要安裝 CLI Agent 或設定[大型語言模型（LLM）](stages/01-llm-basics.md) 的 API？看[設定指南](resources/setup-guide.md)。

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

- **用個人助手（Personal Agent）**，直接[依身分挑練習](#依你的身分繼續走)，免寫程式。
- **用終端機或自己開發**，先看 Stage 0–2。已有基礎？先做 Stage 0 自我檢查。

### 共用基礎：Stage 0–2

<div class="reader-route-table" role="region" tabindex="0" aria-label="共用基礎路線比較">
<table align="center">
<thead><tr><th scope="col" width="260">Stage</th><th scope="col">想解決什麼？</th><th scope="col">你會做什麼？</th></tr></thead>
<tbody>
<tr><td><strong>0</strong> · <a href="stages/00-foundations.md">基礎準備</a></td><td>這個 GitHub 帳號有幾位追蹤者？</td><td>用 Python 讀取 JSON（JavaScript Object Notation）資料，再用 Git 保存程式</td></tr>
<tr><td><strong>1</strong> · <a href="stages/01-llm-basics.md">LLM 基礎</a></td><td>模型怎麼回答問題？</td><td>選本機或雲端模型，用程式問它一個問題</td></tr>
<tr><td><strong>2</strong> · <a href="stages/02-prompt-engineering.md">Prompt 設計</a></td><td>給範例，答案會更準嗎？</td><td>用同一題比較有無範例的回答，再試試分步推理 CoT（Chain-of-Thought）</td></tr>
</tbody>
</table>
</div>

<a id="track-a使用-cli-agent-把工作做完"></a>
### Track A：使用現成的 Agent

在 App 裡寫好提醒、核對原文，就完成了。想讓助手幫你改專案檔案，再從 A1 開始。

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track A 路線比較">
<table align="center">
<thead><tr><th scope="col" width="260">順序</th><th scope="col">想解決什麼？</th><th scope="col">你會做什麼？</th></tr></thead>
<tbody>
<tr><td><strong>A1</strong> · <a href="tracks/cli/A1-cli-intro.md">選一個 CLI Agent</a></td><td>第一次能放心讓它改檔嗎？</td><td>讓它先讀檔，再改一行，確認能還原</td></tr>
<tr><td><strong>A2</strong> · <a href="tracks/cli/A2-cli-workflow.md">建立可重複流程</a></td><td>每次都要重說規則嗎？</td><td>把規則寫進專案，換個任務再試一次</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.md">Claude Code 生態</a></td><td>怎麼讓它照步驟做？</td><td>像寫食譜一樣，把步驟寫成 <strong>Skill</strong>。先讀 5.1–5.4，5.5–5.8 選讀</td></tr>
<tr><td><strong>A3</strong> · <a href="tracks/cli/A3-cli-production.md">接進真實工作</a></td><td>怎麼讓它只看不改？</td><td>只給讀取權限，查看它做了哪些檢查</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.md">Agent 操作介面</a></td><td>怎麼讓它用瀏覽器？</td><td>請它開啟指定的示範頁，核對網址</td></tr>
</tbody>
</table>
</div>

### Track B：從零打造 Agent

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track B 路線比較">
<table align="center">
<thead><tr><th scope="col">順序</th><th scope="col">想解決什麼？</th><th scope="col">你會做什麼？</th></tr></thead>
<tbody>
<tr><td><strong>3</strong> · <a href="stages/03-tool-use-and-hello-agent.md">工具使用與第一個 Agent Loop</a></td><td>台北現在幾度？</td><td>讓程式先檢查城市名稱，再查天氣。限制查詢次數</td></tr>
<tr><td><strong>4</strong> · <a href="stages/04-agent-frameworks.md">Workflow Graph 與 Agent 框架</a></td><td>寫草稿前要先查資料嗎？</td><td>畫出「先查再寫」和「直接寫」兩條路，再用框架實作。兩條路都要等人確認</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.md">Claude Code 生態</a></td><td>怎麼接上自己的工具？</td><td>用 <strong>MCP</strong> 連接工具，限制它能做的事</td></tr>
<tr><td><strong>6</strong> · <a href="stages/06-memory-rag.md">記憶與文件檢索</a></td><td>怎麼讓回答有根據？</td><td>先找文件，再根據內容回答。這叫 <strong>RAG</strong>（Retrieval-Augmented Generation）</td></tr>
<tr><td><strong>7</strong> · <a href="stages/07-multi-agent-production.md">Agent 上線工程：可測、可看、可停、可恢復</a></td><td>摘要可以直接寄出嗎？</td><td>檢查內容（<strong>Eval</strong>），等人批准才寄出。中斷後能接著做</td></tr>
<tr><td><strong>7.5</strong> · <a href="stages/07.5-advanced-agentic-concepts.md">進階設計</a></td><td>多加一道檢查有用嗎？</td><td>用同一批案例，比較加上檢查前後的錯誤</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.md">Agent 操作介面</a></td><td>怎麼避免點錯按鈕？</td><td>讓程式先核對網頁和動作，符合規則才執行</td></tr>
</tbody>
</table>
</div>

**什麼時候能開始做[結業專題（Capstone）](CAPSTONE.md)？**　[記錄學習進度](PROGRESS.md)

- **Track A** 的終端機專題，通過共用基礎、A1、A2、Stage 5 核心和 A3 的自我檢查就可以。建議接著學 Stage 8。
- **Track B** 平常可以跳過 Stage 7.5。要做結業專題，則要通過 Stage 0–8 各站的自我檢查，包含 Stage 7.5。

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" alt=""> 用「查天氣」看懂各章的名詞</summary>

- Stage 2 · 「查台北氣溫，用攝氏回答」就是工作說明（**Prompt**）。不給範例、給一個、給幾個，分別叫 Zero-Shot、One-Shot、Few-Shot。
- Stage 3 · 查一次、看結果，再決定要不要繼續。這是 **Agent Loop**。
- Stage 4 先看懂 **Workflow Graph**，再用 framework 把它做出來。框架照圖走，有寫城市就查，沒寫就先問。
- Stage 5 · 可用的工具和必須遵守的規則，都是執行環境（**Harness**）的一部分。
- Stage 6 · 選出這次要給模型的資料，叫 **Context Engineering**。長期記憶（long-term memory）可以保存你偏好的單位。替文件片段補上地名再建立索引，是情境檢索（contextual retrieval）的一種做法。
- Stage 7 · 寄出天氣通知前，先等人確認（Human-in-the-loop）。
- Stage 7.5 · 可以先規劃、執行、回看結果（Plan–Act–Reflect，簡稱 PAR loop），也可以請另一個 Agent 按標準評分（agent-as-judge）。

查一次天氣，就能用上 Prompt、Context、Harness、Loop 和 Graph。它們可以互相配合，並不是五層固定的架構。
</details>

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/workflow.webp" width="28" height="28" alt=""> 查看時間估算（安排參考，不是截止日期）</summary>

- **Track A** 的終端機課程約 8–10 週。
- **Track B** 主線約 16–22 週。每週學 5–8 小時，通常要 5–7 個月。

全圖共 10 個學習站（8 個主題 Stage + Stage 0 準備關 + Stage 7.5 進階閱讀站）。

</details>

### 依你的身分繼續走

![你想先試哪件事？挑一個練習就好，不用等到 Stage 8。](resources/diagrams/branch-decision-tree.svg)

<div class="reader-route-table" role="region" tabindex="0" aria-label="你想先試哪件事？挑一個練習就好，不用等到 Stage 8。">
<table align="center">
<thead><tr><th scope="col">角色</th><th scope="col">第一個練習</th><th scope="col">做完檢查什麼？</th></tr></thead>
<tbody>
<tr><td>研究人員</td><td><a href="branches/for-researcher.md#-這條路幫你做什麼">核對文獻回顧中的一句話</a></td><td>這個數字在算什麼？</td></tr>
<tr><td>開發者</td><td><a href="branches/for-developer.md#-第一個練習完成一次可回復的小改">改一句專案說明</a></td><td>只改了那一句嗎？</td></tr>
<tr><td>教師</td><td><a href="branches/for-teacher.md#-第一個練習做一份可檢查的課堂活動草稿">設計 15 分鐘的影子實驗</a></td><td>科學解釋正確嗎？</td></tr>
<tr><td>知識工作者</td><td><a href="branches/for-knowledge-worker.md#-第一個練習把會議紀錄變成可核對的行動表">從會議紀錄列出待辦事項</a></td><td>誰負責？何時完成？</td></tr>
<tr><td>日常使用者</td><td><a href="branches/for-everyday-users.md#-第一個練習把虛構訊息變成可核對的提醒">寫一則提醒草稿</a></td><td>有沒有猜測時間？</td></tr>
</tbody>
</table>
</div>

<a id="-怎麼學才不容易卡住"></a>
## <img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" alt=""> 怎麼學才不容易卡住？

1. **先看目標**。弄清楚要做出什麼，再看核心詞和必讀資料。
2. **跑一次**。有程式的練習，直接複製指令跑離線測試。
3. **只改一處再試**。比較兩次結果，對照完成條件再往下走。

<a id="-先收藏的學習入口"></a>
<a id="-常用學習資源"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> 常用學習資源

星星越多，越建議先看。更多教材見[完整資源清單](RESOURCES.md)。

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
    <tr><td><a href="resources/courses.md">課程與認證地圖</a></td><td>分清完成證書、技能徽章與認證考試</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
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
<li><a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="24" height="24" /> <strong>Meta Muse</strong></a> · 跨應用程式做事的個人 Agent。</li>
<li><a href="https://grok.com/product/bot"><img class="aaz-brand-icon" src="resources/ui/brands/grok-bot.png" alt="" width="24" height="24" /> <strong>Grok Bot</strong></a> · 可接手多步工作的 Agent。</li>
</ul>

<a id="-一起改進這張地圖"></a>
## <img class="course-symbol" src="resources/ui/course/integrate.webp" width="28" height="28" alt=""> 一起改進這張地圖

- 內容錯誤、失效連結或過時資訊：請開 [Issue](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues)。
- 想補一個專案或學習資源：請附上「它教哪個 Stage 的什麼」。
- 準備送 PR：先看 [CONTRIBUTING.md](CONTRIBUTING.md) 與[寫作規範](resources/style-guide.md)。
- 最近更新內容：查看 [CHANGELOG.md](CHANGELOG.md)。

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/tools.webp" width="28" height="28" alt=""> 展開：完整貢獻方式與自動檢查</summary>

你可以修正文字、補三語鏡像、回報缺少的主題，或長期維護一個 Stage／角色路線。新增 GitHub 專案連結時，自動檢查會協助查看封存狀態、License 與最近更新；是否收錄仍由 maintainer 依學習價值判斷。

完整角色與規則見 [CONTRIBUTORS.md](CONTRIBUTORS.md)。

</details>

<a id="-重要啟發與相關專案"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> 重要啟發與相關專案

- [**Datawhale Hello-Agents**](https://github.com/datawhalechina/hello-agents) — 適合需要完整章節與深度實作的讀者。
- [**Datawhale 社群**](https://github.com/datawhalechina) — 中文機器學習共學社群，提供許多可靠的學習入口。
- [**liyupi/ai-guide**](https://github.com/liyupi/ai-guide) — 偏向廣度資源庫；本 repo 則負責安排學習順序。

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

MIT。Maintained by [@WenyuChiou](https://github.com/WenyuChiou)。
