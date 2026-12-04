---
hide:
  - navigation
  - toc
---

<div class="aaz-landing" markdown="1">

<div class="aaz-start" markdown="1">

<div class="aaz-intro" markdown="1">

# AI Agent 学习地图

从零开始，做一个会用工具的 AI 帮手。

<div class="aaz-start-actions" markdown="1">

[做第一份作业](stages/00-foundations.zh-Hans.md#first-local-exercise){ .aaz-primary }
[看课程地图](#course-map)

</div>
</div>

<a id="course-map"></a>

## 课程地图

<div class="aaz-map-foundation" markdown="1">

### 共用基础

<ol class="aaz-map-stops" role="list">
<li><a href="stages/00-foundations.zh-Hans.md"><span class="aaz-map-number">0</span> 基础准备</a></li>
<li><a href="stages/01-llm-basics.zh-Hans.md"><span class="aaz-map-number">1</span> LLM 基础</a></li>
<li><a href="stages/02-prompt-engineering.zh-Hans.md"><span class="aaz-map-number">2</span> 提示设计</a></li>
</ol>

</div>

<div class="aaz-map-tracks" markdown="1">

## 选一条学习路线

<div class="aaz-map-lane aaz-map-lane-a">
<a href="tracks/cli/A1-cli-intro.zh-Hans.md" class="aaz-map-track">
  <span class="aaz-map-letter">Track A</span>
  <strong>用终端里的 AI 帮手</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="tracks/cli/A1-cli-intro.zh-Hans.md" aria-label="A1 · 选一个 CLI 帮手">A1</a></li>
<li><a href="tracks/cli/A2-cli-workflow.zh-Hans.md" aria-label="A2 · 做可重复的工作流程">A2</a></li>
<li><a href="stages/05-claude-code-ecosystem.zh-Hans.md" class="aaz-map-shared" aria-label="5 · Claude Code 生态 · 两条路线共用的站">5</a></li>
<li><a href="tracks/cli/A3-cli-production.zh-Hans.md" aria-label="A3 · 接进真实工作">A3</a></li>
<li><a href="stages/08-agent-interfaces.zh-Hans.md" class="aaz-map-shared" aria-label="8 · Agent 界面 · 两条路线共用的站">8</a></li>
</ol>
</div>
<div class="aaz-map-lane aaz-map-lane-b">
<a href="stages/03-tool-use-and-hello-agent.zh-Hans.md" class="aaz-map-track">
  <span class="aaz-map-letter">Track B</span>
  <strong>自己做一个 Agent</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="stages/03-tool-use-and-hello-agent.zh-Hans.md" aria-label="3 · 工具使用与第一个 Agent Loop">3</a></li>
<li><a href="stages/04-agent-frameworks.zh-Hans.md" aria-label="4 · Workflow Graph 与 Agent 框架">4</a></li>
<li><a href="stages/05-claude-code-ecosystem.zh-Hans.md" class="aaz-map-shared" aria-label="5 · Claude Code 生态 · 两条路线共用的站">5</a></li>
<li><a href="stages/06-memory-rag.zh-Hans.md" aria-label="6 · 记忆与文档检索">6</a></li>
<li><a href="stages/07-multi-agent-production.zh-Hans.md" aria-label="7 · Agent Production Engineering">7</a></li>
<li><a href="stages/07.5-advanced-agentic-concepts.zh-Hans.md" class="aaz-map-reading" aria-label="7.5 · 进阶概念（选读） · 进阶选读">7.5</a></li>
<li><a href="stages/08-agent-interfaces.zh-Hans.md" class="aaz-map-shared" aria-label="8 · Agent 界面 · 两条路线共用的站">8</a></li>
</ol>
</div>

</div>

Stage 8 建议接在 A3 后，完成 A3 就可以开始 Track A 的结业项目。Stage 7.5 是进阶选读，Track B 的结业项目要求完成这一站。 [查看结业项目的进入条件](CAPSTONE.zh-Hans.md)

[看完整插图](resources/diagrams/banner.zh-Hans.png)

</div>

## 🤖 先懂一件事：AI Agent 是什么？

**AI Agent**（AI 智能体）是能为了人的目标，自己判断下一步并采取行动的 AI 系统。人给它目标后，它会读取当前情况、需要时使用工具，再根据结果继续、修正、停止，或把控制权交还给人；它可以自动替人完成工作，但只能在规则和权限内行动。

## 从 Stage 0 到 Stage 8，另有 Stage 7.5 阅读站

两条路线都会用到 Stage 5 和 8。Stage 7.5 是进阶选读。

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="stages/00-foundations.zh-Hans.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 0</span>
    <span class="aaz-route-title">基础准备</span>
    <span class="aaz-route-result">用 Python 读数据，再用 Git 保存成果。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/01-llm-basics.zh-Hans.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 1</span>
    <span class="aaz-route-title">LLM 基础</span>
    <span class="aaz-route-result">理解语言模型，挑一个适合练习的模型。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/02-prompt-engineering.zh-Hans.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 2</span>
    <span class="aaz-route-title">Prompt 设计</span>
    <span class="aaz-route-result">把需求讲清楚，让模型照着做。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>

<li><a href="stages/03-tool-use-and-hello-agent.zh-Hans.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 3</span>
    <span class="aaz-route-title">工具使用与第一个 Agent Loop</span>
    <span class="aaz-route-result">写一个会选工具、看结果的 AI 帮手。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/04-agent-frameworks.zh-Hans.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 4</span>
    <span class="aaz-route-title">Workflow Graph 与 Agent 框架</span>
    <span class="aaz-route-result">让程序遇到不同情况时走不同路线。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/05-claude-code-ecosystem.zh-Hans.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 5</span>
    <span class="aaz-route-title">Claude Code 生态</span>
    <span class="aaz-route-result">用工具、技能与分工组成工作流程。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/06-memory-rag.zh-Hans.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 6</span>
    <span class="aaz-route-title">记忆与文档检索</span>
    <span class="aaz-route-result">让 Agent 查得到文档，也能记住以后有用的信息。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/07-multi-agent-production.zh-Hans.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 7</span>
    <span class="aaz-route-title">Agent Production Engineering</span>
    <span class="aaz-route-result">测试 Agent，看懂错误，让流程能安全停止或继续。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/07.5-advanced-agentic-concepts.zh-Hans.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 7.5</span>
    <span class="aaz-route-title">进阶概念（选读）</span>
    <span class="aaz-route-result">根据实际需要判断要不要加入进阶设计。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/08-agent-interfaces.zh-Hans.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 8</span>
    <span class="aaz-route-title">Agent 界面</span>
    <span class="aaz-route-result">选择让人使用 Agent 的方式。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

## 按你的工作找入口

<div class="aaz-role-links">
<ul role="list">
<li><a href="branches/for-researcher.zh-Hans.md">研究人员</a></li>
<li><a href="branches/for-developer.zh-Hans.md">开发者</a></li>
<li><a href="branches/for-teacher.zh-Hans.md">教师</a></li>
<li><a href="branches/for-knowledge-worker.zh-Hans.md">知识工作者</a></li>
<li><a href="branches/for-everyday-users.zh-Hans.md">日常用户</a></li>
</ul>
</div>

[项目说明](README.zh-Hans.md)

</div>
