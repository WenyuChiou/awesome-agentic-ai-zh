# B1 — 第一次用 Coding Agent，改出自己的記帳本

> **繁體中文** | [简体中文](./A1-cli-intro.zh-Hans.md) | [English](./A1-cli-intro.en.md)

<a id="b1--請助手改一行改錯了怎麼還原"></a>
<a id="a1--請助手改一行改錯了怎麼還原"></a><a id="a1--選一個-cli-agent安全地完成第一個小任務"></a>

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

> <a href="../../stages/tools-and-skills.md">← Stage 3 工具與技能</a> · **路線 B · 用 Coding Agent** · [下一站：B2](A2-cli-workflow.md)

月底報帳時，能不能勾幾筆費用，就下載一份明細？

[Stage 3](../../stages/tools-and-skills.md) 談過怎麼用工具。路線 B 由你設計報帳網頁，**程式開發助手（Coding Agent）** 幫你改程式。做好後，不開 AI 也能用。想開發代理人再走 C。

[做報帳工具](#ledger-b1) · [選助手](#choose-cli) · [買菜清單暖身](#practice-copy)

## 📌 學習目標

- 請助手說明每個檔案的用途。
- 先看懂它的建議，再讓它改一行。
- 自己比對修改前後的內容。
- 在記帳本加上報帳金額，核對兩個總數。

![從勾選項目、處理退款、匯入帳單，到下載單月明細和請同事試用。](../../resources/diagrams/ledger-roadmap.png)

## 🚪 進入條件

做完 Stage 0–3，準備一台電腦和一個能開啟資料夾的助手。**用桌面版練習，不用裝 Python，也不用打指令。** 只有手機或聊天 App？可以先走[路線 A](../../branches/for-everyday-users.md)。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

- 第一次大約 30 分鐘，不含安裝助手。
- 登入和額度依助手而異。這裡只需幾次短對話，按量付費可先查餘額。
- 助手和模型都在自己電腦上跑，就不會有雲端費用。

</details>

<a id="你現在只要做這件事"></a>
<a id="choose-cli"></a>
<a id="依現有條件選入口"></a><a id="你平常在哪裡工作"></a>
## 🧭 你想在哪裡用？

手邊的助手能開資料夾就能用。聊天裡的**程式碼解譯器（Code Interpreter）** 可以執行程式，但不一定能直接改你電腦裡的檔案。

<img src="../../resources/ui/course/developer.webp" width="28" height="28" alt="" align="absmiddle" /> **桌面版或編輯器**　第一次用，可以從 [ChatGPT 桌面版](https://learn.chatgpt.com/docs/app)裡的 Codex 或 [Google Antigravity](https://antigravity.google/) 開始。平常用 VS Code，可以直接用裡面的 [GitHub Copilot](https://code.visualstudio.com/docs/agents/overview)。[Grok Build](https://docs.grok.com/build)（原 Cursor）也可以。

看到**整合開發環境（Integrated Development Environment，IDE）**，可以把它想成把寫程式、開檔案和執行程式放在一起的工作區。

<img src="../../resources/ui/course/terminal.webp" width="28" height="28" alt="" align="absmiddle" /> **終端機（選用）**　習慣打指令的話，可以用**命令列介面（Command-Line Interface，CLI）**，例如 Claude Code、Codex CLI、OpenCode、Copilot CLI 或 Antigravity CLI。

## 🧩 先認識五個核心詞

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">什麼時候用</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">動手前</th><td><strong>Coding Agent（程式開發助手）</strong></td><td>能讀檔、改檔、執行指令的助手。</td><td>先請它介紹朋友的程式。</td></tr>
<tr><td><strong>工作資料夾（Workspace）</strong></td><td>這次開給助手用的資料夾。</td><td>只開 <code>shopping-list</code>，別開整個桌面。</td></tr>
<tr><td><strong>唯讀（Read-only）</strong></td><td>可以讀檔，不能寫入。</td><td>先請助手檢查說明裡的檔名。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">改完後</th><td><strong>差異（Diff）</strong></td><td>把修改前後的內容放在一起比對。</td><td>看看哪一行變了。</td></tr>
<tr><td><strong>還原（Restore）</strong></td><td>把檔案換回原來的版本。</td><td>從壓縮檔取出原本的說明檔。</td></tr>
</tbody>
</table>
</div>

## 📚 必修閱讀

找到你的助手，看看它改檔前會不會先問你。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude Code**　[入門](https://code.claude.com/docs/en/quickstart)、[權限模式](https://code.claude.com/docs/en/permission-modes)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> **Codex**　[CLI 入門與設定](https://learn.chatgpt.com/docs/codex/cli)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> **Grok Build（原 Cursor）**　[助手模式](https://docs.grok.com/build/agents-window/help/ai-features/agent)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> **GitHub Copilot**　[在 VS Code 看改動](https://code.visualstudio.com/docs/agents/run/review-code-edits)、[Copilot CLI](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli)
- <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> **OpenCode**　[內建助手](https://opencode.ai/docs/agents/)
- **Google**　<img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> [Antigravity CLI 模式](https://antigravity.google/docs/cli/modes/)、<img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> [Gemini CLI 規劃模式](https://geminicli.com/docs/cli/plan-mode/)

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

## 🛠 動手練習

> **安全提醒**　密碼、金鑰和登入資料別貼進對話，也別存進專案。

<a id="practice-copy"></a>
### 練習 1：先看，不改

**① 下載 [shopping-list.zip](../../examples/shopping-list/shopping-list.zip)。** 解壓縮後，把壓縮檔留著，等一下要用它還原。

**② 用助手開啟 `shopping-list`。** 在桌面版或編輯器裡選「開啟資料夾」。只看到另一個同名資料夾，就再打開一層。這幾個檔案合起來就是一個小**專案（Project）**。

- `README.txt` 是使用說明，可以先看這份。
- `shopping.py` 是列買菜清單的程式。
- `test_shopping.py` 用來檢查程式有沒有算對，這次先放著。

可先選**唯讀**。**規劃模式**仍可能改檔，助手要看其他資料夾時，可以拒絕。[權限設定](#permission-modes)

**③ 請助手介紹專案。** 可以貼上這段話。

```text
今晚要煮番茄炒蛋。
我想用這個程式列清單，
該先看哪個檔案？
請說說各檔案的用途。

README.txt 裡的檔名
跟資料夾裡的一樣嗎？
有寫錯的話，
請指出行號和原句。
先不要改檔或跑程式。
```

看 `README.txt` **第 4 行**。`shoping.py` 比檔名 `shopping.py` 少了一個 p。這行不用執行。

<a id="cli-1"></a>
<a id="動手練習-cli-1在-demo-repo-內先讀取再做一個可復原的小改動"></a><a id="動手練習-cli-1改一行再還原副本"></a>
### 練習 2：改一行，再還原

**① 確認壓縮檔還在，再[允許修改](#switch-mode)。** 有些助手會直接改檔。

**② 請它修正說明。**

```text
請幫我修正
README.txt 第 4 行
寫錯的檔名。
其他地方都不要動。
改完請列出原來的寫法
和改好的寫法。
```

**③ 核對差異。** 只有 `README.txt` 第 4 行要變成 `python shopping.py`，其他檔案都不該動。

**④ 還原。** 從壓縮檔取出 `README.txt` 覆蓋練習用的那份，確認又是 `shoping.py`。這不能撤銷執行過的指令。最後再把第 4 行改回 `python shopping.py`。

<a id="ledger-b1"></a>

### 練習 3：午餐可以報帳，晚餐呢？

[下載記帳練習包](../../examples/ledger/ledger.zip) · [從哪一版開始？](../../examples/ledger/README.md)

回到 [Stage 0 的三餐](../../stages/00-foundations.md#expense-practice)，哪些可以報帳？

解壓後，用瀏覽器開 `work/index.html`。試著增刪一筆，重新整理就能重設。用助手只開 `work`。

```text
請先說說你打算怎麼改。
只改 index.html。
我想勾選能報帳的費用，
請分開列出花費總額
和能報帳的金額。
請保留原來的功能。
```

確認做法後讓它改。重開網頁，勾早餐 80、午餐 130，晚餐 150 不勾。取消午餐，總額仍是 **360 元**，可報金額從 **210 元** 降為 **80 元**。

![勾選早餐和午餐後，總支出 360 元，其中 210 元可以報帳](../../examples/ledger/screens/B1.png)

每站都有一份完成版，這次是 `B1/index.html`。畫面可以不同，數字要對。練習只用模擬資料，重新整理會重設。網頁可離線使用，不收費。

## 🔐 我的助手能讀什麼、改什麼？

<a id="permission-modes"></a>
<details markdown="1">
<summary>怎麼讓助手先看檔案？</summary>

找你在用的助手就好。用終端機的話，先輸入 `cd` 和一個空格，把練習資料夾拖進去，按 Enter，再啟動助手。

| 助手 | 這次練習可以怎麼設定？ |
|:---|:---|
| <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code | `claude --permission-mode plan` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI | `codex --sandbox read-only --ask-for-approval never` |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> ChatGPT 桌面版的 Codex | 輸入 `/plan`，打開 plan mode |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build（原 Cursor） | 對話框選 **Ask**（終端機按 `Shift+Tab`） |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot（VS Code） | 助手選 **Ask** |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> Copilot CLI | 按 `Shift+Tab`，切到 plan mode |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode | 按 `Shift+Tab`，切到 **Plan**（1.x 版按 `Tab`） |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity 桌面版 | 在第 ③ 步的問題前面加 `/plan` |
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

[回練習 1，請助手介紹專案](#practice-copy)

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

[回練習 2，改一行再還原](#cli-1)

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
<summary>助手沒照預期做？</summary>

- **說「尚未登入」**　先檢查帳號，不用動權限。
- **說「不允許寫入」**　你可能還在唯讀。切回練習 2 的模式，別急著全部開放。
- **多改了別的地方**　先還原，把「只改哪個檔案、哪一行」說清楚，再試一次。
- **想讀別的資料夾**　按拒絕，確認你只開了 `shopping-list`。

</details>

- **每次都要重講規則**　到 [B2](A2-cli-workflow.md#cli-5) 把規則存下來。

## 🎯 精選 Projects

查看 [CLI 助手指南](../../resources/cli-agents-guide.md)的[權限設定](../../resources/cli-agents-guide.md#permission-rules)。想看開源專案，可以先讀下表 Codex 的 README。

星號代表這份教材的推薦度。先看跟你有關的五顆星就好。**沙箱**（Sandbox）會限制助手能碰哪些檔案。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精選 Coding Agent" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分類</th><th scope="col">Project</th><th scope="col">推薦度</th><th scope="col">適合誰</th><th scope="col">先注意什麼</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方工具</th><td><a href="https://github.com/anthropics/claude-code"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>使用 Anthropic 服務</td><td>開啟操作前確認</td></tr>
<tr><td><a href="https://github.com/openai/codex"><img class="aaz-brand-icon" src="../../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> codex</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>已有 ChatGPT 或 OpenAI 帳號</td><td>查核准方式與沙箱</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> gemini-cli</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>已有 Gemini CLI 使用權</td><td>先查登入方式與沙箱</td></tr>
<tr><td><a href="https://github.com/xai-org/grok-build"><img class="aaz-brand-icon" src="../../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> grok-build</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想在終端機用 Grok Build</td><td>先在練習資料夾試用</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">可換模型服務的助手</th><td><a href="https://github.com/anomalyco/opencode"><img class="aaz-brand-icon" src="../../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> opencode</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想切換模型服務</td><td>規則檔和權限分開設</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose"><img class="aaz-brand-icon" src="../../resources/ui/brands/goose.svg" alt="" width="24" height="24" align="absmiddle" /> goose</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想在終端機和桌面操作</td><td>只開需要的擴充功能</td></tr>
<tr><td><a href="https://github.com/Aider-AI/aider">aider</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>用 Git 比對修改</td><td>預設會自動提交</td></tr>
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

- [ ] 我知道哪個檔案是使用說明，哪個才是程式。
- [ ] 我比對過修改前後的內容，確認只有說明檔的第 4 行變了。
- [ ] 我能把說明檔換回原版，再留下修好的版本。

- [ ] 我取消午餐報帳後，總花費沒有變。

如果書店退了 100 元，記帳本會把它算成另一筆消費嗎？到 [B2](A2-cli-workflow.md) 加上退款和分類。
