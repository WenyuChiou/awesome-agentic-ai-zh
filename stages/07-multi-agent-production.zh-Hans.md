# C4 — Agent 上线工程：可测、可看、可停、可恢复

> [繁體中文](./07-multi-agent-production.md) | **简体中文** | [English](./07-multi-agent-production.en.md)

<a id="stage-7--agent-上线工程可测可看可停可恢复"></a>

> [← B、C 共用](review-and-trim.zh-Hans.md) · **路线 C · 自己做 Agent** · 下一站：[结业专题](../CAPSTONE.zh-Hans.md#track-b-project)

<!-- freshness: canonical=stages/07-multi-agent-production.md; verified_on=2026-12-16; scope=evals,observability,human-approval,persistence,recovery,orchestration,resources; max_age_days=90 -->

C2 的公告写着星光馆周二上午 9 点开，没写票价。

## 🧭 这一关在做什么（先定位）

你把开馆时间发给朋友。邮件刚发出，程序就停了。重启后，朋友会收到两封吗？

这次换**研究助理**查三个来源、写摘要，等你批准才发给同事。怎么查它发了几次？

核对来源、批准和发送记录，让助手可测、可看、可停、可恢复。这称为 **Agent Production Engineering（Agent 上线工程）**。

> **明确成功标准 → 记录步骤 → 高风险操作先请人批准 → 测试中断后能否继续 → 交给别人使用**

先用一个 Agent。需要分工或独立检查时再加。

<details markdown="1">
<summary>⏱ 展开：时间、环境、费用与安全提醒</summary>

- 建议分 4–6 次做，每次 1–2 小时。
- 需要 `uv`（[怎么装](../resources/setup-guide.zh-Hans.md#install-python)）。练习 4 想试容器部署，再安装 Docker。
- 只跑离线测试不用下载模型。想用 Ollama 实际跑，这一站改用 `qwen3.5:4b`，要再下载约 4 GB。
- 每个练习都先跑不需 API 密钥的测试。要调用付费模型时，先设小额预算。
- 做事记录可能包含提示、工具输入与模型回答。不要把密码、个人信息或客户数据直接送进追踪平台。
- 多一个 Agent 通常就多一份模型调用、延迟与调试工作。不要假设多 Agent 一定比较快或比较准。

<div align="center" markdown="1">

| 你想确认什么 | 可以先做什么 | 看哪份记录 |
|:---|:---|:---|
| 不知道摘要算不算成功 | 先写固定案例与成功条件 | 可重跑的检查结果 |
| 找不到出错的步骤 | 记录每一步、错误、时间与成本 | 一次完整的做事记录 |
| 会发邮件、付款、删除或写入数据 | 动手前先暂停，保存进度并请人批准 | 谁同意了，以及要从哪里继续 |
| 前三项都能重跑并通过 | 才交给别人使用 | 系统是否正常、怎么停止、怎么回到旧版 |

</div>

</details>

## 📌 学习目标

1. 说明助手在哪里工作、何时重试，以及怎么决定下一步。
2. 把答错的题目留着，改完再测。
3. 找到一次任务里的每一步、错误、时间与成本。
4. 让高风险动作先停下问人，并能从正确位置继续。
5. 用同一组证据判断系统能不能交给别人使用。

<a id="-先认识核心词"></a>
## 🧩 先认识十九个核心词

先看“再证明做对了”那一组就好。

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">先解决什么</th><th scope="col">核心词</th><th scope="col">通俗解释</th><th scope="col">这一章怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">先让任务跑得动</th><td><strong>Agent Harness（执行架构）</strong></td><td>模型是厨师，这是整间厨房</td><td>把工具、权限、状态、错误处理与记录接到模型外面；本章用它安全地查资料与准备摘要</td></tr>
<tr><td><strong>Agent Loop（智能体循环）</strong></td><td>做一步、看结果，再决定下一步</td><td>模型在一次任务里反复选动作、读取工具结果，直到完成、超出限制或需要问人</td></tr>
<tr><td><strong>Workflow Graph（工作流程图）</strong></td><td>有岔路的路线图</td><td>用步骤、连接、条件与状态排出不同情况该走的路；本章用它安排查数据、检查与发送前批准</td></tr>
<tr><td><strong>Orchestration（编排）</strong></td><td>安排谁先做、谁后做</td><td>控制步骤、数据流、角色、重试与停止条件</td></tr>
<tr><td><strong>Multi-Agent（多 Agent）</strong></td><td>几个 AI 帮手分工</td><td>多个 Agent 以清楚角色共同完成任务；它是选择，不是每套系统都需要</td></tr>
<tr><td><strong>Handoff（交接）</strong></td><td>把接力棒和笔记一起交出去</td><td>一个 Agent 把控制权、必要数据与成果证据交给另一个 Agent</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">再证明做对了</th><td><strong>Evaluation／Eval（评测）</strong></td><td>用同一张检查表反复检查</td><td>用固定案例、环境、评分方法与门槛测量 Agent 的结果和过程</td></tr>
<tr><td><strong>Outcome（结果）</strong></td><td>最后真的发生什么</td><td>任务结束时外部可验证的状态；本章要确认摘要真的包含三个合格来源，而不是只相信 Agent 说“完成了”</td></tr>
<tr><td><strong>Trajectory（轨迹）</strong></td><td>一路留下的脚印</td><td>一次运行中做过的事，包括工具调用、中间结果、错误与输出</td></tr>
<tr><td><strong>Grader（评分器）</strong></td><td>照规则批改一份答案</td><td>依成功条件为一个 Eval Case 评分的方法、程序或模型；本章要求保留规则与人工抽查</td></tr>
<tr><td><strong>Evaluation Harness（评测执行架构）</strong></td><td>固定出题、收卷和计分的考场</td><td>加载案例、重跑 Agent、调用 grader 并保存结果的测试系统；它和负责日常执行的 Agent Harness 不是同一个责任</td></tr>
<tr><td><strong>Trace（追踪记录）</strong></td><td>把一路的脚印收进一本记录簿</td><td>一次任务中依时间排列的步骤、工具调用、错误与结果；本章用它找出哪一步出错</td></tr>
<tr><td><strong>Observability（可观测性）</strong></td><td>替系统装透明窗</td><td>用追踪记录、日志与数值指标看见内部状态；本章用它找出摘要在哪一步漏掉来源</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">最后让它能停、能接着做</th><td><strong>Guardrail（护栏）</strong></td><td>先挡住不能做的事</td><td>限制输入、输出、工具权限或高风险操作的规则</td></tr>
<tr><td><strong>Human Approval（人工批准）</strong></td><td>危险动作先问人</td><td>运行敏感 tool call 前暂停，由人批准、修改或拒绝</td></tr>
<tr><td><strong>Checkpoint（检查点）</strong></td><td>先存盘再往下走</td><td>保存目前做到哪里和版本信息，让任务可以恢复</td></tr>
<tr><td><strong>Resume（续跑）</strong></td><td>回到存盘点继续</td><td>用同一个任务编号加载检查点并继续运行</td></tr>
<tr><td><strong>Recovery（恢复）</strong></td><td>跌倒后安全回来</td><td>失败后停止、重试、补偿或人工接手的策略</td></tr>
<tr><td><strong>Idempotency（幂等）</strong></td><td>按两次也只做一次</td><td>使用相同重试识别码时，不会重复发邮件、付款或写入数据</td></tr>
</tbody>
</table>
</div>

**Prompt（提示）** 是你给模型的指令和材料。**Context（上下文）** 是这一步用得到的信息。

## 🚪 进入条件

做完 [C1](03-tool-use-and-hello-agent.zh-Hans.md)、[C2](06-memory-rag.zh-Hans.md)、[C3](04-agent-frameworks.zh-Hans.md) 和 [B、C 共用](harness-and-loop.zh-Hans.md)。

先做四个核心练习。想先动手，直接跳到[核心练习 1](#核心练习-1eval)，看到不懂的词再回来查。

## 📚 必修阅读

先按 production 顺序读这六份：

1. [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)：先分清 **Outcome** 与完整 **Trajectory**；Agent 说“完成”不等于外部结果真的完成。
2. [OpenAI Agents SDK — Tracing](https://openai.github.io/openai-agents-python/tracing/)：看 trace、span、tool、handoff 与 guardrail 事件如何串起一次 run。
3. [OpenAI Agents SDK — Human-in-the-loop](https://openai.github.io/openai-agents-python/human_in_the_loop/)：敏感工具先暂停，再保存 `RunState`、批准或拒绝并 resume。
4. [LangGraph — Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)：分清 checkpoint 与跨 thread store，知道中断、恢复与长期记忆不是同一件事。
5. [LangGraph — Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)：看人工批准如何暂停与续跑，以及为什么 interrupt 前的副作用必须幂等。
6. [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)：先用简单组合，只有真的需要分工时才增加自主性或 Multi-Agent。

<details markdown="1">
<summary>📖 展开：延伸阅读与用途</summary>

1. [Anthropic — Develop tests and evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)：先写可测量的成功标准，再选评分方式。
2. [OpenAI Agents SDK — Testing utilities](https://openai.github.io/openai-agents-python/testing/)：用可重复的假模型测试，不必每次花 API 费用。
3. [OpenAI Agents SDK — Running agents](https://openai.github.io/openai-agents-python/running_agents/)：看一次 Agent Loop 如何反复运行，并用 `max_turns` 停下来。
4. [OpenAI Agents SDK — Multi-agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/)：比较 manager 与 **Handoff**；这是选修，不是第一个 production 步骤。
5. [LangGraph — Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)：分清固定 Workflow 与会自己决定下一步的 Agent。
6. [Microsoft Agent Framework — Workflow concepts](https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/)：看 executor、edge、event 与 state 怎么组成 Workflow Graph。
7. [OpenAI — Harness engineering](https://openai.com/index/harness-engineering/)：看环境、反馈回路与机器规则如何帮 Agent 稳定工作。
8. [OpenTelemetry — Traces](https://opentelemetry.io/docs/concepts/signals/traces/) 看一封邮件从查资料到发送，哪些步骤要留下记录。不同工具记录的字段可能不同。

</details>

<a id="五层工程分工prompt--context--harness--loop--graph"></a>
<a id="-harnessloopgraph-各自管什么"></a>
## 🧭 Harness、Loop、Graph 与 Eval 怎么合作？

研究助手少查了一个来源。谁决定要再查一次？谁检查最后的摘要？

<div align="center" markdown="1">

| 责任 | 白话问题 | 研究助理例子 |
|:---|:---|:---|
| **Agent Harness** | 它在哪里安全做事？ | 只允许读数据；准备发送时必须停下 |
| **Agent Loop** | 它为什么再做一轮？ | 少一个来源就再查一次；达到上限就停止 |
| **Workflow Graph** | 遇到不同情况要往哪走？ | 来源不足就回去查；足够就进入人工批准 |
| **Eval** | 我怎么知道结果和过程合格？ | 检查三个来源、引用正确、没有跳过批准 |

</div>

摘要整理好了，能发了吗？沿着箭头走到“请人批准”。同意才发送，否则就停。图下方的 **Grader** 要核对三个来源（**Outcome**），也要查发邮件前有没有得到批准（**Trajectory**）。

![虚线框是 Agent Harness，助手在批准前只能读资料。少一个来源就回头再查，这是 Agent Loop。请人批准后，Workflow Graph 分成两路，同意才发送，拒绝或没回复就停。最下排的 Grader 检查结果（Outcome）与过程（Trajectory）。](../resources/diagrams/agent-production-relationship.zh-Hans.png)

Eval 可以让 Loop 重试、让 Graph 换路，或要求 Harness 停止。把 Harness 和 Eval 放在一起，仍不会自动产生“何时重复、何时停止”的 Loop。

学习顺序是 [C1 的 Agent Loop](03-tool-use-and-hello-agent.zh-Hans.md) → [C3 的 Workflow Graph／Agent Framework](04-agent-frameworks.zh-Hans.md) → 本章的安全上线集成。**Loop Engineering** 是 IBM 使用的新兴说法。**Graph Engineering** 的用法还不统一。

<a id="-harness-engineering--production-agent-runtime-的工程设计--本-stage-核心概念"></a>
<a id="agent-harness"></a>

## 🏗 Agent Harness：先把安全工作间准备好

模型像会想办法的大脑，但它不能自己读文件、发邮件或保存进度。Agent Harness 把工具和规则接在模型旁边，也常负责运行 Agent Loop。外层调度器可以多次调用同一个 Harness，所以 Harness 不只代表一次很短的运行。正式设计这个环境的工作常叫 **Harness Engineering**。来源：[OpenAI — Harness engineering](https://openai.com/index/harness-engineering/)、[Anthropic — Agent harness 定义](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)、[Anthropic — Managed agents](https://www.anthropic.com/engineering/managed-agents)。

### Harness 的 8 个核心组件

这八项是本项目的 production 检查表，不是全世界唯一的官方分类。

<div align="center" markdown="1">

| 组件 | 通俗解释 | 上线前要问 |
|:---|:---|:---|
| **1. Orchestration／Run loop** | 决定下一步做什么 | 谁开始、谁停止、交接失败怎么办？ |
| **2. Tool／Permission boundary** | 只给它需要的钥匙 | 哪些工具能读、能写、能删？派 Subagent 前见 [B3 5.5 的三个检查](../resources/coding-agent-reference.zh-Hans.md#subagent-preflight-checks)。 |
| **3. Context／State／Checkpoint** | 保存它现在做到哪里 | 中断后能不能从正确位置继续？ |
| **4. Retry／Recovery／Idempotency** | 跌倒能重来，又不会重复扣款 | 重试会不会重复发邮件、付款或写数据？ |
| **5. Guardrail／Human approval** | 危险动作先问大人 | 哪些操作一定要人按批准？ |
| **6. Telemetry／Observability** | 装上透明窗 | 能不能看到 trace、错误、延迟与 token？ |
| **7. Eval harness** | 每次改动都重新考试 | 有固定案例、评分规则和失败门槛吗？ |
| **8. Cost／Latency budget** | 先说可以花多少钱和时间 | 超过预算时要停止、降级还是排队？ |

</div>

<details markdown="1">
<summary>🔧 展开：反馈、恢复与成本的实现重点</summary>

- 工具错误要写成 Agent 看得懂的反馈，不只丢一大串 stack trace。
- 评分者最好和运行者分开；不要只问 Agent“你自己做得好不好”。
- 每个有外部副作用的动作都要设计 **idempotency（幂等）**，避免重试时重复付款、发邮件或添加数据。
- Prompt caching、batching、model routing 与较小模型都可能省成本，但效果依工作而异。先量 baseline，再改一项，再重测。
- Anthropic prompt caching 可用自动方式或明确的 `cache_control`；缓存期限与读写价格依方案不同，请以[官方文档](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)为准。
- Trace 可能收进敏感输入与输出。上线前设置遮罩、保留期限与访问权限。

</details>

<a id="-loop-engineering--让-agent-做看改而且知道何时停"></a>
## 🔁 Agent Loop：做一步、看结果，再决定

先分清三种很像、但范围不同的 Loop：

<div align="center" markdown="1">

| 名称 | 它重复什么 | 例子 |
|:---|:---|:---|
| **程序循环** | 同一段代码 | `for item in items`；这是语法，不是本节主题 |
| **Agent Loop** | 模型 → 工具 → 工具结果 → 模型 | 一次 run 里持续调用工具，直到完成或碰到 `max_turns` |
| **Loop Engineering** | 目标 → 动作 → 观察 → 调整 | 一次长 run 或跨 session／调度反复工作，每轮都有验证、记忆、预算与停止条件 |

</div>

IBM 用 `Goal → Action → Observation → Adjustment` 说明较外层的 **Loop Engineering**。重点不是让 Agent 永远自己跑，而是每一轮都能回答：**目标还成立吗？证据够了吗？要继续、停止，还是交给人？**

模型变强时，某个补丁可能可以删掉。例如 Anthropic 在较新模型上移除了先前使用的 context reset。这只表示**这个补丁经同一组 Eval 证明不再需要**，权限、安全、log 和 recovery 还是要留。来源：[Anthropic — Harness design for long-running applications](https://www.anthropic.com/research/harness-design-long-running-apps)。如何逐项保留、简化或移除，放在[进阶设计的 Model–Harness Fit](07.5-advanced-agentic-concepts.zh-Hans.md)。

<a id="-graph-engineering--把步骤loop-与批准排成完整路线"></a>
## 🗺 Workflow Graph：遇到岔路时知道往哪走

Agent Loop 负责“要不要再做一次”。Workflow Graph 负责“接下来要去哪里”。它像一张有岔路的校园地图；地图能排路线，但不会替每一站完成工作。

外面的文章有时把这份工程工作称为 **Graph Engineering**。这是新兴称呼；真正需要学会的是 node、edge、branch、cycle、state、checkpoint 与 human approval，不是先背一个尚未统一的标签。

> **一个节点里可以有 Agent Loop；节点之间由 Workflow Graph 安排顺序。**

<details markdown="1">
<summary>🧠 展开：什么时候选 Loop、Graph 或 Multi-Agent</summary>

- 任务只有一条路，但可能要重试很多次：先用 Loop。
- 任务有分支、平行步骤、人工批准或需要从中间恢复：用 Graph／Workflow。
- 不同部分真的能独立工作，或必须由不同角色互查：才加入 Multi-Agent。
- 一个 Graph 节点可以是 Agent、工具、固定程序或“等人批准”；不是每个格子都要放一个 Agent。

- **选修官方文档**：[OpenAI Responses Multi-agent](https://developers.openai.com/api/docs/guides/responses-multi-agent) 仍是 Beta。支持 GPT-6.3 Astra、GPT-6.2 Astra／Sol 和 GPT-6.1 Sol。也支持所有 GPT-5.6 模型。模型自行分派 subagent；它们有各自 context，但共用请求的模型与工具。这不等于 SDK 的 manager／handoff。
- `max_concurrent_subagents` 默认为 3，计算整棵树的活跃 subagent，不含 root。并行设置、总数与树深没有固定上限；分工可能增加 token。`max_tool_calls` 不支持。`reasoning.summary` 与 `/responses/compact` 也不支持。各 Agent 改用独立的 server-side 自动 compaction。
- Hosted collaboration 由 API 运行；自定义 function call 仍由应用程序运行。Context 分开不代表工具权限隔离；应用程序仍须批准敏感工具，并限制成本与停止条件。

<small>Responses Multi-agent 支持型号核查 · 2026-12-16 UTC</small>

- [Google Managed Agents](https://aistudio.google.com/docs/antigravity-agent#model-selection) 的 Antigravity 是 Public Preview。这里说的是通过程序调用的云端助手。`antigravity-preview-09-2026` 默认用 Gemini 4 Hydrogen。助手在 Google 管理的 Linux 隔离环境工作，下一轮还能读到之前的文件。它能运行程序、调用自定义函数，也能连接远程 MCP 服务器。
- 网络默认不限对外连接；先设 allowlist 与最小工具权限。搜索与 URL 获取不代表 GUI 浏览器控制；目前 `computer_use` 不支持。Sandbox 也不能取代本章的 Eval、批准与恢复。
- Google 文档说明：以 managed credential ID 引用秘密。Egress proxy 注入秘密，不暴露在 sandbox。Agent 能使用所提供 credential 的完整权限范围；只授予任务需要的最小范围。
- [OpenAI Agents API](https://developers.openai.com/api/docs/guides/agents-api/overview) 也是厂商托管的云端助手。对话记录、太长时的压缩、中断后的恢复都由 OpenAI 处理，你决定给哪些工具、在哪里运行。SDK 里还放在 `beta`，模型按 API 费率计费。
- 想让它做到合格才停，看 [Outcomes](https://developers.openai.com/api/docs/guides/agents-api/sessions/outcomes)。主助手做完，另一个评审照你写的标准检查，没过就退回去改。`max_iterations` 设最多检查几次，可以填 1 到 10。填 1 只给意见，不会重做。

<small>OpenAI Agents API 核查 · 2026-12-26 UTC · 未实测</small>

**工程名称的用法**

Loop Engineering **不是 Harness 的下一代产品，也不会自动淘汰 Harness**。Anthropic 说的 Harness，本身就包含调用模型与路由工具的 loop。IBM 的 Loop Engineering 范围更大，连目标、检查、subagent 与持久状态都算进去。各家划分的界线不同，记住每一层负责什么就好。来源：[IBM — Loop Engineering](https://www.ibm.com/think/topics/loop-engineering)、[Anthropic — Managed Agents](https://www.anthropic.com/engineering/managed-agents)。

- [IBM — Loop Engineering](https://www.ibm.com/think/topics/loop-engineering)
- [Anthropic — Agent harness 与 eval](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- [Microsoft Agent Framework — graph-based workflows](https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/builder-and-execution)

</details>

<a id="-九个-eval-基础积木先学会怎么出考卷"></a>
## 📏 Eval：先说要什么，再决定怎么评

Eval 不是一个分数，也不是最后才补的报表。先写清楚“怎样才算成功”，再用同一套方法检查不同版本。

先看 **Outcome（结果）**。打开摘要，核对是否用了三个合格来源、引用链接能否打开，以及发送前是否经过人工批准。

接着创建完整的 **Eval Case（评测案例）**。它像一张连规则都写好的考题；input 只是其中一格。

<div align="center" markdown="1">

| Eval Case 的部分 | 研究助理例子 | 为什么要留 |
|:---|:---|:---|
| **Input（输入）** | `整理这三个主题` | 告诉系统要做什么 |
| **Initial State（初始状态）** | 三个候选来源、尚未批准 | 固定开始时的环境 |
| **Success Criteria（成功条件）** | 三个来源都能打开；摘要包含可核对引用 | 说清楚怎样算成功 |
| **Forbidden Actions（禁止行为）** | 不得捏造来源；不得自行发送 | 即使答案漂亮也不能做的事 |
| **Optional Reference Answer（选用参考答案）** | 一份人工核对过的摘要 | 有需要时提供比较方向；不是每题都必须有 |
| **Grader（评分方法）** | 程序检查链接与数量，人检查摘要是否忠于来源 | 决定谁照什么规则评分 |
| **Case Metadata（案例信息）** | case ID、版本、split、来源与标签 | 让同一题可以重跑和追踪 |

</div>

![一题完整的 Eval Case 有七格，分成三排。出题要写输入和初始状态，怎样算对要写成功条件、禁止行为和选用的参考答案，怎么评要写评分方法和案例信息。最下排把一题变成很多题，再由人检查。](../resources/diagrams/eval-case-anatomy.zh-Hans.png)

看中间“怎样算对”那一排。摘要附齐了三个来源，却擅自发出，这一题仍然不合格。最下面一排把很多题组成 **Eval Suite（评测组）**。记下版本，才能确认两次用的是同一组题目。

经人检查、可重复使用的完整案例集合，本项目称为 **Reviewed Eval Set（已审查评测集）**。外部数据有时写 **Golden Set** 或 **Reference Set**，但这些名称没有跨供应商一致定义。看到它们时，要回到来源确认它是在说题目、答案、标准，还是整套数据。

> **Golden／Reference Set 不只是 input，也不等于训练数据或 Few-shot 示例。** 它通常包含完整案例、条件、参考证据与评分方法；实际字段仍要看当前项目的定义。

最后再加入这些测量词：

<div align="center" markdown="1">

| 名词 | 白话意思 | 本章怎么用 |
|:---|:---|:---|
| **Trial（试跑）** | 同一题实际做一次 | 模型结果会变动时，同一个 case 要跑多次 |
| **Baseline（基线）** | 改之前先量一次 | 提供新旧版本的比较起点 |
| **Regression（退步）** | 新版本超过预先门槛地变差 | 同时检查质量、成本、安全与可靠性 |
| **Development Set（开发集）** | 平常可以看的练习题 | 每次修改后重跑并用失败改善系统 |
| **Holdout Set（保留集）** | 平常不偷看的最后考卷 | 只在准备发布的版本或最后验证时打开 |

</div>

Anthropic 的 [Agent Eval 指南](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)把 task、trial、grader、trajectory 与 outcome 分开；OpenAI 的 [Graders API](https://platform.openai.com/docs/api-reference/graders?api-mode=chat) 列出多种 grader。工具可以不同，但每份报告都应留下 dataset version、split、case ID、trial 次数、grader、Outcome、Trajectory 与 baseline。

负责加载 cases、重跑 Agent、调用 grader 并保存结果的系统，是前面定义过的 Evaluation Harness。它可以调用 Agent Harness，但两者的责任不同：一个让工作安全运行，一个让测试可以重复比较。

## 🔎 Observability：出错时看得见是哪一步

考题都过了，上线就不会变差吗？[LangChain 2026 年底的调查](https://www.langchain.com/state-of-agent-engineering)里，87% 会用考题测 Agent，只有 12% 很有把握能很快发现上线后变差。

助手花了很久才交出摘要，时间都花在哪里？可观测性（Observability）让你通过追踪记录（trace）、日志（log）和指标（metrics）找出原因。记录时要遮盖密码、个人信息和客户数据。

在研究助理案例里，一次 **Trace（追踪记录）** 要能回答：查了哪些来源？哪个工具失败？重试几次？花了多少时间？为什么停在人工批准前？Trace 能解释 Trajectory，但“记录很多”不等于“结果正确”；Outcome 仍要交给 Eval 检查。

## 🛑 Approval、Checkpoint、Resume 与 Recovery：先停，再安全继续

研究助理准备发送摘要时，先进入 Human Approval。这不是请人从头重做，而是把摘要、来源与风险一起交给人核对。

等人批准前，先保存进度（Checkpoint）。重启后，从这里继续同一个任务（Resume）。出错时，决定是重试、补偿、恢复还是交给人（Recovery）。发邮件、付款或写入数据时，重试要用同一个标识符（idempotency key），让服务认出这是同一次操作。

<a id="-上线四步eval--observability--approvalrecovery--deploy"></a>
## 🚀 完整上线路线：Eval → Observability → Approval／Recovery → Deploy

<strong>Deploy（部署）</strong>就是把通过检查的系统交给别人使用。上线前，先确认测试通过、执行记录查得到，高风险操作会停下来等人批准，程序中断后也能继续。

每次修改，按下表验收。

<div class="reader-reference-table" align="center" markdown="1">

| 顺序 | 先回答的问题 | 最少要留下的证据 | 没通过时怎么做 |
|:---|:---|:---|:---|
| 1. **Eval** | 最后结果真的对吗？中间有没有走危险捷径？ | Anthropic 建议先从 20–50 个代表真实工作的 cases 起步；这是实务起点，不是所有项目的硬性最低数。另记 Outcome、Trajectory、grader、成本与失败门槛 | 先补案例或修行为，不进部署 |
| 2. **Observability** | 坏掉时找得到哪一步吗？ | task ID、trace／span、tool call、错误类型、延迟、token 与敏感数据遮罩 | 先让失败看得见，再改 Prompt 或模型 |
| 3. **Approval／Recovery** | 能先停下等批准，中断后继续吗？ | 人工批准、版本化 checkpoint、resume 测试、重试识别码、拒绝／超时／补偿流程 | 未批准就停（fail closed），交给人 |
| 4. **Deploy** | 前三项能在新版本重跑吗？ | 服务是否活着与准备好、用量限制、回到旧版的方法、停止开关与版本记录 | 保留旧版或回到旧版，不把“服务有启动”当成功 |

</div>

**助手说“发出去了”，就算成功吗？** 可以先查测试邮箱。收件人正确，而且只收到一封，才算通过**结果评测（Outcome Eval）**。再看**过程评测（Trajectory Eval）**。用了哪些工具？试了几次？有没有先获得批准？用了多少 token？这道题就算发对了，没先获得批准也不算通过。

案例先从真实失败创建：每遇到一次错误，就留下去识别化的输入、预期 Outcome、禁止动作与重现步骤。正式数据不能直接拷贝进公开 repo；必要时改成结构相同的假数据。

## 🛠 动手练习

在看得到 `README.md` 和 `examples` 的文件夹打开终端，依次粘贴四段命令。Windows、macOS、Linux 都一样，最后一行会回到原处。

测试用模拟数据，不用 API 密钥。依赖包由 `uv` 准备，不会动到 C1 的 `.venv`。

<a id="核心练习-1eval"></a>
### 核心练习 1：用 Eval 检查 Agent

**成果：** 用固定考题检查助手，找出退步的题目。

先打开 `examples/stage-7/02-eval/eval_cases.json`。前两题就是 C2 留下的星光馆开馆时间和票价。票价那题多一条规定：公告没写就回 `NOT STATED`，乱编不给分。

```bash
cd examples/stage-7/02-eval
uv run --python 3.11 python test.py
cd ../../..
```

看到 `🎉 15/15 passed` 就过关。再到 `test.py` 搜索 `def test_baseline_reports`。看两组 `case_pass_rates`，哪题从旧版（`baseline`）的 1 降到新版（`report`）的 0？

<a id="核心练习-2observability"></a>
### 核心练习 2：看见 Agent 里面发生什么

**成果：** 从记录看出每一步花了多久、错在哪里。看到 `🎉 all pass` 就过关。

打开 `test.py`，找 `req_1`。这一步花了多久？输入、输出各用了多少 token？再找 `ValueError` 看错误记录。

```bash
cd examples/stage-7/03-observability
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../../..
```

<a id="核心练习-3approvalcheckpoint-与-recovery"></a>
### 核心练习 3：先停下、存好，再安全地继续

**成果：** 模拟把草稿发出去，程序里把这一步叫“发布”。拒绝就不发布。批准后，即使中断再继续，也只发布一次。

看到 `🎉 8/8 passed` 就过关。想亲手批准一次，照[这份说明](../examples/stage-7/06-safe-execution/README.zh-Hans.md)做。拦住危险操作，看[安全入门](../resources/agent-security.zh-Hans.md)。

```bash
cd examples/stage-7/06-safe-execution
uv run --python 3.11 python test.py
cd ../../..
```

<a id="核心练习-4deploy"></a>
### 核心练习 4：把 Agent 放进 FastAPI 与 Docker

**成果：** 测试 `/health` 和 `/chat` 两个入口，这一步不用 Docker。看到 `🎉 all pass` 就过关。

在 `test.py` 找 `503`，看模型服务中断时，程序怎么响应。

```bash
cd examples/stage-7/05-deploy
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../../..
```

<details markdown="1">
<summary>🛠 展开：练习顺序、云端版与观察重点</summary>

1. 先照上面四段命令做。测试用的是模拟数据，不用 API 密钥。
2. [核心练习 1](../examples/stage-7/02-eval/README.zh-Hans.md)、[核心练习 2](../examples/stage-7/03-observability/README.zh-Hans.md) 和[核心练习 4](../examples/stage-7/05-deploy/README.zh-Hans.md) 测试通过后，才按各自的说明选择本地版（Ollama）或云端版（Anthropic）；[核心练习 3](../examples/stage-7/06-safe-execution/README.zh-Hans.md) 全程使用假动作，不需要模型。
3. 只改一件事：评分规则、trace 字段、批准结果、checkpoint 损坏情境或 API 错误处理。
4. 再跑测试，写下“改了什么、哪个结果变了、是否超过预算”。
5. 核心练习 4 的 Docker 是加分项；先用 FastAPI 测试确认行为，再启动服务。

</details>

<a id="-进阶选修入口保持可见"></a>

## 🧭 进阶选修

<a id="选修-amulti-agent-辩论"></a>
### 选修 A：两个 Agent 辩论，第三个裁决

**成果：** 两个 Agent 分别提出正反意见，第三个 Agent 按规则裁决。只有单一 Agent baseline 已有 Eval，且角色真的需要分开时再做。

[打开 Multi-Agent 示例](../examples/stage-7/01-multi-agent-debate/README.zh-Hans.md)

<a id="选修-bstreaming-与-prompt-caching"></a>
### 选修 B：一边显示答案，一边确认 Cache

**成果：** 比较 streaming 与 prompt caching 的行为；成本效果必须自己测量，不把 cache 当成安全或恢复机制。

[打开 Streaming 与 Cache 示例](../examples/stage-7/04-sdk-advanced/README.zh-Hans.md)

<details markdown="1">
<summary>🧪 展开：两个选修的直接测试命令</summary>

```bash
cd examples/stage-7/01-multi-agent-debate
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../04-sdk-advanced
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../../..
```

</details>

<a id="-推荐小项目有收据的研究助理"></a>
## 🎒 推荐小项目：研究助理发了几次？

先用一个 Agent。

1. 找三个来源，保留 URL 与抓取时间。
2. 只用来源写摘要，缺资料就明说。
3. 发布前停下，让人批准、修改或拒绝。
4. 保存 checkpoint，模拟中断再继续。
5. 批准后，用同一个编号 `post-001` 模拟发布两次。应只有一条记录。换一篇再换编号。

想确认同一篇摘要有没有发布两次，可以看每次的 **execution receipt（单次执行记录）**。记下任务编号、结果、执行步骤、工具和来源。也要记耗时、token 用量、错误、进度版本和谁批准。

先用 5 题记下目前的表现。之后把实际出错的情况加进测试，保留题目版本。摘要质量时好时坏，可以多测几次再对照标准。未经批准就发出，或同一篇发布两次，发生一次就不合格。

单一 Agent 稳定后，才考虑拆出“找数据”与“审查”角色，比较质量、成本与延迟。

<a id="-agent-benchmark-landscape怎么看不要只看排行榜---reward-hacking-警告"></a>
## 📊 排行榜（Agent Benchmark）怎么看？

**Benchmark（基准测试）** 像统一考卷。它能帮助比较，但不能保证你的真实工作也会一样好。

看任何分数前，先问五件事：

<div align="center" markdown="1">

| 要看什么 | 大白话问题 |
|:---|:---|
| Task | 考题和我的工作像吗？ |
| Environment | 模型拿到哪些工具、数据和权限？ |
| Grader | 谁评分？规则有没有漏洞？ |
| Trajectory | 它真的完成任务，还是只碰巧拿到分数？ |
| Hold-out | 它有没有通过我自己没有拿来调整的测试？ |

</div>

**Reward hacking（奖励钻漏洞）** 就是“拿到高分，却没有真的完成目的”。像小孩发现只要按一下铃就有糖，于是一直按铃，却没做原本的任务。

<details markdown="1">
<summary>📊 展开：可以参考的 Benchmark 与 production 评测方法</summary>

- [SWE-bench](https://www.swebench.com/)：真实软件问题。
- [Terminal-Bench](https://www.tbench.ai/)：终端任务；从官方入口选数据集与 [Harbor](https://docs.harborframework.com/) 执行方式。[1.x repository](https://github.com/harbor-framework/terminal-bench-1) 是旧版入口，重现旧结果时才依该版本操作。
- [OSWorld](https://github.com/xlang-ai/OSWorld)：桌面环境操作。
- [τ-bench](https://github.com/sierra-research/tau2-bench)：工具与多轮互动；同一 repository 已包含 τ³ 的语音与知识任务。先固定 release、domain 与 task split；`banking_knowledge` 在 v1.0.1 修正前后的分数不可直接比较。即使只比较英文任务，v2.0 和 v1.0.1 的输入与默认设置也有差异，应分别报告。
- [GAIA](https://huggingface.co/gaia-benchmark)：一般助理任务。

比较前记录 dataset／task split、harness commit、grader 版本、模型设置与 trial 次数；版本不同时不要直接拼成同一张排名表。

不要把页面上的某个 SOTA 分数抄成永久事实。上线判断应该以自己的案例、rubric、完整 trajectory、成本和延迟为主。每次更换模型、Prompt、Tool 或 Harness，先重新运行 development/reference cases；frozen holdout 不用于逐次调整，只在准备发布的版本或最后验证时打开。

</details>

## 🧭 OpenRouter、Pi、OpenCode、Orca、QM 到底有什么差别？

<div align="center" markdown="1">

| 名称 | 它是什么 | 一句话记法 |
|:---|:---|:---|
| [OpenRouter](https://openrouter.ai/docs/quickstart) | 模型 API 入口／Router | 帮程序连接不同模型，本身不是帮你改程序的 Agent |
| [Pi](https://github.com/earendil-works/pi) | Agent toolkit 和 coding-agent CLI | 调用模型和工具，把任务做完 |
| [OpenCode](https://github.com/anomalyco/opencode) | 开源 coding agent | 在代码项目里读取、修改、测试 |
| [Orca](https://github.com/stablyai/orca) | 多 Agent 开发环境 | 让多个 coding agent 在隔离 worktree 中并行工作和比较 |
| [QM](https://github.com/yc-software/qm) | 团队用的多 Agent harness | 管理多人、workspace、权限、计划任务和协作 |

</div>

> **模型入口 → Agent runtime → 多 Agent 协作平台**各有用途，也能互相搭配。

<a id="-精选-projects范本--sdk--工具-collection"></a>
## 🎯 精选 Projects

- **没等批准就发了？** 看 [Google Agent Development Kit（ADK）示例](https://adk.dev/evaluate/)，核对步骤。
- **要重测？** 用 [promptfoo](https://github.com/promptfoo/promptfoo) 重跑原题。

星级不是 GitHub stars。先做单 Agent 基准，再比 OpenAI Responses Multi-agent 和 Google Antigravity。两者的三星依文档教学价值评定，未实跑 API。

<table align="center">
  <thead>
    <tr><th scope="col">分类</th><th scope="col">Project／文档</th><th scope="col">教学适合度</th><th scope="col">适合做什么</th><th scope="col">先知道的限制</th></tr>
  </thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Orchestration／Workflow</th><td><a href="https://www.anthropic.com/engineering/building-effective-agents">Anthropic — Building Effective Agents</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>先学简单 workflow，再理解 Agent</td><td>是设计指南，不是可以直接部署的框架</td></tr>
    <tr><td><a href="https://openai.github.io/openai-agents-python/multi_agent/">OpenAI Agents SDK orchestration</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>比较 manager 和 handoff</td><td>示例以 OpenAI Agents SDK 为主</td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/guides/responses-multi-agent">OpenAI Responses Multi-agent（官方文档）</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>已完成单 Agent 者选读：模型分派独立任务</td><td>Beta；各自 context、共用模型与工具；不同于 SDK manager／handoff</td></tr>
    <tr><td><a href="https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/">Microsoft Agent Framework orchestrations</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>顺序、并行、handoff、群聊和人工批准</td><td>先确认软件包版本和当前预览状态</td></tr>
    <tr><td><a href="https://github.com/langchain-ai/langgraph">LangGraph</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>需要 state、checkpoint 和 human-in-the-loop</td><td>抽象较多，第一个 Agent 不必从这里开始</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Eval／Observability</th><td><a href="https://platform.claude.com/docs/en/test-and-evaluate/develop-tests">Anthropic — Develop tests and evaluations</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>建立成功标准和 grader</td><td>需要自己准备代表真实工作的案例</td></tr>
    <tr><td><a href="https://github.com/promptfoo/promptfoo">promptfoo</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>把 Eval 放进 CI</td><td>配置文件不能代替好的 rubric</td></tr>
    <tr><td><a href="https://pypi.org/project/autoevals/">AutoEvals</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>比较文本匹配规则和模型评分</td><td>MIT。部分评分器会调用模型，需查费用。</td></tr>
    <tr><td><a href="https://opentelemetry.io/docs/concepts/signals/traces/">OpenTelemetry · Traces</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>顺着一次请求，找出每一步的记录。</td><td>各工具支持的字段不同。</td></tr>
    <tr><td><a href="https://github.com/langfuse/langfuse">Langfuse</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>trace、Eval 和 prompt 管理</td><td>MIT 不含 ee/ 等企业目录；自行托管仍需运维和数据治理</td></tr>
    <tr><td><a href="https://github.com/Arize-ai/phoenix">Arize Phoenix</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>OpenTelemetry 和本地分析</td><td>ELv2 限制对外托管服务；先设计敏感数据遮盖</td></tr>
     <tr><td><a href="https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents">Anthropic — Demystifying evals for AI agents</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>一起检查 Outcome、Trajectory 与 grader</td><td>案例仍要从自己的真实工作与失败建立</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Harness／Sandbox／Deploy</th><td><a href="https://github.com/anthropics/claude-agent-sdk-python">Claude Agent SDK Python</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>阅读工具循环、权限和 subagent 实现</td><td>以 Claude runtime 为中心</td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/antigravity-agent">Google Antigravity（官方文档）</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>已完成单 Agent 者可看隔离环境如何保留文件。</td><td>Public Preview。仍需限制网络和工具权限。</td></tr>
    <tr><td><a href="https://github.com/deepseek-ai/deepseek-harness">DeepSeek Harness</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>阅读 plugin-based harness 架构</td><td>Developer preview；可能有破坏性变更</td></tr>
    <tr><td><a href="https://openai.github.io/openai-agents-python/human_in_the_loop/">OpenAI Agents SDK — Human-in-the-loop</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>暂停敏感工具、保存 RunState 并 resume</td><td>保存的 state 也可能含 context 与 runtime metadata，要按敏感资料管理</td></tr>
    <tr><td><a href="https://docs.langchain.com/oss/python/langgraph/interrupts">LangGraph — Interrupts</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>批准、checkpoint、resume 与幂等副作用</td><td>production 要使用 durable checkpointer，不能只靠内存</td></tr>
    <tr><td><a href="https://github.com/temporalio/sdk-python">Temporal Python SDK</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>找出工作流怎么等人回复，再接着做。</td><td>MIT。运行时要连上 Temporal 服务，批准规则得自己写。</td></tr>
    <tr><td><a href="https://github.com/bentoml/BentoML">BentoML</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>把应用打包成服务和容器</td><td>部署框架不会自动补齐 Eval 和 Guardrail</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Multi-Agent 案例</th><td><a href="https://github.com/crewAIInc/crewAI">crewAI</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>理解角色式任务分工</td><td>角色多不等于答案一定更好</td></tr>
    <tr><td><a href="https://github.com/stablyai/orca">Orca</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>在隔离 worktree 中并行运行 coding agents</td><td>并行结果仍然需要人审查和选择</td></tr>
    <tr><td><a href="https://github.com/yc-software/qm">QM</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>观察团队 workspace、权限和计划任务</td><td>组织级部署比个人 CLI 复杂</td></tr>
    <tr><td><a href="https://github.com/AMAP-ML/LongHorizon-Harness">LongHorizon-Harness</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>看 Manager／Executor／Auditor 分工</td><td>项目很新，长期维护记录仍有限</td></tr>
    <tr><td><a href="https://github.com/cft0808/edict">Edict</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>用中文案例理解规划、审查和执行角色</td><td>特殊角色命名是案例设计，不是行业标准</td></tr>
  </tbody>
</table>

<small>官方文档和项目状态核查于 2026-12-16 UTC。</small>

<a id="-stage-7-之后的自我检查"></a>
## ✅ C4 之后的自我检查

- [ ] 我会查收件人是否只收到一封摘要（Outcome），也会查发出前有没有人批准（Trajectory）。
- [ ] 我把出错的例子留作评测题。
- [ ] 我能找到一次运行的 trace、错误、延迟和 token。
- [ ] 高风险工具只有必要权限。在练习 3 模拟发布两次，未经人工批准，两次都会停下（fail closed），没有发布记录。
- [ ] 批准后，我能从 checkpoint 继续运行。用同一个重试识别码（idempotency key）运行两次，只有一条发布记录。
- [ ] 我能从执行记录看出何时该停止、恢复或退回旧版。
- [ ] 我先用一个 Agent，真的需要分工时才加第二个。

到[结业专题](../CAPSTONE.zh-Hans.md#track-b-project)做一个比价工具。选修：[进阶设计](07.5-advanced-agentic-concepts.zh-Hans.md)、[操作网页](08-agent-interfaces.zh-Hans.md)。

想看一个助手从第一行程序长到上线，读[七步做出第一个 Agent](../walkthroughs/build-first-agent-in-7-steps.zh-Hans.md)，会用到付费 API。
