# 学习进度追踪 / Progress Tracker

> [繁體中文](./PROGRESS.md) | **简体中文** | [English](./PROGRESS.en.md)

先学共用基础，再选一条路线。想用手机交代小事选 **路线 A**，想请助手改文件或写程序选 **路线 B**，想自己做 Agent 选 **路线 C**。

**怎么用这份清单**

1. 第一次接触 AI 智能体？从 [Stage 0](stages/00-foundations.zh-Hans.md) 开始。想直接试用 App？先[读一封改期信](branches/for-everyday-users.zh-Hans.md#reminder-practice)。
2. 看这一章的**学习目标**和前提条件，做第一个练习。
3. 把清单复制到自己的笔记，或在 GitHub 复制项目（Fork）。通过章末的**自我检查**，就在自己的副本打勾。**进度留给自己看，不用交作业。**

> 还没决定？比较[三条学习路线](README.zh-Hans.md#-课程地图)，或挑一个[跟工作有关的练习](#按角色选练习)。有问题可以到 [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions) 提问。

---

<a id="共用基础两条轨道都要"></a>
<a id="共用基础终端和开发课程"></a>

## 共用基础

这四章用手机就能学。想写程序，再看当中的程序示例。

- [ ] [**Stage 0 — 认识 AI 智能体**](stages/00-foundations.zh-Hans.md)　我能举例说明什么是个人助手，也用三笔餐费算出花了多少、能报销多少。
- [ ] [**Stage 1 — 认识语言模型**](stages/01-llm-basics.zh-Hans.md)　我能解释为什么提到下雨，模型更容易想到雨伞，也知道去哪里查闭馆日期。
- [ ] [**Stage 2 — 提示词设计**](stages/02-prompt-engineering.zh-Hans.md)　我用提示词安排过东京行程，改了一个条件，再核对结果。
- [ ] [**Stage 3 — 工具、连接、技能与记忆**](stages/tools-and-skills.zh-Hans.md)　我知道助手什么时候要用工具、连接账号，什么时候该先问我。换一道菜，也能照着同一份步骤清单找出缺的食材。

---

<a id="track-a--只用-app"></a>
<a id="路线-a--直接用-ai-agent"></a>
## 路线 A · 用 Personal Agent

- [ ] 我能[找出客户的两个问题](branches/for-everyday-users.zh-Hans.md#reminder-practice)，看出还缺哪些资料。（A1）
- [ ] 我知道[查空闲时间要开哪些权限](branches/for-everyday-users.zh-Hans.md#agent-permissions)，也能从合同查到费用。（A2）
- [ ] 我能[把回信的做法写成 Skill](branches/for-everyday-users.zh-Hans.md#make-a-skill)，参考语气又不会照抄旧报价。（A3）
- [ ] 我会在[收到回信后再查时间](branches/for-everyday-users.zh-Hans.md#build-a-workflow)，遇到冲突就保留原预约。（A4）

做完 A1 就可以做专题，[用助手比价](CAPSTONE.zh-Hans.md#track-a-project)，不用学终端。

---

<a id="track-a--cli-power-user"></a>

<a id="track-a--让助手读文件检查修改"></a><a id="track-a--让助手读文件和检查修改"></a>
<a id="路线-b--用-coding-agent-开发"></a>
## 路线 B · 用 Coding Agent

从 B1 开始，和助手一起改同一个开源离线记账本。Git 和 Python 都是选做。

- [ ] **[B1](tracks/cli/A1-cli-intro.zh-Hans.md)** 我能还原助手改的错字。记账本里的三笔餐费合计 360 元，可报销 210 元。
- [ ] **[B2](tracks/cli/A2-cli-workflow.zh-Hans.md)** 我把退款记成负数，用 `check-ledger` 这个 Skill 核对分类、净支出和可报销金额。
- [ ] **[B3](stages/05-claude-code-ecosystem.zh-Hans.md)** 我先预览模拟账单，确认后才导入 CSV 文件。再导入一次，没有重复入账。只读 MCP 连接选做。
- [ ] **[B4](tracks/cli/code-and-test.zh-Hans.md)** 我用记账明细算出当月总额，和月报核对。也可以请两个助手分头查。
- [ ] **[B、C 共用](stages/harness-and-loop.zh-Hans.md)** 我知道助手能改哪些文件、什么时候要先问我，试几次该停。
- [ ] **[B、C 共用（第二页）](stages/review-and-trim.zh-Hans.md)** 我请另一个助手找出可能漏掉的情况，也自己核对过。
- [ ] **[B5](tracks/cli/A3-cli-production.zh-Hans.md)** 我换一份模拟账单验证结果，能备份、还原再核对，也知道分享程序时要附上许可证，去掉个人数据。GitHub 选做。
- [ ] **[操作网页](stages/08-agent-interfaces.zh-Hans.md)**（选修，建议在 B5 后学）我能说出助手操作浏览器时，哪些步骤要先问我。

---

<a id="track-b--agent-builder"></a>
<a id="路线-c--自己建一套-agentic-workflow"></a>
## 路线 C · 自己做 Agent

> 想自己构建助手？先让它用一个工具，再试着把几个步骤连成工作流程。

- [ ] [**C1 — 工具使用与第一个 Agent Loop**](stages/03-tool-use-and-hello-agent.zh-Hans.md)　我说得出 26°C 从哪里来，也看过一次请求被挡下。
- [ ] [**C2 — 查资料、记偏好**](stages/06-memory-rag.zh-Hans.md)　我的助手先找公告再回答，也只存我同意的偏好。
- [ ] [**C3 — 排流程：Workflow Graph 与 Agent 框架**](stages/04-agent-frameworks.zh-Hans.md)　我画得出每一步由谁决定，也跑过五题离线测试。
- [ ] **[B、C 共用](stages/harness-and-loop.zh-Hans.md)** 我能替自己的流程写好边界、检查和停下来的条件。
- [ ] **[B、C 共用（第二页）](stages/review-and-trim.zh-Hans.md)** 我请另一个助手挑过错，也试过少写一句系统提示。
- [ ] [**C4 — Agent 上线工程：可测、可看、可停、可恢复**](stages/07-multi-agent-production.zh-Hans.md)　我查得到每次执行的记录。没批准就不发布，重跑也不会多发一次。
- [ ] [**B3 — 分工查资料（选自路线 B，在这里可选做）**](stages/05-claude-code-ecosystem.zh-Hans.md#track-b-start)　请另一个助手查资料前，我知道要先确认哪三件事。
- [ ] [**进阶设计（选修，B、C 共用）**](stages/07.5-advanced-agentic-concepts.zh-Hans.md)　我能说出多加一道检查值不值得。
- [ ] [**操作网页与电脑（选修）**](stages/08-agent-interfaces.zh-Hans.md)　我知道哪些网页操作要先问我，也看得懂执行记录。

---

<a id="选一条-audience-branch对应你的身份"></a>

## 按角色选练习

> 选一个跟你的工作或生活有关的角色，试着用刚学到的方法解决自己的问题。

- [ ] <img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" align="absmiddle" alt=""> [**研究人员**](branches/for-researcher.zh-Hans.md)
- [ ] <img class="course-symbol" src="resources/ui/course/developer.webp" width="28" height="28" align="absmiddle" alt=""> [**开发者**](branches/for-developer.zh-Hans.md)
- [ ] <img class="course-symbol" src="resources/ui/course/teacher.webp" width="28" height="28" align="absmiddle" alt=""> [**教师**](branches/for-teacher.zh-Hans.md)
- [ ] <img class="course-symbol" src="resources/ui/course/knowledge-worker.webp" width="28" height="28" align="absmiddle" alt=""> [**知识工作者**](branches/for-knowledge-worker.zh-Hans.md)
- [ ] <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> [**日常用户**](branches/for-everyday-users.zh-Hans.md)

---

<a id="结业项目--capstone"></a>
## 结业专题 / Capstone

结业专题选一条路线就好。[查看题目和评分表](CAPSTONE.zh-Hans.md)

- [ ] **路线 A、B 专题** — 我核对了两批信和商品页，更新同一份 Excel，能说明两版周报为什么不同。[看题目](CAPSTONE.zh-Hans.md#track-a-project)
- [ ] **路线 C 专题** — 我做了一个比价工具。它会等我确认才改表。更新失败能回到上一版。别人照着做也能得到一样的结果。[看题目](CAPSTONE.zh-Hans.md#track-b-project)

---

<a id="一条最短可行路线如果你只想要一个建议"></a>

## 建议的学习顺序

先学共用基础 `Stage 0 → 1 → 2 → 3`，再选一条路线。

- **路线 A**（用 Personal Agent）　`A1 → A2 → A3 → A4`。做完 A1 就能做专题“用助手比价”，A1–A4 都做过会更顺。
- **路线 B**（用 Coding Agent）　`B1 → B2 → B3 → B4 → B、C 共用 → B5`。通过 B5 就能做专题“用助手比价”。
- **路线 C**（自己做 Agent）　`C1 → C2 → C3 → B、C 共用 → C4`。进阶设计选修。

想让助手操作网页，三条路线都可以选修[最后一章](stages/08-agent-interfaces.zh-Hans.md)。

可以选一个角色练习，也可以直接看[结业专题（Capstone）](CAPSTONE.zh-Hans.md)。

---

> 如果某一项还做不到，回到那一章，对照自我检查再练一次。
