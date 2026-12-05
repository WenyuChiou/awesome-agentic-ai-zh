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

# AI Agent 学习地图

**AI Agent**（AI 智能体）是会朝着你的目标，自己判断下一步并动手做事的 AI 帮手。它会看结果再调整，而且只在你给的权限内行动。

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
<li><a href="stages/00-foundations.zh-Hans.md"><span class="aaz-glyph aaz-glyph--setup" aria-hidden="true"></span><span><span class="aaz-map-number">0</span> 基础准备</span></a></li>
<li><a href="stages/01-llm-basics.zh-Hans.md"><span class="aaz-glyph aaz-glyph--model" aria-hidden="true"></span><span><span class="aaz-map-number">1</span> LLM 基础</span></a></li>
<li><a href="stages/02-prompt-engineering.zh-Hans.md"><span class="aaz-glyph aaz-glyph--prompt" aria-hidden="true"></span><span><span class="aaz-map-number">2</span> 提示设计</span></a></li>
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
<li><a href="tracks/cli/A1-cli-intro.zh-Hans.md" aria-label="A1 · 选一个 CLI 帮手"><span class="aaz-glyph aaz-glyph--terminal" aria-hidden="true"></span><span>A1</span></a></li>
<li><a href="tracks/cli/A2-cli-workflow.zh-Hans.md" aria-label="A2 · 做可重复的工作流程"><span class="aaz-glyph aaz-glyph--workflow" aria-hidden="true"></span><span>A2</span></a></li>
<li><a href="stages/05-claude-code-ecosystem.zh-Hans.md" class="aaz-map-shared" aria-label="5 · Claude Code 生态 · 两条路线共用的站"><span class="aaz-glyph aaz-glyph--ecosystem" aria-hidden="true"></span><span>5</span></a></li>
<li><a href="tracks/cli/A3-cli-production.zh-Hans.md" aria-label="A3 · 接进真实工作"><span class="aaz-glyph aaz-glyph--integrate" aria-hidden="true"></span><span>A3</span></a></li>
<li><a href="stages/08-agent-interfaces.zh-Hans.md" class="aaz-map-shared" aria-label="8 · Agent 界面 · 两条路线共用的站"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span>8</span></a></li>
</ol>
</div>
<div class="aaz-map-lane aaz-map-lane-b">
<a href="stages/03-tool-use-and-hello-agent.zh-Hans.md" class="aaz-map-track">
  <span class="aaz-map-letter">Track B</span>
  <strong>自己做一个 Agent</strong>
  <span class="aaz-map-arrow" aria-hidden="true">→</span>
</a>
<ol class="aaz-map-stops" role="list">
<li><a href="stages/03-tool-use-and-hello-agent.zh-Hans.md" aria-label="3 · 工具使用与第一个 Agent Loop"><span class="aaz-glyph aaz-glyph--tools" aria-hidden="true"></span><span>3</span></a></li>
<li><a href="stages/04-agent-frameworks.zh-Hans.md" aria-label="4 · Workflow Graph 与 Agent 框架"><span class="aaz-glyph aaz-glyph--branches" aria-hidden="true"></span><span>4</span></a></li>
<li><a href="stages/05-claude-code-ecosystem.zh-Hans.md" class="aaz-map-shared" aria-label="5 · Claude Code 生态 · 两条路线共用的站"><span class="aaz-glyph aaz-glyph--ecosystem" aria-hidden="true"></span><span>5</span></a></li>
<li><a href="stages/06-memory-rag.zh-Hans.md" aria-label="6 · 记忆与文档检索"><span class="aaz-glyph aaz-glyph--memory" aria-hidden="true"></span><span>6</span></a></li>
<li><a href="stages/07-multi-agent-production.zh-Hans.md" aria-label="7 · Agent Production Engineering"><span class="aaz-glyph aaz-glyph--launch" aria-hidden="true"></span><span>7</span></a></li>
<li><a href="stages/07.5-advanced-agentic-concepts.zh-Hans.md" class="aaz-map-reading" aria-label="7.5 · 进阶概念（选读） · 进阶选读"><span class="aaz-glyph aaz-glyph--reading" aria-hidden="true"></span><span>7.5</span></a></li>
<li><a href="stages/08-agent-interfaces.zh-Hans.md" class="aaz-map-shared" aria-label="8 · Agent 界面 · 两条路线共用的站"><span class="aaz-glyph aaz-glyph--interface" aria-hidden="true"></span><span>8</span></a></li>
</ol>
</div>

