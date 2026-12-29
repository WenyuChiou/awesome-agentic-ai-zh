# B1 — 請助手改一行，改錯了怎麼還原？

> **繁體中文** | [简体中文](./A1-cli-intro.zh-Hans.md) | [English](./A1-cli-intro.en.md)

<a id="a1--請助手改一行改錯了怎麼還原"></a><a id="a1--選一個-cli-agent安全地完成第一個小任務"></a>

> <a href="../../stages/tools-and-skills.md">← Stage 3 工具與技能</a> · **路線 B · 用 Coding Agent** · [下一站：B2](code-and-test.md)

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

小安寫了一支買菜清單小程式。照著說明檔打指令，畫面卻說找不到檔案。哪裡寫錯了？

請助手進資料夾找原因，只改一行，再練習還原。**不用會寫程式。** 先[拿到練習資料夾](#practice-copy)，或先看[從哪裡開啟助手](#choose-cli)。

## 📌 學習目標

- 讓助手只看一個資料夾，先不改檔。
- 看懂它的建議，再決定要不要讓它改。
- 比對前後差異，確認只改了一行。
- 把檔案還原，再打開檢查一次。

## 🚪 進入條件

做完 Stage 0–3，有一台電腦就能開始。只有手機或聊天 App？建議走[路線 A](../../branches/for-everyday-users.md)。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

- 第一次大約 30 分鐘，不含安裝助手。
- 登入方式和額度看你用的助手。這一站只有幾次短對話，按用量付費的話，先看剩餘額度。
- 助手和模型都在自己電腦上跑，就不會有雲端費用。

</details>

<a id="你現在只要做這件事"></a>
<a id="choose-cli"></a>
<a id="依現有條件選入口"></a><a id="你平常在哪裡工作"></a>
## 🧭 你想在哪裡用？

挑你有帳號的那一家就好，做法都一樣。

<img src="../../resources/ui/course/developer.webp" width="28" height="28" alt="" align="absmiddle" /> **桌面程式或編輯器**　例如 [ChatGPT 桌面版](https://learn.chatgpt.com/docs/app)裡的 Codex、[Grok Build](https://docs.grok.com/build)（原 Cursor）、VS Code 裡的 [GitHub Copilot](https://code.visualstudio.com/docs/agents/overview)、[Google Antigravity](https://antigravity.google/)。第一次用，建議從這裡開始。

<img src="../../resources/ui/course/terminal.webp" width="28" height="28" alt="" align="absmiddle" /> **終端機**　在視窗裡打指令，叫**命令列介面（Command-Line Interface，CLI）**。例如 Claude Code、Codex CLI、OpenCode、Copilot CLI、Antigravity CLI。

## 🧩 先認識五個核心詞

改檔前，先確認助手能讀哪裡、能改什麼。

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">什麼時候用</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">動手前</th><td><strong>Coding Agent（程式開發助手）</strong></td><td>會進門動手的師傅，不只在電話裡給建議。</td><td>它能讀檔、改檔、執行指令。</td></tr>
<tr><td><strong>工作資料夾（Workspace）</strong></td><td>這次讓它進哪個房間。</td><td>只開 <code>shopping-list</code>，別開整個桌面。</td></tr>
<tr><td><strong>唯讀（Read-only）</strong></td><td>可以看，不能動。</td><td>先讓它找出錯在哪一行。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">改完後</th><td><strong>差異（Diff）</strong></td><td>改前、改後擺在一起，看哪裡不一樣。</td><td>應該只有一行不同。</td></tr>
<tr><td><strong>還原（Restore）</strong></td><td>把檔案放回原來的樣子。</td><td>用留著的原檔蓋回去。</td></tr>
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

**① 拿到練習資料夾。** 下載 [shopping-list.zip](../../examples/shopping-list/shopping-list.zip)，解壓縮後放到桌面。**壓縮檔先別刪**，還原要用。

打開要看得到說明檔 `README.txt`、程式 `shopping.py` 和測試 `test_shopping.py`。Windows 常多包一層資料夾，用裡面那層。

<a id="permission-modes"></a>
**② 只開 `shopping-list`。** 桌面版選「開啟資料夾」。用終端機的話，輸入 `cd` 和一個空格，把資料夾拖進去，按 Enter。

**規劃模式**讓助手先提做法，有些工具仍能改檔。這次只找錯，有**唯讀**選項就先選它。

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

**③ 請它找原因。**

```text
讀這個資料夾的檔案。
README.txt 哪一行
照著打會找不到檔案？
說出行號和原句，
再說你建議怎麼改。
先不要改檔。
```

它應該說**第 4 行**。說明檔寫 `shoping.py`，資料夾裡的檔名是 `shopping.py`，少了一個 p。

助手能比對檔名，因為你讓它讀了資料夾。

<details markdown="1">
<summary>唯讀也有漏洞嗎？</summary>

- **Claude Code** 的 `plan` 會擋下改檔工具，但它查資料時執行的指令仍可能動到檔案。它拿出計畫問你要不要開始時，一同意就會離開唯讀。
- **Codex** 的唯讀擋得住寫入，但它仍讀得到其他資料夾。
- **OpenCode** 預設可以讀寫工作資料夾以外的地方。
- **ChatGPT 桌面版**和 **Antigravity** 的 `/plan` 是請它先提做法，再動手。[ChatGPT](https://learn.chatgpt.com/docs/reference/slash-commands) 和 [Antigravity](https://antigravity.google/docs/plan) 的說明都沒有說會鎖住檔案。

**只開這個資料夾，就只能讀這裡嗎？** 還要看工具權限。練習資料夾只放範例，別放密碼和真實資料。

</details>

<a id="cli-1"></a>
<a id="動手練習-cli-1在-demo-repo-內先讀取再做一個可復原的小改動"></a><a id="動手練習-cli-1改一行再還原副本"></a>
### 練習 2：改一行，再還原

<a id="switch-mode"></a>
**① 切回可以改檔的模式。**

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
| <img class="aaz-brand-icon" src="../../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI | 按 `Shift+Tab`，直到右下角沒有模式的字 | 會 |
| <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI | 按 `Shift+Tab`，切到 Default | 會 |

會先問的，看清楚只有一行再同意。不會先問的，改完照 ③ 檢查，不對就照 ④ 還原。

<details markdown="1">
<summary>想重新開一個對話？</summary>

- Claude Code 用 `claude --permission-mode manual` 開啟。
- Codex CLI 用 `codex --sandbox read-only --ask-for-approval on-request` 開啟。指令查核自 0.180.0 的 `codex --help`。
- Antigravity CLI 想每次打開都先問你，就輸入 `/config`，把 **Agent Mode** 設成 `default`。
- Grok Build 換模式時，會從新的對話開始。要接著談的話，先複製它剛才的回答，換好再貼回去。

</details>

**② 貼上這段。**

```text
只改 README.txt
第 4 行的檔名。
改成資料夾裡
真正有的那個檔案。
其他地方都不要動。
改完列出前後差異。
```

**③ 自己打開檔案看。** 前三行跟原來一樣，第 4 行變成 `python shopping.py`。助手說「改好了」不算數，看到才算。

**④ 練習還原。** 從壓縮檔再拿一份原來的 `README.txt`，蓋掉改過的。打開看，第 4 行變回 `shoping.py`，就成功了。

檔案能還原，執行過的指令不行。

**⑤ 再改一次，這次留著。** 重貼 ② 那段，再檢查一次。下一站接著用。

<a id="cli-2下次還要提醒它別猜時間嗎"></a><a id="cli-2"></a>
<a id="動手練習-cli-2讓專案規則被正確讀到"></a>
<a id="cli-3換個助手它也會先問我嗎"></a><a id="cli-3"></a>
<a id="動手練習-cli-3用第二個-harness-重跑同一個請求"></a>
<a id="cli-4登入了怎麼還是不能改檔"></a><a id="cli-4"></a>
<a id="動手練習-cli-4用假憑證觀察認證失敗"></a>
<a id="-卡住了先看是哪一種"></a>

## 🙋 助手沒照預期做？

- **說「尚未登入」**　先檢查帳號，不用動權限。
- **說「不允許寫入」**　你可能還在唯讀。切回練習 2 的模式，別急著全部開放。
- **多改了別的地方**　先還原，把「只改哪個檔案、哪一行」說清楚，再試一次。
- **想讀別的資料夾**　按拒絕，確認你只開了 `shopping-list`。
- **每次都要重講規則**　到 [B3](A2-cli-workflow.md#cli-5) 把規則存下來。

## 🎯 精選 Projects

能接哪家模型、怎麼設定權限，看 [CLI 助手指南](../../resources/cli-agents-guide.md)。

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

- [ ] 我讓助手只看 `shopping-list`，它說出了第 4 行的錯。
- [ ] 我打開檔案，確認只有第 4 行變了。
- [ ] 我還原過一次，再把正確的版本留下來。

說明檔修好了，程式算出來的清單對嗎？到 [B2](code-and-test.md) 用測試檢查。
