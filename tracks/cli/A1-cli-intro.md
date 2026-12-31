# B1 — 想做一個自己的工具，怎麼跟助手說？

> **繁體中文** | [简体中文](./A1-cli-intro.zh-Hans.md) | [English](./A1-cli-intro.en.md)

<a id="b1--請助手改一行改錯了怎麼還原"></a>
<a id="a1--請助手改一行改錯了怎麼還原"></a><a id="a1--選一個-cli-agent安全地完成第一個小任務"></a>
<a id="b1--第一次用-coding-agent改出自己的記帳本"></a>

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

> <a href="../../stages/tools-and-skills.md">← Stage 3 工具與技能</a> · **路線 B · 用 Coding Agent** · [下一站：B2](A2-cli-workflow.md)

想約朋友吃飯，在群組裡問「哪天有空？」大家陸續回覆，最後還是得一則一則往回找，自己數哪天最多人能到。

如果有個小網頁幫你數，會不會省事一點？想做東西的時候，最難的常常是說清楚自己要什麼。這一站，你會請**程式開發助手（Coding Agent）** 陪你想清楚，再做一個草稿。

<a class="aaz-live-demo" href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/examples/dinner/B1/index.html"><img src="../../examples/dinner/screens/B1.png" alt="約飯網頁的草稿。週五 1 人、週六 3 人、週日 2 人，建議約週六，大勇還沒回覆。" width="560" /></a>

**草稿大概長這樣。** <a href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/examples/dinner/B1/index.html">打開來點點看</a>，再[開始做自己的](#dinner-ask)。還沒有助手，可以先[挑一個](#choose-cli)。

## 📌 學習目標

- 把想要的工具，說成助手聽得懂的需求。
- 請助手先問問題，再整理成一份說明。
- 做出一個能打開的草稿，自己核對數字。
- 找出草稿還缺什麼，留到下一站再改。

![B1 想清楚，B2 守規則，B3 接工具，B4 串流程，共用章節放手跑，B5 做完成。](../../resources/diagrams/dinner-roadmap.png)

路線 B 都在做同一個約飯網頁。這一站先有草稿，到 B5 才交給朋友用。

## 🚪 進入條件

做完 Stage 0–3，準備一台電腦，和一個能開啟資料夾的助手。**不用會寫程式，也不用打指令。** 只有手機或聊天 App？可以先走[路線 A](../../branches/for-everyday-users.md)。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

- 第一次大約 40 分鐘，不含安裝助手。
- 登入和額度依助手而異。這裡會用到十幾次短對話，按量付費的話，建議先看一下餘額。
- 草稿只在你的電腦上，用瀏覽器打開不收費，也不用連網路。

</details>

<a id="你現在只要做這件事"></a>
<a id="choose-cli"></a>
<a id="依現有條件選入口"></a><a id="你平常在哪裡工作"></a>
## 🧭 你想在哪裡用？

能開啟資料夾、幫你建立檔案的助手就可以。選手邊有的就好。

