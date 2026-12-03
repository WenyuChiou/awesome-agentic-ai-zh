---
hide:

  - navigation
  - toc
---

<div class="aaz-hero" markdown>
<span class="aaz-repo">github.com / WenyuChiou / awesome-agentic-ai-zh</span>

# AI Agent 學習地圖

<p class="aaz-tagline">從「LLM 是什麼、token 怎麼算」,一路走到自己打造多 agent 系統。</p>

<div class="aaz-cta" markdown>
[:material-rocket-launch: 做第一份作業](stages/00-foundations.md#first-local-exercise){ .md-button .md-button--primary }
[:material-map-outline: 完整路線圖](ROADMAP.md){ .md-button }
</div>

<div class="aaz-langs"><a href="/awesome-agentic-ai-zh/">繁體中文</a><a href="/awesome-agentic-ai-zh/zh-Hans/">简体中文</a><a href="/awesome-agentic-ai-zh/en/">English</a></div>
</div>

<div class="aaz-stats" markdown>
<div class="aaz-stat"><span class="aaz-num">10</span><span class="aaz-lbl">學習站</span></div>
<div class="aaz-stat"><span class="aaz-num">精選</span><span class="aaz-lbl">專案</span></div>
<div class="aaz-stat"><span class="aaz-num">動手</span><span class="aaz-lbl">練習</span></div>
<div class="aaz-stat"><span class="aaz-num">3</span><span class="aaz-lbl">語言</span></div>
</div>

## 🤖 先懂一件事：AI Agent 是什麼？

**AI Agent**（AI 代理人）是能為了人的目標，自己判斷下一步並採取行動的 AI 系統。人給它目標後，它會看目前情況、必要時使用工具，再依結果繼續、修正、停止，或把控制權交還給人；它可以自動替人完成工作，但只能在規則與權限內行動。

## 選一條學習路線

<div class="grid cards" markdown>

-   :material-console:{ .lg .middle } __Track A — CLI 高手__

    ---

    把 Claude Code 這類 CLI agent 用到極致:工作流、production 化。

    [:octicons-arrow-right-24: 從 A1 開始](tracks/cli/A1-cli-intro.md)

-   :material-robot:{ .lg .middle } __Track B — Agent 建構者__

    ---

    從工具呼叫,一路寫到多 agent 協作、寫自己的 MCP server。

    [:octicons-arrow-right-24: 從 Stage 3 開始](stages/03-tool-use-and-hello-agent.md)

</div>

## 從 Stage 0 到 Stage 8，另有 Stage 7.5 閱讀站

<div class="grid cards" markdown>

-   :material-school-outline:{ .lg .middle } __Stage 0 — 基礎準備__

    ---

    先確認 Python、Git、API 是否準備好；會了就跳過。

    [:octicons-arrow-right-24: 進入](stages/00-foundations.md)

-   :material-message-text:{ .lg .middle } __Stage 1 — LLM 基礎__

    ---

    token、context、模型怎麼挑。

    [:octicons-arrow-right-24: 進入](stages/01-llm-basics.md)

-   :material-pencil:{ .lg .middle } __Stage 2 — Prompt 設計__

    ---

    把需求講清楚,讓模型穩定產出。

    [:octicons-arrow-right-24: 進入](stages/02-prompt-engineering.md)

-   :material-tools:{ .lg .middle } __Stage 3 — 工具使用與第一個 Agent Loop__

    ---

    讓 LLM 會用工具,寫出第一個 agent。

    [:octicons-arrow-right-24: 進入](stages/03-tool-use-and-hello-agent.md)

-   :material-view-grid:{ .lg .middle } __Stage 4 — Workflow Graph 與 Agent 框架__

    ---

    LangGraph、AutoGen、Agents SDK 怎麼選。

    [:octicons-arrow-right-24: 進入](stages/04-agent-frameworks.md)

-   :material-console:{ .lg .middle } __Stage 5 — Claude Code 生態__

    ---

    CLI agent、MCP、Skills、subagent。

    [:octicons-arrow-right-24: 進入](stages/05-claude-code-ecosystem.md)

-   :material-database:{ .lg .middle } __Stage 6 — 記憶 / RAG__

    ---

    讓 agent 記得住、查得到。

    [:octicons-arrow-right-24: 進入](stages/06-memory-rag.md)

-   :material-account-group:{ .lg .middle } __Stage 7 — Agent Production Engineering__

    ---

    把 loop、workflow graph、harness 與多 agent 協作做得穩定。

    [:octicons-arrow-right-24: 進入](stages/07-multi-agent-production.md)

-   :material-book-open-page-variant:{ .lg .middle } __Stage 7.5 — 進階概念閱讀站__

    ---

    一次挑一個進階概念，判斷系統是否真的需要。

    [:octicons-arrow-right-24: 進入](stages/07.5-advanced-agentic-concepts.md)

-   :material-power-plug:{ .lg .middle } __Stage 8 — Agent 介面__

    ---

    Computer Use、Browser Use、Sandbox。

    [:octicons-arrow-right-24: 進入](stages/08-agent-interfaces.md)

</div>

---

三語對照、每階段附動手練習。想看完整介紹與目錄 → [專案說明](README.md)。
