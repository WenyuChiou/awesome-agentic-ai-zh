<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

<div align="center" markdown="1">

![路线 A 可直接用个人助手 App。终端课程和路线 B 的开发课程从 Stage 0–2 开始，也可直接选角色练习。](resources/diagrams/banner.zh-Hans.svg)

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

跟着这份地图，你可以一步步学会使用或搭建 **AI Agent**。每章先用通俗的话解释一个概念，再带你动手练习。

你可以参考精选的[**开源项目**](stages/04-agent-frameworks.zh-Hans.md#-精选-projects)，或跟着网上的[**免费课程**](resources/courses.zh-Hans.md)，学习如何解决工作或生活中遇到的问题。

<a id="-现在就开始"></a>
## <img class="course-symbol" src="resources/ui/course/launch.webp" width="28" height="28" alt=""> 现在就开始

**想用现成的 AI Agent，还是自己做？**

<div class="reader-route-table" role="region" tabindex="0" aria-label="你的选择">
<table align="center">
<thead><tr><th scope="col" width="130">你的选择</th><th scope="col">第一步</th></tr></thead>
<tbody>
<tr><td><strong>A · 直接使用</strong></td><td>打开 AI App（例如 <a href="https://muse.ai/">Meta Muse</a>），试着<a href="branches/for-everyday-users.zh-Hans.md#-第一个练习把虚构消息变成可核对的提醒">把消息整理成提醒草稿</a>，不用写代码。</td></tr>
<tr><td><strong>B · 自己打造</strong></td><td>想做助手或设计工作流程，没写过代码也可以。先在 <a href="stages/00-foundations.zh-Hans.md#expense-practice">Stage 0 做个记账本</a>。会一点 Python？直接到 <a href="stages/01-llm-basics.zh-Hans.md">Stage 1</a>，写几行代码问模型一个问题。</td></tr>
</tbody>
</table>
</div>

- 想先试试 Python？[跟着 Stage 0 运行一次示例](stages/00-foundations.zh-Hans.md#first-local-exercise)。
- 不知道从哪一章开始？[请 AI 帮你制订一份学习计划](resources/study-plan.zh-Hans.md)

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/terminal.webp" width="28" height="28" alt=""> 展开：下载到本机</summary>

```powershell
git clone https://github.com/WenyuChiou/awesome-agentic-ai-zh.git
cd awesome-agentic-ai-zh
```

</details>

<a id="从-stage-0-到-stage-8另有-stage-75-阅读站"></a>
<a id="-课程地图"></a>
## <img class="course-symbol" src="resources/ui/course/branches.webp" width="28" height="28" alt=""> 课程地图

把目标告诉 **AI Agent**（AI 智能体），它会决定下一步，需要时会用工具。每做完一步，它会根据结果决定是继续、换个做法，还是停下来问你。比如，你请它找时间开会。如果你只给它读取日历的权限，就能找出空闲时间，但不能发送邀请。

Track A 有两个起点。只用 App，先[核对提醒草稿](branches/for-everyday-users.zh-Hans.md#reminder-practice)，或[选个练习](#按工作或日常需求选练习)。想让助手用终端修改文件，或选 Track B 自己做工具？从 Stage 0–2 开始。会用 Python 和 Git 的话，先做 Stage 0 的自测。

### 共用基础：Stage 0–2

<div class="reader-route-table" role="region" tabindex="0" aria-label="共用基础路线比较">
<table align="center">
<thead><tr><th scope="col" width="260">Stage</th><th scope="col">想解决什么？</th><th scope="col">你会做什么？</th></tr></thead>
<tbody>
<tr><td><strong>0</strong> · <a href="stages/00-foundations.zh-Hans.md">基础准备</a></td><td>午餐改了，总额对吗？</td><td>用三笔餐费试算。想写代码，再用 Python 读取 JavaScript Object Notation（JSON）格式的数据，再用 Git 保存版本。</td></tr>
<tr><td><strong>1</strong> · <a href="stages/01-llm-basics.zh-Hans.md">语言模型</a></td><td>模型怎么回答问题？</td><td>选本地或云端模型，用程序问它一个问题</td></tr>
<tr><td><strong>2</strong> · <a href="stages/02-prompt-engineering.zh-Hans.md">Prompt 设计</a></td><td>给示例，答案会更准吗？</td><td>同一题试两次，一次给示例，一次不给。再试分步推理 Chain-of-Thought（CoT）</td></tr>
</tbody>
</table>
</div>

<a id="track-a使用-cli-agent-把工作做完"></a>
### Track A：使用现成的 Agent

- **用 App 写提醒。** 朋友发来一句“星期五前交海报”。请助手写一份提醒草稿。朋友没说几点，时间有没有标成“待确认”？提醒是不是还没发送？ [连接日历前，先看助手可以读取或修改哪些数据](branches/for-everyday-users.zh-Hans.md#agent-permissions)。
- **想让助手改文件？** 学完 Stage 0–2，[到 A1 用命令行界面（CLI）改一行再还原](tracks/cli/A1-cli-intro.zh-Hans.md)。

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track A 路线比较">
<table align="center">
<thead><tr><th scope="col" width="260">顺序</th><th scope="col">想解决什么？</th><th scope="col">你会做什么？</th></tr></thead>
<tbody>
<tr><td><strong>A1</strong> · <a href="tracks/cli/A1-cli-intro.zh-Hans.md">选一个 CLI Agent</a></td><td>改错了怎么办？</td><td>让它先读文件，再改一行，确认能还原</td></tr>
<tr><td><strong>A2</strong> · <a href="tracks/cli/A2-cli-workflow.zh-Hans.md">建立可重复流程</a></td><td>每次都要重说规则吗？</td><td>把规则写进项目，换个任务再试一次</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.zh-Hans.md">Claude Code 生态</a></td><td>怎么让它按步骤做？</td><td>像写菜谱一样，把步骤写成 <strong>Skill</strong>。先读 5.1–5.4，5.5–5.8 选读</td></tr>
<tr><td><strong>A3</strong> · <a href="tracks/cli/A3-cli-production.zh-Hans.md">接进真实工作</a></td><td>怎么让它只看不改？</td><td>只给读取权限，查看它做了哪些检查</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.zh-Hans.md">Agent 操作界面（选修）</a></td><td>怎么让它用浏览器？</td><td>请它打开指定的示例网页，核对网址</td></tr>
</tbody>
</table>
</div>

### Track B：从零打造 Agent

让助手先查气温，再写一条天气通知，等你确认后才发送。这一连串步骤就是**工作流程（Workflow）**。

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track B 路线比较">
<table align="center">
<thead><tr><th scope="col">顺序</th><th scope="col">想解决什么？</th><th scope="col">你会做什么？</th></tr></thead>
<tbody>
<tr><td><strong>3</strong> · <a href="stages/03-tool-use-and-hello-agent.zh-Hans.md">工具使用与第一个 Agent Loop</a></td><td>台北现在几度？</td><td>让程序先检查城市名称，再查天气。限制查询次数</td></tr>
<tr><td><strong>4</strong> · <a href="stages/04-agent-frameworks.zh-Hans.md">Workflow Graph 与 Agent 框架</a></td><td>写草稿前要先查资料吗？</td><td>画出“先查再写”和“直接写”两条路，再用框架实现。两条路都要等人确认</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.zh-Hans.md">Claude Code 生态</a></td><td>怎么接入自己的工具？</td><td>用模型上下文协议（Model Context Protocol，<strong>MCP</strong>）接上工具，只开放本次要用的功能</td></tr>
<tr><td><strong>6</strong> · <a href="stages/06-memory-rag.zh-Hans.md">记忆与文档检索</a></td><td>周二几点开馆？答案在哪里？</td><td>先找出开馆公告，再根据公告回答。这叫检索增强生成，英文是 Retrieval-Augmented Generation（<strong>RAG</strong>）</td></tr>
<tr><td><strong>7</strong> · <a href="stages/07-multi-agent-production.zh-Hans.md">Agent 上线工程：可测、可看、可停、可恢复</a></td><td>摘要可以直接发出吗？</td><td>检查内容（<strong>Eval</strong>），等人批准才发送。中断后能接着做</td></tr>
<tr><td><strong>7.5</strong> · <a href="stages/07.5-advanced-agentic-concepts.zh-Hans.md">进阶设计（选修）</a></td><td>多加一道检查有用吗？</td><td>用同一批案例，比较加上检查前后的错误</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.zh-Hans.md">Agent 操作界面</a></td><td>怎么避免点错按钮？</td><td>让程序先核对网页和操作，符合规则才执行</td></tr>
</tbody>
</table>
</div>

**什么时候能开始做[结业项目（Capstone）](CAPSTONE.zh-Hans.md)？**　[记录学习进度](PROGRESS.zh-Hans.md)

- **Track A** 用 App 核对一则提醒草稿，就能[整理报价和周报](CAPSTONE.zh-Hans.md#track-a-project)。用终端则先完成 Stage 0–2、A1、A2、Stage 5 核心和 A3，就能做同一个项目。想让助手操作网页，建议接着学 Stage 8（选修）。
- **Track B** 通过 Stage 0–8 主线的自我检查，就能[做一个比价工具](CAPSTONE.zh-Hans.md#track-b-project)。Stage 7.5 选修。

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" alt=""> 用“查天气”看懂各章的名词</summary>

- Stage 2 · “查台北气温，用摄氏度回答”就是任务说明（**Prompt**）。不给示例、给一个、给几个，分别叫 Zero-Shot、One-Shot、Few-Shot。
- Stage 3 · 查一次、看结果，再决定要不要继续。这是 **Agent Loop**。
- Stage 4 · 先画工作流程图（**Workflow Graph**），再用框架实现。知道城市就查天气，没写城市就先问。
- Stage 5 · 可用的工具和必须遵守的规则，都是运行环境（**Harness**）的一部分。
- Stage 6 · 选出这次要给模型的数据，叫 **Context Engineering**。长期记忆（long-term memory）可以保存你偏好的单位。给文档片段补上地名再建立索引，是上下文检索（contextual retrieval）的一种做法。
- Stage 7 · 发送天气通知前，先等人确认（Human-in-the-loop）。
- Stage 7.5 · 可以先规划、执行、回看结果（Plan–Act–Reflect，简称 PAR loop），也可以请另一个 Agent 按标准评分（agent-as-judge）。

查一次天气，就能同时用到 Prompt、Context、Harness、Loop 和 Graph。它们各有用途，并不是五层固定的架构。
</details>

<details markdown="1">
<summary><img class="course-symbol" src="resources/ui/course/workflow.webp" width="28" height="28" alt=""> 查看时间估算（安排参考，不是截止日期）</summary>

- **Track A** 的终端课程约 8–10 周。
- **Track B** 主线约 16–22 周。每周学 5–8 小时，通常要 5–7 个月。
- 全程有 10 个学习站，包含入门的 Stage 0、八个主题（Stage 1–8）和进阶选读的 Stage 7.5。

</details>

<a id="依你的身份继续走"></a>
### 按工作或日常需求选练习

写文献综述时，可以请助手列出数字和出处，再自己对照原文。开完会，也可以请它把会议记录整理成待办清单。

![你想先试哪件事？挑一个练习就好，不用等到 Stage 8。](resources/diagrams/branch-decision-tree.zh-Hans.svg)

<div class="reader-route-table" role="region" tabindex="0" aria-label="你想先试哪件事？挑一个练习就好，不用等到 Stage 8。">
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
## <img class="course-symbol" src="resources/ui/course/key.webp" width="28" height="28" alt=""> 怎么学才不容易卡住？

1. **先看这一章要做什么。** 看完示例，再读核心概念和必读资料。
2. **照着示例做一次。** 编程练习可以先运行离线测试。
3. **改一个地方再试。** 例如，在查天气的练习里，把台北换成高雄，看看程序查的是哪个城市。

<a id="-先收藏的学习入口"></a>
<a id="-常用学习资源"></a>
## <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" alt=""> 常用学习资源

- 星星越多，越建议先读。更多选择见[完整资源清单](RESOURCES.zh-Hans.md)。
- 要安装终端助手（CLI Agent），或通过[应用程序编程接口（API）](stages/00-foundations.zh-Hans.md)向[大语言模型（LLM）](stages/01-llm-basics.zh-Hans.md)提问，请看[设置指南](resources/setup-guide.zh-Hans.md)。

<div class="reader-reference-table" role="region" tabindex="0" aria-label="学习资源比较">
<table align="center">
  <thead><tr><th>用途</th><th>入口</th><th>什么时候用？</th><th>重要性</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">开始</th><td><a href="resources/setup-guide.zh-Hans.md">零基础设置指南</a></td><td>第一次安装工具</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="docs/HOW_TO_USE.md">如何使用这份教材</a></td><td>准备做第一个练习</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="PROGRESS.zh-Hans.md">学习进度表</a></td><td>记下进度，找下一站</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">学习</th><td><a href="resources/glossary.zh-Hans.md">核心名词表</a></td><td>查不熟悉的名词</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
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
- [**liyupi/ai-guide**](https://github.com/liyupi/ai-guide) — 按主题查找更多 AI 工具和学习资源。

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
