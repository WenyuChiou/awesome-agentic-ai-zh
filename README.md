<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

<div align="center" markdown="1">

![先讀共用基礎 Stage 0–3，再選 A 直接用助手、B 開發寫程式，或 C 自己建流程。B 和 C 中間共用一段，三條路線最後匯集到共用選修。也能直接挑選角色練習。](resources/diagrams/banner.svg)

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

每章先用白話解釋一個觀念，再帶你動手練習。你可以從使用現成的 **AI Agent** 開始，也可以一步步學會自己做。

這裡也整理了[**開源專案**](stages/04-agent-frameworks.md#-精選-projects)和[**免費課程**](resources/courses.md)，讓你參考別人的做法，解決工作或生活中遇到的問題。

## <img class="course-symbol" src="resources/ui/course/model.webp" width="28" height="28" alt=""> 什麼是 AI Agent？

**AI Agent**（AI 代理人）是能一步步幫你完成任務的 AI 助手。你說明目標，它會判斷下一步，需要時會用工具。看過結果，再決定要繼續、換個做法，還是停下來問你。

下雨了，你想把逛公園改成逛博物館。助手可以查哪幾間有開、票價多少。就算有購票權限，也得先問你要不要買票。

<a id="-現在就開始"></a>
## <img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" alt=""> 我該從哪裡開始？
**第一次接觸？** 先讀 [Stage 0](stages/00-foundations.md)，認識 AI 代理人和常見用途。用手機就能練習。

<div class="reader-route-table" role="region" tabindex="0" aria-label="你的選擇">
<table align="center">
<thead><tr><th scope="col" width="31%">我想…</th><th scope="col">從這裡開始</th></tr></thead>
<tbody>
<tr><td><strong>A · 直接用 AI Agent</strong></td><td>用 <a href="https://muse.ai/">Meta Muse</a> 這類 App <a href="branches/for-everyday-users.md#-第一個練習把虛構訊息變成可核對的提醒">把一則訊息整理成提醒草稿</a>，免寫程式。</td></tr>
<tr><td><strong>B · 開發或寫程式</strong></td><td>請 <strong>Coding agent</strong> 在你的資料夾裡改檔案。先<a href="tracks/cli/A1-cli-intro.md">改一行，再還原</a>。</td></tr>
<tr><td><strong>C · 自己建一套 Agentic Workflow</strong></td><td>想自己設計工作流程？從 <a href="stages/03-tool-use-and-hello-agent.md">C1 的模擬天氣工具</a> 開始。第一次寫程式，先看<a href="resources/first-python.md#developer-tools">開發前準備</a>。</td></tr>
</tbody>
</table>
</div>

<a id="從-stage-0-到-stage-8另有-stage-75-閱讀站"></a>
<a id="-課程地圖"></a>
## <img class="course-symbol" src="resources/ui/course/branches.webp" width="28" height="28" alt=""> 課程地圖
三條路線都會用到前面四章。熟悉的部分可以跳過，也可以[按情境挑練習](#依工作或日常需要挑練習)，或[安排學習計畫](resources/study-plan.md)。

### 共用基礎：Stage 0–3

<div class="reader-route-table" role="region" tabindex="0" aria-label="共用基礎路線比較">
<table align="center">
<thead><tr><th scope="col" width="31%">章節</th><th scope="col">這章學什麼</th></tr></thead>
<tbody>
<tr><td><strong>0</strong> · <a href="stages/00-foundations.md">認識 AI 代理人</a></td><td><strong>個人 AI 代理人也是 AI Agent 嗎？</strong><br>看看它怎麼改行程，什麼事該先問你。</td></tr>
<tr><td><strong>1</strong> · <a href="stages/01-llm-basics.md">認識語言模型</a></td><td><strong>AI 代理人的「大腦」是什麼？</strong><br>看語言模型怎麼回答，哪些資訊得另外查。</td></tr>
<tr><td><strong>2</strong> · <a href="stages/02-prompt-engineering.md">提示詞設計</a></td><td><strong>怎麼說，助手才知道我要什麼？</strong><br>用東京行程練習寫提示詞，檢查每天安排得會不會太趕。</td></tr>
<tr><td><strong>3</strong> · <a href="stages/tools-and-skills.md">工具、連接、技能與記憶</a></td><td><strong>助手怎麼知道家裡還有沒有蛋？</strong><br>用煮晚餐認識工具、<strong>MCP</strong>、<strong>Skill</strong> 和<strong>記憶</strong>，再用步驟卡檢查買菜清單。</td></tr>
</tbody>
</table>
</div>

[試一次餐費報帳](stages/00-foundations.md#expense-practice)　用三筆餐費，請助手分開算出花了多少、能報多少。

<a id="track-a使用現成的-agent"></a>
<a id="track-a直接使用-ai-agent"></a>
### 路線 A：直接使用 AI Agent
用手機或網頁就能做，不用學終端機。

<div class="reader-route-table" role="region" tabindex="0" aria-label="路線 A 各章比較">
<table align="center">
<thead><tr><th scope="col" width="31%">練習</th><th scope="col">這一站學什麼</th></tr></thead>
<tbody>
<tr><td><strong>A1</strong> · <a href="branches/for-everyday-users.md#reminder-practice">交代事情</a></td><td><strong>朋友沒說幾點，助手會自己猜嗎？</strong><br>核對提醒草稿，看時間有沒有標成「待確認」，再確認訊息還沒送出。</td></tr>
<tr><td><strong>A2</strong> · <a href="branches/for-everyday-users.md#agent-permissions">連接與權限</a></td><td><strong>助手想看行事曆，該讓它做什麼？</strong><br>替兩個人找聚餐時間，看懂哪些權限用不到。</td></tr>
<tr><td><strong>A3</strong> · <a href="branches/for-everyday-users.md#make-a-skill">做成 Skill</a></td><td><strong>每次約飯，都要從頭講一遍嗎？</strong><br>把約飯的步驟存成 Skill，換人換時間再試四次。</td></tr>
<tr><td><strong>A4</strong> · <a href="branches/for-everyday-users.md#build-a-workflow">串成流程</a></td><td><strong>約一次聚餐，怎麼從頭接到尾？</strong><br>把讀訊息、找時段、寫邀請和設提醒接起來，該問你時會停。</td></tr>
<tr><td><strong>選修</strong> · <a href="stages/08-agent-interfaces.md">操作網頁</a></td><td><strong>只想查上課時間，助手該按「立即報名」嗎？</strong><br>手機就能試開頭的公告練習。</td></tr>
</tbody>
</table>
</div>

<a id="track-a使用-cli-agent-把工作做完"></a>
<a id="track-b用-coding-agent-開發"></a>
### 路線 B：用 Coding agent 開發
**Coding agent** 是能讀檔、改檔、執行指令的助手。到 [B1](tracks/cli/A1-cli-intro.md) 試改一行，桌面程式或編輯器都能練。你也可以在終端機打指令，這種操作方式叫命令列介面（Command-Line Interface，CLI）。

<div class="reader-route-table" role="region" tabindex="0" aria-label="路線 B 各章比較">
<table align="center">
<thead><tr><th scope="col" width="31%">章節</th><th scope="col">這章學什麼</th></tr></thead>
<tbody>
<tr><td><strong>B1</strong> · <a href="tracks/cli/A1-cli-intro.md">改一行，再還原</a></td><td><strong>照著說明打指令，怎麼找不到檔案？</strong><br>讓助手進資料夾找原因，只改一行，再練習還原。</td></tr>
<tr><td><strong>B2</strong> · <a href="tracks/cli/code-and-test.md">改程式</a></td><td><strong>改完程式，怎麼知道沒弄壞？</strong><br>買菜清單漏了過期的蛋。請助手修好，用測試和 Git 自己驗收。</td></tr>
<tr><td><strong>B3</strong> · <a href="tracks/cli/A2-cli-workflow.md">存規則</a></td><td><strong>每次都要重講一次嗎？</strong><br>把「改完跑測試」存成規則，開新對話它還記得。再把分享前檢查做成<strong>技能（Skill）</strong>。</td></tr>
<tr><td><strong>B4</strong> · <a href="stages/05-claude-code-ecosystem.md">接工具</a></td><td><strong>食譜放在別的資料夾，助手讀得到嗎？</strong><br>用模型上下文協定（Model Context Protocol，<strong>MCP</strong>）接上食譜，只開放讀取，再確認它讀不到旁邊的日記。</td></tr>
<tr><td><strong>B、C 共用</strong> · <a href="stages/harness-and-loop.md">邊界、Harness、Loop</a></td><td><strong>哪些事它可以自己做，哪些要先問我？</strong><br>路線 B 改助手現成的設定。</td></tr>
<tr><td><strong>B5</strong> · <a href="tracks/cli/A3-cli-production.md">跑完整流程</a></td><td><strong>從一句話的需求，怎麼走到新版本？</strong><br>先看計畫，再讓助手改。上傳後由 GitHub 再測一次，最後由你決定要不要合併。</td></tr>
<tr><td><strong>選修</strong> · <a href="stages/08-agent-interfaces.md">操作網頁</a></td><td><strong>怎麼知道助手開對網頁了？</strong><br>對照網址、畫面和操作紀錄。</td></tr>
</tbody>
</table>
</div>

<a id="track-b從零打造-agent"></a>
<a id="track-c自己建一套-agentic-workflow"></a>
### 路線 C：自己建一套 Agentic Workflow
先查氣溫，再寫通知，等你確認後才寄出。這一連串步驟就是**工作流程（Workflow）**。路線 C 會帶你用程式把它們接起來。

[開發前準備](resources/first-python.md#developer-tools)　先[用 Python 跑一次範例](resources/first-python.md#first-local-exercise)。你會讀取一份用欄位和值整理的 JSON（JavaScript Object Notation）資料，再用 Git 保存版本。會了就直接看 C1。

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" alt=""> 展開：下載到本機</summary>

```powershell
git clone https://github.com/WenyuChiou/awesome-agentic-ai-zh.git
cd awesome-agentic-ai-zh
```

</details>

<div class="reader-route-table" role="region" tabindex="0" aria-label="路線 C 各章比較">
<table align="center">
<thead><tr><th scope="col" width="31%">章節</th><th scope="col">這章學什麼</th></tr></thead>
<tbody>
<tr><td><strong>C1</strong> · <a href="stages/03-tool-use-and-hello-agent.md">工具與迴圈</a></td><td><strong>助手怎麼查到台北的氣溫？</strong><br>先檢查城市和單位。練習工具固定回傳 26°C，方便核對，查即時氣溫才需要接天氣資料。</td></tr>
<tr><td><strong>C2</strong> · <a href="stages/06-memory-rag.md">記憶與查資料</a></td><td><strong>開館時間和我的偏好，哪個要重新查？</strong><br>先查公告再回答，這叫檢索增強生成 <strong>RAG</strong>（Retrieval-Augmented Generation）。偏好經同意後才記住。</td></tr>
<tr><td><strong>C3</strong> · <a href="stages/04-agent-frameworks.md">排流程</a></td><td><strong>寫簡介前一定要查資料嗎？</strong><br>畫出「先查再寫」和「直接寫」兩條路。兩條路都要等人確認。</td></tr>
<tr><td><strong>B、C 共用</strong> · <a href="stages/harness-and-loop.md">邊界、Harness、Loop</a></td><td><strong>助手一直重試，什麼時候該停？</strong><br>路線 C 自己寫這些規則。</td></tr>
<tr><td><strong>C4</strong> · <a href="stages/07-multi-agent-production.md">上線</a></td><td><strong>改了一版，怎麼知道有變好？</strong><br>用評測（Evaluation，<strong>Eval</strong>）找出哪裡錯。中斷後再試，也不會重複寄信。</td></tr>
<tr><td><strong>選修</strong> · <a href="stages/08-agent-interfaces.md">操作網頁與電腦</a></td><td><strong>只想查時間，怎麼避免誤按報名？</strong><br>限制可操作的頁面和按鈕，從紀錄確認助手做了什麼。</td></tr>
</tbody>
</table>
</div>

<a id="bc-shared"></a>
### B、C 共用：設邊界、調 Harness、跑 Loop
做完 B4 或 C3，兩條路線都到[這一頁](stages/harness-and-loop.md)會合。**路線 B 調整現成的設定，路線 C 自己寫。**

<div class="reader-route-table" role="region" tabindex="0" aria-label="B、C 共用觀念">
<table align="center">
<thead><tr><th scope="col" width="31%">觀念</th><th scope="col">這一段學什麼</th></tr></thead>
<tbody>
<tr><td><a href="stages/harness-and-loop.md#boundaries">設邊界</a></td><td><strong>它想刪檔案，會先問我嗎？</strong><br>先把事情分成「自己做、先問我、不能做」，再試一次擋不擋得住。</td></tr>
<tr><td><a href="stages/harness-and-loop.md#harness">調 Harness</a></td><td><strong>怎麼讓檢查每次都跑，不靠它記得？</strong><br>規則、工具、權限和檢查，合起來叫 <strong>Harness</strong>。這裡加一道存檔前檢查。</td></tr>
<tr><td><a href="stages/harness-and-loop.md#loop">跑 Loop</a></td><td><strong>沒做好，要讓它再試幾次？</strong><br>做完先檢查，不對就改，最多試三次就停下來。</td></tr>
<tr><td><strong>選修</strong> · <a href="stages/07.5-advanced-agentic-concepts.md">進階設計</a></td><td><strong>多一道檢查值得嗎？</strong><br>用同一組題目比較改動前後的錯誤、花費和時間。</td></tr>
</tbody>
</table>
</div>

**什麼時候能開始做[結業專題（Capstone）](CAPSTONE.md)？**　[記錄學習進度](PROGRESS.md)

- **路線 A** 核對過一則提醒草稿，就能[整理報價和週報](CAPSTONE.md#track-a-project)。
- **路線 B** 完成 Stage 0–3、B1–B5 和 B、C 共用，就能做同一個專題。想讓助手操作網頁，建議接著學[操作網頁](stages/08-agent-interfaces.md)（選修）。
- **路線 C** 通過 Stage 0–3、C1–C4 和 B、C 共用的自我檢查，就能[做一個比價工具](CAPSTONE.md#track-b-project)。想把自己的工具接給別的助手，試試 [C1 的練習 7](stages/03-tool-use-and-hello-agent.md#weather-mcp)（選做）。想請另一個助手分工查資料，看 [B4 的 5.5](stages/05-claude-code-ecosystem.md#track-b-start)（選修）。進階設計和操作網頁也是選修。

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" alt=""> 用「查天氣」看懂各章的名詞</summary>

- Stage 2 · 「查台北氣溫，用攝氏回答」就是工作說明（**Prompt**）。不給範例、給一個、給幾個，分別叫 Zero-Shot、One-Shot、Few-Shot。
- C1 · 查一次、看結果，再決定要不要繼續。這是 **Agent Loop**。
- C3 · 先畫工作流程圖（**Workflow Graph**），再用框架實作。知道城市就查天氣，沒寫城市就先問。
- B、C 共用 · 可用的工具和必須遵守的規則，都是執行環境（**Harness**）的一部分。
- C2 · 選出這次要給模型的資料，叫 **Context Engineering**。長期記憶（long-term memory）可以保存你偏好的單位。替文件片段補上地名再建立索引，是情境檢索（contextual retrieval）的一種做法。
- C4 · 寄出天氣通知前，先等人確認（Human-in-the-loop）。
- 進階設計 · 可以先規劃、執行、回看結果（Plan–Act–Reflect，簡稱 PAR loop），也可以請另一個 Agent 按標準評分（agent-as-judge）。

查一次天氣，就能同時用到 Prompt、Context、Harness、Loop 和 Graph。它們各有用途，並不是五層固定的架構。
</details>

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/workflow.webp" width="28" height="28" alt=""> 查看時間估算（安排參考，不是截止日期）</summary>

下面的時間都包含共用基礎（約 1 週）。

- **路線 A** 約 2 週。
- **路線 B** 約 8–10 週。
- **路線 C** 主線約 16–22 週。每週學 5–8 小時，通常要 5–7 個月。
- 先學共用的 Stage 0–3，再走一條路線。A 有四站。B 有五站、C 有四站，中間一起學邊界、Harness 和 Loop。操作網頁和進階設計是選修。

</details>

<a id="依你的身分繼續走"></a>
### 依工作或日常需要挑練習
![你想先試哪件事？挑一個練習就好，不用等到最後一章。](resources/diagrams/branch-decision-tree.svg)

<div class="reader-route-table" role="region" tabindex="0" aria-label="你想先試哪件事？挑一個練習就好，不用等到最後一章。">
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
## <img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" alt=""> 讓 AI 陪你學習
先看學習目標，跟著範例做一次。接著只改一個地方再試，看看結果有什麼不同。<br>
遇到不懂的詞，可以把原文和這段話一起貼給助手。

```text
請用日常生活的例子解釋這一段。
一次只講一個名詞，再問我一個問題。
等我回答後，對照原文告訴我哪裡理解錯了。
```

下次想接著練，記得把這次的問題和答案存下來。

<a id="-先收藏的學習入口"></a>
<a id="-常用學習資源"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> 常用學習資源
- 星星越多，越建議先讀。更多選擇見[完整資源清單](RESOURCES.md)。
- 要安裝終端機助手（CLI Agent），或透過[應用程式介面（API）](resources/first-python.md)向[大型語言模型（LLM）](stages/01-llm-basics.md)提問，請看[設定指南](resources/setup-guide.md)。

<div class="reader-reference-table" role="region" tabindex="0" aria-label="學習資源比較">
<table align="center">
  <thead><tr><th>用途</th><th>入口</th><th>什麼時候用？</th><th>重要性</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">開始</th><td><a href="resources/setup-guide.md">零基礎設定指南</a></td><td>第一次安裝工具</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="docs/HOW_TO_USE.md">如何使用這份教材</a></td><td>準備做第一個練習</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="PROGRESS.md">學習進度表</a></td><td>記下進度，找下一站</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">學習</th><td><a href="resources/glossary.md">核心名詞表</a></td><td>查名詞，例如思維鏈 Chain-of-Thought（CoT）</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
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
- [**ai-guide**](https://github.com/liyupi/ai-guide) — 按主題找更多 AI 工具和學習資源。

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
