# Stage 5 — Claude Code 生態系（Claude Code Ecosystem）⭐⭐

> **繁體中文** | [简体中文](./05-claude-code-ecosystem.zh-Hans.md) | [English](./05-claude-code-ecosystem.en.md)

<!-- freshness: canonical=stages/05-claude-code-ecosystem.md; verified_on=2026-12-16; scope=claude-code,mcp,skills,plugins,subagents,workflows,agent-sdk,security; max_age_days=90 -->

「我想做番茄炒蛋，家裡有蛋，還要買什麼？」

這份食譜只列了番茄和蛋。把食譜和現有食材交給 **Claude Code**，它就能找出還缺番茄。

換一道菜，也可以照這三步做。先看食譜，再對照家裡的食材，最後列出要買的東西。把這三步寫成一張操作卡（**Skill**），助手下次就能照著做。

檢查專案的使用說明也能用同樣的方法。先列出新手需要知道的事，再逐項核對說明。這一章會用一份故意漏寫一步的說明，看看助手能不能找出新手會卡在哪裡。

## 📌 學習目標

- 分清楚每次都要遵守的規則，和做某件事才用得到的步驟。
- 讓助手指出說明漏了什麼，並回到原文核對。
- 從紀錄看出助手想用哪個工具，分清「想寫檔」和「寫成功」。
- 判斷什麼時候需要接外部資料，什麼時候才值得分工。

## 🧩 先認識核心詞

<a id="stage5-terms"></a>

先看前三列。等你想接別的服務，或找人分工，再回來查後面幾列。

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">先處理什麼</th><th scope="col" width="232" nowrap="nowrap">核心詞</th><th scope="col" nowrap="nowrap">用白話怎麼說</th><th scope="col" nowrap="nowrap">本章用法與注意事項</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">先做什麼</th><td><a id="claude-code"></a><strong>Claude Code</strong></td><td>能在終端機裡讀檔、改檔和執行指令的助手。</td><td>先讓它讀一份練習檔，看看它找到了什麼。</td></tr>
<tr><td><a id="claudemd"></a><strong>CLAUDE.md</strong></td><td>專案的規則卡，每次開始工作時提醒助手。</td><td>寫下「只報告，不改原文」。要禁止寫檔，還得限制工具權限。</td></tr>
<tr><td><a id="skillskillmd"></a><strong>Skill（SKILL.md）</strong></td><td>需要時才拿出來照做的步驟，寫在 <code>SKILL.md</code>。</td><td>把檢查說明書的方法存一次，下次就能再用。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">再加什麼</th><td><a id="mcpmodel-context-protocol"></a><strong>MCP（Model Context Protocol）</strong></td><td>讓助手連接其他工具和資料的共同規格，像規格相同的插座。</td><td>說明書就在電腦裡，先不用接外部服務。</td></tr>
<tr><td><a id="hook"></a><strong>Hook</strong></td><td>某件事發生時，自動執行一段你設好的程式。</td><td>像門鈴，有人按就會響。這次只記錄寫檔請求。</td></tr>
<tr><td><a id="plugin-與-marketplace"></a><strong>Plugin 與 Marketplace</strong></td><td>Plugin 把工具和操作卡打包。Marketplace 是找這些套件的目錄。</td><td>分享一張卡就夠時，直接給同學那份檔案。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">怎麼分工</th><td><a id="subagent"></a><strong>Subagent</strong></td><td>另外接手一件工作的助手，有自己的對話空間。</td><td>請它去翻一疊文件，只帶回相關頁碼和理由。</td></tr>
<tr><td><a id="worktree"></a><strong>Worktree</strong></td><td>同一個 Git 專案的另一個工作目錄，像多一張書桌。</td><td>兩邊各改一份檔案。合併前仍要比對差異。</td></tr>
<tr><td><a id="claude-agent-sdk"></a><strong>Claude Agent SDK</strong></td><td>讓程式呼叫助手的開發工具包（Software Development Kit）。</td><td>想把檢查功能做成網站按鈕時，再看這一項。</td></tr>
</tbody>
</table>
</div>

![上排用 CLAUDE.md 寫規則、Skill 存步驟、MCP 接資料、Hook 檢查事件。下排用 Subagent 分工、Worktree 分開檔案、Plugin 打包、Agent SDK 串接程式。](../resources/diagrams/claude-code-extension-map.png)

