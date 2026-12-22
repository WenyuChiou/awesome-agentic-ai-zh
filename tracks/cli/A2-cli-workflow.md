# B3 — 換一則通知，還要重講一次嗎？

<a id="a2--讓-cli-agent-每次都照同一套方法做事"></a>

> **繁體中文** | [简体中文](./A2-cli-workflow.zh-Hans.md) | [English](./A2-cli-workflow.en.md)

> [← B1 改一行，再還原](A1-cli-intro.md) · **路線 B · 用 Coding agent 開發** · [下一站：B4 的 Track B 核心](../../stages/05-claude-code-ecosystem.md#-進入條件與閱讀路線)

<!-- freshness: canonical=tracks/cli/A2-cli-workflow.md; verified_on=2026-12-18; scope=cli-tools,skills,permissions,maintenance; max_age_days=90 -->

上次，小安只說星期五前交海報草稿。這次通知裡還寫了「星期六下午兩點發表」。如果助手把兩點也填進交件那一行，該怎麼辦？

把「交件和活動分開寫」存下來，換一則通知試試。只用手機也能[直接試兩則通知](#cli-5)。已經會存規則，想請助手查檔案？[從講義連結開始](#cli-6)。

## 📌 學習目標

- 分清楚哪些要求只說一次，哪些值得留下來。
- 指出通知裡沒寫的時間，確認助手沒有猜。
- 用同一條規則整理兩則通知，核對哪個時間變了。
- 如果用終端機，再試著讓助手找出講義連結打不開的原因。

<details markdown="1">
<summary>時間、準備和費用</summary>

先整理通知，有空再查講義。存文字檔不用付模型費。每次請助手做事都可能扣額度，一次對話也可能用到模型好幾次。先查你的方案，替整章訂個上限，用完就停。

第一次用 Git？請看[講義練習](#cli-6)的第一步。
</details>

## 🧩 先認識三個核心詞

- **One-off prompt（單次提示）** 只用在眼前這件事，例如「這次只整理海報通知」。
- **Project instructions（專案規則）** 把每次都要遵守的要求存在專案裡，例如「交件和活動各寫一行」。
- **Skill（操作卡）** 像食譜，需要時才拿出來用。找連結、查檔案、列出問題，這一連串步驟叫**工作流程（Workflow）**。

## 📚 必修閱讀

只用聊天 App，回看 [Stage 2 怎麼寫清楚要求](../../stages/02-prompt-engineering.md)。想把規則或操作卡存成檔案，再看你用的工具。這裡的 **命令列介面（Command-Line Interface，CLI）** 就是在終端機打指令的操作方式。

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

`<name>` 換成操作卡的名字。已經能用 Gemini CLI 的人可以沿用，個人帳號的使用條件請先看 [B1](A1-cli-intro.md)。
</details>

## 🛠 動手練習

<a id="cli-5"></a>
<a id="動手練習-cli-5做一張最小專案規則卡"></a>
<a id="cli-5用同一條規則整理兩則通知"></a>
### CLI-5：整理兩則通知

**① 存下這段話。** 用聊天 App 就存在筆記裡。每次開新對話，把它和一則通知一起貼上。不用連信箱。

```text
用途：把通知寫成草稿。
第一行寫交件。
第二行寫活動。
保留日期和時間。
沒寫幾點就標
「時間待確認」。
核對：逐項比對原文的
日期和時間。
只回覆，不要寄出。
```

<details markdown="1">
<summary>用終端機的話，怎麼讓助手自己讀規則？</summary>

在 [B1 的練習資料夾](A1-cli-intro.md#practice-copy)只存一份規則。Codex 或 OpenCode 用 `AGENTS.md`，Claude Code 用 `CLAUDE.md`，Gemini CLI 用 `GEMINI.md`。如果已有同名檔，先看是不是上次存的規則。內容相同就沿用，否則另開空資料夾，保留原檔。

從練習資料夾開新對話，[設成唯讀](A1-cli-intro.md#permission-modes)，只貼通知。再查工具紀錄，看它讀了哪份規則。如果沒辦法限制權限，就用上面的聊天方式。

</details>

**② 試第一則。** 小安沒說幾點交海報。

```text
請幫我整理這則通知。
海報草稿
星期五前交。
發表會在星期六 14:00。
```

交件那行應該寫「星期五前，時間待確認」。星期六 `14:00` 只出現在發表會那行。

**③ 開新對話。** 規則照舊，這次只改交件時間。

```text
請幫我整理這則通知。
海報草稿
星期五 10:00 交。
發表會在星期六 14:00。
```

現在交件是星期五 `10:00`。發表會還是星期六 `14:00`。如果兩行都變了，回頭看看助手把哪個時間放錯了。

**只用聊天 App，做到這裡就可以了。** 你可以[檢查成果](#a2-check)，或[試著讓提醒更像自己寫的](#style-practice)。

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

<a id="動手練習-cli-6把重複-review-做成-skill"></a>
<a id="cli-6"></a>
### 動手練習 CLI-6：用 Skill 檢查講義連結

海報交了，小安想把講義分享給同學。萬一連結指向的檔案根本沒放進去呢？這次把檢查步驟存成操作卡，請助手找出缺檔，留給你處理。

**① 準備一個可以放心練習的資料夾**

另開一個練習專案，用 **Git** 記下檔案版本。最上層要有已提交的說明檔 `README.md`，先別放講義 `handout.md`。輸入 `git status --short`，應該沒有輸出。

<details markdown="1">
<summary>只有 B1 的文字副本？先建立 Git 練習專案</summary>

先在終端機輸入 `git --version`。沒看到版本號，就先[查看 Git 安裝說明](https://git-scm.com/downloads) 再試一次。

在其他專案外另開一個空資料夾。用文字編輯器把 `Demo` 存成 `README.md`。別讓檔名多了 `.txt`。在這個資料夾開終端機，逐行執行。Git 會先記下第一版，之後才能比對你改了哪裡。

```sh
git init
git add -- README.md
git commit -m "Add guide"
git status --short
```

提交成功、最後一行沒有輸出，就能往下做。Git 問你是誰？照 [姓名和信箱設定](../../resources/first-python.md#first-commit-author)處理，再重試最後兩行。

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

找到缺檔了嗎？[到 B4 看看同學能不能照著講義做](../../stages/05-claude-code-ecosystem.md#handout-check)。下面的練習選做。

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

兩份都應指出缺少 `handout.md`。自己比對檔案，再移除這次新增的兩份練習檔。若工作互相牽連，先交給同一個助手。可以分開做時，再看 [B4 5.5 的分工例子](../../stages/05-claude-code-ecosystem.md#55--subagentsclaude-code-原生-multi-agent-機制-2025-新功能)。
</details>

<a id="cli-8"></a>
### 動手練習 CLI-8：做一張 portable prompt 對照卡

**換助手，怎麼少重寫一次？** 可以帶到別的工具用的提示詞，叫 **可攜式提示詞（portable prompt）**。檢查目標可以沿用，檔名和權限要重新確認。

還沒做過講義練習？先到 [CLI-6](#cli-6) 建立獨立的練習專案。

<details markdown="1">
<summary>比較兩個工具怎麼查同一個連結</summary>

重做 CLI-6 的第 ③ 步。每次只開一個助手，先[確認唯讀權限](A1-cli-intro.md#permission-modes)，再貼同一段話。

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

<a id="style-practice"></a>
### 選做：讓提醒更像自己寫的

如果要把提醒寫給同學，可以學舊訊息裡的「請」和「謝謝」，但時間要看這次的通知。

```text
以前我這樣寫：
請在星期二 10:00
交講義，謝謝！

小安這次說：
星期五前交海報草稿。

用我的語氣寫一句提醒。
只用新消息，先別寄出。
```

「請在星期五前交海報草稿，謝謝！」就可以。星期二 `10:00` 是上次交講義的時間。

把「用『請』開頭，『謝謝』收尾」記成**寫作風格指南（Style Guide）**，下次就能再用。也可以看看 [ChatGPT 的寫作風格設定](https://learn.chatgpt.com/docs/personalize)。[回個人助手練習](../../branches/for-everyday-users.md#learn-from-source) · [回兩則通知](#cli-5)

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

<a id="-進-stage-5-前的自我檢查"></a>
## ✅ 進 B4 前的自我檢查

- [ ] 我能分清楚一次性的要求、每次用的規則和需要時才用的操作卡。
- [ ] 第一則交件時間待確認，第二則是星期五 `10:00`。兩次發表會都是星期六 `14:00`。

**如果也做了講義練習**

- [ ] 我確認助手用了操作卡，找出缺少的 `handout.md`，也沒改到檔案。
- [ ] 換助手時，我知道要重查檔名、權限和啟用方式。

整理通知可以停在前兩項。做完講義練習，再到 [B4](../../stages/05-claude-code-ecosystem.md#handout-check) 看小安補上講義後，同學還遇到了什麼問題。跟著路線 B 讀完 5.1–5.4，再到 B5。

<details markdown="1">
<summary>助手沒照做，先查哪裡？</summary>

- **沒讀到規則**　檢查檔名和開啟的資料夾，重開對話。規則太多時，把偶爾才用的步驟移到操作卡。
- **找不到操作卡**　先核對資料夾和 `SKILL.md` 的大小寫。再看檔案開頭的 `name`（卡片名稱）和 `description`（什麼時候用）。照工具的官方說明啟用。Claude Code 的舊專案可能還有 `.claude/commands/`，這裡用 Skill。
- **換助手就失效**　查新工具支援的欄位和權限。若不能唯讀，改成自己逐項核對。
</details>

> **安全提醒**　文字規則擋不住誤操作。先用工具限制權限。別放入密碼、金鑰或個資。用別人的 Skill 前，先看過它的內容和附帶的程式。修改、提交、推送、部署或傳送資料前，都要先取得同意。
