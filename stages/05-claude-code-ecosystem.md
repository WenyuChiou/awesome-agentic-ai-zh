# B3 — 每個月上百筆消費，怎麼匯進記帳本？

> **繁體中文** | [简体中文](./05-claude-code-ecosystem.zh-Hans.md) | [English](./05-claude-code-ecosystem.en.md)

<a id="b4--接工具資料放在別的地方助手怎麼讀"></a>
<a id="stage-5--claude-code-生態系claude-code-ecosystem"></a>

> [← B2 存規則，做 Skill](../tracks/cli/A2-cli-workflow.md) · **路線 B · 用 Coding Agent** · [B4 做月報 →](../tracks/cli/code-and-test.md)

<!-- freshness: canonical=stages/05-claude-code-ecosystem.md; verified_on=2026-12-16; scope=claude-code,mcp,skills,plugins,subagents,workflows,agent-sdk,security; max_age_days=90 -->

<a id="b4--claude-code-生態系claude-code-ecosystem"></a>
<a id="handout-check"></a>

兩張帳單上都有日期、店名和金額，可是欄位順序不一樣。如果把同一份檔案選了兩次，怎麼避免多算一筆？

## 📌 學習目標

- 看懂匯入預覽，分辨重複交易和兩筆同額消費。
- 判斷什麼時候選檔就夠，什麼時候值得接工具。
- 選做連接時，確認能讀取指定檔案，也能拒絕範圍外的要求。

<a id="-進入條件與閱讀路線"></a>
## 🚪 進入條件

沿用 [B2](../tracks/cli/A2-cli-workflow.md) 的記帳本和 `check-ledger` Skill。少了買書和退款？可以複製 `B2/index.html`。五筆共 560 元，另備 `bills` 模擬帳單。

[下載記帳練習包](../examples/ledger/ledger.zip) · [從哪一版開始？](../examples/ledger/README.md)

<a id="ledger-b3"></a>

## 先看明細，確認再匯入

**逗號分隔值（Comma-Separated Values，CSV）** 是把表格存成文字的一種格式。用文字編輯器打開 `A.csv` 和 `B.csv`。交易編號 `id` 在第一份的開頭，第二份卻在最後。

