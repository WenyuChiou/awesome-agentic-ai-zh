# 术语表（Glossary）

> [繁體中文](./glossary.md) | **简体中文** | [English](./glossary.en.md)

读到不熟的名词，先在这里查一句简单的解释，再回到刚才的练习。

## ⚡ 先从 12 个词开始

- [**Prompt（提示词）**](#prompt提示词) — 你给模型的任务说明。可以写下要做什么，附上数据、例子和限制。
- [**Token（词元）**](#token词元) — 模型切分文字时使用的小单位；计费和可读长度常用它计算。
- [**Context Window（上下文窗口）**](#context-window上下文窗口) — 模型这一次最多能一起参考的信息空间。
- [**Agent**](#agent智能体) — 能根据你的目标决定下一步，并在规则和权限范围内采取行动的 AI 系统。
- [**Tool Use（工具使用）**](#tool-use--function-calling) — 模型提出工具请求，程序检查后才真正执行。
- [**Agent Loop**](#agent-loop) — Agent 重复“决定、行动、观察”，直到完成或停止的执行循环。
- [**RAG**（Retrieval-Augmented Generation）](#ragretrieval-augmented-generation) — 先找数据，再把证据交给模型回答。
- [**Memory（记忆）**](#memory记忆-两种正交分类轴) — 把以后还要用的信息保存起来，再在需要时读回。
- [**MCP**（Model Context Protocol）](#mcpmodel-context-protocol) — 让 AI 应用用共同方式连接工具和数据的开放协议。
- [**Eval（评测）**](#eval评测) — 用固定题目和成功条件检查改动是否真的变好。
- [**Harness（执行架构）**](#harness执行架构) — 包住模型并管理工具、权限、状态、记录和停止规则的系统。
- [**Workflow Graph（工作流程图）**](#workflow-graph工作流程图) — 用节点和连接把工作步骤、分支和状态画清楚。

## 🧭 先分清五种工具身份

同一个界面可能同时出现模型、Router 和 Agent。先问“它负责哪一件事”，就不会把产品名称混在一起。

<table align="center">
<thead>
<tr><th scope="col">身份</th><th scope="col">白话工作</th><th scope="col">示例和边界</th></tr>
</thead>
<tbody>
<tr><td><strong>Model Provider／API（Application Programming Interface）</strong></td><td>模型公司的服务入口。</td><td><a href="https://platform.claude.com/docs/en/api/overview">Anthropic API</a>；它返回模型结果，不是会修改文件的 Agent。</td></tr>
<tr><td><strong>LLM（Large Language Model） Router</strong></td><td>LLM 是读写语言的模型；Router 用一个入口转接供应商。</td><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a>；它不是模型，也不是 coding agent。</td></tr>
<tr><td><strong>Model Runtime</strong></td><td>把模型在本机或服务上运行起来。</td><td><a href="https://docs.ollama.com/api/introduction">Ollama</a>；它提供模型 API，本身不会自动修改项目。</td></tr>
<tr><td><strong>Coding Agent／Harness</strong></td><td>读取文件、修改文件、运行命令并报告结果。</td><td><a href="https://opencode.ai/docs">OpenCode</a>、<a href="https://github.com/earendil-works/pi">Pi</a>；里面的模型可以更换。</td></tr>
<tr><td><strong>Agent Framework</strong></td><td>让开发者组合 Agent、工具、状态和流程。</td><td><a href="https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/">Microsoft Agent Framework</a>；它是工具箱，不等于一个模型。</td></tr>
</tbody>
</table>

<details markdown="1">
<summary>维护者：项目固定术语对照（37 个）</summary>

这张表用来保持跨 Stage 命名一致。普通读者不用先背。

<table align="center">
<thead>
<tr><th scope="col">类型</th><th scope="col">英文术语</th><th scope="col">中文理解名</th><th scope="col">主要 Stage</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">输入和信息</th><td>Prompt Engineering</td><td>提示词设计</td><td>Stage 2</td></tr>
<tr><td>Context Engineering</td><td>上下文管理</td><td>C2／C4</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="17" align="center" valign="middle">Agent 执行</th><td>Agent Production Engineering</td><td>Agent 上线工程</td><td>C4</td></tr>
<tr><td>Harness Engineering</td><td>设计执行架构</td><td>B、C 共用／C4</td></tr>
<tr><td>Loop Engineering</td><td>Agent 循环设计</td><td>B、C 共用／C4</td></tr>
<tr><td>Graph Engineering</td><td>Workflow Graph 工程</td><td>C3／C4</td></tr>
<tr><td>Tool Use</td><td>工具使用</td><td>C1</td></tr>
<tr><td>Function Calling</td><td>函数／工具调用</td><td>C1</td></tr>
<tr><td>Tool Schema</td><td>工具规范</td><td>C1</td></tr>
<tr><td>Tool Call</td><td>工具请求</td><td>C1</td></tr>
<tr><td>Tool Result</td><td>工具结果</td><td>C1</td></tr>
<tr><td>Structured Output</td><td>结构化输出</td><td>C1</td></tr>
<tr><td>Agent Loop</td><td>智能体循环</td><td>C1</td></tr>
<tr><td>Framework</td><td>框架／工具箱</td><td>C3</td></tr>
<tr><td>Orchestration</td><td>协调与编排</td><td>C3／C4</td></tr>
<tr><td>Handoff</td><td>任务交接</td><td>C4</td></tr>
<tr><td>Supervisor／Worker</td><td>协调者／执行者</td><td>C4</td></tr>
<tr><td>Runtime</td><td>执行层</td><td>C4</td></tr>
<tr><td>Scaffolding</td><td>支撑架构</td><td>C4</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="9" align="center" valign="middle">质量与上线</th><td>Observability</td><td>可观测性</td><td>C4</td></tr>
<tr><td>Telemetry</td><td>运行记录</td><td>C4</td></tr>
<tr><td>Eval</td><td>评测</td><td>C4</td></tr>
<tr><td>Evaluation Harness</td><td>评测执行架构</td><td>C4</td></tr>
<tr><td>Production</td><td>可稳定使用／上线化</td><td>C4</td></tr>
<tr><td>Production-grade</td><td>可长期稳定使用的</td><td>C4</td></tr>
<tr><td>Deployment</td><td>部署</td><td>C4</td></tr>
<tr><td>Cost Tracking</td><td>成本追踪</td><td>C4</td></tr>
<tr><td>Latency</td><td>延迟／等待时间</td><td>C4</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">检索与模型</th><td>Vector DB</td><td>向量数据库</td><td>C2</td></tr>
<tr><td>Retrieval</td><td>检索</td><td>C2</td></tr>
<tr><td>Reranking</td><td>重新排序</td><td>C2</td></tr>
<tr><td>Long Context</td><td>长上下文</td><td>C2</td></tr>
<tr><td>Fine-tuning</td><td>模型微调</td><td>C2</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">操作界面</th><td>Agent Interfaces</td><td>Agent 操作界面</td><td>选修章</td></tr>
<tr><td>Code Sandbox</td><td>隔离程序执行环境</td><td>选修章</td></tr>
<tr><td>Cold Start</td><td>启动延迟</td><td>选修章</td></tr>
<tr><td>Reward Hacking</td><td>钻评分漏洞</td><td>C4／选修</td></tr>
</tbody>
</table>

</details>

## 📚 按主题查词

下面不是新的阅读顺序。直接跳到你刚看到的词即可。

## 1. 基本概念

### LLM（Large Language Model，大语言模型）

**LLM** 是会按照输入和已经学到的模式生成内容的模型。它可以提出工具请求，但真正读取文件、联网或发送信息的，是外面的程序。

📍 详情：[Stage 1](../stages/01-llm-basics.zh-Hans.md)

### Model Provider / Provider API（模型供应商／模型 API）

**Model Provider／Provider API** 是模型公司的服务入口。你的程序发送消息，供应商返回结果并按照方案计费；它不是 coding agent。

### LLM Router / API Router（模型路由器）

**LLM Router／API Router** 像总机：同一个 API 可以按照设置转到不同模型或后端。Router 帮你选路，不会自己变成模型或 Agent。

### Model Runtime（模型执行环境）

**Model Runtime** 是把模型加载起来并提供推理 API 的执行环境。Ollama、llama.cpp 和 [MLX LM](https://github.com/ml-explore/mlx-lm) 属于这一类；要让它读取文件或运行命令，还要接上 Agent 或应用程序。MLX 本身是 array framework；这里指的是用 MLX 运行 LLM 的 MLX LM。

<a id="token" name="user-content-token"></a>

### Token（词元）

**Token** 是模型切分文字或其他输入时使用的小单位。每个模型的切法不同。要估算数量，用那个模型的计数工具。

📍 详情：[Stage 1](../stages/01-llm-basics.zh-Hans.md)

<a id="context-window上下文视窗" name="user-content-context-window上下文视窗"></a>

### Context Window（上下文窗口）

**Context Window** 是模型这一次能一起参考的 token 空间。空间大不代表每段数据都会受到同样注意；先放任务真正需要的内容，再到 [Stage 1](../stages/01-llm-basics.zh-Hans.md) 查看当前型号的正式上限。

### Temperature（温度）

**Temperature** 调整模型选词时有多大胆。调低时多半选概率高的词元，调高时其他说法也容易出现。调低也不保证答对。

### Top-K

**Top-K** 只留下概率最高的 K 个词元。K 是 3，就从前三个里选。

### Top-P

**Top-P** 从概率最高的词元开始往下加，加到指定的比例就停，再从留下的词元里选。

📍 这三个设置都在 [Stage 1](../stages/01-llm-basics.zh-Hans.md)

### Prompt（提示词）

**Prompt** 是你给模型的任务说明。除了指令，还可以附上输入数据、背景、示例、成功条件和输出格式。设计这份说明，再用评测（Eval）检查效果，就是**提示词设计（Prompt Engineering）**。

📍 详情：[Stage 2](../stages/02-prompt-engineering.zh-Hans.md)

### Zero-shot / One-shot / Few-shot

这三个词只是在数 Prompt 里有几个示范：

- **Zero-shot**：不给示范，直接交代任务。
- **One-shot**：先给一个输入和答案的示例。
- **Few-shot**：先给少量示例，展示格式或边界。

示例多不一定更好；用同一组 Eval 比较才知道。

### Chain-of-Thought（CoT，思维链）

**Chain-of-Thought（CoT）** 是请模型先想中间步骤再回答的做法。原始研究见 [Few-shot CoT](https://arxiv.org/abs/2201.11903) 和 [Zero-shot CoT](https://arxiv.org/abs/2205.11916)。平常请它附上简短、能核对的理由就好。

## 模型训练与调整

### Pre-training（预训练）

**Pre-training** 是用大量数据让模型先学会一般模式。它会改变模型权重，产生之后还能继续调整的 Base Model。

### Post-training（后训练）

**Post-training** 是 Base Model 完成后的训练阶段。它用示范、偏好或反馈，让模型更会遵循指令、安全地完成任务。

### Inference（推理）

**Inference** 是模型训练完成后，收到这一次输入并产生这一次结果。它是在使用模型，不是在重新训练模型。

### Fine-tuning（模型微调）

**Fine-tuning** 用较小、较专门的数据继续调整模型权重。它适合反复出现的行为或格式；每天变化的事实通常改用 RAG 或工具读取。

### SFT（Supervised Fine-Tuning）

**SFT** 把好的输入和答案交给模型模仿。它是常见的 Post-training 方法，会调整模型权重。

### DPO（Direct Preference Optimization）

**DPO** 让模型从“较好答案”和“较差答案”的配对中学习偏好。它需要可信的偏好数据，也会调整权重。

### RLHF / RL

**RLHF**（Reinforcement Learning from Human Feedback）/RL（Reinforcement Learning）用人类或规则的反馈来训练模型。反馈设计错误时，模型也可能学会钻评分漏洞，所以仍要做独立 Eval。

### GRPO

**GRPO**（Group Relative Policy Optimization）让同一问题的多个答案互相比较，再根据相对表现更新模型。它是 Post-training 方法之一。

### PEFT / LoRA

**PEFT**（Parameter-Efficient Fine-Tuning）是只训练较少参数的一组方法；**LoRA**（Low-Rank Adaptation）会冻结原来的权重，再训练新增的低秩矩阵。它们能减少需要更新的参数，但仍需要数据与 Eval。

### Distillation（蒸馏）

**Distillation** 让较小的 Student Model 学习较大的 Teacher Model。目标常是缩小模型或降低推理成本，但效果要用自己的任务测试。

📍 选修导览：[模型训练与调整指南](model-training-guide.zh-Hans.md)

<a id="2-agent--工具使用"></a>
## 2. Agent 与工具使用

<a id="agent代理人"></a>
### Agent（智能体）

**Agent** 是能为了人的目标，自己判断下一步并采取行动的 AI 系统。人给它目标后，它会读取当前状态、决定下一步，需要时使用工具，再根据结果继续、修正、停止，或把控制权交还给人。它可以自动替人完成工作，但只能在明确规则和权限内行动。

只回答一次的聊天机器人，或每一步都由程序预先写死的固定脚本，不一定是 Agent。关键在于 AI 是否会在执行过程中，根据状态决定如何达成目标。这个边界参考 <a href="https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/">OpenAI 的 Agent 指南</a> 和 <a href="https://www.anthropic.com/engineering/building-effective-agents">Anthropic 的 Agents 说明</a>。

### Personal Agent（个人助手）

**Personal Agent** 是现成的生活和工作助手，例如 Meta Muse、Grok Bot。你在手机或网页交代事情，它用你同意连接的账号查资料、写草稿。发送或付款前，应该先问你。

📍 详细：<a href="../branches/for-everyday-users.zh-Hans.md">路线 A</a>

### Coding Agent（程序开发助手）

**Coding Agent** 是会动文件的助手，例如 Claude Code、Codex。它在你指定的文件夹读文件、改文件、运行命令。你看过差异（Diff），再决定要不要留下。

📍 详细：<a href="../tracks/cli/A1-cli-intro.zh-Hans.md">路线 B</a>

### Agentic Workflow（智能体工作流程）

**Agentic Workflow** 是你自己设计的流程，其中几步会请 AI 判断。哪几步固定、哪一步交给模型、哪里停下来问人，都由你安排。

📍 详细：<a href="../stages/03-tool-use-and-hello-agent.zh-Hans.md">路线 C</a>

### Tool Use / Function Calling

**Tool Use／Function Calling** 是模型提出结构化工具请求的机制。模型只是在说“想调用什么”；你的程序仍要检查工具名称、参数和权限后才执行。

📍 详细：[C1](../stages/03-tool-use-and-hello-agent.zh-Hans.md)

### Tool Schema（工具纲要）

查天气时，城市必填，温度单位可以选填。**Tool Schema**（工具规范）列出工具名称、用途、输入字段、数据类型和哪些字段必填。它能限制格式，无法保证模型填的内容安全或正确。

### Tool Call（工具请求）

**Tool Call** 是模型发送的工具名称和参数。它是不可信输入；程序要先验证，再决定执行、拒绝或请人批准。

### Tool Result（工具结果）

**Tool Result** 是程序执行工具后交回模型的结果。成功、失败和原来的 call ID 要对应，模型才知道下一步该做什么。

### ReAct（Reasoning + Acting）

**ReAct** 把可观察的 Action 和 Observation 交替放进任务流程，让模型根据新结果决定下一步。它来自 [ReAct paper](https://arxiv.org/abs/2210.03629)；实际实现仍要有最大步数、工具权限和停止条件。

### Structured Output（结构化输出）

**Structured Output** 要求输出符合 JSON Schema 或类型。它能让程序稳定解析格式，但格式正确不等于内容正确，仍要验证数值、来源和业务规则。

### Agent Loop

**Agent Loop** 是一次执行里真正重复的流程：模型决定动作，程序执行，模型读回结果，再决定下一步。循环必须能在完成、错误、超时、超预算或达到步数上限时停止。

### Workflow Graph（工作流程图）

**Workflow Graph** 用 node、edge、branch 和 state 明确排出工作路线。一个 node 可以放 Agent Loop、普通程序、工具或人工批准；它不是每个 Agent 都必须使用的形状。

📍 详细：[C3](../stages/04-agent-frameworks.zh-Hans.md)

### Self-Refine（基础反思 / 无记忆）

**Self-Refine** 让模型先生成答案，再根据反馈修改一次或多次。原始方法见 [Self-Refine paper](https://arxiv.org/abs/2303.17651)；如果没有外部检查和停止条件，重写很多次仍可能一直出错。

<a id="3-memory--retrieval--rag"></a>
## 3. 记忆与查资料（Memory、RAG）

<a id="memory记忆-两种正交分类轴" name="user-content-memory记忆-两种正交分类轴"></a>

### Memory（记忆）— 要记多久？要记什么？

**记忆（Memory）** 让助手存下信息，之后再取用。短期记忆用在这次对话，长期记忆下次还能用。

查过星光馆是经验（episodic），喜欢短答是偏好（semantic），先查公告再核对时间是做法（procedural）。三种都能选择保留多久。

### RAG（Retrieval-Augmented Generation）

**RAG** 是“先检索证据，再让模型根据证据回答”。原始方法见 [RAG paper](https://arxiv.org/abs/2005.11401)。它不会自动保证正确；还要测试数据质量、检索命中、引用和回答忠实度。

📍 详细：[C2](../stages/06-memory-rag.zh-Hans.md)

### Reflexion（完整反思 / 带 episodic memory）

**Reflexion** 会把以前的尝试、反馈和反思保存为 episodic memory，让以后的尝试参考。它比单次 Self-Refine 多了跨尝试的记忆；原始方法见 [Reflexion paper](https://arxiv.org/abs/2303.11366)。

<a id="embedding嵌入"></a>
### Embedding（嵌入向量）

**Embedding** 把文字或图片的意思变成一串数字（向量），让系统比较哪些内容相近。有的向量看意思（dense），有的看关键词（sparse）。建议用自己的问题测，别只看那串数字有多长。

### Vector DB（向量数据库）

**Vector DB** 保存向量和每段文字的来源信息（metadata），再找出意思相近的段落。它只负责找，不是 RAG 的全部；切分、查询、重新排序和回答是其他步骤。

### Semantic Search（语义搜索）

**Semantic Search** 按照意思相近程度查找数据，不只比较相同文字。它适合同义问法，但专有名词、编号和精确字符串常要搭配关键词搜索。

<a id="chunking切块"></a>
### Chunking（切分）

**Chunking** 把长文档切成可检索的小段。切法要和文档结构、实际问题一起测试；不存在适合所有数据的固定大小。

### Hybrid Search（混合搜索）

**Hybrid Search** 同时使用语义向量和关键词信号，再把结果合并。它常用来兼顾“意思相近”和“名称必须完全命中”。

### Reranking（重新排序）

**Reranking** 让第二个模型或规则重新检查初步候选，把更符合问题的内容排到前面。它可能提高质量，也会增加等待时间和成本。

### Contextual Retrieval

**Contextual Retrieval** 先给每个 chunk 补上它在原文档中的简短背景，再建立搜索索引。Anthropic 的<a href="https://www.anthropic.com/engineering/contextual-retrieval">方法说明</a>把 contextual embeddings 和 contextual BM25 一起评估；效果仍要用自己的数据测试。

<a id="4-multi-agent"></a>
## 4. 多个助手分工（Multi-Agent）

### Multi-Agent（多 agent）

**Multi-Agent** 是让两个以上 Agent 分工或互相交接。只有当角色、工具、权限或 context 真的需要分开时才值得使用；数量变多不代表答案一定更好。

### Handoff

**Handoff** 是把任务和必要 context 从一个 Agent 交给另一个 Agent。好的交接要说清楚目标、已完成事项、证据、剩余工作和停止条件。

### A2A（Agent-to-Agent）Protocol

**A2A** 是让彼此独立、内部可能不透明的 Agent 发现能力、交换消息和管理协作任务的开放协议。当前的版本看<a href="https://a2a-protocol.org/latest/specification/">官方规范</a>。

<a id="5-claude-code-生态" name="user-content-5-claude-code-生态"></a>

## 5. 工具、连接与技能

### Connector（连接器）

**Connector** 让助手连上你的其他服务，例如云端笔记。你点了同意，它才看得到。有些产品叫它 App。

### Permission（权限）

**Permission** 决定助手能看什么、能改什么。建议只开这次要用的，做完再关掉。

### Approval（批准）

**Approval** 是动手前停下来，等你同意。下单、发出和删除都适合这样做。

### Rules（规则）

**Rules（规则）** 是你希望助手每次都遵守的做法。比如，你可以在自定义指令里写上“食材重量都用克表示”。

### Schedule（定时任务）

**Schedule** 让助手在固定时间自己做事，例如每周四提醒你买菜。设好时，也先看看怎么关掉。

📍 这五个词都在 [Stage 3](../stages/tools-and-skills.zh-Hans.md)

### MCP（Model Context Protocol）

许多连接器都用 **MCP** 这套规范，让 AI 助手连接外部数据和工具。服务器（Server）可以提供提示模板（**Prompts**）、数据（**Resources**）和工具（**Tools**）。用户能看到什么、如何授权和传输数据，还要看主程序（Host）和客户端（Client）的设计。字段、传输方式和安全规则可查<a href="https://modelcontextprotocol.io/specification">现行规范</a>。

📍 先看 [Stage 3](../stages/tools-and-skills.zh-Hans.md)，要自己设置再看 [B3 的 5.2](coding-agent-reference.zh-Hans.md#52--mcpmodel-context-protocol-基础)

### Project Instructions（项目规则）

**Project Instructions** 是工具在项目中读取的共同规则，适合放用途、禁止事项、验证命令和交付格式。不同工具的文件名和加载顺序不同。

📍 入门：[B2](../tracks/cli/A2-cli-workflow.zh-Hans.md)

### Skills / SKILL.md

**Skill**（技能）把一件事的做法写成步骤，助手需要时才读取。按 [Agent Skills 规范](https://agentskills.io/specification)，技能文件夹的 `SKILL.md` 开头须有 `name` 和 `description`。安装前先查权限、脚本和附件。

📍 看 [A3 怎么回复改期邮件](../branches/for-everyday-users.zh-Hans.md#make-a-skill)，或看 [Stage 3 的例子](../stages/tools-and-skills.zh-Hans.md#step-card)。想自己写 `SKILL.md`，请看 [B2](../tracks/cli/A2-cli-workflow.zh-Hans.md)。

### One-off Prompt（单次提示）

“这次只看午餐”是 **One-off Prompt（单次提示）**。在 B2，“没回复的人不算有空”写进项目规则（Project Instructions）。每次改完网页，再用 `check-dinner` 这个 Skill 逐项核对。

### Plugin / Marketplace

**Plugin**（插件）可一次安装技能、命令、事件发生时自动执行的操作（hook）或 MCP 设置。你可以到 **Marketplace**（插件市场）查找并安装插件。

### Slash Command

**Slash Command** 是以 `/` 开头、由应用程序提供的指令。它可能打开功能、设置或可复用流程；实际名称和行为要看该工具的当前文档。

### CLAUDE.md

**CLAUDE.md** 是 Claude Code 可以读取的项目指示文件之一，用来告诉 Agent 这个项目怎样工作。它是给模型遵循的 context，不是能够强制阻挡危险操作的安全边界。

### Hooks

**Hooks** 会在指定事件发生时执行固定检查或动作。它适合 lint、记录、通知或拦截高风险操作。有哪些事件可用，看 [Claude Code Hooks 说明](https://code.claude.com/docs/en/hooks)。

### Deep Agent（深度 agent）

**Deep Agent** 不是跨供应商的单一正式标准。LangChain 的 <a href="https://github.com/langchain-ai/deepagents">deepagents</a> 用它称呼一套包含规划、文件、子 Agent 和 context 管理的 agent harness；看到这个词，先确认作者指的是哪一种。

<a id="subagent子-agent"></a>

### Subagent（子助手）

**Subagent** 是主 Agent 委派出去的隔离工作者，通常有自己的 context，完成后把结果交回。Claude Code 的当前设置、继承和权限边界见<a href="https://code.claude.com/docs/en/sub-agents">官方文档</a>；Subagent 不会自动正确，也要有明确任务和验证。

📍 教学：[B3 的 5.5](coding-agent-reference.zh-Hans.md#55--subagentsclaude-code-原生-multi-agent-机制-2025-新功能) · [派工示例集](./subagent-cookbook.zh-Hans.md) · [子助手进阶使用](./subagent-advanced.zh-Hans.md)

<a id="6-production--eval--cost"></a>
## 6. 上线、评测与费用（Production、Eval、Cost）

### CI（Continuous Integration，持续集成）

**CI** 在 push 或 PR 时自动运行固定检查，例如测试、lint 和安全扫描。CI 通过只代表已经设置的检查通过，不代表可以跳过 review 或直接部署。

<a id="eval评估"></a>
### Eval（评测）

**Eval** 用固定输入、成功条件和记录方式比较 Prompt、模型或 Agent。先从少量代表题开始；在改动前后运行同一组，才能知道质量、成本和延迟怎样变化。

📍 入门：[Stage 2](../stages/02-prompt-engineering.zh-Hans.md)；Agent 系统：[C4](../stages/07-multi-agent-production.zh-Hans.md)

### Case/Task（案例/任务）

**Case/Task** 是 Eval 考卷上的一道题：固定输入、测试环境和成功条件。没有清楚的 case，就不知道两次执行是不是在考同一件事。

<a id="suite测试组"></a>
### Suite（评测组）

**Suite** 是一起执行、一起记版本的一组题目（cases）。报告要记录 suite 的版本，否则“这次 90 分”不能和换过题目的上次直接比较。

### Golden Set/Reference Set（黄金集/参考集）

**Golden Set/Reference Set** 是人先审查过、能代表真实工作的案例与预期标准。它用来检查系统，不等于训练数据或 Few-shot 示例。

### Reference Solution/Criteria（参考答案/标准）

**Reference Solution/Criteria** 说明怎样才算成功。Agent 任务常有不止一种好答案，所以可以写必要证据、允许范围、禁止行为和 rubric，不一定只放一段标准文字。

### Trial（试跑）

**Trial** 是同一个 case 的一次完整执行。模型输出可能变化，所以高风险或不稳定案例要跑多次，不能用一次结果假装成固定能力。

### Grader（评分器）

**Grader** 按规则判断 trial。能用程序精确检查的先用 deterministic grader；模糊质量可以加模型或人工评分，但要留下 rubric、版本和原始证据。

### Baseline（基线）

**Baseline** 是修改前的比较起点。它必须使用同一版 cases、环境、trial 次数和阈值，否则前后分数不能公平比较。

<a id="regression回归"></a>
### Regression（退步，也叫回归）

**Regression** 是新版本相对 baseline 出现超过阈值的退步，可能发生在质量、成本、安全或可靠性。先看多次 trials 和失败案例，再决定是否阻挡发布。

<a id="holdout-set保留测试集"></a>
### Holdout Set（保留集，也叫保留测试集）

**Holdout Set** 是平常不拿来反复调整的冻结案例。开发时使用 development/reference cases；准备发布或做最后验证时才打开 holdout，避免把系统调成只会回答已经看过的考题。

<a id="observability"></a>
### Observability（可观测性）

**Observability** 把 Agent 的步骤、工具、状态、时间、usage 和结果留下可查询记录。它像行车记录仪；记录时仍要遮住 secret、私人数据和不必要的 Prompt 内容。

### Prompt Caching

**Prompt Caching** 重用已经写入缓存、内容完全相同的 Prompt 前缀，减少重复处理；相似但不同的内容不会命中。最低长度、保存时间和价格因供应商而变化，实现前查看<a href="https://platform.claude.com/docs/en/build-with-claude/prompt-caching">当前缓存说明</a>并记录实际 usage。

### Streaming（流式输出）

**Streaming** 是模型生成一小段就先传一小段，不必等完整答案。界面会更快有反应，但客户端要能处理部分内容、取消、错误和尚未完成的 tool call。

### Batch API（批量 API）

**Batch API** 把不需要马上回复的多条请求一起发送。它适合离线分类、摘要或 Eval；完成时间、限制和折扣以当前供应商文档为准。

### Token Cost / Inference Cost

**Token Cost／Inference Cost** 是模型推理费用。最小公式是输入用量乘输入单价，加输出用量乘输出单价；Agent 还要把每一轮、工具服务和计算成本一起算入。

### Guardrails

**Guardrails** 是限制输入、输出和动作的规则层，例如 schema 验证、allowlist、权限和人工批准。它们能降低风险，但不能代替最小权限、隔离和测试。

### Prompt Injection（提示注入）

**Prompt Injection** 是把恶意指令藏在网页、文档或工具结果中，诱导 Agent 偏离原任务。把外部内容视为不可信数据，高风险动作使用最小权限和人工审核。

### Lethal Trifecta（致命三角）

**Lethal Trifecta** 指 Agent 同时能读取私密数据、接触不可信内容、又能对外通信时，Prompt Injection 可能把数据带出去。这个概念由 <a href="https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/">Simon Willison</a> 整理；防护重点是切断至少一条危险路径。

<a id="7-术语--buzzword"></a>
## 7. 其他常听到的词（含 Buzzword）

### CLI Agent

**CLI Agent** 是按权限在终端里读取文件、修改文件或执行命令的助手，例如 Claude Code、Codex、OpenCode、Pi 和 Aider。Gemini CLI 主打企业版 Code Assist，个人用户可看 Antigravity CLI。

### BYO API Key（Bring Your Own）

**BYO API Key** 表示工具允许你提供自己的模型供应商密钥。它可能方便切换供应商，但密钥的计费、权限、保存和撤销仍由你管理。

### Local LLM / On-Device

**Local LLM／On-Device** 表示模型在你的设备或自管机器上运行。只有模型、工具、数据和记录都没有另外发送到云端时，才能说这次流程完全留在本机。

### Quantization（量化）

**Quantization** 用较低精度表示模型权重，通常能减少内存和计算需求。速度、大小和质量的变化取决于模型、格式和硬件，需要实际测试。

### Hallucination（幻觉）

**Hallucination** 是模型生成看起来合理但没有可靠依据的内容。引用、RAG、工具和 Structured Output 都只能帮忙；重要事实仍要查看来源或用 Eval 验证。

### Frontier Model

**Frontier Model** 指当时能力领先的模型。先到 [Stage 1 的官方来源表](../stages/01-llm-basics.zh-Hans.md)查型号、价格、Context 和可用性。停用前，用同一组题目测试替代模型。

### Context Engineering

**Context Engineering** 是决定每次模型调用前“要放入哪些信息、按照什么顺序放、什么时候删除或压缩”的系统工作。它和 Prompt Engineering 互相配合，不是新术语淘汰旧术语；可读 <a href="https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents">Anthropic 的实践说明</a>。

### Agent Production Engineering

**Agent Production Engineering** 是本学习地图对“让 Agent 可以长期、安全、可观察地运行”的上位名称。它把 Harness、Loop、Workflow Graph、Eval、Guardrails、成本、恢复和人工批准放在同一章讨论。

学习顺序是 [C1 的 Agent Loop](../stages/03-tool-use-and-hello-agent.zh-Hans.md) → [C2 的 RAG 与 Memory](../stages/06-memory-rag.zh-Hans.md) → [C3 的 Workflow Graph／Agent Framework](../stages/04-agent-frameworks.zh-Hans.md) → [B、C 共用的 Harness 与 Loop](../stages/harness-and-loop.zh-Hans.md) → [C4 的 Agent Production Engineering](../stages/07-multi-agent-production.zh-Hans.md)。Prompt、Context、Harness、Loop、Graph 会一起工作；它们不是五层，也不会互相取代。

<a id="agent-harness执行工作台"></a>
### Harness（执行架构）

**Agent Harness** 是包在模型外面的执行系统。它连接工具和 context，管理权限、状态、记录、错误和停止规则；同一个 Harness 可以包含 Agent Loop，也能成为 Workflow Graph 的一个 node。

### Harness Engineering

**Harness Engineering** 是设计和改进执行架构的工作。OpenAI 的<a href="https://openai.com/index/harness-engineering/">案例</a>强调环境、知识、测试和反馈。

### Loop Engineering（循环工程）

**Loop Engineering** 是设计 Agent 怎样开始、反复行动、检查、保存进度、停止或找人的工作。可以看 <a href="https://www.ibm.com/think/topics/loop-engineering">IBM 的说明</a>。

**Agent Loop** 是真正运行的循环；**Loop Engineering** 是把这个循环和外围规则设计好。它可能使用 Harness、Hooks、Skills、Subagents 和 Workflow Graph，而不是替代它们。

### Graph Engineering（图工程）

**Graph Engineering** 是有人用来描述 Workflow Graph 设计的新兴名称，但不是所有供应商共同采用的标准。稳定的学习对象仍是 node、edge、branch、state 和 checkpoint；研究用法可看[当前的 survey preprint](https://arxiv.org/abs/2608.21156)。

这里的 graph 是执行流程，不是 C2 的 GraphRAG 知识图谱。

<a id="8-agent-interfaces"></a>
## 8. 让助手操作网页和电脑（Agent Interfaces）

<a id="computer-use屏幕级-agent"></a>
### Computer Use（电脑操作）

**Computer Use** 让模型看屏幕截图，再提出鼠标或键盘动作。模型外面的执行架构（Harness）先检查规则，负责动手的执行器（executor）才执行。有 API 或现成工具能做同一件事时，建议先用那个。

<a id="browser-useweb-级-agent"></a>
### Browser Use（浏览器操作）

**Browser Use** 让 Agent 在网页中读取数据、查找元素、填写表单或切换页面。它可以读网页结构（DOM）、无障碍树（Accessibility Tree）或截图；[browser-use](https://github.com/browser-use/browser-use) 是开源实现之一。

<a id="sandbox代码隔离环境"></a>
### Sandbox（沙箱）

**Sandbox** 是限制程序能看到和能做什么的隔离环境。真正的边界要看文件、网络、进程、secret、CPU／内存和生命周期设置，不能只因为使用了容器就宣称安全。

要比较 Search／Fetch、Browser Use、Computer Use 与 Sandbox，回到[操作网页那章](../stages/08-agent-interfaces.zh-Hans.md)。

### microVM（micro Virtual Machine）

**microVM** 是启动更精简、仍使用虚拟机隔离边界的执行环境。它常用于运行不可信代码，但安全仍取决于镜像、网络、权限和宿主设置。

### Firecracker

**Firecracker** 是使用 KVM 创建 microVM 的开源 Virtual Machine Monitor。它提供隔离技术，不会自动替你完成镜像更新、网络策略或租户安全；见<a href="https://github.com/firecracker-microvm/firecracker">官方 repository</a>。

### gVisor

**gVisor** 在应用程序和主机 kernel 之间加入 userspace application kernel，减少容器直接接触主机系统调用的范围。它不是完整虚拟机，支持和性能取舍看[官方文档](https://gvisor.dev/docs/)。

## 找不到的词？

- 先回到你正在读的那一章；重要词第一次出现时，也应该有一句白话解释。
- 仍然找不到时打开 issue；请附上“在哪一页看到”和“哪一句不懂”。

<details markdown="1">
<summary>来源和核查</summary>

上面的易变产品和协议说明只采用官方文档；研究术语链接到原始 paper。完整型号、价格和 Context 清单集中在 Stage 1，不在词典中复制。

<small>官方链接、产品身份和模型生命周期核查：2026-12-16 UTC。</small>

<!-- freshness: canonical=resources/glossary.md; verified_on=2026-12-16; scope=protocols,product-identities,terminology,official-links,model-lifecycle; max_age_days=90 -->

</details>
