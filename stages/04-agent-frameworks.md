# C3 — 排流程：Workflow Graph 與 Agent 框架

> **繁體中文** | [简体中文](./04-agent-frameworks.zh-Hans.md) | [English](./04-agent-frameworks.en.md)

<a id="stage-4--workflow-graph-與-agent-框架"></a>

> [← C2 記憶與 RAG](06-memory-rag.md) · **路線 C · 自己建一套流程** · [下一站：B、C 共用](harness-and-loop.md)

在 C1，助手會查台北的氣溫。在 C2，它會查景點的開館時間。現在把兩件事接起來，請它寫一篇台北旅遊簡介。

假設景點的地址查到了，開放時間卻還沒查到。助手該繼續找，還是可以動筆了？寫完後，誰能決定要不要發布？

先把步驟畫出來。助手可以判斷還缺什麼資料，程式則要等你同意才能發布。

<!-- freshness: canonical=stages/04-agent-frameworks.md; verified_on=2026-12-16; scope=frameworks,releases,maintenance,licenses,security; max_age_days=90 -->

## 📌 學習目標

- 畫出查資料、寫草稿和等人確認的順序。
- 判斷哪些步驟用幾行程式就夠，何時值得用 **框架**。
- 用五個練習比較 LangGraph、CrewAI、Smolagents 和 Pydantic AI 的做法。
- 說明何時需要分工、怎麼交接，以及中斷後如何繼續。

## 🧩 先認識八個核心詞

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">先處理什麼</th><th scope="col" width="232" nowrap="nowrap">核心詞</th><th scope="col" nowrap="nowrap">用白話怎麼說</th><th scope="col" nowrap="nowrap">本章用法與注意事項</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">先畫路線</th><td><strong>Workflow（工作流程）／Workflow Graph（工作流程圖）</strong></td><td>工作流程是做事的順序，畫出來就是流程圖。</td><td>查資料、寫台北旅遊簡介、暫停等你確認，每一步都是<strong>節點（node）</strong>。<strong>連線（edge）</strong>指向下一步。</td></tr>
<tr><td><strong>Framework（框架）</strong></td><td>現成的工具箱。</td><td>用它把查資料和寫草稿接起來，還能保存進度。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">誰來做</th><td><strong>Agent（代理人）</strong></td><td>能按目標決定下一步的助手。</td><td>它可以判斷要不要再查，能不能發布由程式把關。</td></tr>
<tr><td><strong>Orchestration（編排）</strong></td><td>像編輯分派工作。</td><td>安排誰查資料、誰寫稿、交接哪些資料，出錯時從哪一步繼續。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">怎麼接著做</th><td><strong>State（狀態）</strong></td><td>這次工作的筆記。</td><td>記下查到的資料、目前的草稿和你的決定。</td></tr>
<tr><td><strong>Checkpoint（檢查點）</strong></td><td>把筆記存成一份進度紀錄。</td><td>寫完草稿先存起來，等你確認後就能接著做。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">交給誰</th><td><strong>Handoff（交接）</strong></td><td>把工作交給另一個助手。</td><td>交給寫稿助手時，只給它需要的資料和權限。</td></tr>
<tr><td><strong>Human-in-the-loop（HITL，人在迴圈中）</strong></td><td>重要決定留給人。</td><td>發布前一定要停下來問你。你沒同意，就不能發布。</td></tr>
</tbody>
</table>
</div>

<a id="-先分清loopframework-與-graph"></a>
## 🧭 先分清：Loop、Graph 與 Framework

<div align="center" class="reader-table-picker" markdown="1">

| 名稱 | 要回答的問題 | 拿台北簡介來試 |
|:---|:---|:---|
| **Agent Loop** | 還需要查嗎？ | 查一次、看結果，再決定要不要繼續 |
| **Workflow Graph** | 接下來往哪走？ | 看目前的狀態（state）選分支（branch）。資料夠就寫稿，缺資料就先查 |
| **Agent Framework** | 有哪些現成工具能用？ | 用框架保存草稿和進度 |
| **Loop Engineering** | 試幾次就該停？ | 查不到就停，說明缺了什麼 |
| **Production orchestration（上線編排）** | 交給別人用前，還要做什麼？ | C4 會教你設預算、檢查結果、監看每一步，發布前要有人同意。斷線後要能復原，確認同一篇不會發兩次。 |

</div>

C1 的一次來回是 `model → tool call → execute → tool result → model`。流程圖裡的「查資料」就可以包含這段迴圈。

先從一個 Agent 開始。需要多個助手分工（**Multi-Agent**）時，再設計交接。你也可能看到 **Graph Engineering** 這個說法，各家用法不同。

## 🗺️ 先看一張選擇地圖

