# B2 — 開新對話，助手怎麼又忘了？

> **繁體中文** | [简体中文](./A2-cli-workflow.zh-Hans.md) | [English](./A2-cli-workflow.en.md)

<a id="b3--每次都要重講一次嗎"></a>
<a id="a2--換一則通知還要重講一次嗎"></a><a id="a2--讓-cli-agent-每次都照同一套方法做事"></a>
<a id="b2--改一次記帳本就要重新交代一次嗎"></a>

> [← B1 想清楚](A1-cli-intro.md) · **路線 B · 用 Coding Agent** · [下一站：B3 接工具](../../stages/05-claude-code-ecosystem.md)

<!-- freshness: canonical=tracks/cli/A2-cli-workflow.md; verified_on=2026-12-18; scope=cli-tools,skills,permissions,maintenance; max_age_days=90 -->

草稿還缺三樣東西。隔天你開一個新對話，請助手補上，它卻把還沒回覆的大勇也算成有空。昨天明明說過了。

助手看得到的，主要是這次說的話、它打開的檔案，還有它會自動讀的規則。Claude Code 會自己記一些事，但記什麼由它決定。這一站，你會把該記住的事存成檔案，再把草稿補好。

## 📌 學習目標

- 知道助手這次看得到什麼，還要補什麼給它。
- 把每次都適用的約定，存成一份規則。
- 一次只改一件事，改壞了能回到上一版。
- 把核對的步驟存成 **Skill**，下次一句話就能用。

## 🚪 進入條件

接著用 [B1](A1-cli-intro.md) 的 `dinner` 資料夾，裡面要有 `plan.txt` 和 `index.html`。中途加入的話，可以[下載約飯練習包](../../examples/dinner/dinner.zip)，解壓縮後把裡面的 `B1` 複製到桌面，改名成 `dinner`。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

約一小時。請助手做事的部分，照你的方案計算額度。

</details>

<a id="-先認識三個核心詞"></a>
## 🧩 先認識四個核心詞

<p align="center"><img src="../../resources/ui/course/prompt.webp" width="26" height="26" align="absmiddle" alt=""> 這次說的話 &nbsp; ＋ &nbsp; <img src="../../resources/ui/course/reading.webp" width="26" height="26" align="absmiddle" alt=""> 規則 &nbsp; ＋ &nbsp; <img src="../../resources/ui/course/tools.webp" width="26" height="26" align="absmiddle" alt=""> 核對步驟</p>

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什麼時候用</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" nowrap>交代時</th><td><strong>上下文（Context）</strong></td><td>助手這次看得到的所有東西。</td><td>挑出它真正需要的，就是<strong>上下文工程（Context Engineering）</strong>。</td></tr>
<tr><td><strong>專案規則（Project Instructions）</strong></td><td>每次都適用的約定，開新對話時會自動讀。</td><td>像是「沒回覆的人不算有空」。</td></tr>
<tr><td><strong>技能（Skill）</strong></td><td>像一份食譜，把步驟留到需要時再用。</td><td>這次用來核對日期和人數。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>改壞時</th><td><strong>還原（Restore）</strong></td><td>改得不滿意，就換回之前的版本。</td><td>先用複製檔案來練習。</td></tr>
</tbody>
</table>
</div>

**該寫在哪裡？** 想想你下次還要不要再說一遍。

<table align="center">
<thead><tr><th scope="col">你想說的事</th><th scope="col">放在哪裡</th></tr></thead>
<tbody>
<tr><td>這次加上「清空」按鈕</td><td>直接說，用一次就好</td></tr>
<tr><td>沒回覆的人不算有空</td><td>規則，每次都要記得</td></tr>
<tr><td>改完要核對哪四件事</td><td>Skill，需要時再拿出來</td></tr>
</tbody>
</table>

## 📚 必修閱讀

