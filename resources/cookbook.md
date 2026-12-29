# Cookbook — 把概念變成真的成果

> **繁體中文** | [简体中文](./cookbook.zh-Hans.md) | [English](./cookbook.en.md)

<!-- freshness: canonical=resources/cookbook.md; verified_on=2026-12-16; scope=skills,mcp,documents,gemini-notebook,zotero,local-runtime,cli-tools; max_age_days=90 -->

想先試試筆記裡的步驟管不管用？在聊天視窗貼給助手就可以了。[A3](../branches/for-everyday-users.md#make-a-skill) 用回覆客戶改期信做示範。想把步驟存在專案裡，讓助手下次也能照著做，就從下方第一個範例開始。

想接上工具，先看 [B4 的示範](../stages/05-claude-code-ecosystem.md)。想比較 OpenRouter、Pi、OpenCode 和 Ollama，請看 [CLI 助手指南](cli-agents-guide.md)。

## 📌 這份 Cookbook 幫你做什麼

每個 **Recipe（實作範例）** 都會說明要做什麼、第一步怎麼做，以及完成後要檢查什麼。你可以挑一項來試。

- 一份可以反覆使用的工作步驟。
- 一個能被 Agent 呼叫的小工具。
- 一份文件、研究筆記或文獻流程。
- 一個在自己電腦上運作的 CLI Agent。

**Skill（技能）** 告訴助手要照哪些步驟做。**MCP Server（MCP 伺服器）** 讓助手接上工具。**Coding Agent（程式開發助手）** 能幫你讀檔、改檔和檢查結果。

## 🧭 先選一份 recipe

<div align="center" markdown="1">

| 你想完成什麼 | 從哪裡開始 | 主要風險 |
|:---|:---|:---|
| 請 Claude 整理專案裡改過的地方 | [1. 第一個 Skill](#1-寫你的第一個-skill) | 規則寫得太模糊 |
| 讓 Agent 呼叫自己的 Python 工具 | [2. 第一個 MCP server](#2-寫你的第一個-mcp-server) | 把不該開的權限交出去 |
| 產生 Word／Excel／PowerPoint／PDF | [3. 產生文件](#3-產生-wordexcelpowerpoint-和-pdf) | 沒有打開成品人工檢查 |
| 從自己的資料得到有引用的答案 | [4. Gemini Notebook](#4-問自己的資料答案附出處gemini-notebook) | 社群整合可能突然失效 |
| 從 Zotero 搜尋或整理文獻 | [5. Zotero](#5-從-zotero-找文獻整理文獻) | 寫入前沒有預覽變更 |
| 用本機模型協助修改程式 | [6. 本機模型](#6-用自己電腦上的模型改程式) | 模型能力或電腦記憶體不足 |

</div>

## 🧩 六個核心詞

- **Recipe（實作範例）** 帶你一步步完成一件事，最後還能自己檢查結果。
- **Skill（技能）** 把可重複使用的步驟寫進 `SKILL.md`，助手需要時才讀取。
- **MCP Server（MCP 伺服器）** 讓助手用得上程式、資料或服務。它可以提供工具（tool）、資源（resource）或提示詞（prompt）。
- **Community Integration（社群整合）**：不是產品官方提供的橋接工具。可以很好用，但上游一改就可能壞。
- **Model Runtime（模型執行環境）**：真正載入並執行模型的程式，例如 Ollama；它不是 Coding Agent。
- **Coding Agent（程式開發助手）**：讀檔、改檔、跑指令並反覆檢查結果的助手，例如 Claude Code、OpenCode、Pi 或 Aider。

<details markdown="1">
<summary>⏱️ 展開：時間、環境與安全底線</summary>

- 每份 recipe 約 20–50 分鐘；先完成最短路徑，再做進階選項。
- 用到 Git、Python 3.11+ 或 Node.js 時再安裝。Node.js 請選仍受支援的 LTS（長期支援）版本。
- 練習只用測試資料。不要把密碼、API key、未公開論文或私人文件貼進不信任的工具。
- 任何會刪除、寄送、發布或大量改檔的動作，都要先看 diff 或 preview。

</details>

---

## 1. 寫你的第一個 Skill

**成果：** 寫一份專案共用的 `SKILL.md`，請 Claude Code 照著做一次，列出還沒提交的修改和可能的風險。

這個範例用 Git 比對檔案改了哪些地方。先準備 Git 和 Claude Code，再用終端機開啟一個用 Git 管理的測試專案。在專案根目錄執行下面的指令，建立資料夾。

```bash
mkdir -p .claude/skills/summarize-changes
```

<details markdown="1">
<summary>展開完整步驟、測試與常見問題</summary>

建立 `.claude/skills/summarize-changes/SKILL.md`：

```markdown
---
name: summarize-changes
description: Summarize uncommitted changes and flag risks. Use when the user asks what changed or requests a diff review.
---

## Instructions

1. Check git status --short, git diff and git diff --cached. Flag untracked files by name only.
2. Explain the change in three short bullets.
3. List risks, missing tests, and files that should not be committed.
4. If there is no diff, say so. Do not invent changes.
```

啟動 Claude Code 後輸入：

```text
/summarize-changes
```

也可以問「我剛剛改了什麼？」測試自動觸發。一般模式會在同一個工作階段讀取新增或修改的 `SKILL.md`。找不到新技能時，先試 `/reload-skills`。

成功標準：回答真的根據目前 diff，而且有說「哪裡可能出錯」。

常見問題：

<div align="center" markdown="1">

| 症狀 | 先檢查什麼 |
|:---|:---|
| `/summarize-changes` 不存在 | 路徑是否正好是 `.claude/skills/summarize-changes/SKILL.md` |
| 常常亂觸發 | `description` 是否清楚寫出「何時使用」 |
| 指令太長 | 把背景資料搬到同資料夾的參考檔，需要時再讀 |

</div>

想先試用這個 Skill，可以只放在目前的專案裡。要在自己的其他專案沿用，再考慮放到個人目錄 `~/.claude/skills/<name>/SKILL.md`（把 `<name>` 換成技能名稱）。放在哪裡都要先看過內容和需要的權限。

<div align="center" markdown="1">

| 容易混淆的東西 | 它解決什麼 | 何時使用 |
|:---|:---|:---|
| 一次性 Prompt | 只交代眼前這一次任務 | 做法不會重複使用 |
| **Skill** | 保存「遇到這種工作要怎麼做」 | 同一做法會在專案裡反覆出現 |
| **MCP Server** | 提供新的 typed tool、資料或服務 | Agent 需要呼叫外部程式或 API |

</div>

Skill 可以指揮 Agent 使用既有工具，但 Skill 本身不是新的 API。不要再用「Skill 不能讀檔、MCP 才能讀檔」這種過度簡化來分兩者。

想做正式 eval，可用固定的「應觸發／不應觸發」句子測 description，再檢查回答是否遵守四個步驟。

</details>

---

## 2. 寫你的第一個 MCP server

**成果：** 做出一個兩數相加的 MCP tool，並讓 Claude Code 看見它。

這一頁的 `python` 指令，都要先啟用虛擬環境。還沒有的話，先[安裝 uv 和 Python 3.12](setup-guide.md#install-python)，再[建立虛擬環境](setup-guide.md#stage-3)。接著安裝目前穩定的 MCP SDK：

```bash
python -m pip install "mcp>=2,<3"
```

<details markdown="1">
<summary>展開 server 程式、連線方式與錯誤排查</summary>

建立 `server.py`：

```python
from mcp.server import MCPServer

mcp = MCPServer("hello-mcp")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


if __name__ == "__main__":
    mcp.run()
```

為什麼只要寫這幾行？範例用的 MCP v2 套件會讀取參數的**型別提示**（type hint），產生輸入規格。它也把函式的**說明文字**（docstring）當成工具介紹，並把結果轉成 MCP 的回傳格式。名稱、型別或說明寫錯，助手就可能選錯工具或傳錯資料。

把這個本機 stdio server 加進 Claude Code：

```bash
claude mcp add --transport stdio hello-mcp -- python server.py
claude mcp get hello-mcp
```

進 Claude Code 後問：「用 `add` 算 27 + 15。」成功時應得到 `42`，而且你能在 tool call 記錄看見參數。

MCP v2 的高階 class 是 `MCPServer`，正確 import 是 `from mcp.server import MCPServer`。舊的 `FastMCP` 教學與舊 import 路徑不要混用。

安全底線：

- tool 只收完成任務需要的參數。
- 檔案工具限制可讀寫目錄。
- 寫入、付款、寄信或刪除動作先要求人工核准。
- 第三方 MCP server 會接觸你的資料；安裝前先看來源與權限。

<div align="center" markdown="1">

| Transport | 適合哪裡 | 驗證提醒 |
|:---|:---|:---|
| **stdio** | 同一台電腦上的 Claude Code／desktop host | 第一個 server 用這條；通常不在 transport 內做 OAuth |
| **Streamable HTTP** | 遠端、多人或服務化部署 | 依現行 MCP authorization 規格設計身份驗證；不要照抄舊 HTTP＋SSE 教學 |

</div>

需要 API key 時，從環境變數讀取，不要把 secret 寫進 `server.py`、設定檔範例或 Git。

若 `claude mcp get` 顯示失敗，先直接跑 `python server.py` 看 import error，再確認 `--` 後面的啟動指令與 Python 環境一致。

</details>

---

<a id="3-office-docs-workflow"></a>
## 3. 產生 Word、Excel、PowerPoint 和 PDF

**成果：** 用一份測試資料產生文件，再用真正的 Office／PDF 閱讀器打開檢查。

先取得 Anthropic 的官方參考實作：

```bash
git clone --depth 1 https://github.com/anthropics/skills.git anthropic-skills-reference
```

<details markdown="1">
<summary>展開 skill 安裝、範例 prompt 與品質檢查</summary>

`anthropics/skills` 的 `docx`、`xlsx`、`pptx`、`pdf` 四個資料夾各有一份 Apache-2.0 授權。先讀你下載的版本裡的 `LICENSE.txt` 與 `SKILL.md`，確認需要哪些程式。

要在專案內試一個 skill，請把那個 skill 本身放到正確層級，不要把整個 repo 多包一層：

```bash
mkdir -p .claude/skills
cp -R anthropic-skills-reference/skills/docx .claude/skills/docx
```

PowerShell 可改用：

```powershell
New-Item -ItemType Directory -Force .claude/skills
Copy-Item -Recurse anthropic-skills-reference/skills/docx .claude/skills/docx
```

四個資料夾不是同一件事。先只安裝你要練習的那一個：

<div align="center" markdown="1">

| Skill | 第一個小任務 | 完成時要檢查 |
|:---|:---|:---|
| `docx` | 把測試資料做成一頁摘要 | 標題、段落、表格與分頁 |
| `xlsx` | 算出一小張表的合計並保留公式 | 公式、儲存格型別與數值 |
| `pptx` | 依 3 點大綱做 3 張投影片 | 文字沒有溢出，圖片與來源正確 |
| `pdf` | 從公開 PDF 摘出 3 個主張 | 頁碼、引用與原文能對上 |

</div>

可直接複製的 DOCX 任務：

```text
用我提供的測試資料做一份一頁 DOCX 摘要。
保留標題、三個重點與來源欄；沒有資料就標「待補」，不要猜。
完成後重新打開檔案，確認沒有截字、空白頁或壞掉的表格。
```

檢查順序：內容正確 → 公式／數字正確 → 版面沒有溢出 → 檔案可重新開啟。只看到「檔案已建立」不算完成。

如果 skill 沒出現，確認路徑是 `.claude/skills/docx/SKILL.md`。Claude 產品內建的文件能力與你 clone 下來的參考版本可能不同，所以不要宣稱兩者一定產生完全相同的結果。

</details>

---

<a id="4-gemini-notebook-workflow"></a>
## 4. 問自己的資料，答案附出處（Gemini Notebook）

**成果：** 放入自己的來源，取得有引用、可以回頭核對的答案。

Google 已把 NotebookLM 更名為 **Gemini Notebook**；部分套件與網址仍保留舊名。先從官方網頁完成一次：

```bash
python -m webbrowser https://notebooklm.google.com
```

上傳兩份公開文件後問：「這兩份來源同意什麼？不同意什麼？每點附來源。」先點引用確認真的對得上原文，再考慮自動化。

<details markdown="1">
<summary>展開社群 CLI 自動化路徑：notebooklm-py</summary>

`notebooklm-py` 是社群工具，透過 Google 未公開的介面操作 Gemini Notebook。介面可能隨時改變。先用測試資料練習，並保留網頁操作的做法。

```bash
uv tool install "notebooklm-py[browser]"
notebooklm login
notebooklm auth check --test --json
notebooklm create "My Research"
notebooklm use NOTEBOOK_ID
notebooklm source add ./paper.pdf
notebooklm ask "列出三個主要主張，每點附來源。"
```

要讓 Claude Code 或其他支援 Agent Skills 的工具使用它：

```bash
notebooklm skill install
```

登入會打開瀏覽器並保存驗證狀態。不要把 cookie、token 或個人瀏覽器資料提交進 Git。

</details>

<details markdown="1">
<summary>展開另一個瀏覽器 skill 與排錯提醒</summary>

[`PleasePrompto/notebooklm-skill`](https://github.com/PleasePrompto/notebooklm-skill) 已封存（2026-09-10 UTC 查核），不再提供更新或支援。它展示用瀏覽器查詢 notebook 的歷史做法，並非 Google 官方整合；新流程請用官方網頁，或另行評估上面的 `notebooklm-py`。

選擇方式：

<div align="center" markdown="1">

| 需求 | 較適合的入口 |
|:---|:---|
| 只想可靠閱讀與人工核對 | Gemini Notebook 官方網頁 |
| 想批次新增來源、問答或匯出 | `notebooklm-py` CLI |
| 想研究早期瀏覽器 Skill 設計 | `notebooklm-skill`（已封存，只作歷史參考） |

</div>

遇到登入失效，先回官方網頁確認帳號能正常使用，再依社群專案自己的 auth 指令重新登入。不要用大量重試繞過 Google 的限制。

</details>

---

<a id="5-zotero-workflow"></a>
## 5. 從 Zotero 找文獻、整理文獻

**成果：** 從本機 Zotero 找到文獻；需要寫入時，先看到並核准變更。

在 Zotero 開啟「Settings → Advanced → Allow other applications on this computer to communicate with Zotero」，再測試：

```bash
curl http://localhost:23119/api/
```

<details markdown="1">
<summary>展開搜尋、Zotero 10+ 寫入授權與安全做法</summary>

本機 API（`http://localhost:23119/api/`）離線可用，不受 Web API 速率限制。啟用後，本機程式可以直接讀取你的文獻庫。請勿把連接埠開放給其他電腦。Zotero 10+ 支援 `POST`、`PUT`、`PATCH` 和 `DELETE`。

寫入前，應用程式要從讀取回應取得 `Zotero-Server-ID`，用這個標頭向 `/api/local/authorize` 要求授權，並在每次寫入時帶上它。你在 Zotero 視窗核准後，程式會取得一把獨立於 Web API 的 **local API key**。這把金鑰能改動你有權編輯的文獻庫。

1. 第一次只做讀取與搜尋。
2. 寫入前列出預計新增、移動或刪除的項目。
3. 讓使用者在 Zotero 視窗核准。
4. 練習後到 Settings → Advanced 按 **Clear Write Authorizations** 撤銷 remembered key。

配合 [`WenyuChiou/zotero-skills`](https://github.com/WenyuChiou/zotero-skills) 時，可先複製這句：

```text
只搜尋，不要修改：找出我 Zotero 裡 2024 年後與 multi-agent evaluation 有關的文獻。
列出 title、year、DOI 和 Zotero item key；找不到的欄位標「未提供」。
```

第二次才試寫入，而且先要求 preview：

```text
準備把剛才的結果加入「agent-evals」collection。
先列出要加入的 item key，保留原有分類。等我核准後再寫入。
```

遇到 `403`，檢查本機 API 是否開啟。遇到 `401`，檢查寫入金鑰。`428` 表示缺少 `Zotero-Server-ID`。若因識別碼不符收到 `412`，先停止寫入，確認連到正確的文獻庫，再重新讀取資料。

</details>

---

<a id="6-本機-llm--cli-agent-快速-walkthrough"></a>
## 6. 用自己電腦上的模型改程式

**成果：** 讓 Coding Agent 使用你電腦上的模型，完成一個可用 Git 回復的小改動。

先安裝 [Ollama](https://ollama.com/) 並下載目前的輕量模型：

```bash
ollama pull gemma4:e4b
```

先分清它們是什麼：

<div align="center" markdown="1">

| 名稱 | 它的工作 | 它不是什麼 |
|:---|:---|:---|
| **Ollama** | 在本機載入並執行模型的 runtime | 不會自己讀 repo、改檔或跑測試 |
| **OpenRouter** | 用一個 API 帳戶路由多家雲端模型與 provider | 不是本機模型，也不是終端機 Coding Agent |
| **OpenCode／Pi／Aider** | 讀檔、改檔、跑指令的 Coding Agent | 本身不是模型；仍要接本機或雲端模型 |
| **Claude Code** | 使用 Claude 的 Coding Agent | [Ollama 也能連接 Claude Code](https://docs.ollama.com/integrations/claude-code)。先確認選的是本機模型，並檢查工具支援 |

</div>

<details markdown="1">
<summary>展開主要路徑：OpenCode＋Ollama</summary>

先在終端機進入由 Git 管理的練習資料夾，用 `git status` 確認沒有待處理的變更。啟動 Ollama 後，安裝並開啟 OpenCode。已安裝的人只跑第二行。在 Windows PowerShell 裡，先裝 [Node.js](https://nodejs.org/)，再把第一行換成 `npm install -g @opencode/cli`。

```bash
curl -fsSL https://opencode.ai/v2/install | bash
opencode
```

OpenCode 會到 `http://127.0.0.1:11434` 尋找 Ollama。輸入 `/models`，選擇 `ollama/gemma4:e4b`，再貼上這段。

```text
只修改 README.md：新增一行「Local agent test」。
先說你要改哪裡；修改後顯示 diff，不要 commit。
```

成功標準：只有 README 被改、diff 符合要求、`git status` 沒有陌生檔案。模型小時，任務也要小；一次只改一件事。

</details>

<details markdown="1">
<summary>展開 Aider 替代路徑、Pi／OpenRouter 入口與排錯</summary>

先[啟用虛擬環境](setup-guide.md#stage-3)。Aider 官方建議用 `aider-install` 安裝。Ollama 的模型名稱前面要加 `ollama_chat/`：

```bash
python -m pip install aider-install
aider-install
aider --model ollama_chat/gemma4:e4b
```

其他入口：

- [Pi](https://github.com/earendil-works/pi) 是可擴充的 Agent harness 與 Coding Agent；它預設繼承啟動者權限，敏感專案要另外使用 sandbox 或 container。
- [OpenRouter](https://openrouter.ai/docs/quickstart) 提供多模型統一 API 與 provider routing；它會產生雲端費用，資料政策也取決於所選 provider。
- [CLI 助手指南](cli-agents-guide.md)說明何時選 Claude Code、OpenCode、Pi、Aider、OpenRouter 或本機 runtime。

常見問題：

<div align="center" markdown="1">

| 症狀 | 先做什麼 |
|:---|:---|
| 找不到 Ollama model | 跑 `ollama list`，確認 tag 正好是 `gemma4:e4b` |
| 回答很慢或記憶體不足 | 改用 `gemma4:e2b`，並縮小任務與 context |
| Agent 改太多檔案 | 立即停止，查看 `git diff`；把任務縮成一檔一改 |
| tool calling 不穩 | 改用 C1 建議、且確認支援 tool calling 的模型 |

</div>

</details>

---

## 📚 必修閱讀

這些是上面指令的事實來源，不需要一次讀完；做哪份 recipe，就先讀那一列。

<small>資料查核：2026-12-16 UTC</small>

<div align="center" markdown="1">

| 來源 | 先看什麼 | 編輯評分 |
|:---|:---|:---|
| [Claude Code — Skills](https://code.claude.com/docs/en/skills) | 路徑、觸發方式與 live change detection | ⭐⭐⭐⭐⭐ |
| [MCP Python SDK v2 — What’s new](https://github.com/modelcontextprotocol/python-sdk/blob/main/docs/whats-new.md) | `MCPServer` import 與 v1→v2 差異 | ⭐⭐⭐⭐⭐ |
| [Anthropic Skills](https://github.com/anthropics/skills) | Skill 結構與文件 skill 的授權 | ⭐⭐⭐⭐⭐ |
| [Google — NotebookLM is now Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/) | 產品新名稱與延續關係 | ⭐⭐⭐⭐⭐ |
| [Zotero Local API](https://www.zotero.org/support/dev/web_api/v3/local_api) | 本機 API、寫入授權與撤銷 | ⭐⭐⭐⭐⭐ |
| [OpenCode](https://opencode.ai/docs/) | 安裝、`opencode` 指令與本機模型連線 | ⭐⭐⭐⭐⭐ |
| [Aider＋Ollama](https://aider.chat/docs/llms/ollama.html) | 正確安裝與 `ollama_chat/` prefix | ⭐⭐⭐⭐⭐ |
| [Ollama — Gemma 4](https://ollama.com/library/gemma4) | `e2b`／`e4b` tag 與硬體選擇 | ⭐⭐⭐⭐⭐ |

</div>

## ⭐ 精選 Projects 與學習資源

評分是本專案的教學適合度，不是 GitHub stars，也不保證永遠不變。

<table align="center">
  <thead><tr><th scope="col">分類</th><th scope="col">Project／資源</th><th scope="col">適合做什麼</th><th scope="col">限制</th><th scope="col">評分</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Skills</th><td><a href="https://agentskills.io">Agent Skills standard</a></td><td>理解跨工具共用的 skill 格式</td><td>各產品仍有自己的擴充欄位</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/anthropics/skills">skills</a></td><td>閱讀成熟 skill 範例</td><td>四個文件技能各附 Apache-2.0 授權</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">MCP</th><td><a href="https://modelcontextprotocol.io/specification">MCP specification</a></td><td>查 protocol 的正式定義</td><td>入門不用從頭讀完</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/modelcontextprotocol/python-sdk">MCP Python SDK</a></td><td>用 Python 寫 server／client</td><td>注意 v1 與 v2 教學不可混用</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">文件</th><td><a href="https://github.com/anthropics/skills/tree/main/skills/docx">Anthropic DOCX skill</a></td><td>學複雜文件 skill 的結構</td><td>只示範一種檔案，所以比上面整個 skills 專案少一星。先看授權和需要哪些程式</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/anthropics/skills/tree/main/skills/xlsx">Anthropic XLSX skill</a></td><td>學試算表分析與輸出流程</td><td>同樣少一星。成品仍要用試算表軟體檢查</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Gemini Notebook</th><td><a href="https://github.com/teng-lin/notebooklm-py">notebooklm-py</a></td><td>批次來源、問答與 artifact 匯出</td><td>非官方、未公開 API 可能改變</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/PleasePrompto/notebooklm-skill">notebooklm-skill</a></td><td>研究早期瀏覽器 Skill 設計</td><td>已封存；非官方，只作歷史參考</td><td align="center" valign="middle">⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Zotero</th><td><a href="https://github.com/WenyuChiou/zotero-skills">zotero-skills</a></td><td>從 Agent 搜尋與整理 Zotero</td><td>寫入前一定先 preview</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/WenyuChiou/research-hub">research-hub</a></td><td>串接 Zotero、Obsidian 與研究流程</td><td>比單一 recipe 更進階</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/MuiseDestiny/zotero-gpt">zotero-gpt</a></td><td>在 Zotero 內閱讀時對話</td><td>plugin 路徑和外部 Agent 不同</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">本機／CLI</th><td><a href="https://github.com/anomalyco/opencode">OpenCode</a></td><td>連本機或雲端模型改程式</td><td>先檢查 provider 與 permission 設定</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/earendil-works/pi">Pi</a></td><td>可擴充的 coding harness／CLI</td><td>預設沒有內建權限隔離</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="https://github.com/Aider-AI/aider">Aider</a></td><td>以 Git 為中心的結對改程式</td><td>小模型的編碼品質可能不足</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
  </tbody>
</table>

<small>四個文件技能的授權查核 · 2026-12-23 UTC</small>

## ✅ 完成檢查與下一站

- [ ] 我完成至少一份 recipe，而且能指出產生的檔案、tool 或回答。
- [ ] 我看過成功路徑，也看過一次失敗訊息或錯誤輸出。
- [ ] 我沒有提交 token、cookie、個人文件或未公開資料。
- [ ] 我知道使用的是官方功能還是 Community Integration。
- [ ] 任何寫入或大量改動都有 preview、diff 或人工核准。

接著回 [B4](../stages/05-claude-code-ecosystem.md) 選下一個能力；要找更多工具，進入 [MCP／Skills 目錄](mcp-skills-catalog.md)。
