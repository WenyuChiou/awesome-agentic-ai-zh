# Agent Memory：只记值得记、允许记、能删掉的事

> [繁體中文](./agent-memory.md) | **简体中文** | [English](./agent-memory.en.md)

<!-- freshness: canonical=resources/agent-memory.md; verified_on=2026-12-16; scope=memory,privacy,retention,isolation,project-status; max_age_days=90 -->

← [回到 C2：查资料、记偏好](../stages/06-memory-rag.zh-Hans.md)

假设你习惯用摄氏看气温。下次问天气时，助手怎么记得这件事？这就是**代理记忆**（Agent Memory）的用途。设计时，只保存用户同意、之后还用得上的数据，并让用户能查看、修改和删除。

## 📌 学习目标

完成这页后，你可以：

1. 分清聊天记录、context、RAG 与 Memory。
2. 分清短期和长期记忆，也能区分记住的是事实、经历，还是做法。
3. 画出一笔记忆从写入、搜索、更新到删除的生命周期。
4. 为每笔记忆设置拥有者、来源、保存期限与删除方法。
5. 用固定测试检查“该记的找得到，不该记的不会留下”。

## 🧩 先把四样东西分开

<div align="center" markdown="1">

| 核心概念 | 可以想成 | 实际用途 |
|:---|:---|:---|
| **Chat History（聊天记录）** | 这次对话的逐字稿 | 记录说过的话。长期保存哪些消息、给模型看哪些消息，可以分开决定。 |
| **Context（上下文）** | 此刻摊在桌上的资料 | 模型这次实际看到的指示、消息、工具结果和查到的资料。 |
| **RAG（检索增强生成）** | 带着问题去书架找资料 | 先从外部资料中找到依据，再交给模型回答。 |
| **Memory（记忆）** | 助理留给下次的短笔记 | 下次对话还要读回来的数据，必须有写入与管理规则。 |

</div>

**怎么判断：** 产品手册放知识库；当前任务做到哪里放短期 state；经用户同意保存的偏好才可能进入长期 memory。

## 📚 必读材料

