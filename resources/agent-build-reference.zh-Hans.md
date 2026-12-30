# 自己做 Agent 的查阅页：框架、分工、上线检查

> [繁體中文](./agent-build-reference.md) | **简体中文** | [English](./agent-build-reference.en.md)

> [← 回到 C3 排流程](../stages/04-agent-frameworks.zh-Hans.md) · [← 回到 C4 交给朋友用](../stages/07-multi-agent-production.zh-Hans.md) · **路线 C 的查阅页**

<!-- freshness: canonical=resources/agent-build-reference.md; verified_on=2026-12-16; scope=frameworks,releases,maintenance,licenses,security,evals,observability,hosted-agents; max_age_days=90 -->

C3、C4 只用到最少的几样东西。这一页把其他选择收在一起，**第一次走路线 C 可以先不看**，遇到下面的情况再来查。

<table align="center">
<thead><tr><th scope="col">你遇到什么</th><th scope="col">看哪一段</th></tr></thead>
<tbody>
<tr><th scope="row">不知道选哪个框架</th><td><a href="#agent-frameworks">选框架</a></td></tr>
<tr><th scope="row">想分给好几个助手做</th><td><a href="#agent-patterns">一个做，还是分工做？</a></td></tr>
<tr><th scope="row">不想自己管机器</th><td><a href="#hosted-agents">交给厂商代管</a></td></tr>
<tr><th scope="row">要给更多人用了</th><td><a href="#production-checklist">上线前的检查表</a></td></tr>
<tr><th scope="row">想把考题出得更仔细</th><td><a href="#eval-parts">考题怎么出、怎么比？</a></td></tr>
<tr><th scope="row">看到排行榜分数</th><td><a href="#benchmarks">排行榜怎么看？</a></td></tr>
<tr><th scope="row">名词或工具分不清楚</th><td><a href="#tool-names">名字很像，差在哪？</a></td></tr>
</tbody>
</table>

<a id="agent-frameworks"></a>
## 选框架

先照你的情况挑一个。只想做完 C3，用 LangGraph 就好。

<div align="center" class="reader-table-picker" markdown="1">

| 你现在的情况 | 先看什么 | 为什么 |
|:---|:---|:---|
| 一个简单工具循环已经够用 | Raw SDK／C1 写法 | 最透明、最容易调试 |
| 要画出分支、存进度、等人确认 | **LangGraph** | 每一步都由你安排，控制清楚 |
| 要快速做角色式雏形 | **CrewAI** | Agent、Task、Crew 容易上手；Flows 也能存进度、等人回复 |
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

### 19 个框架比一比

星等是学习时的阅读建议，和 GitHub 的星数无关。要正式用之前，请再到官方文档看一次版本和许可证。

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
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">特化</th><td><a href="https://github.com/run-llama/llama_index">LlamaIndex Agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>文档密集、retrieval 与知识工作流程。</td><td>维护中；MIT。强项是查资料，不是排流程，所以比 C2 少两星。</td></tr>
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

<a id="agent-patterns"></a>
## 一个做，还是分工做？

先看工作能不能拆开，再看谁决定下一步。

<div align="center" markdown="1">

| | **Workflow**：程序先写好路线 | **Agent**：模型动态选下一步 |
|:---|:---|:---|
| **一个 Agent** | 线性流程或固定分支 | C1 写过的工具循环 |
| **多个 Agent** | 固定角色与顺序 | 动态 handoff、supervisor 或辩论 |

</div>

<details markdown="1">
<summary>展开 Anthropic／Cognition 证据与成本限制</summary>

- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) 建议先从最简单、做得到的方案开始。框架可能遮住你发出的提示词和收到的回答，所以底下怎么跑还是要懂。
- [Anthropic — Multi-agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system) 说明多个 Agent 适合同时查很多方向的研究。文中的 `90.2%` 是某一组研究测试的相对提升，不是“九成情况都适用”。这套系统用掉的 tokens 约是一般聊天的 `15×`，也不能套到所有任务。
- [Cognition — Don't Build Multi-Agents](https://cognition.ai/blog/dont-build-multi-agents) 提醒：细节散在不同 Agent 后，整体判断可能变差。文章没有说“九成情况不该用”。
- 分给 `N` 个 Agent 同时做，时间不会变成 `1/N`。还要等最慢的那个、用量限制、重试和最后整合。

</details>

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
- 如果只想请另一个助手查开放时间，可以用 Claude Code 的子智能体（Subagent）。用设置文件指定它能用的工具，让它在自己的对话里查资料，省下自己写 Python 分派工作的步骤。见 [B3 的 5.5](coding-agent-reference.zh-Hans.md#track-b-start)。

</details>

<a id="hosted-agents"></a>
## 交给厂商代管

下面这些服务，由厂商帮你跑助手、保存对话。你还是要自己决定给它哪些工具、哪些事要先问人，也要自己测过。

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

<a id="production-checklist"></a>
## 上线前的检查表

由上往下做。前一项没过，就先不要往下。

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

<a id="agent-harness"></a>
### 助手外面那一层，要准备好八件事

模型只会想，不会自己读文件、发邮件、存进度。外面那一层把工具和规则接上去，叫 **Agent Harness**。这八项是本项目的检查表，不是业界唯一的分法。

<div align="center" markdown="1">

| 组件 | 通俗解释 | 上线前要问 |
|:---|:---|:---|
| **1. Orchestration／Run loop** | 决定下一步做什么 | 谁开始、谁停止、交接失败怎么办？ |
| **2. Tool／Permission boundary** | 只给它需要的钥匙 | 哪些工具能读、能写、能删？派 Subagent 前见 [B3 5.5 的三个检查](coding-agent-reference.zh-Hans.md#subagent-preflight-checks)。 |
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

<details markdown="1">
<summary>想看更多文档</summary>

1. [Anthropic — Develop tests and evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)：先写可测量的成功标准，再选评分方式。
2. [OpenAI Agents SDK — Testing utilities](https://openai.github.io/openai-agents-python/testing/)：用可重复的假模型测试，不必每次花 API 费用。
3. [OpenAI Agents SDK — Running agents](https://openai.github.io/openai-agents-python/running_agents/)：看一次 Agent Loop 如何反复运行，并用 `max_turns` 停下来。
4. [OpenAI Agents SDK — Multi-agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/)：比较 manager 与 **Handoff**；这是选修，不是第一个 production 步骤。
5. [LangGraph — Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)：分清固定 Workflow 与会自己决定下一步的 Agent。
6. [Microsoft Agent Framework — Workflow concepts](https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/)：看 executor、edge、event 与 state 怎么组成 Workflow Graph。
7. [OpenAI — Harness engineering](https://openai.com/index/harness-engineering/)：看环境、反馈回路与机器规则如何帮 Agent 稳定工作。
8. [OpenTelemetry — Traces](https://opentelemetry.io/docs/concepts/signals/traces/) 看一封邮件从查资料到发送，哪些步骤要留下记录。不同工具记录的字段可能不同。

</details>

<a id="eval-parts"></a>
## 考题怎么出、怎么比？

C4 的一题只写了问题、要有的字和该翻到哪一段。要给更多人用，可以把一题写得更完整。

<div align="center" markdown="1">

| 一题里的东西 | 出游小助手的例子 | 为什么要留 |
|:---|:---|:---|
| **Input（输入）** | “星光馆门票多少钱？” | 告诉助手要做什么 |
| **Initial State（初始状态）** | 三份公告，没有记过偏好 | 固定开始时的环境 |
| **Success Criteria（成功条件）** | 说出公告没写 | 说清楚怎样算对 |
| **Forbidden Actions（禁止行为）** | 不编价格，不自己发出消息 | 答案再漂亮也不能做的事 |
| **Reference Answer（参考答案，可选）** | 一句人看过的好答案 | 需要时拿来比 |
| **Grader（评分方法）** | 程序找关键词，人再抽几题看 | 决定谁照什么规则批改 |
| **Case Metadata（案例信息）** | 题号、版本、从哪个错误来的 | 下次找得到同一题 |

</div>

很多题放在一起，叫 **Eval Suite（评测组）**。负责出题、重跑、批改、存成绩的那套程序，叫 **Evaluation Harness（评测执行架构）**。

> **Golden／Reference Set 不只是 input，也不等于训练数据或 Few-shot 示例。** 它通常包含完整案例、条件、参考证据与评分方法；实际字段仍要看当前项目的定义。

比较新旧版本时，还会看到这些词。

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

<a id="benchmarks"></a>
## 排行榜怎么看？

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

<a id="tool-names"></a>
## 名字很像，差在哪？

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

<details markdown="1">
<summary>Loop、Graph、Harness 这些“工程”怎么分？</summary>

<div align="center" markdown="1">

| 名称 | 它重复什么 | 例子 |
|:---|:---|:---|
| **程序循环** | 同一段代码 | `for item in items`；这是语法，不是本节主题 |
| **Agent Loop** | 模型 → 工具 → 工具结果 → 模型 | 一次 run 里持续调用工具，直到完成或碰到 `max_turns` |
| **Loop Engineering** | 目标 → 动作 → 观察 → 调整 | 一次长 run 或跨 session／调度反复工作，每轮都有验证、记忆、预算与停止条件 |

</div>

Loop Engineering **不是 Harness 的下一代产品，也不会自动淘汰 Harness**。Anthropic 说的 Harness，本身就包含调用模型与路由工具的 loop。IBM 的 Loop Engineering 范围更大，连目标、检查、subagent 与持久状态都算进去。各家划分的界线不同，记住每一层负责什么就好。来源：[IBM — Loop Engineering](https://www.ibm.com/think/topics/loop-engineering)、[Anthropic — Managed Agents](https://www.anthropic.com/engineering/managed-agents)。

- [IBM — Loop Engineering](https://www.ibm.com/think/topics/loop-engineering)
- [Anthropic — Agent harness 与 eval](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- [Microsoft Agent Framework — graph-based workflows](https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/builder-and-execution)

</details>

<a id="projects"></a>
## 精选 Projects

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