選你用的助手就好。先找出規則檔的名字，再看它會去哪個資料夾找 Skill。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude Code**　<a href="https://code.claude.com/docs/en/memory">規則</a>、<a href="https://code.claude.com/docs/en/skills">Skill</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> **Codex**　<a href="https://learn.chatgpt.com/docs/agent-configuration/agents-md">規則</a>、<a href="https://learn.chatgpt.com/docs/build-skills">Skill</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> **Grok Build（原 Cursor）**　<a href="https://docs.grok.com/build/agents-window/rules">規則</a>、<a href="https://docs.grok.com/build/agents-window/skills">Skill</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> **GitHub Copilot**　<a href="https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference">VS Code 的規則</a>、<a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions">Copilot CLI 的規則</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> **OpenCode**　<a href="https://opencode.ai/docs/instructions/">規則</a>、<a href="https://opencode.ai/docs/skills/">Skill</a>
- **Google**　<img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <a href="https://antigravity.google/docs/customization-discovery/">Antigravity</a>、<img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> <a href="https://geminicli.com/docs/cli/gemini-md/">Gemini CLI</a>

Hugging Face 也有免費的 <a href="https://huggingface.co/learn/context-course/en/unit1/introduction">Skills 入門</a>和<a href="https://huggingface.co/learn/context-course/en/unit1/building-skills">第一個 Skill</a>，英文，會用到 Python。

<a id="ledger-b2"></a>

## 🛠 動手練習

<a id="cli-5"></a>
<a id="動手練習-cli-5做一張最小專案規則卡"></a>
<a id="cli-5整理兩則通知"></a><a id="cli-5用同一條規則整理兩則通知"></a>
### 練習 1：存一份規則，開新對話試試

**① 找出你的助手要讀哪個檔名。** 用 Codex 是 `dinner/AGENTS.md`，用 Claude Code 是 `dinner/CLAUDE.md`。

<div class="reader-table-picker" align="center" markdown="1">

| 助手 | 規則檔 | Skill 資料夾（練習 3 用） |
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

