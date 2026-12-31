<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

<div align="center" markdown="1">

![先读共用基础 Stage 0–3，再选 A 用 Personal Agent、B 用 Coding Agent，或 C 自己做 Agent。B 和 C 中间共用一段，三条路线最后汇集到共用选修。也能直接挑选角色练习。](resources/diagrams/banner.zh-Hans.svg)

# awesome-agentic-ai-zh

**一张引导初学者从零到一学习 AI Agent 的地图。**

[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![繁中](https://img.shields.io/badge/語言-繁體中文-red)](README.md) [![简中](https://img.shields.io/badge/语言-简体中文-orange)](README.zh-Hans.md) [![EN](https://img.shields.io/badge/lang-English-blue)](README.en.md)
![GitHub stars](https://img.shields.io/github/stars/WenyuChiou/awesome-agentic-ai-zh?logo=github)
[![在线文档站](https://img.shields.io/badge/在线阅读-立即开始-2ea44f?style=flat)](https://wenyuchiou.github.io/awesome-agentic-ai-zh/zh-Hans/)

</div>

> <img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" align="absmiddle" alt=""> **第一次用 AI 助手？** 拿起手机，[请它算一次三餐的报销金额](stages/00-foundations.zh-Hans.md#expense-practice)，约 5 分钟。<br>
> <img class="course-symbol" src="resources/ui/course/interface.webp" width="28" height="28" align="absmiddle" alt=""> **想一章一章读？** 打开[在线文档站](https://wenyuchiou.github.io/awesome-agentic-ai-zh/zh-Hans/)，手机也好读。<br>
> <img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> **想直接看代码？** 从[可运行示例](examples/README.zh-Hans.md#first-run)开始，先跑免费的离线测试。

<a id="-这份地图帮你做什么"></a><a id="这份地图帮你做什么"></a>
<a id="-这份地图怎么用"></a>
## <img class="course-symbol" src="resources/ui/course/goal.webp" width="28" height="28" align="absmiddle" alt=""> 这份地图能帮你什么？

不管想用现成的 **AI Agent**、用 **Coding Agent** 改项目，还是自己写一套流程，都能找到通俗讲解、第一个练习和下一步。

这里也整理了[**开源项目**](stages/04-agent-frameworks.zh-Hans.md#-精选-projects)和[**免费课程**](resources/courses.zh-Hans.md)，让你参考别人的做法，解决工作或生活中遇到的问题。

<a id="-现在就开始"></a>
## <img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" align="absmiddle" alt=""> 我该从哪里开始？
读完 [Stage 0](stages/00-foundations.zh-Hans.md) 就能做 A。<br>B、C 建议先读完 Stage 0–3。时间只算第一站的练习，不含安装。

<div class="reader-route-table" role="region" tabindex="0" aria-label="你的选择">
<table align="center">
<thead><tr><th scope="col" width="31%">我想…</th><th scope="col">从这里开始</th></tr></thead>
<tbody>
<tr><td nowrap><img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> <strong>A<br>用 Personal Agent</strong></td><td>现成的 App，例如 <a href="https://muse.ai/"><img src="resources/ui/brands/muse.webp" alt="" width="20" align="absmiddle"> Meta Muse</a> 或 ChatGPT。先<a href="tracks/personal/A1-read-messages.zh-Hans.md">把一堆消息整理成下周清单</a>，不用写代码。<br>约 30 分钟</td></tr>
<tr><td><img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B<br>用 Coding Agent</strong></td><td>和 Claude Code、Codex 等助手一起<a href="tracks/cli/A1-cli-intro.zh-Hans.md">做一个约饭小网页</a>，不用先会写代码。<br>约 40 分钟</td></tr>
<tr><td><img class="course-symbol" src="resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""> <strong>C<br>自己做 Agent</strong></td><td>自己写程序，把步骤接成 <strong>Agentic Workflow</strong>（工作流程）。先到 C1 做一个<a href="stages/03-tool-use-and-hello-agent.zh-Hans.md">会自己查天气的小助手</a>。第一次写程序，先看<a href="resources/first-python.zh-Hans.md#developer-tools">开发前准备</a>。<br>约 2 小时</td></tr>
</tbody>
</table>
</div>
<p align="center"><a href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/zh-Hans/examples/dinner/B5/"><img src="examples/dinner/screens/B2.zh-Hans.png" width="240" alt="做好的约饭网页。周六、周日都有三个人有空，网页两天都推荐，由你决定。"><br>点点看做好的约饭网页</a></p>

## <img class="course-symbol" src="resources/ui/course/model.webp" width="28" height="28" align="absmiddle" alt=""> 什么是 AI Agent？

**AI Agent**（AI 智能体）是能一步步帮你完成任务的 AI 助手。你说明目标，它会判断下一步，需要时会用工具。看过结果，再决定要继续、换个做法，还是停下来问你。

下雨了，你想把逛公园改成参观博物馆。助手可以查哪几家开放、票价多少。即使有购票权限，也得先问你要不要买票。

<a id="从-stage-0-到-stage-8另有-stage-75-阅读站"></a>
<a id="-课程地图"></a>
## <img class="course-symbol" src="resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> 课程地图
三条路线都会用到前面四章，熟悉的可以跳过，也可以[按工作、上学或日常挑练习](#按工作或日常需求选练习)，或[请 AI 陪你练](resources/study-plan.zh-Hans.md)。

<a id="共用基础stage-02"></a>**要花多久？** 每周学 5–8 小时，**路线 A 约 2 周、B 约 8–10 周、C 约 16–22 周**，包含共用基础、阅读，以及换成自己的例子再做一次。各章写的分钟数，只算跟着做一遍。

### 共用基础：Stage 0–3
[试试报销餐费](stages/00-foundations.zh-Hans.md#expense-practice)　用三笔餐费，请助手分别算出花了多少、能报销多少。

<div class="reader-route-table" role="region" tabindex="0" aria-label="共用基础各章">
<table align="center">
<thead><tr><th scope="col" width="31%">章节</th><th scope="col">这章学什么</th></tr></thead>
<tbody>
<tr><td nowrap><a href="stages/00-foundations.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/setup.webp" width="28" height="28" align="absmiddle" alt=""> <strong>0</strong><br>认识 AI 智能体</a></td><td><strong>个人助手也算 AI&nbsp;Agent&nbsp;吗？</strong><br>看看它怎么调整行程，什么事该先问你。</td></tr>
<tr><td><a href="stages/01-llm-basics.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/model.webp" width="28" height="28" align="absmiddle" alt=""> <strong>1</strong><br>认识语言模型</a></td><td><strong>AI 智能体的“大脑”是&#8288;什&#8288;么？</strong><br>看看语言模型如何回答，哪些信息需要另外查。</td></tr>
<tr><td><a href="stages/02-prompt-engineering.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/prompt.webp" width="28" height="28" align="absmiddle" alt=""> <strong>2</strong><br>提示词设计</a></td><td><strong>怎么说，助手才知道我&#8288;要&#8288;什&#8288;么？</strong><br>用东京行程练习写提示词，检查每天的安排会&#8288;不&#8288;会&#8288;太&#8288;赶。</td></tr>
<tr><td><a href="stages/tools-and-skills.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""> <strong>3</strong><br>工具、连接、技能与记忆</a></td><td><strong>助手怎么知道家里还&#8288;有&#8288;没&#8288;有&#8288;蛋？</strong><br>用煮晚餐认识工具、连接、<strong>Skill</strong> 和<strong>记忆</strong>，再按步骤检查买菜清单。</td></tr>
</tbody>
</table>
</div>

<a id="track-a使用现成的-agent"></a><a id="track-a直接使用-ai-agent"></a><a id="-路线-a直接用-ai-agent"></a>
### <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> 路线 A：用 Personal Agent
牙医要改时间，学校有校外活动，电费又快到期，全挤在同一周。路线 A 从这些消息练起：先请助手排成下周清单，最后让它每周日晚上自己开始整理。这种现成的助手叫 **Personal Agent**，例如 Meta Muse、<a href="https://grok.com/product/bot"><img src="resources/ui/brands/grok-bot.png" alt="" width="20" align="absmiddle"> Grok Bot</a>，用 ChatGPT 这类聊天 App 也能练。手机或网页就能做，不用写程序。[先看四站怎么走](branches/for-everyday-users.zh-Hans.md)。

<details class="readme-fold" markdown="1">
<summary>看 A1–A4 各站学什么</summary>

<div class="reader-route-table" role="region" tabindex="0" aria-label="路线 A 各章">
<table align="center">
<thead><tr><th scope="col" width="31%">练习</th><th scope="col">这一站学什么</th></tr></thead>
<tbody>
<tr><td><a href="tracks/personal/A1-read-messages.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/prompt.webp" width="28" height="28" align="absmiddle" alt=""> <strong>A1</strong><br>交代事情</a></td><td><strong>这周好多消息，先看哪个？</strong><br>整堆贴给助手，整理出日期和待办。</td></tr>
<tr><td nowrap><a href="tracks/personal/A2-check-calendar.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> <strong>A2</strong><br>连接与权限</a></td><td><strong>那天有空吗？</strong><br>跟日历对一次，找出撞上的时间。用完把权限收回来。</td></tr>
<tr><td><a href="tracks/personal/A3-save-the-method.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> <strong>A3</strong><br>做成 Skill</a></td><td><strong>每周都要重讲一次吗？</strong><br>用自己的语气回消息，再把做法存成 Skill。</td></tr>
<tr><td><a href="tracks/personal/A4-every-sunday.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/workflow.webp" width="28" height="28" align="absmiddle" alt=""> <strong>A4</strong><br>串成流程</a></td><td><strong>能不能时间到就自己做？</strong><br>每周日先看日历、列出日程，发消息前等你决定。</td></tr>
</tbody>
</table>
</div>
</details>

<a id="track-a使用-cli-agent-把工作做完"></a><a id="track-b用-coding-agent-开发"></a><a id="-路线-b用-coding-agent-开发"></a>
### <img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> 路线 B：用 Coding Agent
**Coding Agent** 能读文件、改文件、执行命令。从 [B1](tracks/cli/A1-cli-intro.zh-Hans.md) 开始，你会带着一个想法，一站一站做成朋友也能用的约饭网页。做好后，关掉助手也能用。

<details class="readme-fold" markdown="1">
<summary>看 B1–B5 各章学什么</summary>

<div class="reader-route-table" role="region" tabindex="0" aria-label="路线 B 各章">
<table align="center">
<thead><tr><th scope="col" width="31%">章节</th><th scope="col">这章学什么</th></tr></thead>
<tbody>
<tr><td nowrap><a href="tracks/cli/A1-cli-intro.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/knowledge-worker.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B1</strong><br>想清楚</a></td><td><strong>朋友在群里回了一堆，怎么找出哪天能约？</strong><br>请助手先问你问题，整理成说明，再做一个草稿。</td></tr>
<tr><td><a href="tracks/cli/A2-cli-workflow.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B2</strong><br>守规则</a></td><td><strong>昨天说过的，它怎么又忘了？</strong><br>把约定存成规则文件，把核对步骤做成 <strong>Skill</strong>。</td></tr>
<tr><td><a href="stages/05-claude-code-ecosystem.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/integrate.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B3</strong><br>接工具</a></td><td><strong>回复都在 Google 表格里，要一笔一笔抄吗？</strong><br>用连接器读。<strong>MCP</strong>（Model Context Protocol）是接工具的规格。</td></tr>
<tr><td nowrap><a href="tracks/cli/code-and-test.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B4</strong><br>串流程</a></td><td><strong>每次约饭都要叫好几次吗？</strong><br>一次交代完，同票就停下来问你。这套安排叫 <strong>Harness</strong>。</td></tr>
<tr><td><a href="stages/harness-and-loop.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B、C 共用</strong><br>边界、Harness 与 Loop</a></td><td><strong>可以让它自己查、自己改吗？</strong><br>画好范围，加一道自动检查，没过就再改，最多三次。</td></tr>
<tr><td nowrap><a href="tracks/cli/A3-cli-production.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/check.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B5</strong><br>做完成</a></td><td><strong>交给朋友，还会准吗？</strong><br>用六题考题修到全部通过，再请朋友当一次组织者。</td></tr>
</tbody>
</table>
</div>
</details>

<a id="track-b从零打造-agent"></a><a id="track-c自己建一套-agentic-workflow"></a><a id="-路线-c自己建一套-agentic-workflow"></a>
### <img class="course-symbol" src="resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""> 路线 C：自己做 Agent
周末想约朋友出门，先查天气、翻公告，再写消息，等你同意才发出。这一连串步骤就是**工作流程（Workflow）**。路线 C 从头到尾都在做同一个出游小助手，一章多一项本事。

<details class="readme-fold" markdown="1">
<summary>看 C1–C4 各章学什么</summary>

[开发前准备](resources/first-python.zh-Hans.md#developer-tools)　先[用 Python 跑一次示例](resources/first-python.zh-Hans.md#first-local-exercise)。你会读取一份用字段和值整理的 JSON（JavaScript Object Notation）资料，再用 Git 保存版本。会了就直接看 C1。

<div class="reader-route-table" role="region" tabindex="0" aria-label="路线 C 各章">
<table align="center">
<thead><tr><th scope="col" width="31%">章节</th><th scope="col">这章学什么</th></tr></thead>
<tbody>
<tr><td><a href="stages/03-tool-use-and-hello-agent.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""> <strong>C1</strong><br>工具与循环</a></td><td><strong>周末哪天适合出门？</strong><br>写一个会自己查天气的助手，查够了就停。</td></tr>
<tr><td nowrap><a href="stages/06-memory-rag.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/memory.webp" width="28" height="28" align="absmiddle" alt=""> <strong>C2</strong><br>查资料、记偏好</a></td><td><strong>星光馆几点开门？</strong><br>先翻公告再回答，叫 <strong>RAG</strong>（Retrieval-Augmented Generation）。你的偏好，先问过你才记。</td></tr>
<tr><td><a href="stages/04-agent-frameworks.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> <strong>C3</strong><br>排流程</a></td><td><strong>去看星星，周六还是周日好？</strong><br>先列步骤，再照着查。写好消息就停下来，等你同意才发出。</td></tr>
<tr><td><a href="stages/harness-and-loop.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> <strong>B、C 共用</strong><br>边界、Harness 与 Loop</a></td><td><strong>助手一直重试，什么时候该停？</strong><br>消息漏了时间就重写，最多三次。</td></tr>
<tr><td><a href="stages/07-multi-agent-production.zh-Hans.md"><img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" align="absmiddle" alt=""> <strong>C4</strong><br>上线</a></td><td><strong>朋友也想用，换个问题还准吗？</strong><br>准备考题（<strong>Eval</strong>），每次改完都重考。断电再重跑，也不会多发一条。</td></tr>
</tbody>
</table>
</div>
</details>

<a id="bc-shared"></a>
### B、C 共用：边界、Harness 与 Loop
做完 B4 或 C3，两条路线在这里会合。**路线 B 调整现成的设置，路线 C 自己写。**

<details class="readme-fold" markdown="1">
<summary>看这两页教哪四件事</summary>

- <img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> [设边界](stages/harness-and-loop.zh-Hans.md#boundaries)　它想删文件，会先问我吗？
- <img class="course-symbol" src="resources/ui/course/developer.webp" width="28" height="28" align="absmiddle" alt=""> [调 Harness](stages/harness-and-loop.zh-Hans.md#harness)　怎么让检查每次都跑，不靠它记得？
- <img class="course-symbol" src="resources/ui/course/workflow.webp" width="28" height="28" align="absmiddle" alt=""> [跑 Loop](stages/harness-and-loop.zh-Hans.md#loop)　没做好，要让它再试几次？
- <img class="course-symbol" src="resources/ui/course/check.webp" width="28" height="28" align="absmiddle" alt=""> [请另一个助手挑错](stages/review-and-trim.zh-Hans.md#review)，再[精简规则](stages/review-and-trim.zh-Hans.md#trim)　换了新模型，哪些规则可以删？
</details>

### 选修：学完再挑
- <img class="course-symbol" src="resources/ui/course/interface.webp" width="28" height="28" align="absmiddle" alt=""> [操作网页](stages/08-agent-interfaces.zh-Hans.md)　三条路线都能学。只想查上课时间，助手该按“立即报名”吗？
- <img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" align="absmiddle" alt=""> [进阶设计](stages/07.5-advanced-agentic-concepts.zh-Hans.md)　适合路线 B、C。多加一道检查，真的值得吗？

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" align="absmiddle" alt=""> 用“约朋友出门”看懂各章的名词</summary>

- [Stage 2](stages/02-prompt-engineering.zh-Hans.md) · “查台北气温，用摄氏度回答”就是任务说明（**Prompt**）。不给示例、给一个、给几个，分别叫 Zero-Shot、One-Shot、Few-Shot。
- [C1](stages/03-tool-use-and-hello-agent.zh-Hans.md) · 查一次、看结果，再决定要不要继续。这是 **Agent Loop**。
- [C2](stages/06-memory-rag.zh-Hans.md) · 选出这次要给模型的资料，叫 **Context Engineering**。长期记忆（long-term memory）可以记住你都坐地铁。替公告的每一段补上馆名再建立索引，是情境检索（contextual retrieval）的一种做法。
- [C3](stages/04-agent-frameworks.zh-Hans.md) · 先画工作流程图（**Workflow Graph**），再用框架实现。查齐了才写消息，发出前先等你确认（Human-in-the-loop）。
- [B、C 共用](stages/harness-and-loop.zh-Hans.md#harness) · 可用的工具和必须遵守的规则，都是执行架构（**Harness**）的一部分。
- [C4](stages/07-multi-agent-production.zh-Hans.md) · 每一步都留下记录（**Trace**），出错时才找得到是哪一步。
- [进阶设计](stages/07.5-advanced-agentic-concepts.zh-Hans.md) · 可以先规划、执行、回看结果（Plan–Act–Reflect，简称 PAR loop），也可以请另一个 Agent 按标准评分（agent-as-judge）。

约一次朋友，就能同时用到 Prompt、Context、Harness、Loop 和 Graph。它们各有用途，并不是五层固定的架构。
</details>

<img class="course-symbol" src="resources/ui/course/goal.webp" width="28" height="28" align="absmiddle" alt=""> **什么时候能开始做[结业专题（Capstone）](CAPSTONE.zh-Hans.md)？**　[记录学习进度](PROGRESS.zh-Hans.md)

<details class="readme-fold" markdown="1">
<summary>看三条路线各要先完成什么</summary>

- **路线 A** 用手机就能做 A1–A4。做完 A1 的下周清单，就能试着[用助手比价](CAPSTONE.zh-Hans.md#track-a-project)。核对附件、更新 Excel 时，用电脑比较方便。
- **路线 B** 完成 Stage 0–3、B1–B5 和 B、C 共用，就能做同一个专题。
- **路线 C** 通过 Stage 0–3、C1–C4 和 B、C 共用的自我检查，就能[做一个比价工具](CAPSTONE.zh-Hans.md#track-b-project)。
</details>

<a id="依你的身份继续走"></a>
### 按工作或日常需求选练习
![你想先试哪件事？六种角色各有一个练习，挑一个就好，不用等到最后一章。](resources/diagrams/branch-decision-tree.zh-Hans.svg)

<details class="readme-fold" markdown="1">
<summary>看六个练习，挑一个开始</summary>

<div class="reader-route-table" role="region" tabindex="0" aria-label="六种角色的练习">
<table align="center">
<thead><tr><th scope="col" width="31%">角色</th><th scope="col">第一个练习，做完检查什么？</th></tr></thead>
<tbody>
<tr><td>研究人员</td><td><a href="branches/for-researcher.zh-Hans.md#-这条路帮你做什么">核对文献综述里的一个数字</a><br>原文的数字代表什么？</td></tr>
<tr><td>开发者</td><td><a href="branches/for-developer.zh-Hans.md#first-exercise">改一句项目说明</a><br>只改了那一句吗？</td></tr>
<tr><td>学生、自学的人</td><td><a href="branches/for-student.zh-Hans.md#first-exercise">准备一道小测题</a><br>不看课本，讲得出来吗？</td></tr>
<tr><td>教师</td><td><a href="branches/for-teacher.zh-Hans.md#first-exercise">设计 15 分钟的影子实验</a><br>科学解释正确吗？</td></tr>
<tr><td nowrap>知识工作者</td><td><a href="branches/for-knowledge-worker.zh-Hans.md#first-exercise">从会议记录列出待办事项</a><br>谁负责？何时完成？</td></tr>
<tr><td>日常用户</td><td><a href="tracks/personal/A1-read-messages.zh-Hans.md">整理下周的消息</a><br>也能设一个每周提醒（A4）</td></tr>
</tbody>
</table>
</div>
</details>

<a id="-怎么学才不容易卡住"></a>
## <img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> 让 AI 陪你学习
先看学习目标，跟着示例做一次。接着只改一个地方再试，看看有什么不同。<br>遇到不懂的词，把原文和这段话一起发给助手。

```text
请用日常生活的例子解释这一段。
一次只讲一个名词，再问我一个问题。
等我回答后，对照原文告诉我哪里理解错了。
```

<a id="-先收藏的学习入口"></a>
<a id="-常用学习资源"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 常用学习资源
遇到不懂的词，先查[术语表](resources/glossary.zh-Hans.md)。第一次安装工具，照着[设置指南](resources/setup-guide.zh-Hans.md)做。

<details class="readme-fold" markdown="1">
<summary>看十个常用入口，星星越多越建议先读</summary>

<div class="reader-reference-table" role="region" tabindex="0" aria-label="学习资源">
<table align="center">
<thead><tr><th scope="col">用途</th><th scope="col">入口</th><th scope="col">什么时候用？</th></tr></thead>
<tbody>
<tr><th nowrap scope="rowgroup" rowspan="3" align="center" valign="middle">开始</th><td><a href="resources/setup-guide.zh-Hans.md">零基础设置指南</a><br>⭐⭐⭐⭐⭐</td><td>第一次安装工具</td></tr>
<tr><td><a href="docs/HOW_TO_USE.zh-Hans.md">怎么用这份学习地图？</a><br>⭐⭐⭐⭐⭐</td><td>准备做第一个练习</td></tr>
<tr><td><a href="PROGRESS.zh-Hans.md">学习进度表</a><br>⭐⭐⭐⭐</td><td>记下进度，找下一站</td></tr>
</tbody>
<tbody>
<tr><th nowrap scope="rowgroup" rowspan="3" align="center" valign="middle">学习</th><td><a href="resources/glossary.zh-Hans.md">术语表</a><br>⭐⭐⭐⭐⭐</td><td>查术语，例如思维链 Chain-of-Thought（CoT）</td></tr>
<tr><td><a href="examples/README.zh-Hans.md">可运行示例入口</a><br>⭐⭐⭐⭐⭐</td><td>跑离线测试</td></tr>
<tr><td><a href="resources/cookbook.zh-Hans.md">实战 Cookbook</a><br>⭐⭐⭐⭐</td><td>跟着示例做一个 Skill</td></tr>
</tbody>
<tbody>
<tr><th nowrap scope="rowgroup" rowspan="4" align="center" valign="middle">查资料</th><td><a href="resources/README.zh-Hans.md">学习资源</a><br>⭐⭐⭐⭐⭐</td><td>按任务找指南或示例</td></tr>
<tr><td><a href="RESOURCES.zh-Hans.md">完整资源清单</a><br>⭐⭐⭐⭐</td><td>找官方文档、课程和社区</td></tr>
<tr><td><a href="resources/cli-agents-guide.zh-Hans.md">CLI 助手指南</a><br>⭐⭐⭐⭐</td><td>比较终端工具</td></tr>
<tr><td><a href="resources/courses.zh-Hans.md">课程与认证地图</a><br>⭐⭐⭐⭐</td><td>找免费课程，分清完成证书、技能徽章和认证考试</td></tr>
</tbody>
</table>
</div>
</details>

### 认识这些 AI 工具与模型

<details class="readme-fold" markdown="1">
<summary>查看 8 个工具与模型的官网</summary>

<ul class="aaz-brand-links" role="list">
<li><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle"> <strong>Anthropic · Claude Code</strong></a> · 在终端用的程序开发助手。</li>
<li><a href="https://antigravity.google/"><img class="aaz-brand-icon" src="resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle"> <strong>Google Antigravity</strong></a> · AI 编程工作环境。</li>
<li><a href="https://gemini.google.com/"><img class="aaz-brand-icon" src="resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle"> <strong>Gemini</strong></a> · Google 的 AI 助手和模型系列。</li>
<li><a href="https://openai.com/codex/"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" src="resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle"></picture> <strong>OpenAI</strong></a> · GPT 模型与 Codex。</li>
<li><a href="https://www.deepseek.com/"><img class="aaz-brand-icon" src="resources/ui/brands/deepseek.svg" alt="" width="24" height="24" align="absmiddle"> <strong>DeepSeek</strong></a> · 可以写程序调用的语言模型。</li>
<li><a href="https://hermesagent.com/docs/"><img class="aaz-brand-icon" src="resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24" align="absmiddle"> <strong>Hermes Agent</strong></a> · 可在本地运行的 AI 助手。</li>
<li><a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="24" height="24" align="absmiddle" /> <strong>Meta Muse</strong></a> · 能连接不同 App 的个人助手。</li>
<li><a href="https://grok.com/product/bot"><img class="aaz-brand-icon" src="resources/ui/brands/grok-bot.png" alt="" width="24" height="24" align="absmiddle" /> <strong>Grok Bot</strong></a> · 可接手多步工作的 Agent。</li>
</ul>
</details>

<a id="-一起改进这张地图"></a>
## <img class="course-symbol" src="resources/ui/course/integrate.webp" width="28" height="28" align="absmiddle" alt=""> 一起改进这张地图
- 发现错字、过时信息或失效链接？可以先看[最近更新](CHANGELOG.md)，再[反馈问题](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues)。
- 想推荐项目或教材，请说明它适合放在哪一章，读者能跟着练习什么。系统会先检查授权、归档状态和最近更新，再由维护者决定是否收录。
- 想提交修改、补翻译，或[认领章节](CONTRIBUTORS.md)？先看[投稿指南](CONTRIBUTING.zh-Hans.md)和[写作规范](resources/style-guide.zh-Hans.md)。

<a id="-重要启发与相关项目"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 重要启发与相关项目
- [**Datawhale Hello-Agents**](https://github.com/datawhalechina/hello-agents) — 跟着章节做完整的 Agent 练习。
- [**Datawhale 社群**](https://github.com/datawhalechina) — 和其他读者一起用中文学习机器学习。
- [**ai-guide**](https://github.com/liyupi/ai-guide) — 按主题查找更多 AI 工具和学习资源。

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 看贡献者与引用格式</summary>

[![Contributors](https://contrib.rocks/image?repo=WenyuChiou/awesome-agentic-ai-zh)](https://github.com/WenyuChiou/awesome-agentic-ai-zh/graphs/contributors)

```bibtex
@misc{awesome_agentic_ai_zh_2026,
  title = {awesome-agentic-ai-zh: A Structured Learning Roadmap for Agentic AI},
  author = {Chiou, Wenyu},
  year = {2026},
  url = {https://github.com/WenyuChiou/awesome-agentic-ai-zh}
}
```

</details>

<a id="-支持与联络"></a>
## <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> 支持与联络
这份学习地图采用 MIT 许可证，会继续免费公开。欢迎点 ⭐ Star，或开 Issue 报告教材问题。

[Buy Me a Coffee](https://buymeacoffee.com/wenyuchiou)（自愿小额支持，不附带回报） · [企业赞助或有条件合作](mailto:wenyuchiou1234@gmail.com?subject=%E8%B5%9E%E5%8A%A9%E5%90%88%E4%BD%9C) · [赞助说明](resources/sponsorship.zh-Hans.md)

[![Greptile: The War on Bugs](https://www.greptile.com/badge.svg)](https://www.greptile.com/?utm_source=oss_badge&utm_medium=readme&utm_campaign=greptile_for_open_source)

<a id="-star-历史"></a>
## <img class="course-symbol" src="resources/ui/course/goal.webp" width="28" height="28" align="absmiddle" alt=""> Star 历史
[![Star History 全球排名](https://api.star-history.com/badge?repo=WenyuChiou/awesome-agentic-ai-zh&type=rank)](https://www.star-history.com/wenyuchiou/awesome-agentic-ai-zh)<br>
[![本项目的 GitHub Star 历史图](https://api.star-history.com/svg?repos=WenyuChiou/awesome-agentic-ai-zh&type=Date)](https://www.star-history.com/#WenyuChiou/awesome-agentic-ai-zh&Date)

<a id="license"></a>
## <img class="course-symbol" src="resources/ui/course/check.webp" width="28" height="28" align="absmiddle" alt=""> License
采用 MIT 授权，由 [@WenyuChiou](https://github.com/WenyuChiou) 维护。
