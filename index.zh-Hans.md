---
hide:

  - navigation
  - toc
---

<div class="aaz-hero" markdown>
<span class="aaz-repo">github.com / WenyuChiou / awesome-agentic-ai-zh</span>

# AI Agent 学习地图

<p class="aaz-tagline">从“LLM 是什么、token 怎么算”,一路走到自己打造多 agent 系统。</p>

<div class="aaz-cta" markdown>
[:material-rocket-launch: 做第一份作业](stages/00-foundations.zh-Hans.md#first-local-exercise){ .md-button .md-button--primary }
[:material-map-outline: 完整路线图](ROADMAP.zh-Hans.md){ .md-button }
</div>

<div class="aaz-langs"><a href="/awesome-agentic-ai-zh/">繁體中文</a><a href="/awesome-agentic-ai-zh/zh-Hans/">简体中文</a><a href="/awesome-agentic-ai-zh/en/">English</a></div>
</div>

<div class="aaz-stats" markdown>
<div class="aaz-stat"><span class="aaz-num">10</span><span class="aaz-lbl">学习站</span></div>
<div class="aaz-stat"><span class="aaz-num">精选</span><span class="aaz-lbl">项目</span></div>
<div class="aaz-stat"><span class="aaz-num">动手</span><span class="aaz-lbl">练习</span></div>
<div class="aaz-stat"><span class="aaz-num">3</span><span class="aaz-lbl">语言</span></div>
</div>

## 🤖 先懂一件事：AI Agent 是什么？

**AI Agent**（AI 智能体）是能为了人的目标，自己判断下一步并采取行动的 AI 系统。人给它目标后，它会读取当前情况、需要时使用工具，再根据结果继续、修正、停止，或把控制权交还给人；它可以自动替人完成工作，但只能在规则和权限内行动。

## 选一条学习路线

<div class="grid cards" markdown>

-   :material-console:{ .lg .middle } __Track A — CLI 高手__

    ---

    把 Claude Code 这类 CLI agent 用到极致:工作流、production 化。

    [:octicons-arrow-right-24: 从 A1 开始](tracks/cli/A1-cli-intro.zh-Hans.md)

-   :material-robot:{ .lg .middle } __Track B — Agent 建构者__

    ---

    从工具调用,一路写到多 agent 协作、写自己的 MCP server。

    [:octicons-arrow-right-24: 从 Stage 3 开始](stages/03-tool-use-and-hello-agent.zh-Hans.md)

</div>

## 从 Stage 0 到 Stage 8，另有 Stage 7.5 阅读站

<div class="grid cards" markdown>

-   :material-school-outline:{ .lg .middle } __Stage 0 — 基础准备__

    ---

    先确认 Python、Git、API 是否准备好；会了就跳过。

    [:octicons-arrow-right-24: 进入](stages/00-foundations.zh-Hans.md)

-   :material-message-text:{ .lg .middle } __Stage 1 — LLM 基础__

    ---

    token、context、模型怎么挑。

    [:octicons-arrow-right-24: 进入](stages/01-llm-basics.zh-Hans.md)

-   :material-pencil:{ .lg .middle } __Stage 2 — Prompt 设计__

    ---

    把需求讲清楚,让模型稳定产出。

    [:octicons-arrow-right-24: 进入](stages/02-prompt-engineering.zh-Hans.md)

-   :material-tools:{ .lg .middle } __Stage 3 — 工具使用与第一个 Agent Loop__

    ---

    让 LLM 会用工具,写出第一个 agent。

    [:octicons-arrow-right-24: 进入](stages/03-tool-use-and-hello-agent.zh-Hans.md)

-   :material-view-grid:{ .lg .middle } __Stage 4 — Workflow Graph 与 Agent 框架__

    ---

    LangGraph、AutoGen、Agents SDK 怎么选。

    [:octicons-arrow-right-24: 进入](stages/04-agent-frameworks.zh-Hans.md)

-   :material-console:{ .lg .middle } __Stage 5 — Claude Code 生态__

    ---

    CLI agent、MCP、Skills、subagent。

    [:octicons-arrow-right-24: 进入](stages/05-claude-code-ecosystem.zh-Hans.md)

-   :material-database:{ .lg .middle } __Stage 6 — 记忆 / RAG__

    ---

    让 agent 记得住、查得到。

    [:octicons-arrow-right-24: 进入](stages/06-memory-rag.zh-Hans.md)

-   :material-account-group:{ .lg .middle } __Stage 7 — Agent Production Engineering__

    ---

    把 loop、workflow graph、harness 与多 agent 协作做得稳定。

    [:octicons-arrow-right-24: 进入](stages/07-multi-agent-production.zh-Hans.md)

-   :material-book-open-page-variant:{ .lg .middle } __Stage 7.5 — 进阶概念阅读站__

    ---

    一次挑一个进阶概念，判断系统是否真的需要。

    [:octicons-arrow-right-24: 进入](stages/07.5-advanced-agentic-concepts.zh-Hans.md)

-   :material-power-plug:{ .lg .middle } __Stage 8 — Agent 界面__

    ---

    Computer Use、Browser Use、Sandbox。

    [:octicons-arrow-right-24: 进入](stages/08-agent-interfaces.zh-Hans.md)

</div>

---

三语对照、每阶段附动手练习。想看完整介绍与目录 → [项目说明](README.zh-Hans.md)。
