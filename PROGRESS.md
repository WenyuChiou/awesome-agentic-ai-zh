# 學習進度追蹤 / Progress Tracker

> **繁體中文** | [简体中文](./PROGRESS.zh-Hans.md) | [English](./PROGRESS.en.md)

先學共用基礎，再選一條路線。想用手機交代小事選 **路線 A**，想請助手改檔案或寫程式選 **路線 B**，想自己做 Agent 選 **路線 C**。

**怎麼用這份清單**

1. 第一次接觸 AI 代理人？從 [Stage 0](stages/00-foundations.md) 開始。想直接試用 App？先[讀一封改期信](branches/for-everyday-users.md#reminder-practice)。
2. 看這一章的**學習目標**和進入條件，做第一個練習。
3. 把清單複製到自己的筆記，或在 GitHub 複製專案（Fork）。通過章末的**自我檢查**，就在自己的副本打勾。**進度留給自己看，不用交作業。**

> 還沒決定？比較[三條學習路線](README.md#-課程地圖)，或挑一個[跟工作有關的練習](#依角色挑練習)。有問題可以到 [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions) 提問。

---

<a id="共用基礎兩條軌道都要"></a>
<a id="共用基礎終端機和開發課程"></a>

## 共用基礎

這四章用手機就能學。想寫程式，再看當中的程式範例。

- [ ] [**Stage 0 — 認識 AI 代理人**](stages/00-foundations.md)　我能舉例說明什麼是個人助手，也用三筆餐費算出花了多少、能報多少。
- [ ] [**Stage 1 — 認識語言模型**](stages/01-llm-basics.md)　我能說明為什麼提到下雨，模型更容易想到雨傘，也知道休館日要去哪裡查。
- [ ] [**Stage 2 — 提示詞設計**](stages/02-prompt-engineering.md)　我用提示詞排過東京行程，改了一個條件，再核對結果。
- [ ] [**Stage 3 — 工具、連接、技能與記憶**](stages/tools-and-skills.md)　我知道助手什麼時候要用工具、連帳號，什麼時候該先問我。換一道菜，也能照著同一份步驟清單找出缺的食材。

---

<a id="track-a--只用-app"></a>
<a id="路線-a--直接用-ai-agent"></a>
## 路線 A · 用 Personal Agent

- [ ] 我能[找出客戶的兩個問題](branches/for-everyday-users.md#reminder-practice)，看出還缺哪些資料。（A1）
- [ ] 我知道[查空檔要開哪些權限](branches/for-everyday-users.md#agent-permissions)，也能從合約查到費用。（A2）
- [ ] 我能[把回信的做法寫成 Skill](branches/for-everyday-users.md#make-a-skill)，參考語氣又不會照抄舊報價。（A3）
- [ ] 我會在[收到回信後再查時間](branches/for-everyday-users.md#build-a-workflow)，遇到衝突就保留原預約。（A4）

做完 A1 就可以做專題，[用助手比價](CAPSTONE.md#track-a-project)，不用學終端機。

---

<a id="track-a--cli-power-user"></a>

<a id="track-a--讓助手讀檔和檢查修改"></a>
<a id="路線-b--用-coding-agent-開發"></a>
## 路線 B · 用 Coding Agent

從 B1 開始，跟助手一起改同一個開源離線記帳本。Git 和 Python 都是選做。

- [ ] **[B1](tracks/cli/A1-cli-intro.md)** 我能還原助手改的錯字。記帳本裡的三筆餐費合計 360 元，可報帳 210 元。
- [ ] **[B2](tracks/cli/A2-cli-workflow.md)** 我把退款記成負數，用 `check-ledger` 這個 Skill 核對分類、淨支出和可報帳金額。
- [ ] **[B3](stages/05-claude-code-ecosystem.md)** 我先預覽模擬帳單，確認後才匯入 CSV 檔。再匯入一次，沒有重複入帳。唯讀 MCP 連接選做。
- [ ] **[B4](tracks/cli/code-and-test.md)** 我用記帳明細算出當月總額，和月報核對。也可以請兩個助手分頭查。
- [ ] **[B、C 共用](stages/harness-and-loop.md)** 我知道助手能改哪些檔案、什麼時候要先問我，試幾次該停。
- [ ] **[B、C 共用（第二頁）](stages/review-and-trim.md)** 我請另一個助手找出可能漏掉的情況，也自己核對過。
- [ ] **[B5](tracks/cli/A3-cli-production.md)** 我換一份模擬帳單驗證結果，能備份、還原再核對，也知道分享程式時要附上授權，拿掉私人資料。GitHub 選做。
- [ ] **[操作網頁](stages/08-agent-interfaces.md)**（選修，建議在 B5 後學）我能說出助手操作瀏覽器時，哪些步驟要先問我。

---

<a id="track-b--agent-builder"></a>
<a id="路線-c--自己建一套-agentic-workflow"></a>
## 路線 C · 自己做 Agent

> 想自己打造助手？先讓它用一個工具，再試著把幾個步驟接成工作流程。

- [ ] [**C1 — 工具使用與第一個 Agent Loop**](stages/03-tool-use-and-hello-agent.md)　我說得出 26°C 從哪裡來，也看過一次請求被擋下。
- [ ] [**C2 — 查資料、記偏好**](stages/06-memory-rag.md)　我的助手先找公告再回答，也只存我同意的偏好。
- [ ] [**C3 — 排流程：Workflow Graph 與 Agent 框架**](stages/04-agent-frameworks.md)　我畫得出每一步由誰決定，也跑過五題離線測試。
- [ ] **[B、C 共用](stages/harness-and-loop.md)** 我能替自己的流程寫好邊界、檢查和停下來的條件。
- [ ] **[B、C 共用（第二頁）](stages/review-and-trim.md)** 我請另一個助手挑過錯，也試過少寫一句系統提示。
- [ ] [**C4 — Agent 上線工程：可測、可看、可停、可恢復**](stages/07-multi-agent-production.md)　我查得到每次執行的紀錄。沒核准就不發布，重跑也不會多發一次。
- [ ] [**B3 — 分工查資料（取自路線 B，在這裡可選做）**](stages/05-claude-code-ecosystem.md#track-b-start)　請另一個助手查資料前，我知道要先確認哪三件事。
- [ ] [**進階設計（選修，B、C 共用）**](stages/07.5-advanced-agentic-concepts.md)　我能說出多加一道檢查值不值得。
- [ ] [**操作網頁與電腦（選修）**](stages/08-agent-interfaces.md)　我知道哪些網頁操作要先問我，也看得懂執行紀錄。

---

<a id="選一條-audience-branch對應你的身分"></a>

## 依角色挑練習

> 挑一個跟你工作或生活有關的角色，試著把剛學到的方法用在自己的事情上。

- [ ] <img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" align="absmiddle" alt=""> [**研究人員**](branches/for-researcher.md)
- [ ] <img class="course-symbol" src="resources/ui/course/developer.webp" width="28" height="28" align="absmiddle" alt=""> [**開發者**](branches/for-developer.md)
- [ ] <img class="course-symbol" src="resources/ui/course/teacher.webp" width="28" height="28" align="absmiddle" alt=""> [**教師**](branches/for-teacher.md)
- [ ] <img class="course-symbol" src="resources/ui/course/knowledge-worker.webp" width="28" height="28" align="absmiddle" alt=""> [**知識工作者**](branches/for-knowledge-worker.md)
- [ ] <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> [**日常使用者**](branches/for-everyday-users.md)

---

## 結業專題 / Capstone

結業專題選一條路線就好。[看題目和評分表](CAPSTONE.md)

- [ ] **路線 A、B 專題** — 我核對了兩批信和商品頁，更新同一份 Excel，能說明兩版週報為什麼不同。[看題目](CAPSTONE.md#track-a-project)
- [ ] **路線 C 專題** — 我做了一個比價工具。它會等我確認才改表。更新失敗能回到上一版。別人照著做也能得到一樣的結果。[看題目](CAPSTONE.md#track-b-project)

---

<a id="一條最短可行路線如果你只想要一個建議"></a>

## 建議的學習順序

先學共用基礎 `Stage 0 → 1 → 2 → 3`，再選一條路線。

- **路線 A**（用 Personal Agent）　`A1 → A2 → A3 → A4`。做完 A1 就能做專題「用助手比價」，A1–A4 都做過會更順。
- **路線 B**（用 Coding Agent）　`B1 → B2 → B3 → B4 → B、C 共用 → B5`。通過 B5 就能做專題「用助手比價」。
- **路線 C**（自己做 Agent）　`C1 → C2 → C3 → B、C 共用 → C4`。進階設計選修。

想讓助手操作網頁，三條路線都可以選修[最後一章](stages/08-agent-interfaces.md)。

可以挑一個角色練習，也可以直接看[結業專題（Capstone）](CAPSTONE.md)。

---

> 如果某一項還做不到，回到那一章，對照自我檢查再練一次。
