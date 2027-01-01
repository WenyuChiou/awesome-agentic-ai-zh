> **繁體中文** | [简体中文](./setup-guide.zh-Hans.md) | [English](./setup-guide.en.md)

# 🚀 從零開始 — 給新手的設定指南

> [← 回主路線](../README.md)

<!-- freshness: canonical=resources/setup-guide.md; verified_on=2026-12-16; scope=install-paths,api-keys,authentication,provider-entrypoints,project-status; max_age_days=90 -->

只想先跟 AI 聊天？打開瀏覽器就可以試。想寫程式讓模型回答問題？先看下表，再跟著步驟 1、2、3 完成設定。

已經會用 Python、Git 和終端機，也知道怎麼保護 **API Key（API 金鑰）**？可以直接到 [Stage 1](../stages/01-llm-basics.md)。

## 📌 這份指南會帶你完成什麼

- 分清 Web Chat、Desktop、IDE、**CLI Agent（命令列代理）** 和 **API（應用程式介面）**，不再把它們當成同一種工具。
- 知道 **API Key（API 金鑰）** 為什麼像密碼，以及不能放在哪裡。
- 用 `uv` 裝好 Python 3.12，不必先懂套件管理。
- 複製一份 Python 程式，真的收到模型回覆。
- 知道接下來該去哪一章。

<details markdown="1">
<summary>查看時間、裝置與先備條件</summary>

- 只用 Web Chat：幾分鐘即可開始。
- 做完步驟 1–3：通常 20–40 分鐘。帳號審核、付款設定和網路狀況可能讓時間變長。
- 需要：可以安裝軟體的 Windows、macOS 或 Linux 電腦。走雲端的話，還要一個能登入後台（Console）的帳號。
- 不需要：先會寫程式、先懂 Git，或先裝整套開發軟體。

公司或學校的電腦可能不讓你安裝程式或建立金鑰。先問管理員，不要繞過限制。

</details>

<a id="-先選一扇門"></a>

## 🧭 先選你想做的事

下表列出五種用法。找到你想做的事，照著那一列的「第一個動作」試一次就好。

<div align="center" markdown="1">

