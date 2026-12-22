# 學習進度追蹤 / Progress Tracker

> **繁體中文** | [简体中文](./PROGRESS.zh-Hans.md) | [English](./PROGRESS.en.md)

先學共用基礎，再選一條路線。想直接用助手選 **路線 A**，想請助手改檔案或寫程式選 **路線 B**，想自己做一套流程選 **路線 C**。

**怎麼用這份清單**

1. 第一次接觸 AI 代理人？從 [Stage 0](stages/00-foundations.md) 開始。想直接試用 App？先[核對一則提醒](branches/for-everyday-users.md#reminder-practice)。
2. 看這一章的**學習目標**和進入條件，做第一個練習。
3. 通過章末的**自我檢查**，再回來打勾。可以複製這份清單，或在 GitHub 複製專案（Fork）。**進度留給自己看，不用交作業。**

> 還沒決定？先看 [`README.md`](README.md) 的三條學習路線。[`branches/DESIGN.md`](branches/DESIGN.md) 介紹各種角色的學法。有問題可以到 [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions) 提問。

---

<a id="track-a--只用-app"></a>
## 路線 A · 直接用 AI Agent

- [ ] 我能[核對提醒草稿](branches/for-everyday-users.md#reminder-practice)，確認助手沒猜時間、沒送出。（A1）
- [ ] 我能說出[哪些權限這次用不到](branches/for-everyday-users.md#agent-permissions)。時間對不上時，助手會問我。（A2）
- [ ] 我把一件常做的事[做成 Skill](branches/for-everyday-users.md#make-a-skill)，換人換時間也做得對。（A3）
- [ ] 我把幾個步驟[串成一套流程](branches/for-everyday-users.md#build-a-workflow)，該問我時會停下來。（A4）

做完 A1 就可以[做比價專題](CAPSTONE.md#track-a-project)，不用學終端機。

<a id="共用基礎兩條軌道都要"></a>

<a id="共用基礎終端機和開發課程"></a>

## 共用基礎

這四章用手機就能學。想寫程式，再看當中的程式範例。

- [ ] **Stage 0 — 認識 AI 代理人** · [`stages/00-foundations.md`](stages/00-foundations.md)
  舉例說明什麼是個人 AI 代理人。用三筆餐費算出花了多少、能報多少。

- [ ] **Stage 1 — 認識語言模型** · [`stages/01-llm-basics.md`](stages/01-llm-basics.md)
  我能說明為什麼提到下雨，模型更容易想到雨傘，也知道休館日要去哪裡查。

- [ ] **Stage 2 — Prompt 設計** · [`stages/02-prompt-engineering.md`](stages/02-prompt-engineering.md)
  用提示詞排東京行程，再改一個條件，核對結果。

- [ ] **Stage 3 — 工具、連接、技能與記憶** · [`stages/tools-and-skills.md`](stages/tools-and-skills.md)
  我能分清哪些事要用工具、連帳號或先問我，也用過一次步驟卡。

---

<a id="track-a--cli-power-user"></a>

## 路線 B — 請助手改檔案、檢查修改

想讓助手讀檔、改檔，從 B1 開始。

- [ ] **[B1](tracks/cli/A1-cli-intro.md)** 我能讓助手只改一行，再把檔案還原。
- [ ] **[B2](tracks/cli/code-and-test.md)** 我能用測試確認程式修好了，也能回到存檔點。
- [ ] **[B3](tracks/cli/A2-cli-workflow.md)** 我能用同一條規則整理兩則通知。
- [ ] **[B4 · 5.1–5.4](stages/05-claude-code-ecosystem.md)** 我能把檢查步驟寫成操作卡，讓同學找出講義少了哪一步。
- [ ] **B、C 共用** 我說得出哪些動作要先問我（[設邊界](resources/agent-security.md)），也知道試到第幾次該停（[跑 Loop](stages/07-multi-agent-production.md#-loop-engineering--讓-agent-做看改而且知道何時停)）。
- [ ] **[B5](tracks/cli/A3-cli-production.md)** 我能看懂兩份檢查報告，說出哪個連結要改。
- [ ] **[操作網頁](stages/08-agent-interfaces.md)**（選修，建議在 B5 後學）我能說出助手操作瀏覽器時，哪些步驟要先問我。

---

## 路線 C — 自己建一套 Agentic Workflow

> 想自己打造助手？先讓它用一個工具，再試著把幾個步驟接成工作流程。

- [ ] **C1 — 工具使用與第一個 Agent Loop** ⭐ · [`stages/03-tool-use-and-hello-agent.md`](stages/03-tool-use-and-hello-agent.md)
- [ ] **C2 — 記憶與 RAG** · [`stages/06-memory-rag.md`](stages/06-memory-rag.md)
- [ ] **C3 — Workflow Graph 與 Agent 框架** · [`stages/04-agent-frameworks.md`](stages/04-agent-frameworks.md)
- [ ] **B、C 共用** 我能替自己的流程寫好[邊界](resources/agent-security.md)、[Harness](stages/07-multi-agent-production.md#agent-harness)和[停下來的條件](stages/07-multi-agent-production.md#-loop-engineering--讓-agent-做看改而且知道何時停)。
- [ ] **C4 — Agent 上線工程：可測、可看、可停、可恢復** · [`stages/07-multi-agent-production.md`](stages/07-multi-agent-production.md)
- [ ] **B4 — 分工查資料（選修，和路線 B 共用）** · [`stages/05-claude-code-ecosystem.md`](stages/05-claude-code-ecosystem.md#track-b-start)
  從 5.5 開始，分頭查景點資料，核對來源。
- [ ] **進階設計（選修，B、C 共用）** · [`stages/07.5-advanced-agentic-concepts.md`](stages/07.5-advanced-agentic-concepts.md)
- [ ] **操作網頁與電腦（選修）** · [`stages/08-agent-interfaces.md`](stages/08-agent-interfaces.md)

---

<a id="選一條-audience-branch對應你的身分"></a>

## 依角色挑練習

> 挑一個跟你工作或生活有關的角色，試著把剛學到的方法用在自己的事情上。

- [ ] <img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" alt=""> **研究人員** · [`branches/for-researcher.md`](branches/for-researcher.md)
- [ ] <img class="course-symbol" src="resources/ui/course/developer.webp" width="28" height="28" alt=""> **開發者** · [`branches/for-developer.md`](branches/for-developer.md)
- [ ] <img class="course-symbol" src="resources/ui/course/teacher.webp" width="28" height="28" alt=""> **教師** · [`branches/for-teacher.md`](branches/for-teacher.md)
- [ ] <img class="course-symbol" src="resources/ui/course/knowledge-worker.webp" width="28" height="28" alt=""> **知識工作者** · [`branches/for-knowledge-worker.md`](branches/for-knowledge-worker.md)
- [ ] <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" alt=""> **日常使用者** · [`branches/for-everyday-users.md`](branches/for-everyday-users.md)

---

## 結業專題 / Capstone

結業專題選一條路線就好。 [看題目和評分表](CAPSTONE.md)

- [ ] **路線 A、B 專題** — 我核對了兩批信和商品頁，更新同一份 Excel，能說明兩版週報為什麼不同。 [看題目](CAPSTONE.md#track-a-project)
- [ ] **路線 C 專題** — 我做了一個比價工具。它會等我確認才改表。更新失敗能回到上一版。別人照著做也能得到一樣的結果。 [看題目](CAPSTONE.md#track-b-project)

---

<a id="一條最短可行路線如果你只想要一個建議"></a>

## 建議的學習順序

先學共用基礎 `Stage 0 → 1 → 2 → 3`，再選一條路線。

- **路線 A**（直接用助手）　`A1 → A2 → A3 → A4`。做完 A1 就能做比價專題。
- **路線 B**（請助手改檔案、寫程式）　`B1 → B3 → B4 → B5`。通過 B5 就能做比價專題。B2 還在寫。
- **路線 C**（自己做一套流程）　`C1 → C2 → C3 → C4`。C5 選修。

想讓助手操作網頁，三條路線都可以選修[最後一章](stages/08-agent-interfaces.md)。

可以挑一個角色練習，也可以直接看[結業專題（Capstone）](CAPSTONE.md)。

---

> 如果某一項還做不到，回到那一章，對照自我檢查再練一次。
