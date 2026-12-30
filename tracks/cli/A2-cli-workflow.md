# B2 — 改一次記帳本，就要重新交代一次嗎？

> **繁體中文** | [简体中文](./A2-cli-workflow.zh-Hans.md) | [English](./A2-cli-workflow.en.md)

<a id="b3--每次都要重講一次嗎"></a>
<a id="a2--換一則通知還要重講一次嗎"></a><a id="a2--讓-cli-agent-每次都照同一套方法做事"></a>

> [← B1 改記帳本](A1-cli-intro.md) · **路線 B · 用 Coding Agent** · [下一站：B3 匯入帳單](../../stages/05-claude-code-ecosystem.md)

<!-- freshness: canonical=tracks/cli/A2-cli-workflow.md; verified_on=2026-12-18; scope=cli-tools,skills,permissions,maintenance; max_age_days=90 -->

上一站，你已經能勾選要報帳的費用了。現在買了一本 300 元的書，書店又退了 100 元。要怎麼讓網頁算出你只花了 200 元？下次改版時，還要再跟助手解釋一次嗎？

## 📌 學習目標

- 分清楚這次要改的功能和每次都適用的規則。
- 加入分類和退款，核對淨支出。
- 把檢查步驟存成 **Skill**，開新對話試用。
- 看懂別人的 Skill 會讀什麼、執行什麼。

## 🚪 進入條件

沿用 [B1](A1-cli-intro.md) 的記帳本。中途加入的話，把 `B1/index.html` 複製到空資料夾，以下用 `work` 稱呼你的副本。開始前，可以先勾回早餐和午餐，確認能報 210 元。

[下載記帳練習包](../../examples/ledger/ledger.zip) · [從哪一版開始？](../../examples/ledger/README.md)

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

約 45 分鐘。存檔案不花錢。請助手做事的部分，照你的方案計算額度，用完就停。

</details>

## 🧩 先認識三個核心詞

<p align="center"><img src="../../resources/ui/course/prompt.webp" width="26" height="26" align="absmiddle" alt=""> 今晚的事 &nbsp; → &nbsp; <img src="../../resources/ui/course/reading.webp" width="26" height="26" align="absmiddle" alt=""> 專案規則 &nbsp; → &nbsp; <img src="../../resources/ui/course/tools.webp" width="26" height="26" align="absmiddle" alt=""> 買菜步驟</p>

- **單次提示（One-off Prompt）** 只說這次想改什麼。例如「幫我加上分類」。
- **專案規則（Project Instructions）** 記下每次修改都適用的約定。像是「退款用負數，範例都用新台幣」。
- **技能（Skill）** 像一份食譜，把步驟留到需要時再用。這次讓助手照著核對金額。

## 📚 必修閱讀