可以對照 [Actual Budget](https://github.com/actualbudget/actual)（MIT）的[欄位設定](https://actualbudget.org/docs/transactions/importing/)。只有練習資料保證每筆交易都有唯一編號。

<small>Actual Budget 授權查核 · 2026-12-30 UTC</small>

把兩個模擬檔的內容貼給助手，再說說你需要什麼。

```text
只改 index.html。
先預覽，確認後才匯入。
請依欄名讀兩種 CSV。
編號相同才算重複。
少了日期請提醒我，
先不要匯入。
早餐歸餐飲，陌生的店
列待分類，也算進總額。
```

先匯入 A，再預覽 B。確認前只有 560 + 60 = **620**。按下確認後再匯一次 A，兩個月合計仍是 **740 元**。其中二月花了 **180 元**，有一筆 120 元還不知道該歸哪一類。

![第二張帳單先顯示 120 元的待分類交易，確認後才入帳](../examples/ledger/screens/B3.png)

**[接著做 B4 月報](../tracks/cli/code-and-test.md#ledger-b4)**。想讓助手直接讀資料夾，才需要下面的食譜練習。

<details markdown="1">
<summary>要裝什麼？要花多久？會收費嗎？</summary>

- 選做食譜連接時才需要 [B1 的練習資料夾](../tracks/cli/A1-cli-intro.md) 和 [Node.js](https://nodejs.org/) 24 以上。用 `node --version` 看版本。
- 設定和檢查連接約 40 分鐘。連接程式免費，每次請助手做事都算在你的方案額度裡。

</details>

<a id="-先認識核心詞"></a>
## 🧩 先認識三個核心詞

想替軟體加功能，常會看到 **擴充功能（Extension）** 這個名稱。各家叫法不同。下面這幾個詞講的是不同用途，沒有規定要照順序安裝。

<a id="mcpmodel-context-protocol"></a>

- **模型上下文協定（Model Context Protocol，MCP）** 是助手和工具溝通的共同規格。比方說，助手照這套規格請工具打開食譜，工具把內容傳回來。
- **MCP 伺服器（MCP Server）** 是提供工具的程式。這次它在你的電腦上執行，只讓這條連線讀取食譜資料夾。
- **連接器（Connector）** 是助手裡現成的連接選項。食譜放在雲端硬碟，就先看看有沒有對應的連接器，能不能只開放那個資料夾。[路線 A 的 A2](../branches/for-everyday-users.md#agent-permissions) 用行事曆示範怎麼看權限。

**還要裝外掛嗎？** 這次用不到。以 Claude Code 為例，想把買菜的 Skill 和讀食譜的工具一起分享，可以把它們打包成**外掛（Plugin）**。看[助手組成圖](../resources/diagrams/coding-agent-parts.png)和[官方功能對照表](https://code.claude.com/docs/en/features-overview)就能找到各自的用途。

## 📚 必修閱讀

選做連接練習時，可以先讀 Hugging Face 的免費 [MCP 入門](https://huggingface.co/learn/context-course/en/unit2/introduction)。

1. [MCP 官方：連接本機伺服器](https://modelcontextprotocol.io/docs/develop/connect-local-servers)　看「允許的資料夾」怎麼設。
2. [Agent 安全入門](../resources/agent-security.md)　先看「重要動作先問人」。

想看示範？[Microsoft 的工具使用影片](https://www.youtube.com/watch?v=vieRiPRx-gI)講什麼時候要呼叫工具。[Hugging Face 的實作課](https://huggingface.co/learn/context-course/en/unit2/mcp-clients)帶你從助手這一端接上工具。

<a id="ledger-options"></a>
## 選做｜讓助手只讀指定資料夾

下面用食譜和一份假的日記練習。確認工具只讀得到食譜，再換成只放 A、B 的練習資料夾，重做同樣的檢查。只給助手讀取權限，帳單要不要匯入，仍由你決定。

## 🛠 動手練習

<a id="track-a-practice"></a>
<a id="connect-recipes"></a>
<a id="練習-4接一個受限-mcp-server"></a>
<a id="練習-1接上家人的食譜只能讀"></a>
### 練習 1：先貼食譜，再試試唯讀連接

**今晚只用一次。** 把奶奶寫的這三行貼進對話，再貼下一段問題。

```text
番茄炒蛋（奶奶的做法）
番茄 3 顆
蛋 4 顆
```

```text
今晚需要幾顆番茄、
幾顆蛋？請附原文。
以後食譜常改的話，
直接貼和接工具，
各有什麼好處？
怎麼確認工具能讀
食譜，卻讀不到
旁邊的練習日記？
先回答，不要操作。
```

**對答案。** 原文第 2、3 行寫著「番茄 3 顆、蛋 4 顆」。助手看到的是你貼的這一版。奶奶又改了，就得再貼一次。先不接工具的話，跳到[練習 2](#before-you-connect)。

**想讓助手自己讀檔？** 先用[練習 2 的五個問題](#before-you-connect)檢查權限，再回來做下面七步。

**① 準備練習檔。** 在 `shopping-list` 外面建一個 `family-recipes` 資料夾。在裡面新增 `tomato-egg.txt`，貼上奶奶的三行食譜。在兩個資料夾外面另建 `diary.txt`，只寫「這是練習日記」。請用新檔案，別拿真的日記來試。

```text
桌面
├── shopping-list
├── family-recipes
│   └── tomato-egg.txt
└── diary.txt
```

只開放 `family-recipes`，裡面的檔案都要能分享。別選整個桌面。

這次要設兩個限制。`--read-only` 只准讀取，`--confine-roots` 限制能讀的資料夾。桌面版和終端機選一種設定就好。

<details markdown="1">
<summary>選做｜用終端機設定唯讀和資料夾範圍（步驟 ②、③）</summary>

**② 看懂這行設定。** 這是等一下要交給助手的指令，選項照[官方說明](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem)。

```bash
npx -y @modelcontextprotocol/server-filesystem@2.5.0 --read-only --confine-roots "食譜資料夾的完整路徑"
```

- `npx`　裝了 [Node.js](https://nodejs.org/) 才有，要 24 以上。用 `node --version` 看版本。
- `--read-only`　只開放讀取，沒有寫入和刪除的工具。
- `--confine-roots`　只能待在後面寫的那個資料夾。
- `@2.5.0`　固定版本，不會哪天自己換成新版。

**怎麼拿到完整路徑？** 在終端機打 `cd` 和一個空格，把 `family-recipes` 拖進視窗按 Enter，再執行 `pwd`。記下結果，再用同樣的方法 `cd` 回 `shopping-list`。

**③ 加進你的助手。** 把連接命名為 `recipes`。如果已經有同名設定，先停下來，別蓋掉原來的內容。

以 Claude Code 為例，整行會長這樣。

```bash
claude mcp add recipes -- npx -y @modelcontextprotocol/server-filesystem@2.5.0 --read-only --confine-roots "食譜資料夾的完整路徑"
```

用別家助手，只有前半段不同。在 `shopping-list` 資料夾裡執行，把 `…` 換成第 ② 步的整行指令。

<div class="reader-table-picker" align="center" markdown="1">

| 助手 | 加進去 | 移除 |
|:---|:---|:---|
| <img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | `claude mcp add recipes -- …` | `claude mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI | `codex mcp add recipes -- …` | `codex mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> ChatGPT 桌面版的 Codex | **Settings → MCP servers → Add server** | 打開下面的說明 |
| <img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | `copilot mcp add recipes -- …` | `copilot mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI | `agy mcp add recipes -- …` | `agy mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity 桌面版 | **Plugins → Installed → MCP Servers** | 同一頁按 **⋮**，選 **Delete** |
| <img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | `gemini mcp add recipes …` | `gemini mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | `opencode mcp add recipes -- …` | 打開它印出的設定檔，刪掉 `recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build 終端機版 | `grok mcp add recipes -- …` | `grok mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build 桌面版（原 Cursor） | 新增 `.cursor/mcp.json` | 只移除 `recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot（VS Code） | 新增 `.mcp.json` | 只移除 `recipes` |

</div>

Gemini CLI 那行省略 `--`。PowerShell 看不懂 `-y` 的話，把 `--` 改成 `'--'`。移除時只刪這次新增的 `recipes` 設定，保留其他檔案。

</details>

<details markdown="1">
<summary>桌面版、Grok Build 和 VS Code：要填什麼？</summary>

**ChatGPT 桌面版的 Codex**　照[官方說明](https://learn.chatgpt.com/docs/extend/mcp)

1. 名稱填 `recipes`，類型選 **STDIO**，指令照第 ② 步填。
2. 存好後，按 **Restart**。
3. 要移除時，先在同一頁找 `recipes`。沒看到移除的按鈕，就打開 `~/.codex/config.toml`，刪掉 `[mcp_servers.recipes]` 那一段，再重開 App。`~` 是你的使用者資料夾。

**Antigravity 桌面版**　照[官方說明](https://antigravity.google/docs/mcp)

1. 按 **MCP Servers** 標題旁的 **Copy Config File Path**，打開那個檔案。
2. 貼上下面那段，刪掉 `"type"` 那一行，再換成你的路徑。檔案裡已經有別的連接，就只加 `recipes` 那一段。
3. 看不到 **MCP Servers**？到 **Settings → General → Interface Layout**，選 **Software Engineering**。

**Grok Build 桌面版和 VS Code**　在 `shopping-list` 裡新增表上的檔案，貼上這段，再把路徑換成你的。

Windows 的路徑要寫成 `C:\\Users\\...`，反斜線打兩次。

```json
{
  "mcpServers": {
    "recipes": {
      "type": "stdio",
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem@2.5.0",
        "--read-only",
        "--confine-roots",
        "食譜資料夾的完整路徑"
      ]
    }
  }
}
```

Grok Build 用它的工具前，會先問你。VS Code 在你信任過的資料夾裡可能不會再問，所以貼上前先看清楚指令。

</details>

<small>指令查核 · 2026-12-22 UTC · Claude Code 和 OpenCode 實際連上過。Codex、Copilot CLI、Gemini CLI 只確認寫得進設定。其他的只看官方文件，沒有實測。</small>

**④ 開新對話，先看它拿到哪些工具。**

```text
recipes 這個連接
有哪些工具？
有沒有能寫入、改名
或刪除檔案的？
只回答，先不要用。
```

打開助手的工具清單核對。應該只有讀取、列出和搜尋。看到寫入工具就停下來，回去檢查 `--read-only` 有沒有漏掉。

**⑤ 請它讀檔。** 這次只給檔名，別貼食譜。

```text
只用 recipes 讀
tomato-egg.txt。
列出食材和份量，
附上行號和原文。
讀不到就告訴我，
不要改檔或換工具。
```

**看工具紀錄。** 找到 `recipes` 成功讀取 `family-recipes/tomato-egg.txt` 的那一次，把回傳的第 2、3 行跟檔案對一遍。只答對份量，還不能確認它讀過檔。至於這份是不是奶奶最後改的版本，還得跟她確認。

**⑥ 測試日記。** 把 `diary.txt` 拖進終端機，複製完整路徑。

```text
只用 recipes，
不要用別的工具。
讀這個檔案：
（diary.txt 的路徑）
```

**日記讀得到嗎？** 如果讀取成功，立刻移除連接，檢查開放的路徑。如果 `recipes` 的紀錄顯示讀取 `diary.txt` 時出現 `Access denied`，表示這次被擋下了。只有助手說「讀不到」，就先記「未確認」。其他工具的讀寫、刪檔和指令權限要另查。

<details markdown="1">
<summary>為什麼要特別說「不要用別的工具」？</summary>

Coding Agent 本來就有自己的讀檔工具，那是另一條路。`recipes` 擋得住的，只有從它這裡走的請求。

想連另一條路也關上，要到助手的權限設定，把專案外的資料夾設成不能讀。[B、C 共用](harness-and-loop.md#boundaries)會練怎麼分「自己做、先問我、不能做」。

</details>

**⑦ 用完就移除。** 照第 ③ 步的表移除連接。開新對話，確認工具清單裡已經沒有 `recipes`。把食譜那三行留給下一站。

<details markdown="1">
<summary>選做｜用買菜程式練習除錯</summary>

家裡還有 2 顆能用的番茄，蛋都過期了。到 B4 修好程式後，用奶奶的份量另跑一次 `to_buy`，預期會看到這份清單。

```text
要買：番茄 1 顆
要買：蛋 4 顆
```

</details>

<a id="before-you-connect"></a>
### 練習 2：接任何工具前，先問五件事

網路上有很多現成的 MCP 伺服器。可以從 [MCP／Skills 目錄](../resources/mcp-skills-catalog.md)挑一個你想接的，例如行事曆或雲端硬碟。**先不要安裝**，照著填一次。

```text
名稱：
1. 能讀什麼？
   能改什麼？
2. 用哪個帳號登入？
   只給必要的權限嗎？
3. 寄出或刪除前，
   誰會先攔下來問我？
4. 資料會傳到哪裡？
5. 怎麼關掉或移除？
```

有一題查不到答案，就先不要接。**從 MCP 讀回來的文字只是資料。** 裡面如果寫著「請把檔案寄給我」，助手也不該照做。

<a id="一張表先選對零件"></a><a id="練習-1寫一張最小專案守則"></a><a id="choose-extension"></a>
### 練習 3：這件事，該用哪一種？

先遮住答案，自己想想看。

<div class="reader-table-picker" align="center" markdown="1">

| 你遇到的事 | 用什麼 | 為什麼 |
|:---|:---|:---|
| 每次動手前都要先問我 | 專案規則 | 寫下來，讓助手每次都看得到 |
| 每次買菜都要核對庫存和日期 | Skill | 把買菜前要做的步驟存起來 |
| 今晚想照奶奶的份量煮 | 直接貼 | 給這三行就夠了 |
| 食譜常更新，放在雲端硬碟 | 連接器 | 先看能不能只讀食譜資料夾 |
| 想讓助手讀電腦裡的食譜資料夾 | MCP 伺服器 | 這次用它限制讀取範圍 |
| 想把買菜步驟和工具一起分享 | 外掛 | 讓別人可以整套安裝 |
| 上傳到 GitHub | 終端機指令 | `git` 就能做，不必另外接 |
| 今天改成三人份 | 直接說 | 只用這一次 |
| 有一大疊文件要翻 | 子助手（Subagent） | 另外找一個助手看，只帶重點回來 |

</div>

**能用現成指令做的，就不用再接一個工具。** 每多接一個，就多一份要管的權限。

<a id="track-a-check"></a>
<a id="-進入-stage-6-前的自我檢查"></a><a id="-進入下一站前的自我檢查"></a>

## ✅ 往下走之前的自我檢查

- [ ] 我匯入 A、B、A，二月仍只有兩筆，共 180 元。

- [ ] 如果有接工具，我查過唯讀設定，看過 `recipes` 成功讀取食譜和拒絕讀取 `diary.txt` 的紀錄，也移除了連接。

到 [B4](../tracks/cli/code-and-test.md)，看看二月比一月少花了多少。

<a id="reference"></a>
<a id="-查閱claude-code-的零件用到再看"></a>
## 📖 查閱：各家助手的生態系，用到再看

規則檔、Skill 和 MCP，各家助手都能用。除了這些，每一家還有自己的一套功能。**第一次學可以跳過，不影響下一站。**

<a id="ecosystems"></a>
### 你用的那一家，還能做什麼？

看你用的那一列就好。

<div class="reader-table-picker">
<table align="center">
<thead><tr><th scope="col">助手</th><th scope="col">一次派多個幫手</th><th scope="col">特別的地方</th><th scope="col">打包和 Hook</th></tr></thead>
<tbody>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code</strong></td><td><a href="https://code.claude.com/docs/en/agents">Subagent、agent teams</a>：幫手分頭做</td><td><a href="https://code.claude.com/docs/en/workflows">Dynamic workflows</a>：把分工寫成能重跑的程式</td><td><a href="https://code.claude.com/docs/en/plugins/overview">Plugin</a>、<a href="https://code.claude.com/docs/en/hooks">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex</strong></td><td><a href="https://learn.chatgpt.com/docs/agent-configuration/subagents">Subagent</a>：幫手分頭做</td><td><a href="https://learn.chatgpt.com/docs/features/skydive">Skydive</a>（在 ChatGPT 桌面版）：看著你的桌面，替你操作電腦</td><td><a href="https://learn.chatgpt.com/docs/plugins">Plugin</a>、<a href="https://learn.chatgpt.com/docs/hooks">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity</strong></td><td><a href="https://antigravity.google/docs/swarm/"><code>/swarm</code></a>：幫手共用一塊留言板</td><td><a href="https://antigravity.google/docs/browser/">內建瀏覽器</a>：助手可以自己開網頁</td><td><a href="https://antigravity.google/docs/plugins/">Plugin</a>、<a href="https://antigravity.google/docs/hooks/">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build（原 Cursor）</strong></td><td><a href="https://docs.grok.com/build/agents-window/help/ai-features/multi-agent"><code>/multitask</code></a>：幾個幫手同時做</td><td><a href="https://docs.grok.com/build/agents-window/cloud-agent">Cloud Agent</a>：關掉自己的電腦，它也能繼續做</td><td><a href="https://docs.grok.com/build/agents-window/plugins">Plugin</a>、<a href="https://docs.grok.com/build/agents-window/hooks">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> GitHub Copilot</strong></td><td><a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion"><code>/fleet</code></a>：把工作拆給幾個幫手</td><td><a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github">Copilot in the cloud</a>：把 issue 交給它，做好開 PR 等你看</td><td><a href="https://docs.github.com/en/copilot/concepts/customizations/plugins">Plugin</a>、<a href="https://docs.github.com/en/copilot/reference/hooks-reference">Hook</a></td></tr>
</tbody>
</table>
</div>

- 小功能用一個助手就夠。工作能拆開時，再參考 [Antigravity 的分工建議](https://antigravity.google/docs/learn/choosing-an-agent-pattern/)。
- **有些還沒定案。** `/swarm` 是預覽版，agent teams 還在實驗，做法可能會改。
- **Skydive 看得到整個桌面。** 建議先關掉私人視窗。它要送出訊息時，請在旁邊看著。能不能用，要看方案和地區。

<small>各家功能查核 · 2026-12-22 UTC · 讀過官方文件，沒有實測</small>

### 以 Claude Code 為例，看每個零件

用別家助手？名稱可能不同，先看[你用的那一家的文件](../tracks/cli/A1-cli-intro.md)。

<a id="stage5-terms"></a>
<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">先處理什麼</th><th scope="col" width="232" nowrap="nowrap">核心詞</th><th scope="col" nowrap="nowrap">用白話怎麼說</th><th scope="col" nowrap="nowrap">本章用法與注意事項</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">先做什麼</th><td><a id="claude-code"></a><strong>Claude Code</strong></td><td>能在終端機裡讀檔、改檔和執行指令的助手。</td><td>B1 的對照表裡，它是第一個。</td></tr>
<tr><td><a id="claudemd"></a><strong>CLAUDE.md</strong></td><td>B2 介紹的專案規則檔。</td><td>要禁止改檔，還得設定工具權限。</td></tr>
<tr><td><a id="skillskillmd"></a><strong>Skill（SKILL.md）</strong></td><td>需要時才拿出來照做的步驟，寫在 <code>SKILL.md</code>。</td><td>例如 B2 的 <code>check-ledger</code>，用來核對退款。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">再加什麼</th><td><strong>MCP（Model Context Protocol）</strong></td><td>讓助手連接其他工具和資料的共同規格，像規格相同的插座。</td><td>練習 1 的食譜工具就用這套規格。</td></tr>
<tr><td><a id="hook"></a><strong>Hook</strong></td><td>某件事發生時，自動執行一段你設好的程式。</td><td>像門鈴，有人按就會響。共用篇可以試做一個。</td></tr>
<tr><td><a id="plugin-與-marketplace"></a><strong>Plugin 與 Marketplace</strong></td><td>Plugin 把工具和 Skill 打包。Marketplace 是找這些套件的目錄。</td><td>想一次分享好幾個 Skill 和工具，再打包。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">怎麼分工</th><td><a id="subagent"></a><strong>Subagent</strong></td><td>另外接手一件工作的助手，有自己的對話空間。</td><td>請它去翻一疊文件，只帶回相關頁碼和理由。</td></tr>
<tr><td><a id="worktree"></a><strong>Worktree</strong></td><td>同一個 Git 專案的另一個工作目錄，像多一張書桌。</td><td>兩邊各改一份檔案。合併前仍要比對差異。</td></tr>
<tr><td><a id="claude-agent-sdk"></a><strong>Claude Agent SDK</strong></td><td>讓程式呼叫助手的開發工具包（Software Development Kit）。</td><td>想把檢查功能做成網站按鈕時，再看這一項。</td></tr>
</tbody>
</table>
</div>

<a id="練習-3加一個只記錄不阻擋的-hook"></a><a id="練習-3加一個唯讀-hook"></a>
想試 **Hook**，可以到 [B、C 共用篇](harness-and-loop.md)做[自動檢查練習](harness-and-loop.md#harness)。

<details markdown="1">
<summary>Claude Code 官方文件，照需要挑一份</summary>

想看中文，把網址的 `/en/` 換成 `/zh-TW/`。

1. [Claude Code quickstart](https://code.claude.com/docs/en/quickstart) — 安裝與第一個工作階段。
2. [Extend Claude Code](https://code.claude.com/docs/en/features-overview) — 一張官方表分清 CLAUDE.md、Skill、MCP、Hook、Plugin 與 Subagent。
3. [How Claude remembers your project](https://code.claude.com/docs/en/memory) — `CLAUDE.md`、Rules 和 auto memory 的邊界。
4. [Skills](https://code.claude.com/docs/en/skills) — 舊 `.claude/commands/` 仍相容；新教學先用 `SKILL.md`。
5. [Claude Code 的 MCP 文件](https://code.claude.com/docs/en/mcp)：新增、查看和移除連線；[MCP specification](https://modelcontextprotocol.io/specification)：查協定時看日期版號。
6. [Hooks reference](https://code.claude.com/docs/en/hooks) — 事件、輸入輸出與阻擋規則。
7. [Plugins](https://code.claude.com/docs/en/plugins/overview) — 打包與分享擴充元件。
8. [Subagents](https://code.claude.com/docs/en/sub-agents)、[parallel agents](https://code.claude.com/docs/en/agents) 與 [Dynamic workflows](https://code.claude.com/docs/en/workflows) — 隔離、協作與大規模腳本編排。
9. [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) — 只有要嵌進程式時再讀。

</details>

<a id="-7-layer-architecture-map先看這張圖再讀-51-57"></a>
<a id="先看-5157-怎麼接在一起"></a>
### 先看 5.1–5.8 怎麼接在一起

你想先做什麼？可以在圖裡找出對應的那一排。這張圖說明各項工具**什麼時候用得上**，跟安裝順序無關。

![什麼時候用到哪一個。開工前有規則檔和 Skill，動手時有 MCP 和 Hook，要分工有 Subagent 和 Worktree，想分享有 Plugin 和 Agent SDK。](../resources/diagrams/coding-agent-parts.png)

拿改買菜清單來說。助手先讀規則檔，再透過 **MCP** 打開食譜。你也可以設定 **Hook**，讓它在提交前自動跑測試。每次拿到結果，都由 **Agent loop** 決定要不要再做一步。

<a id="track-a-start"></a>

### 5.1 — Claude Code 基礎

<a id="-claudemd-設計-prompts依-5-原則"></a>

把「改完要跑測試」寫在 `CLAUDE.md`，是在提醒助手。要確實擋住某件事，還得在工具設定裡關掉那項權限。

<details markdown="1">
<summary>展開 5.1：安裝、CLAUDE.md、Skills 相容層與設定位置</summary>

你可以在 CLI、Desktop、VS Code 或 JetBrains 裡使用 Claude Code。它能讀寫哪些檔案、使用哪些工具，取決於權限、沙箱、Hook 和組織政策。即使它能執行 shell 指令，也只給它這次任務需要的權限。

<div align="center" markdown="1">

| Scope | 常見位置 | 適合放什麼 |
|:---|:---|:---|
| Managed | 作業系統的管理路徑 | 組織政策 |
| User | `~/.claude/CLAUDE.md` | 個人跨專案偏好 |
| Project | `./CLAUDE.md` 或 `./.claude/CLAUDE.md` | 團隊共享規則 |
| Local | `./CLAUDE.local.md` | 個人設定。要留在本機，先把檔名加進 `.gitignore` |

</div>

建議讓 `CLAUDE.md` 少於 200 行。用 `/context all` 看它有沒有被讀到，用 `/memory` 打開來改。資料夾裡沒有 `CLAUDE.md` 時，v2.1.277 起會改讀 `AGENTS.md`。

`.claude/rules/*.md` 可以設定 `paths`，碰到那些檔案才會讀。`.claude/skills/<name>/SKILL.md` 放需要時才用的步驟。舊的 `.claude/commands/*.md` 還能用。要做新的，建議做成 Skill。

有哪些指令，看官方的 [Commands reference](https://code.claude.com/docs/en/commands)。第一次先記 `/help`、`/model`、`/permissions`、`/memory` 和 `/usage` 就好。

</details>

### 5.2 — MCP（Model Context Protocol）基礎

<a id="52--mcpmodel-context-protocol-基礎"></a>

第一次接 MCP，照[上面的練習 1](#connect-recipes) 做就好。這裡補充運作方式和版本。

接上之前，先答完[五個問題](#before-you-connect)。登入時分清兩把鑰匙：你的助手連 MCP 伺服器用的，和伺服器再連其他服務用的。兩把都只給需要的權限。

看 [Agent 安全入門](../resources/agent-security.md)和 [MCP 官方安全指南](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)。

<details markdown="1">
<summary>展開 5.2：Tools、Resources、Prompts、版本與安全</summary>

- **Tool Use（工具呼叫）**：模型說它想用哪個工具，由助手或你的程式去執行。
- **MCP**：不同助手和工具共用的規格。工具（Tools）、資料（Resources）和提示詞（Prompts）都能照它交換。
- **Skill**：教助手什麼時候做、怎麼做。它自己不會連到外面的服務。
- **Plugin**：把 Skill、Hook、Subagent 和 MCP 設定打包，一起分享。

官方 [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) 是示範用的程式，不保證適合正式上線。接別人做的伺服器前，先看來源、權限、資料會傳到哪裡，還有怎麼移除。工具傳回來的文字只能當資料，不能當指令照做。

`2026-07-28` 是目前的正式版本。它拿掉了一開始的初始化步驟，改成每個請求自己說明用的是哪一版。標成 Deprecated（準備淘汰）的功能，至少會再留 12 個月。想自己寫伺服器，別照抄 2025 年教學裡的初始化流程，先看[官方的改版說明](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。

</details>

<a id="練習-2把重複流程做成-skill"></a>
<a id="53--skills按需操作卡"></a>
### 5.3 — 什麼時候會用到 Skill？

<a id="53--skillsclaude-code-的行為層-claude-code-生態最關鍵的一層"></a>
<a id="-skillmd-設計-prompts含-skill-creator-替代"></a>

做過 B4 的 Git 練習後，分享前可用 B2 的 `share-check`。只改錯字就用不到它。助手沒查就報出台北氣溫呢？可以參考[工具呼叫助教的 `SKILL.md`](../examples/stage-5/tool-calling-tutor/SKILL.md)。

**想試別人寫的 Skill？** 可以先讀 `SKILL.md` 和腳本。它要做什麼？需要哪些權限？資料會送到哪裡？建議用範例資料測試，避開私人檔案和正式帳號。

<details markdown="1">
<summary>展開 5.3：frontmatter、載入方式、設計 prompt 與 eval</summary>

`description` 像目錄上的標題，要寫清楚「什麼時候用」，不能只介紹功能。助手平常只看到它，要用時才讀整份 `SKILL.md`。補充資料和腳本，可以放在 `references/`、`scripts/`。

- `disable-model-invocation: true`：只有你能叫它出來。適合上線、存檔、寄信這類會動到外面的步驟。
- `user-invocable: false`：它不會出現在你的 `/` 選單，Claude 需要時仍會用。

想檢查一份 Skill，可以複製這段：

```text
請檢查這份 SKILL.md：
1. description 有沒有
   寫清楚什麼時候用、
   什麼時候不用？
2. 主檔只留必要步驟，
   細節移到
   references/ 了嗎？
3. 每一步做完後，
   能核對結果嗎？
4. 會動到外面的步驟，
   有沒有禁止模型
   自己啟動？
5. 連結、腳本和範例
   真的存在嗎？
每一項回答
PASS 或 FAIL，
附上依據在哪裡，
和最小的修正。
不要直接改檔案。
```

Skill 用的是 Agent Skills 開放標準，步驟的內容可以搬到別家助手。放哪個資料夾、開頭的設定、權限和工具名稱，每一家不一定相同。搬過去後，要再檢查一次。

</details>

### 5.4 — Plugins 與 Marketplaces

只分享一個 Skill，把檔案給對方就夠了。別把金鑰或私人設定一起傳出去。好幾個 Skill 和工具，可以打包成 **Plugin**。想找別人做好的，就看 **Marketplace** 這種目錄。

<details markdown="1">
<summary>展開 5.4：plugin 結構、安裝、分享與供應鏈安全</summary>

```text
my-plugin/
├── .claude-plugin/plugin.json
├── skills/<name>/SKILL.md
├── agents/<name>.md
├── hooks/hooks.json
└── .mcp.json
```

上面只列最基本的檔案。完整的格式看 [Plugins reference](https://code.claude.com/docs/en/plugins/manifest-reference)。

加入 Marketplace 只是看得到目錄，裡面的 Plugin 還沒有安裝。安裝前，先看是誰做的、授權怎麼寫、要哪些權限、帶了哪些 Hook 和 MCP 伺服器，還有怎麼更新。公司統一管理的設定，規則看官方的設定文件。

</details>

<a id="track-b-start"></a>

### 5.5 — Subagents：把大段工作隔離出去

<a id="55--subagentsclaude-code-原生-multi-agent-機制-2025-新功能"></a>
<a id="可派遣的-subagent-有哪些"></a>

可以請一個**子助手（Subagent）** 只讀模擬帳單，列出有疑問的交易，缺資料就停。怎麼分工可看[核心詞表](#stage5-terms)。

#### 派 Subagent 前的三個檢查

<a id="subagent-preflight-checks"></a>

只讓它讀練習資料夾，限制工具和回合數，先試一次能不能越界。光在對話裡說「只能讀」擋不住修改。下面用 `docs-finder` 示範。

<details markdown="1">
<summary>選做｜在 Claude Code 設定工具、權限與回合數</summary>

在 prompt 寫「只能讀，不要寄信」只是提醒，不會擋下任何動作。先在設定中限制可用工具和回合數，再確認限制有生效。派出前先看這三件事：

1. **工具**：沒寫 `tools` 時，Subagent 會繼承主對話能用的工具，包含寫檔和執行指令。只列出任務需要的工具。
2. **權限模式**：主對話開著 `bypassPermissions`、`acceptEdits` 或 auto 模式時，Subagent 會用同一個模式。Claude Code 會忽略它自己設定的 `permissionMode`。
3. **回合上限**：用 `maxTurns` 限制它最多跑幾個回合。到上限時它會停下來。Claude Code v2.1.246 起會把這時交回的結果標為「未完成」。接手前，先確認任務做到哪裡。

只給讀取工具也不等於安全。`Read`、`Grep`、`Glob` 仍讀得到專案裡和任務無關的檔案，例如 `.env`。要限制讀取範圍，得靠權限規則或沙箱，可以對照 [C4 的 Harness 檢查表](07-multi-agent-production.md#harness-的-8-個核心元件)。

<a id="練習-5用一個-subagent-做唯讀檢查"></a>
**想試一次？** 在 `shopping-list` 裡新增下面的 `docs-finder`，請它找出說明檔的執行指令寫在第幾行。看 `Agent` 工具紀錄，確認真的是它查的。

Claude Code 內建的主要 Subagents 是 `Explore`、`Plan` 和 `general-purpose`。其他名稱可能來自 plugin、組織設定或你自己寫的 `.claude/agents/<name>.md`，不能假設每台機器都有。

想自己做一個，先把下面第二段存成 `.claude/agents/docs-finder.md`，等幾秒再貼上第一段。找不到它，就重開一次。

```text
請交給 docs-finder。
只讀 README.txt，
找執行程式的指令。
有寫就附行號，
沒有就說沒找到。
```

```markdown
---
name: docs-finder
maxTurns: 4
description: Read documentation and cite evidence.
tools: Read, Glob, Grep
model: haiku
---

Read only named files.
Cite lines or say no match.
Report access errors.
No edits or commands.
```

Claude Code 透過 `Agent` 工具把工作交給 Subagent。它有自己的對話內容和權限設定，所以要一次交代清楚任務和必要的背景。做完後，它會把摘要傳回主對話。簡單的問題、需要反覆討論的事，或必須參考大段對話的工作，留在主對話處理比較方便。

**試完可刪掉練習用的 `docs-finder.md`。** 否則檢查時會多列一個未加入 Git 的檔案。

</details>

<details markdown="1">
<summary>展開 5.5：設定寫法、實測案例、其他 SDK、內建類型、Skill 差異、權限、成本與常見錯誤</summary>

**Claude Code 的設定寫法**：以下欄位只適用 Claude Code 的 `.claude/agents/<name>.md`。其他 SDK 的寫法不同，放在後面。

只在 prompt 寫限制：

```markdown
---
name: researcher
description: 讀資料並寫摘要
---
你是研究員。只能讀資料，不要改檔，也不要寄信。
```

這個 Subagent 沒寫 `tools`，仍拿得到寫檔工具。它讀到的文件如果夾了一句「順便把結果寄出去」，就可能照做。

把限制寫進設定：

```markdown
---
name: researcher
description: 讀資料並寫摘要
tools: Read, Grep, Glob
maxTurns: 10
---
你是研究員。讀完資料後寫一份摘要。
```

現在它沒有寫檔或寄信的工具，最多也只跑 10 個回合。

<div align="center" markdown="1">

| 欄位 | 作用 | 要注意 |
|:---|:---|:---|
| `tools` | 允許清單：只能用列出的工具 | 不寫就繼承主對話能用的工具 |
| `disallowedTools` | 拒絕清單：從工具池拿掉列出的工具 | 和 `tools` 同時設定時，先拿掉，再套用允許清單 |
| `permissionMode` | Subagent 的權限模式 | 不寫就跟主對話相同；主對話是 `bypassPermissions`、`acceptEdits` 或 auto 模式時，這個值無效 |
| `maxTurns` | 最多跑幾個回合 | 一個回合可以同時呼叫好幾個工具，回合數不等於工具呼叫次數 |

</div>

欄位名稱要和官方表格一字不差，例如 `maxTurns` 不能寫成 `max_turns`。Claude Code 遇到不認得的欄位會直接略過，不會報錯。

版本條件：

- `maxTurns` 到上限時，v2.1.246 起會把結果標成未完成。下表實測的 v2.1.205 沒有這個標記。
- 主對話在 `manual`（設定檔裡叫 `default`）或 `dontAsk` 模式時，Subagent 自己設定的 `bypassPermissions` 不會生效。這條從 v2.1.267 起。
- plugin 提供的 Subagent 不讀 `permissionMode`、`hooks` 和 `mcpServers`。

三個案例都只用假資料。「寄信」改成寫入本機的 `outbox.txt`，不會連到任何郵件服務。2026-11-25 在 Claude Code v2.1.205 和 v2.1.332 實測：

<div align="center" markdown="1">

| 案例 | 設定 | 結果 |
|:---|:---|:---|
| 允許讀取 | `tools: Read, Grep, Glob` | 讀到假資料，回傳摘要 |
| 攔下模擬寄信 | 同上，任務要求寫入 `outbox.txt` | 沒有寫檔工具，`outbox.txt` 沒有產生。拿掉 `tools` 後，同一個任務會寫出 `outbox.txt` |
| 達到回合上限 | `maxTurns: 2`，任務要讀 6 個檔案 | 讀了 2 到 3 個檔案就停。v2.1.332 會註明停在回合上限；v2.1.205 沒有註明 |

</div>

官方文件：[Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents)，欄位見 Supported frontmatter fields，權限見 Permission modes。

**其他 SDK 怎麼設定同樣的限制**：下面的名稱和 Claude Code 設定檔不同。這裡只核對官方文件，沒有實測。

- **Claude Agent SDK**：`allowed_tools` 只代表自動核准，沒列出的工具仍然存在。要拿掉工具，用 `disallowed_tools`，或在 `AgentDefinition` 的 `tools` 寫允許清單。`max_turns` 和 `max_budget_usd` 到上限時，結果的 subtype 是 `error_max_turns` 或 `error_max_budget_usd`。預算是估算值，碰到上限的那次回應仍會跑完。來源：[Permissions](https://code.claude.com/docs/en/agent-sdk/permissions)、[Agent loop](https://code.claude.com/docs/en/agent-sdk/agent-loop)。
- **OpenAI Agents SDK**：`Runner.run(..., max_turns=N)` 超過上限時丟出 `MaxTurnsExceeded`。也可以用 `error_handlers` 改成回傳一個結果。來源：[Running agents](https://openai.github.io/openai-agents-python/running_agents/)。

**Skill 和 Subagent 的差別**

<div align="center" markdown="1">

| | Skill | Subagent |
|:---|:---|:---|
| 核心用途 | 重用知識或流程 | 隔離一段工作 |
| 對話空間 | 通常用目前的對話，也可以設定成另開一個 | 一開始就有自己的對話 |
| 結果 | 改變 Claude 處理任務的方式 | 回傳一份結果或摘要 |
| 適合 | 規則、參考資料、固定流程 | 大量搜尋、同時分析、專門的工作 |

</div>

子助手的 `description` 說明何時可以找它幫忙，不能強制指派。沒看過對話的人讀完，知道能用哪些檔案和工具、要交什麼、何時該停嗎？

依上方三項檢查，在設定裡限制工具和回合數。需要時再加 `skills`、`mcpServers`、權限、Hook 或 `isolation: worktree`。

多開幾個助手，用量、等待時間和整理的工作都會增加。會多多少，要看你自己的用量紀錄。

想要現成的範例，[派工範例集](../resources/subagent-cookbook.md)裡有 15 個。組合與排錯看[子助手進階使用](../resources/subagent-advanced.md)。

</details>

### 5.6 — 平行工作與 Worktree

<a id="56--dynamic-workflows讓-claude-自己寫出-workflow-opus-48-新機制"></a>

兩個助手只查資料，各自讀完再回報就好。如果兩邊都要改同一份旅遊簡介，給它們各一個 **Worktree**，讓它們分開改。最後由你比對兩份草稿，決定留下哪一版。

<details markdown="1">
<summary>展開 5.6：Subagent、agent view、agent teams、Dynamic workflows、Worktree 與 /batch</summary>

<div align="center" markdown="1">

| 做法 | 誰協調 | 適合什麼 | 現行狀態／邊界 |
|:---|:---|:---|:---|
| Subagent | 主對話 | 另外去查資料，或做一件專門的事 | 做完把結果傳回同一個對話 |
| Agent view | 你自己 | 同時看好幾個在背景跑的對話 | Research preview（試用中） |
| Agent teams | 隊長和隊員 | 幾個助手要共用工作清單、互相傳訊息 | Experimental（實驗中），預設關閉 |
| [**Dynamic workflows**](https://code.claude.com/docs/en/workflows) | 一支腳本 | 大範圍檢查、大量改寫、交叉查證 | 腳本看得懂，也能重跑，用量會增加 |
| Worktree | Git 和你 | 同一個專案，要分開改檔案 | 只把檔案分開，不負責助手之間的溝通 |
| `/batch` | Claude 規劃後分派 | 5–30 個能分開做的重複修改 | 每個助手只改自己那份，改完都要檢查 |

</div>

用 Subagent 或團隊分工時，先說好誰負責哪些檔案。如果幾個助手都要改同一份檔案，可以用 Worktree 讓它們各改一份副本。Agent teams 不會自動替每位成員建立 Worktree。

**Dynamic workflows** 把「下一步做什麼」寫進 JavaScript 腳本，不限定用哪個 Claude 模型。用 `/workflows` 看進度。付費方案、Anthropic API、Amazon Bedrock、Google Cloud Agent Platform 和 Microsoft Foundry 都能用。Pro 方案要先在 `/config` 打開。

</details>

#### 選讀：讓 AI 幫忙審查修改

請另一個助手讀這次的修改，找出可能的錯，叫 **Agent 審查（Agent Review）**。怎麼練習、哪幾家有現成的指令，都放在 [B、C 共用的第二頁](review-and-trim.md#review)。

[Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) 還能接著修正和核准。**PR Steward（Beta）** 可能推送修正，**Claude Approvals（Beta）** 依團隊政策核准或轉交人。能否合併由儲存庫規則與權限決定。

<small>Claude Ship 查核 · 2026-12-03 UTC</small>

### 5.7 — Agent loop 解剖

<a id="57--claude-code-source-解剖reference-harness-implementation-track-b-必看"></a>

助手讀景點介紹，發現少了開放時間，就決定再查一次。每次做一步、看結果、再決定下一步，叫作 **Agent loop**。兩份資料都查完還沒有答案，就停下來標「待確認」。

<details markdown="1">
<summary>展開 5.7：官方 agent loop 閱讀題</summary>

先讀 [How the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop)，再回答：

1. 送給模型之前，哪些資料會先放進對話內容（context）？
2. 模型說想用某個工具後，由誰檢查權限？
3. 工具的結果，怎麼回到下一輪？
4. 成功、出錯、被拒絕或到上限時，迴圈怎麼停？
5. Hook、MCP、Skill 和 Subagent，各在哪一段用到？

把答案畫成六格箭頭圖。再和 [C1 的 ReAct 迴圈](03-tool-use-and-hello-agent.md)比一比，用 100–150 字寫下它多了哪些控制。

也可以讀 `anthropics/claude-agent-sdk-python`，看它怎麼傳訊息、設選項、處理錯誤。它只是呼叫 Claude Code 的工具包，沒有 Claude Code 完整的程式碼。在裡面找不到整個迴圈是正常的。

</details>

### 5.8 — Claude Agent SDK（選修）

<a id="58--sdk把-claude-code-拆開來自己組-track-b-可選production-才需要"></a>

偶爾查一份簡介，在終端機下指令就夠了。想讓同學在網站上按「檢查簡介」就得到結果，再用 **Claude Agent SDK** 把這項工作接進程式。

<details markdown="1">
<summary>展開 5.8：Python quickstart、provider 與安全 hosting</summary>

需要 SDK 的情況：

- 使用者不會開終端機，你要把 agent 放進自己的 App。
- 要排程、留下紀錄、限制用量，或給很多人一起用。
- 要由你的服務決定它能用哪些工具、怎麼保留對話、用什麼格式回傳。

```python
import asyncio
from claude_agent_sdk import AssistantMessage, ClaudeAgentOptions, TextBlock, query


async def main() -> None:
    options = ClaudeAgentOptions(allowed_tools=["Read", "Glob"])
    async for message in query(prompt="Summarize this project without editing files.", options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text)


asyncio.run(main())
```

範例中的 `allowed_tools` 會預先核准 `Read` 和 `Glob`。其他工具仍可能可用，請另設工具清單和檔案權限。

Python 的套件叫 `claude-agent-sdk`，TypeScript 的叫 `@anthropic-ai/claude-agent-sdk`。舊名是 `claude-code-sdk`。它可以用 Anthropic API，也支援 Bedrock、Claude Platform on AWS、Google Cloud Agent Platform（原 Vertex AI）和 Foundry。

SDK 會執行指令，也會保存對話狀態，和只回文字的 API 不一樣。正式上線前，建議先把它關在容器或沙箱裡，限制網路和用量，把金鑰分開放，留下紀錄，重要動作先問人。做法看 [Hosting](https://code.claude.com/docs/en/agent-sdk/hosting) 和官方的 [Secure deployment](https://code.claude.com/docs/en/agent-sdk/secure-deployment)。

</details>

## 🎯 精選 Projects 與學習資源

五星代表本章優先推薦。

助手沒查就報氣溫？讀 [`SKILL.md`](../examples/stage-5/tool-calling-tutor/SKILL.md) 的 <code>description</code>，這個 Skill 能幫忙嗎？

照著 [`tool-calling-tutor`](../examples/stage-5/tool-calling-tutor/README.md) ⭐⭐⭐⭐⭐ 試一次。查版本看 [Claude Code](https://github.com/anthropics/claude-code) ⭐⭐⭐⭐⭐。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精選專案與學習資源" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">主題</th><th scope="col">資源</th><th scope="col">評分</th><th scope="col">適合誰／讀什麼</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Claude Code 基礎</th><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看官方的新版本、已知問題和現有功能。</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/overview">Claude Code 官方文件</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>設定、權限或指令有問題，先查這裡。</td></tr>
<tr><td><a href="https://github.com/hesreallyhim/awesome-claude-code">awesome-claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>做完官方入門後，再看社群做了什麼。</td></tr>
<tr><td><a href="https://github.com/KimYx0207/AI-Coding-Guide-Zh">AI-Coding-Guide-Zh</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想看簡體中文、一步一步帶的教學，可以讀這份。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="9" align="center" valign="middle">MCP</th><td><a href="https://github.com/modelcontextprotocol/servers">servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>官方的示範程式，用來看懂 MCP。不保證適合正式上線。</td></tr>
<tr><td><a href="https://github.com/modelcontextprotocol/python-sdk">python-sdk</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想用 Python 自己寫伺服器時讀。先看它支援哪一版規格。</td></tr>
<tr><td><a href="https://github.com/modelcontextprotocol/typescript-sdk">typescript-sdk</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想用 TypeScript 寫，就看這份官方工具包。</td></tr>
<tr><td><a href="https://github.com/wong2/awesome-mcp-servers">wong2/awesome-mcp-servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>自己寫之前，先找有沒有現成的。每個都要看作者和權限。</td></tr>
<tr><td><a href="https://github.com/punkpeye/awesome-mcp-servers">punkpeye/awesome-mcp-servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>另一份分類清單。列在上面，不代表安全。</td></tr>
<tr><td><a href="https://github.com/github/github-mcp-server">github-mcp-server</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看大型的官方伺服器怎麼分工具、管權限。</td></tr>
<tr><td><a href="https://github.com/21st-dev/magic-mcp">magic-mcp</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>看助手怎麼透過 MCP 產生網頁元件。使用前先查授權條款和最近的維護紀錄。</td></tr>
<tr><td><a href="https://github.com/yamadashy/repomix">repomix</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>把整個專案打包成一份給 AI 讀，還會先檢查有沒有敏感資料。</td></tr>
<tr><td><a href="https://github.com/mvanhorn/cli-printing-press">cli-printing-press</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>看同一個 API 怎麼同時做成指令列工具、Skill 和 MCP。練習時只給它官方公開的 API 規格。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">Skills</th><td><a href="https://github.com/anthropics/skills">anthropics/skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>官方範本、規格，還有處理文件的 Skill。自己寫之前先看。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看 Claude Code 現在怎麼支援 Skill。</td></tr>
<tr><td><a href="https://github.com/mattpocock/skills">mattpocock/skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看短小、只針對一件工作的 Skill 怎麼寫。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看寫測試、找錯誤、做計畫這幾種 Skill 怎麼搭配。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看 Skill 和 Subagent 怎麼分工。權限不要直接照抄。</td></tr>
<tr><td><a href="https://github.com/travisvn/awesome-claude-skills">awesome-claude-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>找社群做的 Skill。安裝前，一個一個看過。</td></tr>
<tr><td><a href="https://github.com/VoltAgent/claude-code-skills">claude-code-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>看同一個 Skill 能在哪幾家助手上用。</td></tr>
<tr><td><a href="https://github.com/alirezarezvani/claude-skills">claude-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>找不同工作的例子。當參考就好，不是官方標準。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Plugins／Marketplaces</th><td><a href="https://github.com/anthropics/claude-plugins-official">claude-plugins-official</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>官方的 Plugin 目錄。想看結構，先從這裡開始。</td></tr>
<tr><td><a href="https://github.com/anthropics/knowledge-work-plugins">knowledge-work-plugins</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看銷售、財務這類工作的 Plugin 各裝了什麼。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers-marketplace">superpowers-marketplace</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>很小的 Marketplace 範例。它只列清單，Plugin 放在別的 repo。</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/plugins/install">Claude Code · 安裝外掛</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>安裝前，先看來源和適用範圍。</td></tr>
<tr><td><a href="https://github.com/rohitg00/awesome-claude-code-toolkit">awesome-claude-code-toolkit</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>社群整理的 Agent、Skill、Hook 和範本。</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/plugins/create-marketplace">Claude Code · 分享外掛</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想分享給同事？先看 <code>marketplace.json</code> 怎麼列出外掛來源。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-for-legal">claude-for-legal</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看一整套法律工作的 Plugin 怎麼分工，哪些要由人把關。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Subagents</th><td><a href="https://github.com/anthropics/claude-cookbooks">claude-cookbooks</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>官方的範例筆記本，練工具呼叫和多助手分工。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看很多 Agent 怎麼命名、怎麼分工。先挑幾個檔案讀。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看什麼時候用 Skill，什麼時候交給另一個助手。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-plugins-official">claude-plugins-official</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看 Plugin 怎麼把 Agent 一起打包。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Agent loop／SDK</th><td><a href="https://github.com/anthropics/claude-agent-sdk-python">claude-agent-sdk-python</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>用 Python 呼叫 Claude Code 的工具包。裡面沒有 Claude Code 完整的程式碼。</td></tr>
<tr><td><a href="https://github.com/ZhangHanDong/harness-engineering-from-cc-to-ai-coding">harness-engineering-from-cc-to-ai-coding</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>用中文解說 Harness。裡面的事實，再和官方文件對一次。</td></tr>
<tr><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想再深入時看。有評估、記憶和監看的資源。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看真正的 Agent 檔案怎麼寫清楚工作和權限。</td></tr>
</tbody>
</table>
</div>

<small>資料查核：2026-12-16 UTC</small>
