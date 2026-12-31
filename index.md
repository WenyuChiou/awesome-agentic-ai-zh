---
hide:
  - navigation
  - toc
---

<div class="aaz-landing" markdown="1">

<div class="aaz-start" markdown="1">

<div class="aaz-intro" markdown="1">

<div class="aaz-project-id" markdown="1">

<a class="aaz-project" href="https://github.com/WenyuChiou/awesome-agentic-ai-zh">awesome-agentic-ai-zh</a>

</div>

# AI Agent 學習地圖

不管想用現成的 **AI Agent**、用 **Coding Agent** 改專案，還是自己寫一套流程，都能找到白話解說、第一個練習和下一步。

第一次用？<a href="stages/00-foundations.md#expense-practice" target="_self">從 Stage 0 試算三餐的報帳金額</a>，用手機就行，約 5 分鐘。

<div class="aaz-start-actions" markdown="1">

<a class="aaz-primary" href="tracks/personal/A1-read-messages.md"><span class="aaz-glyph aaz-glyph--everyday-users" aria-hidden="true"></span><span class="aaz-choice"><strong>A · 用 Personal Agent</strong> <span class="aaz-choice-task">整理下週的訊息，免寫程式。</span></span><span class="aaz-map-arrow" aria-hidden="true">→</span></a><br>
<a class="aaz-coding" href="tracks/cli/A1-cli-intro.md"><span class="aaz-glyph aaz-glyph--terminal" aria-hidden="true"></span><span class="aaz-choice"><strong>B · 用 Coding Agent</strong> <span class="aaz-choice-task">用電腦做一個約飯小網頁，不用會寫程式。</span></span><span class="aaz-map-arrow" aria-hidden="true">→</span></a><br>
<a class="aaz-build" href="stages/03-tool-use-and-hello-agent.md"><span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span><span class="aaz-choice"><strong>C · 自己做 Agent</strong> <span class="aaz-choice-task">從&nbsp;C1&nbsp;開始，寫程式讓它查天氣。</span></span><span class="aaz-map-arrow" aria-hidden="true">→</span></a>

讀完 Stage 0 就能做 A。<br>
B、C 建議先讀完 Stage 0–3。<br>
第一站的練習（不含安裝）：A1&nbsp;約&nbsp;30&nbsp;分&#8288;鐘、B1&nbsp;約&nbsp;40&nbsp;分&#8288;鐘、C1&nbsp;約&nbsp;2&nbsp;小時。<br>
每週學 5–8 小時：A&nbsp;約&nbsp;2&nbsp;週、B&nbsp;約&nbsp;8–10&nbsp;週、C&nbsp;約&nbsp;16–22&nbsp;週。