1. [LangChain：Memory overview](https://docs.langchain.com/oss/python/concepts/memory) — 先分清短期和长期记忆，再看 semantic／episodic／procedural 三种类型。
2. [LangGraph：Add and manage memory](https://docs.langchain.com/oss/python/langgraph/add-memory) — 看 LangGraph 怎么存进度、怎么分开每个人的数据。学完 C3 再细读也可以。
3. [CoALA paper](https://arxiv.org/abs/2309.02427) — 用共同框架理解 language agent 的 memory 结构与操作。
4. [Generative Agents 论文](https://arxiv.org/abs/2304.03442) 看研究者怎么根据时间远近、重要性和相关性选出记忆，再从经历中总结经验（Reflection）。
5. [Mem0](https://github.com/mem0ai/mem0) 或 [Letta Code](https://github.com/letta-ai/letta-code) — 选一个现行实现，观察状态如何保存与取回。[Letta 项目入口](https://github.com/letta-ai/letta)目前是 landing page；现行 source 与 App Server 都在 Letta Code。

## ⏱ 两种时间范围

- **Short-term Memory（短期记忆）**：只服务一段对话（**thread**）或当前的任务，例如消息、上传文件、工具结果与做到哪一步。LangGraph 用 **checkpointer**（存进度的组件，C3 会用到）保存它。
- **Long-term Memory（长期记忆）**：换一段对话仍需要，例如用户允许保存的偏好、项目事实或可重用经验。要用 **namespace**（分开每个人数据的标签）隔离不同用户与应用。

短期不等于“只放 RAM”；长期也不等于“永远不删”。差别在取回范围与生命周期，不是硬盘或内存的名称。

## 🧠 三种内容类型

<div align="center" markdown="1">

| 类型 | 记什么 | 例子 | 风险 |
|:---|:---|:---|:---|
| **Semantic Memory（语义记忆）** | 较稳定的事实 | 用户偏好短答、项目使用 Python 3.13 | 事实会过期或互相冲突 |
| **Episodic Memory（情节记忆）** | 发生过的事件与结果 | 上次部署在哪一步失败、哪个修法有效 | 成功一次不代表永远适用 |
| **Procedural Memory（程序记忆）** | 做事规则与步骤 | 发版前要跑哪些 gate | 恶意内容可能污染未来行为 |

</div>

**Semantic memory** 和 **semantic search** 不是同一件事：前者是记住的内容类型，后者是按意思相近来搜索的取回方法。

## 🔄 一笔 Memory 的生命周期

1. **提议写入**：先问一句，下次对话还用得到吗？
2. **取得同意**：敏感资料或个人偏好要让用户知道保存目的。
3. **规范化**：保存简短事实，不直接把整段聊天当记忆。
4. **补充说明（metadata）**。记下是谁的数据（`owner`）、来源（`source`）、创建和更新时间（`created_at`、`updated_at`）、到期时间（`expires_at`）和敏感程度（`sensitivity`）。
5. **隔离保存**：每位用户、每个工作区用自己的 namespace，查询前先检查权限。
6. **搜索与使用**：只取回与当前任务相关的少量记忆，并保留来源。
7. **更新或解决冲突**：新信息不能悄悄和旧信息并存；要标记版本或取代关系。
8. **删除与遗忘**：用户可查看、修改、删除；过期资料自动清除，备份也要有处理规则。

## 🧱 先选最简单的设计

<div align="center" markdown="1">

| 问题 | 先用什么 | 何时升级 |
|:---|:---|:---|
| 字段固定，例如语言、时区、通知偏好 | **直接状态表** | 字段种类变多或需要模糊搜索时 |
| 内容较自由，例如短摘要或可重用经验 | **可搜索文字 memory** | 关系、时间与冲突成为主要问题时 |
| 人、事件与关系会随时间改变 | **Temporal Knowledge Graph** | 只有测试证明一般资料表／搜索不够时 |
| 只要接着做同一件工作 | **Checkpoint（存下的进度）** | 换一段对话也要用到时 |

</div>

**先从资料表开始。** 能用明确字段保存的内容，不必先做向量搜索；能用短期 state 解决的问题，不必先做永久记忆。

## 🛡️ Memory 的安全底线

- 默认不保存密码、API key、付款资料、医疗秘密或未经同意的个人资料。
- 每个用户、组织（tenant）、工作区和助手都要分开管理访问权限，避免读到别人的记忆。
- 取回前做权限检查；不能先拿到秘密再靠 prompt 要模型“不要说”。
- 记忆内容是不可信输入。写入前做 schema、来源与 prompt-injection 检查。
- 每笔记忆要能回答“谁写的、从哪里来、何时更新、何时删”。
- 删除要涵盖主要存储、搜索索引、cache 与依政策管理的备份。

网页里夹一句像偏好的话，助理可能当成你说的存起来，之后每次对话都带着。这叫**记忆污染**（Memory Poisoning）。存之前，先看两件事：

1. **谁说的？** 用户自己说的可以存。网页、文件和工具的内容，先放待确认区。
2. **要存什么？** 请人确认时，给完整原文和来源，别只给摘要。

存了之后也要定期看，认不出来源的就删掉。用户自己粘贴的网页，程序分不出来，还是会存。[C2 的长期记忆练习](../examples/stage-6/05-long-term-memory/README.zh-Hans.md#memory-source)示范怎么拦。

## 🛠 一个最小 Memory 练习

这次只存一项不敏感的偏好。假设你告诉助手“请记住，查车次时我想先看早班车。”

[C2 的长期记忆练习](../examples/stage-6/05-long-term-memory/README.zh-Hans.md) 的 `MemoryStore` 用 `remember` 存偏好，用 `recall` 查偏好。可以加上更新、删除和 `user_id`，每人用不同的 `path`。

1. 写入偏好与 `user_id`、来源、时间、保存期限。这些字段可以放进 ChromaDB 的 `metadatas`。
2. 关掉程序再开一次，用同一个 `user_id` 搜索，确认还能读到这条偏好。
3. **趁数据还在，先测隔离。** 换成另一位用户的 `user_id`，用同样的条件搜索，确认看不到这条偏好。再切回原用户，确认仍能读到。
4. 把偏好改成“先看午班车”。重新打开程序再查，确认只读到新偏好。
5. 删除偏好，用原来的 `user_id` 搜索，确认没有这条记录。如果接入了助手，再开新对话，看看它会不会重新问你想坐哪一班车。

**完成条件**　依次测试新增（add）、搜索（search）、用户隔离（user isolation）、更新（update）和删除（delete）。测试隔离时，只有原用户能看到偏好。

<details markdown="1">
<summary>Hot path、Background 与冲突处理</summary>

- **Hot path write**：回答前立即写入，结果最新，但会增加延迟，错误也直接影响用户。
- **Background write**：回复后异步整理，交互较快，但要处理失败、重试与晚到更新。
- 同一事实有新旧版本时，保存时间、来源与有效范围；不要只依向量相似度随机挑一笔。
- 先把“模型建议的 memory”放入待确认区，再由规则或用户批准，适合高风险内容。

</details>

<details markdown="1">
<summary>常见失败与排查顺序</summary>

1. 找不到：先看 namespace、权限、filter 与保存是否成功。
2. 找到旧资料：看 update 是否留下互相冲突的版本，以及 cache 是否刷新。
3. 记太多：提高写入门槛、缩短保存期限，不要只扩大 context window。
4. 记错：保留来源与信心，让用户能修改，不把模型推测直接当事实。
5. 删不干净：追踪主库、索引、cache、事件流与备份的删除路径。

</details>

## 🎯 精选 Projects 与学习资源

星级代表各个项目对学习这个主题有多大帮助。先决定要记住哪些数据、要记多久，再选工具。

<small>记忆管理和项目资料核查于 2026-12-16 UTC。TencentDB 部署示例沿用下文指定的版本。</small>

本地或自建不代表没有模型与存储成本。
除了写入和搜索，也要测试更新和删除。
确认不同用户和工作区的数据彼此隔离，并测试恶意内容会不会影响之后的回答。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精选项目与学习资源">
<table align="center">
  <thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="8" align="center" valign="middle" width="80">Memory layer</th><td><div data-field="entry"><strong><a href="https://github.com/mem0ai/mem0">Mem0</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 第一次做跨 session memory</div><div data-field="learn"><strong>能学什么：</strong> library、server、cloud 与搜索生命周期</div></td><td><div data-field="status"><strong>状态／限制：</strong> Apache-2.0；OSS 与 managed 能力分开看</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/langchain-ai/langmem">LangMem</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 已使用 LangGraph 的团队</div><div data-field="learn"><strong>能学什么：</strong> hot-path／background memory</div></td><td><div data-field="status"><strong>状态／限制：</strong> MIT；先理解 LangGraph store</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/letta-ai/letta">Letta 项目入口</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 先分清 Letta 的产品范围</div><div data-field="learn"><strong>能学什么：</strong> 现行安装、文档与 source 去向</div></td><td><div data-field="status"><strong>状态／限制：</strong> landing page；退役 V1 server 只留在 archive branch</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/letta-ai/letta-code">Letta Code</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 建立 stateful agent 或 App Server</div><div data-field="learn"><strong>能学什么：</strong> agent harness、git-backed MemFS、长期 identity</div></td><td><div data-field="status"><strong>状态／限制：</strong> 现行 source；产品型 agent harness，不是通用 memory DB</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/vshulcz/deja-vu">deja-vu</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 先用磁盘上已经存在的记忆</div><div data-field="learn"><strong>能学什么：</strong> 从 coding agent 的 session 文件做 episodic memory；默认是词汇检索（BM25），不需要 embedding；可选的 <code>deja embed</code> 另外提供语义召回</div></td><td><div data-field="status"><strong>状态／限制：</strong> MIT。索引和搜索默认在本机运行。程序会检查更新。使用远程 embedding 端点时，会发送已遮蔽凭据的索引文本。若要让文本留在本机，可选本地的 Ollama 或 LM Studio。</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/hindsightai/hindsight">Hindsight</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 想比较明确 memory 操作的读者</div><div data-field="learn"><strong>能学什么：</strong> <code>retain</code> ／ <code>recall</code> ／ <code>reflect</code>：保存、检索、根据记忆推理并回答</div></td><td><div data-field="status"><strong>状态／限制：</strong> MIT；不要把供应商 benchmark 当作自己的质量证据</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/volcengine/OpenViking">OpenViking</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐（进阶）</span></td><td><div data-field="audience"><strong>适合谁：</strong> 要整理大量 agent context 的团队</div><div data-field="learn"><strong>能学什么：</strong> 用类文件系统组织 resource、memory 与 skill</div></td><td><div data-field="status"><strong>状态／限制：</strong> 主项目 AGPL-3.0。CLI／examples 分别授权。README 另有重写限制文字。</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/TencentCloud/TencentDB-Agent-Memory">TencentDB Agent Memory</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 想让不同助手共享记忆的团队</div><div data-field="learn"><strong>能学什么：</strong> Chat Memory 记下对话中的事实与经验，Skill 保存可复用的步骤。LLM-Wiki 整理文档，CodeGraph 记录函数等名称和调用关系，后两者主要用来查资料。可以比较这些数据的所有者、版本、谁能查看，以及哪些助手可以使用。</div></td><td><div data-field="status"><strong>状态／限制：</strong> MIT。下方核查版本默认使用 SQLite，整理记忆还要连接模型服务。自己部署前，可以先查网络、权限和数据会发到哪里。</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">时间与关系</th><td><div data-field="entry"><strong><a href="https://github.com/getzep/graphiti">Graphiti</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 关系会随时间改变的应用</div><div data-field="learn"><strong>能学什么：</strong> bi-temporal facts、temporal graph</div></td><td><div data-field="status"><strong>状态／限制：</strong> Apache-2.0；需要图数据库与治理</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/getzep/zep">Zep examples</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 评估 Zep Cloud 的团队</div><div data-field="learn"><strong>能学什么：</strong> 集成与示例入口</div></td><td><div data-field="status"><strong>状态／限制：</strong> 旧 Community Edition 已移到 legacy／deprecated</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://docs.langchain.com/oss/python/concepts/memory">LangChain Memory overview</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 想先学清楚概念的读者</div><div data-field="learn"><strong>能学什么：</strong> thread state、store、三种 memory 类型</div></td><td><div data-field="status"><strong>状态／限制：</strong> 框架文档；概念可移植，API 需看版本</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">研究与评测</th><td><div data-field="entry"><strong><a href="https://arxiv.org/abs/2309.02427">CoALA</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 研究 agent memory 架构</div><div data-field="learn"><strong>能学什么：</strong> working、episodic、semantic、procedural</div></td><td><div data-field="status"><strong>状态／限制：</strong> 分析框架，不是可安装产品</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://arxiv.org/abs/2304.03442">Generative Agents</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 研究反思与记忆取回</div><div data-field="learn"><strong>能学什么：</strong> recency、importance、relevance</div></td><td><div data-field="status"><strong>状态／限制：</strong> 经典研究，不是 production 标准答案</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://arxiv.org/abs/2303.11366">Reflexion</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 研究经验反馈的读者</div><div data-field="learn"><strong>能学什么：</strong> verbal feedback 与下一次尝试</div></td><td><div data-field="status"><strong>状态／限制：</strong> reflection 只有持久保存后才成为跨 session memory</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/mem0ai/memory-benchmarks">Mem0 Memory Benchmarks</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 要测 memory quality 的开发者</div><div data-field="learn"><strong>能学什么：</strong> 数据集与可重复运行评测入口</div></td><td><div data-field="status"><strong>状态／限制：</strong> 供应商维护；自行加入 isolation／deletion 测试</div></td></tr>
  </tbody>
</table>
</div>

**TencentDB Agent Memory**（核查日期 2026-10-16 UTC）。可以参考<a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/README.md">核查版本 README</a>／<a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/LICENSE">MIT 许可</a>。

以下配置以 2026-10-16 核查的版本为准。自托管不等于离线：默认存储在本机，提取与 Proxy 仍使用配置的模型端点，不强制使用腾讯云。完整 Docker 示例的 Gateway Bearer 验证默认关闭，Knowledge 部分只读端点也不要求服务密钥；不要直接对不可信网络开放。导入聊天、文档或代码前，先确认数据授权、模型供应商与保存／删除范围。参阅<a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/deploy/global-images/.env.example">部署配置</a>与<a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/MemoryKnowledge/src/middleware/auth.ts">服务验证边界</a>。本项是文档与配置核查，未验证性能或隔离保证。

集成 OpenViking 前先读 [LICENSE](https://github.com/volcengine/OpenViking/blob/main/LICENSE)。

## ✅ 自我检查

- [ ] 我不会把 Chat History、Context、RAG 与 Memory 当成同一件事。
- [ ] 每笔长期 memory 都有 owner、source、时间与删除方法。
- [ ] 我能用查车次的例子，分清要记住的偏好（semantic memory）和找回它的一种方法（semantic search）。
- [ ] 我测过更新、删除与跨用户隔离，不只测写入和搜索。
- [ ] 敏感资料默认不写入，用户能看见并控制被保存的内容。

← [回到 C2：查资料、记偏好](../stages/06-memory-rag.zh-Hans.md)
