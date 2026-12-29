# B3 — 每次都要重講一次嗎？

> **繁體中文** | [简体中文](./A2-cli-workflow.zh-Hans.md) | [English](./A2-cli-workflow.en.md)

<a id="a2--換一則通知還要重講一次嗎"></a><a id="a2--讓-cli-agent-每次都照同一套方法做事"></a>

> [← B2 改程式，跑測試](code-and-test.md) · **路線 B · 用 Coding Agent** · [下一站：B4 接工具](../../stages/05-claude-code-ecosystem.md)

<!-- freshness: canonical=tracks/cli/A2-cli-workflow.md; verified_on=2026-12-18; scope=cli-tools,skills,permissions,maintenance; max_age_days=90 -->

你在 B2 交代過「不要改測試檔」「改完跑一次測試」。下次開新對話，還要再說一次嗎？

這一站會把這句話存到專案裡。

## 📌 學習目標

- 分清楚哪些話只講一次，哪些值得存下來。
- 存一份規則檔，確認開新對話後助手還記得。
- 把「分享前檢查」做成 **Skill**，需要時才拿出來用。
- 換另一家助手，也能沿用同一套做法。

## 🚪 進入條件

做完 [B2](code-and-test.md)，`shopping-list` 的四題考題都是綠燈，也用 Git 存過檔。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

約 45 分鐘。存檔案不花錢。請助手做事的部分，照你的方案計算額度，用完就停。

</details>

## 🧩 先認識三個核心詞

- **單次提示（One-off Prompt）** 只交代這次的事，例如「今晚改三人份」。
- **專案規則（Project Instructions）** 像寫給全家看的廚房守則。助手開始工作會讀這份檔案，例如「改完食譜就跑測試」。
- **技能（Skill）** 像食譜，需要時照著做。像是分享食譜前，先檢查份量和食材。

## 📚 必修閱讀