**② 把這幾行存進規則檔。** 建議[請助手存](A1-cli-intro.md#switch-mode)。用記事本存，檔名常會多出 `.txt`，助手讀不到。

```markdown
沒回覆的人不算有空，
另外列出名字。
兩天一樣多就都列出，
由我決定。
一次只改我說的那件事。
```

**③ 開一個新對話，先考考它。**

```text
先不要改檔。
1. 兩天一樣多人時，
   誰來決定？
2. 沒回覆的人怎麼算？
3. 你從哪個檔案
   知道的？
```

你沒有再提醒，它也該回答「由你決定」，還說得出是規則檔寫的。

<details markdown="1">
<summary>開新對話後沒照做，怎麼查？</summary>

先確認開的是 `dinner`，再對照上表檢查檔名和位置。有些助手要重新開啟資料夾才會讀規則。也可以直接問它「這次讀到了哪些規則檔？」用 Claude Code 的話，輸入 `/memory` 就能看規則檔，也能看它自己記了什麼。

<small><a href="https://code.claude.com/docs/en/memory">Claude Code 官方說明</a>查核 · 2026-12-31 UTC · 沒有實測</small>

</details>

<details markdown="1">
<summary>規則要寫多長？</summary>

建議先寫五條以內。每次開對話都會讀一遍，寫太長，重要的反而容易被忽略。

助手又犯同樣的錯，再補一條。那條規則很久沒用到，就刪掉。換了新模型，也可以[把規則變短](../../stages/review-and-trim.md#trim)。

**規則只是提醒，不是門鎖。** 一定要擋住的事，要靠權限設定。這部分在 [B、C 共用](../../stages/harness-and-loop.md#boundaries)會練到。

</details>

<a id="one-change"></a>
### 練習 2：把草稿補好，一次改一件

**① 先留一份舊的。** 複製 `index.html`，把副本改名成 `index-1.html`。接下來每補好一樣，就再留一份，數字往上加。

**② 先補存檔。**

```text
請只改 index.html，
這次只做一件事：
重新整理後，
填好的回覆還要在。
也請加一個
「清空」按鈕。
```

表格空了，先照 [B1 的表](A1-cli-intro.md#dinner-first)填好。改一格再重新整理。還在就改回來，換下一件。

**③ 再補同票。** 把大勇改成只有週日有空，週六和週日就都是 **3 人**。

```text
請只改 index.html，
這次只做一件事：
兩天一樣多人時，
兩天都要標出來。
```

**④ 最後補壽星。**

```text
請只改 index.html，
這次只做一件事：
讓我選一位
「一定要到」的朋友。
他沒空的日子
就不要推薦。
```

選小安，應該只剩**週六**，因為他週日沒空。取消選擇，兩天又都會標出來。

<a class="aaz-live-demo" href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/examples/dinner/B2/index.html"><img src="../../examples/dinner/screens/B2.png" alt="週六和週日都是 3 人，兩天都標成推薦，由你決定。下面可以選一位一定要到的朋友。" width="560" /></a>

可以跟<a href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/examples/dinner/B2/index.html">補好的網頁</a>對照，畫面不同沒關係。

**改壞了呢？** 把現在的 `index.html` 刪掉，複製前一份，改名回 `index.html`，再重新整理。建議現在就試一次，之後就不會慌。

<details markdown="1">
<summary>回覆存在哪裡？</summary>

存在這台電腦的瀏覽器裡。換一台電腦、換一個瀏覽器，或清除瀏覽紀錄，就看不到了。要把回覆給別人，會用到 B3 的檔案。

</details>

<a id="shopping-skill"></a><a id="練習-2把分享前檢查做成-skill"></a><a id="練習-2把列買菜清單的步驟做成-skill"></a>
<a id="練習-2把記帳本的檢查步驟做成-skill"></a>
### 練習 3：把核對步驟做成 Skill

剛才改了三次，每次都要自己數、自己比。寫下步驟，下次請助手照著做。

**① 建立資料夾。** 照練習 1 的表，在 Skill 資料夾裡新增 `check-dinner`。以 Codex 為例，檔案會放在 `dinner/.agents/skills/check-dinner/SKILL.md`。找不到用點開頭的資料夾？請助手建立。

**② 把這段存成 `SKILL.md`。**

```markdown
---
name: check-dinner
description: >-
  改完約飯網頁，
  或換了一批回覆後，
  核對日期和人數。
---

只核對，不改檔。

1. 從原始回覆自己數，
   每天幾個人有空？
2. 哪幾天可以推薦？
   一樣多就都列出來。
3. 誰還沒回覆？
4. 跟網頁上的比，
   哪裡不一樣？

用表格列出
「我數的」和「網頁」。
看不到網頁的話，
請我把數字貼給你。
```

`description` 要說明**什麼時候用**，助手會靠它決定要不要拿出來。

**③ 開新對話，用一句話試試。** 先不提 Skill 的名字。

```text
我剛改了約飯網頁，
幫我核對一下。

小安：週五、週六有空
阿哲：週六、週日有空
小雨：週六、週日有空
大勇：週日有空

網頁顯示週五 1、
週六 3、週日 3。
```

往上捲，看它列出的動作裡有沒有 `check-dinner`。只看到正確的數字，還不能確定它用了 Skill。沒出現的話，先核對資料夾名稱和兩行 `---`，再指名請它用一次。

<a id="動手練習-cli-8做一張-portable-prompt-對照卡"></a><a id="cli-8"></a>
<a id="練習-3換一個助手做法帶著走"></a>
### 練習 4：換一個助手，做法帶著走

換個助手前，先照練習 1 的表，看它的規則檔和 Skill 要放哪裡。位置不同就各複製一份過去。再用它打開同一個 `dinner`，問練習 1 的三個問題，答案應該一樣。

<details markdown="1">
<summary>兩個助手要讀不同的檔名，怎麼只維護一份？</summary>

把規則寫在 `AGENTS.md` 就好。Claude Code 從 2.1.277 版起，找不到 `CLAUDE.md` 就會改讀 `AGENTS.md`。

<small><a href="https://code.claude.com/docs/en/memory#agents-md">官方說明</a>查核 · 2026-12-31 UTC · 沒有實測</small>

版本比較舊，或已經有 `CLAUDE.md`，就在 `CLAUDE.md` 裡加這一行，指過去：

```text
@AGENTS.md
```

以後只改 `AGENTS.md`，兩邊都會更新。

</details>

<a id="動手練習-cli-7把大任務切成看得見的小步驟"></a><a id="選做讓提醒更像自己寫的"></a><a id="cli-7"></a>
<a id="test-rules"></a><a id="cli-6"></a>
<a id="動手練習-cli-6用-skill-檢查講義連結"></a><a id="動手練習-cli-6把重複-review-做成-skill"></a>
## 🧭 還想學什麼？

- **複製檔案有點麻煩**　可以改用 [Git 記下每一版](shopping-list-lab.md#save-point)。
- **想做一個分享前檢查的 Skill**　看 [GitHub 選做練習](github-lab.md#share-check)。
- **想讓助手用我的語氣寫訊息**　看[路線 A 的 A3](../personal/A3-save-the-method.md#skill-tone)。<a id="style-practice"></a>
- **規則寫了，它還是不聽**　到 [B、C 共用](../../stages/harness-and-loop.md#harness)，加一道每次都會跑的檢查。

## 📖 想多懂一點？這些都免費

先挑一個就好。論文是英文的，看開頭的摘要就夠。

<table align="center">
<thead><tr><th scope="col">你可能會想問</th><th scope="col">可以看這個</th></tr></thead>
<tbody>
<tr><th scope="row">助手還會看哪些東西？</th><td>課程　<a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-TW/12-context-engineering/README.md">微軟：上下文工程</a><br>繁中，有影片。先看「上下文的類型」。</td></tr>
<tr><th scope="row">別人的 Skill 怎麼寫？</th><td>GitHub　<a href="https://github.com/anthropics/skills">anthropics/skills</a><br>挑一個，打開它的 <code>SKILL.md</code>。</td></tr>
<tr><th scope="row">規則寫越多越好嗎？</th><td>論文　<a href="https://arxiv.org/abs/2602.11988">Evaluating AGENTS.md</a><br>完成率大多沒變高，花費多兩成以上。</td></tr>
</tbody>
</table>

<small>內容查核 · 2026-12-30 UTC</small>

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
<tr><td><div data-field="entry"><strong><code>prompt-eng-interactive-tutorial</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 比較不同提示詞的結果</div><div data-field="when"><strong>適用：</strong> 想把提示詞寫得更清楚</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/anthropics/prompt-eng-interactive-tutorial">官方 GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">專案整理工具</th><td><div data-field="entry"><strong><code>repomix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 把專案整理成一份檔案</div><div data-field="when"><strong>適用：</strong> 想讓助手一次讀幾份文件</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/yamadashy/repomix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>openwiki</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 替專案建立可更新的說明頁</div><div data-field="when"><strong>適用：</strong> 要在大專案裡找資料</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/langchain-ai/openwiki">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>

<small>工具文件、專案與授權查核 · 2026-12-18 UTC</small>

<a id="-進-a3-前的自我檢查"></a>
<a id="a2-check"></a>
<a id="-進-stage-5-前的自我檢查"></a>
<a id="-進-b4-前的自我檢查"></a>
## ✅ 進 B3 前的自我檢查

- [ ] 開新對話時不用我提醒，助手也知道沒回覆不算有空。
- [ ] 重新整理後回覆還在，一樣多的兩天都會標出來。
- [ ] 選小安一定要到，只剩週六。
- [ ] 我試過回到上一版，也說得出規則和 Skill 差在哪裡。

這次要約十個人，還要自己一格一格填嗎？到 [B3](../../stages/05-claude-code-ecosystem.md) 看看怎麼把朋友的回覆接進來。
