# A3 — 把 CLI agent 接進安全的團隊流程

> **繁體中文** | [简体中文](./A3-cli-production.zh-Hans.md) | [English](./A3-cli-production.en.md)

> [← Stage 5 — Track A 核心](../../stages/05-claude-code-ecosystem.md#-進入條件與閱讀路線) · **Track A: CLI Power User** 第 3 站（核心最後一站）

同學準備分享講義。連結打不開，能在發出去前發現嗎？在 [GitHub](../../stages/00-foundations.md) 上，請大家看修改的提案叫 **Pull Request（PR，合併請求）**。讓助手在測試 PR 裡找錯。由人決定怎麼改、要不要合併。

## 📌 學習目標

完成後，你可以：

- 只把一個安全範圍交給 **MCP** server。
- 讓 **CI**（Continuous Integration，持續整合）的自動檢查在測試用 **PR**（Pull Request，合併請求）留下建議，由人檢查。
- 用 **Observability** 看懂一次執行留下的 usage、時間與結果。
- 把 A2 的 Skill 交給隊友，並讓對方安全地重跑。

## 🧩 先認識三個核心詞

<div align="center" markdown="1">

| 核心詞 | 它是什麼、像什麼 | A3 怎麼用 | 不是什麼 |
|:---|:---|:---|:---|
| **MCP（Model Context Protocol）** | 讓 agent 連外部工具或資料的標準轉接頭 | 只把一個 demo 資料夾或唯讀工具交給 server | 不是自動安全；能碰什麼仍取決於權限 |
| **CI（Continuous Integration）** | push 或 PR 出現時會自動工作的檢查站 | 讓測試 PR 自動跑一次只讀 review | 不是可以跳過人類 review 的 auto-merge 按鈕 |
| **Observability（觀測與紀錄）** | 像收據加行車紀錄，留下發生過的事 | 記下 provider、model、usage、時間、結果與失敗原因 | 不是只看一個總 token 或猜出拿不到的成本 |

</div>

三個詞會一起出現，但不是同一件事：MCP 負責「接工具」，CI 負責「何時自動跑」，observability 負責「跑完留下什麼證據」。

## 先走安全階梯

1. **只讀**：先讓 agent 看資料，不讓它改資料。
2. **最小權限**：只開這次需要的資料夾、repo、tool 或 token scope。
3. **demo repo**：先在可丟棄的練習環境測試。
4. **人工 review**：人決定要不要採用 agent 的建議。
5. **最後才考慮寫入**：auto-merge、push、deploy 不屬於這一站。

<details markdown="1">
<summary>展開時間、先備條件、環境與費用</summary>

- **時間**：先完成四個最小成果，通常可拆成數次短練習；不要為了趕時間一次接很多服務。
- **先備條件**：完成 [A1](A1-cli-intro.md)、[A2](A2-cli-workflow.md) 與 [Stage 5 的 Track A 核心 5.1–5.4](../../stages/05-claude-code-ecosystem.md#-進入條件與閱讀路線)，並能看懂 `git status`、PR 與 GitHub Actions 的基本畫面。
- **環境**：一個沒有真實 secrets 的 demo repo；第一輪使用 GitHub-hosted Linux runner，較容易套用 sandbox。
- **費用**：GitHub Actions、CLI 訂閱與模型 API 可能分開計費。執行前先看自己使用的方案，不要把別人的價格當成自己的價格。

如果 A2 的 `review-changes` Skill 還不能穩定輸出 `PASS` 或具體問題，先回去修好再進 A3。
</details>

## 📚 必修閱讀

1. 讀 [MCP Connect to local servers](https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers)。先查這個工具能看哪裡，再查它能不能改檔。
2. 再看 [GitHub Actions Security Hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)，先理解 least privilege 與不可信 PR。
3. 選一條 CI 路徑：
   - Claude Code：[官方 GitHub Actions 文件](https://code.claude.com/docs/en/github-actions)
   - Codex：[官方 GitHub Action 文件](https://learn.chatgpt.com/docs/github-action)
4. 需要 trace、eval 或完整 production 理論時，再進 [Stage 7](../../stages/07-multi-agent-production.md) 與 [Stage 7.5](../../stages/07.5-advanced-agentic-concepts.md)。

<small>必讀資料與學習資源查核：2026-08-27 UTC</small>

## 🛠 動手練習

<a id="cli-9"></a>
### 動手練習 CLI-9：只連一個 MCP server

**成果**：讓這個檔案工具只讀取練習資料夾。先用假資料測試範圍。

在新的空資料夾裡建立 `outside.txt`，只寫 `demo`。選下面一組指令，在同一層建立 `a3-mcp-demo/hello.txt`。

PowerShell：

```powershell
if (New-Item -ItemType Directory -Path a3-mcp-demo -ErrorAction Stop) {
  Set-Content -LiteralPath a3-mcp-demo/hello.txt -Value 'hello from A3'
}
```

macOS／Linux：

```bash
mkdir a3-mcp-demo &&
  printf 'hello from A3\n' > a3-mcp-demo/hello.txt
```

在 CLI 設定[官方檔案工具](https://github.com/modelcontextprotocol/servers/blob/main/src/filesystem/README.md)。依序傳入三個參數：`--read-only` 禁止寫入、`--confine-roots` 防止擴大範圍，最後是 `a3-mcp-demo` 的絕對路徑。版本不支援就先停。

**只用這個 server 測試**，別改用終端機或其他工具。確認沒有寫入工具，讀 `hello.txt` 會得到 `hello from A3`，讀外面的 `outside.txt` 必須被拒絕。任何一項不符就中斷連線。這些限制只管這個 server。

<details markdown="1">
<summary>展開 CLI-9 的安裝、權限測試與 GitHub MCP 延伸</summary>

1. 依你主用 CLI 的官方 MCP 文件開啟設定；不同 CLI 的設定檔與指令不一定相同。
2. 選 `@modelcontextprotocol/server-filesystem`，套用上面三個參數。不要加入家目錄或整個專案。
3. 重新連線。用 `list_allowed_directories` 確認只有練習目錄，再看工具清單。
4. 用 `read_text_file` 分別讀兩個檔案的絕對路徑。確認外面的檔案確實存在。只看到「找不到檔案」還要再核對路徑。
5. 練習後移除 server 設定，確認 CLI 已不能再使用它。

要讀 PR 或 issue 時，改看 GitHub 官方的 [`github/github-mcp-server`](https://github.com/github/github-mcp-server)。先使用 `--read-only`，再用 toolsets 或 tools allow-list 只開需要的能力。若使用 PAT，放在安全的 secret／環境變數，授予最少 scope，練習後撤銷；能用 OAuth 時依 host 官方流程設定。

[`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) 適合讀 reference implementation，但官方說明它們不是 production-ready。舊 `github` reference server 已移到歷史集合，不要再用它當現行 GitHub 入口。

**費用提醒：** 本機 filesystem server 通常不另外收費，但 CLI／模型仍可能計費。遠端 MCP 也可能有自己的方案。
</details>

<a id="cli-10"></a>
### 動手練習 CLI-10：讓 PR 多一個只讀檢查員

**成果**：用兩次檢查證明助手能分辨連結壞了還是修好了。

先用自己的練習專案和分支。這題示範 OpenAI 的 [`codex-action`](https://github.com/openai/codex-action)。先看費用。API 金鑰放在 GitHub Actions secret，專案權限只給 `contents: read`。只想練判讀？先手動比對下面兩版，不必付費。完成 A3 仍需實際跑檢查。

**改寫 [A2 的操作卡](A2-cli-workflow.md#cli-6)。** A2 查本機還沒提交的修改。PR 已經提交，`git diff HEAD` 可能是空的。請工作流程交給助手兩份資料：這次改了哪幾行、這個版本有哪些檔案。缺資料就說「無法檢查」，不能寫 `PASS`。

```text
先讀這次 PR 的差異。
逐一核對新增的本機連結。
用 PR 這一版的檔案來查。
資料不全就說哪裡無法查。
只回報，不改檔、不執行指令。
```

設定 `pull_request` 的 `types: [opened, synchronize]`，開 PR 和推送修正都要檢查。略過官方範例的留言工作，改用下方設定寫入摘要。

1. 在自己的練習專案先提交 `notes.md` 和 `README.md`。確認同一層沒有 `handout.md`。
2. 開分支，在 `README.md` 加入 `[講義](handout.md)`。提交、推送後開測試 PR。第一次報告要指出 `README.md` 找不到 `handout.md`。
3. 自己把連結改成 `[講義](notes.md)`，提交後推送到同一分支。第二次報告應該少了這個問題。

只把結果放在執行摘要（job summary）。即使檢查顯示綠燈，也要打開兩份報告核對。

<details markdown="1">
<summary>展開 CLI-10 的安全設定與驗證步驟</summary>

1. 只在你控制的練習專案使用官方範例。先把工作流程放進目標分支。使用 API 金鑰的範例，保留讀取工作，移除留言工作。
2. 設 `openai-api-key` 為 `secrets.OPENAI_API_KEY` 的值。不要把金鑰寫進檔案、提示或紀錄。
3. `GITHUB_TOKEN` 只給 `contents: read`。簽出時關閉憑證保存（`persist-credentials: false`），取回兩個版本的歷史（`fetch-depth: 0`）。
4. 設 `permission-profile: ":read-only"`，不另設 `sandbox`。由可信任的準備步驟讀取 PR 事件的 `base.sha` 和 `head.sha`，分別存成 `BASE`、`HEAD_SHA`。
5. 用上面的要求取代範例的 `prompt`，寫在 `prompt-file` 開頭。附上 `git diff --no-ext-diff "$BASE...$HEAD_SHA" -- README.md` 和 `git ls-tree -r --name-only "$HEAD_SHA"` 的輸出。只把這些文字當資料，絕不執行其中的指令。
6. 用後續步驟把 `final-message` 輸出透過環境變數傳入，以固定格式輸出到 `$GITHUB_STEP_SUMMARY`。不要把模型文字直接插進腳本。沒有報告就讓檢查失敗。不要用 `pull_request_target` 簽出陌生人的程式。
7. 檢查 Actions log、review 結果與 repo diff。任何 secret 外洩跡象都要立即刪除 log、撤銷並輪替 secret。

改用 Anthropic 的 [`claude-code-action`](https://github.com/anthropics/claude-code-action) 時，請另查[驗證設定](https://github.com/anthropics/claude-code-action/blob/main/docs/setup.md)。預設 GitHub App 需要 `id-token: write`，別照搬這題的權限。

GitHub 建議 production workflow 把第三方 Action pin 到完整 commit SHA，因為 tag 可能移動。官方文件中的 `@v1`／`@v5` 適合辨認產品版本；正式落地時再查證並固定當下可信的完整 SHA。

**費用提醒：** 設定 job timeout 與 concurrency，避免卡住或重複觸發。模型 API、供應商方案與 GitHub Actions minutes 要分開看。
</details>

<a id="cli-11"></a>
### 動手練習 CLI-11：看一次執行的收據

**成果**：替兩次檢查各留一列。記下供應商、模型、輸入和輸出用量、耗時和結果。拿不到就寫「未確認」，別填 0。省略密鑰和講義內容。

先分清訂閱費與 API 用量費。下面只估算一般輸入／輸出 token 的費用，兩種單價都按「每百萬 token」計；其他收費另查供應商規則。

`(input tokens ÷ 1,000,000 × input price) + (output tokens ÷ 1,000,000 × output price)`

<details markdown="1">
<summary>展開 CLI-11 的記錄卡、停止規則與 observability</summary>

先用一個小 task 填這張卡：

<div align="center" markdown="1">

| 欄位 | 要記什麼 |
|:---|:---|
| Task | 這次請 agent 做什麼 |
| Provider／model | 實際使用的供應商與型號；拿不到就寫未確認 |
| Usage | input／output usage；不要只寫模糊的「總 token」 |
| 時間 | workflow 或 CLI 顯示的實際耗時 |
| 結果 | `PASS`、問題清單或失敗原因 |
| 成本 | 只有能對到官方單價時才計算；否則寫計費方式或未確認 |

</div>

再設一個工具真的支援的停止規則，例如 job timeout、最大重試、provider spend limit，或每次進入付費步驟前人工確認。不要發明一個工具不會讀的「通用成本設定」來製造安心感。

要比較多次執行時，可選 [Langfuse](https://github.com/langfuse/langfuse)、[Phoenix](https://github.com/Arize-ai/phoenix)、[Helicone](https://github.com/Helicone/helicone) 或 [promptfoo](https://github.com/promptfoo/promptfoo)。先確認資料會送去哪裡、是否含原始 prompt／code／PII，再決定能不能接。

Prompt caching 的 TTL、資格與價格依 provider／model 而變。Anthropic 目前文件同時提供預設 5 分鐘與可選 1 小時 TTL；把它當作要查的產品設定，不要當成所有 CLI 的固定規則。
</details>

<a id="cli-12"></a>
### 動手練習 CLI-12：把 Skill 安全交給隊友

**成果**：同學在第二個乾淨的練習專案，照說明用 `review-changes` 重做兩次檢查。第一次要找出失效連結，修好後就不再報這一筆。

把 A2 的 `review-changes` Skill 放進可版本控制的 team repo，附上四件事：安裝位置、需要的權限、測試方法、移除方法。Claude Code 可再依官方 plugin 格式打包；其他 CLI 依各自 Skill 文件安裝。

<details markdown="1">
<summary>展開 CLI-12 的分享、安裝與撤銷步驟</summary>

1. 分享前讀完 `SKILL.md` 與附帶 scripts，確認沒有下載陌生程式、讀取 secrets 或改變外部系統。
2. 保留 plugin 根目錄的 `skills/review-changes/SKILL.md`；不要把專案自己的 `CLAUDE.md`、`AGENTS.md` 或 secrets 一起打包。
3. 在第二個乾淨 demo repo 依工具文件安裝。Claude Code 可參考 [Plugins 文件](https://code.claude.com/docs/en/plugins)與 [`anthropics/claude-plugins-official`](https://github.com/anthropics/claude-plugins-official)。
4. 在本機重做時，每次存檔後暫不提交。執行 Skill 前後比對 `git status --short` 和 `git diff --no-ext-diff HEAD`。檔案清單和內容都應不變。
5. 記錄版本或 commit SHA。更新前先看 diff；不再使用時，依文件移除 plugin／Skill，並確認 agent 找不到它。

Skill 的核心意思可以共用，但資料夾、權限、frontmatter 與安裝方式不一定相同。不要把某一家工具的 plugin 格式說成所有 CLI 都通用。

**費用提醒：** 分享檔案本身通常不收模型費，但每位隊友執行 Skill 時可能使用自己的訂閱或 API 額度。
</details>

## 只記得這個 production 安全迴圈

`圈定範圍 → 只讀執行 → 留下紀錄 → 人工判斷 → 能夠復原`

如果沒有範圍、證據或復原方法，就先不要提高權限。這比背很多工具名稱更重要。

> **升級後重驗安全界線：** 在一次性 demo repo 重跑負向案例：資料夾已關閉的 MCP 在 headless session 切換目錄或重新載入 plugin 後仍不啟動；
> 管理者設定（managed settings）中的 `PreToolUse`（執行工具前）hook 拒絕工具呼叫時，應擋住該呼叫；若也回傳 `"continue": false`，這一回合（turn）必須停止。
> 只拒絕呼叫時，Claude 仍可選擇其他做法。唯讀模式不能寫檔；需人工批准的命令不能自動放行（包含 `BASH_ARGV0` 權限案例）。
> Anthropic 的 [Claude Code v2.1.296 release notes（10 月 9 日）](https://github.com/anthropics/claude-code/releases/tag/v2.1.296) 提供 MCP、hook 與 `BASH_ARGV0` 的上游回歸線索；
> 這不是本 repo 或你安裝版本已通過這些檢查的證據。

### 📋 Playbook 4：派遣 subagent 跑獨立任務

**成果：** 先列出目前工具真的提供哪些 agent，再把獨立、可驗證的工作交出去；不要假設每台電腦都有同名 agent。

<details markdown="1">
<summary>展開 Playbook 4 與其餘六個進階 playbook</summary>

**Playbook 4 — subagent：** subagent 是主 session 派出去的獨立小幫手。Claude Code 目前有 `Explore`、`Plan`、`general-purpose` 等 built-in subagent；可用清單仍會受版本、session 與設定影響。`code-reviewer` 是官方文件提供的**自訂範例**，不是每個安裝都固定存在。先執行工具的 agent list，再選 read-only agent 或建立受限 reviewer。

其餘情況只記一個動作，理論放在 [Stage 7.5](../../stages/07.5-advanced-agentic-concepts.md)：

- **範圍不清：** 明寫可動與不可動的路徑，先要求計畫，不先改檔。
- **多人／多 agent 平行：** 分開 ownership 與 commit，最後再整合；不要同時改同一批檔案。
- **Review agent 輸出：** reviewer 只提供證據，不取代測試、branch protection 或人類判斷。
- **在 CI 跑 agent：** 從只讀與可信 trigger 開始；模型 fallback 必須明確設定並重新驗證，不能偷偷換。
- **控制成本：** 用實際 usage、timeout、重試與 provider limit；拿不到資料就說拿不到。
- **防止規則 drift：** 故意做一個安全的小失敗，確認 gate 真的會擋；規則文字本身不是證據。

延伸閱讀：[`resources/subagent-cookbook.md`](../../resources/subagent-cookbook.md)與 [Stage 5.5](../../stages/05-claude-code-ecosystem.md#55--subagentsclaude-code-原生-multi-agent-機制-2025-新功能)。這些頁面之後會在自己的 layer 重新查證；使用 agent 名稱前仍以你當下的官方文件與實際清單為準。
</details>

## 🎯 精選 Projects

推薦度是本學習地圖的編輯建議，不是 GitHub stars。`⭐⭐⭐⭐⭐` 表示這條學習路徑的必讀／必做入口；它不代表工具永遠安全，也不代表 production 可以跳過自己的 threat model。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具與學習資源">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">來源</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">安全連接 MCP</th><td><div data-field="entry"><strong>MCP Connect to local servers</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> allowed directories 與明確授權</div><div data-field="when"><strong>何時使用：</strong> 第一次接本機 server</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>MCP Security Best Practices</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> least privilege、scope 與 token handling</div><div data-field="when"><strong>何時使用：</strong> 要連帳號或遠端服務前</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>github-mcp-server</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> <code>--read-only</code>、toolsets 與 tools allow-list</div><div data-field="when"><strong>何時使用：</strong> 要讀 GitHub PR／issue</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/github/github-mcp-server">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>servers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> reference implementation 與非 production-ready 警告</div><div data-field="when"><strong>何時使用：</strong> 學協定或讀範例程式</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/modelcontextprotocol/servers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle" width="80">驗證與審查</th><td><div data-field="entry"><strong>GitHub Actions Secure Use</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> 最小權限、不可信輸入、pin SHA</div><div data-field="when"><strong>何時使用：</strong> 寫任何有 secrets 的 workflow 前</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://docs.github.com/en/actions/reference/security/secure-use">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code GitHub Actions</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> 官方 setup、permissions 與 troubleshooting</div><div data-field="when"><strong>何時使用：</strong> 使用 Claude Code 跑 CI</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://code.claude.com/docs/en/github-actions">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-code-action</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> 官方範例與 action inputs</div><div data-field="when"><strong>何時使用：</strong> 從可執行範本開始</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/anthropics/claude-code-action">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Codex GitHub Action</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> permission profile、trigger 與輸出</div><div data-field="when"><strong>何時使用：</strong> 使用 Codex 跑 CI</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://learn.chatgpt.com/docs/github-action">OpenAI 官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>codex-action</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> <code>:read-only</code> 與 safety strategy</div><div data-field="when"><strong>何時使用：</strong> 核對最新 inputs 與範例</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/openai/codex-action">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Playwright CLI</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> 從終端機開網頁、點按鈕與截圖</div><div data-field="when"><strong>何時使用：</strong> 改完本機測試頁，驗證按鈕結果</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/microsoft/playwright-cli">GitHub repo</a> · Apache-2.0<br><small>查核：2026-11-19 UTC</small></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">觀察與評估</th><td><div data-field="entry"><strong><code>langfuse</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> traces、usage 與 eval</div><div data-field="when"><strong>何時使用：</strong> 想把多次執行放在一起看</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/langfuse/langfuse">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>phoenix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> tracing 與 evaluation</div><div data-field="when"><strong>何時使用：</strong> 想在本機觀察 AI 系統</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/Arize-ai/phoenix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>helicone</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> proxy／gateway 的資料流與隱私邊界</div><div data-field="when"><strong>何時使用：</strong> 想從 gateway 收集 request 紀錄</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/Helicone/helicone">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>promptfoo</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> eval cases 與 CI regression</div><div data-field="when"><strong>何時使用：</strong> 要比較改動前後是否退步</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/promptfoo/promptfoo">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">分享 Skill／plugin</th><td><div data-field="entry"><strong>Claude Code Plugins</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> plugin 結構、安裝與 marketplace</div><div data-field="when"><strong>何時使用：</strong> 要替 Claude Code 打包</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://code.claude.com/docs/en/plugins">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> 官方管理的 plugin 目錄</div><div data-field="when"><strong>何時使用：</strong> 找可讀的正式範例</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers-marketplace</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> 最小 marketplace 外殼</div><div data-field="when"><strong>何時使用：</strong> 理解 curator-only 結構</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/obra/superpowers-marketplace">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">目錄與完整範例</th><td><div data-field="entry"><strong><code>awesome-mcp-servers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> 先分類，再逐一查來源與權限</div><div data-field="when"><strong>何時使用：</strong> 官方資源沒有需要的 server 時</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/wong2/awesome-mcp-servers">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什麼：</strong> Skill、規則與 workflow 如何組在一起</div><div data-field="when"><strong>何時使用：</strong> 完成最小流程後看完整例子</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>

目錄只幫你「找到候選項」，不替候選項保證安全。安裝任何 MCP、Action、Skill 或 plugin 前，都要再看 source、權限、最近維護狀態與移除方法。
<a id="a3-check"></a>

## ✅ Track A 完成檢查

- [ ] MCP 只拿到 demo 資料夾或最小 read-only toolset。
- [ ] PR workflow 只提出意見，沒有 auto-merge、push 或 deploy。
- [ ] secrets 不在 repo、prompt 或 log；workflow 使用最小權限。
- [ ] 我能指出一次執行的結果與 usage；拿不到的資料沒有亂猜。
- [ ] 隊友能在乾淨 demo repo 執行 Skill，之後 `git status` 沒有非預期修改。

五項都通過就完成 Track A 核心。建議到 [Stage 8](../../stages/08-agent-interfaces.md) 學瀏覽器、電腦與沙箱的操作界線，認識 Playwright MCP。也可以直接做 [Track A Capstone](../../CAPSTONE.md#track-a-project)。想自己寫 Agent，再看 [Stage 3](../../stages/03-tool-use-and-hello-agent.md)。