![四格選擇圖。左右兩欄分別由程式或 Agent 決定下一步。上排是一個流程或助手，下排分成多個角色或助手。](../resources/diagrams/agent-framework-choice-map.png)

寫台北簡介時，固定先查資料、再寫稿，就選左上角的單一流程。讓助手讀完資料後自己決定要不要再查，就選右上角的單一 Agent。需要分工時，再看下排。

## 🚪 進入條件

- 做完 [C1](03-tool-use-and-hello-agent.md) 練習 1–3，能說明為什麼一次查得到、另一次被擋下。
- 做完 [C2](06-memory-rag.md)，知道公告要重新查，偏好可以記住。

第一題用不到 `async` 和 `await`，等程式需要一邊等資料、一邊做別的事再學。

<details markdown="1">
<summary>⏱ 展開時間、環境與預算</summary>

- 建議時間：`2–3 週`，約 `10–15 小時`。不用一次看完 19 個專案。
- 用 Python `3.11` 執行範例。不同練習需要的套件版本可能衝突，每題都在自己的資料夾建立獨立環境。練習 1 用的 CrewAI 版本範圍是 `>=1.15,<2.0`。
- Path A：Ollama 練習不收 API 費；你的硬體、電力與下載時間仍有成本。
- Path B 用 Claude Haiku 4.5 比較。每次請求的標準費用是 `輸入 tokens ÷ 1,000,000 × $1 + 輸出 tokens ÷ 1,000,000 × $5`。一題可能送出多次請求。把五題的所有請求加總，就能估算全章費用。

</details>

## 📚 必修閱讀

先看第 1 篇，想想台北簡介的哪一步需要模型判斷。讀過第 2、3 篇後，第 4 項挑一份入門指南就好。

