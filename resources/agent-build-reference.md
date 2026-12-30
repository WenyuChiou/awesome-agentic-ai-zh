# 自己做 Agent 的查閱頁：框架、分工、上線檢查

> **繁體中文** | [简体中文](./agent-build-reference.zh-Hans.md) | [English](./agent-build-reference.en.md)

> [← 回到 C3 排流程](../stages/04-agent-frameworks.md) · [← 回到 C4 交給朋友用](../stages/07-multi-agent-production.md) · **路線 C 的查閱頁**

<!-- freshness: canonical=resources/agent-build-reference.md; verified_on=2026-12-16; scope=frameworks,releases,maintenance,licenses,security,evals,observability,hosted-agents; max_age_days=90 -->

C3、C4 只用到最少的幾樣東西。這一頁把其他選擇收在一起，**第一次走路線 C 可以先不看**，遇到下面的情況再來查。

<table align="center">
<thead><tr><th scope="col">你遇到什麼</th><th scope="col">看哪一段</th></tr></thead>
<tbody>
<tr><th scope="row">不知道選哪個框架</th><td><a href="#agent-frameworks">選框架</a></td></tr>
<tr><th scope="row">想分給好幾個助手做</th><td><a href="#agent-patterns">一個做，還是分工做？</a></td></tr>
<tr><th scope="row">不想自己管機器</th><td><a href="#hosted-agents">交給廠商代管</a></td></tr>
<tr><th scope="row">要給更多人用了</th><td><a href="#production-checklist">上線前的檢查表</a></td></tr>
<tr><th scope="row">想把考題出得更仔細</th><td><a href="#eval-parts">考題怎麼出、怎麼比？</a></td></tr>
<tr><th scope="row">看到排行榜分數</th><td><a href="#benchmarks">排行榜怎麼看？</a></td></tr>
<tr><th scope="row">名詞或工具分不清楚</th><td><a href="#tool-names">名字很像，差在哪？</a></td></tr>
</tbody>
</table>

<a id="agent-frameworks"></a>
## 選框架

先照你的情況挑一個。只想做完 C3，用 LangGraph 就好。

<div align="center" class="reader-table-picker" markdown="1">

| 你現在的情況 | 先看什麼 | 為什麼 |
|:---|:---|:---|
| 一個簡單工具迴圈已經夠用 | Raw SDK／C1 寫法 | 最透明、最容易除錯 |
| 要畫出分支、存進度、等人確認 | **LangGraph** | 每一步都由你安排，控制清楚 |
| 要快速做角色式雛形 | **CrewAI** | Agent、Task、Crew 容易上手；Flows 也能存進度、等人回覆 |
| 已使用 OpenAI 生態、需要 handoff 與 tracing | **OpenAI Agents SDK** | 需要在工作目錄中操作檔案時，再看 Sandbox Agents |
| Python／.NET 的 Microsoft 團隊 | **Microsoft Agent Framework** | 已 stable，並有 AutoGen／Semantic Kernel 遷移指南 |

</div>

用 Ollama 練習時，先選 LangGraph 或 CrewAI。工具變多後，用同一組題目再測一次，看看上下文多占了多少空間、模型是不是更常選錯工具、回答要等多久。再根據結果決定要不要換框架。

<details markdown="1">
<summary>展開進階 tool patterns</summary>

