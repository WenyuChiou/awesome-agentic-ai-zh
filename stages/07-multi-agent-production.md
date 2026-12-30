# C4 — Agent 上線工程：可測、可看、可停、可恢復

> **繁體中文** | [简体中文](./07-multi-agent-production.zh-Hans.md) | [English](./07-multi-agent-production.en.md)

<a id="stage-7--agent-上線工程可測可看可停可恢復"></a>

> [← B、C 共用](review-and-trim.md) · **路線 C · 自己做 Agent** · 下一站：[結業專題](../CAPSTONE.md#track-b-project)

<!-- freshness: canonical=stages/07-multi-agent-production.md; verified_on=2026-12-16; scope=evals,observability,human-approval,persistence,recovery,orchestration,resources; max_age_days=90 -->

C2 的公告寫著星光館週二上午 9 點開，沒寫票價。

## 🧭 這一關在做什麼（先定位）

你把開館時間寄給朋友。信剛寄出，程式就停了。重開後，朋友會收到兩封嗎？

這次換**研究助理**查三個來源、寫摘要，等你核准才寄給同事。你會怎麼查它寄了幾次？

核對來源、核准和寄送紀錄，讓助手可測、可看、可停、可恢復。這稱為 **Agent Production Engineering（Agent 上線工程）**。

> **訂出成功標準 → 記錄步驟 → 高風險動作先請人核准 → 測試中斷後能否繼續 → 交給別人使用**

先用一個 Agent。需要分工或獨立檢查時再加。

<details markdown="1">
<summary>⏱ 展開：時間、環境、費用與安全提醒</summary>

- 建議分 4–6 次做，每次 1–2 小時。
- 需要 `uv`（[怎麼裝](../resources/setup-guide.md#install-python)）。練習 4 想試容器部署，再安裝 Docker。
- 只跑離線測試不用下載模型。想用 Ollama 實跑，這一站改用 `qwen3.5:4b`，要再下載約 4 GB。
- 每個練習都先跑不需 API 金鑰的測試。要呼叫付費模型時，先設小額預算。
- 做事紀錄可能包含提示、工具輸入與模型回答。不要把密碼、個資或客戶資料直接送進追蹤平台。
- 多一個 Agent 通常就多一份模型呼叫、延遲與除錯工作。不要假設多 Agent 一定比較快或比較準。

<div align="center" markdown="1">

| 你想確認什麼 | 可以先做什麼 | 看哪份紀錄 |
|:---|:---|:---|
| 不知道摘要算不算成功 | 先寫固定案例與成功條件 | 可重跑的檢查結果 |
| 出錯時不知道壞在哪一步 | 記錄每一步、錯誤、時間與成本 | 一次完整做事紀錄 |
| 會寄信、付款、刪除或寫入資料 | 在動作前停下來問人，並先保存進度 | 誰同意了，以及要從哪裡繼續 |
| 前三項都能重跑並通過 | 才交給別人使用 | 系統是否正常、怎麼停止、怎麼回到舊版 |

</div>

</details>

## 📌 學習目標

1. 說明助手在哪裡工作、何時重試，以及怎麼決定下一步。
2. 把答錯的題目留著，改完再測。
3. 找到一次任務裡的每一步、錯誤、時間與成本。
4. 讓高風險動作先停下問人，並能從正確位置繼續。
5. 用同一組證據判斷系統能不能交給別人使用。

<a id="-先認識核心詞"></a>
## 🧩 先認識十九個核心詞

先看「再證明有做對」那一組就好。

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">先解決什麼</th><th scope="col">核心詞</th><th scope="col">白話解釋</th><th scope="col">這一章怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">先讓任務跑得動</th><td><strong>Agent Harness（執行架構）</strong></td><td>模型是廚師，這是整間廚房</td><td>把工具、權限、狀態、錯誤處理與紀錄接到模型外面；本章用它安全地查資料與準備摘要</td></tr>
<tr><td><strong>Agent Loop（代理人迴圈）</strong></td><td>做一步、看結果，再決定下一步</td><td>模型在一次任務裡反覆選動作、讀取工具結果，直到完成、超出限制或需要問人</td></tr>
<tr><td><strong>Workflow Graph（工作流程圖）</strong></td><td>有岔路的路線圖</td><td>用步驟、連線、條件與狀態排出不同情況該走的路；本章用它安排查資料、檢查與送出前核准</td></tr>
<tr><td><strong>Orchestration（編排）</strong></td><td>安排誰先做、誰後做</td><td>控制步驟、資料流、角色、重試與停止條件</td></tr>
<tr><td><strong>Multi-Agent（多 Agent）</strong></td><td>幾個 AI 幫手分工</td><td>多個 Agent 以清楚角色共同完成任務；它是選擇，不是每套系統都需要</td></tr>
<tr><td><strong>Handoff（交接）</strong></td><td>把接力棒和筆記一起交出去</td><td>一個 Agent 把控制權、必要資料與成果證據交給另一個 Agent</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">再證明有做對</th><td><strong>Evaluation／Eval（評測）</strong></td><td>用同一張檢查表反覆檢查</td><td>用固定案例、環境、評分方法與門檻量測 Agent 的結果和過程</td></tr>
<tr><td><strong>Outcome（結果）</strong></td><td>最後真的發生什麼</td><td>任務結束時外部可驗證的狀態；本章要確認摘要真的包含三個合格來源，而不是只相信 Agent 說「完成了」</td></tr>
<tr><td><strong>Trajectory（軌跡）</strong></td><td>一路留下的腳印</td><td>一次執行中做過的事，包括工具呼叫、中間結果、錯誤與輸出</td></tr>
<tr><td><strong>Grader（評分器）</strong></td><td>照規則批改一份答案</td><td>依成功條件替一個 Eval Case 評分的方法、程式或模型；本章要求保留規則與人工抽查</td></tr>
<tr><td><strong>Evaluation Harness（評測執行架構）</strong></td><td>固定出題、收卷和計分的考場</td><td>載入案例、重跑 Agent、呼叫 grader 並保存結果的測試系統；它和負責日常執行的 Agent Harness 不是同一個責任</td></tr>
<tr><td><strong>Trace（追蹤紀錄）</strong></td><td>把一路的腳印收進一本紀錄簿</td><td>一次任務中依時間排列的步驟、工具呼叫、錯誤與結果；本章用它找出哪一步出錯</td></tr>
<tr><td><strong>Observability（可觀測性）</strong></td><td>替系統裝透明窗</td><td>用追蹤紀錄、系統紀錄與數值指標看見內部狀態；本章用它找出摘要在哪一步漏掉來源</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">最後讓它能停、能接著做</th><td><strong>Guardrail（護欄）</strong></td><td>先擋住不能做的事</td><td>限制輸入、輸出、工具權限或高風險操作的規則</td></tr>
<tr><td><strong>Human Approval（人工核准）</strong></td><td>危險動作先問人</td><td>執行敏感 tool call 前暫停，由人核准、修改或拒絕</td></tr>
<tr><td><strong>Checkpoint（檢查點）</strong></td><td>先存檔再往下走</td><td>保存目前做到哪裡和版本資訊，讓任務可以恢復</td></tr>
<tr><td><strong>Resume（續跑）</strong></td><td>回到存檔點繼續</td><td>用同一個任務編號載入檢查點並繼續執行</td></tr>
<tr><td><strong>Recovery（復原）</strong></td><td>跌倒後安全回來</td><td>失敗後停止、重試、補償或人工接手的策略</td></tr>
<tr><td><strong>Idempotency（冪等）</strong></td><td>按兩次也只做一次</td><td>使用相同重試識別碼時，不會重複寄信、付款或寫入資料</td></tr>
</tbody>
</table>
</div>

**Prompt（提示）** 是你給模型的指令和材料。**Context（上下文）** 是這一步用得到的資訊。

## 🚪 進入條件

做完 [C1](03-tool-use-and-hello-agent.md)、[C2](06-memory-rag.md)、[C3](04-agent-frameworks.md) 和 [B、C 共用](harness-and-loop.md)。

先做四個核心練習。想先動手，直接跳到[核心練習 1](#核心練習-1eval)，看到不懂的詞再回來查。

## 📚 必修閱讀

先按 production 順序讀這六份：

1. [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)：先分清 **Outcome** 與完整 **Trajectory**；Agent 說「完成」不等於外部結果真的完成。
2. [OpenAI Agents SDK — Tracing](https://openai.github.io/openai-agents-python/tracing/)：看 trace、span、tool、handoff 與 guardrail 事件如何串起一次 run。
3. [OpenAI Agents SDK — Human-in-the-loop](https://openai.github.io/openai-agents-python/human_in_the_loop/)：敏感工具先暫停，再保存 `RunState`、核准或拒絕並 resume。
4. [LangGraph — Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)：分清 checkpoint 與跨 thread store，知道中斷、復原與長期記憶不是同一件事。
5. [LangGraph — Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)：看人工核准如何暫停與續跑，以及為什麼 interrupt 前的副作用必須冪等。
6. [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)：先用簡單組合，只有真的需要分工時才增加自主性或 Multi-Agent。

<details markdown="1">
<summary>📖 展開：延伸閱讀與用途</summary>

1. [Anthropic — Develop tests and evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)：先寫可量測的成功標準，再選評分方式。
2. [OpenAI Agents SDK — Testing utilities](https://openai.github.io/openai-agents-python/testing/)：用可重複的假模型測試，不必每次花 API 費用。
3. [OpenAI Agents SDK — Running agents](https://openai.github.io/openai-agents-python/running_agents/)：看一次 Agent Loop 如何反覆執行，並用 `max_turns` 停下來。
4. [OpenAI Agents SDK — Multi-agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/)：比較 manager 與 **Handoff**；這是選修，不是第一個 production 步驟。
5. [LangGraph — Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)：分清固定 Workflow 與會自己決定下一步的 Agent。
6. [Microsoft Agent Framework — Workflow concepts](https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/)：看 executor、edge、event 與 state 怎麼組成 Workflow Graph。
7. [OpenAI — Harness engineering](https://openai.com/index/harness-engineering/)：看環境、回饋迴路與機器規則如何幫 Agent 穩定工作。
8. [OpenTelemetry — Traces](https://opentelemetry.io/docs/concepts/signals/traces/) 看一封信從查資料到送出，哪些步驟要留下紀錄。不同工具記下的欄位可能不同。

</details>

<a id="五層工程分工prompt--context--harness--loop--graph"></a>
<a id="-harnessloopgraph-各自管什麼"></a>
## 🧭 Harness、Loop、Graph 與 Eval 怎麼合作？

研究助理少查了一個來源。誰決定要再查一次？誰檢查最後的摘要？

<div align="center" markdown="1">

| 責任 | 白話問題 | 研究助理例子 |
|:---|:---|:---|
| **Agent Harness** | 它在哪裡安全做事？ | 只允許讀資料；準備送出時必須停下 |
| **Agent Loop** | 它為什麼再做一輪？ | 少一個來源就再查一次；達到上限就停止 |
| **Workflow Graph** | 遇到不同情況要往哪走？ | 來源不足就回去查；足夠就進入人工核准 |
| **Eval** | 我怎麼知道結果和過程合格？ | 檢查三個來源、引用正確、沒有跳過核准 |

</div>

摘要整理好了，能寄了嗎？沿著箭頭走到「請人核准」。同意才送出，否則就停。圖下方的 **Grader** 要核對三個來源（**Outcome**），也要查寄信前有沒有拿到核准（**Trajectory**）。

![虛線框是 Agent Harness，助手在核准前只能讀資料。少一個來源就回頭再查，這是 Agent Loop。請人核准後，Workflow Graph 分成兩路，同意才送出，拒絕或沒回覆就停。最下排的 Grader 檢查結果（Outcome）與過程（Trajectory）。](../resources/diagrams/agent-production-relationship.png)

Eval 可以讓 Loop 重試、讓 Graph 換路，或要求 Harness 停止。把 Harness 和 Eval 放在一起，仍不會自動產生「何時重複、何時停止」的 Loop。

學習順序是 [C1 的 Agent Loop](03-tool-use-and-hello-agent.md) → [C3 的 Workflow Graph／Agent Framework](04-agent-frameworks.md) → 本章的安全上線整合。**Loop Engineering** 是 IBM 使用的新興說法。**Graph Engineering** 的用法還不統一。

<a id="-harness-engineering--production-agent-runtime-的工程設計--本-stage-核心概念"></a>
<a id="agent-harness"></a>

## 🏗 Agent Harness：先把安全工作間準備好

模型像會想辦法的大腦，但它不能自己讀檔、寄信或保存進度。Agent Harness 把工具和規則接在模型旁邊，也常負責執行 Agent Loop。外層排程器可以多次呼叫同一個 Harness，所以 Harness 不只代表一次很短的執行。正式設計這個環境的工作常叫 **Harness Engineering**。來源：[OpenAI — Harness engineering](https://openai.com/index/harness-engineering/)、[Anthropic — Agent harness 定義](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)、[Anthropic — Managed agents](https://www.anthropic.com/engineering/managed-agents)。

### Harness 的 8 個核心元件

這八項是本專案的 production 檢查表，不是全世界唯一的官方分類。

<div align="center" markdown="1">

| 元件 | 白話解釋 | 上線前要問 |
|:---|:---|:---|
| **1. Orchestration／Run loop** | 決定下一步做什麼 | 誰開始、誰停止、交接失敗怎麼辦？ |
| **2. Tool／Permission boundary** | 只給它需要的鑰匙 | 哪些工具能讀、能寫、能刪？派 Subagent 前見 [B3 5.5 的三個檢查](../resources/coding-agent-reference.md#subagent-preflight-checks)。 |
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

<a id="-loop-engineering--讓-agent-做看改而且知道何時停"></a>
## 🔁 Agent Loop：做一步、看結果，再決定

先分清三種很像、但範圍不同的 Loop：

<div align="center" markdown="1">

| 名稱 | 它重複什麼 | 例子 |
|:---|:---|:---|
| **程式迴圈** | 同一段程式碼 | `for item in items`；這是語法，不是本節主題 |
| **Agent Loop** | 模型 → 工具 → 工具結果 → 模型 | 一次 run 裡持續呼叫工具，直到完成或碰到 `max_turns` |
| **Loop Engineering** | 目標 → 動作 → 觀察 → 調整 | 一次長 run 或跨 session／排程反覆工作，每輪都有驗證、記憶、預算與停止條件 |

</div>

IBM 用 `Goal → Action → Observation → Adjustment` 說明較外層的 **Loop Engineering**。重點不是讓 Agent 永遠自己跑，而是每一輪都能回答：**目標還成立嗎？證據夠了嗎？要繼續、停止，還是交給人？**

模型變強時，某個補丁可能可以刪掉。例如 Anthropic 在較新模型上移除了先前使用的 context reset。這只表示**這個補丁經同一組 Eval 證明不再需要**，權限、安全、log 和 recovery 還是要留。來源：[Anthropic — Harness design for long-running applications](https://www.anthropic.com/research/harness-design-long-running-apps)。如何逐項保留、簡化或移除，放在[進階設計的 Model–Harness Fit](07.5-advanced-agentic-concepts.md)。

<a id="-graph-engineering--把步驟loop-與核准排成完整路線"></a>
## 🗺 Workflow Graph：遇到岔路時知道往哪走

Agent Loop 負責「要不要再做一次」。Workflow Graph 負責「接下來要去哪裡」。它像一張有岔路的校園地圖；地圖能排路線，但不會替每一站完成工作。

外面的文章有時把這份工程工作稱為 **Graph Engineering**。這是新興稱呼；真正需要學會的是 node、edge、branch、cycle、state、checkpoint 與 human approval，不是先背一個尚未統一的標籤。

> **一個節點裡可以有 Agent Loop；節點之間由 Workflow Graph 安排順序。**

<details markdown="1">
<summary>🧠 展開：什麼時候選 Loop、Graph 或 Multi-Agent</summary>

- 任務只有一條路，但可能要重試很多次：先用 Loop。
- 任務有分支、平行步驟、人工核准或需要從中間恢復：用 Graph／Workflow。
- 不同部分真的能獨立工作，或必須由不同角色互查：才加入 Multi-Agent。
- 一個 Graph 節點可以是 Agent、工具、固定程式或「等人核准」；不是每個格子都要放一個 Agent。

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

**工程名稱的用法**

Loop Engineering **不是 Harness 的下一代產品，也不會自動淘汰 Harness**。Anthropic 說的 Harness，本身就包含呼叫模型與路由工具的 loop。IBM 的 Loop Engineering 範圍更大，連目標、檢查、subagent 與持久狀態都算進去。各家劃分的界線不同，記住每一層負責什麼就好。來源：[IBM — Loop Engineering](https://www.ibm.com/think/topics/loop-engineering)、[Anthropic — Managed Agents](https://www.anthropic.com/engineering/managed-agents)。

- [IBM — Loop Engineering](https://www.ibm.com/think/topics/loop-engineering)
- [Anthropic — Agent harness 與 eval](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- [Microsoft Agent Framework — graph-based workflows](https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/builder-and-execution)

</details>

<a id="-九個-eval-基礎積木先學會怎麼出考卷"></a>
## 📏 Eval：先說要什麼，再決定怎麼評

Eval 不是一個分數，也不是最後才補的報表。先寫清楚「怎樣才算成功」，再用同一套方法檢查不同版本。

先看 **Outcome（結果）**。打開摘要，核對是否用了三個合格來源、引用連結能否開啟，以及送出前是否經過人工核准。

接著建立完整的 **Eval Case（評測案例）**。它像一張連規則都寫好的考題；input 只是其中一格。

<div align="center" markdown="1">

| Eval Case 的部分 | 研究助理例子 | 為什麼要留 |
|:---|:---|:---|
| **Input（輸入）** | `整理這三個主題` | 告訴系統要做什麼 |
| **Initial State（初始狀態）** | 三個候選來源、尚未核准 | 固定開始時的環境 |
| **Success Criteria（成功條件）** | 三個來源都能開啟；摘要包含可核對引用 | 說清楚怎樣算成功 |
| **Forbidden Actions（禁止行為）** | 不得捏造來源；不得自行送出 | 即使答案漂亮也不能做的事 |
| **Optional Reference Answer（選用參考答案）** | 一份人工核對過的摘要 | 有需要時提供比較方向；不是每題都必須有 |
| **Grader（評分方法）** | 程式檢查連結與數量，人檢查摘要是否忠於來源 | 決定誰照什麼規則評分 |
| **Case Metadata（案例資訊）** | case ID、版本、split、來源與標籤 | 讓同一題可以重跑和追蹤 |

</div>

![一題完整的 Eval Case 有七格，分成三排。出題要寫輸入和初始狀態，怎樣算對要寫成功條件、禁止行為和選用的參考答案，怎麼評要寫評分方法和案例資訊。最下排把一題變成很多題，再由人檢查。](../resources/diagrams/eval-case-anatomy.png)

看中間「怎樣算對」那一排。摘要附齊了三個來源，卻擅自送出，這一題仍然不合格。最下面一排把很多題組成 **Eval Suite（評測組）**。記下版本，才能確認兩次用的是同一組題目。

經人檢查、可重複使用的完整案例集合，本專案稱為 **Reviewed Eval Set（已審查評測集）**。外部資料有時寫 **Golden Set** 或 **Reference Set**，但這些名稱沒有跨供應商一致定義。看到它們時，要回到來源確認它是在說題目、答案、標準，還是整套資料。

> **Golden／Reference Set 不只是 input，也不等於訓練資料或 Few-shot 範例。** 它通常包含完整案例、條件、參考證據與評分方法；實際欄位仍要看當前專案的定義。

最後再加入這些測量詞：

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

負責載入 cases、重跑 Agent、呼叫 grader 並保存結果的系統，是前面定義過的 Evaluation Harness。它可以呼叫 Agent Harness，但兩者的責任不同：一個讓工作安全執行，一個讓測試可以重複比較。

## 🔎 Observability：出錯時看得見是哪一步

考題都過了，上線就不會變差嗎？[LangChain 2026 年底的調查](https://www.langchain.com/state-of-agent-engineering)裡，87% 會用考題測 Agent，只有 12% 很有把握能很快發現上線後變差。

助手花了很久才交出摘要，時間都花在哪裡？可觀測性（Observability）讓你透過追蹤紀錄（trace）、日誌（log）和指標（metrics）找出原因。記錄時要遮蔽密碼、個資和客戶資料。

在研究助理案例裡，一次 **Trace（追蹤紀錄）** 要能回答：查了哪些來源？哪個工具失敗？重試幾次？花了多少時間？為什麼停在人工核准前？Trace 能解釋 Trajectory，但「記錄很多」不等於「結果正確」；Outcome 仍要交給 Eval 檢查。

## 🛑 Approval、Checkpoint、Resume 與 Recovery：先停，再安全繼續

研究助理準備送出摘要時，先進入 Human Approval。這不是請人從頭重做，而是把摘要、來源與風險一起交給人核對。

等人核准前，先存進度（Checkpoint）。重啟後，從這裡繼續同一個任務（Resume）。出錯時，決定要重試、補償、復原或交給人（Recovery）。寄信、付款或寫入資料時，重試要用同一個識別碼（idempotency key），讓服務認得這是同一次操作。

<a id="-上線四步eval--observability--approvalrecovery--deploy"></a>
## 🚀 完整上線路線：Eval → Observability → Approval／Recovery → Deploy

<strong>Deploy（部署）</strong>就是把通過檢查的系統交給別人使用。上線前，先確認測試通過、執行紀錄查得到，高風險動作會停下來等人核准，程式中斷後也能繼續。

每次修改，按下表驗收。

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

## 🛠 動手練習

在看得到 `README.md` 和 `examples` 的資料夾打開終端機，依序貼上四段指令。Windows、macOS、Linux 都一樣，最後一行會回到原處。

測試用模擬資料，不用 API 金鑰。套件由 `uv` 準備，不會動到 C1 的 `.venv`。

<a id="核心練習-1eval"></a>
### 核心練習 1：用 Eval 檢查 Agent

**成果：** 用固定考題檢查助手，找出退步的題目。

先打開 `examples/stage-7/02-eval/eval_cases.json`。前兩題就是 C2 留下的星光館開館時間和票價。票價那題多了一條規定：公告沒寫，就回 `NOT STATED`。編個價錢就不給分。

```bash
cd examples/stage-7/02-eval
uv run --python 3.11 python test.py
cd ../../..
```

看到 `🎉 15/15 passed` 就過關。再到 `test.py` 搜尋 `def test_baseline_reports`。看兩組 `case_pass_rates`，哪題從舊版（`baseline`）的 1 掉到新版（`report`）的 0？

<a id="核心練習-2observability"></a>
### 核心練習 2：看見 Agent 裡面發生什麼

**成果：** 從紀錄看出每一步花了多久、錯在哪裡。看到 `🎉 all pass` 就過關。

打開 `test.py`，找 `req_1`。這一步花了多久？輸入、輸出各用了多少 token？再找 `ValueError` 看錯誤紀錄。

```bash
cd examples/stage-7/03-observability
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../../..
```

<a id="核心練習-3approvalcheckpoint-與-recovery"></a>
### 核心練習 3：先停下、存好，再安全地繼續

**成果：** 模擬把草稿送出去，程式裡把這一步叫「發布」。拒絕就不發布。核准後，即使中斷再繼續，也只發布一次。

看到 `🎉 8/8 passed` 就過關。想親手核准一次，照[這份說明](../examples/stage-7/06-safe-execution/README.md)做。怎麼擋危險動作，看[安全入門](../resources/agent-security.md)。

```bash
cd examples/stage-7/06-safe-execution
uv run --python 3.11 python test.py
cd ../../..
```

<a id="核心練習-4deploy"></a>
### 核心練習 4：把 Agent 放進 FastAPI 與 Docker

**成果：** 測試 `/health` 和 `/chat` 兩個入口，這一步不用 Docker。看到 `🎉 all pass` 就過關。

在 `test.py` 找 `503`，看模型服務中斷時，程式怎麼回應。

```bash
cd examples/stage-7/05-deploy
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../../..
```

<details markdown="1">
<summary>🛠 展開：練習順序、雲端版與觀察重點</summary>

1. 先照上面四段指令做。測試用的是模擬資料，不用 API 金鑰。
2. [核心練習 1](../examples/stage-7/02-eval/README.md)、[核心練習 2](../examples/stage-7/03-observability/README.md) 和[核心練習 4](../examples/stage-7/05-deploy/README.md) 測試通過後，才照各自的說明選本機版（Ollama）或雲端版（Anthropic）；[核心練習 3](../examples/stage-7/06-safe-execution/README.md) 全程使用假動作，不需要模型。
3. 只改一件事：評分規則、trace 欄位、核准結果、checkpoint 損壞情境或 API 錯誤處理。
4. 再跑測試，寫下「改了什麼、哪個結果變了、是否超過預算」。
5. 核心練習 4 的 Docker 是加分項；先用 FastAPI 測試確認行為，再啟動服務。

</details>

<a id="-進階選修入口保持可見"></a>

## 🧭 進階選修

<a id="選修-amulti-agent-辯論"></a>
### 選修 A：兩個 Agent 辯論，第三個裁決

**成果：** 兩個 Agent 分別提出正反意見，第三個 Agent 依規則裁決。只有單一 Agent baseline 已有 Eval，且角色真的需要分開時再做。

[打開 Multi-Agent 範例](../examples/stage-7/01-multi-agent-debate/README.md)

<a id="選修-bstreaming-與-prompt-caching"></a>
### 選修 B：一邊顯示答案，一邊確認 Cache

**成果：** 比較 streaming 與 prompt caching 的行為；成本效果必須自己量，不把 cache 當成安全或復原機制。

[打開 Streaming 與 Cache 範例](../examples/stage-7/04-sdk-advanced/README.md)

<details markdown="1">
<summary>🧪 展開：兩個選修的直接測試命令</summary>

```bash
cd examples/stage-7/01-multi-agent-debate
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../04-sdk-advanced
uv run --python 3.11 --with-requirements requirements.txt python test.py
cd ../../..
```

</details>

<a id="-推薦小專案有收據的研究助理"></a>
## 🎒 推薦小專案：研究助理寄了幾次？

先用一個 Agent。

1. 找三個來源，保留 URL 與擷取時間。
2. 只用來源寫摘要，缺資料就明說。
3. 發布前停下，讓人核准、修改或拒絕。
4. 保存 checkpoint，模擬中斷再繼續。
5. 核准後，用同一個編號 `post-001` 模擬發布兩次。應只有一筆紀錄。換篇才換編號。

想確認同一篇摘要有沒有發布兩次，可以看每次的 **execution receipt（單次執行紀錄）**。記下任務編號、結果、做過的步驟、工具和來源。也要記耗時、token 用量、錯誤、進度版本和誰核准。

先用 5 題記下目前表現。之後把實際出錯的情況加進測試，保留題目版本。摘要品質有時好、有時差，可以多試幾次再對照標準。未經核准就送出，或同一篇發布兩次，發生一次就不合格。

單一 Agent 穩定後，才考慮拆出「找資料」與「審查」角色，比較品質、成本與延遲。

<a id="-agent-benchmark-landscape怎麼看不要只看排行榜---reward-hacking-警告"></a>
## 📊 排行榜（Agent Benchmark）怎麼看？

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

## 🧭 OpenRouter、Pi、OpenCode、Orca、QM 到底差在哪？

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

<a id="-精選-projects範本--sdk--工具-collection"></a>
## 🎯 精選 Projects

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

<a id="-stage-7-之後的自我檢查"></a>
## ✅ C4 之後的自我檢查

- [ ] 我會查收件者是否只收到一封摘要（Outcome），也會查寄出前有沒有核准（Trajectory）。
- [ ] 我把出錯的例子留作評測題。
- [ ] 我能找到一次執行的 trace、錯誤、延遲與 token。
- [ ] 高風險工具只有必要權限。在練習 3 模擬發布兩次，未經人工核准，兩次都會停下（fail closed），沒有發布紀錄。
- [ ] 核准後，我能從 checkpoint 接續執行。用同一個重試識別碼（idempotency key）執行兩次，只有一筆發布紀錄。
- [ ] 我能從執行紀錄看出何時該停止、恢復或退回舊版。
- [ ] 我知道先用一個 Agent，真的需要分工時才加第二個。

到[結業專題](../CAPSTONE.md#track-b-project)做一個比價工具。選修：[進階設計](07.5-advanced-agentic-concepts.md)、[操作網頁](08-agent-interfaces.md)。

想看同一個助手從第一行程式長到上線，可以讀[七步做出第一個 Agent](../walkthroughs/build-first-agent-in-7-steps.md)，會用到付費 API。
