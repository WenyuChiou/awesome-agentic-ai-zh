# 學習進度追蹤 / Progress Tracker

> **繁體中文** | [简体中文](./PROGRESS.zh-Hans.md) | [English](./PROGRESS.en.md)

想用現成的助手？選 **Track A**，用 App 或終端機都可以。想自己做工具？選 **Track B**。

**怎麼用這份清單**

1. 第一次接觸 AI 代理人？從 [Stage 0](stages/00-foundations.md) 開始。想直接試用 App？先[核對一則提醒](branches/for-everyday-users.md#reminder-practice)。
2. 看這一章的**學習目標**和進入條件，做第一個練習。
3. 通過章末的**自我檢查**，再回來打勾。可以複製這份清單，或在 GitHub 複製專案（Fork）。**進度留給自己看，不用交作業。**

> 還沒決定？先看 [`README.md`](README.md) 的兩條學習路線。[`branches/DESIGN.md`](branches/DESIGN.md) 介紹各種角色的學法。有問題可以到 [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions) 提問。

---

## Track A · 只用 App

- [ ] 我能[核對提醒草稿](branches/for-everyday-users.md#reminder-practice)，確認助手沒猜時間、沒送出。
- [ ] **選做**　我用[虛構行程](branches/for-everyday-users.md#agent-permissions)試過。時間對不上時，助手會問我，不會自己改行程。

會核對草稿就可以[做比價專題](CAPSTONE.md#track-a-project)，不用學終端機。

<a id="共用基礎兩條軌道都要"></a>

<a id="共用基礎終端機和開發課程"></a>

## 共用基礎

這三章用手機就能學。想寫程式，再看當中的程式範例。

- [ ] **Stage 0 — 認識 AI 代理人** · [`stages/00-foundations.md`](stages/00-foundations.md)
  舉例說明什麼是個人 AI 代理人。用三筆餐費算出花了多少、能報多少。

- [ ] **Stage 1 — 認識語言模型** · [`stages/01-llm-basics.md`](stages/01-llm-basics.md)
  我能說明為什麼提到下雨，模型更容易想到雨傘，也知道休館日要去哪裡查。

- [ ] **Stage 2 — Prompt 設計** · [`stages/02-prompt-engineering.md`](stages/02-prompt-engineering.md)
  用提示詞排東京行程，再改一個條件，核對結果。

---

## Track A — CLI Power User

> 這是 Track A 的終端機課程。學完 Stage 0–2，再從 A1 開始練習改檔、核對結果。只用 App 可以跳過這一段。

- [ ] **A1 — CLI Agent 入門 + 選擇** · [`tracks/cli/A1-cli-intro.md`](tracks/cli/A1-cli-intro.md)
- [ ] **A2 — CLI Workflow Patterns** · [`tracks/cli/A2-cli-workflow.md`](tracks/cli/A2-cli-workflow.md)
- [ ] **Stage 5 — Claude Code 生態（核心 5.1–5.4）** · [`stages/05-claude-code-ecosystem.md`](stages/05-claude-code-ecosystem.md)
- [ ] **A3 — Integration & Production** · [`tracks/cli/A3-cli-production.md`](tracks/cli/A3-cli-production.md)
- [ ] **Stage 8 — Agent 操作介面（Track A 選修，建議在 A3 後學）** · [`stages/08-agent-interfaces.md`](stages/08-agent-interfaces.md)

---

## Track B — Agent Builder

> 想自己打造助手？先讓它用一個工具，再試著把幾個步驟接成工作流程。

- [ ] **Stage 3 — 工具使用與第一個 Agent Loop** ⭐ · [`stages/03-tool-use-and-hello-agent.md`](stages/03-tool-use-and-hello-agent.md)
- [ ] **Stage 4 — Workflow Graph 與 Agent 框架** · [`stages/04-agent-frameworks.md`](stages/04-agent-frameworks.md)
- [ ] **Stage 5 — Claude Code 生態** ⭐⭐(兩軌共用)· [`stages/05-claude-code-ecosystem.md`](stages/05-claude-code-ecosystem.md#track-b-start)
  從 5.5 開始，分頭查景點資料，核對來源。
- [ ] **Stage 6 — 上下文管理:RAG 與 Memory** · [`stages/06-memory-rag.md`](stages/06-memory-rag.md)
- [ ] **Stage 7 — Agent 上線工程：可測、可看、可停、可恢復** · [`stages/07-multi-agent-production.md`](stages/07-multi-agent-production.md)
- [ ] **Stage 7.5 — 進階 Agentic 概念（選修）** · [`stages/07.5-advanced-agentic-concepts.md`](stages/07.5-advanced-agentic-concepts.md)
- [ ] **Stage 8 — Agent 操作介面（Track B 主線）** · [`stages/08-agent-interfaces.md`](stages/08-agent-interfaces.md)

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

- [ ] **Track A Capstone** — 我核對了兩批信和商品頁，更新同一份 Excel，能說明兩版週報為什麼不同。 [Track A](CAPSTONE.md#track-a-project)
- [ ] **Track B Capstone** — 我做了一個比價工具。它會等我確認才改表。更新失敗能回到上一版。別人照著做也能得到一樣的結果。 [Track B](CAPSTONE.md#track-b-project)

---

<a id="一條最短可行路線如果你只想要一個建議"></a>

## 建議的學習順序

只用 App？在 Track A 核對一則提醒草稿後，就能做比價專題。

想用終端機或自己做工具？先學 `Stage 0 → Stage 1 → Stage 2`，再選一條路線。

- **Track A**（終端機）　`A1 → A2 → Stage 5 → A3`。通過 A3 就能做比價專題。想讓助手操作網頁，再選修 Stage 8。
- **Track B**（自己做工具）　`Stage 3 → Stage 4 → Stage 5 → Stage 6 → Stage 7 → Stage 8`。Stage 7.5 選修。

可以挑一個角色練習，也可以直接看[結業專題（Capstone）](CAPSTONE.md)。

---

> 如果某一項還做不到，回到那一章，對照自我檢查再練一次。
