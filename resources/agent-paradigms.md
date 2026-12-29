> **繁體中文** | [简体中文](./agent-paradigms.zh-Hans.md) | [English](./agent-paradigms.en.md)

# Agent 工具怎麼分：身分、操作介面、部署位置

> [← 回主路線](../README.md) · 選讀：B1 挑工具或 C3 挑框架前再看

<!-- freshness: canonical=resources/agent-paradigms.md; verified_on=2026-12-16; scope=tool-identity,surfaces,deployment,security,project-status; max_age_days=90 -->

在自己的電腦上開啟助手，檔案內容就一定留在電腦裡嗎？先看助手能讀什麼，再看它把問題送到哪裡。

## 🧭 先分清三條軸

<div align="center" markdown="1">

| 比較項目 | 先問自己 | 常見選項 |
|:---|:---|:---|
| **Identity（身分）** | 它能幫你做什麼？ | 它是 Coding Agent、Router、Local Runtime、Framework，還是 Chat Gateway？ |
| **Surface（操作介面）** | 你在哪裡使用它？ | 終端機、整合開發環境（IDE）、桌面程式、網頁、聊天 App 或程式介面（API）？ |
| **Deployment（部署位置）** | 它在哪裡執行？ | 你的電腦、雲端主機、邊緣裝置，還是受管服務？ |

</div>

例如，程式開發助手從終端機換到編輯器，改變的是**操作介面**（Surface）。從雲端模型換成本機模型，改變的是**部署位置**（Deployment）。它的**身分**（Identity）仍然是幫你寫程式的助手。

所以，助手裝在自己的電腦上，資料還會送出去嗎？有可能。下方表格列出工具在哪裡執行。還要查它用哪個模型、會把哪些資料送給外部服務。

## 🎯 你會學會什麼

- 分清 OpenCode、Pi、OpenRouter 與 Ollama，不再把它們當同一類。
- 先決定要做什麼，再選介面與執行位置。
- 知道「本機」「開源」「有 permission prompt」都不等於安全保證。
- 把 **Subagent** 當成執行方式，不當成第六種產品。

## 🧩 身分：它到底負責什麼

<div align="center" markdown="1">

| 核心詞 | 白話定義 | 例子 | 它不負責什麼 |
|:---|:---|:---|:---|
| **Coding Agent／Harness（程式開發助手／執行架構）** | 能在允許範圍內讀檔、改檔、跑命令，再回來報告 | Claude Code、Codex、OpenCode、Pi、Aider、goose | 不一定包含模型、Router 或 Sandbox |
| **Router（路由器）** | 把模型請求轉送到不同 Provider | OpenRouter | 不會自己改 repo，也不管理檔案權限 |
| **Local Runtime（本機模型引擎）** | 在自己的電腦載入並執行模型 | Ollama、vLLM | 不會自己理解任務或操作工作目錄 |
| **Agent Framework（代理框架）** | 給開發者寫狀態、步驟、Handoff 與 Workflow 的工具箱 | LangGraph、CrewAI、Microsoft Agent Framework | 不是裝好就會替你完成工作的成品 Agent |
| **Chat Gateway（聊天入口）** | 把 Agent 接到 Telegram、Slack 等訊息入口 | Hermes Agent 的 gateway／messaging 模式 | 不代表底層模型、權限與部署已安全 |

</div>

看圖下方的例子。你可以用 OpenCode 或 Pi 改檔，透過 OpenRouter 選雲端服務，也可以搭配 Ollama 在本機執行模型。選好助手後，還要確認它實際連到哪個模型。

![遇到新工具，先問三件事。它負責什麼，從哪裡使用，在哪裡執行。下方是例子，OpenCode 和 Pi 會改檔案，OpenRouter 轉送請求，Ollama 在本機跑模型。](diagrams/agent-tool-axes.png)

## 🧭 常見工具放在哪裡

<div align="center" markdown="1">

