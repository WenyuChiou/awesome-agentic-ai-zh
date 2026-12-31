# 開發者延伸路線（For Developers）

> **繁體中文** | [简体中文](./for-developer.zh-Hans.md) | [English](./for-developer.en.md)

[← 回主路線](../README.md)

<!-- freshness: canonical=branches/for-developer.md; verified_on=2026-12-16; scope=coding-agents,tool-identity,permissions,sandboxing,project-status; max_age_days=90 -->

<a id="使用情境開發場景-ai-怎麼幫"></a>

## 📌 這條路幫你做什麼

新同事讀到專案說明檔 `README.md` 裡的安裝步驟，問你「這一步做完，接下來呢？」你可以請程式開發助手找出沒說清楚的地方。試著只改一句，讓同事知道下一步怎麼做，並確認指令都沒變。

<a id="choose-your-route"></a>
### 接下來走哪一條？

先做這一頁的第一個練習。想再往下學，照你要做的事挑一條。

<div class="reader-table-picker" align="center" markdown="1">

| 你想做的事 | 走哪一條 | 從這裡開始 |
|:---|:---|:---|
| 請助手改程式、修錯、寫測試 | **路線 B** | [B1 想清楚](../tracks/cli/A1-cli-intro.md) |
| 讓助手照團隊的規則做事 | **路線 B** | [B2 存規則](../tracks/cli/A2-cli-workflow.md)，再到 [B、C 共用](../stages/harness-and-loop.md) |
| 自己寫一個 Agent 給別人用 | **路線 C** | [C1 工具與迴圈](../stages/03-tool-use-and-hello-agent.md) |
| 只想先寫好訊息和文件 | **路線 A** | [A1 交代事情](../tracks/personal/A1-read-messages.md) |

</div>

