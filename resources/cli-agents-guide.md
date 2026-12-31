> **繁體中文** | [简体中文](./cli-agents-guide.zh-Hans.md) | [English](./cli-agents-guide.en.md)

# CLI 助手指南（CLI Agents）

> [← 回主路線](../README.md) · [B1：想清楚](../tracks/cli/A1-cli-intro.md)

想在終端機裡寫程式？這裡依用途比較 11 款命令列工具（CLI）。可以查官方文件，看看支援哪些模型、怎麼登入、哪些操作能限制。

## 先分清楚：agent 不等於模型或 API

<table align="center">
<thead>
<tr><th scope="col">種類</th><th scope="col">它負責什麼</th><th scope="col">例子</th><th scope="col">不要混淆</th></tr>
</thead>
<tbody>
<tr><th scope="row">LLM</th><td>產生文字、程式碼或工具呼叫</td><td>Claude、GPT、Gemini</td><td>模型不自動擁有你電腦的檔案權限</td></tr>
<tr><th scope="row">Provider API</th><td>接收模型請求、驗證身分並計費</td><td>Anthropic API、OpenAI API、Gemini API</td><td>程式透過它呼叫模型。要在終端機下指令，還需要命令列工具</td></tr>
<tr><th scope="row">Router</th><td>把請求轉接到多家 provider</td><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a></td><td>Router 不會代替 agent 管理檔案或命令權限</td></tr>
<tr><th scope="row">Coding Agent／harness</th><td>在終端機讀檔、編輯、執行命令並回報結果</td><td>Claude Code、Codex、OpenCode、Pi</td><td>它的 approval、sandbox 與 project trust 要另外查</td></tr>
<tr><th scope="row">Local runtime</th><td>在本機載入並執行模型</td><td><a href="https://ollama.com/">Ollama</a></td><td>它可供 agent 呼叫，但本身不是 coding agent</td></tr>
</tbody>
</table>

## 用情境找入口

<table align="center">
<thead>
<tr><th scope="col">你的條件</th><th scope="col">先查哪一類</th><th scope="col">要記錄的差異</th></tr>
</thead>
<tbody>
<tr><th scope="row">已有一家模型服務的帳號</th><td>該生態的 CLI，例如 Claude Code、Codex 或 Antigravity CLI</td><td>登入流程、approval、sandbox、用量頁面</td></tr>
<tr><th scope="row">需要更換 provider</th><td>OpenCode、goose、Aider、Hermes Agent 或 Pi</td><td>支援的 endpoint、模型 ID、API key 儲存位置</td></tr>
<tr><th scope="row">想集中轉接多個 provider</th><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a> 搭配一個 agent</td><td>實際路由到的 provider、資料政策、usage 與 billing</td></tr>
<tr><th scope="row">想在本機練習</th><td><a href="https://ollama.com/">Ollama</a> 搭配支援相容 API 的 agent</td><td>模型是否在本機、agent 是否仍可執行 shell／寫檔</td></tr>
</tbody>
</table>

<a id="9-個-cli-工具"></a>
<a id="10-個-cli-工具"></a>
## 11 個 CLI 工具

以下工具資料直接展開。請把「查核日」與你的安裝版本一起記下。官方資料查核日：**2026-08-30 UTC**。

