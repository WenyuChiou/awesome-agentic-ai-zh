# 学习进度追踪 / Progress Tracker

> [繁體中文](./PROGRESS.md) | **简体中文** | [English](./PROGRESS.en.md)

想用现成的助手？选 **Track A**，用 App 或终端都可以。想自己做工具？选 **Track B**。

**怎么用这份清单**

1. 第一次接触 AI 智能体？从 [Stage 0](stages/00-foundations.zh-Hans.md) 开始。想直接试用 App？先[核对一条提醒](branches/for-everyday-users.zh-Hans.md#reminder-practice)。
2. 看这一章的**学习目标**和前提条件，做第一个练习。
3. 通过章末的**自我检查**，再回来打勾。可以复制这份清单，或在 GitHub 复制项目（Fork）。**进度留给自己看，不用交作业。**

> 还没决定？先看 [`README.zh-Hans.md`](README.zh-Hans.md) 的两条学习路线。[`branches/DESIGN.md`](branches/DESIGN.md) 介绍各种角色的学法。有问题可以到 [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions) 提问。

---

## Track A · 只用 App

- [ ] 我能[核对提醒草稿](branches/for-everyday-users.zh-Hans.md#reminder-practice)，确认助手没猜时间、没发出去。
- [ ] **选做**　我用[虚构日程](branches/for-everyday-users.zh-Hans.md#agent-permissions)试过。时间对不上时，助手会问我，不会自己改日程。

会核对草稿就可以[做比价项目](CAPSTONE.zh-Hans.md#track-a-project)，不用学终端。

<a id="共用基础两条轨道都要"></a>

<a id="共用基础终端和开发课程"></a>

## 共用基础

这三章用手机就能学。想写代码，再看其中的代码示例。

- [ ] **Stage 0 — 认识 AI 智能体** · [`stages/00-foundations.zh-Hans.md`](stages/00-foundations.zh-Hans.md)
  举例说明什么是个人 AI 智能体。用三笔餐费算出花了多少、能报销多少。

- [ ] **Stage 1 — 认识语言模型** · [`stages/01-llm-basics.zh-Hans.md`](stages/01-llm-basics.zh-Hans.md)
  我能解释为什么提到下雨，模型更容易想到雨伞，也知道去哪里查闭馆日期。

- [ ] **Stage 2 — Prompt 设计** · [`stages/02-prompt-engineering.zh-Hans.md`](stages/02-prompt-engineering.zh-Hans.md)
  用提示词安排东京行程，再改一个条件，核对结果。

---

## Track A — CLI Power User

> 这是 Track A 的终端课程。学完 Stage 0–2，再从 A1 开始练习修改文件、核对结果。只用 App 可以跳过这一段。

- [ ] **A1 — CLI Agent 入门 + 选择** · [`tracks/cli/A1-cli-intro.zh-Hans.md`](tracks/cli/A1-cli-intro.zh-Hans.md)
- [ ] **A2 — CLI Workflow Patterns** · [`tracks/cli/A2-cli-workflow.zh-Hans.md`](tracks/cli/A2-cli-workflow.zh-Hans.md)
- [ ] **Stage 5 — Claude Code 生态（核心 5.1–5.4）** · [`stages/05-claude-code-ecosystem.zh-Hans.md`](stages/05-claude-code-ecosystem.zh-Hans.md)
- [ ] **A3 — Integration & Production** · [`tracks/cli/A3-cli-production.zh-Hans.md`](tracks/cli/A3-cli-production.zh-Hans.md)
- [ ] **Stage 8 — Agent 操作界面（Track A 选修，建议在 A3 后学）** · [`stages/08-agent-interfaces.zh-Hans.md`](stages/08-agent-interfaces.zh-Hans.md)

---

## Track B — Agent Builder

> 想自己构建助手？先让它用一个工具，再试着把几个步骤连成工作流程。

- [ ] **Stage 3 — 工具使用与第一个 Agent Loop** ⭐ · [`stages/03-tool-use-and-hello-agent.zh-Hans.md`](stages/03-tool-use-and-hello-agent.zh-Hans.md)
- [ ] **Stage 4 — Workflow Graph 与 Agent 框架** · [`stages/04-agent-frameworks.zh-Hans.md`](stages/04-agent-frameworks.zh-Hans.md)
- [ ] **Stage 5 — Claude Code 生态** ⭐⭐(两轨共用)· [`stages/05-claude-code-ecosystem.zh-Hans.md`](stages/05-claude-code-ecosystem.zh-Hans.md#track-b-start)
  从 5.5 开始，分头查景点资料，核对来源。
- [ ] **Stage 6 — 上下文管理：RAG 与 Memory** · [`stages/06-memory-rag.zh-Hans.md`](stages/06-memory-rag.zh-Hans.md)
- [ ] **Stage 7 — Agent 上线工程：可测、可看、可停、可恢复** · [`stages/07-multi-agent-production.zh-Hans.md`](stages/07-multi-agent-production.zh-Hans.md)
- [ ] **Stage 7.5 — 进阶 Agentic 概念（选修）** · [`stages/07.5-advanced-agentic-concepts.zh-Hans.md`](stages/07.5-advanced-agentic-concepts.zh-Hans.md)
- [ ] **Stage 8 — Agent 操作界面（Track B 主线）** · [`stages/08-agent-interfaces.zh-Hans.md`](stages/08-agent-interfaces.zh-Hans.md)

---

<a id="选一条-audience-branch对应你的身份"></a>

## 按角色选练习

> 选一个跟你的工作或生活有关的角色，试着用刚学到的方法解决自己的问题。

- [ ] <img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" alt=""> **研究人员** · [`branches/for-researcher.zh-Hans.md`](branches/for-researcher.zh-Hans.md)
- [ ] <img class="course-symbol" src="resources/ui/course/developer.webp" width="28" height="28" alt=""> **开发者** · [`branches/for-developer.zh-Hans.md`](branches/for-developer.zh-Hans.md)
- [ ] <img class="course-symbol" src="resources/ui/course/teacher.webp" width="28" height="28" alt=""> **教师** · [`branches/for-teacher.zh-Hans.md`](branches/for-teacher.zh-Hans.md)
- [ ] <img class="course-symbol" src="resources/ui/course/knowledge-worker.webp" width="28" height="28" alt=""> **知识工作者** · [`branches/for-knowledge-worker.zh-Hans.md`](branches/for-knowledge-worker.zh-Hans.md)
- [ ] <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" alt=""> **日常用户** · [`branches/for-everyday-users.zh-Hans.md`](branches/for-everyday-users.zh-Hans.md)

---

<a id="结业专题--capstone"></a>

## 结业项目 / Capstone

结业项目选一条路线就好。 [查看题目和评分表](CAPSTONE.zh-Hans.md)

- [ ] **Track A Capstone** — 我核对了两批邮件和商品页，更新同一份 Excel，能说明两版周报为什么不同。 [Track A](CAPSTONE.zh-Hans.md#track-a-project)
- [ ] **Track B Capstone** — 我做了一个比价工具。它会等我确认再改表。更新失败能回到上一版。别人照着做也能得到一样的结果。 [Track B](CAPSTONE.zh-Hans.md#track-b-project)

---

<a id="一条最短可行路线如果你只想要一个建议"></a>

## 建议的学习顺序

只用 App？在 Track A 核对一则提醒草稿后，就能做比价项目。

想用终端或自己做工具？先学 `Stage 0 → Stage 1 → Stage 2`，再选一条路线。

- **Track A**（终端）　`A1 → A2 → Stage 5 → A3`。通过 A3 就能做比价项目。想让助手操作网页，再选修 Stage 8。
- **Track B**（自己做工具）　`Stage 3 → Stage 4 → Stage 5 → Stage 6 → Stage 7 → Stage 8`。Stage 7.5 选修。

可以选一个角色练习，也可以直接看[结业项目（Capstone）](CAPSTONE.zh-Hans.md)。

---

> 如果某一项还做不到，回到那一章，对照自我检查再练一次。
