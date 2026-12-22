# 学习进度追踪 / Progress Tracker

> [繁體中文](./PROGRESS.md) | **简体中文** | [English](./PROGRESS.en.md)

先学共用基础，再选一条路线。想直接用助手选 **路线 A**，想请助手改文件或写程序选 **路线 B**，想自己做一套流程选 **路线 C**。

**怎么用这份清单**

1. 第一次接触 AI 智能体？从 [Stage 0](stages/00-foundations.zh-Hans.md) 开始。想直接试用 App？先[核对一条提醒](branches/for-everyday-users.zh-Hans.md#reminder-practice)。
2. 看这一章的**学习目标**和前提条件，做第一个练习。
3. 通过章末的**自我检查**，再回来打勾。可以复制这份清单，或在 GitHub 复制项目（Fork）。**进度留给自己看，不用交作业。**

> 还没决定？先看 [`README.md`](README.zh-Hans.md) 的三条学习路线。[`branches/DESIGN.md`](branches/DESIGN.md) 介绍各种角色的学法。有问题可以到 [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions) 提问。

---

<a id="track-a--只用-app"></a>
## 路线 A · 直接用 AI Agent

- [ ] 我能[核对提醒草稿](branches/for-everyday-users.zh-Hans.md#reminder-practice)，确认助手没猜时间、没送出。（A1）
- [ ] 我能说出[哪些权限这次用不到](branches/for-everyday-users.zh-Hans.md#agent-permissions)。时间对不上时，助手会问我。（A2）
- [ ] 我把一件常做的事[做成 Skill](branches/for-everyday-users.zh-Hans.md#make-a-skill)，换人换时间也做得对。（A3）
- [ ] 我把几个步骤[串成一套流程](branches/for-everyday-users.zh-Hans.md#build-a-workflow)，该问我时会停下来。（A4）

做完 A1 就可以[做比价专题](CAPSTONE.zh-Hans.md#track-a-project)，不用学终端。

<a id="共用基础两条轨道都要"></a>

<a id="共用基础终端和开发课程"></a>

## 共用基础

这四章用手机就能学。想写程序，再看当中的程序范例。

- [ ] **Stage 0 — 认识 AI 智能体** · [`stages/00-foundations.zh-Hans.md`](stages/00-foundations.zh-Hans.md)
  举例说明什么是个人 AI 智能体。用三笔餐费算出花了多少、能报销多少。

- [ ] **Stage 1 — 认识语言模型** · [`stages/01-llm-basics.zh-Hans.md`](stages/01-llm-basics.zh-Hans.md)
  我能解释为什么提到下雨，模型更容易想到雨伞，也知道去哪里查闭馆日期。

- [ ] **Stage 2 — Prompt 设计** · [`stages/02-prompt-engineering.zh-Hans.md`](stages/02-prompt-engineering.zh-Hans.md)
  用提示词安排东京行程，再改一个条件，核对结果。

- [ ] **Stage 3 — 工具、连接、技能与记忆** · [`stages/tools-and-skills.md`](stages/tools-and-skills.zh-Hans.md)
  我能分清哪些事要用工具、连账号或先问我，也用过一次步骤卡。

---

<a id="track-a--cli-power-user"></a>

<a id="track-a--让助手读文件检查修改"></a><a id="track-a--让助手读文件和检查修改"></a>
## 路线 B — 请助手改文件、检查修改

想让助手读文件、改文件，从 B1 开始。

- [ ] **[B1](tracks/cli/A1-cli-intro.zh-Hans.md)** 我能让助手只改一行，再把文件还原。
- [ ] **[B2](tracks/cli/code-and-test.zh-Hans.md)** 我能用测试确认程序修好了，也能回到存档点。
- [ ] **[B3](tracks/cli/A2-cli-workflow.zh-Hans.md)** 我开新对话没重讲规则，助手还是会自己跑测试。我也做了一个分享前检查的 Skill。
- [ ] **[B4](stages/05-claude-code-ecosystem.zh-Hans.md)** 我能让助手只读食谱文件夹，也试过它读不到旁边的日记。
- [ ] **[B、C 共用](stages/harness-and-loop.zh-Hans.md)** 我说得出哪些动作要先问我，看过检查挡下错误，也设好试几次该停。
- [ ] **[B5](tracks/cli/A3-cli-production.zh-Hans.md)** 我能先看计划、再验收，最后看过差异和绿灯才合并。
- [ ] **[操作网页](stages/08-agent-interfaces.zh-Hans.md)**（选修，建议在 B5 后学）我能说出助手操作浏览器时，哪些步骤要先问我。

---

<a id="track-b--agent-builder"></a>
## 路线 C — 自己建一套 Agentic Workflow

> 想自己构建助手？先让它用一个工具，再试着把几个步骤连成工作流程。

- [ ] **C1 — 工具使用与第一个 Agent Loop** ⭐ · [`stages/03-tool-use-and-hello-agent.md`](stages/03-tool-use-and-hello-agent.zh-Hans.md)
- [ ] **C2 — 记忆与 RAG** · [`stages/06-memory-rag.md`](stages/06-memory-rag.zh-Hans.md)
- [ ] **C3 — 排流程：Workflow Graph 与 Agent 框架** · [`stages/04-agent-frameworks.md`](stages/04-agent-frameworks.zh-Hans.md)
- [ ] **[B、C 共用](stages/harness-and-loop.zh-Hans.md)** 我能替自己的流程写好边界、检查和停下来的条件。
- [ ] **C4 — Agent 上线工程：可测、可看、可停、可恢复** · [`stages/07-multi-agent-production.md`](stages/07-multi-agent-production.zh-Hans.md)
- [ ] **B4 — 分工查资料（选修，和路线 B 共用）** · [`stages/05-claude-code-ecosystem.md`](stages/05-claude-code-ecosystem.zh-Hans.md#track-b-start)
  从 5.5 开始，分头查景点资料，核对来源。
- [ ] **进阶设计（选修，B、C 共用）** · [`stages/07.5-advanced-agentic-concepts.md`](stages/07.5-advanced-agentic-concepts.zh-Hans.md)
- [ ] **操作网页与电脑（选修）** · [`stages/08-agent-interfaces.md`](stages/08-agent-interfaces.zh-Hans.md)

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

- [ ] **路线 A、B 专题** — 我核对了两批信和商品页，更新同一份 Excel，能说明两版周报为什么不同。 [看题目](CAPSTONE.zh-Hans.md#track-a-project)
- [ ] **路线 C 专题** — 我做了一个比价工具。它会等我确认才改表。更新失败能回到上一版。别人照着做也能得到一样的结果。 [看题目](CAPSTONE.zh-Hans.md#track-b-project)

---

<a id="一条最短可行路线如果你只想要一个建议"></a>

## 建议的学习顺序

先学共用基础 `Stage 0 → 1 → 2 → 3`，再选一条路线。

- **路线 A**（直接用助手）　`A1 → A2 → A3 → A4`。做完 A1 就能做比价专题。
- **路线 B**（请助手改文件、写程序）　`B1 → B2 → B3 → B4 → B、C 共用 → B5`。通过 B5 就能做比价专题。
- **路线 C**（自己做一套流程）　`C1 → C2 → C3 → B、C 共用 → C4`。进阶设计选修。

想让助手操作网页，三条路线都可以选修[最后一章](stages/08-agent-interfaces.zh-Hans.md)。

可以选一个角色练习，也可以直接看[结业项目（Capstone）](CAPSTONE.zh-Hans.md)。

---

> 如果某一项还做不到，回到那一章，对照自我检查再练一次。
