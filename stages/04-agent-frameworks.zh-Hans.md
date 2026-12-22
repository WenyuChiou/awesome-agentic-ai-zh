# C3 — 排流程：Workflow Graph 与 Agent 框架

> [繁體中文](./04-agent-frameworks.md) | **简体中文** | [English](./04-agent-frameworks.en.md)

<a id="stage-4--workflow-graph-与-agent-框架"></a>

> [← C2 记忆与 RAG](06-memory-rag.zh-Hans.md) · **路线 C · 自己建一套流程** · [下一站：B、C 共用](harness-and-loop.zh-Hans.md)

在 C1，助手会查台北的气温。在 C2，它会查景点的开馆时间。现在把两件事接起来，请它写一篇台北旅游简介。

假设景点的地址查到了，开放时间却还没查到。助手该继续找，还是可以动笔了？写完后，谁能决定要不要发布？

先把步骤画出来。助手可以判断还缺哪些信息，程序则要等你同意才能发布。

<!-- freshness: canonical=stages/04-agent-frameworks.md; verified_on=2026-12-16; scope=frameworks,releases,maintenance,licenses,security; max_age_days=90 -->

## 📌 学习目标

- 画出查数据、写草稿和等人确认的顺序。
- 判断哪些步骤用几行程序就够，何时值得用 **框架**。
- 用五个练习比较 LangGraph、CrewAI、Smolagents 和 Pydantic AI 的做法。
- 说明何时需要分工、怎么交接，以及中断后如何继续。

## 🧩 先认识八个核心词

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">先处理什么</th><th scope="col" width="232" nowrap="nowrap">核心词</th><th scope="col" nowrap="nowrap">用通俗的话说</th><th scope="col" nowrap="nowrap">本章用法与注意事项</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">先画路线</th><td><strong>Workflow（工作流程）／Workflow Graph（工作流程图）</strong></td><td>工作流程是做事的顺序，画出来就是流程图。</td><td>查资料、写台北旅游简介、暂停等你确认，每一步都是<strong>节点（node）</strong>。<strong>边（edge）</strong>指向下一步。</td></tr>
<tr><td><strong>Framework（框架）</strong></td><td>现成的工具箱。</td><td>用它把查资料和写草稿连起来，还能保存进度。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">谁来做</th><td><strong>Agent（智能体）</strong></td><td>能按目标决定下一步的助手。</td><td>它可以判断要不要再查，能不能发布由程序把关。</td></tr>
<tr><td><strong>Orchestration（编排）</strong></td><td>像编辑分派工作。</td><td>安排谁查资料、谁写稿、交接哪些资料，出错时从哪一步继续。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">怎么接着做</th><td><strong>State（状态）</strong></td><td>这次工作的笔记。</td><td>记下查到的资料、目前的草稿和你的决定。</td></tr>
<tr><td><strong>Checkpoint（检查点）</strong></td><td>把笔记存成一份进度记录。</td><td>写完草稿先存起来，等你确认后就能接着做。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">交给谁</th><td><strong>Handoff（交接）</strong></td><td>把工作交给另一个助手。</td><td>交给写稿助手时，只给它需要的资料和权限。</td></tr>
<tr><td><strong>Human-in-the-loop（HITL，人在循环中）</strong></td><td>重要决定留给人。</td><td>发布前一定要停下来问你。你没同意，就不能发布。</td></tr>
</tbody>
</table>
</div>

<a id="-先分清loopframework-与-graph"></a>
## 🧭 先分清：Loop、Graph 与 Framework

<div align="center" class="reader-table-picker" markdown="1">

| 名称 | 要回答的问题 | 拿台北简介来试 |
|:---|:---|:---|
| **Agent Loop** | 还需要查吗？ | 查一次、看结果，再决定要不要继续 |
| **Workflow Graph** | 接下来往哪走？ | 看当前状态（state）选分支（branch）。资料够就写稿，缺资料就先查 |
| **Agent Framework** | 有哪些现成工具能用？ | 用框架保存草稿和进度 |
| **Loop Engineering** | 试几次就该停？ | 查不到就停，说明缺了什么 |
| **Production orchestration（上线编排）** | 交给别人用前，还要做什么？ | C4 会教你设预算、检查结果、监看每一步，发布前要有人同意。断线后要能恢复，确认同一篇不会发两次。 |