1. [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)：先分清 workflow 與 agent，也看懂為什麼要從簡單方案開始。
2. [LangGraph — Workflows and Agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)：看固定路線與動態路線怎麼寫成圖。
3. [OpenAI Agents SDK — Multi-agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/)：比較 manager-as-tools 與 handoff。
4. Quickstart 二選一：[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) 或 [CrewAI](https://docs.crewai.com/)；只要先深入一個。

第三方排行榜可以提供候選名單，但不能證明版本、授權、可用性或哪個「最強」。這些事以官方文件與你自己的 eval 為準。

<a id="-什麼是-multi-agent-framework"></a>
<a id="-什麼是-agent-framework"></a>
## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" alt=""> 什麼是 Agent framework？

只查一次氣溫，沿用 C1 的程式就好。如果每天都要寫簡介，還要等人確認、保留進度，框架就能省下反覆寫這些步驟的時間。**一個 Agent 也能用框架。**

<a id="兩個維度先分清楚workflow-vs-agent--single-vs-multi"></a>
### 兩個維度先分清楚（workflow vs agent / single vs multi）

<div align="center" markdown="1">

| | **Workflow**：程式先寫好路線 | **Agent**：模型動態選下一步 |
|:---|:---|:---|
| **一個 Agent** | 線性流程或固定分支 | C1 寫過的工具迴圈 |
| **多個 Agent** | 固定角色與順序 | 動態 handoff、supervisor 或辯論 |

</div>

兩種做法可以放在一起。例如，讓模型判斷資料夠不夠，再用程式設定分支（conditional edge）。無論走哪條路，發布前都得等人確認。

<a id="什麼時候真的需要-multi-agent不要硬上"></a>
### 什麼時候**真的**需要 multi-agent（不要硬上）

先用一個 Agent 試做。想增加角色時，先檢查下面幾件事。

- 工作能拆開做嗎？你能說清楚每個角色要交出什麼嗎？
- 不同角色需要的工具、權限或背景資料（context）有什麼不同？分開後能減少哪些混淆？
- 哪些工作可以同時做？最後由誰彙整和核對結果？
- 用同一組題目測試（eval）後，多個 Agent 比一個更可靠嗎？值得為此多花 token、等待時間和除錯時間嗎？

如果還看不出分工的好處，先替一個 Agent 準備好工具和必要的背景資料，再限制迴圈最多能跑幾次。這樣通常比較容易測試。多加幾個 Agent 也未必會更準或更快。

<details markdown="1">
<summary>展開 Anthropic／Cognition 證據與成本限制</summary>

- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) 建議先從最簡單可行方案開始；framework 可能遮住 prompt 與 response，使用者仍要懂底層。
- [Anthropic — Multi-agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system) 說明 multi-agent 適合 breadth-first、可平行的研究。文中的 `90.2%` 是特定 research eval 的相對提升，不是「90% 用例」通則；該系統約使用一般 chat 的 `15×` tokens，也不能套到所有任務。
- [Cognition — Don't Build Multi-Agents](https://cognition.ai/blog/dont-build-multi-agents) 強調 context fragmentation：細節散在不同 Agent 後，整體判斷可能變差。文章沒有提出「90% 用例不該使用」的統計。
- 平行分支的完成時間取決於最慢分支、rate limit、重試與最後整合，不是固定 `1/N`。

</details>

### 五種協作 pattern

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
- 如果只想請另一個助手查開放時間，可以用 Claude Code 的子代理人（Subagent）。用設定檔指定它能用的工具，讓它在自己的對話裡查資料，省下自己寫 Python 分派工作的步驟。見 [B4 的 5.5](05-claude-code-ecosystem.md#track-b-start)。

</details>

### 依需求選工具

<div align="center" class="reader-table-picker" markdown="1">

| 你現在的情況 | 先看什麼 | 為什麼 |
|:---|:---|:---|
| 一個簡單工具迴圈已經夠用 | Raw SDK／C1 寫法 | 最透明、最容易除錯 |
| 要圖式 state、checkpoint、HITL | **LangGraph** | 低階 orchestration runtime，控制清楚 |
| 要快速做角色式雛形 | **CrewAI** | Agent、Task、Crew 容易上手；Flows 也支援 persistence 與 human feedback |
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

## 🛠 動手練習

在專案資料夾打開 PowerShell，也就是看得到 `README.md` 和 `examples` 的那一層。每題的指令會建立獨立環境（`.venv`），再跑離線測試。通過後，照該題 README 試本機 Ollama（Path A）。想比較雲端 Anthropic（Path B），先看該題的預算上限。

### 練習 1：同一個 agent、兩個 framework

**先做一段草稿。** 用 LangGraph 和 CrewAI 查同一份台北範例資料，寫一段簡介。先跑兩個離線測試。第一個模擬模型請工具查資料，第二個檢查 CrewAI 把什麼任務交給研究員。等人確認的步驟留到練習 3。

```powershell
if (Test-Path ../../../examples) { Set-Location ../../.. }
Set-Location examples/stage-4/01-same-agent-two-frameworks
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_crewai.py
```

兩次都看到 `all pass`，就可以用本機 Ollama [跑兩個範例，比較它們寫的摘要](../examples/stage-4/01-same-agent-two-frameworks/README.md#local-comparison)。

預算：Path A 單次 API 費 `$0`；Path B 依 `$1／$5` 每百萬輸入／輸出 tokens 計算。若五題各跑一次，本章總額就是五次實際 token 成本相加。

### 練習 2：多 agent 角色分配

**成果**　研究員（Researcher）查資料，寫手（Writer）根據資料寫稿，審稿人（Critic）核對事實和語氣。你能指出每一步交給下一個角色的是什麼。

```powershell
if (Test-Path ../../../examples) { Set-Location ../../.. }
Set-Location examples/stage-4/02-multi-agent-roles
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
```

預算：Path A 單次 API 費 `$0`；Path B 使用同一公式。角色越多，通常會多出 prompt 與呼叫，但沒有固定倍數，請記錄實際 tokens。

### 練習 3：圖式 workflow

**加上確認步驟。** 用 LangGraph 讓程式先判斷要不要查資料，寫好草稿後暫停。

下面的 `test.py` 會模擬同意和拒絕。兩種情況都通過時，畫面只會顯示 `all pass`。

另外用 Ollama 跑 `starter.py`，就能看到 `PUBLISHED`（同意）和 `REJECTED`（拒絕）。範例會自動帶入這兩個決定，不用你輸入，也不會真的發布。

```powershell
if (Test-Path ../../../examples) { Set-Location ../../.. }
Set-Location examples/stage-4/03-graph-workflow
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
```

預算：Path A 單次 API 費 `$0`；Path B 依實際 tokens 計算。Checkpoint 保存的是進度，不會自動降低模型費用。

### 練習 4：CodeAct vs JSON tool

**CodeAct** 讓模型寫一段程式碼來完成眼前的任務。你可以用這種方式處理現有工具做不到的事。模型產生的程式碼一律視為不可信，只能在沙箱（sandbox）或其他受限環境中執行，不能直接放到主機上任意執行。

**成果**：用同一題比較受限 CodeAct 與 JSON tool call，說出哪一條更容易驗證。

```powershell
if (Test-Path ../../../examples) { Set-Location ../../.. }
Set-Location examples/stage-4/04-codeact-vs-json-tool
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
```

預算：Path A 單次 API 費 `$0`；Path B 依實際 tokens 計算。Sandbox、容器或受管執行環境可能另收費。

### 練習 5：型別安全 agent

**Type-safe（型別安全）** 要求每個欄位的資料都符合指定的型別。例如，這一題的 `confidence` 要填數字。Pydantic 還會檢查這個數字是否介於 0 和 1 之間。即使 Structured Output 通過檢查，你還是得核對答案是否正確。

**成果**：讓 Pydantic AI 回傳 `answer`、`confidence` 與 `sources`，並親眼看到不合規資料被拒絕。

```powershell
if (Test-Path ../../../examples) { Set-Location ../../.. }
Set-Location examples/stage-4/05-typed-agent
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
```

預算：Path A 單次 API 費 `$0`；Path B 依實際 tokens 計算。Schema 驗證失敗後的重試也會產生 token 成本。

<details markdown="1">
<summary>展開五題的 Path A／Path B 與排錯入口</summary>

每個資料夾都有三語 README、`starter.py`、`starter_anthropic.py`、`test.py` 與 `test_anthropic.py`。先安裝 requirements、再跑 mock test；成功後才照 README 啟動真實模型：

1. [練習 1 README](../examples/stage-4/01-same-agent-two-frameworks/README.md)
2. [練習 2 README](../examples/stage-4/02-multi-agent-roles/README.md)
3. [練習 3 README](../examples/stage-4/03-graph-workflow/README.md)
4. [練習 4 README](../examples/stage-4/04-codeact-vs-json-tool/README.md)
5. [練習 5 README](../examples/stage-4/05-typed-agent/README.md)

如果 `py -3.11` 找不到 Python，先用 `py -0p` 看已安裝的版本。安裝 Python 3.11 後，從這題的第一行指令重新開始。

</details>

<a id="-推薦小專案有人先檢查的研究摘要流程"></a>

## 🎒 推薦小專案：寫一篇台北旅遊簡介，確認後再發布

用範例資料做一份台北簡介，附上資料來源。先讓一個助手完成，再試著把查資料和寫稿分給兩個助手。你能核對每一句話的來源嗎？

**完成條件**是拒絕時不發布，同意後才繼續。練習 3 的檢查點只存在記憶體裡。想關掉程式再接著做，還要把進度存到檔案或資料庫。

**先畫出權限**：讓研究助理只讀指定資料。發布工具要等人確認內容和目的地後，才由程式放行。先看 [Agent 安全入門](../resources/agent-security.md)，再到 C4 測試模擬流程會不會等人核准。

## 🎯 精選 Projects

練習 3 裡，什麼情況會出現 `REJECTED`？換個例子試試看。在 [Hugging Face 的郵件範例](https://huggingface.co/learn/agents-course/en/unit2/langgraph/first_graph) 找到 `route_email`，看它怎麼分出垃圾郵件。

想自己改一條規則，再看 [LangGraph](https://github.com/langchain-ai/langgraph) ⭐⭐⭐⭐⭐。星等代表本章建議的閱讀順序。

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
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">特化</th><td><a href="https://github.com/run-llama/llama_index">LlamaIndex Agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>文件密集、retrieval 與知識工作流程。</td><td>維護中；MIT。強項是資料與 retrieval，不是所有 orchestration 場景。</td></tr>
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

<a id="-進-stage-5-前的自我檢查"></a>
## ✅ 往下走之前的自我檢查

- [ ] 我能分清 Agent Loop、Agent framework、Workflow Graph 與 multi-agent，不把它們當同一件事。
- [ ] 我能用同一份簡介比較一個助手和兩個助手的成果，說明分工有沒有幫上忙。
- [ ] 我知道要記下哪些資料（State）、在哪裡存進度（Checkpoint）、交給誰（Handoff），以及何時請人決定（HITL）。
- [ ] 我跑過五題的離線測試，並完成至少一條 Ollama Path A。
- [ ] 我知道 CodeAct 產生的程式要隔離執行。就算輸出型別正確，景點的開放時間也可能寫錯。

如果還分不清哪一步該由誰決定，回看選擇圖就好，不用重讀 19 列比較表。

流程排好了，助手自己跑的時候，誰來檢查？試幾次該停？到 [B、C 共用](harness-and-loop.md) 設好邊界、檢查和停止條件，再進 C4。

<details markdown="1">
<summary>💡 展開疑難排解與後續路由</summary>

- 想用現成的助手分工查資料（選讀）：看 [B4 的 5.5](05-claude-code-ecosystem.md#track-b-start)。
- 想了解長期記憶：回看 [C2](06-memory-rag.md)。
- 想把 multi-agent 上線、做 eval 與 observability：到 [C4](07-multi-agent-production.md)。
- 想看更前沿的 harness、dynamic workflow 與失敗研究：看選修的[進階設計](07.5-advanced-agentic-concepts.md)。
- 想讓 Agent 操作瀏覽器、電腦或 sandbox：到選修章。

</details>
