<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

<div align="center" markdown="1">

![先讀共用基礎 Stage 0–3，再選 A 用 Personal Agent、B 用 Coding Agent，或 C 自己做 Agent。B 和 C 中間共用一段，三條路線最後匯集到共用選修。也能直接挑選角色練習。](resources/diagrams/banner.svg)

# awesome-agentic-ai-zh

**一張引導初學者從零到一學習 AI Agent 的地圖。**

[![License](https://img.shields.io/badge/license-MIT-blue?style=flat)](LICENSE)
[![繁中](https://img.shields.io/badge/語言-繁體中文-red?style=flat)](README.md) [![简中](https://img.shields.io/badge/语言-简体中文-orange?style=flat)](README.zh-Hans.md) [![EN](https://img.shields.io/badge/lang-English-blue?style=flat)](README.en.md)
![GitHub stars](https://img.shields.io/github/stars/WenyuChiou/awesome-agentic-ai-zh?style=flat&logo=github)
[![線上文件站](https://img.shields.io/badge/線上閱讀-立即開始-2ea44f?style=flat)](https://wenyuchiou.github.io/awesome-agentic-ai-zh/)

[![Star History 全球排名](https://api.star-history.com/badge?repo=WenyuChiou/awesome-agentic-ai-zh&type=rank)](https://www.star-history.com/wenyuchiou/awesome-agentic-ai-zh)

</div>

> <img class="course-symbol" src="resources/ui/course/interface.webp" width="28" height="28" align="absmiddle" alt=""> **想一章一章讀？** 打開[線上文件站](https://wenyuchiou.github.io/awesome-agentic-ai-zh/)，手機也好讀。<br>
> <img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> **想直接看程式？** 從[可執行範例](examples/README.md#first-run)開始，先跑免費的離線測試。

<a id="-這份地圖幫你做什麼"></a><a id="這份地圖幫你做什麼"></a>
<a id="-這份地圖怎麼用"></a>
## <img class="course-symbol" src="resources/ui/course/goal.webp" width="28" height="28" align="absmiddle" alt=""> 這份地圖能幫你什麼？

不管想用現成的 **AI Agent**、用 **Coding Agent** 改專案，還是自己寫一套流程，都能找到白話解說、第一個練習和下一步。

這裡也整理了[**開源專案**](stages/04-agent-frameworks.md#-精選-projects)和[**免費課程**](resources/courses.md)，讓你參考別人的做法，解決工作或生活中遇到的問題。

## <img class="course-symbol" src="resources/ui/course/model.webp" width="28" height="28" align="absmiddle" alt=""> 什麼是 AI Agent？

**AI Agent**（AI 代理人）是能一步步幫你完成任務的 AI 助手。你說明目標，它會判斷下一步，需要時會用工具。看過結果，再決定要繼續、換個做法，還是停下來問你。

下雨了，你想把逛公園改成逛博物館。助手可以查哪幾間有開、票價多少。就算有購票權限，也得先問你要不要買票。

<a id="-現在就開始"></a>
## <img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" align="absmiddle" alt=""> 我該從哪裡開始？
**第一次接觸？** 從 [Stage 0](stages/00-foundations.md) 認識 AI 代理人。拿起手機，試試看助手能不能算對三餐的報帳金額。

<div class="reader-route-table" role="region" tabindex="0" aria-label="你的選擇">
<table align="center">
<thead><tr><th scope="col" width="31%">我想…</th><th scope="col">從這裡開始</th></tr></thead>
<tbody>
<tr><td nowrap><img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> <strong>A<br>用 Personal Agent</strong></td><td>現成的個人助手，例如 <a href="https://muse.ai/"><img src="resources/ui/brands/muse.webp" alt="" width="20" align="absmiddle"> Meta Muse</a> 這類 App。先<a href="branches/for-everyday-users.md#reminder-practice">讀一封改期信</a>，免寫程式。</td></tr>
<tr><td><img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B<br>用 Coding Agent</strong></td><td>和 Claude Code、Codex 等助手一起<a href="tracks/cli/A1-cli-intro.md">做一個約飯小網頁</a>，不用先會寫程式。</td></tr>
<tr><td><img class="course-symbol" src="resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""> <strong>C<br>自己做 Agent</strong></td><td>自己寫程式，把步驟接成 <strong>Agentic Workflow</strong>（工作流程）。先到 C1 做一個<a href="stages/03-tool-use-and-hello-agent.md">會回答「台北幾度」的小工具</a>。第一次寫程式，先看<a href="resources/first-python.md#developer-tools">開發前準備</a>。</td></tr>
</tbody>
</table>
</div>

<a id="從-stage-0-到-stage-8另有-stage-75-閱讀站"></a>
<a id="-課程地圖"></a>
## <img class="course-symbol" src="resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> 課程地圖
三條路線都會用到前面四章。熟悉的部分可以跳過，也可以[按情境挑練習](#依工作或日常需要挑練習)，或[請 AI 陪你練](resources/study-plan.md)。

<a id="共用基礎stage-02"></a>**要花多久？** 每週學 5–8 小時，**路線 A 約 2 週、B 約 8–10 週、C 約 16–22 週**，包含共用基礎、閱讀，以及換成自己的例子再做一次。各章寫的分鐘數，只算跟著做一遍。

### 共用基礎：Stage 0–3
[試一次餐費報帳](stages/00-foundations.md#expense-practice)　用三筆餐費，請助手分開算出花了多少、能報多少。

<div class="reader-route-table" role="region" tabindex="0" aria-label="共用基礎各章">
<table align="center">
<thead><tr><th scope="col" width="31%">章節</th><th scope="col">這章學什麼</th></tr></thead>
<tbody>
<tr><td nowrap><a href="stages/00-foundations.md"><img class="course-symbol" src="resources/ui/course/setup.webp" width="28" height="28" align="absmiddle" alt=""> <strong>0</strong><br>認識 AI 代理人</a></td><td><strong>個人助手也算 AI&nbsp;Agent&nbsp;嗎？</strong><br>看看它怎麼改行程，什麼事該先問你。</td></tr>
<tr><td><a href="stages/01-llm-basics.md"><img class="course-symbol" src="resources/ui/course/model.webp" width="28" height="28" align="absmiddle" alt=""> <strong>1</strong><br>認識語言模型</a></td><td><strong>AI 代理人的「大腦」是&#8288;什&#8288;麼？</strong><br>看語言模型怎麼回答，哪些資訊得另外查。</td></tr>
<tr><td><a href="stages/02-prompt-engineering.md"><img class="course-symbol" src="resources/ui/course/prompt.webp" width="28" height="28" align="absmiddle" alt=""> <strong>2</strong><br>提示詞設計</a></td><td><strong>怎麼說，助手才知道我&#8288;要&#8288;什&#8288;麼？</strong><br>用東京行程練習寫提示詞，檢查每天安排得會&#8288;不&#8288;會&#8288;太&#8288;趕。</td></tr>
<tr><td><a href="stages/tools-and-skills.md"><img class="course-symbol" src="resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""> <strong>3</strong><br>工具、連接、技能與記憶</a></td><td><strong>助手怎麼知道家裡還&#8288;有&#8288;沒&#8288;有&#8288;蛋？</strong><br>用煮晚餐認識工具、連接、<strong>Skill</strong> 和<strong>記憶</strong>，再照步驟檢查買菜清單。</td></tr>
</tbody>
</table>
</div>

<a id="track-a使用現成的-agent"></a><a id="track-a直接使用-ai-agent"></a><a id="-路線-a直接用-ai-agent"></a>
### <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> 路線 A：用 Personal Agent
**Personal Agent** 是現成的個人助手，例如 Meta Muse、<a href="https://grok.com/product/bot"><img src="resources/ui/brands/grok-bot.png" alt="" width="20" align="absmiddle"> Grok Bot</a>。用 ChatGPT 這類聊天 App 也能練。手機或網頁就能做，不用學終端機。

<details class="readme-fold" markdown="1">
<summary>看 A1–A4 各站學什麼</summary>

<div class="reader-route-table" role="region" tabindex="0" aria-label="路線 A 各章">
<table align="center">
<thead><tr><th scope="col" width="31%">練習</th><th scope="col">這一站學什麼</th></tr></thead>
<tbody>
<tr><td><a href="branches/for-everyday-users.md#reminder-practice"><img class="course-symbol" src="resources/ui/course/prompt.webp" width="28" height="28" align="absmiddle" alt=""> <strong>A1</strong><br>交代事情</a></td><td><strong>客戶問了哪兩件事？</strong><br>讀一封改期信，找出時間和費用兩個問題。</td></tr>
<tr><td nowrap><a href="branches/for-everyday-users.md#agent-permissions"><img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> <strong>A2</strong><br>連接與權限</a></td><td><strong>我有空，就能答應嗎？</strong><br>查講師的空檔和合約，只開放需要的權限。</td></tr>
<tr><td><a href="branches/for-everyday-users.md#make-a-skill"><img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> <strong>A3</strong><br>做成 Skill</a></td><td><strong>怎麼回才像我？</strong><br>把改期步驟寫成 Skill。參考舊信的語氣，費用看這次的合約。</td></tr>
<tr><td><a href="branches/for-everyday-users.md#build-a-workflow"><img class="course-symbol" src="resources/ui/course/workflow.webp" width="28" height="28" align="absmiddle" alt=""> <strong>A4</strong><br>串成流程</a></td><td><strong>客戶答應了，就能改嗎？</strong><br>收到回信後再查行事曆。講師臨時有會，先保留原預約。</td></tr>
</tbody>
</table>
</div>
</details>

<a id="track-a使用-cli-agent-把工作做完"></a><a id="track-b用-coding-agent-開發"></a><a id="-路線-b用-coding-agent-開發"></a>
### <img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> 路線 B：用 Coding Agent
**Coding Agent** 能讀檔、改檔、執行指令。從 [B1](tracks/cli/A1-cli-intro.md) 開始，你會帶著一個想法，一站一站做成朋友也能用的約飯網頁。做好後，關掉助手也能用。

<details class="readme-fold" markdown="1">
<summary>看 B1–B5 各章學什麼</summary>

你也可以在終端機打指令，這種操作方式叫命令列介面（Command-Line Interface，CLI）。

<div class="reader-route-table" role="region" tabindex="0" aria-label="路線 B 各章">
<table align="center">
<thead><tr><th scope="col" width="31%">章節</th><th scope="col">這章學什麼</th></tr></thead>
<tbody>
<tr><td nowrap><a href="tracks/cli/A1-cli-intro.md"><img class="course-symbol" src="resources/ui/course/knowledge-worker.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B1</strong><br>想清楚</a></td><td><strong>朋友在群組回了一堆，怎麼找出哪天能約？</strong><br>請助手先問你問題，整理成一份說明，再做一個能打開的草稿。</td></tr>
<tr><td><a href="tracks/cli/A2-cli-workflow.md"><img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B2</strong><br>守規則</a></td><td><strong>昨天說過的，它怎麼又忘了？</strong><br>把約定存成規則檔，把核對步驟做成 <strong>Skill</strong>，一次補好一個功能。</td></tr>
<tr><td><a href="stages/05-claude-code-ecosystem.md"><img class="course-symbol" src="resources/ui/course/integrate.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B3</strong><br>接工具</a></td><td><strong>回覆都在試算表裡，要一筆一筆抄嗎？</strong><br>把 Google 表單的回覆匯進網頁，再讓助手自己去讀。認識連接器和模型上下文協定（Model Context Protocol，<strong>MCP</strong>），也看看 Blender 這類會幫你動手的工具。</td></tr>
<tr><td nowrap><a href="tracks/cli/code-and-test.md"><img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B4</strong><br>串流程</a></td><td><strong>每次約飯都要叫好幾次嗎？</strong><br>從讀回覆到寫通知，一次交代完。遇到同票，它會停下來問你。做完就懂什麼是 <strong>Harness</strong>。</td></tr>
<tr><td><a href="stages/harness-and-loop.md"><img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B、C 共用</strong><br>邊界、Harness 與 Loop</a></td><td><strong>可以讓它自己查、自己改嗎？</strong><br>畫好範圍，加一道自動檢查，沒過就再改，最多三次。</td></tr>
<tr><td nowrap><a href="tracks/cli/A3-cli-production.md"><img class="course-symbol" src="resources/ui/course/check.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B5</strong><br>做完成</a></td><td><strong>交給朋友，還會準嗎？</strong><br>用六題考題修到全部通過，再請朋友當一次主辦人。GitHub 選做。</td></tr>
</tbody>
</table>
</div>
</details>

<a id="track-b從零打造-agent"></a><a id="track-c自己建一套-agentic-workflow"></a><a id="-路線-c自己建一套-agentic-workflow"></a>
### <img class="course-symbol" src="resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""> 路線 C：自己做 Agent
先查氣溫，再寫通知，等你確認後才寄出。這一連串步驟就是**工作流程（Workflow）**。路線 C 會帶你用程式把它們接起來，做出自己的 Agent。

<details class="readme-fold" markdown="1">
<summary>看 C1–C4 各章學什麼</summary>

[開發前準備](resources/first-python.md#developer-tools)　先[用 Python 跑一次範例](resources/first-python.md#first-local-exercise)。你會讀取一份用欄位和值整理的 JSON（JavaScript Object Notation）資料，再用 Git 保存版本。會了就直接看 C1。

<div class="reader-route-table" role="region" tabindex="0" aria-label="路線 C 各章">
<table align="center">
<thead><tr><th scope="col" width="31%">章節</th><th scope="col">這章學什麼</th></tr></thead>
<tbody>
<tr><td><a href="stages/03-tool-use-and-hello-agent.md"><img class="course-symbol" src="resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""> <strong>C1</strong><br>工具與迴圈</a></td><td><strong>助手怎麼查到台北的氣溫？</strong><br>先檢查城市和單位。練習工具固定回傳 26°C，方便核對，查即時氣溫才需要接天氣資料。</td></tr>
<tr><td nowrap><a href="stages/06-memory-rag.md"><img class="course-symbol" src="resources/ui/course/memory.webp" width="28" height="28" align="absmiddle" alt=""> <strong>C2</strong><br>查資料、記偏好</a></td><td><strong>開館時間和我的偏好，哪個要重新查？</strong><br>先查公告再回答，這叫檢索增強生成 <strong>RAG</strong>（Retrieval-Augmented Generation）。偏好經同意後才記住。</td></tr>
<tr><td><a href="stages/04-agent-frameworks.md"><img class="course-symbol" src="resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> <strong>C3</strong><br>排流程</a></td><td><strong>寫簡介前一定要查資料嗎？</strong><br>畫出「先查再寫」和「直接寫」兩條路。兩條路都要等人確認。</td></tr>
<tr><td><a href="stages/harness-and-loop.md"><img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B、C 共用</strong><br>邊界、Harness 與 Loop</a></td><td><strong>助手一直重試，什麼時候該停？</strong><br>路線 C 自己寫這些規則。</td></tr>
<tr><td><a href="stages/07-multi-agent-production.md"><img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" align="absmiddle" alt=""> <strong>C4</strong><br>上線</a></td><td><strong>改了一版，怎麼知道有變好？</strong><br>用評測（Evaluation，<strong>Eval</strong>）找出哪裡錯。中斷後再試，也不會重複寄信。</td></tr>
</tbody>
</table>
</div>
</details>

<a id="bc-shared"></a>
### B、C 共用：邊界、Harness 與 Loop
做完 B4 或 C3，兩條路線在這裡會合。**路線 B 調整現成的設定，路線 C 自己寫。**

<details class="readme-fold" markdown="1">
<summary>看這兩頁教哪四件事</summary>

- <img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> [設邊界](stages/harness-and-loop.md#boundaries)　它想刪檔案，會先問我嗎？
- <img class="course-symbol" src="resources/ui/course/developer.webp" width="28" height="28" align="absmiddle" alt=""> [調 Harness](stages/harness-and-loop.md#harness)　怎麼讓檢查每次都跑，不靠它記得？
- <img class="course-symbol" src="resources/ui/course/workflow.webp" width="28" height="28" align="absmiddle" alt=""> [跑 Loop](stages/harness-and-loop.md#loop)　沒做好，要讓它再試幾次？
- <img class="course-symbol" src="resources/ui/course/check.webp" width="28" height="28" align="absmiddle" alt=""> [請另一個助手挑錯](stages/review-and-trim.md#review)，再[精簡規則](stages/review-and-trim.md#trim)　換了新模型，哪些規則可以刪？
</details>

### 選修：學完再挑
- <img class="course-symbol" src="resources/ui/course/interface.webp" width="28" height="28" align="absmiddle" alt=""> [操作網頁](stages/08-agent-interfaces.md)　三條路線都能學。只想查上課時間，助手該按「立即報名」嗎？
- <img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" align="absmiddle" alt=""> [進階設計](stages/07.5-advanced-agentic-concepts.md)　適合路線 B、C。多加一道檢查，真的值得嗎？

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" align="absmiddle" alt=""> 用「查天氣」看懂各章的名詞</summary>

- [Stage 2](stages/02-prompt-engineering.md) · 「查台北氣溫，用攝氏回答」就是工作說明（**Prompt**）。不給範例、給一個、給幾個，分別叫 Zero-Shot、One-Shot、Few-Shot。
- [C1](stages/03-tool-use-and-hello-agent.md) · 查一次、看結果，再決定要不要繼續。這是 **Agent Loop**。
- [C2](stages/06-memory-rag.md) · 選出這次要給模型的資料，叫 **Context Engineering**。長期記憶（long-term memory）可以保存你偏好的單位。替文件片段補上地名再建立索引，是情境檢索（contextual retrieval）的一種做法。
- [C3](stages/04-agent-frameworks.md) · 先畫工作流程圖（**Workflow Graph**），再用框架實作。知道城市就查天氣，沒寫城市就先問。
- [B、C 共用](stages/harness-and-loop.md#harness) · 可用的工具和必須遵守的規則，都是執行架構（**Harness**）的一部分。
- [C4](stages/07-multi-agent-production.md) · 寄出天氣通知前，先等人確認（Human-in-the-loop）。
- [進階設計](stages/07.5-advanced-agentic-concepts.md) · 可以先規劃、執行、回看結果（Plan–Act–Reflect，簡稱 PAR loop），也可以請另一個 Agent 按標準評分（agent-as-judge）。

查一次天氣，就能同時用到 Prompt、Context、Harness、Loop 和 Graph。它們各有用途，並不是五層固定的架構。
</details>

<img class="course-symbol" src="resources/ui/course/goal.webp" width="28" height="28" align="absmiddle" alt=""> **什麼時候能開始做[結業專題（Capstone）](CAPSTONE.md)？**　[記錄學習進度](PROGRESS.md)

<details class="readme-fold" markdown="1">
<summary>看三條路線各要先完成什麼</summary>

- **路線 A** 用手機就能做 A1–A4。做完 A1 的改期信練習，就能試著[用助手比價](CAPSTONE.md#track-a-project)。核對附件、更新 Excel 時，用電腦比較方便。
- **路線 B** 完成 Stage 0–3、B1–B5 和 B、C 共用，就能做同一個專題。
- **路線 C** 通過 Stage 0–3、C1–C4 和 B、C 共用的自我檢查，就能[做一個比價工具](CAPSTONE.md#track-b-project)。
</details>

<a id="依你的身分繼續走"></a>
### 依工作或日常需要挑練習
![你想先試哪件事？五種角色各有一個練習，挑一個就好，不用等到最後一章。](resources/diagrams/branch-decision-tree.svg)

<details class="readme-fold" markdown="1">
<summary>看五個練習，挑一個開始</summary>

<div class="reader-route-table" role="region" tabindex="0" aria-label="五種角色的練習">
<table align="center">
<thead><tr><th scope="col" width="31%">角色</th><th scope="col">第一個練習，做完檢查什麼？</th></tr></thead>
<tbody>
<tr><td>研究人員</td><td><a href="branches/for-researcher.md#-這條路幫你做什麼">核對文獻回顧裡的一個數字</a><br>原文的數字代表什麼？</td></tr>
<tr><td>開發者</td><td><a href="branches/for-developer.md#first-exercise">改一句專案說明</a><br>只改了那一句嗎？</td></tr>
<tr><td>教師</td><td><a href="branches/for-teacher.md#first-exercise">設計 15 分鐘的影子實驗</a><br>科學解釋正確嗎？</td></tr>
<tr><td nowrap>知識工作者</td><td><a href="branches/for-knowledge-worker.md#first-exercise">從會議紀錄列出待辦事項</a><br>誰負責？何時完成？</td></tr>
<tr><td>日常使用者</td><td><a href="branches/for-everyday-users.md#reminder-practice">讀一封改期信</a><br>也能試著寫一則提醒（A4）</td></tr>
</tbody>
</table>
</div>
</details>

<a id="-怎麼學才不容易卡住"></a>
## <img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> 讓 AI 陪你學習
先看學習目標，跟著範例做一次。接著只改一個地方再試，看看結果有什麼不同。<br>遇到不懂的詞，可以把原文和這段話一起貼給助手。

```text
請用日常生活的例子解釋這一段。
一次只講一個名詞，再問我一個問題。
等我回答後，對照原文告訴我哪裡理解錯了。
```

<a id="-先收藏的學習入口"></a>
<a id="-常用學習資源"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 常用學習資源
遇到不懂的詞，先查[名詞表](resources/glossary.md)。第一次安裝工具，照著[設定指南](resources/setup-guide.md)做。

<details class="readme-fold" markdown="1">
<summary>看十個常用入口，星星越多越建議先讀</summary>

<div class="reader-reference-table" role="region" tabindex="0" aria-label="學習資源">
<table align="center">
<thead><tr><th scope="col">用途</th><th scope="col">入口</th><th scope="col">什麼時候用？</th></tr></thead>
<tbody>
<tr><th nowrap scope="rowgroup" rowspan="3" align="center" valign="middle">開始</th><td><a href="resources/setup-guide.md">零基礎設定指南</a><br>⭐⭐⭐⭐⭐</td><td>第一次安裝工具</td></tr>
<tr><td><a href="docs/HOW_TO_USE.md">怎麼用這份學習地圖？</a><br>⭐⭐⭐⭐⭐</td><td>準備做第一個練習</td></tr>
<tr><td><a href="PROGRESS.md">學習進度表</a><br>⭐⭐⭐⭐</td><td>記下進度，找下一站</td></tr>
</tbody>
<tbody>
<tr><th nowrap scope="rowgroup" rowspan="3" align="center" valign="middle">學習</th><td><a href="resources/glossary.md">名詞表</a><br>⭐⭐⭐⭐⭐</td><td>查名詞，例如思維鏈 Chain-of-Thought（CoT）</td></tr>
<tr><td><a href="examples/README.md">可執行範例入口</a><br>⭐⭐⭐⭐⭐</td><td>跑離線測試</td></tr>
<tr><td><a href="resources/cookbook.md">實作 Cookbook</a><br>⭐⭐⭐⭐</td><td>跟著範例做一個 Skill</td></tr>
</tbody>
<tbody>
<tr><th nowrap scope="rowgroup" rowspan="4" align="center" valign="middle">查資料</th><td><a href="resources/README.md">學習資源</a><br>⭐⭐⭐⭐⭐</td><td>按任務找指南或範例</td></tr>
<tr><td><a href="RESOURCES.md">完整資源清單</a><br>⭐⭐⭐⭐</td><td>找官方文件、課程和社群</td></tr>
<tr><td><a href="resources/cli-agents-guide.md">CLI 助手指南</a><br>⭐⭐⭐⭐</td><td>比較終端機工具</td></tr>
<tr><td><a href="resources/courses.md">課程與認證地圖</a><br>⭐⭐⭐⭐</td><td>找免費課程，分清完成證書、技能徽章與認證考試</td></tr>
</tbody>
</table>
</div>
</details>

### 認識這些 AI 工具與模型

<details class="readme-fold" markdown="1">
<summary>看 8 個工具與模型的官網</summary>

<ul class="aaz-brand-links" role="list">
<li><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle"> <strong>Anthropic · Claude Code</strong></a> · 在終端機用的程式開發助手。</li>
<li><a href="https://antigravity.google/"><img class="aaz-brand-icon" src="resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle"> <strong>Google Antigravity</strong></a> · AI 程式工作環境。</li>
<li><a href="https://gemini.google.com/"><img class="aaz-brand-icon" src="resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle"> <strong>Gemini</strong></a> · Google 的 AI 助手和模型系列。</li>
<li><a href="https://openai.com/codex/"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" src="resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle"></picture> <strong>OpenAI</strong></a> · GPT 模型與 Codex。</li>
<li><a href="https://www.deepseek.com/"><img class="aaz-brand-icon" src="resources/ui/brands/deepseek.svg" alt="" width="24" height="24" align="absmiddle"> <strong>DeepSeek</strong></a> · 可以寫程式呼叫的語言模型。</li>
<li><a href="https://hermesagent.com/docs/"><img class="aaz-brand-icon" src="resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24" align="absmiddle"> <strong>Hermes Agent</strong></a> · 可在本機執行的 AI 助手。</li>
<li><a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="24" height="24" align="absmiddle" /> <strong>Meta Muse</strong></a> · 能連接不同 App 的個人助手。</li>
<li><a href="https://grok.com/product/bot"><img class="aaz-brand-icon" src="resources/ui/brands/grok-bot.png" alt="" width="24" height="24" align="absmiddle" /> <strong>Grok Bot</strong></a> · 可接手多步工作的 Agent。</li>
</ul>
</details>

<a id="-一起改進這張地圖"></a>
## <img class="course-symbol" src="resources/ui/course/integrate.webp" width="28" height="28" align="absmiddle" alt=""> 一起改進這張地圖
- 發現錯字、過時資訊或失效連結？可以先看[最近更新](CHANGELOG.md)，再[回報問題](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues)。
- 想推薦專案或教材，請說明它適合放在哪一章，讀者能跟著練習什麼。系統會先檢查授權、封存狀態和最近更新，再由維護者決定是否收錄。
- 想提交修改、補翻譯，或[認領章節](CONTRIBUTORS.md)？先看[投稿指南](CONTRIBUTING.md)和[寫作規範](resources/style-guide.md)。

<a id="-重要啟發與相關專案"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 重要啟發與相關專案
- [**Datawhale Hello-Agents**](https://github.com/datawhalechina/hello-agents) — 跟著章節做完整的 Agent 練習。
- [**Datawhale 社群**](https://github.com/datawhalechina) — 和其他讀者一起用中文學機器學習。
- [**ai-guide**](https://github.com/liyupi/ai-guide) — 按主題找更多 AI 工具和學習資源。

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 看貢獻者與引用格式</summary>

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
## <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> 支持與聯絡
這份學習地圖採 MIT 授權，會繼續免費公開。歡迎加 ⭐ Star，或開 Issue 回報教材問題。

[Buy Me a Coffee](https://buymeacoffee.com/wenyuchiou)（自願小額支持，不附帶回饋） · [企業贊助或有條件合作](mailto:wenyuchiou1234@gmail.com?subject=%E8%B4%8A%E5%8A%A9%E5%90%88%E4%BD%9C) · [贊助說明](resources/sponsorship.md)

[![Greptile: The War on Bugs](https://www.greptile.com/badge.svg)](https://www.greptile.com/?utm_source=oss_badge&utm_medium=readme&utm_campaign=greptile_for_open_source)

<a id="-star-歷史"></a>
## <img class="course-symbol" src="resources/ui/course/goal.webp" width="28" height="28" align="absmiddle" alt=""> Star 歷史
[![此專案的 GitHub Star 歷史圖](https://api.star-history.com/svg?repos=WenyuChiou/awesome-agentic-ai-zh&type=Date)](https://www.star-history.com/#WenyuChiou/awesome-agentic-ai-zh&Date)

<a id="license"></a>
## <img class="course-symbol" src="resources/ui/course/check.webp" width="28" height="28" align="absmiddle" alt=""> License
採用 MIT 授權，由 [@WenyuChiou](https://github.com/WenyuChiou) 維護。
