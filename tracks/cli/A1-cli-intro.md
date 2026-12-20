# A1 — 選一個 CLI agent，安全地完成第一個小任務

**CLI**（Command-Line Interface，命令列介面）讓你打字下指令。輸入指令的視窗叫**終端機**。第一個練習只要打開聊天視窗就能做。

> **繁體中文** | [简体中文](./A1-cli-intro.zh-Hans.md) | [English](./A1-cli-intro.en.md)

> [← 回主路線 README](../../README.md) · **路線 A · 使用現成的助手** 第 1 站 · [下一站：A2](A2-cli-workflow.md)

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

上一章，小安還沒答應開會，你請助手先問問他。這次，小安說了交稿期限。看看這則提醒，哪裡怪怪的？

## 你現在只要做這件事

把這段貼給你平常用的 AI 助手。若按用量付費，先查價格和剩餘額度。

```text
小安：星期五前交海報草稿。
提醒：星期五 15:00 交稿。

對照小安的話，只改提醒。
沒說幾點就寫「時間待確認」。
只回草稿，不要傳送，
也不要開行事曆。
```

**先看期限，再看時間。** 小安說的是「星期五前」，沒說星期五下午三點。改好的提醒可以這樣寫：「星期五前交稿，時間待確認。」

**手機或電腦都可以。** 拿掉多出來的下午三點，確認提醒還沒送出，就完成第一個練習了。 想再試一次？換個情境[寫一則提醒](../../branches/for-everyday-users.md#reminder-practice)，或看看[連接行事曆前要確認什麼](../../branches/for-everyday-users.md#agent-permissions)。想讓助手學你的口吻，可以直接到 [A2 試寫](A2-cli-workflow.md#style-practice)。

**想改檔案裡的提醒？** 先請助手讀一份副本，說說它打算怎麼改。[選工具](#choose-cli)或[準備副本](#practice-copy)。

## 📌 學習目標

- 看出提醒裡哪些事是小安說的，哪些是助手猜的。
- 分清楚誰想出改法、誰能動手改檔案。
- 確認只改了一行，再把副本還原。

<details markdown="1">
<summary>要花多久？用什麼帳號？怎麼收費？</summary>

- 只有幾分鐘就先改聊天裡的提醒。改檔案的部分可以下次再做。
- 想試終端機，先學會切換資料夾。需要時回看 [Stage 0](../../stages/00-foundations.md)。改副本用不到 Git。
- 登入方式和可用額度依工具與帳號而定。一次請求的費用可能隨模型和文字長度改變。整章要花多少，還得看你試了幾次。
- 如果助手和模型都在本機執行，也沒用到其他付費雲端服務，這次練習就不會產生雲端費用。

</details>

## 🧩 先認識五個核心詞

剛才你把兩行字貼給助手。接下來，你想讓它直接讀檔。讀句子靠**LLM**（Large Language Model，大型語言模型）。助手要連到雲端服務，可以透過**API**（Application Programming Interface，應用程式介面）。那誰能動手改檔案？

- **LLM（大型語言模型）** 模型讀完兩行字，能看出小安沒提到 `15:00`，再寫出建議。
- **Provider API（模型服務入口）** 助手透過這個入口把兩行字送給雲端模型，再取回建議。
- **Router（路由器）** [OpenRouter](https://openrouter.ai/docs/faq) 能把請求轉給不同服務。只用一家就能跳過。
- **Coding agent（程式代理）** 像 Claude Code、Codex 這類助手能用工具讀檔、改檔。它能動哪些檔案，要看工具有哪些權限。
- **Local runtime（本機模型引擎）** 想在自己的電腦上跑模型，可以用 [Ollama](https://github.com/ollama/ollama)。檔案內容還是要由你貼上，或讓助手讀給模型看。

<a id="choose-cli"></a>
## 依現有條件選入口

能讀哪些檔案？能關掉寫入嗎？**沙箱（sandbox）** 像練習室，限制助手能碰的檔案。

<table align="center">
<thead>
<tr><th scope="col">你手邊有什麼</th><th scope="col">先試哪個工具</th></tr>
</thead>
<tbody>
<tr><th scope="row">Anthropic 帳號或 API</th><td><a href="https://code.claude.com/docs/en/quickstart">Claude Code</a><br>先看哪些操作會請你確認。</td></tr>
<tr><th scope="row">ChatGPT 或 OpenAI API</th><td><a href="https://learn.chatgpt.com/docs/codex/cli">Codex CLI</a><br>先確認工作資料夾和沙箱範圍。</td></tr>
<tr><th scope="row">個人 Google 帳號</th><td><a href="https://antigravity.google/product/antigravity-cli">Antigravity CLI</a><br>免費版、Plus、Google AI Pro 和 Ultra 都能選 <a href="https://antigravity.google/docs/models/">Gemini Helium</a>。先試預設的 High。</td></tr>
<tr><th scope="row">已有 Gemini CLI 使用權</th><td><a href="https://geminicli.com/docs/">Gemini CLI</a><br>先確認公司的 Code Assist 授權，或原有的付費 API 金鑰、Vertex AI 設定是否仍可用。</td></tr>
<tr><th scope="row">想自己選模型服務</th><td><a href="https://opencode.ai/docs/">OpenCode</a>、<a href="https://goose-docs.ai/">goose</a>、<a href="https://aider.chat/docs/">Aider</a>、<a href="https://docs.pi.dev/latest">Pi</a><br>先查能用哪些模型，再看檔案權限。</td></tr>
<tr><th scope="row">想轉送請求或在自己電腦跑模型</th><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a> 或 <a href="https://ollama.com/">Ollama</a><br>前者幫你轉送，後者能在本機跑模型。改檔還要搭配助手。</td></tr>
</tbody>
</table>

<small>[Google 帳號適用範圍](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals) · 2026-12-18 UTC · Helium 2026-12-20 UTC</small>

## 📚 必修閱讀

只讀你選的那一項。先找到怎麼登入，再看它改檔前會不會問你。

- [Claude Code 入門](https://code.claude.com/docs/en/quickstart) 和[權限設定](https://code.claude.com/docs/en/permissions)
- [Codex CLI 入門與設定](https://learn.chatgpt.com/docs/codex/cli)
- [Antigravity CLI](https://antigravity.google/product/antigravity-cli) 或 [Gemini CLI 登入方式](https://geminicli.com/docs/get-started/authentication/)與[沙箱設定](https://geminicli.com/docs/cli/sandbox/)
- [OpenCode](https://opencode.ai/docs/) 和 [goose](https://goose-docs.ai/)
- [Aider](https://aider.chat/docs/)、[Hermes Agent](https://hermesagent.com/docs)、[Grok Build](https://github.com/xai-org/grok-build) 和 [Pi](https://docs.pi.dev/latest)
- [OpenRouter 常見問題](https://openrouter.ai/docs/faq) 和 [Ollama](https://ollama.com/)

## 🛠 動手練習

<a id="practice-copy"></a>

**先準備一份練習用的副本。** 開一個空資料夾，新增純文字檔 `meeting-copy.txt`。把這兩行貼進去，存檔。

```text
小安：星期五前交海報草稿。
提醒：星期五 15:00 交稿。
```

**先把助手設成唯讀。** 說「先別改」只是交代任務，工具的權限要另外設。[Pi](https://docs.pi.dev/latest/security) 沒有內建沙箱。如果沒把握能把助手限制在這個資料夾、只讓它讀，就用剛才的聊天方式，自己把答案貼回副本。

確認權限後，在練習資料夾開啟助手，貼上這段。

```text
只讀 meeting-copy.txt
第二行多了什麼？
列出原句和建議改法。
停下來，不要改檔或刪檔。
```

看到它指出 `15:00` 了嗎？打開檔案，兩行都應該還在原位。確認後再做 [CLI-1](#cli-1)。

<a id="cli-1"></a>
<a id="動手練習-cli-1在-demo-repo-內先讀取再做一個可復原的小改動"></a>
### 動手練習 CLI-1：改一行，再還原副本

**成果**　第二行改對了，第一行一字沒動。你還能把副本還原。

滿意剛才的改法嗎？如果工具支援「每次修改前先問我」，切到這個模式，再貼下面這段。預覽裡只有第二行變了，才按同意。若只能開放整個資料夾，保持唯讀，自己改第二行。

```text
只改 meeting-copy.txt
把第二行整行換成下面這句：
星期五前交稿，時間待確認。
列出改動就停，不要傳送。
```

1. **比對差異（diff）**　打開 `meeting-copy.txt`。第一行要跟小安的原話一樣。第二行要保留「星期五前」，把 `15:00` 換成「時間待確認」。
2. **還原副本**　把[原來的兩行](#practice-copy)貼回去並存檔。再打開一次，確認兩行都跟原本一樣。

<details markdown="1">
<summary>已經會用 Git？試著改一行專案說明，再還原</summary>

1. 只用能丟掉的練習專案（demo repo）。確認 Git 已追蹤 `README.md`，而且 `git status --short` 沒有輸出。用 [Aider](https://aider.chat/docs/git.html) 的話，啟動時加 `--no-auto-commits`，避免自動提交。
2. 先讓助手只讀專案，找到測試指令，提議在 `README.md` 補一行說明。找不到指令就停。
3. 核對指令後，只改那一行。不要暫存或提交，也別讓其他工具同時修改檔案。
4. 執行 `git diff -- README.md`。只有這一行改過，而且沒有暫存，才用 `git restore -- README.md` 還原。看到別的改動就停。
5. 再用 `git status --short` 確認沒有輸出。

</details>

**想把這次的寫法留到下次？** 可以直接到 [A2](A2-cli-workflow.md)。下面三題選做。

<a id="cli-2"></a>
### 動手練習 CLI-2：讓專案規則被正確讀到

**成果**　開新對話，不用再交代一次，助手就會標出沒說清楚的時間。

<details markdown="1">
<summary>把這次的做法存成專案規則</summary>

在練習資料夾裡，依工具選一個規則檔。Claude Code 用 `CLAUDE.md`，Codex 用 `AGENTS.md`，Gemini CLI 用 `GEMINI.md`。[OpenCode](https://opencode.ai/docs/instructions/) 預設先讀同一層的 `AGENTS.md`，沒有才讀 `CLAUDE.md`。其他工具請查各自的文件。

把用途、禁止事項、檢查方法和回覆格式寫進去。

```text
幫忙核對交稿提醒。
不要改檔，也不要傳送。
對照原話，檢查日期和時間。
只回一行修正版。
沒寫幾點就寫「時間待確認」。
```

開新對話，貼上[原來的兩行](#practice-copy)，請它核對提醒。看它有沒有照規則回一行，並確認檔案沒變。若沒照做，先查規則檔的位置和工具載入的內容。

</details>

換個助手，核准方式會一樣嗎？把模型能用的工具、規則和權限合在一起，就是它的**執行環境（harness）**。

<a id="cli-3"></a>
### 動手練習 CLI-3：用第二個 harness 重跑同一個請求

**成果**　拿同一份副本試兩個助手，說出它們在哪一步會先問你。

<details markdown="1">
<summary>怎麼比較才看得出差別？</summary>

1. 各準備一份相同的副本，資料夾裡只放副本。先查兩邊的費用和權限。
2. 一次只開一個助手，貼上同一段[唯讀要求](#practice-copy)。記下日期、版本、模型、服務商和登入方式。別記密碼或金鑰。
3. 比一比沙箱範圍、何時要核准、回覆格式和檔案有沒有變。模型不同也會影響答案，別把所有差別都算在工具上。

</details>

<a id="cli-4"></a>
### 動手練習 CLI-4：用假憑證觀察認證失敗

**成果**　讀懂「登入失敗」和「不准改檔」的差別。這題只看範例，不用登入或測試金鑰。

<details markdown="1">
<summary>看四則模擬訊息，找出該檢查哪裡</summary>

- 顯示「尚未登入」就先看帳號。
- 假金鑰 `not-a-real-key` 被拒絕，表示服務商不接受這把金鑰。
- 顯示「找不到模型」就查模型名稱和帳號能用的清單。
- 顯示「不允許寫入」就查資料夾權限和沙箱設定。保留限制，自己改副本。

</details>

## 🎯 精選 Projects

想知道工具能接哪家模型，或怎麼設定權限？從 [CLI 助手指南](../../resources/cli-agents-guide.md)找你選的工具。

星號代表這份教材的推薦度。先看跟你有關的 `⭐⭐⭐⭐⭐` 項目就好。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精選助手與模型工具" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分類</th><th scope="col">Project</th><th scope="col">推薦度</th><th scope="col">適合誰</th><th scope="col">先注意什麼</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方工具</th><td><a href="https://github.com/anthropics/claude-code">claude-code</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>使用 Anthropic 服務</td><td>開啟操作前確認</td></tr>
<tr><td><a href="https://github.com/openai/codex">codex</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>已有 ChatGPT 或 OpenAI API</td><td>查核准方式與沙箱</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli">gemini-cli</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>已有 Gemini CLI 使用權</td><td>先查登入方式與沙箱</td></tr>
<tr><td><a href="https://github.com/xai-org/grok-build">grok-build</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想試試 xAI 的開發工具</td><td>先在練習資料夾試用</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">可換模型服務的助手</th><td><a href="https://github.com/anomalyco/opencode">opencode</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想切換模型服務</td><td>規則檔和權限分開設</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose">goose</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想在終端機和桌面操作</td><td>只開需要的擴充功能</td></tr>
<tr><td><a href="https://github.com/Aider-AI/aider">aider</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>用 Git 比對修改</td><td>預設會自動提交</td></tr>
<tr><td><a href="https://github.com/earendil-works/pi">pi</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想自己加裝擴充功能</td><td>沒有內建沙箱</td></tr>
<tr><td><a href="https://github.com/NousResearch/hermes-agent">hermes-agent</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想在聊天平台使用助手</td><td>逐項檢查工具權限</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">轉送與執行模型</th><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想從同一入口換模型服務</td><td>檔案權限要另外設</td></tr>
<tr><td><a href="https://github.com/ollama/ollama">ollama</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想在電腦上跑模型</td><td>確認選的是本機模型</td></tr>
</tbody>
</table>
</div>

<small>工具與權限查核 · 2026-12-18 UTC</small>

## ✅ 進 A2 前的自我檢查

- [ ] 我能說明為什麼要留下「星期五前」、拿掉 `15:00`。
- [ ] 我知道模型能提出改法，助手需要權限才能改檔。
- [ ] 如果有練習改檔，我確認只有第二行變了，也把它還原了。

下次改提醒，還得重講一次「別猜時間」嗎？到 [A2 把寫法存起來](A2-cli-workflow.md)。也可以回看 [CLI 助手指南](../../resources/cli-agents-guide.md)。

> **安全提醒**　練習資料夾只放範例。密碼、金鑰和登入資料別貼進對話、問題回報或紀錄檔，也別提交到 Git。
