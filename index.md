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

**AI Agent**（AI 代理人）能依照你的目標，在你允許的範圍內，自己判斷下一步並採取行動。

學會**交代任務**、**核對結果**，讓 AI 分擔重複的工作。哪些事要先問過你，由你決定。

<div class="aaz-start-actions" markdown="1">

[試寫提醒（免寫程式）](branches/for-everyday-users.md#-第一個練習把虛構訊息變成可核對的提醒){ .aaz-primary }
[看課程地圖](#course-map)
[排學習計畫](resources/study-plan.md)

</div>
</div>

提醒練習裡只說「星期五前交」。助手有把時間標成「待確認」嗎？再確認它只寫了草稿，沒送出。 [了解個人 Agent 的權限](branches/for-everyday-users.md#agent-permissions)

<a id="course-map"></a>

## 課程地圖

用 App 核對完提醒，就完成第一題了。想寫程式？[用 Python 讀取公開資料](stages/00-foundations.md#first-local-exercise)。

<div class="aaz-map-foundation" markdown="1">

### 共用基礎

<ol class="aaz-map-stops" role="list">
<li><a href="stages/00-foundations.md"><span class="aaz-glyph aaz-glyph--setup" aria-hidden="true"></span><span><span class="aaz-map-number">0</span> 基礎準備</span></a></li>
<li><a href="stages/01-llm-basics.md"><span class="aaz-glyph aaz-glyph--model" aria-hidden="true"></span><span><span class="aaz-map-number">1</span> LLM 基礎</span></a></li>
<li><a href="stages/02-prompt-engineering.md"><span class="aaz-glyph aaz-glyph--prompt" aria-hidden="true"></span><span><span class="aaz-map-number">2</span> 提示設計</span></a></li>
</ol>

</div>

<div class="aaz-map-tracks" markdown="1">

## 選一條學習路線

<div class="aaz-map-lane aaz-map-lane-a">
<a href="tracks/cli/A1-cli-intro.md" class="aaz-map-track">
  <span class="aaz-map-letter">Track A</span>
  <strong>在終端機使用 Agent</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="tracks/cli/A1-cli-intro.md" aria-label="A1 · 選一個 CLI 幫手"><span class="aaz-glyph aaz-glyph--terminal" aria-hidden="true"></span><span>A1</span></a></li>
<li><a href="tracks/cli/A2-cli-workflow.md" aria-label="A2 · 做可重複的工作流程"><span class="aaz-glyph aaz-glyph--workflow" aria-hidden="true"></span><span>A2</span></a></li>
<li><a href="stages/05-claude-code-ecosystem.md" class="aaz-map-shared" aria-label="5 · Claude Code 生態 · 兩條路共用的站"><span class="aaz-glyph aaz-glyph--ecosystem" aria-hidden="true"></span><span>5</span></a></li>
<li><a href="tracks/cli/A3-cli-production.md" aria-label="A3 · 接進真實工作"><span class="aaz-glyph aaz-glyph--integrate" aria-hidden="true"></span><span>A3</span></a></li>
<li><a href="stages/08-agent-interfaces.md" class="aaz-map-shared" aria-label="8 · Agent 介面 · 兩條路共用的站"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span>8</span></a></li>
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
<li><a href="stages/08-agent-interfaces.md" class="aaz-map-shared" aria-label="8 · Agent 介面 · 兩條路共用的站"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span>8</span></a></li>
</ol>
</div>

</div>

Stage 8 建議接在 A3 後，完成 A3 即可開始 Track A 的結業專題。Stage 7.5 是進階選讀，Track B 的結業專題需完成這一站。 [查看結業專題的進入條件](CAPSTONE.md)

[看完整插圖](resources/diagrams/banner.png)

</div>

## 你想先試哪件事？

挑一個練習就好，不用等到 Stage 8。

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

AI 做完後，記得自己檢查一次。

<div class="aaz-definition-anchor"><a id="-先懂一件事ai-agent-是什麼"></a></div>

## 先懂一件事：AI Agent 是什麼？

**AI Agent**（AI 代理人）是能為了人的目標，自己判斷下一步並採取行動的 AI 系統。人給它目標後，它會看目前情況、必要時使用工具，再依結果繼續、修正、停止，或把控制權交還給人；它可以自動替人完成工作，但只能在規則與權限內行動。

## 從 Stage 0 到 Stage 8，另有 Stage 7.5 閱讀站

兩條路都會用到 Stage 5 和 8。Stage 7.5 是進階選讀。

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="stages/00-foundations.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 0</span>
    <span class="aaz-route-title">基礎準備</span>
    <span class="aaz-route-result">用 Python 讀資料，再用 Git 存成果。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/01-llm-basics.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 1</span>
    <span class="aaz-route-title">LLM 基礎</span>
    <span class="aaz-route-result">理解文字模型，挑一個適合練習的模型。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/02-prompt-engineering.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 2</span>
    <span class="aaz-route-title">Prompt 設計</span>
    <span class="aaz-route-result">把需求講清楚，讓模型照著做。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>

<li><a href="stages/03-tool-use-and-hello-agent.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 3</span>
    <span class="aaz-route-title">工具使用與第一個 Agent Loop</span>
    <span class="aaz-route-result">寫一個會選工具、看結果的 AI 幫手。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/04-agent-frameworks.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 4</span>
    <span class="aaz-route-title">Workflow Graph 與 Agent 框架</span>
    <span class="aaz-route-result">讓程式遇到不同情況時走不同路。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/05-claude-code-ecosystem.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 5</span>
    <span class="aaz-route-title">Claude Code 生態</span>
    <span class="aaz-route-result">用工具、技能與分工組成工作流程。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/06-memory-rag.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 6</span>
    <span class="aaz-route-title">記憶與文件檢索</span>
    <span class="aaz-route-result">讓 Agent 查得到文件，也能記住日後有用的資訊。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/07-multi-agent-production.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 7</span>
    <span class="aaz-route-title">Agent Production Engineering</span>
    <span class="aaz-route-result">測試 Agent，看懂錯誤，讓流程能安全停下或繼續。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/07.5-advanced-agentic-concepts.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 7.5</span>
    <span class="aaz-route-title">進階概念（選讀）</span>
    <span class="aaz-route-result">用實際需要判斷要不要加入進階設計。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/08-agent-interfaces.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 8</span>
    <span class="aaz-route-title">Agent 介面</span>
    <span class="aaz-route-result">選擇讓人使用 Agent 的方式。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

## 認識這些 AI 工具與模型

<ul class="aaz-brand-links" role="list">
<li><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="resources/ui/brands/claude.svg" alt="" width="24" height="24"> <strong>Anthropic · Claude Code</strong></a> · 終端機程式助手。</li>
<li><a href="https://antigravity.google/"><img class="aaz-brand-icon" src="resources/ui/brands/antigravity.svg" alt="" width="24" height="24"> <strong>Google Antigravity</strong></a> · AI 程式工作環境。</li>
<li><a href="https://openai.com/codex/"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" src="resources/ui/brands/openai.svg" alt="" width="24" height="24"></picture> <strong>OpenAI</strong></a> · GPT 模型與 Codex。</li>
<li><a href="https://www.deepseek.com/"><img class="aaz-brand-icon" src="resources/ui/brands/deepseek.svg" alt="" width="24" height="24"> <strong>DeepSeek</strong></a> · 可用 API 呼叫的語言模型。</li>
<li><a href="https://hermes-agent.nousresearch.com/docs/"><img class="aaz-brand-icon" src="resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24"> <strong>Hermes Agent</strong></a> · 可在本機執行的 AI 助手。</li>
<li><a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="24" height="24" /> <strong>Meta Muse</strong></a> · 跨應用程式做事的個人 Agent。</li>
<li><a href="https://grok.com/product/bot"><img class="aaz-brand-icon" src="resources/ui/brands/grok-bot.png" alt="" width="24" height="24" /> <strong>Grok Bot</strong></a> · 可接手多步工作的 Agent。</li>
</ul>

[專案說明](README.md)

</div>
