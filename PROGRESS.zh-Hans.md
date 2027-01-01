# 学习进度追踪 / Progress Tracker

> [繁體中文](./PROGRESS.md) | **简体中文** | [English](./PROGRESS.en.md)

从 Stage 0 开始，再选一条路线。想用手机交代小事选 **路线 A**，想请助手改文件或写程序选 **路线 B**，想自己做 Agent 选 **路线 C**。

**怎么用这份清单**

1. 第一次接触 AI 智能体？从 [Stage 0](stages/00-foundations.zh-Hans.md) 开始。想直接试用 App？先[整理下周的消息](tracks/personal/A1-read-messages.zh-Hans.md)。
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

- [ ] 我能[把一堆消息整理成下周清单](tracks/personal/A1-read-messages.zh-Hans.md)，没写的标“待确认”。（A1）
- [ ] 我会[跟日历对时间](tracks/personal/A2-check-calendar.zh-Hans.md)，也知道怎么把权限收回来。（A2）
- [ ] 我能[把做法存成 Skill](tracks/personal/A3-save-the-method.zh-Hans.md)，换一周的消息也能用。（A3）
- [ ] 我[设好每周日的定时任务或闹钟](tracks/personal/A4-every-sunday.zh-Hans.md)，也知道怎么暂停。（A4）

做完 A1 就可以做专题，[用助手比价](CAPSTONE.zh-Hans.md#track-a-project)，不用学终端。

---

<a id="track-a--cli-power-user"></a>

<a id="track-a--让助手读文件检查修改"></a><a id="track-a--让助手读文件和检查修改"></a>
<a id="路线-b--用-coding-agent-开发"></a>
## 路线 B · 用 Coding Agent

从 B1 开始，跟助手一起做同一个约饭网页。Git 是选做。

- [ ] **[B1](tracks/cli/A1-cli-intro.zh-Hans.md)** 我请助手问完问题，做出约饭网页的草稿，也记下还缺哪三样。
- [ ] **[B2](tracks/cli/A2-cli-workflow.zh-Hans.md)** 开新对话不用重讲，它也知道没回复不算有空。草稿的三个缺口都补好了，还有一个核对用的 Skill。
- [ ] **[B3](stages/05-claude-code-ecosystem.zh-Hans.md)** 我导入 `replies.csv`，看到 4、7、6 人。助手读数据时，没有照着备注里的话去改。自己设 MCP 连接选做。
- [ ] **[B4](tracks/cli/code-and-test.zh-Hans.md)** 我交代一次，它就把回复做成通知草稿。遇到同票，它会停下来问我。
- [ ] **[B、C 共用](stages/harness-and-loop.zh-Hans.md)** 我知道助手能改哪些文件，也看过它自己检查、自己改，试满三次就停。
- [ ] **[B、C 共用（第二页）](stages/review-and-trim.zh-Hans.md)** 我请另一个助手找出可能漏掉的情况，也自己核对过。
- [ ] **[B5](tracks/cli/A3-cli-production.zh-Hans.md)** 六题考题全部通过。朋友没有问我，也用得起来。GitHub 选做。
- [ ] **[操作网页](stages/08-agent-interfaces.zh-Hans.md)**（选修，建议在 B5 后学）我能说出助手操作浏览器时，哪些步骤要先问我。

---

<a id="track-b--agent-builder"></a>
<a id="路线-c--自己建一套-agentic-workflow"></a>
## 路线 C · 自己做 Agent

> 想自己构建助手？先让它用一个工具，再试着把几个步骤连成工作流程。

- [ ] [**C1 — 工具与循环**](stages/03-tool-use-and-hello-agent.zh-Hans.md)　我写的助手会自己查周六和周日的天气，查完就停。
- [ ] [**C2 — 查资料、记偏好**](stages/06-memory-rag.zh-Hans.md)　我的助手先找公告再回答，也只存我同意的偏好。
- [ ] [**C3 — 排流程**](stages/04-agent-frameworks.zh-Hans.md)　我的助手先列步骤再做，没等到我的 `y` 就不发出。
- [ ] **[B、C 共用](stages/harness-and-loop.zh-Hans.md)** 我能替自己的流程写好边界、检查和停下来的条件。
- [ ] **[B、C 共用（第二页）](stages/review-and-trim.zh-Hans.md)** 我请另一个助手挑过错，也试过少写一句系统提示。
- [ ] [**C4 — 上线**](stages/07-multi-agent-production.zh-Hans.md)　每次改完都用六题重考，也查得到哪一步出错。断电重跑，朋友还是只收到一条。
- [ ] [**B3 — 分工查资料（选自路线 B，在这里可选做）**](resources/coding-agent-reference.zh-Hans.md#track-b-start)　请另一个助手查资料前，我知道要先确认哪三件事。
- [ ] [**进阶设计（选修，B、C 共用）**](stages/07.5-advanced-agentic-concepts.zh-Hans.md)　我能说出多加一道检查值不值得。
- [ ] [**操作网页与电脑（选修）**](stages/08-agent-interfaces.zh-Hans.md)　我知道哪些网页操作要先问我，也看得懂执行记录。

---

<a id="选一条-audience-branch对应你的身份"></a>

## 按角色选练习

> 选一个跟你的工作或生活有关的角色，试着用刚学到的方法解决自己的问题。

- [ ] <img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" align="absmiddle" alt=""> [**研究人员**](branches/for-researcher.zh-Hans.md)
- [ ] <img class="course-symbol" src="resources/ui/course/developer.webp" width="28" height="28" align="absmiddle" alt=""> [**开发者**](branches/for-developer.zh-Hans.md)
- [ ] <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> [**学生、自学的人**](branches/for-student.zh-Hans.md)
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

路线 A 读完 Stage 0 就能先做 A1，做 A3 前再读 Stage 3。路线 B、C 建议先读完共用基础 `Stage 0 → 1 → 2 → 3`。

- **路线 A**（用 Personal Agent）　`A1 → A2 → A3 → A4`。做完 A1 就能做专题“用助手比价”，A1–A4 都做过会更顺。
- **路线 B**（用 Coding Agent）　`B1 → B2 → B3 → B4 → B、C 共用 → B5`。通过 B5 就能做专题“用助手比价”。
- **路线 C**（自己做 Agent）　`C1 → C2 → C3 → B、C 共用 → C4`。进阶设计选修。

想让助手操作网页，三条路线都可以选修[最后一章](stages/08-agent-interfaces.zh-Hans.md)。

可以选一个角色练习，也可以直接看[结业专题（Capstone）](CAPSTONE.zh-Hans.md)。

---

> 如果某一项还做不到，回到那一章，对照自我检查再练一次。
