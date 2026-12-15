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

**AI Agent**（AI 智能体）能根据你的目标，在你允许的范围内，自己判断下一步并采取行动。

学会**交代任务**、**核对结果**，让 AI 分担重复的工作。哪些事要先问过你，由你决定。

<div class="aaz-start-actions" markdown="1">

[试写提醒（不用写代码）](branches/for-everyday-users.zh-Hans.md#-第一个练习把虚构消息变成可核对的提醒){ .aaz-primary }
[看课程地图](#course-map)
[安排学习计划](resources/study-plan.zh-Hans.md)

</div>
</div>

提醒练习里只说“星期五前交”。助手有没有把时间标为“待确认”？再确认它只写了草稿，没发送。 [了解个人 Agent 的权限](branches/for-everyday-users.zh-Hans.md#agent-permissions)

<a id="course-map"></a>

## 课程地图

用 App 核对完提醒，就完成第一题了。想写代码？[用 Python 读取公开数据](stages/00-foundations.zh-Hans.md#first-local-exercise)。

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
  <strong>在终端里使用 Agent</strong>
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
<a href="stages/01-llm-basics.zh-Hans.md" class="aaz-map-track">
  <span class="aaz-map-letter">Track B</span>
  <strong>打造自己的 Agent</strong>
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

## 你想先试哪件事？

挑一个练习就好，不用等到 Stage 8。

<div class="aaz-role-links">
<ul role="list">
<li><a href="branches/for-researcher.zh-Hans.md#-这条路帮你做什么">
    <span class="aaz-glyph aaz-glyph--researcher" aria-hidden="true"></span>
    <span><strong>研究人员</strong> <span class="aaz-role-task">核对文献综述中的一句话</span></span>
  </a></li>
<li><a href="branches/for-developer.zh-Hans.md#-第一个练习完成一次可回滚的小改">
    <span class="aaz-glyph aaz-glyph--developer" aria-hidden="true"></span>
    <span><strong>开发者</strong> <span class="aaz-role-task">改一句项目说明，对比修改前后</span></span>
  </a></li>
<li><a href="branches/for-teacher.zh-Hans.md#-第一个练习做一份可检查的课堂活动草稿">
    <span class="aaz-glyph aaz-glyph--teacher" aria-hidden="true"></span>
    <span><strong>教师</strong> <span class="aaz-role-task">设计 15 分钟的影子实验</span></span>
  </a></li>
<li><a href="branches/for-knowledge-worker.zh-Hans.md#-第一个练习把会议记录变成可核对的行动表">
    <span class="aaz-glyph aaz-glyph--knowledge-worker" aria-hidden="true"></span>
    <span><strong>知识工作者</strong> <span class="aaz-role-task">把会议记录整理成待办清单</span></span>
  </a></li>
<li><a href="branches/for-everyday-users.zh-Hans.md#-第一个练习把虚构消息变成可核对的提醒">
    <span class="aaz-glyph aaz-glyph--everyday-users" aria-hidden="true"></span>
    <span><strong>日常用户</strong> <span class="aaz-role-task">把一条消息写成提醒草稿</span></span>
  </a></li>
</ul>
</div>

AI 做完后，记得自己检查一次。

<div class="aaz-definition-anchor"><a id="-先懂一件事ai-agent-是什么"></a></div>

## 先懂一件事：AI Agent 是什么？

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

## 认识这些 AI 工具与模型

<ul class="aaz-brand-links" role="list">
<li><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="resources/ui/brands/claude.svg" alt="" width="24" height="24"> <strong>Anthropic · Claude Code</strong></a> · 终端编程助手。</li>
<li><a href="https://antigravity.google/"><img class="aaz-brand-icon" src="resources/ui/brands/antigravity.svg" alt="" width="24" height="24"> <strong>Google Antigravity</strong></a> · AI 编程工作环境。</li>
<li><a href="https://openai.com/codex/"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" src="resources/ui/brands/openai.svg" alt="" width="24" height="24"></picture> <strong>OpenAI</strong></a> · GPT 模型与 Codex。</li>
<li><a href="https://www.deepseek.com/"><img class="aaz-brand-icon" src="resources/ui/brands/deepseek.svg" alt="" width="24" height="24"> <strong>DeepSeek</strong></a> · 可用 API 调用的语言模型。</li>
<li><a href="https://hermes-agent.nousresearch.com/docs/"><img class="aaz-brand-icon" src="resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24"> <strong>Hermes Agent</strong></a> · 可在本地运行的 AI 助手。</li>
<li><a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="24" height="24" /> <strong>Meta Muse</strong></a> · 跨应用做事的个人 Agent。</li>
<li><a href="https://grok.com/product/bot"><img class="aaz-brand-icon" src="resources/ui/brands/grok-bot.png" alt="" width="24" height="24" /> <strong>Grok Bot</strong></a> · 可接手多步工作的 Agent。</li>
</ul>

[项目说明](README.zh-Hans.md)

</div>