</div>

Stage 8 建议接在 A3 后，完成 A3 就可以开始 Track A 的结业项目。Stage 7.5 是进阶选读，Track B 的结业项目要求完成这一站。 [查看结业项目的进入条件](CAPSTONE.zh-Hans.md)

[看完整插图](resources/diagrams/banner.zh-Hans.png)

</div>

<div class="aaz-definition-anchor"><a id="-先懂一件事ai-agent-是什么"></a></div>

## 先懂一件事：AI Agent 是什么？

### 常见的 AI Agent 有哪些？

先看它主要能帮你做哪种工作。下面是四种常见用途，同一个 Agent 可以做不只一种。

<div class="reader-route-table aaz-agent-types" role="region" tabindex="0" aria-label="常见的 AI Agent 有哪些？" markdown="1">

| 常见类型 | 能帮你做什么？ |
| :--- | :--- |
| **个人 Agent（Personal Agent）** | 比对日历，找出大家都能开会的时间。 |
| **软件开发 Agent（Coding Agent）** | 修改代码，再运行测试检查结果。 |
| **研究 Agent（Research Agent）** | 查找资料、核对来源，再整理重点。 |
| **业务流程 Agent（Business Workflow Agent）** | 给客服工单分类，遇到特殊情况就提醒人。 |

</div>

### 请个人 Agent 帮你找开会时间

1. 你说“帮我找大家都能开会的时间”，并允许它读取相关日历。
2. 如果有人周二下午有安排，它就去找其他时段。
3. 找到后，它把时间给你看，等你同意才发出会议邀请。

<details markdown="1">
<summary>选读 · 聊天机器人、固定流程和 Agent 有什么区别？</summary>

**聊天机器人（Chatbot）** 可以给你修改文件的建议。**固定工作流程（Workflow）** 按事先排好的步骤检查。**AI Agent** 可以根据结果选下一步。聊天窗口也可以用来操作 Agent。

</details>

## 按你的工作找入口

<div class="aaz-role-links">
<ul role="list">
<li><a href="branches/for-researcher.zh-Hans.md">
    <span class="aaz-glyph aaz-glyph--researcher" aria-hidden="true"></span> <span>研究人员</span>
  </a></li>
<li><a href="branches/for-developer.zh-Hans.md">
    <span class="aaz-glyph aaz-glyph--developer" aria-hidden="true"></span> <span>开发者</span>
  </a></li>
<li><a href="branches/for-teacher.zh-Hans.md">
    <span class="aaz-glyph aaz-glyph--teacher" aria-hidden="true"></span> <span>教师</span>
  </a></li>
<li><a href="branches/for-knowledge-worker.zh-Hans.md">
    <span class="aaz-glyph aaz-glyph--knowledge-worker" aria-hidden="true"></span> <span>知识工作者</span>
  </a></li>
<li><a href="branches/for-everyday-users.zh-Hans.md">
    <span class="aaz-glyph aaz-glyph--everyday-users" aria-hidden="true"></span> <span>日常用户</span>
  </a></li>
</ul>
</div>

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

## 认识这些 AI 工具与模型

<ul class="aaz-brand-links" role="list">
<li><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="resources/ui/brands/claude.svg" alt="" width="24" height="24"> <strong>Anthropic · Claude Code</strong></a> · 终端里的 AI 编程助手。</li>
<li><a href="https://antigravity.google/"><img class="aaz-brand-icon" src="resources/ui/brands/antigravity.svg" alt="" width="24" height="24"> <strong>Google Antigravity</strong></a> · 用 AI 助手写代码的开发平台。</li>
<li><a href="https://openai.com/codex/"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" src="resources/ui/brands/openai.svg" alt="" width="24" height="24"></picture> <strong>OpenAI</strong></a> · 开发 GPT 模型和 Codex 编程助手。</li>
<li><a href="https://www.deepseek.com/"><img class="aaz-brand-icon" src="resources/ui/brands/deepseek.svg" alt="" width="24" height="24"> <strong>DeepSeek</strong></a> · 可通过 API 使用的语言模型。</li>
<li><a href="https://hermes-agent.nousresearch.com/docs/"><img class="aaz-brand-icon" src="resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24"> <strong>Hermes Agent</strong></a> · 可在自己电脑上运行的 AI 助手。</li>
</ul>

[项目说明](README.zh-Hans.md)

</div>