[看課程地圖](#course-map)
[請 AI 陪你練](resources/study-plan.md)

</div>
</div>

<div class="aaz-showcase">
<a href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/examples/dinner/B5/"><img src="examples/dinner/screens/B2.png" alt="做好的約飯網頁。週六、週日都有三個人有空，網頁兩天都推薦，由你決定。"></a>
<p><strong>先看看做好的樣子</strong><br>路線 B 會做出這個約飯網頁。點名字旁的「有空」或「沒空」，看它推薦哪一天。<br><a href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/examples/dinner/B5/">打開來點點看</a></p>
</div>

<a id="course-map"></a>

## 課程地圖

Stage 0–3 是共用基礎。想用手機交代小事，選 A，讀完 Stage 0 就能開始。想和助手做一個自己的小工具，選 B。想自己做 Agent，選 C。也可以[按情境挑練習](#role-exercises)。

<div class="aaz-map-foundation" markdown="1">

### 共用基礎

<ol class="aaz-map-stops" role="list">
<li><a href="stages/00-foundations.md" target="_self"><span class="aaz-glyph aaz-glyph--setup" aria-hidden="true"></span><span><span class="aaz-map-number">0</span> 認識 AI 代理人</span></a></li>
<li><a href="stages/01-llm-basics.md"><span class="aaz-glyph aaz-glyph--model" aria-hidden="true"></span><span><span class="aaz-map-number">1</span> 語言模型</span></a></li>
<li><a href="stages/02-prompt-engineering.md"><span class="aaz-glyph aaz-glyph--prompt" aria-hidden="true"></span><span><span class="aaz-map-number">2</span> 提示詞設計</span></a></li>
<li><a href="stages/tools-and-skills.md"><span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span><span><span class="aaz-map-number">3</span> 工具與技能</span></a></li>
</ol>

</div>

<div class="aaz-map-tracks" markdown="1">

## 選一條學習路線

<div class="aaz-map-lane aaz-map-lane-a">
<a href="tracks/personal/A1-read-messages.md" class="aaz-map-track">
  <span class="aaz-map-letter">路線 A</span>
  <strong>用 Personal Agent</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="tracks/personal/A1-read-messages.md"><span class="aaz-glyph aaz-glyph--prompt" aria-hidden="true"></span><span><span class="aaz-map-number">A1</span> 交代事情</span></a></li>
<li><a href="tracks/personal/A2-check-calendar.md"><span class="aaz-glyph aaz-glyph--key" aria-hidden="true"></span><span><span class="aaz-map-number">A2</span> 連接權限</span></a></li>
<li><a href="tracks/personal/A3-save-the-method.md"><span class="aaz-glyph aaz-glyph--reading" aria-hidden="true"></span><span><span class="aaz-map-number">A3</span> 做成 Skill</span></a></li>
<li><a href="tracks/personal/A4-every-sunday.md"><span class="aaz-glyph aaz-glyph--workflow" aria-hidden="true"></span><span><span class="aaz-map-number">A4</span> 串成流程</span></a></li>
<li><a href="stages/08-agent-interfaces.md" class="aaz-map-reading"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span><span class="aaz-map-number">選修</span> 操作網頁</span></a></li>
</ol>
</div>
<div class="aaz-map-lane aaz-map-lane-b">
<a href="tracks/cli/A1-cli-intro.md" class="aaz-map-track">
  <span class="aaz-map-letter">路線 B</span>
  <strong>用 Coding Agent</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="tracks/cli/A1-cli-intro.md"><span class="aaz-glyph aaz-glyph--knowledge-worker" aria-hidden="true"></span><span><span class="aaz-map-number">B1</span> 想清楚</span></a></li>
<li><a href="tracks/cli/A2-cli-workflow.md"><span class="aaz-glyph aaz-glyph--reading" aria-hidden="true"></span><span><span class="aaz-map-number">B2</span> 守規則</span></a></li>
<li><a href="stages/05-claude-code-ecosystem.md"><span class="aaz-glyph aaz-glyph--integrate" aria-hidden="true"></span><span><span class="aaz-map-number">B3</span> 接工具</span></a></li>
<li><a href="tracks/cli/code-and-test.md"><span class="aaz-glyph aaz-glyph--terminal" aria-hidden="true"></span><span><span class="aaz-map-number">B4</span> 串流程</span></a></li>
<li><a href="stages/harness-and-loop.md"><span class="aaz-glyph aaz-glyph--key" aria-hidden="true"></span><span><span class="aaz-map-number">共用</span> B、C 都要</span></a></li>
<li><a href="tracks/cli/A3-cli-production.md"><span class="aaz-glyph aaz-glyph--check" aria-hidden="true"></span><span><span class="aaz-map-number">B5</span> 做完成</span></a></li>
<li><a href="stages/08-agent-interfaces.md" class="aaz-map-reading"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span><span class="aaz-map-number">選修</span> 操作網頁</span></a></li>
</ol>
</div>
<div class="aaz-map-lane aaz-map-lane-c">
<a href="stages/03-tool-use-and-hello-agent.md" class="aaz-map-track">
  <span class="aaz-map-letter">路線 C</span>
  <strong>自己做 Agent</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="stages/03-tool-use-and-hello-agent.md"><span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span><span><span class="aaz-map-number">C1</span> 工具<wbr>與迴圈</span></a></li>
<li><a href="stages/06-memory-rag.md"><span class="aaz-glyph aaz-glyph--memory" aria-hidden="true"></span><span><span class="aaz-map-number">C2</span> 查資料、記偏好</span></a></li>
<li><a href="stages/04-agent-frameworks.md"><span class="aaz-glyph aaz-glyph--branches" aria-hidden="true"></span><span><span class="aaz-map-number">C3</span> 排流程</span></a></li>
<li><a href="stages/harness-and-loop.md"><span class="aaz-glyph aaz-glyph--key" aria-hidden="true"></span><span><span class="aaz-map-number">共用</span> B、C 都要</span></a></li>
<li><a href="stages/07-multi-agent-production.md"><span class="aaz-glyph aaz-glyph--launch" aria-hidden="true"></span><span><span class="aaz-map-number">C4</span> 上線</span></a></li>
<li><a href="stages/08-agent-interfaces.md" class="aaz-map-reading"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span><span class="aaz-map-number">選修</span> 操作網頁</span></a></li>
</ol>
</div>

</div>

[看完整插圖](resources/diagrams/banner.png)

</div>

<div class="aaz-definition-anchor"><a id="-先懂一件事ai-agent-是什麼"></a></div>

## <img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> 先懂一件事：AI Agent 是什麼？

**AI Agent**（AI 代理人）是能一步步幫你完成任務的 AI 助手。你說明目標，它會判斷下一步，需要時會用工具。看過結果，再決定要繼續、換個做法，還是停下來問你。

下雨了，你想把逛公園改成逛博物館。助手可以查哪幾間有開、票價多少。就算有購票權限，也得先問你要不要買票。

**第一次接觸？** <a href="stages/00-foundations.md" target="_self">從 Stage 0 認識 AI 代理人</a>。想用 <a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="20" height="20" align="absmiddle"> Meta Muse</a> 這類個人助手（**Personal Agent**），可以走 A。想請程式助手（**Coding Agent**）改檔案或寫程式，可以走 B。想自己做 Agent，把步驟串成工作流程（**Agentic Workflow**），可以走 C。

<a href="stages/00-foundations.md#expense-practice" target="_self">試一次餐費報帳</a>　用三筆餐費，請助手分開算出花了多少、能報多少。

## <img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" align="absmiddle" alt=""> 三條路線，第一步做什麼？

先看每條路線的第一個練習，再看什麼時候能做結業專題。

<div class="aaz-next-steps" markdown="1">

<div class="aaz-next-a" markdown="1">

**只用 App，就能走完路線 A。** 牙醫要改時間，學校有活動，朋友約吃飯。你可以先[整理出下週清單](tracks/personal/A1-read-messages.md)。

接著[跟行事曆對一次](tracks/personal/A2-check-calendar.md)，再[把做法存成 Skill](tracks/personal/A3-save-the-method.md)。最後讓助手[每週日自己開始](tracks/personal/A4-every-sunday.md)，訊息傳不傳還是你決定。

[路線 A · 用助手比價](CAPSTONE.md#track-a-project)　做完 A1 就能試。對照信件附件和 Excel 時，用電腦比較方便。

</div>

<div class="aaz-next-b" markdown="1">

**想做一個自己的小工具？** 到 [B1](tracks/cli/A1-cli-intro.md)，先請助手問你幾個問題，一起想清楚要做什麼，再做一個約飯網頁的草稿。桌面程式、編輯器或終端機都可以。

[路線 B · 用助手比價](CAPSTONE.md#track-a-project)　通過 Stage 0–3、B1–B5 和路線 B、C 共用章節的自我檢查，就可以開始比價。「操作網頁與電腦」是選修。

</div>

<div class="aaz-next-c" markdown="1">

**第一次寫程式？** 先看<a href="resources/first-python.md#developer-tools" target="_self">開發前準備</a>，再<a href="resources/first-python.md#first-local-exercise" target="_self">用 Python 跑一次範例</a>。

[路線 C · 做一個比價工具](CAPSTONE.md#track-b-project)　通過 Stage 0–3、C1–C4 和路線 B、C 共用章節的自我檢查，就可以動手做。「進階設計」和「操作網頁與電腦」是選修。

</div>

</div>

**結業專題選一個就好。**

## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 常用學習資源

遇到不懂的詞，或想看別人怎麼做，都從這裡找。

這裡也整理了[**開源專案**](stages/04-agent-frameworks.md#-精選-projects)和[**免費課程**](resources/courses.md)，讓你參考別人的做法，解決工作或生活中遇到的問題。

先看學習目標，跟著範例做一次。接著只改一個地方再試，看看結果有什麼不同。遇到不懂的詞，就查[名詞表](resources/glossary.md)。

想知道這份地圖怎麼整理、怎麼授權，看[專案說明](README.md)。

<a id="role-exercises"></a>

## <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> 你想先試哪件事？

想先從自己的工作開始？挑一個情境試試。

<div class="aaz-role-links">
<ul role="list">
<li><a href="branches/for-researcher.md#-這條路幫你做什麼">
    <span class="aaz-glyph aaz-glyph--researcher" aria-hidden="true"></span>
    <span><strong>研究人員</strong> <span class="aaz-role-task">核對文獻回顧裡的一個數字</span></span>
  </a></li>
<li><a href="branches/for-developer.md#first-exercise">
    <span class="aaz-glyph aaz-glyph--developer" aria-hidden="true"></span>
    <span><strong>開發者</strong> <span class="aaz-role-task">改一句專案說明，比對前後差異</span></span>
  </a></li>
<li><a href="branches/for-student.md#first-exercise">
    <span class="aaz-glyph aaz-glyph--reading" aria-hidden="true"></span>
    <span><strong>學生、自學的人</strong> <span class="aaz-role-task">準備一題小考，讓助手問你</span></span>
  </a></li>
<li><a href="branches/for-teacher.md#first-exercise">
    <span class="aaz-glyph aaz-glyph--teacher" aria-hidden="true"></span>
    <span><strong>教師</strong> <span class="aaz-role-task">設計 15 分鐘的影子實驗</span></span>
  </a></li>
<li><a href="branches/for-knowledge-worker.md#first-exercise">
    <span class="aaz-glyph aaz-glyph--knowledge-worker" aria-hidden="true"></span>
    <span><strong>知識工作者</strong> <span class="aaz-role-task">把會議紀錄整理成待辦清單</span></span>
  </a></li>
<li><a href="tracks/personal/A1-read-messages.md">
    <span class="aaz-glyph aaz-glyph--everyday-users" aria-hidden="true"></span>
    <span><strong>日常使用者</strong> <span class="aaz-role-task">把訊息整理成下週清單</span></span>
  </a></li>
</ul>
</div>

拿助手的回答對照原文。例如，會議紀錄沒寫負責人，待辦清單就不該多出一個名字。


<a id="從-stage-0-到-stage-8各章會做什麼"></a><a id="從-stage-0-到-stage-8另有-stage-75-閱讀站"></a>

## <img class="course-symbol" src="resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> 各章會做什麼？

讀完 Stage 0 就能做路線 A。路線 B、C 建議先讀完 Stage 0–3。

### Stage 0–3 · 共用基礎

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="stages/00-foundations.md" target="_self" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--setup" aria-hidden="true"></span>
    <span class="aaz-route-label">Stage 0</span>
    <span class="aaz-route-title">認識 AI 代理人</span>
    <span class="aaz-route-result">個人助手也算 AI Agent 嗎？看看它怎麼改行程，什麼事該先問你。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/01-llm-basics.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--model" aria-hidden="true"></span>
    <span class="aaz-route-label">Stage 1</span>
    <span class="aaz-route-title">認識語言模型</span>
    <span class="aaz-route-result">AI 代理人的「大腦」是什麼？看語言模型怎麼回答，哪些資訊得另外查。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/02-prompt-engineering.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--prompt" aria-hidden="true"></span>
    <span class="aaz-route-label">Stage 2</span>
    <span class="aaz-route-title">提示詞設計</span>
    <span class="aaz-route-result">怎麼說，助手才知道我要什麼？用東京行程練習寫提示詞，檢查每天安排得會不會太趕。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/tools-and-skills.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span>
    <span class="aaz-route-label">Stage 3</span>
    <span class="aaz-route-title">工具、連接、技能與記憶</span>
    <span class="aaz-route-result">用煮晚餐認識工具、連接、Skill 和記憶，再用一次步驟清單。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

<a id="路線-a--直接用-ai-agent"></a>
### 路線 A · 用 Personal Agent

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="tracks/personal/A1-read-messages.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--prompt" aria-hidden="true"></span>
    <span class="aaz-route-label">A1</span>
    <span class="aaz-route-title">交代事情</span>
    <span class="aaz-route-result">把一堆訊息排成下週清單，沒寫的標「待確認」。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="tracks/personal/A2-check-calendar.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--key" aria-hidden="true"></span>
    <span class="aaz-route-label">A2</span>
    <span class="aaz-route-title">連接與權限</span>
    <span class="aaz-route-result">跟行事曆對一次，找出撞到的時間，再收回權限。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="tracks/personal/A3-save-the-method.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--reading" aria-hidden="true"></span>
    <span class="aaz-route-label">A3</span>
    <span class="aaz-route-title">做成 Skill</span>
    <span class="aaz-route-result">用自己的語氣回訊息，再把做法存成 Skill。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="tracks/personal/A4-every-sunday.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--workflow" aria-hidden="true"></span>
    <span class="aaz-route-label">A4</span>
    <span class="aaz-route-title">串成流程</span>
    <span class="aaz-route-result">每週日先看行事曆、列出行程，傳訊息前等你決定。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

<a id="路線-b--用-coding-agent-開發"></a>
### 路線 B · 用 Coding Agent

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="tracks/cli/A1-cli-intro.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--knowledge-worker" aria-hidden="true"></span>
    <span class="aaz-route-label">B1</span>
    <span class="aaz-route-title">想清楚</span>
    <span class="aaz-route-result">請助手先問你問題，整理成說明，再做一個約飯網頁的草稿。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="tracks/cli/A2-cli-workflow.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--reading" aria-hidden="true"></span>
    <span class="aaz-route-label">B2</span>
    <span class="aaz-route-title">守規則</span>
    <span class="aaz-route-result">把約定存成規則檔，把核對步驟做成 Skill，一次補好一個功能。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/05-claude-code-ecosystem.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--integrate" aria-hidden="true"></span>
    <span class="aaz-route-label">B3</span>
    <span class="aaz-route-title">接工具</span>
    <span class="aaz-route-result">把 Google 表單的回覆匯進網頁，再讓助手自己去讀，只讀不改。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="tracks/cli/code-and-test.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--terminal" aria-hidden="true"></span>
    <span class="aaz-route-label">B4</span>
    <span class="aaz-route-title">串流程</span>
    <span class="aaz-route-result">從讀回覆到寫通知，一次交代完。該由你決定的事，它會停下來問。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/harness-and-loop.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--key" aria-hidden="true"></span>
    <span class="aaz-route-label">B、C 共用</span>
    <span class="aaz-route-title">邊界、Harness 與 Loop</span>
    <span class="aaz-route-result">畫好範圍，加一道自動檢查，沒過就再改，最多三次。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/review-and-trim.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--check" aria-hidden="true"></span>
    <span class="aaz-route-label">B、C 共用</span>
    <span class="aaz-route-title">挑錯與精簡規則</span>
    <span class="aaz-route-result">請另一個助手挑錯，把找到的錯寫成考題，再刪掉過時的規則。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="tracks/cli/A3-cli-production.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--check" aria-hidden="true"></span>
    <span class="aaz-route-label">B5</span>
    <span class="aaz-route-title">做完成</span>
    <span class="aaz-route-result">用六題考題修到全部通過，再請朋友當一次主辦人。GitHub 選做。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

<a id="路線-c--自己建一套-agentic-workflow"></a>
### 路線 C · 自己做 Agent

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="stages/03-tool-use-and-hello-agent.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span>
    <span class="aaz-route-label">C1</span>
    <span class="aaz-route-title">工具與迴圈</span>
    <span class="aaz-route-result">週末哪天適合出門？寫一個會自己查天氣的助手。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/06-memory-rag.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--memory" aria-hidden="true"></span>
    <span class="aaz-route-label">C2</span>
    <span class="aaz-route-title">查資料、記偏好</span>
    <span class="aaz-route-result">星光館幾點開門？先翻公告再回答。你的偏好，問過你才記。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/04-agent-frameworks.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--branches" aria-hidden="true"></span>
    <span class="aaz-route-label">C3</span>
    <span class="aaz-route-title">排流程</span>
    <span class="aaz-route-result">先列步驟，再照著查。寫好訊息，等你同意才送出。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/harness-and-loop.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--key" aria-hidden="true"></span>
    <span class="aaz-route-label">B、C 共用</span>
    <span class="aaz-route-title">邊界、Harness 與 Loop</span>
    <span class="aaz-route-result">流程跑起來以後，誰來檢查？試幾次就該停？</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/review-and-trim.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--check" aria-hidden="true"></span>
    <span class="aaz-route-label">B、C 共用</span>
    <span class="aaz-route-title">挑錯與精簡規則</span>
    <span class="aaz-route-result">請另一個助手挑錯，把找到的錯寫成考題，再刪掉過時的規則。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/07-multi-agent-production.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--launch" aria-hidden="true"></span>
    <span class="aaz-route-label">C4</span>
    <span class="aaz-route-title">上線</span>
    <span class="aaz-route-result">朋友問別的也答得對嗎？每次改完都用考題重考。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

### 選修

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="stages/07.5-advanced-agentic-concepts.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--researcher" aria-hidden="true"></span>
    <span class="aaz-route-label">選修</span>
    <span class="aaz-route-title">進階設計（給 B、C）</span>
    <span class="aaz-route-result">比較改動前後的錯誤、時間和費用。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/08-agent-interfaces.md" class="aaz-route-link">
    <span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span>
    <span class="aaz-route-label">選修</span>
    <span class="aaz-route-title">操作網頁與電腦</span>
    <span class="aaz-route-result">限制能操作的頁面和按鈕，從紀錄核對結果。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

## <img class="course-symbol" src="resources/ui/course/integrate.webp" width="28" height="28" align="absmiddle" alt=""> 認識這些 AI 工具與模型

看到不認識的名字，可以從這裡連到官方網站。

<ul class="aaz-brand-links" role="list">
<li><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="resources/ui/brands/claude.svg" alt="" width="24" height="24"> <strong>Anthropic · Claude Code</strong></a> · 在終端機用的程式開發助手。</li>
<li><a href="https://antigravity.google/"><img class="aaz-brand-icon" src="resources/ui/brands/antigravity.svg" alt="" width="24" height="24"> <strong>Google Antigravity</strong></a> · AI 程式工作環境。</li>
<li><a href="https://gemini.google.com/"><img class="aaz-brand-icon" src="resources/ui/brands/gemini.svg" alt="" width="24" height="24"> <strong>Gemini</strong></a> · Google 的 AI 助手和模型系列。</li>
<li><a href="https://openai.com/codex/"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" src="resources/ui/brands/openai.svg" alt="" width="24" height="24"></picture> <strong>OpenAI</strong></a> · GPT 模型與 Codex。</li>
<li><a href="https://www.deepseek.com/"><img class="aaz-brand-icon" src="resources/ui/brands/deepseek.svg" alt="" width="24" height="24"> <strong>DeepSeek</strong></a> · 可以寫程式呼叫的語言模型。</li>
<li><a href="https://hermesagent.com/docs/"><img class="aaz-brand-icon" src="resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24"> <strong>Hermes Agent</strong></a> · 可在本機執行的 AI 助手。</li>
<li><a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="24" height="24" /> <strong>Meta Muse</strong></a> · 能連接不同 App 的個人助手。</li>
<li><a href="https://grok.com/product/bot"><img class="aaz-brand-icon" src="resources/ui/brands/grok-bot.png" alt="" width="24" height="24" /> <strong>Grok Bot</strong></a> · 可接手多步工作的 Agent。</li>
</ul>

</div>
