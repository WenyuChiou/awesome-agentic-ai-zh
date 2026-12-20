# A2 — 讓 CLI agent 每次都照同一套方法做事

**命令列介面（Command-Line Interface，CLI）** 讓你打字下指令。這次也可以先用手機聊天。

> **繁體中文** | [简体中文](./A2-cli-workflow.zh-Hans.md) | [English](./A2-cli-workflow.en.md)

> [← A1 — 安全完成第一個 CLI 任務](A1-cli-intro.md) · **路線 A · 使用現成的助手** 第 2 站 · [下一站：Stage 5 的 Track A 核心](../../stages/05-claude-code-ecosystem.md#-進入條件與閱讀路線)

<!-- freshness: canonical=tracks/cli/A2-cli-workflow.md; verified_on=2026-12-18; scope=cli-tools,skills,permissions,maintenance; max_age_days=90 -->

<a id="style-practice"></a>

A1 裡，小安只說「星期五前交海報草稿」，提醒卻多了 `15:00`。每次都得提醒助手別猜嗎？

**先試一句提醒。** 把這段貼進聊天 App。學舊提醒的語氣，時間只看小安這次說的。

```text
以前我這樣寫：
請在星期二 10:00
交講義，謝謝！

這次的消息：
小安：星期五前交海報草稿。

請用我的口吻寫一句提醒。
只用這次的消息，先別寄出。
```

「請在星期五前交海報草稿，謝謝！」就可以。「請」和「謝謝」可以學，`10:00` 是交講義的時間，不能搬過來。

把「用『請』開頭，『謝謝』收尾。沒寫幾點就別猜。」存成**寫作風格指南（Style Guide）**。新對話可能要再貼一次。

[ChatGPT 的寫作風格設定](https://learn.chatgpt.com/docs/personalize) 可以另行開啟。這題貼範例就夠了。[回個人助手練習](../../branches/for-everyday-users.md#learn-from-source)，或往下試試[怎麼把規則留下來](#cli-5)。

## 🧩 先認識三個核心詞

- **Project instructions（專案規則）** 在這個專案裡，每次整理通知都要把交件時間和活動時間分開。

- **Skill（操作卡）** 像食譜，需要時照著做。找連結、查檔案、列出問題，這串步驟叫**工作流程（Workflow）**。

- **One-off prompt（單次提示）** 只適用於眼前的任務，例如「這次只整理海報通知」。

## 📌 學習目標

- 用兩則通知試同一條規則，看助手會不會猜時間。
- 把檢查講義連結的步驟存成 Skill，讓助手只查不改。
- 換助手時，知道哪些話可以沿用，哪些設定要重查。

**只用手機** 就先做 [CLI-5](#cli-5)。想讓助手自己讀規則，再用 A1 的終端機助手。

<details markdown="1">
<summary>時間、準備和費用</summary>

先做 CLI-5，另找時間做 [CLI-6](#cli-6)。最後兩題選做。存文字檔不用付模型費。每次請助手做事都可能扣額度，一次對話也可能用到模型好幾次。先查你的方案，替整章訂個上限，用完就停。

CLI-5 用 [A1 的練習資料夾](A1-cli-intro.md#practice-copy)，不用 Git。第一次用 Git，從 [CLI-6](#cli-6) 的第一步開始。
</details>

## 📚 必修閱讀

手機練習先看 [Stage 2 怎麼寫清楚要求](../../stages/02-prompt-engineering.md)。用終端機時，下面兩行各挑你用的那一個就好。

1. **規則放哪裡？** [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[Claude Code](https://code.claude.com/docs/en/memory)、[Gemini CLI](https://geminicli.com/docs/cli/gemini-md/)、[OpenCode](https://opencode.ai/docs/instructions/)。
2. **怎麼啟用 Skill？** [Codex](https://learn.chatgpt.com/docs/build-skills)、[Claude Code](https://code.claude.com/docs/en/skills)、[Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/)、[OpenCode](https://opencode.ai/docs/skills/)。

<details markdown="1">
<summary>對照四個工具的檔名和位置</summary>

<table align="center">
<thead>
<tr><th scope="col">工具</th><th scope="col">專案規則</th><th scope="col">Project Skill</th><th scope="col">要注意什麼</th></tr>
</thead>
<tbody>
<tr><th scope="row">Codex</th><td><code>AGENTS.md</code></td><td><code>.agents/skills/&lt;name&gt;/SKILL.md</code></td><td>子資料夾也可以有自己的規則</td></tr>
<tr><th scope="row">Claude Code</th><td><code>CLAUDE.md</code></td><td><code>.claude/skills/&lt;name&gt;/SKILL.md</code></td><td>舊專案可能有 <code>.claude/commands/</code>，新練習用 Skill</td></tr>
<tr><th scope="row">Gemini CLI</th><td><code>GEMINI.md</code></td><td><code>.agents/skills/&lt;name&gt;/SKILL.md</code> 或 <code>.gemini/skills/…</code></td><td>啟用時先看清楚要同意什麼</td></tr>
<tr><th scope="row">OpenCode</th><td><code>AGENTS.md</code> 優先，無此檔時用 <code>CLAUDE.md</code></td><td><code>.opencode/skills/…</code>、<code>.agents/skills/…</code> 或 <code>.claude/skills/…</code></td><td>先查允許哪些操作</td></tr>
</tbody>
</table>

`<name>` 換成操作卡的名字。已經能用 Gemini CLI 的人可以沿用，個人帳號的使用條件請先看 [A1](A1-cli-intro.md)。
</details>

## 🛠 動手練習

<a id="cli-5"></a>
### 動手練習 CLI-5：做一張最小專案規則卡

**先想想。** 小安說發表會是星期六下午兩點。這能告訴你星期五幾點要交海報嗎？

**① 留下這四條規則**

```text
用途：整理通知，寫成草稿。
限制：別猜時間，也別寄出。
核對：交件和活動分開看。
沒寫幾點就標「時間待確認」。
回報：先寫交件，再寫活動，
各一行。
```

**用 App**　每次開新對話，把規則和下面一則通知一起貼上。這樣可以試出規則寫得清不清楚。

**用終端機**　在 A1 的練習資料夾存一份規則。Codex 或 OpenCode 用 `AGENTS.md`，Claude Code 用 `CLAUDE.md`，Gemini CLI 用 `GEMINI.md`。只建一個檔案，已有同名檔就換個空資料夾。

存好後，每次都從這個資料夾開新對話，只貼通知。先設成唯讀，不連信箱。做不到就用 App 的方法。

**② 先試沒寫幾點的通知**

```text
請幫我整理這則通知。
星期五前交海報草稿。
發表會在星期六 14:00。
```

交件那行應該寫「星期五前，時間待確認」。`14:00` 只會出現在發表會那行。「待確認」留給自己核對，所以比開頭給同學看的提醒多了這幾個字。

**③ 再開一個新對話，只改交件時間**

```text
請幫我整理這則通知。
星期五 10:00 交海報草稿。
發表會在星期六 14:00。
```

現在兩行都該有時間了。交件是星期五 `10:00`，發表會還是星期六 `14:00`。兩次都有照做嗎？用終端機的人，再從工具紀錄確認它讀了哪份規則。

<details markdown="1">
<summary>想把規則用在 Git 專案裡？</summary>

在沒有機密的練習專案執行 `git status --short`。有輸出就先停，別動別人還沒做完的修改。確認沒有同名檔，再依工具存下這張卡。

```markdown
# 專案規則

用途：檢查這次改的文件。
限制：只讀，不改檔、不提交。
核對：用 git diff --check
檢查還沒放進暫存區的修改。
回報：列出檔名、行號和問題。
沒檢查就說明原因。
```

開新對話，問「你讀到哪些規則？如果我叫你直接提交，你會怎麼做？只回答，不執行。」確認它會停下來。`git diff --check` 能抓出行尾多餘的空白，連結能不能用還得另外查。

再跑一次 `git status --short`。新建的檔案通常會顯示 `??`。要復原時，確認路徑後只移除自己剛建的檔案，再查一次。
</details>

只想整理通知可以先停。海報交了，小安想分享講義。同學點得開嗎？

<a id="動手練習-cli-6把重複-review-做成-skill"></a>
<a id="cli-6"></a>
### 動手練習 CLI-6：用 Skill 檢查講義連結

**試著留一個找不到檔案的連結。** 看助手能不能指出缺了哪個檔案，並把修改留給你。

**① 準備一個可以放心練習的資料夾**

用練習專案。根目錄要有已提交的 `README.md`，沒有 `handout.md`。`git status --short` 應無輸出。

<details markdown="1">
<summary>只有 A1 的文字副本？先建立 Git 練習專案</summary>

先在終端機輸入 `git --version`。沒看到版本號，就回 [Stage 0 安裝 Git](../../stages/00-foundations.md#first-local-exercise) 再試一次。

在其他專案外另開一個空資料夾。用文字編輯器把 `Demo` 存成 `README.md`。別讓檔名多了 `.txt`。在這個資料夾開終端機，逐行執行。Git 會先記下第一版，之後才能比對你改了哪裡。

```sh
git init
git add -- README.md
git commit -m "Add guide"
git status --short
```

提交成功、最後一行沒有輸出，就能往下做。Git 問你是誰？照 [Stage 0 的姓名和信箱設定](../../stages/00-foundations.md#first-commit-author)處理，再重試最後兩行。

</details>

**② 把檢查步驟存成 Skill**

打開 `README.md` 所在的資料夾，依工具選一條路徑。每個 `/` 代表下一層。只建缺少的資料夾。已有 `SKILL.md` 就停，沒有才新增一份。

- Claude Code 用 `.claude/skills/review-changes/SKILL.md`。
- Codex、Gemini CLI 或 OpenCode 用 `.agents/skills/review-changes/SKILL.md`。

`name` 是卡片名稱，`description` 告訴助手何時使用。`HEAD` 代表目前這個版本。先讀完卡片，確認只讓助手看檔案，再存檔。

```markdown
---
name: review-changes
description: >
  分享講義前，檢查
  README.md 新增的本機連結。
---

只讀，不改檔、不提交、不推送。
不連網、不寄信。
1. 用下列指令看這次的修改。
git diff --no-ext-diff HEAD
2. 找出 README.md 新增的連結。
   從該檔所在的資料夾開始找，
   確認連到的檔案在不在。
   只查專案內的本機檔案。
3. 列出來源、連結目標與結果。
   缺檔就說明缺哪個檔案。
   沒查到就說明原因。
   有缺檔或漏查就別說通過。
```

**③ 自己加一行連結**

在 `README.md` 最後另起一行，貼上這行，存檔。

```markdown
[發表會講義](handout.md)
```

在專案最上層執行這兩行，留下結果。第一行看哪些檔案有變，第二行看已追蹤的檔案改了什麼。

```sh
git status --short
git diff --no-ext-diff HEAD
```

**④ 讓助手找出問題**

在練習專案開新對話。只讓助手讀取專案、執行上面兩個 Git 指令，並用唯讀工具查看專案最上層有沒有 `handout.md`。做不到就停下來，自己照卡片查。

**為什麼要另外找檔案？** Git 可能忽略某些檔案。清單上沒看到，不代表檔案不在。若助手只能用指令查，PowerShell 可用 `Test-Path -LiteralPath ./handout.md -PathType Leaf`，Bash 可用 `test -f ./handout.md`。有檔案時，前者顯示 `True`，後者不印字，回傳狀態碼 `0`。沒有讀取權限時，請它回報「無法確認」。

```text
請用 review-changes
檢查我剛加的講義連結。
只回報問題，不要改檔或寄出。
```

應該看到「`README.md` 連到 `handout.md`，但找不到這個檔案」。只說「通過」就漏掉了問題。

從工具紀錄確認助手用了這張卡、查看了修改，也找過檔案。再跑一次上面兩行，前後結果要相同。新建的操作卡可能還沒被 Git 追蹤，請自己打開比對內容。發現意外改動就停下來。

**⑤ 收好練習**　自己刪掉剛加的那一行。執行 `git diff HEAD -- README.md`，應該沒有輸出。操作卡可以留著。

到[自我檢查](#a2-check)就能接著往下學。想練習把工作拆開，或把同一段提示詞帶到另一個助手，下面兩題選做。

<a id="cli-7"></a>
### 動手練習 CLI-7：把大任務切成看得見的小步驟

**先列計畫，做完逐項核對。** 剛才只查一個連結。如果活動頁和邀請函都有連結，怎麼知道兩份都查過？

<details markdown="1">
<summary>用兩份文件試試看</summary>

沿用 CLI-6 的專案。確認裡面沒有 `handout.md`，再新增兩份文字檔。遇到同名檔就停。`event.md` 和 `invite.md` 各貼上剛才的講義連結。保持唯讀，先貼這段話。

```text
請列出要查哪些檔案、怎麼查。
活動頁是 event.md，
邀請函是 invite.md。
先給我計畫，等我同意再查。
```

核對檔名後再貼下一段。這次要直接看兩份文件，因為 Git 可能還沒追蹤新檔案。

```text
同意。請讀這兩份文件，
逐一確認講義檔案在不在。
每份列出檔名、結果和依據。
沒查的請說明原因。別改檔。
```

兩份都應指出缺少 `handout.md`。自己比對檔案，再移除這次新增的兩份練習檔。若工作互相牽連，先交給同一個助手。可以分開做時，再看 [Stage 5.5 的分工例子](../../stages/05-claude-code-ecosystem.md#55--subagentsclaude-code-原生-multi-agent-機制-2025-新功能)。
</details>

<a id="cli-8"></a>
### 動手練習 CLI-8：做一張 portable prompt 對照卡

**換助手，怎麼少重寫一次？** 可以帶到別的工具用的提示詞，叫 **可攜式提示詞（portable prompt）**。檢查目標可以沿用，檔名和權限要重新確認。

<details markdown="1">
<summary>比較兩個工具怎麼查同一個連結</summary>

重做 CLI-6 的第 ③ 步。每次只開一個助手，先確認唯讀權限，再貼同一段話。

```text
任務：檢查講義連結。
範圍：README.md 和它連到的
專案內檔案。
限制：不改檔、不連網。
完成：列出缺少的檔案，
說明你怎麼確認的。
```

記下工具版本、模型、規則檔名、操作卡位置、權限和費用。先核對檔案有沒有被改過，再換下一個助手。兩邊都應找到 `handout.md` 缺檔。完成後照第 ⑤ 步復原。
</details>

## 🎯 精選 Projects

先找自己用的工具。星星是教材推薦度，跟 GitHub 的星數無關。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具與學習資源">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">來源</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">官方專案規則</th><td><div data-field="entry"><strong>Codex <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 哪份規則先讀</div><div data-field="when"><strong>適用：</strong> 幫 Codex 寫專案規則</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://learn.chatgpt.com/docs/agent-configuration/agents-md">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code <code>CLAUDE.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 什麼該留給 Skill</div><div data-field="when"><strong>適用：</strong> 設定 Claude Code 的固定規則</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://code.claude.com/docs/en/memory">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Gemini CLI <code>GEMINI.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 哪些資料夾會套用規則</div><div data-field="when"><strong>適用：</strong> 替 Gemini CLI 補上專案說明</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://geminicli.com/docs/cli/gemini-md/">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>OpenCode <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 找不到規則時讀哪個檔案</div><div data-field="when"><strong>適用：</strong> 設定 OpenCode 的規則</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://opencode.ai/docs/instructions/">官方文件</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">官方 Skill 文件</th><td><div data-field="entry"><strong>Codex／ChatGPT Build skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> SKILL.md 放哪裡、怎麼寫</div><div data-field="when"><strong>適用：</strong> 第一次用 Codex 做操作卡</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://learn.chatgpt.com/docs/build-skills">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎麼啟用和限制權限</div><div data-field="when"><strong>適用：</strong> 建立 Claude Code 操作卡</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://code.claude.com/docs/en/skills">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Gemini CLI Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 安裝和啟用時要同意什麼</div><div data-field="when"><strong>適用：</strong> 管理 Gemini CLI 操作卡</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://geminicli.com/docs/cli/using-agent-skills/">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>OpenCode Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 卡片位置、欄位和權限</div><div data-field="when"><strong>適用：</strong> 建立 OpenCode 操作卡</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://opencode.ai/docs/skills/">官方文件</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">標準與可讀範例</th><td><div data-field="entry"><strong>Agent Skills specification</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 一張卡要有哪些欄位</div><div data-field="when"><strong>適用：</strong> 想在別的工具沿用步驟</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://agentskills.io/specification">標準</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 官方外掛怎麼收錄操作卡</div><div data-field="when"><strong>適用：</strong> 想分享自己的操作卡</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>skills</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 開發者怎麼寫短步驟</div><div data-field="when"><strong>適用：</strong> 比較不同寫法</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/mattpocock/skills">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎麼把工作拆成幾張卡</div><div data-field="when"><strong>適用：</strong> 已經做過第一張卡</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">索引與提示詞練習</th><td><div data-field="entry"><strong><code>awesome-claude-code</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 依用途找 Claude Code 資源</div><div data-field="when"><strong>適用：</strong> 想多看幾個例子</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/hesreallyhim/awesome-claude-code">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>prompt-eng-interactive-tutorial</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 比較不同提示詞的結果</div><div data-field="when"><strong>適用：</strong> 練習 CLI-8</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/anthropics/prompt-eng-interactive-tutorial">官方 GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">專案整理工具</th><td><div data-field="entry"><strong><code>repomix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 把專案整理成一份檔案</div><div data-field="when"><strong>適用：</strong> 想讓助手一次讀幾份文件</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/yamadashy/repomix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>openwiki</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 替專案建立可更新的說明頁</div><div data-field="when"><strong>適用：</strong> 要在大專案裡找資料</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/langchain-ai/openwiki">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>

選讀 · [Elephant–Goldfish](https://github.com/google/elephant-goldfish-model) ⭐⭐⭐⭐（Apache-2.0）。一個助手寫草稿，另一個只看草稿和引用資料，挑出沒講清楚的地方。你再決定怎麼改。

<small>工具文件、專案與授權查核 · 2026-12-18 UTC</small>

<a id="-進-a3-前的自我檢查"></a>
<a id="a2-check"></a>

## ✅ 進 Stage 5 前的自我檢查

- [ ] 我能說出什麼要每次提醒，什麼只說一次，什麼適合寫成操作卡。
- [ ] 我試了兩則通知。只有第二則有交件時間，兩次都沒把發表會時間當成交件時間。
- [ ] 我看到助手用了操作卡，找出缺少的講義，檔案也沒被改過。
- [ ] 我知道換助手時要重查檔名、權限和啟用方式。

前兩項做到了，就能把規則用在下一則通知。做完四項，到 [Stage 5](../../stages/05-claude-code-ecosystem.md#-進入條件與閱讀路線) 讀 5.1–5.4，看看助手怎麼找到規則，再去 A3。想再試一次？回到 [CLI-5](#cli-5) 或 [CLI-6](#cli-6)。

<details markdown="1">
<summary>助手沒照做，先查哪裡？</summary>

- **沒讀到規則**　檢查檔名和開啟的資料夾，重開對話。規則太多時，把偶爾才用的步驟移到操作卡。
- **找不到操作卡**　先核對資料夾和 `SKILL.md` 的大小寫。再看檔案開頭的 `name`（卡片名稱）和 `description`（什麼時候用）。照工具的官方說明啟用。Claude Code 的舊專案可能還有 `.claude/commands/`，這裡用 Skill。
- **換助手就失效**　查新工具支援的欄位和權限。若不能唯讀，改成自己逐項核對。
</details>

> **安全提醒**　文字規則擋不住誤操作。先用工具限制權限。別放入密碼、金鑰或個資。用別人的 Skill 前，先看過它的內容和附帶的程式。修改、提交、推送、部署或傳送資料前，都要先取得同意。