<img src="../../resources/ui/course/developer.webp" width="28" height="28" alt="" align="absmiddle" /> **桌面版或編輯器（建議）**　可以試試 [ChatGPT 桌面版](https://learn.chatgpt.com/docs/app)裡的 Codex，或 [Google Antigravity](https://antigravity.google/)。平常用 VS Code，裡面就有 [GitHub Copilot](https://code.visualstudio.com/docs/agents/overview)。[Grok Build](https://docs.grok.com/build)（原 Cursor）也可以。

<img src="../../resources/ui/course/terminal.webp" width="28" height="28" alt="" align="absmiddle" /> **終端機（選用）**　如果你習慣打指令，可以用**命令列介面（Command-Line Interface，CLI）**，例如 Claude Code、Codex CLI、OpenCode、Copilot CLI 或 Antigravity CLI。

<details markdown="1">
<summary>還沒選工具，或沒有這些帳號？依手邊條件挑一個</summary>

<table align="center">
<thead>
<tr><th scope="col">你手邊有什麼</th><th scope="col">先試哪個工具</th></tr>
</thead>
<tbody>
<tr><th scope="row">Anthropic 帳號或應用程式介面（Application Programming Interface，API）</th><td><a href="https://code.claude.com/docs/en/quickstart"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code</a></td></tr>
<tr><th scope="row">ChatGPT 或 OpenAI API</th><td><a href="https://learn.chatgpt.com/docs/codex/cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex</a></td></tr>
<tr><th scope="row">GitHub 帳號</th><td><a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> GitHub Copilot</a>，先確認你的方案能不能用。</td></tr>
<tr><th scope="row">個人 Google 帳號</th><td><a href="https://antigravity.google/product/antigravity-cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI</a><br>免費版、Plus、Google AI Pro 和 Ultra 都能選 <a href="https://antigravity.google/docs/models/">Gemini Helium</a>。先試預設的 High。</td></tr>
<tr><th scope="row">已有 Gemini CLI 使用權</th><td><a href="https://geminicli.com/docs/"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI</a><br>先確認公司的 Code Assist 授權，或原有的付費 API 金鑰、Vertex AI 設定是否仍可用。</td></tr>
<tr><th scope="row">想自己選模型服務，或申請不到上面的帳號</th><td><a href="https://opencode.ai/docs/">OpenCode</a>、<a href="https://goose-docs.ai/">goose</a>、<a href="https://aider.chat/docs/">Aider</a>、<a href="https://docs.pi.dev/latest">Pi</a></td></tr>
<tr><th scope="row">想在自己電腦跑模型</th><td><a href="https://ollama.com/">Ollama</a>，還要搭配上面的助手才能改檔。</td></tr>
</tbody>
</table>

<small>[Google 帳號適用範圍](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals) · 2026-12-18 UTC · Helium 2026-12-20 UTC</small>
</details>

## 🧩 先認識五個核心詞

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什麼時候用</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" nowrap>動手前</th><td><strong>Coding Agent（程式開發助手）</strong></td><td>能在你的電腦上讀檔案、寫檔案、執行程式的助手。</td><td>你說想要什麼，它問問題、寫出草稿。</td></tr>
<tr><td><strong>需求（Requirement）</strong></td><td>誰要用、遇到什麼麻煩、怎樣才算做好。</td><td>寫進 <code>plan.txt</code>，後面幾站都會用到。</td></tr>
<tr><td><strong>工作資料夾（Workspace）</strong></td><td>這次開給助手用的資料夾。</td><td>新建一個空的 <code>dinner</code>，別開整個桌面。</td></tr>
<tr><td><strong>權限（Permission）</strong></td><td>哪些事它可以直接做，哪些要先問你。</td><td>討論時先不讓它改檔，說好了再開放。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>動手時</th><td><strong>草稿（Prototype）</strong></td><td>先做出最簡單、能試的樣子，還不是成品。</td><td>一個網頁檔，打開來核對三天的人數。</td></tr>
</tbody>
</table>
</div>

## 📚 必修閱讀

看你選的助手就好。先找怎麼開啟資料夾，還有改檔前會不會問你。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude Code**　<a href="https://code.claude.com/docs/en/quickstart">入門</a>、<a href="https://code.claude.com/docs/en/permission-modes">權限模式</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> **Codex**　<a href="https://learn.chatgpt.com/docs/app">桌面版</a>、<a href="https://learn.chatgpt.com/docs/codex/cli">CLI 入門與設定</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> **Grok Build（原 Cursor）**　<a href="https://docs.grok.com/build/agents-window/help/ai-features/agent">助手模式</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> **GitHub Copilot**　<a href="https://code.visualstudio.com/docs/agents/run/review-code-edits">在 VS Code 看改動</a>、<a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli">Copilot CLI</a>
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> **OpenCode**　<a href="https://opencode.ai/docs/agents/">內建助手</a>
- **Google**　<img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <a href="https://antigravity.google/docs/plan">Antigravity 規劃模式</a>、<a href="https://antigravity.google/docs/cli/modes/">Antigravity CLI 模式</a>、<img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> <a href="https://geminicli.com/docs/cli/plan-mode/">Gemini CLI 規劃模式</a>

## 🛠 動手練習

> **安全提醒**　練習用假名就好。密碼、金鑰和朋友的電話別貼進對話，也別放進資料夾。

<a id="dinner-ask"></a>
<a id="練習-1先看不改"></a><a id="practice-copy"></a>
### 練習 1：先說想要什麼，請它問你

直接說「幫我做一個約飯工具」，助手也會動手，只是很多事得用猜的。建議先聊幾句。

**① 在桌面新增一個空資料夾，取名 `dinner`。** 接著用助手開啟它，通常選「開啟資料夾」就可以。

**② 貼上這段話。** 現在只是討論，可以先設成[只看不改](#permission-modes)。

```text
我想做一個小網頁，
幫我找出哪一天
最多朋友有空吃飯。

先不要寫程式。
請先問我三個問題，
一次問一個，
幫我想清楚要做什麼。
```

**③ 照你的情況回答。** 每個助手問的不太一樣，可以參考這張表。

<table align="center">
<thead><tr><th scope="col">它可能會問</th><th scope="col">這次可以這樣回</th></tr></thead>
<tbody>
<tr><td>誰會用？</td><td>只有我自己。朋友在群組回覆，我再輸入。</td></tr>
<tr><td>有哪幾天可以選？</td><td>先放週五、週六、週日。</td></tr>
<tr><td>還沒回覆的人怎麼算？</td><td>不算有空，另外列出名字。</td></tr>
<tr><td>資料要存起來嗎？</td><td>這次先不用。</td></tr>
</tbody>
</table>

**「還沒回覆」要特別說清楚。** 如果沒講，助手把它當成有空，算出來的日子就不一樣了。

**④ 請它整理成一份說明。** 這一步會建立檔案，先照[這張表](#switch-mode)開放修改。

```text
請把我們說好的事
存成 plan.txt。
分成四段：
誰會用、
想解決什麼麻煩、
這次先不做什麼、
怎樣才算做好。
先不要做網頁。
```

打開 `plan.txt` 看一次，寫得不對就請它改。內容大概會像這樣。

```text
誰會用：我自己
麻煩：要翻訊息，
自己數誰哪天有空
先不做：存資料、
讓朋友自己填
怎樣算做好：
看得到每天幾人有空，
沒回的另外列名字
```

「先不做什麼」很有用。少了它，助手可能一次做太多。

<a id="dinner-first"></a>
<a id="練習-2改一行再還原"></a><a id="cli-1"></a>
<a id="動手練習-cli-1在-demo-repo-內先讀取再做一個可復原的小改動"></a><a id="動手練習-cli-1改一行再還原副本"></a>
### 練習 2：做一個草稿，自己數一次

**① 請它照著說明做。**

```text
請照 plan.txt
做一個草稿。
只要一個檔案，
叫 index.html。
不用安裝東西，
也不用連網路，
用瀏覽器就能打開。
做好後告訴我怎麼開。
```

如果它想安裝東西，可以先按拒絕，提醒它「只要一個網頁檔」。

`index.html` 就是這個網頁。裡面的程式看不懂沒關係，先看打開以後對不對。

**② 打開 `dinner` 資料夾，點兩下 `index.html`。** 接著把這些回覆填進去。

<table align="center">
<thead><tr><th scope="col">朋友</th><th scope="col">週五</th><th scope="col">週六</th><th scope="col">週日</th></tr></thead>
<tbody>
<tr><th scope="row">小安</th><td>有空</td><td>有空</td><td>沒空</td></tr>
<tr><th scope="row">阿哲</th><td>沒空</td><td>有空</td><td>有空</td></tr>
<tr><th scope="row">小雨</th><td>沒空</td><td>有空</td><td>有空</td></tr>
<tr><th scope="row">大勇</th><td>還沒回</td><td>還沒回</td><td>還沒回</td></tr>
</tbody>
</table>

**③ 先別看答案，自己數一次。** 週五 **1 人**、週六 **3 人**、週日 **2 人**，所以是週六。大勇要列在「還沒回」。

跟你數的一樣就對了。畫面可以不同。

**數字不一樣呢？** 把你數的和看到的都告訴它，比只說「算錯了」有用。

```text
週日我數是 2 個人，
阿哲和小雨。
網頁顯示 3 個人。
請先說明為什麼，
再修改。
```

<a id="dinner-change"></a>
<a id="練習-3午餐可以報帳晚餐呢"></a><a id="ledger-b1"></a>
### 練習 3：多試幾下，草稿還缺什麼？

這次先找出問題，還不用急著改。

**① 大勇說他只有週日可以。** 改好他的三格，再數一次。週六 3 人，週日也是 **3 人**。草稿兩天都有標出來嗎？

**② 重新整理網頁。** 剛才改的還在嗎？

**③ 想想這次的情況。** 小安是壽星，一定要到。草稿知道這件事嗎？

**④ 把發現記下來。** 你的草稿可能不太一樣，寫自己看到的就好。

```text
先不要改網頁。
請在 plan.txt 最後
加一段「還缺什麼」：

1. 兩天一樣多時，
   只標出其中一天
2. 重新整理後，
   填好的都不見了
3. 不能指定
   誰一定要到
```

**為什麼不現在一次改完？** 三件事一起改，哪裡壞了會很難找。下一站會先教你留一份舊的，再一次改一件。

## 🌱 換成自己的事

**群組裡也能投票，為什麼還要自己做？** 只想知道哪天最多人，投票就夠了。有「壽星一定要到」這種自己的條件，就適合自己做。

還有什麼事，每次都要自己數、自己對？可以寫下這三句，再做一次練習 1。

```text
我常常要：
麻煩的地方是：
做好的話，我會看到：
```

## 🔐 我的助手能讀什麼、改什麼？

<a id="permission-modes"></a>
<details markdown="1">
<summary>怎麼讓助手先看不改？</summary>

找你在用的助手就好。用終端機的話，先輸入 `cd` 和一個空格，把 `dinner` 資料夾拖進去，按 Enter，再啟動助手。

| 助手 | 這次練習可以怎麼設定？ |
|:---|:---|
| <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | `claude --permission-mode plan` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI | `codex --sandbox read-only --ask-for-approval never` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> ChatGPT 桌面版的 Codex | 輸入 `/plan`，打開 plan mode |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build（原 Cursor） | 對話框選 **Ask**（終端機按 `Shift+Tab`） |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot（VS Code） | 助手選 **Ask** |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | 按 `Shift+Tab`，切到 plan mode |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | 按 `Shift+Tab`，切到 **Plan**（1.x 版按 `Tab`） |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity 桌面版 | 在提示詞前面加 `/plan` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI | `agy --mode=plan` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | `gemini --approval-mode=plan` |

<small>設定方式查核 · 2026-12-22 UTC</small>

</details>

<details markdown="1">
<summary>唯讀也有漏洞嗎？</summary>

- **Claude Code** 的 `plan` 會擋下改檔工具，但它查資料時執行的指令仍可能動到檔案。它拿出計畫問你要不要開始時，一同意就會離開唯讀。
- **Codex** 的唯讀擋得住寫入，但它仍讀得到其他資料夾。
- **OpenCode** 預設可以讀寫工作資料夾以外的地方。
- **ChatGPT 桌面版**和 **Antigravity** 的 `/plan` 是請它先提做法，再動手。[ChatGPT](https://learn.chatgpt.com/docs/reference/slash-commands) 和 [Antigravity](https://antigravity.google/docs/plan) 的說明都沒有說會鎖住檔案。

**只開這個資料夾，就只能讀這裡嗎？** 還要看工具權限。練習資料夾只放範例，別放密碼和真實資料。

</details>

[回練習 1，先說想要什麼](#dinner-ask)

<a id="switch-mode"></a>
<details markdown="1">
<summary>怎麼切換到可以改檔的模式？</summary>

| 助手 | 怎麼換 | 改檔前會先問你嗎 |
|:---|:---|:---|
| <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | 它在問計畫的話，先按 `Esc`。再按 `Shift+Tab`，直到出現 `manual mode on` | 會 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI | 輸入 `/permissions`，選 **Read Only** | 會，只是名字像唯讀。一次可能改好幾處 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> ChatGPT 桌面版的 Codex | 再輸入一次 `/plan` | 不會 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build（原 Cursor） | 改選 **Agent** | 不會 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot（VS Code） | 改選 **Agent** | 不會 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | 按 `Shift+Tab` 回到一般模式，別停在 Autopilot | 會 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | 按 `Shift+Tab`，切到 **Build** | 不會 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity 桌面版 | 不加 `/plan`。看到計畫就按 **Proceed** | 不會 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI | 重新啟動 `agy --mode=default` | 會 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | 按 `Shift+Tab`，切到 Default | 會 |

</details>

<details markdown="1">
<summary>想重新開一個對話？</summary>

- Claude Code 用 `claude --permission-mode manual` 開啟。
- Codex CLI 用 `codex --sandbox read-only --ask-for-approval on-request` 開啟。指令查核自 0.180.0 的 `codex --help`。
- Antigravity CLI 想每次打開都先問你，就輸入 `/config`，把 **Agent Mode** 設成 `default`。
- Grok Build 換模式時，會從新的對話開始。要接著談的話，先複製它剛才的回答，換好再貼回去。

</details>

[回練習 1，整理成說明](#dinner-ask)

<a id="cli-2下次還要提醒它別猜時間嗎"></a><a id="cli-2"></a>
<a id="動手練習-cli-2讓專案規則被正確讀到"></a>
<a id="cli-3換個助手它也會先問我嗎"></a><a id="cli-3"></a>
<a id="動手練習-cli-3用第二個-harness-重跑同一個請求"></a>
<a id="cli-4登入了怎麼還是不能改檔"></a><a id="cli-4"></a>
<a id="動手練習-cli-4用假憑證觀察認證失敗"></a>
<a id="-卡住了先看是哪一種"></a>

<a id="-助手沒照預期做"></a>
## 🙋 需要幫忙嗎？

<details markdown="1">
<summary>網頁打不開，或助手沒照預期做？</summary>

- **打開是一堆程式碼**　你可能用文字編輯器開了。在檔案上按右鍵，選「開啟方式」，再選瀏覽器。
- **網頁一片空白，或按了沒反應**　告訴助手你按了哪裡、看到什麼，請它先找原因再改。
- **改了卻沒變**　先重新整理網頁，再確認打開的是 `dinner` 裡的 `index.html`。
- **想傳給朋友自己填**　這一版還不行。朋友打開的是另一份，填了你也看不到，先由你輸入就好。
- **說「尚未登入」**　先檢查帳號，不用動權限。
- **說「不允許寫入」**　你可能還在只看不改的模式。切到[可以改檔的模式](#switch-mode)就好，別急著全部開放。
- **做了一堆你沒要的功能**　請它看 `plan.txt` 的「先不做什麼」，把多的拿掉。
- **想讀別的資料夾**　可以按拒絕，再確認你只開了 `dinner`。

</details>

## 📖 想多懂一點？這些都免費

先挑一個就好。論文是英文的，看開頭的摘要就夠。

<table align="center">
<thead><tr><th scope="col">你可能會想問</th><th scope="col">可以看這個</th></tr></thead>
<tbody>
<tr><th scope="row">一件大事，怎麼拆小？</th><td>課程　<a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-TW/07-planning-design/README.md">微軟：規劃設計</a><br>繁中，有影片。先看「任務分解」。</td></tr>
<tr><th scope="row">需求可以寫到多完整？</th><td>GitHub　<a href="https://github.com/github/spec-kit">spec-kit</a><br>先寫規格再動手的工具。看它分成哪幾步。</td></tr>
<tr><th scope="row">沒說清楚，會怎樣？</th><td>論文　<a href="https://arxiv.org/abs/2505.13360">What Prompts Don't Say</a><br>沒寫的要求，模型約四成會自己猜到。換個模型，更容易出錯。</td></tr>
</tbody>
</table>

<small>內容查核 · 2026-12-30 UTC</small>

## 🎯 精選 Projects

想比較各家助手，可以看 [CLI 助手指南](../../resources/cli-agents-guide.md)。

星號是這份教材的推薦度，先看跟你有關的五顆星就好。**沙箱（Sandbox）** 會限制助手能碰哪些檔案。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精選 Coding Agent" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分類</th><th scope="col">Project</th><th scope="col">推薦度</th><th scope="col">適合誰</th><th scope="col">先注意什麼</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方工具</th><td><a href="https://github.com/anthropics/claude-code"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>使用 Anthropic 服務</td><td>開啟操作前確認</td></tr>
<tr><td><a href="https://github.com/openai/codex"><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> codex</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>已有 ChatGPT 或 OpenAI 帳號</td><td>先看它改檔前會不會問你</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> gemini-cli</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>已有 Gemini CLI 使用權</td><td>先查登入方式與沙箱</td></tr>
<tr><td><a href="https://github.com/xai-org/grok-build"><img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> grok-build</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想在終端機用 Grok Build</td><td>先在練習資料夾試用</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">可換模型服務的助手</th><td><a href="https://github.com/anomalyco/opencode"><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> opencode</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想切換模型服務</td><td>規則檔和權限分開設</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose"><img class="aaz-brand-icon" src="../../resources/ui/brands/goose.svg" alt="" width="24" height="24" align="absmiddle" /> goose</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想在終端機和桌面操作</td><td>只開需要的擴充功能</td></tr>
<tr><td><a href="https://github.com/Aider-AI/aider">aider</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>用 Git 比對修改</td><td>每次改完會自動用 Git 存一版</td></tr>
<tr><td><a href="https://github.com/earendil-works/pi"><img class="aaz-brand-icon" src="../../resources/ui/brands/pi.svg" alt="" width="24" height="24" align="absmiddle" /> pi</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想自己加裝擴充功能</td><td>沒有內建沙箱</td></tr>
<tr><td><a href="https://github.com/NousResearch/hermes-agent"><img class="aaz-brand-icon" src="../../resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24" align="absmiddle" /> hermes-agent</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想在聊天平台使用助手</td><td>逐項檢查工具權限</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">編輯器裡的助手</th><td><a href="https://docs.grok.com/build"><img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build（原 Cursor）</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想在編輯器裡看著它改</td><td>先用 Ask 只看不改</td></tr>
<tr><td><a href="https://docs.github.com/en/copilot"><img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> GitHub Copilot</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>已有 GitHub 帳號</td><td>Agent 會直接改檔</td></tr>
</tbody>
</table>
</div>

<small>工具與權限查核 · 2026-12-18 UTC</small>

<a id="a1-check"></a>

<a id="-進-a2-前的自我檢查"></a>

## ✅ 進 B2 前的自我檢查

- [ ] 我的 `plan.txt` 寫了誰會用、解決什麼、先不做什麼、怎樣算做好。
- [ ] 我自己數過三天的人數，跟草稿一樣。
- [ ] 還沒回覆的人有另外列出來，沒有算成有空。
- [ ] 我記下了草稿還缺什麼。

明天開新對話，請助手把缺的補上。它還記得「沒回覆不算有空」嗎？到 [B2](A2-cli-workflow.md) 看看怎麼不用每次重講。