## 一張表先選對零件

<a id="-7-layer-architecture-map先看這張圖再讀-51-57"></a>

<div class="reader-table-picker" align="center" markdown="1">

| 遇到什麼事 | 先怎麼做 | 要加工具嗎？ |
|:---|:---|:---|
| 只想查這一份說明 | 直接問「新手還缺哪一步？」 | 先不用 |
| 每次都怕助手改掉原文 | 把規則寫進 `CLAUDE.md` | 也要限制寫入權限 |
| 每次都要檢查相同的四項 | 寫成 Skill | 需要時自己叫它 |
| 想知道助手有沒有要求寫檔 | 設定 Hook 記錄請求 | 再看檔案有沒有變 |

</div>

> Claude Code、OpenCode 和 Pi 都是能動手改程式的助手。OpenRouter 幫你把請求送到模型，Ollama 讓你在自己的電腦跑模型。選工具時可回看 [Track A1](../tracks/cli/A1-cli-intro.md)。

## 🚪 進入條件與閱讀路線

- **Track A｜使用助手**　在 [A2](../tracks/cli/A2-cli-workflow.md#cli-6) 查過講義的連結，現在試著讓同學也能照做。先看必修閱讀第 1、3 項，做[練習 1–3](#track-a-practice)，再讀 [5.1–5.4](#track-a-start)。通過[自我檢查](#track-a-check)就到 [A3](../tracks/cli/A3-cli-production.md)。
- **Track B｜打造助手**　在 [Stage 3](03-tool-use-and-hello-agent.md) 學過查天氣，也在 [Stage 4](04-agent-frameworks.md) 寫過旅遊簡介。直接到 [5.5](#track-b-start) 看怎麼把查資料交給另一個助手。讀到 5.7，想把助手接進程式再讀 5.8。

<details markdown="1">
<summary>⏱ 開始前先看：時間、環境、認證與費用</summary>

- **時間**：主線約 6–10 小時；把所有選讀與專案都做完約 15–25 小時。
- **環境**：Git、終端機和一個不含私密資料的練習 repo。
- **認證**可用 Claude 帳號或 Anthropic API。雲端平台包括 Amazon Bedrock、Claude Platform on AWS、Google Cloud Agent Platform（原 Vertex AI）和 Microsoft Foundry。
- **費用**取決於用量。先做不呼叫模型的檔案和設定檢查。開啟 Claude Code 後，用 `/usage`（別名 `/cost`）查看用量。
- **安全**：第一輪只用示範 repo、唯讀 MCP 和最小權限。不要把 production token、SSH key 或真實客戶資料放進練習。

</details>

## 📚 必修閱讀

先用 [quickstart](https://code.claude.com/docs/en/quickstart) 開始第一次對話，再看[專案規則怎麼寫](https://code.claude.com/docs/en/memory)。其他文件用到再查。

1. [Claude Code quickstart](https://code.claude.com/docs/en/quickstart) — 安裝與第一個工作階段。
2. [Extend Claude Code](https://code.claude.com/docs/en/features-overview) — 一張官方表分清 CLAUDE.md、Skill、MCP、Hook、Plugin 與 Subagent。
3. [How Claude remembers your project](https://code.claude.com/docs/en/memory) — `CLAUDE.md`、Rules 和 auto memory 的邊界。
4. [Skills](https://code.claude.com/docs/en/skills) — 舊 `.claude/commands/` 仍相容；新教學先用 `SKILL.md`。
5. [MCP specification](https://modelcontextprotocol.io/specification) — 查協定時看日期版號。
6. [Hooks reference](https://code.claude.com/docs/en/hooks) — 事件、輸入輸出與阻擋規則。
7. [Plugins](https://code.claude.com/docs/en/plugins) — 打包與分享擴充元件。
8. [Subagents](https://code.claude.com/docs/en/sub-agents)、[parallel agents](https://code.claude.com/docs/en/agents) 與 [Dynamic workflows](https://code.claude.com/docs/en/workflows) — 隔離、協作與大規模腳本編排。
9. [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) — 只有要嵌進程式時再讀。

<a id="track-a-practice"></a>

## 🛠 動手練習

先開一個沒有私人資料的空資料夾。把下面三行存成 `README.md`。**README** 是給第一次打開專案的人看的使用說明。

```text
用途：列出做番茄炒蛋還缺的食材。
安裝：裝好 Python 3，不需要其他套件。
授權：https://opensource.org/license/mit
```

讀完後，你知道要輸入哪一行指令嗎？這份說明故意少了執行範例。只查文字，不用安裝或執行程式。

還沒用過 Claude Code，也可以先用紙筆找缺項。要實際呼叫模型，先確認帳戶用量與費用。前三題都在這個練習資料夾裡做。

### 練習 1：寫一張最小專案守則

把下面四行存成同一個資料夾裡的 `CLAUDE.md`。先讓助手說出它打算怎麼查。

```text
Purpose：幫初次使用的人檢查 README.md。
Do not：檢查時不改檔、不執行範例。
Verify：對照用途、安裝步驟、執行範例、授權連結。
Deliver：只列缺項，並說明你看了哪些行。
```

在這個資料夾裡開啟 Claude Code，問它「你要檢查哪四項？哪些事不能做？」核對它有沒有答對，確認原檔沒變。

<details markdown="1">
<summary>展開練習 1 步驟與檢查</summary>

`CLAUDE.md` 和 `README.md` 放在同一個資料夾。若助手答錯，用 `/memory` 確認載入了哪份規則。

建議讓 `CLAUDE.md` 少於 200 行。用 `@path` 引用其他檔案，方便分開整理規則，但引用的內容仍會載入對話。若只想在處理特定路徑的檔案時才載入規則，請把規則放在 `.claude/rules/`，並在檔案開頭的設定區（frontmatter）填寫 `paths`。

</details>

### 練習 2：把重複流程做成 Skill

把剛才的四項檢查寫進專案的 `.claude/skills/readme-check/SKILL.md`。在 PowerShell 先建資料夾。下方有完整檔案和 macOS／Linux 指令。

```powershell
New-Item -ItemType Directory -Force .claude\skills\readme-check
```

存好後在 Claude Code 輸入 `/readme-check`。它應該只指出「缺少執行範例」。如果它說全部通過，請它指出哪一行教了你怎麼執行。

<details markdown="1">
<summary>展開練習 2 步驟、macOS/Linux 指令與範例</summary>

建立 `.claude/skills/readme-check/SKILL.md`：

```markdown
---
name: readme-check
description: Check a README for a clear purpose, install steps, one example, and a license link. Use when the user asks to review README onboarding.
disable-model-invocation: true
---

1. Read the README without changing it.
2. Check: purpose, install steps, one runnable example, license link.
3. Cite the lines that cover each item. Flag missing items without inventing line numbers. Return PASS only if all four are present.
```

macOS/Linux：

```bash
mkdir -p .claude/skills/readme-check
```

先核對檔案開頭的 YAML 設定（frontmatter），再到 Claude Code 輸入 `/readme-check`。設定了 `disable-model-invocation: true`，就得由你親自啟動這個 Skill。這樣你就能決定它何時執行，尤其適合會改動檔案或影響外部服務的工作。

想看一張真的能用的操作卡？如果 Stage 3 的模型直接回答天氣，卻沒呼叫工具，可以跟著[工具呼叫助教的安裝步驟](../examples/stage-5/tool-calling-tutor/README.md)試一次。

</details>

<a id="練習-3加一個唯讀-hook"></a>

### 練習 3：加一個只記錄、不阻擋的 Hook

前兩題都沒請助手寫檔。現在設定一個 Hook，讓它在工具動手前（`PreToolUse`）記下寫檔或改檔的請求。先用 PowerShell 建資料夾，再照下方步驟設定。

```powershell
New-Item -ItemType Directory -Force .claude/hooks
```

先送一筆假資料，再請助手用 `Write` 新建 `hook-demo.txt`。紀錄應多兩行。這個 Hook 不會批准或擋下操作。請打開 `hook-demo.txt` 確認內容。若寫入被拒，保留原本的權限。

<details markdown="1">
<summary>展開練習 3：直接複製 Hook、設定與驗證步驟</summary>

用 macOS 或 Linux，先執行 `mkdir -p .claude/hooks`。以下指令需要 Python 3。

把這段存成 `.claude/hooks/log-tool.py`：

```python
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


event = json.load(sys.stdin)
record = {
    "checked_at": datetime.now(timezone.utc).isoformat(),
    "hook_event_name": event.get("hook_event_name"),
    "tool_name": event.get("tool_name"),
}
log_path = Path(__file__).with_name("events.jsonl")
with log_path.open("a", encoding="utf-8") as handle:
    handle.write(json.dumps(record, ensure_ascii=False) + "\n")
```

如果 demo repo 還沒有 `.claude/settings.json`，直接建立：

下面的設定用 Windows 的 `python`。在 macOS 或 Linux 上，先用 `python3 --version` 確認版本，再把設定改成 `"command": "python3"`。

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python",
            "args": [
              "${CLAUDE_PROJECT_DIR}/.claude/hooks/log-tool.py"
            ]
          }
        ]
      }
    ]
  }
}
```

如果檔案已存在，只把 `PreToolUse` 加進原本的 `hooks`，不要覆蓋其他設定。把 `.claude/hooks/events.jsonl` 加進 `.gitignore`，避免把本機操作紀錄提交出去。

先用假資料測試 script：

```powershell
'{"hook_event_name":"PreToolUse","tool_name":"Write"}' | python .claude/hooks/log-tool.py
Get-Content .claude/hooks/events.jsonl
```

macOS／Linux 可改用

```bash
echo '{"hook_event_name":"PreToolUse","tool_name":"Write"}' | python3 .claude/hooks/log-tool.py
cat .claude/hooks/events.jsonl
```

在 Claude Code 用 `/hooks` 確認設定已載入。請它「只用 Write 建立 hook-demo.txt，內容寫 OK」。若工具被拒絕，保留原本的權限，回頭比對請求紀錄和實際檔案。

- Hook 可以是 shell command、HTTP endpoint、prompt、agent 或 MCP tool；不是每一種 event 都支援每一種 handler。
- `PreToolUse` 的 exit code `2` 可以擋 tool call；但 exit code `2` 對所有 event 的效果並不相同，要查官方 event matrix。
- 這個範例只記錄 event 與 tool 名稱，不保存完整 prompt、tool input、token 或秘密值；exit code `0` 代表不阻擋。
- 成功條件：假資料測試與一次真正的 `Write` 都新增一行，而且紀錄中沒有 prompt 或檔案內容。

</details>

**Track A** 做完前三題，接著看 [5.1–5.4](#track-a-start)。練習 4、5 想試再做。

### 練習 4：接一個受限 MCP server

這題可以到 A3 再做。假設說明書搬到另一個資料夾，先問清楚外接的檔案服務能讀哪裡、能不能寫。這些限制只管這個服務，其他工具要分開設定。

```text
我要連一個 filesystem MCP server。請先解釋它會看到哪個目錄、有哪些 tools、如何移除，再等我批准；不要直接安裝。
```

<details markdown="1">
<summary>展開練習 4 與 MCP 2026 補充</summary>

1. 建立一個只放假資料的資料夾。
2. 按 [Claude Code MCP 文件](https://code.claude.com/docs/en/mcp) 連接。依 [A3 的檔案測試](../tracks/cli/A3-cli-production.md#cli-9) 分別限制目錄和寫入。
3. 先列 tools，再讀一個假檔案，最後移除 server。
4. 成功條件：讀指定資料夾成功；要求讀外面路徑時失敗。

MCP 的三個核心抽象：**Tools** 是模型可呼叫的動作，**Resources** 是可讀資料，**Prompts** 是 server 提供的 prompt 樣板。多數入門 server 先用 Tools。

`2026-07-28` 規格把核心改為 stateless request／response，移除 `initialize`／`notifications/initialized` 與 `Mcp-Session-Id`，並用 MRTR 處理需要補資料的多回合請求。這是 SDK／server 作者才需要深入的遷移內容；只連現成 server 的讀者先確認 host 與 server 支援同一版即可。

</details>

### 練習 5：用一個 Subagent 做唯讀檢查

只有一份說明時，自己看最快。文件多了，再讓另一個助手找出哪裡寫了測試方法。先確認 `Explore` 可用，並檢查它能用的工具。想限制成只能搜尋和讀檔，可用下方的 `docs-finder`。

```text
請把這項工作交給已設定好的唯讀助手。找出哪些文件說明了怎麼測試。
最多列出三個檔案路徑，各附一句理由。找不到就說找不到。不要改檔或執行指令。
```

逐一打開它列的檔案核對。如果只查剛才的 `README.md`，答「沒找到測試方法」就對了。

<details markdown="1">
<summary>展開練習 5 與自訂 Subagent 範例</summary>

Claude Code 內建的主要 Subagents 是 `Explore`、`Plan` 和 `general-purpose`。其他名稱可能來自 plugin、組織設定或你自己寫的 `.claude/agents/<name>.md`，不能假設每台機器都有。

需要自訂助手時，把這段存成 `.claude/agents/docs-finder.md`，重新開啟對話。請它接手前先核對工具和讀取範圍。

```markdown
---
name: docs-finder
description: Find documentation related to a named feature and return file paths. Use for read-only documentation discovery.
tools: Read, Glob, Grep
model: haiku
---

Search only. Return up to three file paths with one-sentence reasons. If none match, say so. Do not edit files or run shell commands.
```

Claude Code 透過 `Agent` 工具把工作交給 Subagent。它有自己的對話內容和權限設定，所以要一次交代清楚任務和必要的背景。做完後，它會把摘要傳回主對話。簡單的問題、需要反覆討論的事，或必須參考大段對話的工作，留在主對話處理比較方便。

</details>

## 先看 5.1–5.7 怎麼接在一起

圖上的箭頭表示資料怎麼傳，跟安裝順序無關。從中間的 **Agent loop** 開始，沿著兩條綠色箭頭看。助手透過 MCP 請求外部資料，讀完回傳結果，再決定要不要繼續。左下角的 Hook 可以記錄這次請求。要確認檔案有沒有改過，還得比對內容。

![Claude Code 5.1–5.7 關係圖：CLAUDE.md 與 Skill 提供 context，Agent loop 透過 MCP 使用外部工具，Hook 依事件檢查，Subagent 與 Worktree 分別隔離 context 和檔案，Plugin 只負責打包](../resources/diagrams/claude-code-system-flow.png)

<a id="track-a-start"></a>

## 5.1 — Claude Code 基礎

<a id="-claudemd-設計-prompts依-5-原則"></a>

回到 A2 的講義。想讓助手找出失效連結，可以在 `CLAUDE.md` 寫「只報告，不改講義」。要擋住寫入，還得在工具設定裡關掉寫入權限。

<details markdown="1">
<summary>展開 5.1：安裝、CLAUDE.md、Skills 相容層與設定位置</summary>

你可以在 CLI、Desktop、VS Code 或 JetBrains 裡使用 Claude Code。它能讀寫哪些檔案、使用哪些工具，取決於權限、沙箱、Hook 和組織政策。即使它能執行 shell 指令，也只給它這次任務需要的權限。

<div align="center" markdown="1">

| Scope | 常見位置 | 適合放什麼 |
|:---|:---|:---|
| Managed | 作業系統的管理路徑 | 組織政策 |
| User | `~/.claude/CLAUDE.md` | 個人跨專案偏好 |
| Project | `./CLAUDE.md` 或 `./.claude/CLAUDE.md` | 團隊共享規則 |
| Local | `./CLAUDE.local.md` | 不進 Git 的本機設定 |

</div>

`.claude/rules/*.md` 可依 `paths` 延後載入。`.claude/skills/<name>/SKILL.md` 則是按需知識或流程。舊 `.claude/commands/*.md` 仍能產生 slash command，但新內容優先教 Skills。

常用入口以現行 [Commands reference](https://code.claude.com/docs/en/commands) 為準。第一次只記 `/help`、`/model`、`/permissions`、`/memory`、`/agents` 和 `/usage`；功能會更新，不把固定「十大指令」當長期標準。

</details>

## 5.2 — MCP（Model Context Protocol）基礎

<a id="52--mcpmodel-context-protocol-基礎"></a>

**Tool Use（使用工具）** 是讓助手實際做一件事。內建工具能查講義連結就夠了。資料放在別的服務，才考慮用 MCP 這個共用接頭。

**連接 MCP 前先問五件事**

1. **能讀、能改什麼？** 第一次先開用得上的唯讀工具。
2. **哪把鑰匙交給誰？** 分清你的應用程式連 MCP 伺服器用的憑證，以及伺服器連其他服務用的憑證。只給需要的權限。
3. **誰能在動手前攔住它？** 在你使用的 AI 應用中，確認寄送、寫入或刪除會先問人。單靠提示詞無法強制停止。
4. **在哪裡跑？資料去哪？** 看它能看到哪些檔案、會把資料傳給哪些服務。
5. **怎麼停用？** 先找到關閉工具、收回憑證和移除設定的位置。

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

## 5.3 — Skills：按需操作卡

<a id="53--skillsclaude-code-的行為層-claude-code-生態最關鍵的一層"></a>
<a id="-skillmd-設計-prompts含-skill-creator-替代"></a>

先讀[工具呼叫助教的 README](../examples/stage-5/tool-calling-tutor/README.md)，暫時不用安裝。打開 `SKILL.md`，看看什麼時候該用這個 Skill。如果模型沒查天氣就回答台北的氣溫，可以請助教找原因。只想改錯字時，就用不到它。換成你寫的講義檢查卡，什麼時候該用？什麼時候用不到？各寫一個例子。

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

## 5.4 — Plugins 與 Marketplaces

分享一張操作卡，附上用法就夠了。想把多張卡和工具一起交給同學，可以打包成 **Plugin**。**Marketplace** 是讓人挑選這些套件的目錄。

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

**Track A** 讀到這裡，先做[自我檢查](#track-a-check)。5.5–5.8 留到需要時再讀。

<a id="track-b-start"></a>

## 5.5 — Subagents：把大段工作隔離出去

<a id="55--subagentsclaude-code-原生-multi-agent-機制-2025-新功能"></a>
<a id="可派遣的-subagent-有哪些"></a>

**從 Stage 4 接著讀**　寫台北旅遊簡介時，你可以請另一個助手查資料，自己留在原本的對話裡寫稿。這個分頭工作的助手叫 **Subagent**。想先看其他名詞，回到[核心詞表](#stage5-terms)。

交代任務時，說清楚要查哪裡、帶回什麼、何時停。例如「只讀這兩份景點介紹，列出開放時間和出處。找不到就停，別猜，也不要發布。」

### 派 Subagent 前的三個檢查

<a id="subagent-preflight-checks"></a>

在 prompt 寫「只能讀，不要寄信」只是提醒，不會擋下任何動作。先在設定中限制可用工具和回合數，再確認限制有生效。派出前先看這三件事：

1. **工具**：沒寫 `tools` 時，Subagent 會繼承主對話能用的工具，包含寫檔和執行指令。只列出任務需要的工具。
2. **權限模式**：主對話開著 `bypassPermissions`、`acceptEdits` 或 auto 模式時，Subagent 會用同一個模式。Claude Code 會忽略它自己設定的 `permissionMode`。
3. **回合上限**：用 `maxTurns` 限制它最多跑幾個回合。到上限時它會停下來。Claude Code v2.1.246 起會把這時交回的結果標為「未完成」。接手前，先確認任務做到哪裡。

只給讀取工具也不等於安全。`Read`、`Grep`、`Glob` 仍讀得到專案裡和任務無關的檔案，例如 `.env`。要限制讀取範圍，得靠權限規則或沙箱，可以對照 [Stage 7 的 Harness 檢查表](07-multi-agent-production.md#harness-的-8-個核心元件)。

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

自訂 Subagent 的 `description` 是路由提示，不是程式碼層的 `if`。Prompt 要 self-contained，明寫任務、範圍、工具、輸出和停止條件。工具和回合上限也要寫進設定，見上方的三個檢查。現行官方也支援 `skills`、`mcpServers`、permissions、hooks 與 `isolation: worktree` 等設定；只在真的需要時加。

多開 agent 會增加 token、延遲與整合工作。不要宣稱固定倍數；用你的任務、模型和用量記錄實測。

進階 15 個可複製 recipe：[`resources/subagent-cookbook.md`](../resources/subagent-cookbook.md)。組合與排錯：[`resources/subagent-advanced.md`](../resources/subagent-advanced.md)。

</details>

## 5.6 — 平行工作與 Worktree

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

### 選讀：讓 AI 幫忙審查修改

**Agent 輔助審查（Agent-assisted review）**：讓另一位 AI 幫手讀這次的修改，指出可能的問題和位置。像同學幫忙看作業。先用自己的小範例驗證建議，再由人決定採不採用。

Anthropic 的 [Code Review](https://code.claude.com/docs/en/code-review) 可讀 GitHub PR 的差異和相關程式，留下意見。[REVIEW.md](https://code.claude.com/docs/en/code-review-customize) 可以寫清楚要檢查什麼。測試仍由 CI 或人執行。

[Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) 把審查、修正和核准串在一起。

- **Code Review** 已正式推出，負責找問題並留下證據。
- **PR Steward（Beta）** 處理 CI 失敗、合併衝突或審查意見，可能推送修正。
- **Claude Approvals（Beta）** 依團隊政策核准或轉交人。能否合併由儲存庫規則與權限決定。

第一次先讓審查者唯讀，提出一個可驗證的問題，再由你檢查。正式服務需 GitHub 和適用的 Claude 方案，使用費見官方文件。

<small>2026-12-03 UTC</small>

## 5.7 — Agent loop 解剖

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

把答案畫成六格箭頭圖，再用 100–150 字比較 [Stage 3 的最小 ReAct loop](03-tool-use-and-hello-agent.md) 多了哪些控制邊界。

`anthropics/claude-agent-sdk-python` 值得讀，但它是 SDK client／wrapper，不是 Claude Code 完整 runtime source。可以讀 message types、transport、query options 與 error handling；不要在 `_internal/client.py` 找不到完整 LLM loop 時誤以為自己漏看。

</details>

## 5.8 — Claude Agent SDK（選修）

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

安裝套件是 `claude-agent-sdk`／`@anthropic-ai/claude-agent-sdk`；舊 `claude-code-sdk` 名稱已遷移。SDK 支援 Anthropic API，也有 Bedrock、Claude Platform on AWS、Google Cloud Agent Platform 與 Foundry 的官方認證路徑。

SDK 會執行命令並保存 session state，不能把它當成普通 stateless text API。上線前要做容器／sandbox、network control、credential isolation、resource limits、audit log 與人類批准。先讀 [Hosting](https://code.claude.com/docs/en/agent-sdk/hosting) 和 secure deployment 文件。

</details>

## 🎯 精選 Projects 與學習資源

第一次只選一個跟眼前練習相符的入口。五星是本學習地圖的編輯建議，不是人氣排行榜。

**本章先做這個：** [`tool-calling-tutor`](../examples/stage-5/tool-calling-tutor/README.md) ⭐⭐⭐⭐⭐ — 它是 repo 內可直接照著做的 Skill 範例。要查 Claude Code 本身的版本與問題，再看 [`anthropics/claude-code`](https://github.com/anthropics/claude-code) ⭐⭐⭐⭐⭐。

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
<tr><td><a href="https://github.com/trailofbits/skills-curated">skills-curated</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>觀察 marketplace 如何加入人工安全審查與信任說明。</td></tr>
<tr><td><a href="https://github.com/rohitg00/awesome-claude-code-toolkit">awesome-claude-code-toolkit</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>探索 agents、skills、hooks 與 templates 的社群入口。</td></tr>
<tr><td><a href="https://github.com/anthropics/life-sciences">life-sciences</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>讀單一領域 marketplace 的結構；內容本身偏生科。</td></tr>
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

<a id="-進入-stage-6-前的自我檢查"></a>

<a id="track-a-check"></a>

## ✅ 進入下一站前的自我檢查

**Track A 先看這兩項。**

- [ ] 做完前三題，能指出說明漏了哪一步，也能說明為什麼要另外確認檔案有沒有寫入。
- [ ] 能說出 `CLAUDE.md`、Skill 和 Hook 各做了什麼。接外部服務或分享整套設定時，知道何時要用 MCP 或 Plugin。

兩項都做到，就到 [A3](../tracks/cli/A3-cli-production.md) 試著把檢查用在自己的工作上。

**Track B 用旅遊簡介試試看。**

- [ ] 要分頭查資料或分開改檔時，能選對 Subagent 或 Worktree。
- [ ] 我能指出景點開放時間的來源。兩份介紹說法不同時，助手應該先停下來，請人確認。
- [ ] 能分清寫程式的助手、轉送請求的服務和在本機跑模型的工具。
- [ ] 能說出什麼時候用終端機就夠了，什麼時候才需要 SDK。

景點介紹有幾百份，每次都要從頭翻嗎？到 [Stage 6 — Memory & RAG](06-memory-rag.md) 學怎麼找出相關段落，並決定哪些資訊值得留下來。
