---
hide:
  - navigation
  - toc
---

<div class="aaz-landing" markdown="1">

<div class="aaz-start" markdown="1">

<div class="aaz-intro" markdown="1">

<div class="aaz-project-id" markdown="1">

[awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh){ .aaz-project }

</div>

# AI Agent 學習地圖

跟著這份地圖，你可以一步步學會使用或打造 **AI Agent**。每章先用白話解釋一個概念，再帶你動手練習。

你可以參考精選的[**開源專案**](stages/04-agent-frameworks.md#-精選-projects)，或跟著網路上的[**免費課程**](resources/courses.md)，學著解決工作或生活中遇到的問題。

**想用現成的 AI Agent，還是自己做？**<br>
想用 [Meta Muse](https://muse.ai/) 這類 App，選 **A**。想自己做助手或設計工作流程，選 **B**。沒寫過程式？先在 [Stage 0 做個記帳本](stages/00-foundations.md#expense-practice)，再[試跑 Python](stages/00-foundations.md#first-local-exercise)。

<div class="aaz-start-actions" markdown="1">

[A · 用助手寫提醒（免寫程式）](branches/for-everyday-users.md#-第一個練習把虛構訊息變成可核對的提醒){ .aaz-primary }
[B · 用 Python 做助手（Stage 1）](stages/01-llm-basics.md){ .aaz-build }
[看課程地圖](#course-map)
[排學習計畫](resources/study-plan.md)

</div>
</div>

<a id="course-map"></a>

## 課程地圖

Track A 有兩個起點。只用 App，先[核對提醒草稿](branches/for-everyday-users.md#reminder-practice)，或[挑個練習](#role-exercises)。想讓助手用終端機改檔案，或選 Track B 自己做工具？從 Stage 0–2 開始。會用 Python 和 Git 的話，先做 Stage 0 的自我檢查。

<div class="aaz-map-foundation" markdown="1">

### 共用基礎

<ol class="aaz-map-stops" role="list">
<li><a href="stages/00-foundations.md"><span class="aaz-glyph aaz-glyph--setup" aria-hidden="true"></span><span><span class="aaz-map-number">0</span> 基礎準備</span></a></li>
<li><a href="stages/01-llm-basics.md"><span class="aaz-glyph aaz-glyph--model" aria-hidden="true"></span><span><span class="aaz-map-number">1</span> 語言模型</span></a></li>
<li><a href="stages/02-prompt-engineering.md"><span class="aaz-glyph aaz-glyph--prompt" aria-hidden="true"></span><span><span class="aaz-map-number">2</span> 提示設計</span></a></li>
</ol>

</div>

<div class="aaz-map-tracks" markdown="1">

## 選一條學習路線

<div class="aaz-map-lane aaz-map-lane-a">
<a href="tracks/cli/A1-cli-intro.md" class="aaz-map-track">
  <span class="aaz-map-letter">Track A</span>
  <strong>用終端機操作助手（選修）</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="tracks/cli/A1-cli-intro.md" aria-label="A1 · 選一個 CLI 幫手"><span class="aaz-glyph aaz-glyph--terminal" aria-hidden="true"></span><span>A1</span></a></li>
<li><a href="tracks/cli/A2-cli-workflow.md" aria-label="A2 · 做可重複的工作流程"><span class="aaz-glyph aaz-glyph--workflow" aria-hidden="true"></span><span>A2</span></a></li>
<li><a href="stages/05-claude-code-ecosystem.md" class="aaz-map-shared" aria-label="5 · Claude Code 生態 · 兩條路共用的站"><span class="aaz-glyph aaz-glyph--ecosystem" aria-hidden="true"></span><span>5</span></a></li>
<li><a href="tracks/cli/A3-cli-production.md" aria-label="A3 · 接進真實工作"><span class="aaz-glyph aaz-glyph--integrate" aria-hidden="true"></span><span>A3</span></a></li>
<li><a href="stages/08-agent-interfaces.md" class="aaz-map-shared aaz-map-reading" aria-label="8 · Agent 介面 · Track A 選修"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span>8</span></a></li>
</ol>
</div>
<div class="aaz-map-lane aaz-map-lane-b">
<a href="stages/01-llm-basics.md" class="aaz-map-track">
  <span class="aaz-map-letter">Track B</span>
  <strong>打造自己的 Agent</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="stages/03-tool-use-and-hello-agent.md" aria-label="3 · 工具使用與第一個 Agent Loop"><span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span><span>3</span></a></li>
<li><a href="stages/04-agent-frameworks.md" aria-label="4 · Workflow Graph 與 Agent 框架"><span class="aaz-glyph aaz-glyph--branches" aria-hidden="true"></span><span>4</span></a></li>
<li><a href="stages/05-claude-code-ecosystem.md" class="aaz-map-shared" aria-label="5 · Claude Code 生態 · 兩條路共用的站"><span class="aaz-glyph aaz-glyph--ecosystem" aria-hidden="true"></span><span>5</span></a></li>
<li><a href="stages/06-memory-rag.md" aria-label="6 · 記憶與文件檢索"><span class="aaz-glyph aaz-glyph--memory" aria-hidden="true"></span><span>6</span></a></li>
<li><a href="stages/07-multi-agent-production.md" aria-label="7 · Agent Production Engineering"><span class="aaz-glyph aaz-glyph--launch" aria-hidden="true"></span><span>7</span></a></li>
<li><a href="stages/07.5-advanced-agentic-concepts.md" class="aaz-map-reading" aria-label="7.5 · 進階概念（選讀） · 進階選讀"><span class="aaz-glyph aaz-glyph--reading" aria-hidden="true"></span><span>7.5</span></a></li>
<li><a href="stages/08-agent-interfaces.md" class="aaz-map-shared" aria-label="8 · Agent 介面 · Track B 主線"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span>8</span></a></li>
</ol>
</div>

</div>

**用 App 寫提醒。** 朋友傳來「星期五前交海報」。請助手寫一份提醒草稿。朋友沒說幾點，時間有沒有標成「待確認」？提醒是不是還沒送出？ [連接行事曆前，先看助手可以讀取或修改哪些資料](branches/for-everyday-users.md#agent-permissions)。

讓助手先查氣溫，再寫一則天氣通知，等你確認後才寄出。這一連串步驟就是**工作流程（Workflow）**。

**結業專題選一條路線就好。**

[Track A · 用助手整理報價](CAPSTONE.md#track-a-project)　用 App 做完提醒練習，就能開始。用終端機則先通過共用基礎、A1、A2、Stage 5 核心和 A3 的自評。Stage 8 選修。

[Track B · 做一個比價工具](CAPSTONE.md#track-b-project)　完成 Stage 0–8 主線就可以開始。Stage 7.5 選修。

[看完整插圖](resources/diagrams/banner.png)

</div>

<a id="role-exercises"></a>

## 你想先試哪件事？

寫文獻回顧時，可以請助手列出數字和出處，再自己對照原文。開完會，也可以請它把會議紀錄整理成待辦清單。

<div class="aaz-role-links">
<ul role="list">
<li><a href="branches/for-researcher.md#-這條路幫你做什麼">
    <span class="aaz-glyph aaz-glyph--researcher" aria-hidden="true"></span>
    <span><strong>研究人員</strong> <span class="aaz-role-task">核對文獻回顧中的一句話</span></span>
  </a></li>
<li><a href="branches/for-developer.md#-第一個練習完成一次可回復的小改">
    <span class="aaz-glyph aaz-glyph--developer" aria-hidden="true"></span>
    <span><strong>開發者</strong> <span class="aaz-role-task">改一句專案說明，比對前後差異</span></span>
  </a></li>
<li><a href="branches/for-teacher.md#-第一個練習做一份可檢查的課堂活動草稿">
    <span class="aaz-glyph aaz-glyph--teacher" aria-hidden="true"></span>
    <span><strong>教師</strong> <span class="aaz-role-task">設計 15 分鐘的影子實驗</span></span>
  </a></li>
<li><a href="branches/for-knowledge-worker.md#-第一個練習把會議紀錄變成可核對的行動表">
    <span class="aaz-glyph aaz-glyph--knowledge-worker" aria-hidden="true"></span>
    <span><strong>知識工作者</strong> <span class="aaz-role-task">把會議紀錄整理成待辦清單</span></span>
  </a></li>
<li><a href="branches/for-everyday-users.md#-第一個練習把虛構訊息變成可核對的提醒">
    <span class="aaz-glyph aaz-glyph--everyday-users" aria-hidden="true"></span>
    <span><strong>日常使用者</strong> <span class="aaz-role-task">把一則訊息寫成提醒草稿</span></span>
  </a></li>
</ul>
</div>

拿助手的回答對照原文。例如，會議紀錄沒寫負責人，待辦清單就不該多出一個名字。

<div class="aaz-definition-anchor"><a id="-先懂一件事ai-agent-是什麼"></a></div>

## 先懂一件事：AI Agent 是什麼？

你告訴 **AI Agent**（AI 代理人）想達成的目標，它會自己判斷下一步，需要時就用工具幫你做事。看過結果後，它會決定要繼續、換個做法，還是停下來問你。

例如，你請它找個時間開會。如果你只給它讀取行事曆的權限，它就能列出空檔，但不能替你寄出邀請。

<a id="從-stage-0-到-stage-8另有-stage-75-閱讀站"></a>

## 從 Stage 0 到 Stage 8，各章會做什麼？

用終端機和自己做工具都會學到 Stage 5。走終端機路線，通過 A3 就能做專題，想讓助手操作網頁再選修 Stage 8。自己做工具，學完 Stage 7 可以直接進 Stage 8，Stage 7.5 選修。

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="stages/00-foundations.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 0</span>
    <span class="aaz-route-title">基礎準備</span>
    <span class="aaz-route-result">用三筆餐費檢查記帳本。想寫程式，再用 Python 查 GitHub 帳號的追蹤人數。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/01-llm-basics.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 1</span>
    <span class="aaz-route-title">語言模型</span>
    <span class="aaz-route-result">選一個模型，寫幾行程式問它一個問題。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/02-prompt-engineering.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 2</span>
    <span class="aaz-route-title">Prompt 設計</span>
    <span class="aaz-route-result">同一題加上範例再問一次，看看答案有什麼不同。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>

<li><a href="stages/03-tool-use-and-hello-agent.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 3</span>
    <span class="aaz-route-title">工具使用與第一個 Agent Loop</span>
    <span class="aaz-route-result">寫一個會先確認城市，再查天氣的助手。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/04-agent-frameworks.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 4</span>
    <span class="aaz-route-title">Workflow Graph 與 Agent 框架</span>
    <span class="aaz-route-result">寫旅遊簡介前，先判斷要不要查資料。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/05-claude-code-ecosystem.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 5</span>
    <span class="aaz-route-title">Claude Code 生態</span>
    <span class="aaz-route-result">把常用步驟寫成一份操作卡（Skill），讓助手下次也能照著做。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/06-memory-rag.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 6</span>
    <span class="aaz-route-title">記憶與文件檢索</span>
    <span class="aaz-route-result">讓助手查公告回答開館時間，並記住你喜歡的回答順序。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/07-multi-agent-production.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 7</span>
    <span class="aaz-route-title">Agent 上線工程（Agent Production Engineering）</span>
    <span class="aaz-route-result">檢查摘要有沒有寫錯，等人確認後再寄出。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/07.5-advanced-agentic-concepts.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 7.5</span>
    <span class="aaz-route-title">進階概念（選讀）</span>
    <span class="aaz-route-result">加一道檢查，再問一次同樣的問題，看看錯誤有沒有變少。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/08-agent-interfaces.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 8</span>
    <span class="aaz-route-title">Agent 操作介面</span>
    <span class="aaz-route-result">讓助手開啟指定網頁，檢查網址對不對。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

## 常用學習資源

查[核心名詞](resources/glossary.md)、讀 [Stage 4 的開源專案](stages/04-agent-frameworks.md#-精選-projects)，或從[免費課程](resources/courses.md)挑一門跟著做。

## 認識這些 AI 工具與模型

<ul class="aaz-brand-links" role="list">
<li><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="resources/ui/brands/claude.svg" alt="" width="24" height="24"> <strong>Anthropic · Claude Code</strong></a> · 終端機程式助手。</li>
<li><a href="https://antigravity.google/"><img class="aaz-brand-icon" src="resources/ui/brands/antigravity.svg" alt="" width="24" height="24"> <strong>Google Antigravity</strong></a> · AI 程式工作環境。</li>
<li><a href="https://openai.com/codex/"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" src="resources/ui/brands/openai.svg" alt="" width="24" height="24"></picture> <strong>OpenAI</strong></a> · GPT 模型與 Codex。</li>
<li><a href="https://www.deepseek.com/"><img class="aaz-brand-icon" src="resources/ui/brands/deepseek.svg" alt="" width="24" height="24"> <strong>DeepSeek</strong></a> · 可用 API 呼叫的語言模型。</li>
<li><a href="https://hermes-agent.nousresearch.com/docs/"><img class="aaz-brand-icon" src="resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24"> <strong>Hermes Agent</strong></a> · 可在本機執行的 AI 助手。</li>
<li><a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="24" height="24" /> <strong>Meta Muse</strong></a> · 能連接不同 App 的個人助手。</li>
<li><a href="https://grok.com/product/bot"><img class="aaz-brand-icon" src="resources/ui/brands/grok-bot.png" alt="" width="24" height="24" /> <strong>Grok Bot</strong></a> · 可接手多步工作的 Agent。</li>
</ul>

[專案說明](README.md)

</div>
