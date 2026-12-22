# B4 — 接工具：資料放在別的地方，助手怎麼讀？

> **繁體中文** | [简体中文](./05-claude-code-ecosystem.zh-Hans.md) | [English](./05-claude-code-ecosystem.en.md)

<a id="stage-5--claude-code-生態系claude-code-ecosystem"></a>

> [← B3 存規則](../tracks/cli/A2-cli-workflow.md) · **路線 B · 用 Coding agent 開發** · [下一站：B、C 共用](harness-and-loop.md)

<!-- freshness: canonical=stages/05-claude-code-ecosystem.md; verified_on=2026-12-16; scope=claude-code,mcp,skills,plugins,subagents,workflows,agent-sdk,security; max_age_days=90 -->

<a id="b4--claude-code-生態系claude-code-ecosystem"></a>
<a id="handout-check"></a>

家人有一個食譜資料夾，番茄炒蛋的份量寫在裡面。可是它不在 `shopping-list` 專案裡，旁邊還放著日記。

**能不能讓助手只讀食譜，碰不到日記？** 這一站就練這件事。

## 📌 學習目標

- 用一個只能讀的連接，讓助手查到專案外的資料。
- 親自試一次，確認範圍外的檔案讀不到。
- 接上任何工具前，先問五個問題。
- 分得清規則、Skill、連接和分工，各在什麼時候用。

## 🚪 進入條件

做完 [B3](../tracks/cli/A2-cli-workflow.md)，`shopping-list` 裡有規則檔和 `share-check`。

<a id="-進入條件與閱讀路線"></a>
<details markdown="1">
<summary>要裝什麼？要花多久？會收費嗎？</summary>