</div>

C1 的一次来回是 `model → tool call → execute → tool result → model`。流程图里的“查资料”就可以包含这段循环。

先从一个 Agent 开始。需要多个助手分工（**Multi-Agent**）时，再设计交接。你也可能看到 **Graph Engineering** 这个说法，各家用法不同。

## 🗺️ 先看一张选择地图

![四格选择图。左右两列分别由程序或 Agent 决定下一步。上排是一个流程或助手，下排分成多个角色或助手。](../resources/diagrams/agent-framework-choice-map.zh-Hans.png)

写台北简介时，固定先查资料、再写稿，就选左上角的单一流程。让助手读完资料后自己决定要不要再查，就选右上角的单一 Agent。需要分工时，再看下排。

## 🚪 进入条件

- 做完 [C1](03-tool-use-and-hello-agent.zh-Hans.md) 练习 1–3，能说明为什么一次查得到、另一次被挡下。
- 做完 [C2](06-memory-rag.zh-Hans.md)，知道公告要重新查，偏好可以记住。

第一题用不到 `async` 和 `await`，等程序需要一边等资料、一边做别的事再学。

<details markdown="1">
<summary>⏱ 展开时间、环境与预算</summary>

- 建议时间：`2–3 周`，约 `10–15 小时`。不用一次看完 19 个项目。
- 用 Python `3.11` 运行示例。不同练习需要的软件包版本可能冲突，每题都在自己的文件夹创建独立环境。练习 1 用的 CrewAI 版本范围是 `>=1.15,<2.0`。
- Path A：Ollama 练习不收 API 费；你的硬件、电力与下载时间仍有成本。
- Path B 用 Claude Haiku 4.5 比较。每次请求的标准费用是 `输入 tokens ÷ 1,000,000 × $1 + 输出 tokens ÷ 1,000,000 × $5`。一题可能发送多次请求。把五题的所有请求加总，就能估算全章费用。

</details>

## 📚 必修阅读

先看第 1 篇，想想台北简介的哪一步需要模型判断。读过第 2、3 篇后，第 4 项挑一份入门指南就好。

