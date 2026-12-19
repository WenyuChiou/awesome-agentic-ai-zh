# 學習進度追蹤 / Progress Tracker

> **繁體中文** | [简体中文](./PROGRESS.zh-Hans.md) | [English](./PROGRESS.en.md)

複製這份清單，或在 GitHub 上複製整個專案（Fork）。每完成一章就打個勾，下次打開就知道從哪裡繼續。**進度留給自己看，不用交作業。**

**怎麼用**:

1. 點章節名稱，先看**學習目標**和進入條件。
2. 通過章末的**自我檢查**後，再勾選這一章。
3. 想用現成的助手，選 Track A。想自己打造助手，選 Track B。再挑一個適合你的角色練習。

> 還沒決定？先看 [`README.md`](README.md) 的兩條學習路線。[`branches/DESIGN.md`](branches/DESIGN.md) 介紹各種角色的學法。有問題可以到 [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions) 提問。

---

## 共用基礎(兩條軌道都要)

- [ ] **Stage 0 — 基礎準備** · [`stages/00-foundations.md`](stages/00-foundations.md)
  先做自我檢查，看看哪些基礎需要補。

- [ ] **Stage 1 — LLM 基礎** · [`stages/01-llm-basics.md`](stages/01-llm-basics.md)
  試著用程式向模型提問，再做章末的自我檢查。

- [ ] **Stage 2 — Prompt 設計** · [`stages/02-prompt-engineering.md`](stages/02-prompt-engineering.md)
  比較有無範例時的回答，再做章末的自我檢查。

---

## Track A — CLI Power User

> 想用現成的助手改檔案、檢查結果？從 A1 開始。只想用 App 的話，可以直接挑下面的角色練習。

- [ ] **A1 — CLI Agent 入門 + 選擇** · [`tracks/cli/A1-cli-intro.md`](tracks/cli/A1-cli-intro.md)
- [ ] **A2 — CLI Workflow Patterns** · [`tracks/cli/A2-cli-workflow.md`](tracks/cli/A2-cli-workflow.md)
- [ ] **Stage 5 — Claude Code 生態(兩軌共用)** · [`stages/05-claude-code-ecosystem.md`](stages/05-claude-code-ecosystem.md)
- [ ] **A3 — Integration & Production** · [`tracks/cli/A3-cli-production.md`](tracks/cli/A3-cli-production.md)
- [ ] **Stage 8 — Agent 操作介面（Track A 選修，建議在 A3 後學）** · [`stages/08-agent-interfaces.md`](stages/08-agent-interfaces.md)

---

## Track B — Agent Builder

> 想自己打造助手？先讓它用一個工具，再試著把幾個步驟接成工作流程。

- [ ] **Stage 3 — 工具使用與第一個 Agent Loop** ⭐ · [`stages/03-tool-use-and-hello-agent.md`](stages/03-tool-use-and-hello-agent.md)
- [ ] **Stage 4 — Workflow Graph 與 Agent 框架** · [`stages/04-agent-frameworks.md`](stages/04-agent-frameworks.md)
- [ ] **Stage 5 — Claude Code 生態** ⭐⭐(兩軌共用)· [`stages/05-claude-code-ecosystem.md`](stages/05-claude-code-ecosystem.md)
- [ ] **Stage 6 — 上下文管理:RAG 與 Memory** · [`stages/06-memory-rag.md`](stages/06-memory-rag.md)
- [ ] **Stage 7 — Agent 上線工程：可測、可看、可停、可恢復** · [`stages/07-multi-agent-production.md`](stages/07-multi-agent-production.md)
- [ ] **Stage 7.5 — 進階 Agentic 概念** · [`stages/07.5-advanced-agentic-concepts.md`](stages/07.5-advanced-agentic-concepts.md)
- [ ] **Stage 8 — Agent 操作介面(兩軌共用)** · [`stages/08-agent-interfaces.md`](stages/08-agent-interfaces.md)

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

做完專題，對照評分表看看自己做得如何。題目、開始前要會的事和四級評分標準都在 [`CAPSTONE.md`](CAPSTONE.md)。

- [ ] **Track A Capstone** — 我核對了兩批信和商品頁，更新同一份 Excel，能說明兩版週報為什麼不同。 · [`CAPSTONE.md`](CAPSTONE.md)
- [ ] **Track B Capstone** — 我做了一個比價工具，測過核准和復原。另一個人能重現結果。 · [`CAPSTONE.md`](CAPSTONE.md)

---

<a id="一條最短可行路線如果你只想要一個建議"></a>

## 建議的學習順序

想照著順序學，可以從這裡開始。

先學 `Stage 0 → Stage 1 → Stage 2`，再選一條路線。

- **Track A** 依序學 `A1 → A2 → Stage 5 → A3 → Stage 8`。通過 A3 就可以開始專題，建議接著學 Stage 8。
- **Track B** 依序學 `Stage 3 → Stage 4 → Stage 5 → Stage 6 → Stage 7 → 7.5 → 8`。要做專題，記得完成 Stage 7.5。

接著挑一個角色練習，再看[結業專題（Capstone）](CAPSTONE.md)。

---

> 如果某一項還做不到，回到那一章，對照自我檢查再練一次。