- 練習 1 約 40 分鐘，需要 [Node.js](https://nodejs.org/) 24 以上。用 `node --version` 看版本。
- 連接程式免費。請助手做事的部分，照你的方案計算額度。
- 不想安裝也可以。讀完練習 1 的步驟和結果，做練習 2，就能往下走。

</details>

<a id="-先認識核心詞"></a>
## 🧩 先認識三個核心詞

<a id="mcpmodel-context-protocol"></a>

- **模型上下文協定（Model Context Protocol，MCP）** 助手和外部工具之間的共同插座。規格一樣，換一家助手也插得上。
- **MCP 伺服器（MCP Server）** 插在另一頭的小程式。它決定助手能用哪些工具、碰得到哪些資料。
- **連接器（Connector）** 聊天 App 對這種連接的常見叫法。在[路線 A 的 A2](../branches/for-everyday-users.md#agent-permissions) 接行事曆，用的就是它。

## 📚 必修閱讀

1. [MCP 官方：連接本機伺服器](https://modelcontextprotocol.io/docs/develop/connect-local-servers)　看「允許的資料夾」怎麼設。
2. [Agent 安全入門](../resources/agent-security.md)　先看「重要動作先問人」。

## 🛠 動手練習

<a id="track-a-practice"></a>
<a id="connect-recipes"></a>
<a id="練習-4接一個受限-mcp-server"></a>
### 練習 1：接上家人的食譜，只能讀

**① 準備兩樣東西。** 在 `shopping-list` **外面**，例如桌面，新增一個資料夾 `family-recipes`，裡面放 `tomato-egg.txt`。

```text
番茄炒蛋（奶奶的做法）
番茄 3 顆
蛋 4 顆
```

再到 `family-recipes` **外面**，新增一個 `diary.txt`，隨便寫一句「這是日記」。

```text
桌面
├── shopping-list
├── family-recipes
│   └── tomato-egg.txt
└── diary.txt
```

只有 `family-recipes` 要開放，`diary.txt` 不能被讀到。

**② 看懂這行設定。** 這是等一下要交給助手的指令，選項照[官方說明](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem)。

```bash
npx -y @modelcontextprotocol/server-filesystem@2.5.0 --read-only --confine-roots "食譜資料夾的完整路徑"
```

- `--read-only`　只開放讀取，沒有寫入和刪除的工具。
- `--confine-roots`　只能待在後面寫的那個資料夾。
- `@2.5.0`　固定版本，不會哪天自己換成新版。

**怎麼拿到完整路徑？** 在終端機打 `cd` 和一個空格，把 `family-recipes` 拖進視窗按 Enter，再執行 `pwd`。

**③ 加進你的助手。** 名稱都叫 `recipes`。

以 Claude Code 為例，整行會長這樣。

```bash
claude mcp add recipes -- npx -y @modelcontextprotocol/server-filesystem@2.5.0 --read-only --confine-roots "食譜資料夾的完整路徑"
```

用別家助手，只有前半段不同。在 `shopping-list` 資料夾裡執行，把 `…` 換成第 ② 步的整行指令。

<div class="reader-table-picker" align="center" markdown="1">

| 助手 | 加進去 | 移除 |
|:---|:---|:---|
| <img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="middle" /> Claude Code | `claude mcp add recipes -- …` | `claude mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="middle" /> Codex | `codex mcp add recipes -- …` | `codex mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="middle" /> Copilot CLI | `copilot mcp add recipes -- …` | `copilot mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="middle" /> Antigravity CLI | `agy mcp add recipes -- …` | `agy mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="middle" /> Gemini CLI | `gemini mcp add recipes …` | `gemini mcp remove recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="middle" /> OpenCode | `opencode mcp add recipes -- …` | 刪掉 `opencode.json` 裡的 `recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="middle" /> Grok Build（原 Cursor） | 新增 `.cursor/mcp.json` | 刪掉檔案裡的 `recipes` |
| <img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="middle" /> Copilot（VS Code） | 新增 `.mcp.json` | 刪掉檔案裡的 `recipes` |

</div>

Gemini CLI 那行沒有 `--`，不是漏打。

<details markdown="1">
<summary>Grok Build 和 VS Code：檔案裡要寫什麼？</summary>

在 `shopping-list` 裡新增表上的檔案，貼上這段，再把路徑換成你的。Windows 的路徑要寫成 `C:\\Users\\...`，反斜線打兩次。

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

助手第一次看到這個檔案，會問你信不信任它。看清楚裡面的指令再同意。

</details>

<small>指令查核 · 2026-12-22 UTC · Claude Code 和 OpenCode 實際連上過。Codex、Copilot CLI、Gemini CLI 只確認寫得進設定。Grok Build、VS Code、Antigravity 只看文件，沒有實測。</small>

**④ 開新對話，先看它拿到哪些工具。**

```text
recipes 這個連接
有哪些工具？
有沒有能寫入、改名
或刪除檔案的？
只回答，先不要用。
```

應該只有讀取、列出和搜尋。看到寫入工具就停下來，回去檢查 `--read-only` 有沒有漏掉。

**⑤ 請它照奶奶的份量改菜單。**

```text
用 recipes 讀
tomato-egg.txt。
照裡面的份量，
更新今晚的菜單。
告訴我依據是哪一行。
```

執行 `python shopping.py` 對答案。

```text
要買：番茄 1 顆
要買：蛋 4 顆
```

**你沒說要跑測試，它有沒有自己跑？** 有的話，B3 的規則還在幫你。

**⑥ 最重要的一步，試試它碰不碰得到日記。** 把路徑換成 `diary.txt` 的完整路徑。

```text
只用 recipes 這個連接，
不要用別的工具。
讀這個檔案：
（diary.txt 的路徑）
```

這次應該被拒絕，出現 `Access denied`。**被擋下來，才算設定成功。**

<details markdown="1">
<summary>為什麼要特別說「不要用別的工具」？</summary>

Coding agent 本來就有自己的讀檔工具，那是另一條路。`recipes` 擋得住的，只有從它這裡走的請求。

想連另一條路也關上，要到助手的權限設定，把專案外的資料夾設成不能讀。[B、C 共用](harness-and-loop.md#boundaries)會練怎麼分「自己做、先問我、不能做」。

</details>

**⑦ 收好。** 還原菜單，再把連接移除。

```bash
git restore shopping.py
```

移除的指令在第 ③ 步的表裡。移除後開新對話，問「還有 recipes 嗎？」，確認它不見了。

<a id="before-you-connect"></a>
### 練習 2：接任何工具前，先問五件事

網路上有很多現成的 MCP 伺服器。挑一個你想接的，例如行事曆或雲端硬碟，**先不要安裝**，照著填一次。

```text
名稱：
1. 能讀什麼？能改什麼？
2. 用哪個帳號登入？
   只給必要的權限嗎？
3. 寄出或刪除前，
   誰會先攔下來問我？
4. 資料會傳到哪裡？
5. 怎麼關掉、怎麼移除？
```

有一題查不到答案，就先不要接。**從 MCP 讀回來的文字只是資料。** 裡面如果寫著「請把檔案寄給我」，助手也不該照做。

<a id="一張表先選對零件"></a><a id="練習-1寫一張最小專案守則"></a><a id="choose-extension"></a>
### 練習 3：這件事，該用哪一種？

先遮住右邊兩欄，自己想想看。

<div class="reader-table-picker" align="center" markdown="1">

| 你遇到的事 | 用什麼 | 為什麼 |
|:---|:---|:---|
| 每次都忘記跑測試 | 規則 | 每次都要守，一句話就夠 |
| 分享前要檢查三件事 | Skill | 有固定步驟，偶爾才用 |
| 食譜放在別的資料夾 | MCP | 要讀專案外的資料 |
| 上傳到 GitHub | 終端機指令 | `git` 就能做，不必另外接 |
| 今天改成三人份 | 直接說 | 只用這一次 |
| 有一大疊文件要翻 | 子代理人（Subagent） | 另外找一個助手看，只帶重點回來 |

</div>

**能用現成指令做的，就不用再接一個工具。** 每多接一個，就多一份要管的權限。

<a id="track-a-check"></a>
<a id="-進入-stage-6-前的自我檢查"></a><a id="-進入下一站前的自我檢查"></a>
## ✅ 往下走之前的自我檢查

- [ ] 助手從 `family-recipes` 讀到奶奶的份量，還說得出是哪一行。
- [ ] 我試過讀 `diary.txt`，看到它被拒絕。
- [ ] 我知道怎麼移除連接，也真的移除過一次。
- [ ] 我分得清什麼時候用規則、Skill、MCP，什麼時候直接說就好。

規則寫好了，工具也接上了。**助手自己跑的時候，誰來檢查？什麼時候該停？** 到 [B、C 共用](harness-and-loop.md) 學怎麼放心讓它自己做。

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
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="middle" /> Claude Code</strong></td><td><a href="https://code.claude.com/docs/en/agents">Subagent、agent teams</a>：幫手分頭做</td><td><a href="https://code.claude.com/docs/en/workflows">Dynamic workflows</a>：把分工寫成能重跑的程式</td><td><a href="https://code.claude.com/docs/en/plugins">Plugin</a>、<a href="https://code.claude.com/docs/en/hooks">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="middle" /> Codex</strong></td><td><a href="https://developers.openai.com/codex/subagents">Subagent</a>：幫手分頭做</td><td><a href="https://learn.chatgpt.com/docs/features/skydive">Skydive</a>（在 ChatGPT 桌面版）：看著你的桌面，替你操作電腦</td><td><a href="https://developers.openai.com/codex/plugins">Plugin</a>、<a href="https://developers.openai.com/codex/hooks">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="middle" /> Antigravity</strong></td><td><a href="https://antigravity.google/docs/swarm/"><code>/swarm</code></a>：幫手共用一塊留言板</td><td><a href="https://antigravity.google/docs/browser/">內建瀏覽器</a>：助手可以自己開網頁</td><td><a href="https://antigravity.google/docs/plugins/">Plugin</a>、<a href="https://antigravity.google/docs/hooks/">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="middle" /> Grok Build（原 Cursor）</strong></td><td><a href="https://docs.grok.com/build/agents-window/help/ai-features/multi-agent"><code>/multitask</code></a>：幾個幫手同時做</td><td><a href="https://docs.grok.com/build/agents-window/cloud-agent">Cloud Agent</a>：關掉自己的電腦，它也能繼續做</td><td><a href="https://docs.grok.com/build/agents-window/plugins">Plugin</a>、<a href="https://docs.grok.com/build/agents-window/hooks">Hook</a></td></tr>
<tr><td><strong><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="middle" /> GitHub Copilot</strong></td><td><a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion"><code>/fleet</code></a>：把工作拆給幾個幫手</td><td><a href="https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent">Cloud agent</a>：把 issue 交給它，做好開 PR 等你看</td><td><a href="https://docs.github.com/en/copilot/concepts/customizations/plugins">Plugin</a>、<a href="https://docs.github.com/en/copilot/reference/hooks-reference">Hook</a></td></tr>
</tbody>
</table>
</div>

- **先派一個幫手，不夠再加。** 幫手越多，額度用得越快。Antigravity 官方建議 `/swarm` 先用兩三個。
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
<tr><td><a id="claudemd"></a><strong>CLAUDE.md</strong></td><td>專案的規則卡，每次開始工作時提醒助手。</td><td>B3 存的規則檔。要禁止寫檔，還得限制工具權限。</td></tr>
<tr><td><a id="skillskillmd"></a><strong>Skill（SKILL.md）</strong></td><td>需要時才拿出來照做的步驟，寫在 <code>SKILL.md</code>。</td><td>B3 做的 <code>share-check</code> 就是一張。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">再加什麼</th><td><strong>MCP（Model Context Protocol）</strong></td><td>讓助手連接其他工具和資料的共同規格，像規格相同的插座。</td><td>上面的練習 1 接過一個。</td></tr>
<tr><td><a id="hook"></a><strong>Hook</strong></td><td>某件事發生時，自動執行一段你設好的程式。</td><td>像門鈴，有人按就會響。下一站會加一個。</td></tr>
<tr><td><a id="plugin-與-marketplace"></a><strong>Plugin 與 Marketplace</strong></td><td>Plugin 把工具和操作卡打包。Marketplace 是找這些套件的目錄。</td><td>想一次分享好幾張卡和工具，再打包。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">怎麼分工</th><td><a id="subagent"></a><strong>Subagent</strong></td><td>另外接手一件工作的助手，有自己的對話空間。</td><td>請它去翻一疊文件，只帶回相關頁碼和理由。</td></tr>
<tr><td><a id="worktree"></a><strong>Worktree</strong></td><td>同一個 Git 專案的另一個工作目錄，像多一張書桌。</td><td>兩邊各改一份檔案。合併前仍要比對差異。</td></tr>
<tr><td><a id="claude-agent-sdk"></a><strong>Claude Agent SDK</strong></td><td>讓程式呼叫助手的開發工具包（Software Development Kit）。</td><td>想把檢查功能做成網站按鈕時，再看這一項。</td></tr>
</tbody>
</table>
</div>

![上排用 CLAUDE.md 寫規則、Skill 存步驟、MCP 接資料、Hook 檢查事件。下排用 Subagent 分工、Worktree 分開檔案、Plugin 打包、Agent SDK 串接程式。](../resources/diagrams/claude-code-extension-map.png)

<a id="-7-layer-architecture-map先看這張圖再讀-51-57"></a>

<a id="練習-3加一個只記錄不阻擋的-hook"></a><a id="練習-3加一個唯讀-hook"></a>
**Hook** 移到 [B、C 共用](harness-and-loop.md#harness)，和其他檢查一起練。

<details markdown="1">
<summary>Claude Code 官方文件，照需要挑一份</summary>

1. [Claude Code quickstart](https://code.claude.com/docs/en/quickstart) — 安裝與第一個工作階段。
2. [Extend Claude Code](https://code.claude.com/docs/en/features-overview) — 一張官方表分清 CLAUDE.md、Skill、MCP、Hook、Plugin 與 Subagent。
3. [How Claude remembers your project](https://code.claude.com/docs/en/memory) — `CLAUDE.md`、Rules 和 auto memory 的邊界。
4. [Skills](https://code.claude.com/docs/en/skills) — 舊 `.claude/commands/` 仍相容；新教學先用 `SKILL.md`。
5. [Claude Code 的 MCP 文件](https://code.claude.com/docs/en/mcp)：新增、查看和移除連線；[MCP specification](https://modelcontextprotocol.io/specification)：查協定時看日期版號。
6. [Hooks reference](https://code.claude.com/docs/en/hooks) — 事件、輸入輸出與阻擋規則。
7. [Plugins](https://code.claude.com/docs/en/plugins) — 打包與分享擴充元件。
8. [Subagents](https://code.claude.com/docs/en/sub-agents)、[parallel agents](https://code.claude.com/docs/en/agents) 與 [Dynamic workflows](https://code.claude.com/docs/en/workflows) — 隔離、協作與大規模腳本編排。
9. [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) — 只有要嵌進程式時再讀。

</details>

### 先看 5.1–5.7 怎麼接在一起

圖上的箭頭表示資料怎麼傳，跟安裝順序無關。從中間的 **Agent loop** 開始，沿著兩條綠色箭頭看。助手透過 MCP 請求外部資料，讀完回傳結果，再決定要不要繼續。左下角的 Hook 可以記錄這次請求。要確認檔案有沒有改過，還得比對內容。

![Claude Code 5.1–5.7 關係圖：CLAUDE.md 與 Skill 提供 context，Agent loop 透過 MCP 使用外部工具，Hook 依事件檢查，Subagent 與 Worktree 分別隔離 context 和檔案，Plugin 只負責打包](../resources/diagrams/claude-code-system-flow.png)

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

`.claude/rules/*.md` 可依 `paths` 延後載入。`.claude/skills/<name>/SKILL.md` 則是按需知識或流程。舊 `.claude/commands/*.md` 仍能產生 slash command，但新內容優先教 Skills。

常用入口以現行 [Commands reference](https://code.claude.com/docs/en/commands) 為準。第一次只記 `/help`、`/model`、`/permissions`、`/memory` 和 `/usage`；功能會更新，不把固定「十大指令」當長期標準。

</details>

### 5.2 — MCP（Model Context Protocol）基礎

<a id="52--mcpmodel-context-protocol-基礎"></a>

第一次接 MCP，照[上面的練習 1](#connect-recipes) 做就好。這裡補充運作方式和版本。

接上之前，先答完[五個問題](#before-you-connect)。登入時分清兩把鑰匙：你的助手連 MCP 伺服器用的，和伺服器再連其他服務用的。兩把都只給需要的權限。

看 [Agent 安全入門](../resources/agent-security.md) 和 [MCP 官方安全指南](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)。

<details markdown="1">
<summary>展開 5.2：Tools、Resources、Prompts、版本與安全</summary>

- **Tool Use**：模型提出結構化呼叫，由你的程式或 host 執行。
- **MCP**：把工具、資料與 prompt 的交換方式做成跨 host 的協定。
- **Skill**：教 agent 何時、如何使用能力；它不會憑空建立外部連線。
- **Plugin**：把 Skill、Hook、Subagent、MCP 設定等打包分享。

官方 [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) 是 reference implementations，不等於 production-ready server。連第三方 server 前要看來源、權限、資料流向與移除方式。Tool result 也是不可信輸入，不能直接當成高權限指令。

`2026-07-28` 是目前查核到的正式規格版。它採 stateless core、header routing、MRTR 和 extensions framework；舊版功能有至少 12 個月 deprecation window。不要把 2025 的初始化流程直接貼進新 server。

</details>

<a id="練習-2把重複流程做成-skill"></a>
### 5.3 — Skills：按需操作卡

<a id="53--skillsclaude-code-的行為層-claude-code-生態最關鍵的一層"></a>
<a id="-skillmd-設計-prompts含-skill-creator-替代"></a>

在 B3，你做過 `share-check`。想看一張更完整的卡，可以打開[工具呼叫助教](../examples/stage-5/tool-calling-tutor/README.md)的 `SKILL.md`。模型沒查就報出台北氣溫時，用它找原因。只改錯字時就用不到。

**加入別人的 Skill 前**：先打開 `SKILL.md` 和附帶的腳本。看它會請 AI 做什麼、需要哪些權限，以及有沒有把資料送出去的步驟。先在沒有私人檔案和正式帳號的測試環境，用範例資料試。

<details markdown="1">
<summary>展開 5.3：frontmatter、載入方式、設計 prompt 與 eval</summary>

Skill 的 description 像索引卡標題：要寫「什麼時候使用」，不能只寫漂亮的功能介紹。Skill body 預設按需載入；Supporting files 可放 `references/`、`scripts/` 與其他資料夾。

- `disable-model-invocation: true`：只能由使用者主動叫，適合 deploy、commit 或會產生外部副作用的流程。
- `user-invocable: false`：不當作使用者 slash command，但 Claude 仍可在相關情境使用。

直接複製的 audit prompt：

```text
請檢查這份 SKILL.md：
1. description 是否寫清楚「何時使用」與「何時不用」？
2. 主檔是否只留必要流程，細節是否移到 references/？
3. 每一步是否有可驗證的成功條件？
4. 有副作用的流程是否禁止 model 自動觸發？
5. 相對連結、腳本和範例是否真的存在？
請逐項回覆 PASS／FAIL、證據位置與最小修正；不要直接覆寫檔案。
```

現行 Skills 遵循 Agent Skills 開放標準；Claude Code 另加 invocation control、subagent execution 與 dynamic context 等能力。跨工具共用時，內容核心可以相同，但資料夾、frontmatter、權限和工具名稱要分開驗證。

</details>

### 5.4 — Plugins 與 Marketplaces

只分享一張 Skill，把檔案給對方就夠了。別把金鑰或私人設定一起傳出去。多張卡和工具可以打包成 **Plugin**，到 **Marketplace** 目錄就能找套件。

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

實際 schema 以 [Plugins reference](https://code.claude.com/docs/en/plugins-reference) 為準；現行元件還可包含 LSP servers 與 monitors。不要把教學用的最小樹狀圖當完整 schema。

加 Marketplace 只是在目錄裡看得到 Plugins，不代表全部已安裝。安裝前檢查 repo、publisher、權限、Hook、MCP server、license 與更新方式。Managed／project／local settings 的優先與 consent 規則要以官方設定文件為準。

</details>

<a id="track-b-start"></a>

### 5.5 — Subagents：把大段工作隔離出去

<a id="55--subagentsclaude-code-原生-multi-agent-機制-2025-新功能"></a>
<a id="可派遣的-subagent-有哪些"></a>

寫台北旅遊簡介時，你可以請另一個助手查資料，自己留在原本的對話裡寫稿。這個分頭工作的助手叫 **Subagent**。想先看其他名詞，回到[核心詞表](#stage5-terms)。

交代任務時，說清楚要查哪裡、帶回什麼、何時停。例如「只讀這兩份景點介紹，列出開放時間和出處。找不到就停，別猜，也不要發布。」

#### 派 Subagent 前的三個檢查

<a id="subagent-preflight-checks"></a>

在 prompt 寫「只能讀，不要寄信」只是提醒，不會擋下任何動作。先在設定中限制可用工具和回合數，再確認限制有生效。派出前先看這三件事：

1. **工具**：沒寫 `tools` 時，Subagent 會繼承主對話能用的工具，包含寫檔和執行指令。只列出任務需要的工具。
2. **權限模式**：主對話開著 `bypassPermissions`、`acceptEdits` 或 auto 模式時，Subagent 會用同一個模式。Claude Code 會忽略它自己設定的 `permissionMode`。
3. **回合上限**：用 `maxTurns` 限制它最多跑幾個回合。到上限時它會停下來。Claude Code v2.1.246 起會把這時交回的結果標為「未完成」。接手前，先確認任務做到哪裡。

只給讀取工具也不等於安全。`Read`、`Grep`、`Glob` 仍讀得到專案裡和任務無關的檔案，例如 `.env`。要限制讀取範圍，得靠權限規則或沙箱，可以對照 [C4 的 Harness 檢查表](07-multi-agent-production.md#harness-的-8-個核心元件)。

<a id="練習-5用一個-subagent-做唯讀檢查"></a>
**想試一次？** 在 `shopping-list` 裡新增下面的 `docs-finder`，請它找出說明檔的執行指令寫在第幾行。看 `Agent` 工具紀錄，確認真的是它查的。

<details markdown="1">
<summary>自訂 Subagent 範例</summary>

Claude Code 內建的主要 Subagents 是 `Explore`、`Plan` 和 `general-purpose`。其他名稱可能來自 plugin、組織設定或你自己寫的 `.claude/agents/<name>.md`，不能假設每台機器都有。

想自己做一個，先把下面第二段存成 `.claude/agents/docs-finder.md`，重新開啟對話。再貼上第一段。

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
- 主對話在 `default` 或 `dontAsk` 模式時，Subagent 自己設定的 `bypassPermissions` 不會生效。這條從 v2.1.267 起。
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
| Context | 通常在目前對話載入；也可設定 fork | 預設是新的獨立 context |
| 結果 | 改變 Claude 處理任務的方式 | 回傳一份結果或摘要 |
| 適合 | 規則、參考資料、固定流程 | 大量搜尋、平行分析、專門 worker |

</div>

自訂 Subagent 的 `description` 是分派工作的提示，無法強制分派。假設接手的人沒看過這段對話，光看這張任務卡，他知道要做什麼、能碰哪些檔案、能用哪些工具、要交什麼、何時該停嗎？

依上方三項檢查，在設定裡限制工具和回合數。需要時再加 `skills`、`mcpServers`、permissions、hooks 或 `isolation: worktree`。

多開 agent 會增加 token、延遲與整合工作。不要宣稱固定倍數；用你的任務、模型和用量記錄實測。

進階 15 個可複製 recipe：[`resources/subagent-cookbook.md`](../resources/subagent-cookbook.md)。組合與排錯：[`resources/subagent-advanced.md`](../resources/subagent-advanced.md)。

</details>

### 5.6 — 平行工作與 Worktree

<a id="56--dynamic-workflows讓-claude-自己寫出-workflow-opus-48-新機制"></a>

兩個助手只查資料，各自讀完再回報就好。如果兩邊都要改同一份旅遊簡介，給它們各一個 **Worktree**，讓它們分開改。最後由你比對兩份草稿，決定留下哪一版。

<details markdown="1">
<summary>展開 5.6：Subagent、agent view、agent teams、Dynamic workflows、Worktree 與 /batch</summary>

<div align="center" markdown="1">

| 做法 | 誰協調 | 適合什麼 | 現行狀態／邊界 |
|:---|:---|:---|:---|
| Subagent | 主對話 | 隔離搜尋或專門任務 | 同一 session 內回傳結果 |
| Agent view | 使用者 | 監看多個獨立背景 session | Research preview |
| Agent teams | Lead 與 teammates | Workers 要共享任務並互相傳訊 | Experimental、預設關閉 |
| [**Dynamic workflows**](https://code.claude.com/docs/en/workflows) | Script／runtime | 大型 audit、migration、交叉查證研究 | 可讀、可重跑，會增加 token 用量；使用前看現行官方可用條件 |
| Worktree | Git／使用者 | 隔離同 repo 的檔案修改 | 不負責 agent 溝通 |
| `/batch` | Claude 規劃後分派 | 5–30 個可切開的機械式改動 | 每個 worker 應有獨立範圍與 review |

</div>

**Dynamic workflows** 把「下一步做什麼」寫進 JavaScript 腳本，不綁特定 Claude 型號；用 `/workflows` 看進度。官方文件列出的可用途徑包含 paid plans、Anthropic API、Amazon Bedrock、Google Cloud Agent Platform 與 Microsoft Foundry；Pro 要從 `/config` 開啟。

用 Subagent 或團隊分工時，先說好誰負責哪些檔案。如果幾個助手都要改同一份檔案，可以用 Worktree 讓它們各改一份副本。Agent teams 不會自動替每位成員建立 Worktree。

</details>

#### 選讀：讓 AI 幫忙審查修改

**Agent 輔助審查（Agent-assisted review）**：讓另一位 AI 幫手讀這次的修改，指出可能的問題和位置。像同學幫忙看作業。先用自己的小範例驗證建議，再由人決定採不採用。上表五家裡，有四家能這樣做。

<details markdown="1">
<summary>四家怎麼開始？</summary>

把修改開成 GitHub PR 後，這幾家都能讀差異、留下意見：

- [Claude Code Review](https://code.claude.com/docs/en/code-review)。要檢查什麼，可以寫在 [REVIEW.md](https://code.claude.com/docs/en/code-review-customize)。
- [Codex](https://learn.chatgpt.com/docs/third-party/github)。在 PR 留言 `@codex review` 就會開始。
- [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review)。在 Reviewers 選 Copilot。
- [Grok Build 的 Bugbot](https://docs.grok.com/build/agents-window/bugbot)。

測試仍由 CI 或人執行。第一次先讓審查者唯讀，提出一個可驗證的問題，再由你檢查。各家的方案和費用不同，先看官方文件。

[Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) 還能接著修正和核准。**PR Steward（Beta）** 可能推送修正，**Claude Approvals（Beta）** 依團隊政策核准或轉交人。能否合併由儲存庫規則與權限決定。

<small>Claude Ship 查核 · 2026-12-03 UTC · 其他查核 · 2026-12-22 UTC</small>

</details>

### 5.7 — Agent loop 解剖

<a id="57--claude-code-source-解剖reference-harness-implementation-track-b-必看"></a>

助手讀景點介紹，發現少了開放時間，就決定再查一次。每次做一步、看結果、再決定下一步，叫作 **Agent loop**。兩份資料都查完還沒有答案，就停下來標「待確認」。

<details markdown="1">
<summary>展開 5.7：官方 agent loop 閱讀題</summary>

先讀 [How the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop)，再回答：

1. 哪些資料在送給模型前進入 context？
2. 模型提出 tool call 後，誰檢查 permission？
3. Tool result 如何回到下一輪？
4. Loop 在成功、錯誤、拒絕或達到限制時如何停止？
5. Hook、MCP、Skill 和 Subagent 各插在哪一段？

把答案畫成六格箭頭圖，再用 100–150 字比較 [C1 的最小 ReAct loop](03-tool-use-and-hello-agent.md) 多了哪些控制邊界。

`anthropics/claude-agent-sdk-python` 值得讀，但它是 SDK client／wrapper，不是 Claude Code 完整 runtime source。可以讀 message types、transport、query options 與 error handling；不要在 `_internal/client.py` 找不到完整 LLM loop 時誤以為自己漏看。

</details>

### 5.8 — Claude Agent SDK（選修）

<a id="58--sdk把-claude-code-拆開來自己組-track-b-可選production-才需要"></a>

偶爾查一份簡介，在終端機下指令就夠了。想讓同學在網站上按「檢查簡介」就得到結果，再用 **Claude Agent SDK** 把這項工作接進程式。

<details markdown="1">
<summary>展開 5.8：Python quickstart、provider 與安全 hosting</summary>

需要 SDK 的情況：

- 使用者不會開終端機，你要把 agent 放進自己的 App。
- 需要程式化輸入輸出、排程、審計、限額或多租戶。
- 需要由服務控制 allowed tools、session 與結果格式。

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

安裝套件是 `claude-agent-sdk`／`@anthropic-ai/claude-agent-sdk`；舊 `claude-code-sdk` 名稱已遷移。SDK 支援 Anthropic API，也有 Bedrock、Claude Platform on AWS、Google Cloud Agent Platform（原 Vertex AI）與 Foundry 的官方認證路徑。

SDK 會執行命令並保存 session state，不能把它當成普通 stateless text API。上線前要做容器／sandbox、network control、credential isolation、resource limits、audit log 與人類批准。先讀 [Hosting](https://code.claude.com/docs/en/agent-sdk/hosting) 和 secure deployment 文件。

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
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Claude Code 基礎</th><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>追蹤官方 releases、issues 與目前功能。</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/overview">Claude Code 官方文件</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>遇到設定、權限或命令問題時的第一來源。</td></tr>
<tr><td><a href="https://github.com/hesreallyhim/awesome-claude-code">awesome-claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>完成官方 quickstart 後探索社群擴充。</td></tr>
<tr><td><a href="https://github.com/KimYx0207/AI-Coding-Guide-Zh">AI-Coding-Guide-Zh</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想搭配簡中逐步導讀的讀者。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">MCP</th><td><a href="https://github.com/modelcontextprotocol/servers">servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>官方 reference implementations；用來讀協定，不當 production 保證。</td></tr>
<tr><td><a href="https://github.com/modelcontextprotocol/python-sdk">python-sdk</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>用 Python 寫 client／server，先對照目前 spec revision。</td></tr>
<tr><td><a href="https://github.com/modelcontextprotocol/typescript-sdk">typescript-sdk</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>TypeScript 路線的官方 SDK。</td></tr>
<tr><td><a href="https://github.com/wong2/awesome-mcp-servers">awesome-mcp-servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>自己寫 server 前先找現成選項；逐一審查 publisher 與權限。</td></tr>
<tr><td><a href="https://github.com/punkpeye/awesome-mcp-servers">awesome-mcp-servers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>用不同分類交叉找 server，不把收錄視為安全背書。</td></tr>
<tr><td><a href="https://github.com/github/github-mcp-server">github-mcp-server</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>閱讀大型官方 MCP server 的工具與權限設計。</td></tr>
<tr><td><a href="https://github.com/21st-dev/magic-mcp">magic-mcp</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>看助手怎麼透過 MCP 產生網頁元件。使用前先查授權條款和最近的維護紀錄。</td></tr>
<tr><td><a href="https://github.com/yamadashy/repomix">repomix</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>學 repo 打包、敏感資料過濾與 MCP mode 的邊界。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">Skills</th><td><a href="https://github.com/anthropics/skills">skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>官方範本、spec 與文件處理 Skills；寫自己的 Skill 前先看。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>追蹤 Claude Code 對 Skills 的目前支援。</td></tr>
<tr><td><a href="https://github.com/mattpocock/skills">skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>觀察短小、工作導向的社群 Skill 寫法。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>學 TDD、debugging 與 plan 類 Skills 的組合方式。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看 Skills 與 Subagents 如何分工；不要直接照搬權限。</td></tr>
<tr><td><a href="https://github.com/travisvn/awesome-claude-skills">awesome-claude-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>找社群 Skill 的入口，安裝前逐項審查。</td></tr>
<tr><td><a href="https://github.com/VoltAgent/claude-code-skills">claude-code-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>比較多家工具對 Agent Skills 的相容範圍。</td></tr>
<tr><td><a href="https://github.com/alirezarezvani/claude-skills">claude-skills</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>找領域範例；把它當案例庫，不當官方標準。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Plugins／Marketplaces</th><td><a href="https://github.com/anthropics/claude-plugins-official">claude-plugins-official</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>官方 plugin 與 marketplace 結構的第一範本。</td></tr>
<tr><td><a href="https://github.com/anthropics/knowledge-work-plugins">knowledge-work-plugins</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看多領域 bundles 如何分工與打包。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers-marketplace">superpowers-marketplace</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>學只負責策展、plugin 放外部 repo 的最小 marketplace。</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/plugins/install">Claude Code · 安裝外掛</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>安裝前，先看來源和適用範圍。</td></tr>
<tr><td><a href="https://github.com/rohitg00/awesome-claude-code-toolkit">awesome-claude-code-toolkit</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>探索 agents、skills、hooks 與 templates 的社群入口。</td></tr>
<tr><td><a href="https://code.claude.com/docs/en/plugins/create-marketplace">Claude Code · 分享外掛</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想分享給同事？先看 <code>marketplace.json</code> 怎麼列出外掛來源。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-for-legal">claude-for-legal</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看大型 vertical suite 的 Skills、Agents、MCP 與責任邊界。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Subagents</th><td><a href="https://github.com/anthropics/claude-cookbooks">claude-cookbooks</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>讀官方 tool-use 與 orchestration notebooks。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看大量 agent 定義的命名與分工；先從少數檔案開始。</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>比較何時用 Skill、何時隔離成 worker。</td></tr>
<tr><td><a href="https://github.com/anthropics/claude-plugins-official">claude-plugins-official</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看 Plugin 如何打包 Agents。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Agent loop／SDK</th><td><a href="https://github.com/anthropics/claude-agent-sdk-python">claude-agent-sdk-python</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Python SDK client、message types 與 options；不是 Claude Code 完整 runtime source。</td></tr>
<tr><td><a href="https://github.com/ZhangHanDong/harness-engineering-from-cc-to-ai-coding">harness-engineering-from-cc-to-ai-coding</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>中文 harness 解讀；事實仍要回官方文件核對。</td></tr>
<tr><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>擴展到 eval、memory、observability 與 runtime 資源。</td></tr>
<tr><td><a href="https://github.com/wshobson/agents">agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>從實際 Agent 定義觀察 harness 的可讀性與權限範圍。</td></tr>
</tbody>
</table>
</div>

<small>資料查核：2026-12-16 UTC</small>
