# A1 — 選一個 CLI agent，安全地完成第一個小任務

**CLI**（Command-Line Interface）：用終端機文字指令操作的介面。

> **繁體中文** | [简体中文](./A1-cli-intro.zh-Hans.md) | [English](./A1-cli-intro.en.md)

> [← 回主路線 README](../../README.md) · **Track A: CLI Power User** 第 1 站 · [下一站：A2](A2-cli-workflow.md)

只想用 App 寫提醒？可以直接做[提醒練習](../../branches/for-everyday-users.md#reminder-practice)，不用開終端機。

如果提醒已經存成檔案，怎麼讓助手只改錯的那一行？這次你會先看它的計畫，再讓它改一份副本。

<a id="practice-copy"></a>
## 你現在只要做這件事

開一個空資料夾，只放一個純文字檔 `meeting-copy.txt`。複製下面兩行，貼進檔案並存檔。

```text
小安：星期五前交海報草稿。
提醒：星期五 15:00 交稿。
```

在這個資料夾啟動助手。還沒安裝？[先選工具](#choose-cli)。先確認它能讀哪些檔案，這一步不要開放寫入。

```text
只讀 meeting-copy.txt
第二行多了什麼？
列出原句和建議改法。
停下來，不要改檔或刪檔。
```

原文只說「星期五前」。確認助手找出多寫的時間，檔案仍沒變，再到 [CLI-1](#cli-1)。

## 📌 學習目標

- 分清五種角色。**LLM**（Large Language Model，大型語言模型）負責回答。**Provider API**（Application Programming Interface，供應商的服務介面）讓程式呼叫模型。**Router** 轉送請求，**Coding agent** 協助改程式，**Local runtime** 讓模型在本機執行。
- 依照帳號或本機環境選工具。
- 比對修改前後的差異（**diff**），再還原副本。

<details markdown="1">
<summary>展開時間、先備條件、帳號與費用</summary>

- **時間**：第一次只讀取與看計畫，通常可在一個短時段完成；CLI-1 至 CLI-4 可以分幾天慢慢做，不必一次做完。
- **先備條件**：會在終端機進入資料夾。需要複習時看 [Stage 0](../../stages/00-foundations.md)。CLI-1 改副本不用 Git。選做的專案練習會用到 Git。
- **帳號**：準備一個所選工具支援的登入方式，或把 agent 接到本機模型 runtime。沒有帳號時，先看下方選擇表和官方 Quickstart。
- **費用**：不要猜。開始前看當日官方 pricing／usage 頁；只有整條流程都留在本機時，才不會產生這次練習的模型 API 費用。
</details>

## 🧩 先認識五個核心詞

<div align="center" markdown="1">

| 核心詞 | 它是什麼、像什麼 | A1 怎麼用 | 不是什麼 |
|:---|:---|:---|:---|
| **LLM（大型語言模型）** | 產生文字或程式碼的模型，像工作台裡負責想答案的大腦 | Claude、GPT、Gemini 都是模型家族 | 不會自己管理 repo、檔案權限或帳單 |
| **Provider API（模型服務入口）** | 讓工具向一家模型服務送出請求的門 | Anthropic API、OpenAI API、Gemini API 會處理認證與計費 | 不是會改檔的 coding agent |
| **Router（路由器）** | 把同一個請求轉給不同 provider 的轉運站 | [OpenRouter](https://openrouter.ai/docs/faq) 可集中 API、routing 與 usage | 不是 LLM，也不管理你的檔案權限 |
| **Coding agent（程式工作台）** | 能在終端機讀檔、改檔與執行命令的工作台 | Claude Code、Codex、OpenCode、Pi 都屬於這一類 | 裡面用的模型、provider 與 sandbox 要另外確認 |
| **Local runtime（本機模型引擎）** | 在自己的電腦跑模型的引擎，像把模型發動起來的馬達 | [Ollama](https://github.com/ollama/ollama) 可讓支援它的 agent 呼叫本機模型 | 不是 coding agent，不會自己讀 repo |

</div>

<a id="choose-cli"></a>
## 依現有條件選入口

<table align="center">
<thead>
<tr><th scope="col">你已有的條件</th><th scope="col">可先看的入口</th><th scope="col">先確認什麼</th></tr>
</thead>
<tbody>
<tr><th scope="row">Anthropic 帳號或 API</th><td><a href="https://code.claude.com/docs/en/quickstart">Claude Code</a></td><td>登入與 permission prompt</td></tr>
<tr><th scope="row">ChatGPT 或 OpenAI API</th><td><a href="https://learn.chatgpt.com/docs/codex/cli">Codex CLI</a></td><td>approval、sandbox、工作目錄</td></tr>
<tr><th scope="row">Google 帳號、API 或 Vertex AI</th><td><a href="https://google-gemini.github.io/gemini-cli/">Gemini CLI</a></td><td>認證與 sandbox</td></tr>
<tr><th scope="row">想換 provider 或用本機模型</th><td><a href="https://opencode.ai/docs/">OpenCode</a>、<a href="https://block.github.io/goose/">goose</a>、<a href="https://aider.chat/docs/">Aider</a>、<a href="https://pi.dev/docs/latest">Pi</a></td><td>provider 與權限邊界</td></tr>
<tr><th scope="row">想用 Router 或本機 runtime</th><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a> 或 <a href="https://ollama.com/">Ollama</a></td><td>它們需搭配 coding agent</td></tr>
</tbody>
</table>

## 📚 必修閱讀

- [Claude Code Quickstart](https://code.claude.com/docs/en/quickstart) 與 [permissions](https://code.claude.com/docs/en/permissions)
- [Codex CLI](https://learn.chatgpt.com/docs/codex/cli)
- [Gemini CLI authentication](https://google-gemini.github.io/gemini-cli/docs/get-started/authentication.html) 與 [sandbox 設定](https://google-gemini.github.io/gemini-cli/docs/get-started/configuration.html)
- [OpenCode 文件](https://opencode.ai/docs/) 與 [goose 文件](https://block.github.io/goose/)
- [Aider 文件](https://aider.chat/docs/)、[Hermes Agent 文件](https://hermes-agent.nousresearch.com/docs/)、[Grok Build repo](https://github.com/xai-org/grok-build)、[Pi 文件](https://pi.dev/docs/latest)
- [OpenRouter FAQ](https://openrouter.ai/docs/faq) 與 [Ollama](https://ollama.com/)

每次 cloud 請求的單次費用與本章總費用都會因帳號、provider、模型、輸入輸出 token 與訂閱額度而變動；練習前查當日官方價格或 usage 頁面。只有當 agent 與 provider 都設定成只連本機 Ollama，而且沒有另外呼叫雲端服務時，才不會產生這次練習的模型 API 費用；檔案與命令權限仍要照常檢查。
## 🛠 動手練習

<a id="cli-1"></a>
<a id="動手練習-cli-1在-demo-repo-內先讀取再做一個可復原的小改動"></a>
### 動手練習 CLI-1：改一行，再還原副本

**成果**　只改副本的第二行，再還原。這題用一般資料夾就能做。想用 Git 管理練習資料夾（**demo repo**），再看下方選做步驟。

先看計畫，再貼下面這段。工具詢問寫入權限時，只核准這次對 `meeting-copy.txt` 第二行的修改。若只能開放整個資料夾，就保持唯讀，自己照建議改。

```text
只改這份檔案的第二行：
meeting-copy.txt
把「星期五 15:00」改成
「星期五前（時間待確認）」
列出改動就停，不要傳送。
```

1. **核對修改**　打開副本。第一行要跟原文一樣，第二行要有「時間待確認」。如果還有 `15:00`，代表修改沒完成。
2. **還原副本**　貼回[原來的兩行](#practice-copy)並存檔。重新打開，逐行確認都跟原文一樣。

<details markdown="1">
<summary>選做：用 Git 比對並還原專案說明</summary>

1. 只用可丟棄的練習專案。不要放金鑰、個資、合約或正式環境設定。確認 Git 已追蹤 `README.md`，且 `git status --short` 沒有輸出。
2. 請助手先只讀專案，說明用途、找出測試指令，列出打算補到 `README.md` 的一行文字。找不到指令就停。
3. 核對指令後，只核准那一行。不要暫存或提交，也別讓其他助手同時改檔。
4. 執行 `git diff -- README.md`。如果還有別的改動，先停下來。只有這一行改過，而且還沒用 `git add` 暫存，才用 `git restore -- README.md` 還原。
5. 再用 `git status --short` 確認沒有輸出。

</details>

**選做**　CLI-2 和 CLI-3 會用到 Git 練習專案。只想學改檔的話，做到這裡就可以停。

<a id="cli-2"></a>
### 動手練習 CLI-2：讓專案規則被正確讀到

**成果：** 你能用一個短規則檔說明專案用途、禁止事項、測試指令與交付格式，並驗證工具有遵守它。

<details markdown="1">
<summary>展開各 CLI 的專案規則位置與驗證方式</summary>

- Claude Code 讀取專案的 `CLAUDE.md`；Codex 使用 `AGENTS.md`。
- OpenCode 以 `AGENTS.md` 優先；沒有 `AGENTS.md` 時，`CLAUDE.md` 是相容 fallback。不要建立 `OPENCODE.md` 當作通用規則檔。
- Gemini CLI 常用 `GEMINI.md`；goose、Aider、Hermes Agent、Pi 與 Grok Build 的檔名和載入範圍依各自官方文件設定。
- 規則只留下會改變行為的內容：專案用途、不能做的事、測試指令、交付格式。不要把長篇 API 參考資料塞進每次都載入的規則檔。

在 demo repo 內加入一條可觀察規則，例如「先提出計畫，不修改 `data/`」，再提出一個會觸發它的請求。最後檢查 agent 的回應與 `git diff`。
</details>

<a id="cli-3"></a>
### 動手練習 CLI-3：用第二個 harness 重跑同一個請求

**成果：** 你能記錄兩個工具在模型／provider、權限提示、sandbox 與輸出格式上的差異，而不是用主觀分數選贏家。

<details markdown="1">
<summary>展開第二個 CLI 的公平比較步驟</summary>

在同一個乾淨 demo repo、同一份 prompt、同一組檔案上各跑一次。記錄日期、CLI 版本、LLM、provider、登入方式、approval／sandbox 設定、是否實際改檔，以及 `git diff` 結果。不要同時啟動兩個會寫檔的 session；每次完成後復原，再開始下一次。
</details>

<a id="cli-4"></a>
### 動手練習 CLI-4：用假憑證觀察認證失敗

**成果：** 你能區分「登入失敗」「provider API key 失敗」「模型名稱不存在」與「權限／sandbox 阻擋」，且不會把真正的秘密貼進 prompt 或 log。

<details markdown="1">
<summary>展開安全的認證錯誤實驗</summary>

在一次性終端機 session 中使用明確標示為假的值，例如 `not-a-real-key`；不要改動正式的 shell 設定或共享 `.env`。先觀察未登入錯誤，再在已登入的 CLI 中輸入一個官方不存在的模型名稱，記下錯誤類型與補救指引。測試完立刻清除假值，並確認 shell history、工作目錄與 log 沒有真 key。

使用有效憑證的請求可能產生費用；第一次練習可使用本機 Ollama 或 provider 的明確免費額度，並以當日官方價格與實際 usage 為準。
</details>

## 🎯 精選 Projects

A1 只教你安全開始，不在兩個頁面重複維護同一份易變資料。9 個工具的登入、provider、sandbox 與官方來源集中放在 [`CLI Agents 參考指南`](../../resources/cli-agents-guide.md)。官方資料查核日：**2026-08-30 UTC**。

<details markdown="1">
<summary>展開「工具、Router、local runtime」的最短辨識法</summary>

- Claude Code、Codex、Gemini CLI、OpenCode、goose、Aider、Hermes Agent、Grok Build、Pi：會接收任務並操作工作目錄的 CLI agent／harness。
- OpenRouter：替 agent 把請求送到 provider 的 Router，不會替你管理檔案權限。
- Ollama：在本機跑模型的 runtime，不會自己讀 repo；要由支援它的 agent 呼叫。
- 不確定時，只問三句：誰執行模型？誰轉送請求？誰能讀寫我的檔案？
</details>

推薦度是本學習地圖的編輯建議，不是 GitHub stars 或總排名。`⭐⭐⭐⭐⭐` 表示：如果你選這條工具路徑，這一列應先看；不是叫你把所有五星工具都裝起來。

<table align="center">
<thead>
<tr><th scope="col">分類</th><th scope="col">Project</th><th scope="col">推薦度</th><th scope="col">適合誰</th><th scope="col">先注意什麼</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方模型生態</th><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>要使用 Anthropic 生態的人</td><td>保留 permission prompt，先用 demo repo</td></tr>
<tr><td><a href="https://github.com/openai/codex">codex</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>已有 ChatGPT 或 OpenAI API 的人</td><td>確認 approval、sandbox 與工作目錄</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli">gemini-cli</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>已有 Google 認證或 Vertex AI 的人</td><td>先確認認證方式與 sandbox</td></tr>
<tr><td><a href="https://github.com/xai-org/grok-build">grok-build</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>已在使用 xAI 生態、想比較新工具的人</td><td>先在 demo repo 觀察，不作第一個 production 工具</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">可換 provider</th><td><a href="https://github.com/anomalyco/opencode">opencode</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>想切換 provider 或接相容 endpoint 的人</td><td><code>AGENTS.md</code> 優先；另查 permission 設定</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose">goose</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>想同時使用 CLI、desktop 與 extensions 的人</td><td>先只開低權限 extension</td></tr>
<tr><td><a href="https://github.com/Aider-AI/aider">aider</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>重視 git diff 與 commit 流程的人</td><td>先理解它的 git auto-commit 行為</td></tr>
<tr><td><a href="https://github.com/earendil-works/pi">pi</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>想從小核心加 extensions、skills 或 RPC 的人</td><td>沒有內建 sandbox；需要隔離時用容器或 VM</td></tr>
<tr><td><a href="https://github.com/NousResearch/hermes-agent">hermes-agent</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>想在 terminal、desktop 或聊天平台使用同一 agent 的人</td><td>逐項開啟 provider、Skill 與 MCP 權限</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Router／本機引擎</th><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>想用一個 API 入口切換 provider 的人</td><td>它是 Router，仍要搭配 agent</td></tr>
<tr><td><a href="https://github.com/ollama/ollama">ollama</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>想在自己電腦跑模型的人</td><td>它是 local runtime，仍要搭配 agent</td></tr>
</tbody>
</table>
## ✅ 進 A2 前的自我檢查

- [ ] 我能用自己的話分清五種身分，知道 OpenRouter 不是 LLM、Ollama 不是 coding agent。
- [ ] 我先讓助手只讀練習檔，確認計畫後才准它改一行。
- [ ] 我確認一個小改動的 diff，並能復原它。
- [ ] 我知道所選 CLI 的登入方式、provider、approval／sandbox 設定。

下次也要提醒助手「沒寫時間就別猜」嗎？到 [A2 — 建立可重複使用的 CLI 工作流程](A2-cli-workflow.md)。想再比較工具的官方狀態，回看 [`resources/cli-agents-guide.md`](../../resources/cli-agents-guide.md)。

> 安全底線：不要在含有秘密或 production 權限的目錄中做第一次實驗；不要使用跳過所有確認的模式；不要把 API key、瀏覽器 token 或 auth 檔貼進 prompt、issue、log 或 git。