| 工具 | 主要 Identity | 常見 Surface | 可用 Deployment | 初學者最容易搞錯的地方 |
|:---|:---|:---|:---|:---|
| [OpenCode](https://opencode.ai/docs/) | Coding Agent／Harness | Terminal、Desktop、IDE | OpenCode 程式在本機執行 | 連雲端 Provider 只會送出模型請求，不會把 OpenCode 程式搬到雲端；仍要選模型與 permission |
| [Pi](https://pi.dev/docs/latest) | Coding Agent／Harness | Terminal、SDK、RPC | 本機 | 這裡的 Pi 不是 Raspberry Pi；它沒有內建 Sandbox |
| [OpenRouter](https://openrouter.ai/docs/faq) | Router | API | 受管雲端服務 | 它不會自己讀檔或執行命令 |
| [Ollama](https://ollama.com/) | Local Runtime | CLI、API | 本機、自己的伺服器或[雲端服務](https://docs.ollama.com/cloud) | 選雲端模型時，請求會送到雲端。若資料不能外傳，先確認模型和連線設定 |
| [Aider](https://aider.chat/docs/) | Coding Agent／pair programmer | Terminal | 本機 | Git auto-commit／`--no-verify` 行為要先看清楚 |
| [goose](https://goose-docs.ai/) | Coding／general Agent | CLI、Desktop、API | 本機 | Extension 的權限要分開審查 |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | Agent runtime＋Chat Gateway | CLI、Messaging | 本機或自己的主機 | Chat 入口不等於 24/7、安全或零維護 |
| [OpenClaw](https://github.com/openclaw/openclaw) | 可自架的 Agent／assistant 平台 | Web、Chat、CLI，依部署而定 | 本機、雲端或 edge | 在 edge 跑不代表沒有網路、工具或資料外流風險 |

</div>

<a id="-必讀閱讀"></a>
## 📚 必修閱讀

1. [CLI 助手指南](cli-agents-guide.md)：比較登入、Provider、Sandbox、project rules 與權限。
2. [C3：Workflow Graph 與 Agent 框架](../stages/04-agent-frameworks.md)：學 Framework 與 Workflow Graph。
3. [B4：接工具](../stages/05-claude-code-ecosystem.md)：學 Skills、MCP、Hooks 與 Subagents。
4. [C4：Agent 上線工程](../stages/07-multi-agent-production.md)：學 Harness、Loop、Graph、跨系統 Eval 與上線邊界。

## 🪜 三步選擇法

1. **先選 Identity**：要改 repo 就選 Coding Agent；只想轉接模型就選 Router；要在本機跑模型就選 Local Runtime；要自己寫 Workflow 才選 Framework。
2. **再選 Surface**：眼睛一直看程式就偏 IDE；需要命令、Git 與長任務就偏 Terminal；需要手機訊息入口才考慮 Chat Gateway。
3. **最後選 Deployment**：先從可復原的 demo repo 與最小權限開始，再決定本機、雲端或 edge。部署位置不會自動消除風險。

<details markdown="1">
<summary>展開四個生活情境與安全邊界</summary>

<a id="寫一個小功能"></a>**寫一個小功能**

選一個 Coding Agent／Harness，在 demo branch 內要求它先說計畫、再改一個檔、跑測試並顯示 diff。模型可以來自 Provider API，也可以由 Ollama 在本機執行。

<a id="用一個-api-key-試不同-provider"></a>**用一個 API key 試不同 Provider**

Coding Agent 仍負責檔案與命令；OpenRouter 只負責把模型請求轉送。兩者的帳單、資料政策與權限要分開看。

<a id="手機收到例行整理"></a>**手機收到例行整理**

Hermes Agent 這類工具可透過訊息閘道（Messaging Gateway）連接聊天平台。你仍要更新主機、保管金鑰、決定能用哪些工具、設定失敗時如何重試，並管理聊天平台的權限。

<a id="在-edge-裝置處理敏感資料"></a>**在 edge 裝置處理敏感資料**

本機模型可以減少把 Prompt 送到外部 Provider 的需要，但 Agent 若能連網、呼叫工具或讀其他資料夾，仍可能把資料帶出去。要用防火牆、容器／VM、最小權限、假資料測試與人工覆核。

</details>

<a id="subagent--在-agent-runtime-裡再-spawn-agent"></a>
<a id="subagent助手怎麼把一部分工作交給另一個助手"></a>
## 🤝 Subagent：怎麼把一部分工作交給別的助手？

**Subagent（子助手）** 是主 Agent 把一小塊任務交給另一個隔離工作者。它回答的是「工作怎麼分」，不是「產品跑在哪裡」。

<div align="center" markdown="1">

| 路徑 | 誰負責建立子助手 | 適合什麼 |
|:---|:---|:---|
| **Framework-based** | 你的 Python／TypeScript orchestration 程式 | 要自己控制狀態、Provider、Handoff 與 Workflow |
| **Coding-Agent native** | Claude Code、Codex 等 Agent runtime | 在同一個 repo 內，把研究、實作或審查拆成小任務 |

</div>

不論哪條路，都要給子助手明確範圍、輸出格式、預算、停止條件與驗證方式。主助手仍要讀結果；「用了多個 Agent」不是正確性的證明。

延伸：[B4 的 Subagents](../stages/05-claude-code-ecosystem.md) 與[派工範例集](subagent-cookbook.md)。

## 🎯 精選 Projects 與學習資源

星星是本學習地圖的閱讀優先度，不是 GitHub stars，也不是工具總排名。

<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">Project／資源</th><th scope="col">用它學什麼</th><th scope="col">限制</th><th scope="col">評分</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Coding Agent／Harness</th><td><a href="https://github.com/anomalyco/opencode">opencode</a></td><td>Provider 切換、rules、Skills 與 permission</td><td>模型與 Sandbox 仍要另外選</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/earendil-works/pi">pi</a></td><td>小核心、extensions、SDK 與 RPC</td><td>沒有內建 Sandbox</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/Aider-AI/aider">aider</a></td><td>Git diff、commit 與 undo 工作流</td><td>先確認 auto-commit 與 hook 設定</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose">goose</a></td><td>CLI、Desktop、Provider 與 extensions</td><td>先開最小 extension 權限</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/continuedev/continue">continue</a></td><td>IDE／CLI Surface 與 Agent mode</td><td>不同 Surface 的權限要分開看</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Router／Runtime</th><td><a href="https://openrouter.ai/docs/faq">OpenRouter 官方文件</a></td><td>Router、Provider routing 與 usage</td><td>不是 Coding Agent</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/ollama/ollama">ollama</a></td><td>本機模型下載與相容 API</td><td>不是 Coding Agent</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Messaging／自架</th><td><a href="https://github.com/NousResearch/hermes-agent">hermes-agent</a></td><td>Agent runtime、Messaging Gateway 與排程</td><td>自架仍要維運與收斂工具權限</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/openclaw/openclaw">openclaw</a></td><td>本機／edge／自架 assistant 的部署取捨</td><td>本機不等於零資料風險</td><td align="center" valign="middle">⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Framework／Workflow</th><td><a href="https://github.com/langchain-ai/langgraph">langgraph</a></td><td>狀態、節點、邊、Checkpoint 與 Human-in-the-loop</td><td>需要自己寫與測 Workflow</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/crewAIInc/crewAI">crewAI</a></td><td>角色、Task 與 Crew orchestration</td><td>角色描述不能取代驗證</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://learn.microsoft.com/en-us/agent-framework/overview/">Microsoft Agent Framework</a></td><td>Microsoft 現行 Agent／Workflow 開發路徑</td><td>舊 AutoGen／Swarm 教材只作歷史脈絡</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
</table>

## ✅ 完成檢查

- [ ] 我能用一句話說出 Coding Agent、Router、Local Runtime 與 Framework 的差別。
- [ ] 我不會把 OpenRouter 當成 Agent，也不會把 Ollama 當成會改檔的工具。
- [ ] 我知道 OpenCode／Pi 的 Provider、模型、Surface 與 Sandbox 要分開確認。
- [ ] 我選工具時先看 Identity，再看 Surface 與 Deployment。
- [ ] 我知道本機、edge、開源與 permission prompt 都不是安全保證。

<small>工具身分、官方入口、專案狀態與授權查核：2026-12-16 UTC。</small>