**想先看別人怎麼寫？** 可以打開 [Anthropic 的範例](https://github.com/anthropics/skills)，在 `skills` 裡選一個資料夾，讀 `SKILL.md`。先看 `description` 說什麼時候用，再看步驟會讀哪些檔案、執行哪些程式。遇到要上傳資料或取得額外權限的步驟，建議先弄清楚用途。

可以比較 [Superpowers](https://github.com/obra/superpowers) 怎麼拆解工作，再看 [Matt Pocock 的 Skills](https://github.com/mattpocock/skills) 怎麼引導助手提問。這次只借用「少了資料先問」的做法，自己寫進練習 2 就好。想跟著做，Hugging Face 有免費的 [Skills 入門](https://huggingface.co/learn/context-course/en/unit1/introduction) 和[第一個 Skill](https://huggingface.co/learn/context-course/en/unit1/building-skills)。

選你用的助手就好。先找出規則檔的名字，再看它會去哪個資料夾找 Skill。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude Code**　[規則](https://code.claude.com/docs/en/memory)、[Skill](https://code.claude.com/docs/en/skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> **Codex**　[規則](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[Skill](https://learn.chatgpt.com/docs/build-skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> **Grok Build（原 Cursor）**　[規則](https://docs.grok.com/build/agents-window/rules)、[Skill](https://docs.grok.com/build/agents-window/skills)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> **GitHub Copilot**　[VS Code 的規則](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)、[Copilot CLI 的規則](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> **OpenCode**　[規則](https://opencode.ai/docs/instructions/)、[Skill](https://opencode.ai/docs/skills/)
- **Google**　<img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> [Antigravity](https://antigravity.google/docs/customization-discovery/)、<img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/)

[Agent Skills 官方入門](https://agentskills.io/home)有一個 Skill 資料夾的範例。

<a id="ledger-b2"></a>

## 🛠 動手練習

<a id="cli-5"></a>
<a id="動手練習-cli-5做一張最小專案規則卡"></a>
<a id="cli-5整理兩則通知"></a><a id="cli-5用同一條規則整理兩則通知"></a>
### 練習 1：存一份規則，開新對話試試

**① 在下表找出你的助手。** 例如用 Codex，可以把規則放在 `work/AGENTS.md`。用 Claude Code 則是 `work/CLAUDE.md`。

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

**② 把這兩行存進規則檔。** 可以自己加，或[讓助手幫忙改檔](A1-cli-intro.md#switch-mode)。如果裡面已經有規則，加在最後就好。

```markdown
一律使用新台幣。
退款以負數記錄，
不要改動原始帳單。
```

**③ 開新對話，加上退款與分類。**

```text
只改 index.html。
我想把消費分成餐飲、
書籍、交通和待分類。
請讓我能輸入退款。
一月買書花了 300，
後來退了 100，
兩筆都不用報帳。
打開就能看到這五筆，
預設只勾早餐和午餐。
```

試著把買書和退款都歸在書籍。書只花了 200 元，加上餐費，**淨支出 560 元，可報帳 210 元**。如果變成 760 元，看看退款那筆是不是少了一個負號。

![三餐加上買書和退款，明細中的 −100 元抵掉部分書款](../../examples/ledger/screens/B2.png)

<details markdown="1">
<summary>開新對話後沒照做，怎麼查？</summary>

可以先確認開的是 `work`，再對照上表檢查檔名和位置。有些助手需要重新開啟專案才會讀取規則。

</details>

<details markdown="1">
<summary>規則要寫多長？</summary>

建議先寫五條以內。每次開對話都會讀一遍，寫太長，重要的反而容易被忽略。

助手又犯同樣的錯，再補一條。那條規則很久沒用到，就刪掉。換了新模型，也可以[把規則變短](../../stages/review-and-trim.md#trim)。

**規則只是提醒，不是門鎖。** 一定要擋住的事，要靠權限設定。這部分在 [B、C 共用](../../stages/harness-and-loop.md#boundaries)會練到。

</details>

<a id="shopping-skill"></a><a id="練習-2把分享前檢查做成-skill"></a><a id="練習-2把列買菜清單的步驟做成-skill"></a>
### 練習 2：把記帳本的檢查步驟做成 Skill

只給助手網頁和模擬帳單，私人帳單留在別處。挑出這次真正用得到的資料，就是**上下文工程（Context Engineering）** 的一種做法。

可以先讀練習包裡的 `check-ledger/SKILL.md`，再把整個 `check-ledger` 資料夾複製到上表的位置。找不到以點開頭的資料夾？可以請助手在 `work` 裡建立。以 Codex 為例，最後會有 `work/.agents/skills/check-ledger/SKILL.md`。

可以加上自己的檢查，例如「取消午餐報帳後，總額不變」。開新對話試試。

```text
我剛改了記帳本。
可以用模擬資料，
核對退款和報帳金額嗎？
請列出檢查過的項目，
也告訴我哪些得自己試。
```

在操作紀錄找 `check-ledger`。只看到正確的數字，還不能確定它用了 Skill。助手不能載入 Skill 時，可以直接貼上檢查步驟。**網頁自己算總額，Skill 則教助手怎麼檢查。**

下面兩個選做練習沿用 B1 的買菜清單副本，練習用程式檢查修改。只想做記帳本，可以直接到練習 3。

<a id="test-rules"></a>
<details markdown="1">
<summary>選做｜改程式時，要怎麼請助手自己跑測試？</summary>

做完 B4 的 Git 練習、修好到期日判斷後，可以把下面五條加到規則檔。這幾條只在請助手改程式時用。

```markdown
# 專案規則

1. 只改我說到的地方。
2. 沒說要加考題，
   就不要動測試檔。
3. 改完執行
   python -m unittest
4. 沒有全部通過就停，
   告訴我哪一題沒過。
5. 不要自己提交，
   留給我看。
```

可以在練習副本中請它把原食譜改成 4 顆番茄、5 顆蛋。結果應該要買 2 顆番茄、5 顆蛋。看紀錄裡有沒有跑測試，試完把原食譜改回來。

</details>

<a id="cli-6"></a>
<a id="動手練習-cli-6用-skill-檢查講義連結"></a><a id="動手練習-cli-6把重複-review-做成-skill"></a>

<details markdown="1">
<summary>選做｜用 Git 存好版本後，也可以做一個分享前檢查的 Skill</summary>

做完 [B4 的 Git 練習](shopping-list-lab.md#save-point)，確認沒有其他改動，再試 `share-check`。

**① 建立技能檔。** 先照表中的 Skill 路徑建好缺少的資料夾。再建 `share-check`，打開後把下文存成 `SKILL.md`。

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

`name` 要和資料夾同名。`description` 說明**什麼時候要用**。

**② 只提交這份 Skill。** 範例用 `.agents/skills/`，請依表格換成你的路徑。

```bash
git add .agents/skills/share-check/SKILL.md
git commit -m "Add share-check skill"
```

接著試試助手能不能找出漏掉的檔案。在 `README.txt` 最後加這一行，存檔就好，先別提交。

```text
換菜單請看 menu.txt。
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

</details>

<a id="動手練習-cli-8做一張-portable-prompt-對照卡"></a><a id="cli-8"></a>
### 練習 3：換一個助手，做法帶著走

同一句話能換個助手再用，就叫**可攜式提示詞（Portable Prompt）**。

換個助手問問看，買書花 300 元，退了 100 元，書籍支出是多少？它有沒有算成 400 元？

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
<a id="-進-b4-前的自我檢查"></a>
## ✅ 進 B3 前的自我檢查

- [ ] 我知道退款為什麼要填 −100，也能核對 560 和 210。
- [ ] 我能說明規則和 Skill 的差別，知道去哪裡找執行紀錄。

如果一個月有上百筆，還要自己一筆一筆輸入嗎？到 [B3](../../stages/05-claude-code-ecosystem.md) 試試看匯入帳單。
