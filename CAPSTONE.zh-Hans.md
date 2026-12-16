# 结业专题 / Capstone

> [繁體中文](./CAPSTONE.md) | **简体中文** | [English](./CAPSTONE.en.md)

学完一条路线后，试着**自己做一个能展示的作品**。结业项目没有标准答案。做完后，用下方的评分表看看哪些地方做得好，哪些还可以改。

**从哪里开始？**

1. 想想工作、研究或生活中，有哪件事常让你花很多时间。选一个**你想解决的问题**。
2. 看看这条路线的“进入条件”，确认你已通过指定章节的自我检查。
3. 完成作品后，对照**评分表（rubric）**逐项自评。每项分为四级，从未达、基本、良好到优秀。
4. 想听听别人的建议？可以在 [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions) 分享作品和自评。

> 想复习某一章？回到该章查看学习目标、进入条件和自我检查。

---

<a id="track-a-project"></a>

## Track A Capstone — CLI Power User

**进入条件**是通过 Stage 0–2、A1、A2、Stage 5 核心（5.1–5.4）和 A3 的自我检查。这个项目练习用终端助手（CLI Agent）完成工作。5.5–5.8 和 Stage 8 都是选修，建议接着学 Stage 8。

**题目**:组一条**你会重复用**的 CLI-agent 工作流,把一件你现在手动做的事自动化。

**想接着做 A3 的讲义练习？** 请助手[检查讲义链接](tracks/cli/A3-cli-production.zh-Hans.md#cli-10)。假设 `README.md` 链接到 `handout.md`，但项目里没有这个文件。第一次报告要指出链接在哪里、缺了哪个文件、可以怎么修。修好后再查一次，确认问题消失。保存两份报告，让同学能照着重做。最后由你发出讲义。

**必要条件**(缺一不可):

- 用一个 CLI agent(Claude Code 或同类)当核心
- 至少接 **1 个** MCP server **或** 自写的 skill / command
- 有明确输入 → 产出可用的成品(不是“跟它聊天”)
- **能被别人重跑**:附 `怎么跑`(安装、设置、执行、预期输出)
- 处理至少 **1 种失败情况**(输入缺、API 失败、结果不对时会怎样)

**交付物**:一个文件夹 / repo,含成品 + `README` + 至少一次真实执行的证据(log / 截图 / 产出文件)+ 150 字内的反思(哪里卡、下次怎么改)。

**时间**:3–8 小时(不含学 stage 的时间)。

### Track A 评分 rubric(自评,四级)

<div align="center" markdown="1">

| 维度 | 未达 | 基本 | 良好 | 优秀 |
|:---|:---|:---|:---|:---|
| 问题真实度 | 玩具题 | 有点用 | 真实、会重复用 | 真实且有可量化指标(省时 / 减错次数等) |
| 工具运用 | 只用基本对话 | 用了 CLI agent | + MCP 或自写 skill/command | 多组件协作且选型有理由 |
| 可重现 | 只有自己跑得动 | 步骤不全 | 别人照 README 跑得起来 | 一键 / 全自动且有前置检查 |
| 韧性 | 一出错就崩 | 有提到风险 | 处理 1 种失败 | 多种失败有 fallback |
| 文件与反思 | 无 | 有 README | README 清楚 + 反思 | 反思具体可指出下一步改进 |

</div>

---

## Track B Capstone — Agent Builder

**进入条件**是通过 Stage 0–8 的自我检查，包括平时可以选读的 Stage 7.5。

**题目**:设计、实作、并**评测**一个解决具体问题的小型系统,二选一:

- **A. Multi-agent**:≥ 2 个分工协作的 agent,有编排逻辑;或
- **B. RAG 系统**:检索 + 生成的完整管线。

**必要条件**(缺一不可):

- 有 tool use
- 有一个对外 interface(CLI / API / chat 任一,对应 Stage 8)
- **有明确 evaluation**：准备一份有版本的 Eval suite，至少 5 个 development cases + 3 个 frozen holdout cases；写清楚成功条件、grader、trial 次数和 baseline，再量通过率／质性结果（这条不可省——这套课最容易跳过的就是“验证”）
- **失败模式分析**:写清楚它在什么情况会坏、你怎么知道
- 架构草图(一张图或一段文字说明组件与数据流)

**交付物**：程序 repo + 架构说明 + Eval 报告（dataset version、development／holdout、每题结果、trial 次数、baseline 与 regression）+ `README` + 200 字内反思（架构哪里判断错、重来会怎么改）。

**时间**:8–20 小时(不含学 stage 的时间)。

### Track B 评分 rubric(自评,四级)

<div align="center" markdown="1">

| 维度 | 未达 | 基本 | 良好 | 优秀 |
|:---|:---|:---|:---|:---|
| 问题定义 | 模糊 | 有目标 | 范围清楚、可验收 | 清楚且说明为何值得做 |
| 架构 | 无设计 | 能跑就好 | multi-agent / RAG 选型有理由 | 设计权衡写得出来 |
| 实作正确性 | 跑不动 | 主流程能跑 | 边界情况也处理 | 稳定且程序可读 |
| **评测严谨度** | 没测 | 手动试几次 | 有版本化 development／holdout cases、成功条件和 grader | 多次 trials、baseline 对照、回归可重跑且 holdout 没有用于调参 |
| 韧性与失败分析 | 无 | 提到风险 | 具体失败模式 | 失败有侦测 + 缓解 |
| 接口与文件 | 无 | 能跑 | interface + README 清楚 | 别人能直接用 |
| 反思 | 无 | 一句话 | 具体(指得出架构或组件选择的具体问题) | 指得出架构级的下一步 |

</div>

---

## 依身份选题(audience flavor)

同一个 capstone,换你的场景就好——不用另外做:

- <img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" alt=""> **researcher**:文献问答 / 实验 log 整理 / 数据预处理 agent
- <img class="course-symbol" src="resources/ui/course/developer.webp" width="28" height="28" alt=""> **developer**:CI 内的 review/triage agent / repo 问答 / 自动化 release note
- <img class="course-symbol" src="resources/ui/course/teacher.webp" width="28" height="28" alt=""> **teacher**:出题 + 评分辅助 / 教材改写 / 课程问答(注意学术诚信边界)
- <img class="course-symbol" src="resources/ui/course/knowledge-worker.webp" width="28" height="28" alt=""> **knowledge-worker**:会议记录 → 行动项 / 跨文件汇整 / 周报初稿
- <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" alt=""> **everyday-user**:个人数据汇整 / 行程与提醒 / 重复杂务自动化

---

## 怎么展示

- 在 [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions) 选好分类，粘贴作品链接和自评。
- 把作品放上 GitHub 或收入作品集。写清楚**做了什么、怎么测、结果如何**。
- 给别人建议时，请对照对方那条路线的评分表，指出作品中哪些地方可以改进。

> 结业项目用本页的评分表。各章的通过条件请看该章的自我检查。