第一次用 AI 助手？讀完 [Stage 0](../stages/00-foundations.md)，就能先試路線 A。走路線 B、C，建議先讀完[共用基礎 Stage 0–3](../README.md#共用基礎stage-03)，約一週。

已經天天在用 Coding Agent？直接看[加一道檢查](../stages/harness-and-loop.md#harness)和 [B5 的結果核對方法](../tracks/cli/A3-cli-production.md)。

## 🎯 學習目標

讀完這一頁、做完練習，試著回答四個問題。

1. 你選了哪個工具？在哪裡使用它？
2. 你怎麼限制它能讀的檔案、能執行的指令和能連線的網站？
3. 你怎麼對照修改前後的差異、跑測試、親自檢查，再把改錯的地方還原？
4. 程式碼品質、助手做過的事和上線後的執行紀錄，分別要怎麼查？

<a id="coding-agents"></a>

## 🧩 八個核心詞

- **IDE／Surface（整合開發環境／操作介面）**：你可以在 IDE 裡寫程式、找錯誤。Surface 指你在哪裡操作助手，例如終端機、編輯器或網頁。能在 IDE 裡用，不代表它只能在 IDE 裡工作。
- **Coding Agent／Harness（程式開發助手／執行架構）**：程式開發助手會讀檔、用工具改程式，再看執行結果。Harness 把模型、工具和規則接在一起。只開放讀取時，助手就不能寫檔。兩者常放在同一產品裡，但不是同一個意思。
- **Provider／Router（供應商／路由器）**：供應商提供模型服務。路由器負責把請求轉給合適的供應商。專案的檔案權限要另外設定。
- **Model／Runtime（模型／執行環境）**：模型產生文字或程式碼。執行環境讓模型在你的電腦或伺服器上運作。裝好執行環境，還得另外接上工具才能改檔。
- **Sandbox（沙箱）**：限制程式能讀寫哪些檔案、能否連網。先看執行環境是否真的啟用限制。只在提示詞寫「請勿改檔」，程式可能仍有寫入權限。
- **Approval（人工核准）**：測試通過後，推送（push）、合併（merge）或部署（deploy）前，仍要先取得同意。
- **Diff／Rollback（差異／還原）**：先看 Diff，確認哪些檔案改了什麼。需要還原時，先確認會撤銷哪些變更，再執行 Rollback。
- **Eval／Observability（評測／可觀察性）**：用同一組案例評測結果。想知道哪一步出了錯，就查執行軌跡、紀錄、費用和錯誤訊息。

### OpenCode、Pi、OpenRouter、Ollama 差在哪裡？

<div align="center" markdown="1">

| 名稱 | 核心身分 | 白話說法 |
|:---|:---|:---|
| OpenCode | Coding Agent／Harness | 會在程式專案裡讀、改、測 |
| Pi | Coding Agent／Harness | 先用基本功能，再挑自己需要的擴充功能 |
| OpenRouter | API Router | 把模型請求送到 Provider；不會替你改 repo |
| Ollama | Local Model Runtime | 在本機提供模型執行與 API；本身不是 Coding Agent |

</div>

記法很簡單：**OpenCode／Pi 負責做事，OpenRouter 負責帶路，Ollama 負責讓本機模型跑起來。**

<a id="code-review"></a>

<a id="first-exercise"></a>
<a id="-第一個練習完成一次可回復的小改"></a>
## 🛠 第一個練習：完成一次可還原的小改

**沒有練習專案？** 可以先裝 [Git](https://git-scm.com/install/)，在新資料夾裡建立 `README.md`，寫兩三句安裝說明。接著在這個資料夾依序執行 `git init`、`git add README.md`、`git commit -m "Start"`。如果出現 `Author identity unknown`，可以先[設定作者名稱和信箱](../resources/first-python.md#first-commit-author)，再執行一次 `git commit -m "Start"`。

選一個已用 Git 管理 `README.md` 的練習專案。在專案資料夾執行 `git status --short`。如果列出任何檔案，先換一份乾淨的練習專案。

從[下表](#推薦工具)挑一個助手。照 [B1 的方法](../tracks/cli/A1-cli-intro.md#permission-modes)只開這個資料夾，設成唯讀，再貼上這段。

```text
先只讀 README.md。
找一句容易誤會的說明。
列出原句和建議改法，
保留原意和所有指令。
怎麼檢查？怎麼還原？

等我明確同意才能寫檔。
只改我同意的那一句。
改完列出差異。
不要暫存或提交。
不要 push、merge
或 deploy。
```

**人工確認。** 先看助手的**修改計畫**（read-only plan）。同意的話，開放編輯後回覆「好，只改剛才那一句」。想維持唯讀，也可以自己改。改完後，自己跑這三行。

```powershell
git status --short
git diff -- README.md
git diff --check
```

第一行應該只列出 `README.md`。第二行用來逐字比對，尤其要看指令有沒有變。第三行檢查多餘的空白等格式問題。專案如果有文件測試（test），也跑一次。

想**還原**（rollback）？確認沒人接著改過這句，再用編輯器把原句放回去，按儲存後重跑第一行。這次應該沒有輸出。不要用會清掉整個工作區的指令。

<a id="推薦工具"></a>
<a id="tier-升級路徑"></a>

## 📚 先選一個入口

<div class="reader-route-table" role="region" tabindex="0" aria-label="開發者入口比較">
<table align="center">
<thead>
<tr>
<th scope="col" align="left">你現在想做的事</th>
<th scope="col" align="left">先看什麼</th>
<th scope="col" align="left">為什麼</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">學完整的 permission 與 sandbox 流程</td>
<td align="left"><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> Claude Code</a></td>
<td align="left">文件把權限、隔離與多種 Surface 分開說清楚</td>
</tr>
<tr>
<td align="left">使用 app、CLI、IDE 或 cloud 工作</td>
<td align="left"><a href="https://github.com/openai/codex"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt='' width="24" height="24" align="absmiddle" /> OpenAI Codex</a></td>
<td align="left">同一個 Coding Agent 可以在多個入口工作</td>
</tr>
<tr>
<td align="left">把 GitHub issue 交給雲端的 Copilot</td>
<td align="left"><a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github"><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt='' width="24" height="24" align="absmiddle" /> GitHub Copilot in the cloud</a></td>
<td align="left">說得出在雲端跑和在編輯器裡跑差在哪裡</td>
</tr>
<tr>
<td align="left">有個人 Google 帳號，想先看計畫再改檔</td>
<td align="left"><a href="https://antigravity.google/docs/getting-started/"><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt='' width="24" height="24" align="absmiddle" /> Google Antigravity</a></td>
<td align="left">可以切到計畫模式：先讀檔、列步驟，你同意才改</td>
</tr>
<tr>
<td align="left">使用開源、可換 Provider 的工具</td>
<td align="left"><a href="https://github.com/anomalyco/opencode"><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt='' width="24" height="24" align="absmiddle" /> OpenCode</a></td>
<td align="left">適合把 Coding Agent、Provider 與 Router 分開理解</td>
</tr>
<tr>
<td align="left">從 IDE 開始並逐步核准</td>
<td align="left"><a href="https://github.com/cline/cline"><img class="aaz-brand-icon" src="../resources/ui/brands/cline.svg" alt='' width="24" height="24" align="absmiddle" /> Cline</a></td>
<td align="left">可以練習逐步核准工具、檔案與 browser 操作</td>
</tr>
</tbody>
</table>
</div>

不要只問「哪個最強」。先問：它能看到哪些檔案、能跑哪些命令、是否能連網、誰核准高風險動作，以及失敗時怎麼還原。

## 📖 必修閱讀

讀下面六份文件時，每次先找一個問題的答案。

1. [Claude Code permissions](https://code.claude.com/docs/en/permissions)：`allow`、`ask`、`deny` 各代表什麼？
2. [OpenAI Codex agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security)：Sandbox、Approval 與網路控制怎麼一起工作？
3. [GitHub Copilot in the cloud](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github)：在雲端跑和在編輯器裡跑，差在哪裡？
4. [Pi — Permissions & Containerization](https://github.com/earendil-works/pi#permissions--containerization)：沒有內建 permission sandbox 時，責任落在哪裡？
5. [OpenRouter provider selection](https://openrouter.ai/docs/guides/routing/provider-selection)：Router 如何選 Provider？
6. [Ollama docs](https://docs.ollama.com/)：Local Model Runtime 提供什麼，又沒有提供什麼？

<a id="精選-projects"></a>
<a id="社群備註"></a>

## ⭐ 精選工具與專案

<small>工具身分、Surface、授權與 repository 狀態於 2026-12-16 UTC 依官方文件與 GitHub API 查核。Google Antigravity 於 2026-12-22 查核。推薦度是本學習地圖的編輯評分，不是 GitHub stars 或效能排名。</small>

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="資源表（分類、用途與限制）">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle" width="80">官方／商業 Coding Agents</th><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://code.claude.com/docs/en/overview">Claude Code</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身分：</strong>coding agent</div><div data-field="surface"><strong>主要 Surface：</strong>CLI／IDE／desktop／cloud</div><div data-field="use">學 permission、sandbox、project rules 與完整 workflow</div></td><td><div data-field="status">商業；permission prompt 要保留，先從小 repo 開始</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/openai/codex">codex</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身分：</strong>coding agent</div><div data-field="surface"><strong>主要 Surface：</strong>app／CLI／IDE／cloud</div><div data-field="use">比較同一代理在本機與遠端的不同工作方式</div></td><td><div data-field="status">活躍；repo 程式碼為 Apache-2.0，app／cloud 依服務條款；不要關掉必要 Approval 或放大 workspace 權限</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github">GitHub Copilot</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身分：</strong>coding agent／code assistant</div><div data-field="surface"><strong>主要 Surface：</strong>GitHub／IDE／CLI／app</div><div data-field="use">從 IDE 協作走到 issue、branch 與 PR</div></td><td><div data-field="status">商業；雲端和編輯器裡的權限不同，產出仍需人工 review</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://docs.grok.com/build">Grok Build（原 Cursor）</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身分：</strong>coding agent + AI editor</div><div data-field="surface"><strong>主要 Surface：</strong>IDE／CLI／cloud／SDK</div><div data-field="use">比較 editor、background agent 與其他 Surface</div></td><td><div data-field="status">商業；每個 Surface 的權限與資料邊界要分開確認</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://antigravity.google/docs/getting-started/">Google Antigravity</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身分：</strong>coding agent</div><div data-field="surface"><strong>主要 Surface：</strong>app／IDE／CLI／cloud</div><div data-field="use">先看計畫再改檔，也能讓多個助手分工</div></td><td><div data-field="status">商業；CLI 和雲端版預設可能不問就改檔，先查權限設定</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle" width="80">開源 Coding Agents／Harnesses</th><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/anomalyco/opencode">opencode</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身分：</strong>coding agent／harness</div><div data-field="surface"><strong>主要 Surface：</strong>terminal／desktop</div><div data-field="use">切換 Provider 或相容 endpoint</div></td><td><div data-field="status">活躍；MIT；<code>AGENTS.md</code> 優先，缺少時才用 <code>CLAUDE.md</code></div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/pi.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/earendil-works/pi">pi</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身分：</strong>coding agent／harness</div><div data-field="surface"><strong>主要 Surface：</strong>terminal／SDK／RPC</div><div data-field="use">依需要加入擴充功能（extensions）、技能（skills）和自訂流程</div></td><td><div data-field="status">活躍；MIT；沒有內建 sandbox，要自行隔離</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/Aider-AI/aider">aider</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身分：</strong>coding agent／pair programmer</div><div data-field="surface"><strong>主要 Surface：</strong>CLI</div><div data-field="use">用 Git diff、commit 與 undo 管理小改</div></td><td><div data-field="status">可用，更新較慢。Apache-2.0。自動提交時仍要保留 Git hook 和人工審查</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/goose.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/aaif-goose/goose">goose</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身分：</strong>coding／general agent</div><div data-field="surface"><strong>主要 Surface：</strong>CLI／desktop／API</div><div data-field="use">連接 Providers、MCP 與 extensions</div></td><td><div data-field="status">活躍；Apache-2.0；先從低權限 extension 開始</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/cline.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/cline/cline">cline</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身分：</strong>coding agent</div><div data-field="surface"><strong>主要 Surface：</strong>IDE／CLI／SDK</div><div data-field="use">逐步核准工具、檔案與 browser 操作</div></td><td><div data-field="status">活躍；Apache-2.0；IDE Surface 本身不是安全保證</div></td></tr>
<tr><td><div data-field="entry"><img class="aaz-brand-icon" src="../resources/ui/brands/openhands.svg" alt='' width="24" height="24" align="absmiddle" /> <strong><a href="https://github.com/OpenHands/OpenHands">OpenHands</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身分：</strong>software-development agent platform</div><div data-field="surface"><strong>主要 Surface：</strong>web／CLI／SDK／cloud</div><div data-field="use">在隔離環境中處理較完整的 issue</div></td><td><div data-field="status">活躍；MIT；任務越大越需要 checkpoint 與人工 review</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Workflow 支援</th><td><div data-field="entry"><strong><a href="https://github.com/obra/superpowers">superpowers</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身分：</strong>workflow collection</div><div data-field="surface"><strong>主要 Surface：</strong>agent plugin／skills</div><div data-field="use">參考 planning、TDD、debug 與 review 流程</div></td><td><div data-field="status">活躍；MIT；範本要配合你專案自己的檢查關卡</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/yamadashy/repomix">repomix</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身分：</strong>repo context packer</div><div data-field="surface"><strong>主要 Surface：</strong>CLI／MCP</div><div data-field="use">整理一次性的 codebase context</div></td><td><div data-field="status">活躍；MIT；輸出前仍要排除 secret 與不必要檔案</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" width="80">維護／歷史</th><td><div data-field="entry"><strong><a href="https://github.com/continuedev/continue">continue</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity"><strong>核心身分：</strong>coding agent</div><div data-field="surface"><strong>主要 Surface：</strong>CLI／VS Code／JetBrains</div><div data-field="use">閱讀開源 editor-agent 整合的歷史設計</div></td><td><div data-field="status">read-only；Apache-2.0；官方 2.0.0 是最後版本，不再積極維護</div></td></tr>
</tbody>
</table>
</div>

<a id="必練流程按使用頻率"></a>
<a id="3-個具體-workflow-recipe"></a>
## 🧪 更多開發用法

<details markdown="1">
<summary>從每日小改走到團隊 workflow</summary>

<a id="每日開發"></a>**每日開發**

`plan → 人工核准 → 小改 → diff → test → review → commit`。每一步都能停下來，才容易找到錯在哪裡。

<a id="pr-review"></a>**PR review**

助手說有問題時，可以請它指出問題在哪個檔案、哪裡不符合預期、怎麼重現，以及該補哪個測試。還沒查到證據，先別只憑猜測擋下 PR。

<a id="ci"></a>**CI**

讓助手參與自動檢查（CI）時，建議固定輸入，給它只能讀取資料的權杖（token），只開放必要的專案權限。Issue、PR 和網頁上的文字都當資料讀，不能直接當指令執行。發布、合併或使用機密資料都要另外核准。

<a id="批次重構"></a>**批次重構**

可以先跑測試，記下原本的結果。接著一次改一個模組，每改完一批就看差異（Diff）、儲存進度（Checkpoint），並確認能回到上一版（Rollback）。

</details>

## 🙋 時間、費用與常見問題

<details markdown="1">
<summary>⏱ 時間、環境、費用與 secret 邊界</summary>

第一個練習約需 20–40 分鐘。可以用練習專案或新分支。先看 `git status`，避免蓋掉同事或其他工具正在改的檔案。

- API 金鑰可以放在環境變數或工具提供的機密儲存空間。提示詞、README 和 Git 提交紀錄都不該出現金鑰。
- 先關閉不需要的網路、外部目錄與 shell 權限。
- 費用依 Model、Provider、輸入量與重試次數變動；不要保存固定單次價格猜測。
- 沙箱（Sandbox）可以限制程式能讀寫哪些檔案。再檢查它能連哪些服務、能用誰的帳號和憑證，以及哪些動作要等人核准。

</details>

<a id="常見踩坑anti-patterns"></a>

<details markdown="1">
<summary>🧯 常見錯誤、替代方案與 rollback</summary>

<div align="center" markdown="1">

| 問題 | 改成什麼 |
|:---|:---|
| 看到 IDE 畫面就以為工具只能在 IDE 用 | 分開看核心身分與所有 Surface |
| 把 OpenRouter、Ollama、OpenCode 當同一類 | Router、Runtime、Coding Agent 分開選 |
| 工具說 Test 綠就直接接受 | 自己讀 Diff、確認 Test 覆蓋需求，再人工核准 |
| 用固定行數判斷安全 | 看範圍、可測性、能不能還原與 Diff 是否可讀 |
| Aider 自動 commit 就跳過 hook | 明確啟用 repo 需要的 verify／hook，再走正常 review gate |
| 多個工具同時改同一檔案 | 分清 ownership、使用獨立 worktree，最後人工整合 |

</div>

還原修改前，先用 `git status` 查看變動檔案，再檢查差異（Diff）。只還原你自己確認過的修改，別動到別人的工作。

</details>

<a id="也適用其他分支"></a>

## ✅ 完成檢查與下一站

- [ ] 我能說出 Coding Agent／Harness、Router 與 Local Model Runtime 的差別。
- [ ] 助手先提出改法，等我同意才改那一句。
- [ ] 我檢查過修改前後的差異，也跑過格式檢查。
- [ ] 我能只還原這一句。助手沒有推送、合併或部署。

**下一站，挑一個。**

- 每次都要重講規則：到 [B2](../tracks/cli/A2-cli-workflow.md) 存規則、做 Skill。
- 想接資料庫或文件：到 [B3](../stages/05-claude-code-ecosystem.md)，先練只讀的連接。
- 怕它改壞卻沒人發現：到 [B、C 共用](../stages/harness-and-loop.md#harness)，加存檔前檢查，再[請另一個助手挑錯](../stages/review-and-trim.md#review)。
- 自己做的 Agent 要給別人用：到 [C4](../stages/07-multi-agent-production.md) 做評測、紀錄和復原。
- 還在挑工具：看 [CLI 助手指南](../resources/cli-agents-guide.md)。
