---
hide:
  - navigation
  - toc
---

<div class="aaz-landing" markdown="1">

<div class="aaz-start" markdown="1">

<div class="aaz-intro" markdown="1">

# <span>AI Agent</span> <span>学习地图</span>

从零开始，做一个会用工具的 AI 帮手。

<div class="aaz-start-actions" markdown="1">

[做第一份作业](stages/00-foundations.zh-Hans.md#first-local-exercise){ .aaz-primary }
[看完整路线图](ROADMAP.zh-Hans.md)

</div>
</div>

<div class="aaz-foundations" markdown="1">

## 共用基础

<ul class="aaz-route-list" role="list">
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
</ul>

</div>
</div>

## 选一条学习路线

先看共用基础，再选一条符合你想做的事的路线。

<ul class="aaz-route-list aaz-tracks" role="list">
<li><a href="tracks/cli/A1-cli-intro.zh-Hans.md" class="aaz-route-link">
    <span class="aaz-route-label">Track A</span>
    <span class="aaz-route-title">用终端里的 AI 帮手</span>
    <span class="aaz-route-result">用 Claude Code 等工具，做出能重复使用的工作流程。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/03-tool-use-and-hello-agent.zh-Hans.md" class="aaz-route-link">
    <span class="aaz-route-label">Track B</span>
    <span class="aaz-route-title">自己做一个 Agent</span>
    <span class="aaz-route-result">从写程序调用工具开始，做出能一步步完成任务的 AI 帮手。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
</ul>

## 🤖 先懂一件事：AI Agent 是什么？

**AI Agent**（AI 智能体）是能为了人的目标，自己判断下一步并采取行动的 AI 系统。人给它目标后，它会读取当前情况、需要时使用工具，再根据结果继续、修正、停止，或把控制权交还给人；它可以自动替人完成工作，但只能在规则和权限内行动。

## 从 Stage 0 到 Stage 8，另有 Stage 7.5 阅读站

两条路线都会用到 Stage 5 和 8。Stage 7.5 是进阶选读。

<ul class="aaz-route-list aaz-catalog" role="list">
<li><a href="stages/03-tool-use-and-hello-agent.zh-Hans.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 3</span>
    <span class="aaz-route-title">工具使用与第一个 Agent</span>
    <span class="aaz-route-result">写一个会选工具、看结果的 AI 帮手。</span>
    <span class="aaz-route-arrow" aria-hidden="true">→</span>
  </a></li>
<li><a href="stages/04-agent-frameworks.zh-Hans.md" class="aaz-route-link">
    <span class="aaz-route-label">Stage 4</span>
    <span class="aaz-route-title">有分支的流程与 Agent 框架</span>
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
    <span class="aaz-route-title">Agent 上线工程</span>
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