> **穩定通道與局部查核（2026-10-11 UTC）：** 新手基準優先選官方 stable release。只有驗證特定功能時，才在隔離 demo repo 試用 alpha、preview 或 nightly；
> 先讀 release notes、固定 exact version，並保留回退方式。官方發布頁將 [Codex CLI `0.163.0-alpha.5`](https://github.com/openai/codex/releases/tag/rust-v0.163.0-alpha.5)
> 與 [Gemini CLI `0.65.0-nightly.20261010.g9b6e0265d`](https://github.com/google-gemini/gemini-cli/releases/tag/v0.65.0-nightly.20261010.g9b6e0265d) 標記為 pre-release，
> 兩者都不作為穩定的新手入門基準。此處僅局部查核發布通道；整張表最後一次完整查核仍為 2026-08-30 UTC。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具與學習資源">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle" width="80">官方模型生態</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code</strong></div></td><td><div data-field="audience"><strong>適合：</strong> 要在終端機使用 Anthropic 生態的人</div><div data-field="models"><strong>可用模型：</strong> Claude；Anthropic API</div></td><td><div data-field="auth"><strong>登入方式：</strong> Claude 帳號或 Anthropic API key</div><div data-field="safety"><strong>先這樣用：</strong> 拿練習資料夾試；照 <a href="../tracks/cli/A1-cli-intro.md#switch-mode">B1</a> 切到改檔前先問你的模式</div><div data-field="status"><strong>狀態：</strong> Anthropic 官方助手；也有桌面、IDE 與雲端版</div><div data-field="sources"><strong>來源：</strong> <a href="https://code.claude.com/docs/en/overview">文件</a> · <a href="https://github.com/anthropics/claude-code">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI</strong></div></td><td><div data-field="audience"><strong>適合：</strong> 要在終端機使用 OpenAI／ChatGPT 登入的人</div><div data-field="models"><strong>可用模型：</strong> GPT 系列；OpenAI API</div></td><td><div data-field="auth"><strong>登入方式：</strong> ChatGPT 登入或 OpenAI API key</div><div data-field="safety"><strong>先這樣用：</strong> 用 workspace sandbox；請求由你審核（見下方）；先看 diff</div><div data-field="status"><strong>狀態：</strong> OpenAI 開源 terminal coding agent</div><div data-field="sources"><strong>來源：</strong> <a href="https://learn.chatgpt.com/docs/codex/cli">文件</a> · <a href="https://github.com/openai/codex">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI</strong></div></td><td><div data-field="audience"><strong>適合：</strong> 有個人 Google 帳號的人</div><div data-field="models"><strong>可用模型：</strong> Gemini 為主；登入後用 <code>agy models</code> 查清單</div></td><td><div data-field="auth"><strong>登入方式：</strong> Google 帳號，或在設定檔改用 Gemini API 金鑰</div><div data-field="safety"><strong>先這樣用：</strong> 先用 <code>agy --mode=plan</code>，只看不改</div><div data-field="status"><strong>狀態：</strong> Google 官方終端機助手，另有桌面版和<a href="https://antigravity.google/docs/mobile/overview/">手機 App</a></div><div data-field="sources"><strong>來源：</strong> <a href="https://antigravity.google/product/antigravity-cli">介紹</a> · <a href="https://antigravity.google/docs/cli/reference/">指令</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI</strong></div></td><td><div data-field="audience"><strong>適合：</strong> 使用 Code Assist 或舊有付費 API／Vertex AI 金鑰的人</div><div data-field="models"><strong>可用模型：</strong> Gemini；Google AI API 或 Vertex AI</div></td><td><div data-field="auth"><strong>登入方式：</strong> 組織帳號或適用的舊版金鑰</div><div data-field="safety"><strong>先這樣用：</strong> 使用 approval 模式；需要時明確開啟 <code>--sandbox</code></div><div data-field="status"><strong>狀態：</strong> Google 開源 terminal agent</div><div data-field="sources"><strong>來源：</strong> <a href="https://geminicli.com/docs/">文件</a> · <a href="https://github.com/google-gemini/gemini-cli">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build</strong></div></td><td><div data-field="audience"><strong>適合：</strong> 想試 Grok 官方終端機助手，或原本用 Cursor CLI 的人</div><div data-field="models"><strong>可用模型：</strong> Grok，也能選其他家的模型；帳號登入或 API key</div></td><td><div data-field="auth"><strong>登入方式：</strong> 首次互動瀏覽器登入；CI 可用 <code>XAI_API_KEY</code></div><div data-field="safety"><strong>先這樣用：</strong> 先用 demo repo；預設會自動放行它判斷安全的操作，按 <code>Shift+Tab</code> 切到 <a href="https://docs.grok.com/build/features/permissions">Ask</a> 才會先問；不要複製 <code>~/.grok/auth.json</code></div><div data-field="status"><strong>狀態：</strong> 官方開源 TUI coding agent；桌面版原名 Cursor</div><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/02-authentication.md">認證</a> · <a href="https://github.com/xai-org/grok-build">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> GitHub Copilot CLI</strong></div></td><td><div data-field="audience"><strong>適合：</strong> 已經有 GitHub Copilot 的人</div><div data-field="models"><strong>可用模型：</strong> GitHub Copilot 提供的模型；也能接自己的 API key 或 Ollama</div></td><td><div data-field="auth"><strong>登入方式：</strong> 用 <code>/login</code> 登入 GitHub 帳號</div><div data-field="safety"><strong>先這樣用：</strong> 用 demo repo；先按 <code>Shift+Tab</code> 切到 plan</div><div data-field="status"><strong>狀態：</strong> GitHub 官方終端機助手；VS Code 裡也能用 Copilot</div><div data-field="sources"><strong>來源：</strong> <a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli">文件</a> · <a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools">權限</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle" width="80">可換 provider</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode</strong></div></td><td><div data-field="audience"><strong>適合：</strong> 需要在多個 provider 間切換的人</div><div data-field="models"><strong>可用模型：</strong> 多 provider；可接 OpenRouter 或相容 endpoint</div></td><td><div data-field="auth"><strong>登入方式：</strong> 依 provider 設定 API key、OAuth 或環境變數</div><div data-field="safety"><strong>先這樣用：</strong> 先檢查 permission 設定；只在 demo repo 試外部目錄</div><div data-field="status"><strong>狀態：</strong> 開源 terminal coding agent；<code>AGENTS.md</code> 優先，沒有時才用 <code>CLAUDE.md</code> 相容 fallback</div><div data-field="sources"><strong>來源：</strong> <a href="https://opencode.ai/docs/providers/">provider</a> · <a href="https://github.com/anomalyco/opencode">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/goose.svg" alt="" width="24" height="24" align="absmiddle" /> goose</strong></div></td><td><div data-field="audience"><strong>適合：</strong> 需要 CLI、desktop 或 API，並想接工具與資料來源的人</div><div data-field="models"><strong>可用模型：</strong> 15+ provider，包含 Anthropic、OpenAI、Google、Ollama、OpenRouter</div></td><td><div data-field="auth"><strong>登入方式：</strong> provider API key，或部分既有訂閱的 ACP 登入</div><div data-field="safety"><strong>先這樣用：</strong> 先用低權限 extension 與 sandbox；不連 production 資料</div><div data-field="status"><strong>狀態：</strong> AAIF 的開源本機 agent，提供 CLI、desktop、API</div><div data-field="sources"><strong>來源：</strong> <a href="https://goose-docs.ai/">文件</a> · <a href="https://github.com/aaif-goose/goose">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Aider</strong></div></td><td><div data-field="audience"><strong>適合：</strong> 希望以 git diff／commit 管理程式修改的人</div><div data-field="models"><strong>可用模型：</strong> 多家 cloud API、OpenRouter、OpenAI-compatible endpoint 與本機模型</div></td><td><div data-field="auth"><strong>登入方式：</strong> provider API key、設定檔或環境變數</div><div data-field="safety"><strong>先這樣用：</strong> 先用乾淨 demo repo；留意 Aider 的 git auto-commit 行為</div><div data-field="status"><strong>狀態：</strong> 開源 terminal pair-programming 工具</div><div data-field="sources"><strong>來源：</strong> <a href="https://aider.chat/docs/">文件</a> · <a href="https://github.com/Aider-AI/aider">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/pi.svg" alt="" width="24" height="24" align="absmiddle" /> Pi</strong></div></td><td><div data-field="audience"><strong>適合：</strong> 想從小核心開始，用 extensions、skills 或 RPC 擴充的人</div><div data-field="models"><strong>可用模型：</strong> 訂閱 provider、API key provider、自訂 provider；可接本機 endpoint</div></td><td><div data-field="auth"><strong>登入方式：</strong> <code>/login</code> 或 provider API key</div><div data-field="safety"><strong>先這樣用：</strong> Pi 沒有內建 sandbox；用 disposable repo 或容器，並人工審查命令</div><div data-field="status"><strong>狀態：</strong> 可擴充的 minimal terminal coding harness</div><div data-field="sources"><strong>來源：</strong> <a href="https://pi.dev/docs/latest/providers">provider</a> · <a href="https://github.com/earendil-works/pi">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24" align="absmiddle" /> Hermes Agent</strong></div></td><td><div data-field="audience"><strong>適合：</strong> 要在 terminal、desktop 或聊天平台使用同一 agent 的人</div><div data-field="models"><strong>可用模型：</strong> Nous Portal、OpenRouter、Anthropic、Google 與其他 provider</div></td><td><div data-field="auth"><strong>登入方式：</strong> <code>hermes model</code> 設定 API key 或 OAuth；Nous Portal 可用 OAuth</div><div data-field="safety"><strong>先這樣用：</strong> 先在低風險 repo；把 skills、MCP 與 provider 權限逐項開啟</div><div data-field="status"><strong>狀態：</strong> Nous Research 的開源 agent</div><div data-field="sources"><strong>來源：</strong> <a href="https://hermesagent.com/docs/integrations/providers/">provider</a> · <a href="https://github.com/NousResearch/hermes-agent">repo</a></div></td></tr>
</tbody>
</table>
</div>

<small>Google 帳號適用範圍查核 · 2026-12-16 UTC · Antigravity CLI、Grok Build、Copilot CLI 三列 · 2026-12-22 UTC</small>

<a id="openrouter-與-ollama-放在哪裡"></a>
<details markdown="1">
<summary>OpenRouter 與 Ollama 放在哪裡？</summary>

OpenRouter 是 Router，不列入上表的 11 個 coding CLI；它提供統一 API、provider routing 與集中用量。Ollama 是 local runtime，不是 agent；它可在 `http://localhost:11434/v1` 提供相容 API，供 OpenCode、goose、Aider 或其他 client 使用。兩者都不能取代 agent 的檔案權限與 sandbox 設計。
</details>

<a id="permission-rules"></a>
## 在哪裡設定權限？

寫在規則檔的話只是提醒，助手可能漏看。要真的擋住，就用權限設定。每一款能設的不太一樣，大致是哪些可以直接做、哪些要先問你、哪些不准做。打開你用的那一款，照官方說明設：

<ul>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Claude Code</strong>　<a href="https://code.claude.com/docs/en/permissions">權限設定</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Codex</strong>　<a href="https://learn.chatgpt.com/docs/permission-modes">權限模式</a> · <a href="https://learn.chatgpt.com/docs/agent-configuration/rules">指令規則</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Antigravity</strong>　<a href="https://antigravity.google/docs/permissions/">權限設定</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> <strong>Grok Build</strong>　<a href="https://docs.grok.com/build/features/permissions">終端機</a> · <a href="https://docs.grok.com/build/agents-window/reference/permissions">桌面版</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>GitHub Copilot</strong>　<a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools">Copilot CLI</a> · <a href="https://code.visualstudio.com/docs/agents/run/approvals">VS Code</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>OpenCode</strong>　<a href="https://opencode.ai/docs/permissions/">權限設定</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Gemini CLI</strong>　<a href="https://geminicli.com/docs/reference/policy-engine/">指令規則</a></li>
</ul>

<a id="prompt-跨-cli-搬移時保留四件事"></a>
## 換一個 CLI，怎麼試同一道題？

1. 先提交練習專案，用 `git log -1 --oneline` 記下起始編號。連同 `.git` 複製兩份，各用一份。
2. 記下模型、供應商、登入方式、核准和檔案權限。**不要記錄或貼出金鑰。**
3. 兩邊給同樣的目標和可改的檔案，先看做法再授權。`/login`、`/permissions` 只在支援時使用。
4. 把編號填進 `git diff 起始編號` 比對修改，`git status --short` 看新檔。再比測試結果和未完成的事。

<details markdown="1">
<summary>展開規則檔、sandbox 與常見問題</summary>

- Claude Code 的專案規則是 `CLAUDE.md`，找不到時會改讀 `AGENTS.md`（[2.1.277 版起](https://code.claude.com/docs/en/memory#agents-md) · 2026-12-31 UTC 查核）；Codex 使用 `AGENTS.md`。OpenCode 以 `AGENTS.md` 優先，沒有時才使用 `CLAUDE.md` 相容 fallback；不要把不存在的 `OPENCODE.md` 當共通格式。
- Gemini CLI 的專案上下文與 `.gemini/` 設定依官方文件；`--sandbox`、approval mode 與 `--yolo` 的風險不同，第一次不要跳過確認。
- Codex CLI 0.180.0 起，有些允許改檔的對話（`workspace-write`）會預設由 AI 審核請求。若政策允許，在 `config.toml` 設 `approvals_reviewer = "user"`，就由你審核需要核准的請求。[官方說明](https://learn.chatgpt.com/docs/agent-approvals-security#automatic-approval-reviews) · 2026-12-26 UTC 查核
- Pi 的 project trust 不是 sandbox，官方安全文件明確提醒它依啟動使用者權限執行；需要隔離時改用容器或其他 OS 層邊界。
- Aider 官方文件說明編輯後的 git 整合與 auto-commit；先在乾淨 demo repo 觀察，確認 commit 內容再帶入工作 repo。
- goose、Hermes Agent 與其他可接 MCP／extension 的 agent，先開一個低權限、只讀取的整合；不要以 Gmail、Slack 或 production DB 作第一個外部連線。
- API key 只放在官方支援的 credential store 或環境變數；不進 repo、不進 prompt、不進截圖與 issue。費用按當日官方價格和實際 usage 計算，不按模型名稱猜測。

<a id="官方查核入口2026-08-30-utc"></a>**官方查核入口（2026-08-30 UTC）**

- [Claude Code overview](https://code.claude.com/docs/en/overview) · [permissions](https://code.claude.com/docs/en/permissions)
- [GitHub Copilot CLI](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli) <small>2026-12-22 UTC</small>
- [OpenAI Codex CLI](https://learn.chatgpt.com/docs/codex/cli)
- [OpenCode](https://opencode.ai/docs/) · [權限設定](https://opencode.ai/docs/permissions/) · [canonical repository](https://github.com/anomalyco/opencode)
- [Antigravity CLI](https://antigravity.google/product/antigravity-cli) · 免費帳號、Google AI Pro 和 Ultra 請用這個入口。[手機 App](https://antigravity.google/docs/mobile/overview/) <small>2026-12-26 UTC</small>
- [Gemini CLI](https://geminicli.com/docs/) <small>Google 帳號適用範圍查核 · 2026-12-16 UTC</small>
- [goose](https://goose-docs.ai/) · [canonical repository](https://github.com/aaif-goose/goose)
- [Aider](https://aider.chat/docs/)
- [Hermes Agent](https://hermesagent.com/docs/)
- [Grok Build](https://github.com/xai-org/grok-build) · [Cursor 改名說明](https://grok.com/news/cursor-is-now-grok-build)
- [Pi](https://pi.dev/docs/latest) · [canonical repository](https://github.com/earendil-works/pi)
- [OpenRouter FAQ](https://openrouter.ai/docs/faq) · [Ollama](https://ollama.com/)
</details>

<a id="回到-track-a"></a>
## 回到路線 B

- [B1](../tracks/cli/A1-cli-intro.md) 想清楚，做草稿
- [B2](../tracks/cli/A2-cli-workflow.md) 規則與 Skill
- [B3](../stages/05-claude-code-ecosystem.md) 接工具
- [B4](../tracks/cli/code-and-test.md) 串流程
- [B、C 共用](../stages/harness-and-loop.md) 自動檢查與 Loop
- [B5](../tracks/cli/A3-cli-production.md) 考題與交付

> 維護原則：工具、登入、價格、sandbox 與 provider 都會變動；每次改表前重查官方文件，並更新查核日。這份表保持事實欄位，不維護熱門度或主觀評分。