| 你想做什麼 | 用什麼工具 | 第一個動作 |
|:---|:---|:---|
| 先和模型聊天 | **Web Chat**：在瀏覽器裡對話 | 開啟 [Claude](https://claude.ai)、[ChatGPT](https://chatgpt.com)、[Gemini](https://gemini.google.com) 或 [Mistral Vibe](https://chat.mistral.ai) |
| 在電腦 App 裡聊天或處理檔案 | **Desktop App**：裝在電腦上的聊天介面 | 從產品的官方下載頁安裝 |
| 寫程式時請 AI 協助 | **IDE Assistant** 就在程式碼編輯器裡 | 先看[開發者路線](../branches/for-developer.md) |
| 讓助手在指定資料夾讀檔、改檔或執行指令 | **CLI Agent** 在終端機裡工作 | 先看 [CLI 助手指南](cli-agents-guide.md) |
| 自己寫程式呼叫模型 | **API** 讓程式向模型服務發出請求 | 照著下方的步驟 1、2、3 做 |

</div>

<details markdown="1">
<summary>查看 Web、Desktop、IDE 與 CLI 的完整官方入口</summary>

下表是入口清單，不是排名。推薦度表示「這份學習地圖是否適合拿它當起點」。

<table align="center">
<thead><tr><th scope="col">類型</th><th scope="col">官方入口／專案</th><th scope="col">先知道什麼</th><th scope="col">推薦度</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Web Chat</th><td><a href="https://claude.ai"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> Claude</a></td><td>雲端聊天介面；方案與功能依帳號、地區而異</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://chatgpt.com"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../resources/ui/brands/openai.svg" alt='' width="24" height="24" align="absmiddle" /></picture> ChatGPT</a></td><td>雲端聊天介面；ChatGPT 訂閱不等於 OpenAI API 額度</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://gemini.google.com"><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt='' width="24" height="24" align="absmiddle" /> Gemini</a></td><td>雲端聊天介面；連接服務前先看資料權限</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://chat.mistral.ai"><img class="aaz-brand-icon" src="../resources/ui/brands/mistral.svg" alt='' width="24" height="24" align="absmiddle" /> Mistral Vibe</a></td><td>原名 Le Chat。想先和模型聊幾句，可以從 Vibe Work 開始。</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Desktop</th><td><a href="https://claude.com/download"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> Claude Desktop</a></td><td>Windows、macOS 和 Linux。Linux 版仍在測試，支援 Ubuntu 與 Debian</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://chatgpt.com/download"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../resources/ui/brands/openai.svg" alt='' width="24" height="24" align="absmiddle" /></picture> ChatGPT Desktop</a></td><td>平台需求以官方下載頁為準</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://gemini.google/mac"><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt='' width="24" height="24" align="absmiddle" /> Gemini for desktop</a></td><td>可下載 Windows 或 macOS 版，也可用瀏覽器開啟</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://lmstudio.ai/download">LM Studio</a></td><td>在自己的電腦上跑模型，有圖形介面。先看硬體需求和檔案權限</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">IDE／Editor</th><td><a href="https://docs.grok.com/build"><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt='' width="24" height="24" align="absmiddle" /> Grok Build（原 Cursor）</a></td><td>會用 AI 的程式編輯器。每次修改、執行指令前先看一眼</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://devin.ai/desktop">Devin Desktop（原 Windsurf）</a></td><td>Windsurf 改名後的桌面版 Coding Agent。先看工具權限和方案</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://cline.bot"><img class="aaz-brand-icon" src="../resources/ui/brands/cline.svg" alt='' width="24" height="24" align="absmiddle" /> Cline</a></td><td>裝在 VS Code 裡的 Coding Agent。先只開必要的權限</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://zed.dev/ai">Zed AI</a></td><td>Zed 編輯器內建的 AI 功能</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/features/copilot"><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt='' width="24" height="24" align="absmiddle" /> GitHub Copilot</a></td><td>GitHub、編輯器和其他地方都能用，權限各不相同</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">CLI Agent</th><td><a href="https://code.claude.com/docs/en/quickstart"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> Claude Code</a></td><td>先保留每次動手前的詢問，從小資料夾開始</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/openai/codex"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt='' width="24" height="24" align="absmiddle" /> OpenAI Codex</a></td><td>先確認它在隔離環境裡執行、動手前會問你，也看得到改了哪裡</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli"><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt='' width="24" height="24" align="absmiddle" /> Gemini CLI</a></td><td>主要供企業使用 Gemini Code Assist。個人免費帳號和 Google AI Pro／Ultra 使用者請看 Antigravity CLI</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/anomalyco/opencode"><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt='' width="24" height="24" align="absmiddle" /> OpenCode</a></td><td>能換不同廠商模型的 Coding Agent，本身不是模型</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose"><img class="aaz-brand-icon" src="../resources/ui/brands/goose.svg" alt='' width="24" height="24" align="absmiddle" /> goose</a></td><td>可以接不同廠商的模型和外掛。先縮小工具權限</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://aider.chat/docs/">Aider</a></td><td>跟 Git 綁在一起，會自動 commit。每一筆還是要自己看過</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/NousResearch/hermes-agent"><img class="aaz-brand-icon" src="../resources/ui/brands/hermes-agent.svg" alt='' width="24" height="24" align="absmiddle" /> Hermes Agent</a></td><td>什麼事都能試的助手。先在隔離環境做小任務</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
</table>

<small>Mistral Vibe 名稱查核 · 2026-12-06 UTC · <a href="https://docs.mistral.ai/vibe">Vibe 官方說明</a></small>

</details>

## 🧩 先分清七個核心詞

- **Chat Surface（聊天介面）**：你打字、貼檔案、看回覆的畫面，例如 Claude.ai。它不是模型 API。
- **API（應用程式介面）**：程式送出請求、拿回結果的入口。人通常不直接在 API 畫面聊天。
- **API Key（API 金鑰）**：讓服務知道「這個程式可以使用哪個帳號」的秘密字串。拿到它的人可能花到你的額度。
- **Environment Variable（環境變數）**：把設定交給程式看的小抽屜。程式可以讀它，不必把秘密寫進程式碼。
- **Runtime（執行環境）**：真正把東西跑起來的軟體。Python 跑程式，Ollama 在你的電腦上跑模型。
- **Package Manager（套件管理器）**：幫你安裝與執行別人寫好的套件。這份指南使用 `uv`。
- **CLI Agent（命令列代理）**：在終端機裡讀檔、改檔、執行工具的助手。它不是模型，也不是 API 服務。

## 📚 必讀與官方起點

如果你看到的畫面和步驟不同，先查下方的官方說明。

<table align="center">
<thead><tr><th scope="col">類別</th><th scope="col">官方資源</th><th scope="col">用它解決什麼</th><th scope="col">推薦度</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Claude API</th><td><a href="https://platform.claude.com/docs/en/get-started">Claude API Quickstart</a></td><td>建立金鑰、送出第一個請求</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://platform.claude.com/docs/en/api/sdks/python">Anthropic Python SDK</a></td><td>查 Python 版本、環境變數和最新寫法</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
</tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Python 工具</th><td><a href="https://docs.astral.sh/uv/getting-started/installation/">uv Installation</a></td><td>依作業系統安裝或更新 uv</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">CLI 入門</th><td><a href="https://code.claude.com/docs/en/terminal-guide">Claude Code Terminal Guide</a></td><td>第一次開終端機、切換資料夾、執行指令</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">秘密安全</th><td><a href="https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning">GitHub Secret Scanning</a></td><td>了解金鑰為什麼不能進 Git 歷史</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr></tbody>
</table>

<a id="a--申請第一個-api-key約-10-分鐘"></a>

<a id="-a--拿到第一把-api-key"></a>
## 🔑 步驟 1 — 拿到第一把 API Key

選了雲端練習？下面示範怎麼用 Claude API。它和 Claude.ai 的聊天訂閱分開計費。選了本機練習？跳過這一步，做完[步驟 2](#install-python)，再回 [Stage 1 的本機練習](../stages/01-llm-basics.md#第一次練習怎麼開始)。

1. 開啟 [Claude Console](https://platform.claude.com/)。
2. 進入 **API Keys**，建立練習用的個人金鑰。把 **Linked account** 設為自己，範圍限於一個工作區（workspace）。
3. 選擇合適的短期限。若只能用組織範圍的金鑰，請先按[官方說明](https://platform.claude.com/docs/en/manage-claude/api-keys)補上 `anthropic-workspace-id` 標頭。下方範例使用單一工作區的金鑰。
4. 複製金鑰，先放進密碼管理器。別貼到聊天視窗。
5. 先在 Console 看帳單和用量。能設花費上限或提醒，就先設一個小額，再開始呼叫 API。

**API Key 三不規則：**

- **不貼**到聊天、群組、信件、GitHub issue 或截圖。
- **不寫**進程式碼，也不進 Git 歷史。
- **不共用**。一個專案用一把，不用了就撤銷。

<details markdown="1">
<summary>想用其他廠商的 API，或在自己的電腦上跑模型？</summary>

下表是官方入口。價格、免費額度和可用模型常變，請點進官方頁查看。

<table align="center">
<thead><tr><th scope="col">類型</th><th scope="col">官方入口</th><th scope="col">相容性與限制</th><th scope="col">推薦度</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Cloud API</th><td><a href="https://platform.openai.com/docs/quickstart">OpenAI API</a></td><td>ChatGPT 訂閱和 API 分開計費</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://ai.google.dev/gemini-api/docs/openai">Gemini API</a></td><td>可以沿用 OpenAI 的套件，做法看官方說明</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://docs.api.nvidia.com/nim/reference/llm-apis">NVIDIA NIM</a></td><td>每個網址支援的格式和模型不同，先查官方頁</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://api-docs.deepseek.com/">DeepSeek API</a></td><td>可以沿用 OpenAI 的套件</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://platform.kimi.com/docs/api/overview">Kimi API</a></td><td>地區、網址和模型以官方 Console 為準</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://help.aliyun.com/en/model-studio/base-url">Alibaba Model Studio／Qwen</a></td><td>每個地區的網址不同。可以沿用 OpenAI 的套件</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://docs.z.ai/api-reference/introduction">Z.ai／GLM API</a></td><td>網址以官方文件為準</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">本機 Runtime</th><td><a href="https://docs.ollama.com/api/openai-compatibility">Ollama</a></td><td>可以沿用 OpenAI 的套件，但只支援一部分功能。要另外下載模型</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr></tbody>
</table>

在自己的電腦上跑模型，沒有 API 帳單。硬體、電費、下載時間和檔案安全還是要自己顧。完整做法看 [Cookbook 的本機模型教學](cookbook.md#6-用自己電腦上的模型改程式)。

**想確定資料只留在自己的電腦？** 建議先看這兩份說明。

- Ollama 也有[雲端模型](https://docs.ollama.com/cloud)。只想用本機，依[常見問題](https://docs.ollama.com/faq)設定 `disable_ollama_cloud` 或 `OLLAMA_NO_CLOUD=1`。
- LM Studio 下載好模型後可以[離線使用](https://lmstudio.ai/docs/app/offline)。哪些功能會連網，看[隱私說明](https://lmstudio.ai/app-privacy)。

這份教材的練習主要用這幾個本機模型：Stage 1–2 用 `gemma4:e4b`，C1–C4 用 `qwen2.5:3b`，C2–C4 找資料再加 `qwen3-embedding:0.6b`，C4 的選做練習用 `qwen3.5:4b`。這是教材的預設，不是模型排名。

</details>

<a id="b--裝本機環境約-10-分鐘"></a>

<a id="-b--裝好-python-執行環境"></a>

<a id="install-python"></a>

## 📦 步驟 2 — 裝好 Python 執行環境

這裡用 `uv` 同時管理 Python 與套件。先安裝 `uv`：

macOS、Linux 或 WSL：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows PowerShell：

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

關掉終端機再重開，依序貼上：

```bash
uv --version
uv python install 3.12
uv run --python 3.12 python --version
```

最後一行看到 `Python 3.12` 就裝好了。

- 從 Stage 1 或 Python 範例過來的，可以回去繼續。
- 想試雲端模型，到步驟 3 跑 `hello-claude.py`。它需要 API 金鑰，會計費。
- 要做路線 C 的 C1，接著建立下方的虛擬環境。

<details markdown="1">
<summary>安裝失敗時，查看各作業系統替代方式</summary>

- Windows 可使用 `winget install --id=astral-sh.uv -e`。
- macOS 可使用 `brew install uv`。
- 也可以從 [uv 官方安裝頁](https://docs.astral.sh/uv/getting-started/installation/)下載安裝檔。
- 公司電腦擋下安裝程式？先停下來問管理員，別關掉防護軟體。

已經有 Python 3.10–3.14 也沒關係，`uv` 會自己找。上面的指令只是讓大家都用同一版 3.12。

</details>

<a id="stage-3"></a>
### 做 C1 之前：建立虛擬環境

還沒有專案檔案？到 [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 選 **Code → Download ZIP** 並解壓縮。

在專案最外層（看得到 `examples/stage-3` 的資料夾）開終端機。還沒有 `.venv` 的話，執行一次這行，建立虛擬環境。練習用的套件只會裝在這個專案裡。

```bash
uv venv --python 3.12 --seed .venv
```

每次重開終端機，都要回到專案最外層，選一行啟用環境。

- macOS／Linux（bash、zsh）用 `source .venv/bin/activate`
- Windows PowerShell 用 `.\.venv\Scripts\Activate.ps1`
- Windows 命令提示字元（cmd）用 `.venv\Scripts\activate.bat`

如果 PowerShell 不允許執行腳本，請改開命令提示字元（cmd）。回到專案最外層，執行上面 cmd 那一行。cmd 沒有 `cp`，練習要複製檔案時，用檔案總管就好。

在剛才的視窗執行 `python -m pip --version`，確認路徑包含 `.venv`，版本顯示 `python 3.12`。回到 [C1](../stages/03-tool-use-and-hello-agent.md)，用同一個終端機做練習。

<a id="c--跑第一個-hello-claudepy約-5-分鐘"></a>

<a id="-c--跑第一個-hello-claudepy"></a>
## 💻 步驟 3 — 跑第一個 `hello-claude.py`

### 1. 建立練習資料夾

PowerShell、macOS 和 Linux 的終端機都能用：

```bash
mkdir my-first-llm
cd my-first-llm
```

用文字編輯器（例如 VS Code）在 `my-first-llm` 資料夾建立以下檔案。存檔時保留完整檔名，別加 `.txt`。

### 2. 先建立 `.gitignore`

建立名為 `.gitignore` 的檔案，貼上：

```gitignore
.env
__pycache__/
*.pyc
```

先排除 `.env`，再放金鑰，比較不會不小心存進 Git。

### 3. 再建立 `.env`

建立名為 `.env` 的檔案，把 `PASTE_YOUR_KEY_HERE` 換成你的金鑰。這個檔案別分享，也別 commit。

```dotenv
ANTHROPIC_API_KEY=PASTE_YOUR_KEY_HERE
```

### 4. 複製 Python 程式

建立 `hello-claude.py`：

```python
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic()  # 從 ANTHROPIC_API_KEY 讀取金鑰

message = client.messages.create(
    model="claude-sonnet-5-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "請用一句話介紹你自己。"}],
)

for block in message.content:
    if block.type == "text":
        print(block.text)
```

### 5. 直接執行

```bash
uv run --python 3.12 --with anthropic --with python-dotenv python hello-claude.py
```

看到模型印出一句介紹，就代表 Python、套件、金鑰和網路都接通了。程式把輸出限制在 1,024 個詞元，這一次最多約 1 美分。

<details markdown="1">
<summary>查看常見錯誤與安全復原</summary>

<div align="center" markdown="1">

| 你看到什麼 | 通常代表什麼 | 先做什麼 |
|:---|:---|:---|
| `401`、`authentication_error` 或 `Could not resolve authentication method` | 金鑰沒讀到、失效或貼錯 | 先確認檔名是 `.env`，不是 `.env.txt`。還是不行，就撤銷舊金鑰，換一把新的 |
| `429`／`rate_limit_error` | 呼叫太頻繁，或已達支出上限 | 先看錯誤訊息和 Console 用量。若有 `retry-after`，等指定時間再試。若已達支出上限，等額度恢復再試 |
| `ModuleNotFoundError` | 少了套件 | 複製整行 `uv run --with …`，不要只跑 `python hello-claude.py` |
| 找不到 `uv` | 終端機還不知道 `uv` 裝好了 | 關掉終端機再重開。還是找不到，看 uv 官方安裝頁 |
| 連線錯誤 | 網路、防火牆或服務暫時有問題 | 先看服務商的狀態頁。公司或學校網路請問管理員 |

</div>

金鑰出現在 Git、聊天或截圖過？只刪掉文字不夠，請立刻到 Console 撤銷，換一把新的。

</details>

<a id="d--第一次裝-claude-code約-10-分鐘stage-5--for-developer-會用到"></a>

<a id="-d--第一次開-claude-code"></a>
## 🤖 選做 — 第一次開 Claude Code

路線 B 會用到 Coding Agent，Claude Code 是其中一個選擇。照下面安裝，不用先裝 Node.js。

macOS、Linux 或 WSL：

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Windows PowerShell：

```powershell
irm https://claude.ai/install.ps1 | iex
```

裝好後先跑 `claude --version`，再到一個小型練習資料夾執行 `claude`。其他安裝法看[官方安裝說明](https://code.claude.com/docs/en/installation)。

<details markdown="1">
<summary>查看登入、系統需求與第一份 CLAUDE.md</summary>

Claude Code 要付費方案、Console 帳號，或官方支援的雲端服務才能用。免費的 Claude.ai 方案不包含。執行 `claude` 後照瀏覽器的提示登入，各種帳號的差別看[登入說明](https://code.claude.com/docs/en/authentication)。

電腦要有 4 GB 以上記憶體和網路，Windows、macOS、Linux 都可以。Windows 直接用 PowerShell 就好，需要 Linux 工具或隔離環境時再考慮 WSL 2。

也可以在專案最外層放一份 `CLAUDE.md`，寫下你的規則：

```markdown
# 這個專案要做什麼
這是一個學習用的小專案。

# 工作規則
- 先說明要改哪些檔案，再開始修改。
- 不要讀取或改寫 `.env`。
- 不要自動 commit；完成後讓我先看 diff。
- 刪檔、安裝套件或連網前先問我。

# 完成條件
- 跑過跟這次修改有關的測試。
- 說明改了什麼、測了什麼、還有什麼風險。
```

`CLAUDE.md` 只是提醒，擋不住它動手。動手前的詢問、版本紀錄和自己看過一遍，都要留著。

</details>

<a id="e--第一個-skill-範例約-5-分鐘stage-53-會用到"></a>

<a id="-e--建立第一個-skill"></a>
## 🛠 選做 — 建立第一個 Skill

**Skill（技能包）** 是一個資料夾，寫好名稱、什麼時候用、怎麼做，下次就能重複用。它不會幫你擋下危險動作。

先建立 `.claude/skills/hello-skill/SKILL.md`。測試時，分開看兩件事。回覆有兩種語言嗎？工具有記錄這次用到 `hello-skill` 嗎？

<details markdown="1">
<summary>查看可直接複製的 SKILL.md</summary>

```markdown
---
name: hello-skill
description: 當使用者明確請你打招呼時，用兩種語言回覆。
---

當使用者請你打招呼時：

1. 先用繁體中文打個招呼。
2. 再用英文打個招呼。
3. 不讀檔、不連網、不執行其他工具。
```

在這個專案開啟 `claude`，輸入「請跟我打個招呼」。先看回覆是否先用繁體中文、再用英文，並確認沒有其他動作。

再查這次的使用紀錄，看看有沒有列出 `hello-skill`。如果工具沒有顯示紀錄，就只記下回覆是否符合預期。光看回答，無法確定助手用了哪個 Skill。

換個說法再試一次，例如「請向新同事打招呼」。

想多了解，看 [B3 5.3 — Skills](coding-agent-reference.md#53--skillsclaude-code-的行為層-claude-code-生態最關鍵的一層)，更多範例看 [Cookbook](cookbook.md)。

</details>

## ✅ 完成檢查

做到下面任一條，就可以離開這份指南，不必把所有入口都裝完：

- 我已經能在 Web Chat 完成一次對話，而且知道它不是 API。
- 我完成步驟 1、2、3，看到 `hello-claude.py` 印出模型回覆。
- 我選擇 CLI 路徑，能說出 CLI Agent 的工作資料夾與權限範圍。

還要確認：

- 金鑰沒有出現在程式碼、Git、聊天或截圖裡。
- 我知道怎麼撤銷金鑰，也知道 API 費用和聊天訂閱是分開的。
- 助手自動做完的事，我還是會看改了哪裡，也會跑測試。

<a id="接下來去哪"></a>
## 🚀 接下來去哪

<div align="center" markdown="1">

| 你現在想做什麼 | 下一站 |
|:---|:---|
| 認識模型、詞元和上下文視窗 | [Stage 1 — 認識語言模型](../stages/01-llm-basics.md) |
| 直接學怎麼寫提示詞 | [Stage 2 — 提示詞設計](../stages/02-prompt-engineering.md) |
| 用終端機裡的助手工作 | [B1 — 想清楚](../tracks/cli/A1-cli-intro.md) |
| 把工具接給助手，看各家還能做什麼 | [B3 — 接工具](../stages/05-claude-code-ecosystem.md) |
| 用自己電腦上的模型 | [Cookbook：本機模型教學](cookbook.md#6-用自己電腦上的模型改程式) |
| 還分不清 OpenRouter、Ollama、OpenCode 或 Pi | [名詞表：先分清五種工具身分](glossary.md#-先分清五種工具身分) |

</div>

<small>安裝方式、登入和工具入口查核於 2026-12-16 UTC。</small>
