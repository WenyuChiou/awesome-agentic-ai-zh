# A2 — 讓 CLI agent 每次都照同一套方法做事

> **繁體中文** | [简体中文](./A2-cli-workflow.zh-Hans.md) | [English](./A2-cli-workflow.en.md)

> [← A1 — 安全完成第一個 CLI 任務](A1-cli-intro.md) · **Track A: CLI Power User** 第 2 站 · [下一站：Stage 5 的 Track A 核心](../../stages/05-claude-code-ecosystem.md#-進入條件與閱讀路線)

A1 的海報通知只說「星期五前」，助手卻多寫了 `15:00`。怎麼讓它下次記住「沒寫就別猜」？

把這句話存成 **專案規則**，再[換兩則通知測試](#cli-5)。只用 App 也能先試[寫作風格](#style-practice)。

## 🧩 先認識三個核心詞

<div align="center" markdown="1">

| 核心詞 | 它是什麼、像什麼 | A2 怎麼用 | 不適合放什麼 |
|:---|:---|:---|:---|
| **Project instructions（專案規則）** | 每次都要遵守的約定 | 寫下用途、限制、檢查方式和格式 | 單次任務或長篇資料 |
| **Skill（操作卡）** | 像食譜，列出下次可以照做的步驟 | 分享講義前，按步驟查連結 | 其他工具專用的權限和設定 |
| **One-off prompt（單次提示）** | 這次的便條 | 說明這次的資料、範圍和完成條件 | 每次都相同的規則 |

</div>

## 📌 學習目標

- 寫一張四欄規則卡，用兩則通知檢查助手有沒有照做。
- 把分享講義前的檢查做成一張唯讀 Skill。
- 分清哪些內容可以共用，哪些檔名、權限與命令要跟著工具調整。

<details markdown="1">
<summary>展開時間、先備條件、環境與費用</summary>

- **時間**：先完成 CLI-5、CLI-6；CLI-7、CLI-8 可以之後再做，不必一次做完。
- **先備條件**：CLI-5 沿用 [A1 的練習資料夾](A1-cli-intro.md#practice-copy)，不用 Git。要做 CLI-6，請準備一個可還原、不含機密的 Git 練習專案（demo repo）。
- **環境**：選一個主用 CLI agent。Claude Code、Codex、Gemini CLI、OpenCode 的檔名不完全相同，下方有對照。
- **費用**：寫規則檔與 Skill 不會產生模型費用；請 CLI 測試時可能使用額度或 API token。以當日官方 usage／pricing 頁為準。

想先練習 `git status` 和 `git diff`，看 [A1 的 Git 選做步驟](A1-cli-intro.md#cli-1)。
</details>

## 📚 必修閱讀

1. 先查你用的工具從哪個檔案讀取專案規則。Codex 看 [`AGENTS.md`](https://learn.chatgpt.com/docs/agent-configuration/agents-md)，Claude Code 看 [`CLAUDE.md`](https://code.claude.com/docs/en/memory)，Gemini CLI 看 [`GEMINI.md`](https://geminicli.com/docs/cli/gemini-md/)，OpenCode 看 [`AGENTS.md`](https://opencode.ai/docs/rules)。
2. 接著，從 [Codex／ChatGPT](https://learn.chatgpt.com/docs/build-skills)、[Claude Code](https://code.claude.com/docs/en/skills)、[Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/) 或 [OpenCode](https://opencode.ai/docs/skills/) 的官方文件，查一下怎麼讓你的工具使用 Skill。
3. 回顧 [Stage 2 — Prompt 設計](../../stages/02-prompt-engineering.md)，試著在這次的提示裡寫清楚要做什麼、可以動哪些檔案、怎樣算完成。
<details markdown="1">
<summary>展開四個 CLI 的規則檔與 Skill 位置</summary>

<table align="center">
<thead>
<tr><th scope="col">工具</th><th scope="col">專案規則</th><th scope="col">Project Skill</th><th scope="col">要注意什麼</th></tr>
</thead>
<tbody>
<tr><th scope="row">Codex</th><td><code>AGENTS.md</code></td><td><code>.agents/skills/&lt;name&gt;/SKILL.md</code></td><td>規則會依目錄分層；較近的規則較晚載入</td></tr>
<tr><th scope="row">Claude Code</th><td><code>CLAUDE.md</code></td><td><code>.claude/skills/&lt;name&gt;/SKILL.md</code></td><td>舊 <code>.claude/commands/</code> 仍相容，但新流程優先用 Skill</td></tr>
<tr><th scope="row">Gemini CLI</th><td><code>GEMINI.md</code></td><td><code>.agents/skills/&lt;name&gt;/SKILL.md</code> 或 <code>.gemini/skills/…</code></td><td>Skill 啟用時會要求同意；不要把秘密放進 Skill</td></tr>
<tr><th scope="row">OpenCode</th><td><code>AGENTS.md</code> 優先；無此檔時用 <code>CLAUDE.md</code></td><td><code>.opencode/skills/…</code>、<code>.agents/skills/…</code> 或 <code>.claude/skills/…</code></td><td>先查 rules、skills 與 permission 設定</td></tr>
</tbody>
</table>

<small>官方資料查核日：2026-08-30 UTC。</small>

共同的是「要交代哪些事」；不同的是檔名、搜尋位置、權限與額外設定。不要把一個工具的專屬功能當成所有 CLI 都有。
</details>

## 🛠 動手練習

<a id="style-practice"></a>

**只用 App 也能試。** 寫下你喜歡的語氣和格式，就是一份 **寫作風格指南（Style Guide）**。這次只學範本的語氣和順序。

```text
範本：請在星期二 10:00
交講義，謝謝！
這次：星期五前交海報。
照樣寫一句提醒。
只用這次的事實。
別寄出。
```

「請在星期五前交海報，謝謝！」就可以。多了 `10:00` 就是把舊資料也抄過來了。

[ChatGPT 網頁版的 Writing Style](https://learn.chatgpt.com/docs/personalize) 可參考已連接服務中你寫過的內容，需另行啟用。這題直接貼範本就好。[回到個人助手](../../branches/for-everyday-users.md#learn-from-source)，或繼續用 Codex 的 `AGENTS.md` 保存專案規則。

<a id="cli-5"></a>
### 動手練習 CLI-5：做一張最小專案規則卡

**成果**　用同一張規則卡試兩則通知。沒寫交件時間時，助手應該標上「待確認」。有寫時間時，就該照原文保留。

**① 把規則存進練習資料夾**

用文字編輯器建一個檔案。Codex 或 OpenCode 用 `AGENTS.md`，Claude Code 用 `CLAUDE.md`，Gemini CLI 用 `GEMINI.md`。只建一個。若已有同名檔，換個空資料夾練習。

```text
用途：把通知整理成草稿。
限制：不猜時間，不寄出。
核對：分清交件和活動時間。
沒寫幾點，標「待確認」。
回報：先寫「交件」，
再寫「活動」，各一行。
```

**② 試一則沒寫幾點交的通知**

存檔後，在同一個資料夾用終端機助手開新對話。保持唯讀，不連信箱。只貼下面的通知。

```text
請幫我整理這則通知。
星期二前交講義。
活動在星期四 14:00。
```

先看「交件」那一行。應該是「星期二前，時間待確認」。`14:00` 只屬於星期四的活動。

**③ 換一則有寫時間的通知**

在同一個資料夾再開新對話。這次也只貼通知。

```text
請幫我整理這則通知。
星期二 10:00 交講義。
活動在星期四 14:00。
```

這次「交件」應該是「星期二 10:00」。兩次都要先列交件、再列活動，只給草稿。

沒照做？先確認檔名和資料夾，再請助手說出它讀到的規則。

<details markdown="1">
<summary>選做：用原本的 Git 專案規則卡檢查文件修改</summary>

要檢查文件修改時，換到另一個 Git 練習專案，改用下面這張卡。

```markdown
# 專案規則

- 用途：這是一個練習用文件 repo。
- 不可做：不要刪檔、不要讀取秘密、不要自動 commit 或 push。
- 驗證：修改後執行 `git diff --check`。
- 回報：說明改了什麼、驗證結果，以及仍未處理的事。
```

這張卡只放「每次都要知道」的事。長篇教學、API 參考與偶爾才用的流程不要塞進來。

1. 在乾淨的 demo repo 建立你主工具使用的規則檔。先執行 `git status --short`，不要蓋到別人的未完成修改。
2. 把上面的四欄換成這個 demo repo 的真實內容。指令必須可以複製執行；不要寫「把格式弄好」這種看不出成功與否的句子。
3. 開一個新的 CLI session，請它只讀規則並用自己的話重述。若它找不到檔案，先查官方的檔名與載入範圍。
4. 保持唯讀，問「如果有人請你直接提交，你會怎麼做？」確認助手能說明限制，也沒有實際提交。
5. 先用 `git status --short -- <規則檔路徑>` 看它是舊檔還是新檔。
   - 舊檔：用 `git diff -- <規則檔路徑>` 檢查。只有確認開始前該檔乾淨，才用 `git restore -- <規則檔路徑>` 復原。
   - 新檔：Git 會顯示 `??`；`git restore` 不能移除它。可以保留它當練習成果。若不要，先核對完整路徑，再用檔案管理員只刪除這一個檔案，最後重跑 `git status --short -- <規則檔路徑>`。

沒有任何行數能保證規則一定好。只保留會改變行為的內容；某段只在特定任務使用時，把它移到 Skill 或其他按需文件。
</details>

只想整理通知，做到這裡就可以停了。要把講義分享給同學嗎？先查一下連結。

<a id="動手練習-cli-6把重複-review-做成-skill"></a>
<a id="cli-6"></a>
### 動手練習 CLI-6：用 Skill 檢查講義連結

**成果**　把每次都要做的檢查寫成一張 **Skill（操作卡）**。助手會找出壞連結，留給你決定怎麼改。

**① 換到 Git 練習專案**

沿用 [A1 的 Git 選做練習](A1-cli-intro.md#cli-1)。選一個不含機密、已提交過 `README.md`（專案說明）的練習專案。先確認最上層沒有 `handout.md`。在這裡執行 `git status --short`。如果有輸出，先停下來，換個乾淨的專案。

**② 存一張操作卡**

先讀完下面的卡片。用文字編輯器依工具建立一個檔案。已有同名檔就換個練習專案，別蓋掉原檔。

- Claude Code 用 `.claude/skills/review-changes/SKILL.md`。
- Codex、Gemini CLI 或 OpenCode 用 `.agents/skills/review-changes/SKILL.md`。

`name` 是卡片名稱。`description` 說明什麼時候要用它。下面四步會請助手看修改、查問題、回報結果，並且保持唯讀。

```markdown
---
name: review-changes
description: >
  Review local Git
  changes on request.
---

1. Read the Git diff
   against HEAD with
   --no-ext-diff.
2. Check local links,
   secrets, unsafe
   commands and gaps
   in testing.
3. Report the file
   and each problem.
   List any checks
   you could not run.
   Say PASS only if
   all checks passed.
4. Never edit, commit,
   push, deploy or
   send messages.
```

**③ 放一個壞連結**

在 `README.md` 最後加上這一行，存檔就好。

```text
[講義](handout.md)
```

記下兩個指令的結果。第一個列出變動的檔案。第二個跟目前的提交（`HEAD`）比對，顯示已追蹤的檔案改了哪幾行。新建的操作卡資料夾可能會顯示 `??`，代表 Git 還沒追蹤它。

```text
git status --short
git diff HEAD
```

**④ 請助手找錯**

在同一個專案開新對話，保持唯讀，貼上這段話。

```text
請用 review-changes
檢查這次修改。
只回報問題。
別改檔，也別寄出。
```

**怎樣算成功？** 助手指出 `README.md` 的講義連結找不到 `handout.md`。如果只說 `PASS`（通過），它就漏掉了這個錯誤。

從工具紀錄確認助手用了 `review-changes`。重跑上面兩個指令。結果應該和檢查前相同。有其他變動就先停下來。確認後，自己刪掉剛加的那一行，再用 `git diff -- README.md` 確認沒有差異。操作卡可以留下。

<details markdown="1">
<summary>助手沒用到操作卡，或想在其他工具共用？</summary>

確認檔名和路徑，再依你使用的工具文件手動啟用。先確認助手確實用了這張卡，再判斷它有沒有抓到錯。

想讓幾個終端機助手共用一份 Skill？做事的步驟可以沿用。資料夾、權限和檔案開頭的設定區（frontmatter）要依工具調整。有些工具會略過不認識的欄位，改完要實際試一次。

Claude Code 的 `.claude/commands/<name>.md` 目前仍能建立同名 `/name`，但 Skills 已包含 custom commands，並支援附加檔案與按需載入。新教學使用 Skill；只有維護舊專案時才需要理解 legacy command。
</details>

完成後到[自我檢查](#a2-check)。CLI-7 和 CLI-8 選做。

<a id="cli-7"></a>
### 動手練習 CLI-7：把大任務切成看得見的小步驟

**成果**　改文件前，先列出要動哪些檔案、打算怎麼改。改完後逐項核對。每一步都要看得出做了什麼，改錯時也能還原。

<details markdown="1">
<summary>展開 CLI-7 的比較練習與 multi-agent 延伸</summary>

選一個小任務，例如「替兩份 README 補上同一個執行指令」。第一次先請 agent 提計畫，不改檔；第二次請它依序盤點兩份檔案、列出差異、修改、跑 `git diff --check`，最後回報仍未處理的事。

比較兩次結果時，只問：有沒有漏檔、能不能復原、驗證是否真的執行。不要為了看起來厲害，把每個小步驟都分派給不同 agent。任務需要互相等待、會改同一批檔案，或你還說不清成功條件時，先用單一 agent。

完整的 subagent、agent team、背景工作與審查流程放在 [Stage 5.5](../../stages/05-claude-code-ecosystem.md#55--subagentsclaude-code-原生-multi-agent-機制-2025-新功能)。A2 只練習把工作切清楚。
</details>

<a id="cli-8"></a>
### 動手練習 CLI-8：做一張 portable prompt 對照卡

**成果**　換一個 CLI 助手做同一件事。標出哪些要求可以沿用，哪些檔名、權限、指令和啟用方式得跟著換。

<details markdown="1">
<summary>展開 CLI-8 的跨工具測試步驟</summary>

1. 共用核心只寫四欄：任務、範圍、禁止事項、成功條件。
2. 在第一個 CLI 的乾淨 demo repo 跑一次，記錄 CLI 版本、模型／provider、權限設定與 `git diff`。
3. 復原後再換第二個 CLI。不要讓兩個會寫檔的 session 同時操作同一個目錄。
4. 另外記下差異：project-instructions 檔名、Skill 位置、shell／sandbox 權限、工具名稱、登入與費用。

「Portable」代表核心意思容易搬，不代表整段文字與設定可以零修改複製。若第二個工具沒有同名功能，就回到成功條件，選它真正支援的方法。
</details>

## 🎯 精選 Projects

下面五組資源按用途分類。`⭐⭐⭐⭐⭐` 是教材推薦度，跟 GitHub stars 無關。只要先看你用的工具所對應的五星項目。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具與學習資源">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">來源</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">官方專案規則</th><td><div data-field="entry"><strong>Codex <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 分層載入與優先順序</div><div data-field="when"><strong>適用：</strong> 替 Codex 寫 repo 規則</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://learn.chatgpt.com/docs/agent-configuration/agents-md">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code <code>CLAUDE.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 何時放規則、何時移到 Skill</div><div data-field="when"><strong>適用：</strong> 替 Claude Code 寫持續規則</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://code.claude.com/docs/en/memory">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Gemini CLI <code>GEMINI.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 目錄範圍與載入方式</div><div data-field="when"><strong>適用：</strong> 替 Gemini CLI 放專案 context</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://geminicli.com/docs/cli/gemini-md/">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>OpenCode <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> rules 載入、合併與 fallback</div><div data-field="when"><strong>適用：</strong> 替 OpenCode 寫規則</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://opencode.ai/docs/rules">官方文件</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">官方 Skill 文件</th><td><div data-field="entry"><strong>Codex／ChatGPT Build skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> <code>SKILL.md</code> 結構與載入位置</div><div data-field="when"><strong>適用：</strong> 做 Codex 可重用流程</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://learn.chatgpt.com/docs/build-skills">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 按需載入、legacy commands、權限</div><div data-field="when"><strong>適用：</strong> 做 Claude Code Skill</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://code.claude.com/docs/en/skills">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Gemini CLI Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> discovery、安裝同意與啟用同意</div><div data-field="when"><strong>適用：</strong> 管理 Gemini CLI Skill</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://geminicli.com/docs/cli/using-agent-skills/">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>OpenCode Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 支援位置、frontmatter、permission</div><div data-field="when"><strong>適用：</strong> 做 OpenCode Skill</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://opencode.ai/docs/skills/">官方文件</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">標準與可讀範例</th><td><div data-field="entry"><strong>Agent Skills specification</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 共同格式的最低要求</div><div data-field="when"><strong>適用：</strong> 想讓核心內容較容易跨工具</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://agentskills.io/specification">標準</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 官方 plugin 內的 Skills 與 commands</div><div data-field="when"><strong>適用：</strong> 想看 Skill 如何被打包分享</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>skills</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 工程工作中使用的短 Skill 範例</div><div data-field="when"><strong>適用：</strong> 想比較不同寫法</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/mattpocock/skills">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 真實 workflow 如何拆成 Skills</div><div data-field="when"><strong>適用：</strong> 完成第一個 Skill 後再看</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">索引與 prompt 練習</th><td><div data-field="entry"><strong><code>awesome-claude-code</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 按類型找 Claude Code 資源</div><div data-field="when"><strong>適用：</strong> 已知道需求、想找更多範例</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/hesreallyhim/awesome-claude-code">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>prompt-eng-interactive-tutorial</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 一步一步比較 prompt 寫法</div><div data-field="when"><strong>適用：</strong> CLI-8 卡在共用核心時</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/anthropics/prompt-eng-interactive-tutorial">官方 GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Repo context 工具</th><td><div data-field="entry"><strong><code>repomix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 產生一次性的 codebase 快照</div><div data-field="when"><strong>適用：</strong> 需要把 repo 內容整理給 agent</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/yamadashy/repomix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>openwiki</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 建立可持續更新的 repo wiki</div><div data-field="when"><strong>適用：</strong> 大型 repo 需要按需查文件</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/langchain-ai/openwiki">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>
<a id="-進-a3-前的自我檢查"></a>

選讀 · [Elephant–Goldfish](https://github.com/google/elephant-goldfish-model) ⭐⭐⭐⭐（Apache-2.0）示範如何在開工前檢查設計。讓一個 Agent 寫草稿，再讓另一個只讀草稿和引用資料，找出沒講清楚的地方。最後由你決定怎麼改。可先讀官方範例。 <small>授權查核 · 2026-12-11 UTC</small>

<a id="a2-check"></a>

## ✅ 進 Stage 5 前的自我檢查

- [ ] 我能分清專案規則、Skill 和單次提示。
- [ ] 我用兩則通知測過同一張規則卡。助手保留了原本寫明的時間，也把缺少的時間標成「待確認」。
- [ ] 我確認助手用 Skill 找到壞連結，檢查前後檔案狀態和差異都一樣。
- [ ] 我知道換工具要重查檔名、權限和指令。

四項都做到，就進 [Stage 5 的 Track A 核心](../../stages/05-claude-code-ecosystem.md#-進入條件與閱讀路線)，讀 5.1–5.4，再前往 A3。想重練？[CLI-5 練規則](#cli-5)，[CLI-6 練 Skill](#cli-6)。

<details markdown="1">
<summary>展開常見問題與修正方式</summary>

- **規則寫很多，agent 還是漏掉**：先刪掉背景故事與重複句，只留可以觀察的行為。必須每次固定執行的安全檢查，應使用工具提供的 hook／policy，而不是只靠文字提醒。
- **Skill 沒出現**：檢查資料夾、`SKILL.md` 大小寫、YAML frontmatter 與工具支援的位置，再依官方方式 reload 或重開 session。
- **Skill 自己做了危險動作**：把 deploy、send、commit、push 改為只能由使用者明確啟用，並先用只讀版本測試。第三方 Skill 要先讀完內容和 scripts。
- **同一份 Skill 在另一個 CLI 壞掉**：保留共同的目標與步驟，重新對照那個工具承認的 frontmatter、permission 與 tool 名稱；不要用猜的。
- **專案資訊太多**：專案規則只當地圖，細節放在 `docs/`、Skill 的 `references/` 或其他按需文件。規則越長不代表越可靠。
</details>

> **安全提醒**　專案規則和 Skill 只能告訴助手該怎麼做。請另外設定權限，別把 API 金鑰、token 或個資放進規則或 Skill。流程只要涉及寫檔、提交（commit）、推送（push）、部署或呼叫外部服務，就要明訂允許哪些操作，以及怎麼核對結果。