- **Dynamic tool selection**：先搜尋或路由出少量相關工具，再交給模型。可看 [LlamaIndex tools](https://docs.llamaindex.ai/en/stable/module_guides/deploying/agents/tools/)。
- **Tool composition**：把 A 的輸出直接接到 B 的輸入，減少不必要的中間文字。
- **Tool-augmented retrieval**：把 retriever 當工具，再讓 Agent 根據結果決定下一步；完整做法回看 C2。

這三種做法不一定要用 framework。Framework 的價值是少寫重複程式、留下 state 與 trace；raw SDK 也能實作。

</details>

### 19 個框架比一比

星等是學習時的閱讀建議，和 GitHub 的星數無關。要正式用之前，請再到官方文件看一次版本和授權。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精選專案與學習資源" data-stage-projects="true">
<table align="center">
  <thead>
    <tr>
      <th scope="col">分類</th>
      <th scope="col">Project</th>
      <th scope="col">推薦度</th>
      <th scope="col">適合誰</th>
      <th scope="col">狀態／授權與限制</th>
    </tr>
  </thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Production orchestration</th><td><a href="https://github.com/langchain-ai/langgraph">LangGraph</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>要 state、checkpoint、HITL 與可重播流程。</td><td>維護中；MIT。低階 runtime，需要自己做較多設計。</td></tr>
    <tr><td><a href="https://github.com/microsoft/semantic-kernel">Microsoft Semantic Kernel</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>既有 .NET／Java／Python Microsoft 技術棧。</td><td>維護中；MIT。Microsoft 另提供遷移到 Agent Framework 的指南。</td></tr>
    <tr><td><a href="https://github.com/agno-agi/agno">Agno</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>要把 Agent、Team、Workflow 接到 AgentOS 管理。</td><td>維護中；Apache-2.0。平台範圍大，先確認是否真的需要整套。</td></tr>
    <tr><td><a href="https://learn.microsoft.com/en-us/agent-framework/overview/">Microsoft Agent Framework</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>新建 Python／.NET Microsoft Agent 專案。</td><td>Python 1.x stable；MIT。有 AutoGen／Semantic Kernel 官方遷移路徑。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">快速雛形／多 Agent</th><td><a href="https://github.com/crewAIInc/crewAI">CrewAI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>快速做 researcher → writer → reviewer 角色流程。</td><td>維護中；MIT。Flows 已支援 persistence、resume 與 human feedback。</td></tr>
    <tr><td><a href="https://github.com/microsoft/autogen">Microsoft AutoGen</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>查閱既有多 Agent 專案或準備遷移。</td><td>已封存，停止安全更新。文件採 CC-BY-4.0（LICENSE），程式碼另採 MIT（LICENSE-CODE）。使用 <code>autogen-agentchat</code> 0.7.x 的專案可查遷移指南。</td></tr>
    <tr><td><a href="https://github.com/openai/openai-agents-python">OpenAI Agents SDK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>已使用 OpenAI 生態，需要 handoff、guardrail 與 tracing。</td><td>維護中，MIT。官方文件已移除 Sandbox Agents 的 beta 標記。隔離程度取決於執行環境和設定。</td></tr>
    <tr><td><a href="https://github.com/langchain-ai/deepagents">Deep Agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>要 planning、filesystem、subagent、memory 與 permissions 的完整 harness。</td><td>維護中；MIT。建在 LangGraph 上；簡單 Agent 用它可能太重。</td></tr>
    <tr><td><a href="https://github.com/openai/swarm">OpenAI Swarm</a>（教育）</td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想讀小型 source，理解 Agent 與 handoff。</td><td>凍結／歷史教育用途；MIT。官方已由 Agents SDK 取代，不用於新 production 專案。</td></tr>
    <tr><td><a href="https://github.com/strands-agents/harness-sdk">Strands Agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>AWS／Bedrock 團隊，或需要 Python／TypeScript SDK。</td><td>維護中；Apache-2.0。canonical repo 已由舊 <code>sdk-python</code> 移到 <code>harness-sdk</code>。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">特殊路線</th><td><a href="https://github.com/huggingface/smolagents">Hugging Face Smolagents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想比較 CodeAct 與 tool calling，或使用 Hugging Face 生態。</td><td>維護中；Apache-2.0。模型生成 code 必須隔離執行。</td></tr>
    <tr><td><a href="https://github.com/pydantic/pydantic-ai">Pydantic AI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>需要為相依項目指定型別，並自動驗證結構化輸出。</td><td>維護中，MIT。假設城市欄只要求文字，你問台北，助手填了高雄，仍能通過格式檢查（Schema 驗證）。還要核對內容。</td></tr>
    <tr><td><a href="https://github.com/letta-ai/letta-code">Letta</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>長 session、跨日記憶與 persona-stable 助手。</td><td>現行程式碼在 <code>letta-code</code>，採 Apache-2.0。舊版 V1 API 伺服器已退役。記憶設計見 C2。</td></tr>
    <tr><td><a href="https://github.com/vercel/eve">Vercel Eve</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>TypeScript／Vercel 團隊，需要 durable workflow、sandbox 與 approvals。</td><td>Apache-2.0。2026-06 開放 Public Preview，2026-11-17 正式推出 1.0。舊專案先看升級指南。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">特化</th><td><a href="https://github.com/run-llama/llama_index">LlamaIndex Agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>文件密集、retrieval 與知識工作流程。</td><td>維護中；MIT。強項是查資料，不是排流程，所以比 C2 少兩星。</td></tr>
    <tr><td><a href="https://github.com/agentscope-ai/agentscope">AgentScope</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>研究多 Agent、需要視覺化與 studio 工具。</td><td>維護中；Apache-2.0。先確認社群、部署與語言需求。</td></tr>
    <tr><td><a href="https://github.com/langchain-ai/langchain">LangChain</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>要模型、retrieval、tool 與 middleware 的高階積木。</td><td>維護中；MIT。複雜 orchestration 可下沉到 LangGraph。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">基礎設施</th><td><a href="https://github.com/maximhq/bifrost">Bifrost</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想自架 gateway，以統一介面連接多家 provider，並練習 routing、fallback 與 load balancing。</td><td>維護中；Apache-2.0。它是 infrastructure，不是 Agent framework；adaptive load balancing、clustering 與部分 guardrails 屬 enterprise 功能。</td></tr>
    <tr><td><a href="https://github.com/BerriAI/litellm">LiteLLM</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想用 Python SDK 或 OpenAI-compatible proxy 統一切換多家 provider。</td><td>維護中。依根目錄的 LICENSE，<code>litellm/enterprise/</code> 另有授權，其餘採 MIT。</td></tr>
  </tbody>
</table>
</div>

<small>框架、版本與授權查核（含 Bifrost 和 AutoGen）於 2026-12-16 UTC 完成。</small>

<a id="agent-patterns"></a>
## 一個做，還是分工做？

先看工作能不能拆開，再看誰決定下一步。

<div align="center" markdown="1">

| | **Workflow**：程式先寫好路線 | **Agent**：模型動態選下一步 |
|:---|:---|:---|
| **一個 Agent** | 線性流程或固定分支 | C1 寫過的工具迴圈 |
| **多個 Agent** | 固定角色與順序 | 動態 handoff、supervisor 或辯論 |

</div>

<details markdown="1">
<summary>展開 Anthropic／Cognition 證據與成本限制</summary>

- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) 建議先從最簡單、做得到的方案開始。框架可能遮住你送出的提示詞和收到的回答，所以底下怎麼跑還是要懂。
- [Anthropic — Multi-agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system) 說明多個 Agent 適合同時查很多方向的研究。文中的 `90.2%` 是某一組研究測試的相對提升，不是「九成情況都適用」。這套系統用掉的 tokens 約是一般聊天的 `15×`，也不能套到所有任務。
- [Cognition — Don't Build Multi-Agents](https://cognition.ai/blog/dont-build-multi-agents) 提醒：細節散在不同 Agent 後，整體判斷可能變差。文章沒有說「九成情況不該用」。
- 分給 `N` 個 Agent 同時做，時間不會變成 `1/N`。還要等最慢的那個、用量限制、重試和最後整合。

</details>

**Supervisor（主管 Agent）** 像班長，負責拆工作與合併答案。**Worker（工作 Agent）** 像組員，只拿完成自己任務所需的資料與工具。

<div align="center" class="reader-table-picker" markdown="1">

| Pattern | 一句話形狀 | 適合什麼 | 先注意什麼 |
|:---|:---|:---|:---|
| **Routing／Handoff** | A 判斷後交給 B | 客服分類、專家轉接 | 交接資料與權限 |
| **Sequential** | A 做完才輪到 B | 有固定先後的流程 | 前一步錯誤會往後傳 |
| **Parallel** | 多份工作同時做 | 可獨立搜尋或檢查 | 最慢分支與合併規則 |
| **Supervisor–Worker** | 一位主管分派多位工作者 | 大任務拆解與彙整 | 主管可能成為瓶頸 |
| **Debate／Peer Review** | 多個角色互相批評 | 高風險判斷與複查 | 角色多不等於事實正確 |

</div>

<details markdown="1">
<summary>展開完整 pattern、論文與 Claude Code subagent 對照</summary>

- Routing／Handoff：[OpenAI Agents SDK handoffs](https://openai.github.io/openai-agents-python/handoffs/) 是現行官方入口。[OpenAI Swarm](https://github.com/openai/swarm) 只保留作為教育用 source reading；官方已建議 production 遷移到 Agents SDK。
- Sequential／Supervisor–Worker：[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) 可以把 node、edge、state 與 checkpoint 明確畫出。
- Parallel：適合彼此獨立的研究方向；若工作共享大量 context 或緊密相依，分開反而會遺失資訊。
- Debate／Society：可延伸閱讀 [AutoGen paper](https://arxiv.org/abs/2308.08155)、[CAMEL](https://arxiv.org/abs/2303.17760)、[ChatDev](https://arxiv.org/abs/2307.07924) 與 [Generative Agents](https://arxiv.org/abs/2304.03442)。論文證明一種設計能被研究，不代表它是你的 production 預設。
- 如果只想請另一個助手查開放時間，可以用 Claude Code 的子助手（Subagent）。用設定檔指定它能用的工具，讓它在自己的對話裡查資料，省下自己寫 Python 分派工作的步驟。見 [B3 的 5.5](coding-agent-reference.md#track-b-start)。

</details>

<a id="hosted-agents"></a>
## 交給廠商代管

下面這些服務，由廠商幫你跑助手、保存對話。你還是要自己決定給它哪些工具、哪些事要先問人，也要自己測過。

- **選修官方文件**：[OpenAI Responses Multi-agent](https://developers.openai.com/api/docs/guides/responses-multi-agent) 仍是 Beta。支援 GPT-6.3 Astra、GPT-6.2 Astra／Sol 與 GPT-6.1 Sol。也支援所有 GPT-5.6 模型。模型自行分派 subagent；它們有各自 context，但共用請求的模型與工具。這不等於 SDK 的 manager／handoff。
- `max_concurrent_subagents` 預設為 3，計算整棵樹的活躍 subagent，不含 root。並行設定、總數與樹深沒有固定上限；分工可能增加 token。`max_tool_calls` 不支援。`reasoning.summary` 與 `/responses/compact` 也不支援。各 Agent 改用獨立的 server-side 自動 compaction。
- Hosted collaboration 由 API 執行；自訂 function call 仍由應用程式執行。Context 分開不代表工具權限隔離；應用程式仍須核准敏感工具，並限制成本與停止條件。

<small>Responses Multi-agent 支援型號查核 · 2026-12-16 UTC</small>

- [Google Managed Agents](https://aistudio.google.com/docs/antigravity-agent#model-selection) 的 Antigravity 是 Public Preview。這裡說的是透過程式呼叫的雲端助手。`antigravity-preview-09-2026` 預設用 Gemini 4 Hydrogen。助手在 Google 管理的 Linux 隔離環境工作，下一輪還能讀到先前的檔案。它能執行程式、呼叫自訂函式，也能連接遠端 MCP 伺服器。
- 網路預設不限對外連線；先設 allowlist 與最小工具權限。搜尋與 URL 擷取不代表 GUI 瀏覽器控制；目前 `computer_use` 不支援。Sandbox 也不能取代本章的 Eval、核准與復原。
- Google 文件說明：以 managed credential ID 引用秘密。Egress proxy 注入秘密，不暴露在 sandbox。Agent 能使用所提供 credential 的完整權限範圍；只授予任務需要的最小範圍。
- [OpenAI Agents API](https://developers.openai.com/api/docs/guides/agents-api/overview) 也是廠商代管的雲端助手。對話紀錄、太長時的壓縮、中斷後的復原都由 OpenAI 處理，你決定給哪些工具、在哪裡執行。SDK 裡還放在 `beta`，模型照 API 費率計費。
- 想讓它做到合格才停，看 [Outcomes](https://developers.openai.com/api/docs/guides/agents-api/sessions/outcomes)。主助手做完，另一個評審照你寫的標準檢查，沒過就退回去改。`max_iterations` 設最多檢查幾次，可以填 1 到 10。填 1 只給意見，不會重做。

<small>OpenAI Agents API 查核 · 2026-12-26 UTC · 未實測</small>

<a id="production-checklist"></a>
## 上線前的檢查表

由上往下做。前一項沒過，就先不要往下。

<div class="reader-reference-table" align="center" markdown="1">

| 順序 | 先回答的問題 | 最少要留下的證據 | 沒通過時怎麼做 |
|:---|:---|:---|:---|
| 1. **Eval** | 最後結果真的對嗎？中間有沒有走危險捷徑？ | Anthropic 建議先從 20–50 個代表真實工作的 cases 起步；這是實務起點，不是所有專案的硬性最低數。另記 Outcome、Trajectory、grader、成本與失敗門檻 | 先補案例或修行為，不進部署 |
| 2. **Observability** | 壞掉時找得到哪一步嗎？ | task ID、trace／span、tool call、錯誤類型、延遲、token 與敏感資料遮罩 | 先讓失敗看得見，再改 Prompt 或模型 |
| 3. **Approval／Recovery** | 能先停下等核准，中斷後繼續嗎？ | 人工核准、版本化 checkpoint、resume 測試、重試識別碼、拒絕／逾時／補償流程 | 未核准就停（fail closed），交給人 |
| 4. **Deploy** | 前三項能在新版本重跑嗎？ | 服務是否活著與準備好、用量限制、回到舊版的方法、停止開關與版本紀錄 | 保留舊版或回到舊版，不把「服務有啟動」當成功 |

</div>

**助手說「寄出了」，就算成功嗎？** 可以先查測試信箱。收件者正確，而且只收到一封，才算通過**結果評測（Outcome Eval）**。再看**過程評測（Trajectory Eval）**。用了哪些工具？試了幾次？有沒有先取得核准？花了多少 token？這題就算寄對了，沒先核准也不算通過。

案例先從真實失敗建立：每遇到一次錯誤，就留下去識別化的輸入、預期 Outcome、禁止動作與重現步驟。正式資料不能直接複製進公開 repo；必要時改成結構相同的假資料。

<a id="agent-harness"></a>
### 助手外面那一層，要準備好八件事

模型只會想，不會自己讀檔、寄信、存進度。外面那一層把工具和規則接上去，叫 **Agent Harness**。這八項是本專案的檢查表，不是業界唯一的分法。

<div align="center" markdown="1">

| 元件 | 白話解釋 | 上線前要問 |
|:---|:---|:---|
| **1. Orchestration／Run loop** | 決定下一步做什麼 | 誰開始、誰停止、交接失敗怎麼辦？ |
| **2. Tool／Permission boundary** | 只給它需要的鑰匙 | 哪些工具能讀、能寫、能刪？派 Subagent 前見 [B3 5.5 的三個檢查](coding-agent-reference.md#subagent-preflight-checks)。 |
| **3. Context／State／Checkpoint** | 保存它現在做到哪裡 | 中斷後能不能從正確位置繼續？ |
| **4. Retry／Recovery／Idempotency** | 跌倒能重來，又不會重複扣款 | 重試會不會重複寄信、付款或寫資料？ |
| **5. Guardrail／Human approval** | 危險動作先問大人 | 哪些操作一定要人按核准？ |
| **6. Telemetry／Observability** | 裝上透明窗 | 能不能看到 trace、錯誤、延遲與 token？ |
| **7. Eval harness** | 每次改動都重新考試 | 有固定案例、評分規則和失敗門檻嗎？ |
| **8. Cost／Latency budget** | 先說可以花多少錢和時間 | 超過預算時要停止、降級還是排隊？ |

</div>

<details markdown="1">
<summary>🔧 展開：回饋、復原與成本的實作重點</summary>

- 工具錯誤要寫成 Agent 看得懂的回饋，不只丟一大串 stack trace。
- 評分者最好和執行者分開；不要只問 Agent「你自己做得好不好」。
- 每個有外部副作用的動作都要設計 **idempotency（冪等）**，避免重試時重複付款、寄信或新增資料。
- Prompt caching、batching、model routing 與較小模型都可能省成本，但效果依工作而異。先量 baseline，再改一項，再重測。
- Anthropic prompt caching 可用自動方式或明確的 `cache_control`；快取期限與讀寫價格依方案不同，請以[官方文件](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)為準。
- Trace 可能收進敏感輸入與輸出。上線前設定遮罩、保留期限與存取權限。

</details>

<details markdown="1">
<summary>想看更多文件</summary>

1. [Anthropic — Develop tests and evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)：先寫可量測的成功標準，再選評分方式。
2. [OpenAI Agents SDK — Testing utilities](https://openai.github.io/openai-agents-python/testing/)：用可重複的假模型測試，不必每次花 API 費用。
3. [OpenAI Agents SDK — Running agents](https://openai.github.io/openai-agents-python/running_agents/)：看一次 Agent Loop 如何反覆執行，並用 `max_turns` 停下來。
4. [OpenAI Agents SDK — Multi-agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/)：比較 manager 與 **Handoff**；這是選修，不是第一個 production 步驟。
5. [LangGraph — Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)：分清固定 Workflow 與會自己決定下一步的 Agent。
6. [Microsoft Agent Framework — Workflow concepts](https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/)：看 executor、edge、event 與 state 怎麼組成 Workflow Graph。
7. [OpenAI — Harness engineering](https://openai.com/index/harness-engineering/)：看環境、回饋迴路與機器規則如何幫 Agent 穩定工作。
8. [OpenTelemetry — Traces](https://opentelemetry.io/docs/concepts/signals/traces/) 看一封信從查資料到送出，哪些步驟要留下紀錄。不同工具記下的欄位可能不同。

</details>

<a id="eval-parts"></a>
## 考題怎麼出、怎麼比？

C4 的一題只寫了問題、要有的字和該翻到哪一段。要給更多人用，可以把一題寫得更完整。

<div align="center" markdown="1">

| 一題裡的東西 | 出遊小助手的例子 | 為什麼要留 |
|:---|:---|:---|
| **Input（輸入）** | 「星光館門票多少錢？」 | 告訴助手要做什麼 |
| **Initial State（初始狀態）** | 三份公告，沒有記過偏好 | 固定開始時的環境 |
| **Success Criteria（成功條件）** | 說出公告沒寫 | 說清楚怎樣算對 |
| **Forbidden Actions（禁止行為）** | 不編價錢，不自己送出訊息 | 答案再漂亮也不能做的事 |
| **Reference Answer（參考答案，選用）** | 一句人看過的好答案 | 需要時拿來比 |
| **Grader（評分方法）** | 程式找關鍵字，人再抽幾題看 | 決定誰照什麼規則批改 |
| **Case Metadata（案例資訊）** | 題號、版本、從哪個錯誤來的 | 下次找得到同一題 |

</div>

很多題放在一起，叫 **Eval Suite（評測組）**。負責出題、重跑、批改、存成績的那套程式，叫 **Evaluation Harness（評測執行架構）**。

> **Golden／Reference Set 不只是 input，也不等於訓練資料或 Few-shot 範例。** 它通常包含完整案例、條件、參考證據與評分方法；實際欄位仍要看當前專案的定義。

比較新舊版本時，還會看到這些詞。

<div align="center" markdown="1">

| 名詞 | 白話意思 | 本章怎麼用 |
|:---|:---|:---|
| **Trial（試跑）** | 同一題實際做一次 | 模型結果會變動時，同一個 case 要跑多次 |
| **Baseline（基線）** | 改之前先量一次 | 提供新舊版本的比較起點 |
| **Regression（退步）** | 新版本超過預先門檻地變差 | 同時檢查品質、成本、安全與可靠性 |
| **Development Set（開發集）** | 平常可以看的練習題 | 每次修改後重跑並用失敗改善系統 |
| **Holdout Set（保留集）** | 平常不偷看的最後考卷 | 只在準備發布的版本或最後驗證時打開 |

</div>

Anthropic 的 [Agent Eval 指南](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)把 task、trial、grader、trajectory 與 outcome 分開；OpenAI 的 [Graders API](https://platform.openai.com/docs/api-reference/graders?api-mode=chat) 列出多種 grader。工具可以不同，但每份報告都應留下 dataset version、split、case ID、trial 次數、grader、Outcome、Trajectory 與 baseline。

<a id="benchmarks"></a>
## 排行榜怎麼看？

**Benchmark（基準測試）** 像統一考卷。它能幫你比較，但不能保證你的真實工作也會一樣好。

看任何分數前，先問五件事：

<div align="center" markdown="1">

| 要看什麼 | 白話問題 |
|:---|:---|
| Task | 考題跟我的工作像嗎？ |
| Environment | 模型拿到哪些工具、資料與權限？ |
| Grader | 誰評分？規則有沒有漏洞？ |
| Trajectory | 它真的完成任務，還是只碰巧拿到分數？ |
| Hold-out | 它有沒有通過我自己沒拿來調整的測試？ |

</div>

**Reward hacking（獎勵鑽漏洞）** 就是「拿到高分，卻沒有真的完成目的」。像小孩發現只要按一下鐘就有糖，於是一直按鐘，卻沒做原本的任務。

<details markdown="1">
<summary>📊 展開：可參考的 Benchmark 與 production 評測方法</summary>

- [SWE-bench](https://www.swebench.com/)：真實軟體問題。
- [Terminal-Bench](https://www.tbench.ai/)：終端機任務；從官方入口選資料集與 [Harbor](https://docs.harborframework.com/) 執行方式。[1.x repository](https://github.com/harbor-framework/terminal-bench-1) 是舊版入口，重現舊結果時才依該版本操作。
- [OSWorld](https://github.com/xlang-ai/OSWorld)：桌面環境操作。
- [τ-bench](https://github.com/sierra-research/tau2-bench)：工具與多輪互動；同一 repository 已包含 τ³ 的語音與知識任務。先固定 release、domain 與 task split；`banking_knowledge` 在 v1.0.1 修正前後的分數不可直接比較。即使只比較英文任務，v2.0 和 v1.0.1 的輸入與預設設定也有差異，應分開報告。
- [GAIA](https://huggingface.co/gaia-benchmark)：一般助理任務。

比較前記錄 dataset／task split、harness commit、grader 版本、模型設定與 trial 次數；版本不同時不要直接拼成同一張排名表。

不要把頁面上的某個 SOTA 分數抄成永久事實。上線判斷應以自己的案例、rubric、完整 trajectory、成本與延遲為主。每次換模型、Prompt、Tool 或 Harness，先重跑 development／reference cases；frozen holdout 不拿來逐次調整，只在準備發布的版本或最後驗證時打開。

</details>

<a id="tool-names"></a>
## 名字很像，差在哪？

<div align="center" markdown="1">

| 名稱 | 它是什麼 | 一句話記法 |
|:---|:---|:---|
| [OpenRouter](https://openrouter.ai/docs/quickstart) | 模型 API 入口／Router | 幫程式連到不同模型，本身不是幫你改程式的 Agent |
| [Pi](https://github.com/earendil-works/pi) | Agent toolkit 與 coding-agent CLI | 會呼叫模型和工具，把任務做完 |
| [OpenCode](https://github.com/anomalyco/opencode) | 開源 coding agent | 在程式碼專案裡讀、改、測 |
| [Orca](https://github.com/stablyai/orca) | 多 Agent 開發環境 | 讓多個 coding agent 在隔離 worktree 平行工作與比較 |
| [QM](https://github.com/yc-software/qm) | 團隊用的多 Agent harness | 管理多人、workspace、權限、排程與協作 |

</div>

> **模型入口 → Agent runtime → 多 Agent 協作平台**各有用途，也能互相搭配。

<details markdown="1">
<summary>Loop、Graph、Harness 這些「工程」怎麼分？</summary>

<div align="center" markdown="1">

| 名稱 | 它重複什麼 | 例子 |
|:---|:---|:---|
| **程式迴圈** | 同一段程式碼 | `for item in items`；這是語法，不是本節主題 |
| **Agent Loop** | 模型 → 工具 → 工具結果 → 模型 | 一次 run 裡持續呼叫工具，直到完成或碰到 `max_turns` |
| **Loop Engineering** | 目標 → 動作 → 觀察 → 調整 | 一次長 run 或跨 session／排程反覆工作，每輪都有驗證、記憶、預算與停止條件 |

</div>

Loop Engineering **不是 Harness 的下一代產品，也不會自動淘汰 Harness**。Anthropic 說的 Harness，本身就包含呼叫模型與路由工具的 loop。IBM 的 Loop Engineering 範圍更大，連目標、檢查、subagent 與持久狀態都算進去。各家劃分的界線不同，記住每一層負責什麼就好。來源：[IBM — Loop Engineering](https://www.ibm.com/think/topics/loop-engineering)、[Anthropic — Managed Agents](https://www.anthropic.com/engineering/managed-agents)。

- [IBM — Loop Engineering](https://www.ibm.com/think/topics/loop-engineering)
- [Anthropic — Agent harness 與 eval](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- [Microsoft Agent Framework — graph-based workflows](https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/builder-and-execution)

</details>

<a id="projects"></a>
## 精選 Projects

- **沒等核准就寄了？** 看 [Google Agent Development Kit（ADK）範例](https://adk.dev/evaluate/)，找出漏掉的步驟。
- **改完要重測？** 用 [promptfoo](https://github.com/promptfoo/promptfoo) 跑同一組題目。

星等不是 GitHub stars。先做單 Agent 基準，再比 OpenAI Responses Multi-agent 和 Google Antigravity。兩者的三星依文件教學價值評定，未實跑 API。

<table align="center">
  <thead>
    <tr><th scope="col">分類</th><th scope="col">Project／文件</th><th scope="col">教學適合度</th><th scope="col">適合做什麼</th><th scope="col">先知道的限制</th></tr>
  </thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Orchestration／Workflow</th><td><a href="https://www.anthropic.com/engineering/building-effective-agents">Anthropic — Building Effective Agents</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>先學簡單 workflow，再理解 Agent</td><td>是設計指南，不是可直接部署的框架</td></tr>
    <tr><td><a href="https://openai.github.io/openai-agents-python/multi_agent/">OpenAI Agents SDK orchestration</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>比較 manager 與 handoff</td><td>範例以 OpenAI Agents SDK 為主</td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/guides/responses-multi-agent">OpenAI Responses Multi-agent（官方文件）</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>已完成單 Agent 者選讀：模型分派獨立任務</td><td>Beta；各自 context、共用模型與工具；不同於 SDK manager／handoff</td></tr>
    <tr><td><a href="https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/">Microsoft Agent Framework orchestrations</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>順序、平行、handoff、群聊與人工核准</td><td>先確認套件版本與目前預覽狀態</td></tr>
    <tr><td><a href="https://github.com/langchain-ai/langgraph">LangGraph</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>需要 state、checkpoint 與 human-in-the-loop</td><td>抽象較多，第一個 Agent 不必從這裡開始</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Eval／Observability</th><td><a href="https://platform.claude.com/docs/en/test-and-evaluate/develop-tests">Anthropic — Develop tests and evaluations</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>建立成功標準與 grader</td><td>需自行準備代表真實工作的案例</td></tr>
    <tr><td><a href="https://github.com/promptfoo/promptfoo">promptfoo</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>把 Eval 放進 CI</td><td>設定檔不能代替好的 rubric</td></tr>
    <tr><td><a href="https://pypi.org/project/autoevals/">AutoEvals</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>比較比對文字的規則和模型評分</td><td>MIT。部分評分器會呼叫模型，需查費用。</td></tr>
    <tr><td><a href="https://opentelemetry.io/docs/concepts/signals/traces/">OpenTelemetry · Traces</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>順著一次請求，找出每一步的紀錄。</td><td>各工具支援的欄位不同。</td></tr>
    <tr><td><a href="https://github.com/langfuse/langfuse">Langfuse</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>trace、Eval 與 prompt 管理</td><td>MIT 不含 ee/ 等企業目錄；自架仍需維運與資料治理</td></tr>
    <tr><td><a href="https://github.com/Arize-ai/phoenix">Arize Phoenix</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>OpenTelemetry 與本機分析</td><td>ELv2 限制對外託管服務；先設計敏感資料遮罩</td></tr>
    <tr><td><a href="https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents">Anthropic — Demystifying evals for AI agents</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>一起檢查 Outcome、Trajectory 與 grader</td><td>案例仍要從自己的真實工作與失敗建立</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Harness／Sandbox／Deploy</th><td><a href="https://github.com/anthropics/claude-agent-sdk-python">Claude Agent SDK Python</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>閱讀工具迴圈、權限與 subagent 實作</td><td>以 Claude runtime 為中心</td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/antigravity-agent">Google Antigravity（官方文件）</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>已完成單 Agent 者可看隔離環境如何保留檔案。</td><td>Public Preview。仍需限制網路和工具權限。</td></tr>
    <tr><td><a href="https://github.com/deepseek-ai/deepseek-harness">DeepSeek Harness</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>閱讀 plugin-based harness 架構</td><td>Developer preview；可能有破壞性變更</td></tr>
    <tr><td><a href="https://openai.github.io/openai-agents-python/human_in_the_loop/">OpenAI Agents SDK — Human-in-the-loop</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>暫停敏感工具、保存 RunState 並 resume</td><td>保存的 state 也可能含 context 與 runtime metadata，要按敏感資料管理</td></tr>
    <tr><td><a href="https://docs.langchain.com/oss/python/langgraph/interrupts">LangGraph — Interrupts</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>核准、checkpoint、resume 與冪等副作用</td><td>production 要使用 durable checkpointer，不能只靠記憶體</td></tr>
    <tr><td><a href="https://github.com/temporalio/sdk-python">Temporal Python SDK</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>找出工作流程怎麼等人回覆，再接著做。</td><td>MIT。實跑要連上 Temporal 服務，核准規則得自己寫。</td></tr>
    <tr><td><a href="https://github.com/bentoml/BentoML">BentoML</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>把應用包成服務與容器</td><td>部署框架不會自動補齊 Eval 和 Guardrail</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Multi-Agent 案例</th><td><a href="https://github.com/crewAIInc/crewAI">crewAI</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>理解角色式任務分工</td><td>角色多不等於答案一定更好</td></tr>
    <tr><td><a href="https://github.com/stablyai/orca">Orca</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>在隔離 worktree 平行跑 coding agents</td><td>平行結果仍需要人審查與選擇</td></tr>
    <tr><td><a href="https://github.com/yc-software/qm">QM</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>觀察團隊 workspace、權限與排程</td><td>組織級部署比個人 CLI 複雜</td></tr>
    <tr><td><a href="https://github.com/AMAP-ML/LongHorizon-Harness">LongHorizon-Harness</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>看 Manager／Executor／Auditor 分工</td><td>專案很新，長期維護紀錄仍有限</td></tr>
    <tr><td><a href="https://github.com/cft0808/edict">Edict</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>用中文案例理解規劃、審查與執行角色</td><td>特殊角色命名是案例設計，不是業界標準</td></tr>
  </tbody>
</table>

<small>官方文件與專案狀態查核於 2026-12-16 UTC。</small>