做練習 1 時，看你的助手會讀哪個規則檔、從哪個資料夾讀。練習 2 再看怎麼存 Skill。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude Code**　[規則](https://code.claude.com/docs/en/memory)、[Skill](https://code.claude.com/docs/en/skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> **Codex**　[規則](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[Skill](https://learn.chatgpt.com/docs/build-skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> **Grok Build（原 Cursor）**　[規則](https://docs.grok.com/build/agents-window/rules)、[Skill](https://docs.grok.com/build/agents-window/skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> **GitHub Copilot**　[VS Code 的規則](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)、[Copilot CLI 的規則](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> **OpenCode**　[規則](https://opencode.ai/docs/instructions/)、[Skill](https://opencode.ai/docs/skills/)
- **Google**　<img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> [Antigravity](https://antigravity.google/docs/customization-discovery/)、<img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/)

[Agent Skills 官方入門](https://agentskills.io/home)有一個 Skill 資料夾的範例。

## 🛠 動手練習

<a id="cli-5"></a>
<a id="動手練習-cli-5做一張最小專案規則卡"></a>
<a id="cli-5整理兩則通知"></a><a id="cli-5用同一條規則整理兩則通知"></a>
### 練習 1：存一份規則，開新對話試試

**① 看你的助手讀哪個檔名。**

<div class="reader-table-picker" align="center" markdown="1">

| 助手 | 規則檔 | Skill 資料夾（練習 2 用） |
|:---|:---|:---|
| <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | `CLAUDE.md` | `.claude/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build（原 Cursor） | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot（VS Code） | `AGENTS.md` | `.github/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity | `AGENTS.md` | `.agents/skills/` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | `GEMINI.md` | `.agents/skills/` |

</div>

<small>檔名和位置查核 · 2026-12-22 UTC · Grok Build 和 Antigravity 讀過官方文件，沒有實測</small>

**② 新增規則檔。** 在 `shopping-list` 裡新增那個檔案，貼上這段。

```markdown
# 專案規則

1. 只改我說到的地方。
2. 沒說要加考題，
   就不要動測試檔。
3. 改完執行
   `python -m unittest`
4. 沒有全部通過就停，
   告訴我哪一題沒過。
5. 不要自己提交，
   留給我看。
```

平常不是打 `python` 的人，第 3 條也換成你打的那個。規則檔和 Skill 會跟著專案一起分享，別把密碼或個人資料寫進去。

**③ 關掉對話，再開一個新的。** [切到可以改檔的模式](A1-cli-intro.md#switch-mode)，只說今天的事，不要重講規則。

```text
今晚改成三人份：
番茄要 4 顆，蛋要 5 顆。
```

**④ 對照結果。** 自己執行 `python shopping.py`。

```text
要買：番茄 2 顆
要買：蛋 5 顆
```

家裡的番茄夠兩顆，再買兩顆。蛋過期了，五顆都要買。

**⑤ 數字對，還不夠。** 先在對話裡找它跑過哪些指令，再執行 `git status --short`。

- [ ] 它自己跑過測試，你沒有提醒。
- [ ] 改到的只有 `shopping.py`。新的規則檔會顯示 `??`，那是你加的。
- [ ] 它沒有自己提交。

少了哪一項，問它「你讀到哪些專案規則？」。**它說沒讀到，多半是檔名或資料夾放錯了。**

<details markdown="1">
<summary>還是沒照做？</summary>

- **沒讀到規則**　檢查檔名，再看是不是從 `shopping-list` 這一層開啟助手。改完要重開對話。
- **讀到了卻沒照做**　規則是不是太多，或兩條互相打架？先刪到五條再試。

</details>

**⑥ 還原菜單，把規則存起來。** 把 `規則檔` 換成你的檔名。

```bash
git restore shopping.py
git add 規則檔
git commit -m "Add project rules"
```

<details markdown="1">
<summary>規則要寫多長？</summary>

建議先寫五條以內。每次開對話都會讀一遍，寫太長，重要的反而容易被忽略。

助手又犯同樣的錯，再補一條。那條規則很久沒用到，就刪掉。換了新模型，也可以[把規則變短](../../stages/review-and-trim.md#trim)。

**規則只是提醒，不是門鎖。** 一定要擋住的事，要靠權限設定。這部分在 [B、C 共用](../../stages/harness-and-loop.md#boundaries)會練到。

</details>

<a id="cli-6"></a>
<a id="動手練習-cli-6用-skill-檢查講義連結"></a><a id="動手練習-cli-6把重複-review-做成-skill"></a>
### 練習 2：把「分享前檢查」做成 Skill

分享 `shopping-list` 前，先看檔案齊不齊、有沒有私人資料、修改是否都已提交。

這些步驟偶爾才用，**可以做成 Skill**。

**① 新增 Skill 檔。** 在編輯器打開 `shopping-list`，照練習 1 的表找 Skill 資料夾。缺的資料夾可以先建立，再在裡面新增 `share-check` 和其中的 `SKILL.md`。

```markdown
---
name: share-check
description: >-
  要把專案分享給別人前，
  檢查檔案齊不齊、
  有沒有私人資料。
---

只讀，不改檔、不上傳。

1. 讀 README.txt。
   裡面提到的檔案，
   資料夾裡都有嗎？
2. 找找看有沒有密碼、
   電話或地址。
3. 執行
   git status --short
   還有哪些修改沒提交？

每一項都寫出結果，
附上檔名和行號。
有一項沒過或沒查到，
就不能說可以分享。
```

`name` 要和資料夾同名。`description` 告訴助手**什麼時候該用**。寫清楚，它才不會漏用或亂用。

**② 先提交 Skill，再在說明檔提到一個不存在的檔名。** 把 `你的Skill資料夾` 換成表上的位置。

```bash
git add 你的Skill資料夾
git commit -m "Add share-check skill"
```

打開 `README.txt`，在最後加一行，按儲存。資料夾裡並沒有這個檔案。

```text
想換菜單，看 menu.txt。
```

**③ 開新對話，問一句話。** 先不提 Skill 的名字，看它會不會自己用。

```text
這個資料夾
可以分享給家人了嗎？
```

它應該說**還不行**，而且指出兩件事。

- `README.txt` 第 5 行提到 `menu.txt`，但找不到這個檔案。
- `README.txt` 有還沒提交的修改。

**用到 Skill 了嗎？** 看紀錄裡有沒有載入 `share-check` 或讀取 `SKILL.md`。沒紀錄就還不能確定。可以核對路徑和兩行 `---`，再指定 Skill 試試。

**④ 再試一次。** 執行 `git restore README.txt` 後，開新對話重問，三項都該通過。

**⑤ 問「蛋為什麼要買三顆？」** 助手應該直接回答。這次沒有要分享檔案，用不到這個 Skill。

<a id="動手練習-cli-8做一張-portable-prompt-對照卡"></a><a id="cli-8"></a>
### 練習 3：換一個助手，做法帶著走

同一句話能換個助手再用，就叫**可攜式提示詞（Portable Prompt）**。

選做。路徑不同才複製規則和 Skill。確認新檔後再提交。`git status --short` 沒有列出檔案時，把 `menu.txt` 那行加回 `README.txt`，儲存後重做練習 2 的 ③、④。

- 兩邊都發現少了 `menu.txt` 嗎？
- 都沒有動到檔案嗎？
- 哪一個比較需要你提醒？

一次只開一個助手，才分得清是誰改的。

<details markdown="1">
<summary>兩個工具要讀不同的檔名，怎麼只維護一份？</summary>

把規則寫在 `AGENTS.md`，另一個檔案只放一行，指過去就好。以 Claude Code 為例，`CLAUDE.md` 裡寫這一行：

```text
@AGENTS.md
```

以後只改 `AGENTS.md`，兩邊都會更新。

</details>

<a id="動手練習-cli-7把大任務切成看得見的小步驟"></a><a id="選做讓提醒更像自己寫的"></a><a id="cli-7"></a>
## 🧭 還想學什麼？

- **想先看計畫**　[B5 的練習 3](A3-cli-production.md#plan-first) 會先列計畫，你同意了才動手。
- **想讓助手用我的語氣寫訊息**　看[路線 A 的選做題](../../branches/for-everyday-users.md#learn-from-source)，用聊天 App 就能做。<a id="style-practice"></a>
- **規則寫了，它還是不聽**　到 [B、C 共用](../../stages/harness-and-loop.md#harness)，加一道跑不掉的檢查。

## 🎯 精選 Projects

先找自己用的工具。星星是教材推薦度，不是 GitHub 星數。

> **安全提醒**　用別人的 Skill 前，先看過 `SKILL.md` 和附帶的程式。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具與學習資源">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">來源</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">官方專案規則</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 哪份規則先讀</div><div data-field="when"><strong>適用：</strong> 幫 Codex 寫專案規則</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://learn.chatgpt.com/docs/agent-configuration/agents-md">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code <code>CLAUDE.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 什麼該留給 Skill</div><div data-field="when"><strong>適用：</strong> 設定 Claude Code 的固定規則</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://code.claude.com/docs/en/memory">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI <code>GEMINI.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 哪些資料夾會套用規則</div><div data-field="when"><strong>適用：</strong> 替 Gemini CLI 補上專案說明</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://geminicli.com/docs/cli/gemini-md/">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode <code>AGENTS.md</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 找不到規則時讀哪個檔案</div><div data-field="when"><strong>適用：</strong> 設定 OpenCode 的規則</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://opencode.ai/docs/instructions/">官方文件</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">官方 Skill 文件</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex／ChatGPT Build skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> SKILL.md 放哪裡、怎麼寫</div><div data-field="when"><strong>適用：</strong> 第一次幫 Codex 寫 Skill</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://learn.chatgpt.com/docs/build-skills">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎麼啟用和限制權限</div><div data-field="when"><strong>適用：</strong> 建立 Claude Code 的 Skill</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://code.claude.com/docs/en/skills">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 安裝和啟用時要同意什麼</div><div data-field="when"><strong>適用：</strong> 管理 Gemini CLI 的 Skill</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://geminicli.com/docs/cli/using-agent-skills/">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode Agent Skills</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 檔案位置、欄位和權限</div><div data-field="when"><strong>適用：</strong> 建立 OpenCode 的 Skill</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://opencode.ai/docs/skills/">官方文件</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">標準與可讀範例</th><td><div data-field="entry"><strong>Agent Skills specification</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 一個 Skill 要有哪些欄位</div><div data-field="when"><strong>適用：</strong> 想在別的工具沿用步驟</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://agentskills.io/specification">標準</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 官方外掛怎麼收錄 Skill</div><div data-field="when"><strong>適用：</strong> 想分享自己的 Skill</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>skills</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 開發者怎麼寫短步驟</div><div data-field="when"><strong>適用：</strong> 比較不同寫法</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/mattpocock/skills">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎麼把工作拆成幾個 Skill</div><div data-field="when"><strong>適用：</strong> 已經做過第一個 Skill</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">索引與提示詞練習</th><td><div data-field="entry"><strong><code>awesome-claude-code</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 依用途找 Claude Code 資源</div><div data-field="when"><strong>適用：</strong> 想多看幾個例子</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/hesreallyhim/awesome-claude-code">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>prompt-eng-interactive-tutorial</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 比較不同提示詞的結果</div><div data-field="when"><strong>適用：</strong> 練習 3</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/anthropics/prompt-eng-interactive-tutorial">官方 GitHub repo</a></div></td></tr>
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

- [ ] 我分得清只講一次的話、每次要守的規則、需要時才用的 Skill。
- [ ] 開新對話後，我沒重講規則，助手還是自己跑了測試。
- [ ] `share-check` 找出了不存在的 `menu.txt`，也沒有改到檔案。
- [ ] 規則檔和 Skill 都用 Git 存好了。

食譜檔放在別的資料夾，助手讀得到嗎？能不能只讓它讀那一個？到 [B4](../../stages/05-claude-code-ecosystem.md) 接上去。