1. [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)：先分清 workflow 与 agent，也看懂为什么要从简单方案开始。
2. [LangGraph — Workflows and Agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)：看固定路线与动态路线怎么写成图。
3. [OpenAI Agents SDK — Multi-agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/)：比较 manager-as-tools 与 handoff。
4. Quickstart 二选一：[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) 或 [CrewAI](https://docs.crewai.com/)；只要先深入一个。

第三方排行榜可以提供候选名单，但不能证明版本、授权、可用性或哪个“最强”。这些事以官方文件与你自己的 eval 为准。

<a id="-什么是-multi-agent-framework"></a>
<a id="-什么是-agent-framework"></a>
## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" alt=""> 什么是 Agent framework？

只查一次气温，沿用 C1 的程序就好。如果每天都要写简介，还要等人确认、保留进度，框架就能省下反复写这些步骤的时间。**一个 Agent 也能用框架。**

<a id="两个维度先分清楚workflow-vs-agent--single-vs-multi"></a>
### 两个维度先分清楚（workflow vs agent / single vs multi）

<div align="center" markdown="1">

| | **Workflow**：程序先写好路线 | **Agent**：模型动态选下一步 |
|:---|:---|:---|
| **一个 Agent** | 线性流程或固定分支 | C1 写过的工具循环 |
| **多个 Agent** | 固定角色与顺序 | 动态 handoff、supervisor 或辩论 |

</div>

两种做法可以放在一起。例如，让模型判断数据够不够，再用程序设置分支（conditional edge）。无论走哪条路，发布前都得等人确认。

<a id="什么时候真的需要-multi-agent不要硬上"></a>
### 什么时候**真的**需要 Multi-Agent（不要硬上）

先用一个 Agent 试做。想增加角色时，先检查下面几件事。

- 工作能拆开做吗？你能说清楚每个角色要交出什么吗？
- 不同角色需要的工具、权限或背景信息（context）有什么不同？分开后能减少哪些混淆？
- 哪些工作可以同时做？最后由谁汇总和核对结果？
- 用同一组题目评测（eval）时，多个 Agent 比一个更可靠吗？这样的提升值得多消耗一些 token，把更多时间花在等待和调试上吗？

如果还看不出分工的好处，先给一个 Agent 准备好工具和必要的背景信息，再给循环设一个次数上限。这样通常更容易测试。多用几个 Agent 也未必会更准或更快。

<details markdown="1">
<summary>展开 Anthropic／Cognition 证据与成本限制</summary>

- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) 建议先从最简单可行方案开始；framework 可能遮住 prompt 与 response，用户仍要懂底层。
- [Anthropic — Multi-agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system) 说明 multi-agent 适合 breadth-first、可平行的研究。文中的 `90.2%` 是特定 research eval 的相对提升，不是“90% 用例”通则；该系统约使用一般 chat 的 `15×` tokens，也不能套到所有任务。
- [Cognition — Don't Build Multi-Agents](https://cognition.ai/blog/dont-build-multi-agents) 强调 context fragmentation：细节散在不同 Agent 后，整体判断可能变差。文章没有提出“90% 用例不该使用”的统计。
- 平行分支的完成时间取决于最慢分支、rate limit、重试与最后整合，不是固定 `1/N`。

</details>

### 五种协作 pattern

**Supervisor（主管 Agent）** 像班长，负责拆工作与合并答案。**Worker（工作 Agent）** 像组员，只拿完成自己任务所需的数据与工具。

<div align="center" class="reader-table-picker" markdown="1">

| Pattern | 一句话形状 | 适合什么 | 先注意什么 |
|:---|:---|:---|:---|
| **Routing／Handoff** | A 判断后交给 B | 客服分类、专家转接 | 交接数据与权限 |
| **Sequential** | A 做完才轮到 B | 有固定先后的流程 | 前一步错误会往后传 |
| **Parallel** | 多份工作同时做 | 可独立搜索或检查 | 最慢分支与合并规则 |
| **Supervisor–Worker** | 一位主管分派多位工作者 | 大任务拆解与汇总 | 主管可能成为瓶颈 |
| **Debate／Peer Review** | 多个角色互相批评 | 高风险判断与复查 | 角色多不等于事实正确 |

</div>

<details markdown="1">
<summary>展开完整 pattern、论文与 Claude Code subagent 对照</summary>

- Routing／Handoff：[OpenAI Agents SDK handoffs](https://openai.github.io/openai-agents-python/handoffs/) 是现行官方入口。[OpenAI Swarm](https://github.com/openai/swarm) 只保留作为教育用 source reading；官方已建议 production 迁移到 Agents SDK。
- Sequential／Supervisor–Worker：[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) 可以把 node、edge、state 与 checkpoint 明确画出。
- Parallel：适合彼此独立的研究方向；若工作共享大量 context 或紧密依赖，分开反而会丢失信息。
- Debate／Society：可延伸阅读 [AutoGen paper](https://arxiv.org/abs/2308.08155)、[CAMEL](https://arxiv.org/abs/2303.17760)、[ChatDev](https://arxiv.org/abs/2307.07924) 与 [Generative Agents](https://arxiv.org/abs/2304.03442)。论文证明一种设计能被研究，不代表它是你的 production 默认方案。
- 如果只想请另一个助手查开放时间，可以用 Claude Code 的子智能体（Subagent）。用设置文件指定它能用的工具，让它在自己的对话里查资料，省下自己写 Python 分派工作的步骤。见 [B4 的 5.5](05-claude-code-ecosystem.zh-Hans.md#track-b-start)。

</details>

### 依需求选工具

<div align="center" class="reader-table-picker" markdown="1">

| 你现在的情况 | 先看什么 | 为什么 |
|:---|:---|:---|
| 一个简单工具循环已经够用 | Raw SDK／C1 写法 | 最透明、最容易调试 |
| 要图式 state、checkpoint、HITL | **LangGraph** | 低阶 orchestration runtime，控制清楚 |
| 要快速做角色式雏形 | **CrewAI** | Agent、Task、Crew 容易上手；Flows 也支持 persistence 与 human feedback |
| 已使用 OpenAI 生态、需要 handoff 与 tracing | **OpenAI Agents SDK** | 需要在工作目录中操作文件时，再看 Sandbox Agents |
| Python／.NET 的 Microsoft 团队 | **Microsoft Agent Framework** | 已 stable，并有 AutoGen／Semantic Kernel 迁移指南 |

</div>

用 Ollama 练习时，先选 LangGraph 或 CrewAI。工具变多后，用同一组题目再测一次，看看上下文多占了多少空间、模型是不是更常选错工具、回答要等多久。再根据结果决定要不要换框架。

<details markdown="1">
<summary>展开进阶 tool patterns</summary>

- **Dynamic tool selection**：先搜索或路由出少量相关工具，再交给模型。可看 [LlamaIndex tools](https://docs.llamaindex.ai/en/stable/module_guides/deploying/agents/tools/)。
- **Tool composition**：把 A 的输出直接接到 B 的输入，减少不必要的中间文字。
- **Tool-augmented retrieval**：把 retriever 当工具，再让 Agent 根据结果决定下一步；完整做法回看 C2。

这三种做法不一定要用 framework。Framework 的价值是少写重复程序、留下 state 与 trace；raw SDK 也能实现。

</details>

## 🛠 动手练习

在项目文件夹打开 PowerShell，也就是看得到 `README.md` 和 `examples` 的那一层。每题的命令会创建独立环境（`.venv`），再跑离线测试。通过后，照该题 README 试本地 Ollama（Path A）。想比较云端 Anthropic（Path B），先看该题的预算上限。

### 练习 1：同一个 agent、两个 framework

**先写草稿。** 用 LangGraph 和 CrewAI 查同一份台北示例数据，写一段简介。先跑两个离线测试。第一个模拟模型请工具查数据，第二个检查 CrewAI 把什么任务交给研究员。等人确认的步骤留到练习 3。

```powershell
if (Test-Path ../../../examples) { Set-Location ../../.. }
Set-Location examples/stage-4/01-same-agent-two-frameworks
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_crewai.py
```

两次都看到 `all pass`，就可以用本机 Ollama [运行两个示例，比较它们写的摘要](../examples/stage-4/01-same-agent-two-frameworks/README.zh-Hans.md#local-comparison)。

预算：Path A 单次 API 费 `$0`；Path B 依 `$1／$5` 每百万输入／输出 tokens 计算。若五题各跑一次，本章总额就是五次实际 token 成本相加。

### 练习 2：多 agent 角色分配

**成果**　研究员（Researcher）查资料，作者（Writer）根据资料写稿，审稿人（Critic）核对事实，检查语气是否合适。你能指出每一步交给下一个角色的是什么。

```powershell
if (Test-Path ../../../examples) { Set-Location ../../.. }
Set-Location examples/stage-4/02-multi-agent-roles
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
```

预算：Path A 单次 API 费 `$0`；Path B 使用同一公式。角色越多，通常会多出 prompt 与调用，但没有固定倍数，请记录实际 tokens。

### 练习 3：图式 workflow

**加上确认步骤。** 用 LangGraph 让程序先判断要不要查资料，写好草稿后暂停。

下面的 `test.py` 会模拟同意和拒绝。两种情况都通过时，屏幕只会显示 `all pass`。

另外用 Ollama 运行 `starter.py`，就能看到 `PUBLISHED`（同意）和 `REJECTED`（拒绝）。示例会自动带入这两个决定，不用你输入，也不会真的发布。

```powershell
if (Test-Path ../../../examples) { Set-Location ../../.. }
Set-Location examples/stage-4/03-graph-workflow
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
```

预算：Path A 单次 API 费 `$0`；Path B 依实际 tokens 计算。Checkpoint 保存的是进度，不会自动降低模型费用。

### 练习 4：CodeAct vs JSON tool

**CodeAct** 让模型写一段代码来完成眼前的任务。你可以用这种方式处理现有工具做不到的事。模型生成的代码一律视为不可信，只能在沙箱（sandbox）或其他受限环境中运行，不能直接放到主机上任意运行。

**成果**：用同一题比较受限 CodeAct 与 JSON tool call，说出哪一条更容易验证。

```powershell
if (Test-Path ../../../examples) { Set-Location ../../.. }
Set-Location examples/stage-4/04-codeact-vs-json-tool
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
```

预算：Path A 单次 API 费 `$0`；Path B 依实际 tokens 计算。Sandbox、容器或受管执行环境可能另收费。

### 练习 5：类型安全 agent

**Type-safe（类型安全）** 要求每个字段的数据都符合指定的类型。例如，这一题的 `confidence` 要填数字。Pydantic 还会检查这个数字是否介于 0 和 1 之间。即使 Structured Output 通过检查，你还是得核对答案是否正确。

**成果**：让 Pydantic AI 返回 `answer`、`confidence` 与 `sources`，并亲眼看到不合规数据被拒绝。

```powershell
if (Test-Path ../../../examples) { Set-Location ../../.. }
Set-Location examples/stage-4/05-typed-agent
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
```

预算：Path A 单次 API 费 `$0`；Path B 依实际 tokens 计算。Schema 验证失败后的重试也会产生 token 成本。

<details markdown="1">
<summary>展开五题的 Path A／Path B 与排错入口</summary>

每个文件夹都有三语 README、`starter.py`、`starter_anthropic.py`、`test.py` 与 `test_anthropic.py`。先安装 requirements，再运行 mock test；成功后才按 README 启动真实模型：

1. [练习 1 README](../examples/stage-4/01-same-agent-two-frameworks/README.zh-Hans.md)
2. [练习 2 README](../examples/stage-4/02-multi-agent-roles/README.zh-Hans.md)
3. [练习 3 README](../examples/stage-4/03-graph-workflow/README.zh-Hans.md)
4. [练习 4 README](../examples/stage-4/04-codeact-vs-json-tool/README.zh-Hans.md)
5. [练习 5 README](../examples/stage-4/05-typed-agent/README.zh-Hans.md)

如果 `py -3.11` 找不到 Python，先用 `py -0p` 看已安装的版本。安装 Python 3.11 后，从这题的第一行命令重新开始。

</details>

<a id="-推荐小项目有人先检查的研究摘要流程"></a>

## 🎒 推荐小项目：写一篇台北旅游简介，确认后再发布

用示例数据做一份台北简介，附上信息来源。先让一个助手完成，再试着把查数据和写稿分给两个助手。你能核对每一句话的来源吗？

**完成条件** 是拒绝时不发布，同意后才继续。练习 3 的检查点只存在内存里。想关掉程序再接着做，还要把进度存到文件或数据库。

**先画出权限**：让研究助理只读指定资料。发布工具要等人确认内容和目的地后，才由程序放行。先看 [Agent 安全入门](../resources/agent-security.zh-Hans.md)，再到 C4 测试模拟流程会不会等人批准。

## 🎯 精选 Projects

练习 3 里，什么情况会出现 `REJECTED`？换个例子试试看。在 [Hugging Face 的邮件示例](https://huggingface.co/learn/agents-course/en/unit2/langgraph/first_graph) 找到 `route_email`，看它怎么分出垃圾邮件。

想自己改一条规则，再看 [LangGraph](https://github.com/langchain-ai/langgraph) ⭐⭐⭐⭐⭐。星级代表本章建议的阅读顺序。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精选项目与学习资源" data-stage-projects="true">
<table align="center">
  <thead>
    <tr>
      <th scope="col">分类</th>
      <th scope="col">Project</th>
      <th scope="col">推荐度</th>
      <th scope="col">适合谁</th>
      <th scope="col">状态／授权与限制</th>
    </tr>
  </thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Production orchestration</th><td><a href="https://github.com/langchain-ai/langgraph">LangGraph</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>要 state、checkpoint、HITL 与可重播流程。</td><td>维护中；MIT。低阶 runtime，需要自己做较多设计。</td></tr>
    <tr><td><a href="https://github.com/microsoft/semantic-kernel">Microsoft Semantic Kernel</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>既有 .NET／Java／Python Microsoft 技术栈。</td><td>维护中；MIT。Microsoft 另提供迁移到 Agent Framework 的指南。</td></tr>
    <tr><td><a href="https://github.com/agno-agi/agno">Agno</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>要把 Agent、Team、Workflow 接到 AgentOS 管理。</td><td>维护中；Apache-2.0。平台范围大，先确认是否真的需要整套。</td></tr>
    <tr><td><a href="https://learn.microsoft.com/en-us/agent-framework/overview/">Microsoft Agent Framework</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>新建 Python／.NET Microsoft Agent 项目。</td><td>Python 1.x stable；MIT。有 AutoGen／Semantic Kernel 官方迁移路径。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">快速雏形／多 Agent</th><td><a href="https://github.com/crewAIInc/crewAI">CrewAI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>快速做 researcher → writer → reviewer 角色流程。</td><td>维护中；MIT。Flows 已支持 persistence、resume 与 human feedback。</td></tr>
    <tr><td><a href="https://github.com/microsoft/autogen">Microsoft AutoGen</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>查阅现有多 Agent 项目或准备迁移。</td><td>已归档，停止安全更新。文档采用 CC-BY-4.0（LICENSE），代码另用 MIT（LICENSE-CODE）。使用 <code>autogen-agentchat</code> 0.7.x 的项目可查迁移指南。</td></tr>
    <tr><td><a href="https://github.com/openai/openai-agents-python">OpenAI Agents SDK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>已使用 OpenAI 生态，需要 handoff、guardrail 与 tracing。</td><td>维护中，MIT。官方文档已移除 Sandbox Agents 的 beta 标记。隔离程度取决于运行环境和设置。</td></tr>
    <tr><td><a href="https://github.com/langchain-ai/deepagents">Deep Agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>要 planning、filesystem、subagent、memory 与 permissions 的完整 harness。</td><td>维护中；MIT。建在 LangGraph 上；简单 Agent 用它可能太重。</td></tr>
    <tr><td><a href="https://github.com/openai/swarm">OpenAI Swarm</a>（教育）</td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想读小型 source，理解 Agent 与 handoff。</td><td>冻结／历史教育用途；MIT。官方已由 Agents SDK 取代，不用于新 production 项目。</td></tr>
    <tr><td><a href="https://github.com/strands-agents/harness-sdk">Strands Agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>AWS／Bedrock 团队，或需要 Python／TypeScript SDK。</td><td>维护中；Apache-2.0。canonical repo 已由旧 <code>sdk-python</code> 移到 <code>harness-sdk</code>。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">特殊路线</th><td><a href="https://github.com/huggingface/smolagents">Hugging Face Smolagents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想比较 CodeAct 与 tool calling，或使用 Hugging Face 生态。</td><td>维护中；Apache-2.0。模型生成 code 必须隔离执行。</td></tr>
    <tr><td><a href="https://github.com/pydantic/pydantic-ai">Pydantic AI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>需要为依赖项指定类型，并自动验证结构化输出。</td><td>维护中，MIT。假设城市字段只要求文本，你问台北，助手填了高雄，仍能通过格式检查（Schema 验证）。还要核对内容。</td></tr>
    <tr><td><a href="https://github.com/letta-ai/letta-code">Letta</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>长 session、跨日记忆与 persona-stable 助手。</td><td>现行代码在 <code>letta-code</code>，采 Apache-2.0。旧版 V1 API 服务器已退役。记忆设计见 C2。</td></tr>
    <tr><td><a href="https://github.com/vercel/eve">Vercel Eve</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>TypeScript／Vercel 团队，需要 durable workflow、sandbox 与 approvals。</td><td>Apache-2.0。2026-06 开放 Public Preview，2026-11-17 正式推出 1.0。旧项目先看升级指南。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">特化</th><td><a href="https://github.com/run-llama/llama_index">LlamaIndex Agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>文件密集、retrieval 与知识工作流程。</td><td>维护中；MIT。强项是数据与 retrieval，不是所有 orchestration 场景。</td></tr>
    <tr><td><a href="https://github.com/agentscope-ai/agentscope">AgentScope</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>研究多 Agent、需要可视化与 studio 工具。</td><td>维护中；Apache-2.0。先确认社区、部署与语言需求。</td></tr>
    <tr><td><a href="https://github.com/langchain-ai/langchain">LangChain</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>要模型、retrieval、tool 与 middleware 的高阶积木。</td><td>维护中；MIT。复杂 orchestration 可下沉到 LangGraph。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">基础设施</th><td><a href="https://github.com/maximhq/bifrost">Bifrost</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想自建 gateway，以统一接口连接多家 provider，并练习 routing、fallback 与 load balancing。</td><td>维护中；Apache-2.0。它是 infrastructure，不是 Agent framework；adaptive load balancing、clustering 与部分 guardrails 属于 enterprise 功能。</td></tr>
    <tr><td><a href="https://github.com/BerriAI/litellm">LiteLLM</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想用 Python SDK 或 OpenAI-compatible proxy 统一切换多家 provider。</td><td>维护中。按根目录的 LICENSE，<code>litellm/enterprise/</code> 另有授权，其余采用 MIT。</td></tr>
  </tbody>
</table>
</div>

<small>框架、版本和授权核查（含 Bifrost 和 AutoGen）于 2026-12-16 UTC 完成。</small>

<a id="-进-stage-5-前的自我检查"></a>
## ✅ 往下走之前的自我检查

- [ ] 我能分清 Agent Loop、Agent framework、Workflow Graph 与 Multi-Agent，不把它们当同一件事。
- [ ] 我能用同一份简介比较一个助手和两个助手的成果，说明分工有没有帮上忙。
- [ ] 我知道要记下哪些数据（State）、在哪里存进度（Checkpoint）、交给谁（Handoff），以及何时请人决定（HITL）。
- [ ] 我跑过五题的离线测试，并完成至少一条 Ollama Path A。
- [ ] 我知道 CodeAct 产生的程序要隔离运行。就算输出类型正确，景点的开放时间也可能写错。

如果还分不清哪一步该由谁决定，回看上面的选择图就好，不用重读 19 行对比表。

流程排好了，助手自己跑的时候，谁来检查？试几次该停？到 [B、C 共用](harness-and-loop.zh-Hans.md) 设好边界、检查和停止条件，再进 C4。

<details markdown="1">
<summary>💡 展开疑难排解与后续路由</summary>

- 想用现成的助手分工查资料（选读）：看 [B4 的 5.5](05-claude-code-ecosystem.zh-Hans.md#track-b-start)。
- 想了解长期记忆：回看 [C2](06-memory-rag.zh-Hans.md)。
- 想把 multi-agent 上线、做 eval 与 observability：到 [C4](07-multi-agent-production.zh-Hans.md)。
- 想看更前沿的 harness、dynamic workflow 与失败研究：看选修的[进阶设计](07.5-advanced-agentic-concepts.zh-Hans.md)。
- 想让 Agent 操作浏览器、电脑或 sandbox：到选修章。

</details>
