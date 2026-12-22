<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

<div align="center" markdown="1">

![先读共用基础 Stage 0–3，再选 A 直接用助手、B 开发写程序，或 C 自己建流程。B 和 C 中间共用一段，三条路线最后汇集到共用选修。也能直接挑选角色练习。](resources/diagrams/banner.zh-Hans.svg)

# awesome-agentic-ai-zh

**一张引导初学者从零到一学习 AI Agent 的地图。**

[![License](https://img.shields.io/badge/license-MIT-blue?style=flat)](LICENSE)
[![繁中](https://img.shields.io/badge/語言-繁體中文-red?style=flat)](README.md) [![简中](https://img.shields.io/badge/語言-简体中文-orange?style=flat)](README.zh-Hans.md) [![EN](https://img.shields.io/badge/lang-English-blue?style=flat)](README.en.md)
![GitHub stars](https://img.shields.io/github/stars/WenyuChiou/awesome-agentic-ai-zh?style=flat&logo=github)
[![在线文档站](https://img.shields.io/badge/線上閱讀-立即開始-2ea44f?style=flat)](https://wenyuchiou.github.io/awesome-agentic-ai-zh/)

[![Star History 全球排名](https://api.star-history.com/badge?repo=WenyuChiou/awesome-agentic-ai-zh&type=rank)](https://www.star-history.com/wenyuchiou/awesome-agentic-ai-zh)

</div>

> <img class="course-symbol" src="resources/ui/course/interface.webp" width="28" height="28" alt=""> 手机阅读请使用[在线文档站](https://wenyuchiou.github.io/awesome-agentic-ai-zh/)。

<a id="-这份地图帮你做什么"></a><a id="这份地图帮你做什么"></a>
<a id="-这份地图怎么用"></a>
## <img class="course-symbol" src="resources/ui/course/goal.webp" width="28" height="28" alt=""> 这份地图能帮你什么？

每章先用通俗的话解释一个概念，再带你动手练习。你可以从使用现成的 **AI Agent** 开始，也可以一步步学会自己做。

这里也整理了[**开源项目**](stages/04-agent-frameworks.zh-Hans.md#-精选-projects)和[**免费课程**](resources/courses.zh-Hans.md)，让你参考别人的做法，解决工作或生活中遇到的问题。

## <img class="course-symbol" src="resources/ui/course/model.webp" width="28" height="28" alt=""> 什么是 AI Agent？

**AI Agent**（AI 智能体）是能一步步帮你完成任务的 AI 助手。你说明目标，它会判断下一步，需要时会用工具。看过结果，再决定要继续、换个做法，还是停下来问你。

下雨了，你想把逛公园改成参观博物馆。助手可以查哪几家开放、票价多少。即使有购票权限，也得先问你要不要买票。

<a id="-现在就开始"></a>
## <img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" alt=""> 我该从哪里开始？
**第一次接触？** 先读 [Stage 0](stages/00-foundations.zh-Hans.md)，认识 AI 智能体和常见用途。用手机就能练习。

<div class="reader-route-table" role="region" tabindex="0" aria-label="你的选择">
<table align="center">
<thead><tr><th scope="col" width="31%">我想…</th><th scope="col">从这里开始</th></tr></thead>
<tbody>
<tr><td><strong>A · 直接用 AI Agent</strong></td><td>用 <a href="https://muse.ai/">Meta Muse</a> 这类 App <a href="branches/for-everyday-users.zh-Hans.md#-第一个练习把虚构消息变成可核对的提醒">把一则消息整理成提醒草稿</a>，免写程序。</td></tr>
<tr><td><strong>B · 开发或写程序</strong></td><td>请 <strong>Coding agent</strong> 在你的文件夹里改文件案。先<a href="tracks/cli/A1-cli-intro.zh-Hans.md">改一行，再还原</a>。</td></tr>
<tr><td><strong>C · 自己建一套 Agentic Workflow</strong></td><td>想自己设计工作流程？从 <a href="stages/03-tool-use-and-hello-agent.zh-Hans.md">C1 的模拟天气工具</a> 开始。第一次写程序，先看<a href="resources/first-python.zh-Hans.md#developer-tools">开发前准备</a>。</td></tr>
</tbody>
</table>
</div>

<a id="从-stage-0-到-stage-8另有-stage-75-阅读站"></a>
<a id="-课程地图"></a>
## <img class="course-symbol" src="resources/ui/course/branches.webp" width="28" height="28" alt=""> 课程地图
三条路线都会用到前面四章。熟悉的部分可以跳过，也可以[按情境挑练习](#按工作或日常需求选练习)，或[安排学习计划](resources/study-plan.zh-Hans.md)。

<a id="共用基础stage-02"></a>
### 共用基础：Stage 0–3

<div class="reader-route-table" role="region" tabindex="0" aria-label="共用基础路线比较">
<table align="center">
<thead><tr><th scope="col" width="31%">章节</th><th scope="col">这章学什么</th></tr></thead>
<tbody>
<tr><td><strong>0</strong> · <a href="stages/00-foundations.zh-Hans.md">认识 AI 智能体</a></td><td><strong>个人 AI 智能体也是 AI Agent 吗？</strong><br>看看它怎么调整行程，什么事该先问你。</td></tr>
<tr><td><strong>1</strong> · <a href="stages/01-llm-basics.zh-Hans.md">认识语言模型</a></td><td><strong>AI 智能体的“大脑”是什么？</strong><br>看看语言模型如何回答，哪些信息需要另外查。</td></tr>
<tr><td><strong>2</strong> · <a href="stages/02-prompt-engineering.zh-Hans.md">提示词设计</a></td><td><strong>怎么说，助手才知道我要什么？</strong><br>用东京行程练习写提示词，检查每天的安排会不会太赶。</td></tr>
<tr><td><strong>3</strong> · <a href="stages/tools-and-skills.zh-Hans.md">工具、连接、技能与记忆</a></td><td><strong>助手怎么知道家里还有没有蛋？</strong><br>用煮晚餐认识工具、<strong>MCP</strong>、<strong>Skill</strong> 和<strong>记忆</strong>，再用步骤卡检查买菜清单。</td></tr>
</tbody>
</table>
</div>

[试试报销餐费](stages/00-foundations.zh-Hans.md#expense-practice)　用三笔餐费，请助手分别算出花了多少、能报销多少。

<a id="track-a使用现成的-agent"></a>
<a id="track-a直接使用-ai-agent"></a>
### 路线 A：直接使用 AI Agent
用手机或网页就能做，不用学终端。

<div class="reader-route-table" role="region" tabindex="0" aria-label="路线 A 各章比较">
<table align="center">
<thead><tr><th scope="col" width="31%">练习</th><th scope="col">这一站学什么</th></tr></thead>
<tbody>
<tr><td><strong>A1</strong> · <a href="branches/for-everyday-users.zh-Hans.md#reminder-practice">交代事情</a></td><td><strong>朋友没说几点，助手会自己猜吗？</strong><br>核对提醒草稿，看时间有没有标成“待确认”，再确认消息还没送出。</td></tr>
<tr><td><strong>A2</strong> · <a href="branches/for-everyday-users.zh-Hans.md#agent-permissions">连接与权限</a></td><td><strong>助手想看日历，该让它做什么？</strong><br>替两个人找聚餐时间，看懂哪些权限用不到。</td></tr>
<tr><td><strong>A3</strong> · <a href="branches/for-everyday-users.zh-Hans.md#make-a-skill">做成 Skill</a></td><td><strong>每次约饭，都要从头讲一遍吗？</strong><br>把约饭的步骤存成 Skill，换人换时间再试四次。</td></tr>
<tr><td><strong>A4</strong> · <a href="branches/for-everyday-users.zh-Hans.md#build-a-workflow">串成流程</a></td><td><strong>约一次聚餐，怎么从头接到尾？</strong><br>把读消息、找时段、写邀请和设提醒接起来，该问你时会停。</td></tr>
<tr><td><strong>选修</strong> · <a href="stages/08-agent-interfaces.zh-Hans.md">操作网页</a></td><td><strong>只想查上课时间，助手该按“立即报名”吗？</strong><br>手机就能试开头的公告练习。</td></tr>
</tbody>
</table>
</div>

<a id="track-a使用-cli-agent-把工作做完"></a>
<a id="track-b用-coding-agent-开发"></a>
### 路线 B：用 Coding agent 开发
**Coding agent** 是能读文件、改文件、执行指令的助手。到 [B1](tracks/cli/A1-cli-intro.zh-Hans.md) 试改一行，桌面程序或编辑器都能练。你也可以在终端打指令，这种操作方式叫命令行界面（Command-Line Interface，CLI）。

<div class="reader-route-table" role="region" tabindex="0" aria-label="路线 B 各章比较">
<table align="center">
<thead><tr><th scope="col" width="31%">章节</th><th scope="col">这章学什么</th></tr></thead>
<tbody>
<tr><td><strong>B1</strong> · <a href="tracks/cli/A1-cli-intro.zh-Hans.md">改一行，再还原</a></td><td><strong>照着说明打指令，怎么找不到文件？</strong><br>让助手进文件夹找原因，只改一行，再练习还原。</td></tr>
<tr><td><strong>B2</strong> · <a href="tracks/cli/code-and-test.zh-Hans.md">改程序</a></td><td><strong>改完程序，怎么知道没弄坏？</strong><br>买菜清单漏了过期的蛋。请助手修好，用测试和 Git 自己验收。</td></tr>
<tr><td><strong>B3</strong> · <a href="tracks/cli/A2-cli-workflow.zh-Hans.md">存规则</a></td><td><strong>每次都要重讲一次吗？</strong><br>把“改完跑测试”存成规则，开新对话它还记得。再把分享前检查做成<strong>技能（Skill）</strong>。</td></tr>
<tr><td><strong>B4</strong> · <a href="stages/05-claude-code-ecosystem.zh-Hans.md">接工具</a></td><td><strong>食谱放在别的文件夹，助手读得到吗？</strong><br>用模型上下文协议（Model Context Protocol，<strong>MCP</strong>）接上食谱，只开放读取，再确认它读不到旁边的日记。</td></tr>
<tr><td><strong>B、C 共用</strong> · <a href="stages/harness-and-loop.zh-Hans.md">边界、Harness、Loop</a></td><td><strong>哪些事它可以自己做，哪些要先问我？</strong><br>路线 B 改助手现成的设置。</td></tr>
<tr><td><strong>B5</strong> · <a href="tracks/cli/A3-cli-production.zh-Hans.md">跑完整流程</a></td><td><strong>从一句话的需求，怎么走到新版本？</strong><br>先看计划，再让助手改。上传后由 GitHub 再测一次，最后由你决定要不要合并。</td></tr>
<tr><td><strong>选修</strong> · <a href="stages/08-agent-interfaces.zh-Hans.md">操作网页</a></td><td><strong>怎么知道助手开对网页了？</strong><br>对照网址、画面和操作纪录。</td></tr>
</tbody>
</table>
</div>

<a id="track-b从零打造-agent"></a>
<a id="track-c自己建一套-agentic-workflow"></a>
### 路线 C：自己建一套 Agentic Workflow
先查气温，再写通知，等你确认后才寄出。这一连串步骤就是**工作流程（Workflow）**。路线 C 会带你用程序把它们接起来。

[开发前准备](resources/first-python.zh-Hans.md#developer-tools)　先[用 Python 跑一次范例](resources/first-python.zh-Hans.md#first-local-exercise)。你会读取一份用字段和值整理的 JSON（JavaScript Object Notation）资料，再用 Git 保存版本。会了就直接看 C1。

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" alt=""> 展开：下载到本机</summary>

```powershell
git clone https://github.com/WenyuChiou/awesome-agentic-ai-zh.git
cd awesome-agentic-ai-zh
```

</details>

<div class="reader-route-table" role="region" tabindex="0" aria-label="路线 C 各章比较">
<table align="center">
<thead><tr><th scope="col" width="31%">章节</th><th scope="col">这章学什么</th></tr></thead>
<tbody>
<tr><td><strong>C1</strong> · <a href="stages/03-tool-use-and-hello-agent.zh-Hans.md">工具与循环</a></td><td><strong>助手怎么查到台北的气温？</strong><br>先检查城市和单位。练习工具固定返回 26°C，方便核对，查即时气温才需要接天气资料。</td></tr>
<tr><td><strong>C2</strong> · <a href="stages/06-memory-rag.zh-Hans.md">记忆与查资料</a></td><td><strong>开馆时间和我的偏好，哪个要重新查？</strong><br>先查公告再回答，这叫检索增强生成 <strong>RAG</strong>（Retrieval-Augmented Generation）。偏好经同意后才记住。</td></tr>
<tr><td><strong>C3</strong> · <a href="stages/04-agent-frameworks.zh-Hans.md">排流程</a></td><td><strong>写简介前一定要查资料吗？</strong><br>画出“先查再写”和“直接写”两条路。两条路都要等人确认。</td></tr>
<tr><td><strong>B、C 共用</strong> · <a href="stages/harness-and-loop.zh-Hans.md">边界、Harness、Loop</a></td><td><strong>助手一直重试，什么时候该停？</strong><br>路线 C 自己写这些规则。</td></tr>
<tr><td><strong>C4</strong> · <a href="stages/07-multi-agent-production.zh-Hans.md">上线</a></td><td><strong>改了一版，怎么知道有变好？</strong><br>用评测（Evaluation，<strong>Eval</strong>）找出哪里错。中断后再试，也不会重复寄信。</td></tr>
<tr><td><strong>选修</strong> · <a href="stages/08-agent-interfaces.zh-Hans.md">操作网页与电脑</a></td><td><strong>只想查时间，怎么避免误按报名？</strong><br>限制可操作的页面和按钮，从纪录确认助手做了什么。</td></tr>
</tbody>
</table>
</div>

<a id="bc-shared"></a>
### B、C 共用：设边界、调 Harness、跑 Loop
做完 B4 或 C3，两条路线都到[这一页](stages/harness-and-loop.zh-Hans.md)会合。**路线 B 调整现成的设置，路线 C 自己写。**

<div class="reader-route-table" role="region" tabindex="0" aria-label="B、C 共用观念">
<table align="center">
<thead><tr><th scope="col" width="31%">观念</th><th scope="col">这一段学什么</th></tr></thead>
<tbody>
<tr><td><a href="stages/harness-and-loop.zh-Hans.md#boundaries">设边界</a></td><td><strong>它想删文件案，会先问我吗？</strong><br>先把事情分成“自己做、先问我、不能做”，再试一次挡不挡得住。</td></tr>
<tr><td><a href="stages/harness-and-loop.zh-Hans.md#harness">调 Harness</a></td><td><strong>怎么让检查每次都跑，不靠它记得？</strong><br>规则、工具、权限和检查，合起来叫 <strong>Harness</strong>。这里加一道存档前检查。</td></tr>
<tr><td><a href="stages/harness-and-loop.zh-Hans.md#loop">跑 Loop</a></td><td><strong>没做好，要让它再试几次？</strong><br>做完先检查，不对就改，最多试三次就停下来。</td></tr>
<tr><td><strong>选修</strong> · <a href="stages/07.5-advanced-agentic-concepts.zh-Hans.md">进阶设计</a></td><td><strong>多一道检查值得吗？</strong><br>用同一组题目比较改动前后的错误、花费和时间。</td></tr>
</tbody>
</table>
</div>

**什么时候能开始做[结业项目（Capstone）](CAPSTONE.zh-Hans.md)？**　[记录学习进度](PROGRESS.zh-Hans.md)

- **路线 A** 核对过一则提醒草稿，就能[整理报价和周报](CAPSTONE.zh-Hans.md#track-a-project)。
- **路线 B** 完成 Stage 0–3、B1–B5 和 B、C 共用，就能做同一个专题。想让助手操作网页，建议接着学[操作网页](stages/08-agent-interfaces.zh-Hans.md)（选修）。
- **路线 C** 通过 Stage 0–3、C1–C4 和 B、C 共用的自我检查，就能[做一个比价工具](CAPSTONE.zh-Hans.md#track-b-project)。想把自己的工具接给别的助手，试试 [C1 的练习 7](stages/03-tool-use-and-hello-agent.zh-Hans.md#weather-mcp)（选做）。想请另一个助手分工查资料，看 [B4 的 5.5](stages/05-claude-code-ecosystem.zh-Hans.md#track-b-start)（选修）。进阶设计和操作网页也是选修。

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" alt=""> 用“查天气”看懂各章的名词</summary>

- Stage 2 · “查台北气温，用摄氏度回答”就是任务说明（**Prompt**）。不给示例、给一个、给几个，分别叫 Zero-Shot、One-Shot、Few-Shot。
- C1 · 查一次、看结果，再决定要不要继续。这是 **Agent Loop**。
- C3 · 先画工作流程图（**Workflow Graph**），再用框架实作。知道城市就查天气，没写城市就先问。
- B、C 共用 · 可用的工具和必须遵守的规则，都是执行环境（**Harness**）的一部分。
- C2 · 选出这次要给模型的资料，叫 **Context Engineering**。长期记忆（long-term memory）可以保存你偏好的单位。替文件片段补上地名再建立索引，是情境检索（contextual retrieval）的一种做法。
- C4 · 寄出天气通知前，先等人确认（Human-in-the-loop）。
- 进阶设计 · 可以先规划、执行、回看结果（Plan–Act–Reflect，简称 PAR loop），也可以请另一个 Agent 按标准评分（agent-as-judge）。

查一次天气，就能同时用到 Prompt、Context、Harness、Loop 和 Graph。它们各有用途，并不是五层固定的架构。
</details>

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/workflow.webp" width="28" height="28" alt=""> 查看时间估算（安排参考，不是截止日期）</summary>

下面的时间都包含共用基础（约 1 周）。

- **路线 A** 约 2 周。
- **路线 B** 约 8–10 周。
- **路线 C** 主线约 16–22 周。每周学 5–8 小时，通常要 5–7 个月。
- 先学共用的 Stage 0–3，再走一条路线。A 有四站。B 有五站、C 有四站，中间一起学边界、Harness 和 Loop。操作网页和进阶设计是选修。

</details>

<a id="依你的身份继续走"></a>
### 按工作或日常需求选练习
![你想先试哪件事？挑一个练习就好，不用等到最后一章。](resources/diagrams/branch-decision-tree.zh-Hans.svg)

<div class="reader-route-table" role="region" tabindex="0" aria-label="你想先试哪件事？挑一个练习就好，不用等到最后一章。">
<table align="center">
<thead><tr><th scope="col">角色</th><th scope="col">第一个练习</th><th scope="col">做完检查什么？</th></tr></thead>
<tbody>
<tr><td>研究人员</td><td><a href="branches/for-researcher.zh-Hans.md#-这条路帮你做什么">核对文献综述里的一个数字</a></td><td>原文的数字代表什么？</td></tr>
<tr><td>开发者</td><td><a href="branches/for-developer.zh-Hans.md#-第一个练习完成一次可回滚的小改">改一句项目说明</a></td><td>只改了那一句吗？</td></tr>
<tr><td>教师</td><td><a href="branches/for-teacher.zh-Hans.md#-第一个练习做一份可检查的课堂活动草稿">设计 15 分钟的影子实验</a></td><td>科学解释正确吗？</td></tr>
<tr><td>知识工作者</td><td><a href="branches/for-knowledge-worker.zh-Hans.md#-第一个练习把会议记录变成可核对的行动表">从会议记录列出待办事项</a></td><td>谁负责？何时完成？</td></tr>
<tr><td>日常用户</td><td><a href="branches/for-everyday-users.zh-Hans.md#-第一个练习把虚构消息变成可核对的提醒">写一条提醒草稿</a></td><td>有没有猜测时间？</td></tr>
</tbody>
</table>
</div>

<a id="-怎么学才不容易卡住"></a>
## <img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" alt=""> 让 AI 陪你学习
先看学习目标，跟着示例做一次。接着只改一个地方再试，看看结果有什么不同。<br>
遇到不懂的词，可以把原文和这段话一起发给助手。

```text
请用日常生活的例子解释这一段。
一次只讲一个名词，再问我一个问题。
等我回答后，对照原文告诉我哪里理解错了。
```

下次想接着练，记得保存这次的问题和答案。

<a id="-先收藏的学习入口"></a>
<a id="-常用学习资源"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> 常用学习资源
- 星星越多，越建议先读。更多选择见[完整资源清单](RESOURCES.zh-Hans.md)。
- 要安装终端助手（CLI Agent），或通过[应用程序编程接口（API）](resources/first-python.zh-Hans.md)向[大语言模型（LLM）](stages/01-llm-basics.zh-Hans.md)提问，请看[设置指南](resources/setup-guide.zh-Hans.md)。

<div class="reader-reference-table" role="region" tabindex="0" aria-label="学习资源比较">
<table align="center">
  <thead><tr><th>用途</th><th>入口</th><th>什么时候用？</th><th>重要性</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">开始</th><td><a href="resources/setup-guide.zh-Hans.md">零基础设置指南</a></td><td>第一次安装工具</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="docs/HOW_TO_USE.md">如何使用这份教材</a></td><td>准备做第一个练习</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="PROGRESS.zh-Hans.md">学习进度表</a></td><td>记下进度，找下一站</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">学习</th><td><a href="resources/glossary.zh-Hans.md">核心名词表</a></td><td>查术语，例如思维链 Chain-of-Thought（CoT）</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="examples/README.zh-Hans.md">可执行范例入口</a></td><td>跑离线测试</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="resources/cookbook.zh-Hans.md">实作 Cookbook</a></td><td>跟着示例做一个 Skill</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">查资料</th><td><a href="resources/README.zh-Hans.md">资源工具柜</a></td><td>按任务找指南或示例</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="RESOURCES.zh-Hans.md">完整资源清单</a></td><td>找官方文档、课程和社区</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="resources/cli-agents-guide.zh-Hans.md">CLI Agent 选择指南</a></td><td>比较终端工具</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="resources/courses.zh-Hans.md">课程与认证地图</a></td><td>找免费课程，分清完成证书、技能徽章和认证考试</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
</table>
</div>

### 认识这些 AI 工具与模型

<ul class="aaz-brand-links" role="list">
<li><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="resources/ui/brands/claude.svg" alt="" width="24" height="24"> <strong>Anthropic · Claude Code</strong></a> · 终端编程助手。</li>
<li><a href="https://antigravity.google/"><img class="aaz-brand-icon" src="resources/ui/brands/antigravity.svg" alt="" width="24" height="24"> <strong>Google Antigravity</strong></a> · AI 编程工作环境。</li>
<li><a href="https://openai.com/codex/"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" src="resources/ui/brands/openai.svg" alt="" width="24" height="24"></picture> <strong>OpenAI</strong></a> · GPT 模型与 Codex。</li>
<li><a href="https://www.deepseek.com/"><img class="aaz-brand-icon" src="resources/ui/brands/deepseek.svg" alt="" width="24" height="24"> <strong>DeepSeek</strong></a> · 可用 API 调用的语言模型。</li>
<li><a href="https://hermes-agent.nousresearch.com/docs/"><img class="aaz-brand-icon" src="resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24"> <strong>Hermes Agent</strong></a> · 可在本地运行的 AI 助手。</li>
<li><a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="24" height="24" /> <strong>Meta Muse</strong></a> · 能连接不同 App 的个人助手。</li>
<li><a href="https://grok.com/product/bot"><img class="aaz-brand-icon" src="resources/ui/brands/grok-bot.png" alt="" width="24" height="24" /> <strong>Grok Bot</strong></a> · 可接手多步工作的 Agent。</li>
</ul>

<a id="-一起改进这张地图"></a>
## <img class="course-symbol" src="resources/ui/course/integrate.webp" width="28" height="28" alt=""> 一起改进这张地图
- 发现错字、过时信息或失效链接？可以先看[最近更新](CHANGELOG.md)，再[反馈问题](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues)。
- 想推荐项目或教材，请说明它适合放在哪一章，读者能跟着练习什么。
- 想提交修改？先看[投稿指南](CONTRIBUTING.zh-Hans.md)和[写作规范](resources/style-guide.zh-Hans.md)。

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/tools.webp" width="28" height="28" alt=""> 展开：完整贡献方式与自动检查</summary>

你可以修改文字、补充翻译，或参与[章节维护](CONTRIBUTORS.md)。推荐 GitHub 项目时，系统会检查许可、归档状态和最近更新。维护者会看它能帮读者学到什么，再决定是否收录。

</details>

<a id="-重要启发与相关项目"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> 重要启发与相关项目
- [**Datawhale Hello-Agents**](https://github.com/datawhalechina/hello-agents) — 跟着章节做完整的 Agent 练习。
- [**Datawhale 社群**](https://github.com/datawhalechina) — 和其他读者一起用中文学习机器学习。
- [**ai-guide**](https://github.com/liyupi/ai-guide) — 按主题查找更多 AI 工具和学习资源。

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> 展开：贡献者与引用格式</summary>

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
## <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" alt=""> 支持与联络
这份学习地图采用 MIT 许可证，会继续免费公开。欢迎点 ⭐ Star，或开 Issue 报告教材问题。

[Buy Me a Coffee](https://buymeacoffee.com/wenyuchiou)（自愿小额支持，不附带回报） · [企业赞助或有条件合作](mailto:wenyuchiou1234@gmail.com?subject=%E8%B5%9E%E5%8A%A9%E5%90%88%E4%BD%9C) · [赞助说明](resources/sponsorship.zh-Hans.md)

[![Greptile: The War on Bugs](https://www.greptile.com/badge.svg)](https://www.greptile.com/?utm_source=oss_badge&utm_medium=readme&utm_campaign=greptile_for_open_source)

<a id="-star-历史"></a>
## <img class="course-symbol" src="resources/ui/course/goal.webp" width="28" height="28" alt=""> Star 历史

[![本项目的 GitHub Star 历史图](https://api.star-history.com/svg?repos=WenyuChiou/awesome-agentic-ai-zh&type=Date)](https://www.star-history.com/#WenyuChiou/awesome-agentic-ai-zh&Date)

## License
采用 MIT 授权，由 [@WenyuChiou](https://github.com/WenyuChiou) 维护。
