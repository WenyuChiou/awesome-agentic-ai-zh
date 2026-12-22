# B1 — 請助手改一行，改錯了怎麼還原？

<a id="a1--選一個-cli-agent安全地完成第一個小任務"></a>

> **繁體中文** | [简体中文](./A1-cli-intro.zh-Hans.md) | [English](./A1-cli-intro.en.md)

> [← 回主路線 README](../../README.md) · **路線 B · 用 Coding agent 開發** · [下一站：B3](A2-cli-workflow.md)

<!-- freshness: canonical=tracks/cli/A1-cli-intro.md; verified_on=2026-12-18; scope=cli-tools,access,permissions,maintenance; max_age_days=90 -->

小安說海報草稿星期五前交，提醒卻寫成下午三點。你想請助手改掉這個時間，又怕它把別的地方也改了。怎麼辦？

先留著原文，拿一份**副本**試試。已經有慣用的助手，就[直接改副本](#practice-copy)。還在挑工具，可以先看[從哪裡開啟助手](#choose-cli)。

## 📌 學習目標

- 選擇貼上文字，或讓助手讀取副本，並說出原因。
- 分清楚助手是在建議改法，還是真的改了檔案。
- 比對修改前後的兩行字，確認只改了第二行。
- 把副本還原，再打開檢查一次。

<details markdown="1">
<summary>要花多久？用什麼帳號？怎麼收費？</summary>

- 想試終端機？假設目前的資料夾裡有個叫 `practice` 的練習資料夾，輸入 `cd practice` 就能進去。改副本用不到 Git。
- 登入方式和可用額度依工具與帳號而定。一次請求的費用可能隨模型和文字長度改變。整章要花多少，還得看你試了幾次。
- 如果助手和模型都在本機執行，也沒用到其他付費雲端服務，這次練習就不會產生雲端費用。

</details>

<a id="你現在只要做這件事"></a>
<a id="choose-cli"></a>
<a id="依現有條件選入口"></a>
## 你平常在哪裡工作？

先挑一種就好。按用量付費的話，先看價格和剩餘額度。

<img src="../../resources/ui/course/everyday-users.webp" width="28" height="28" alt="" align="middle" /> **聊天 App**　把兩行字貼進對話，自己把改好的句子放回副本。只用手機也能做。

<img src="../../resources/ui/course/developer.webp" width="28" height="28" alt="" align="middle" /> **桌面程式或編輯器**　可以用 [ChatGPT 桌面版](https://learn.chatgpt.com/docs/app)、[Google Antigravity](https://antigravity.google/)，或在 IntelliJ IDEA 裡開啟 [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode?tool=jetbrains)。先只開練習資料夾。

<img src="../../resources/ui/course/terminal.webp" width="28" height="28" alt="" align="middle" /> **終端機**　在視窗裡打指令，就用到了**命令列介面（Command-Line Interface，CLI）**。可以試試 Codex CLI 或 Claude Code。

## 🧩 先認識五個核心詞

助手能寫出正確的句子，為什麼檔案沒變？

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">問題</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">誰負責？</th><td><strong>Coding agent（程式開發代理人）</strong></td><td>會用工具改檔的助手。</td><td>Codex 需要工具和權限才能改檔。</td></tr>
<tr><td><strong>大型語言模型（Large Language Model，LLM）</strong></td><td>看前後文，建議怎麼改。</td><td>小安沒說幾點，模型建議刪掉時間。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">怎麼用模型？</th><td><strong>Provider API</strong> （Application Programming Interface）</td><td>模型供應商提供的應用程式介面，讓助手連上模型服務。</td><td>助手送出通知文字，取回建議。要改檔還得有權限。</td></tr>
<tr><td><strong>Router（路由器）</strong></td><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a> 能把請求轉給不同的模型服務。</td><td>只用一家就能跳過。</td></tr>
<tr><td><strong>Local runtime（本機模型引擎）</strong></td><td><a href="https://github.com/ollama/ollama">Ollama</a> 能在自己的電腦上跑模型。</td><td>仍要貼上文字，或讓助手讀檔。</td></tr>
</tbody>
</table>
</div>

## 📚 必修閱讀

只看你用的那一項。用聊天 App 就看[怎麼核對提醒](../../branches/for-everyday-users.md#reminder-practice)和[行事曆權限](../../branches/for-everyday-users.md#agent-permissions)。要讓助手讀檔，先查它能開哪些資料夾，改檔前會不會問你。

- [Claude Code 入門](https://code.claude.com/docs/en/quickstart) 和[權限設定](https://code.claude.com/docs/en/permissions)
- [Codex CLI 入門與設定](https://learn.chatgpt.com/docs/codex/cli)
- [Antigravity CLI](https://antigravity.google/product/antigravity-cli) 或 [Gemini CLI 登入方式](https://geminicli.com/docs/get-started/authentication/)與[沙箱設定](https://geminicli.com/docs/cli/sandbox/)
- [OpenCode](https://opencode.ai/docs/) 和 [goose](https://goose-docs.ai/)
- [Aider](https://aider.chat/docs/)、[Hermes Agent](https://hermesagent.com/docs)、[Grok Build](https://github.com/xai-org/grok-build) 和 [Pi](https://docs.pi.dev/latest)
- [OpenRouter 常見問題](https://openrouter.ai/docs/faq) 和 [Ollama](https://ollama.com/)

<details markdown="1">
<summary>想用終端機？依帳號挑工具</summary>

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
</details>

## 🛠 動手練習

<a id="practice-copy"></a>

**① 留一份原文。** 第一行是小安的原話。把兩行複製到新筆記，這就是副本。用電腦練習讀檔的話，在空資料夾裡存成 `meeting-copy.txt`。

```text
星期五前交海報草稿。
提醒：星期五 15:00
```

**② 請助手找出問題。** 用聊天 App 就把上面兩行和這句話一起貼上。

```text
用「提醒：」開頭。
照第一行寫清楚
要交什麼、哪天交。
沒說幾點就寫
「時間待確認」。
只回一行，不要寄出，
也不要開行事曆。
```

**如果要讓助手讀檔**，先[設成**唯讀**](#permission-modes)，只准它讀練習資料夾。限制它能碰哪些檔案的環境叫**沙箱（sandbox）**。[Pi](https://docs.pi.dev/latest/security) 沒有內建沙箱。若無法限制範圍，就用上面的聊天方式。光說「先別改」擋不住寫入。

```text
只讀這個檔案：
meeting-copy.txt
第二行多了什麼？
列出原句和建議改法。
不要改檔。
```

<a id="permission-modes"></a>
<details markdown="1">
<summary>用終端機的話，怎麼設成唯讀？怎麼讓它改檔前先問？</summary>

權限在啟動助手時就決定了，所以先切到練習資料夾，再選一行啟動。

| 你想要 | 助手 | 啟動指令 |
|:---|:---|:---|
| 只讀，不改檔 | Claude Code | `claude --permission-mode plan` |
| 只讀，不改檔 | Codex | `codex --sandbox read-only --ask-for-approval never` |
| 改檔前先問你 | Claude Code | `claude --permission-mode manual` |
| 要離開唯讀時先問你，同意一次可能改好幾處 | Codex | `codex --sandbox read-only --ask-for-approval on-request` |

- **Claude Code 新版預設用 `auto`**，改檔時不會每次都問你，所以啟動時要自己指定。開始後也能按 `Shift+Tab` 切換，切完先看畫面上顯示哪個模式。
- **`plan` 會擋下改檔工具**，但它查資料時執行的指令仍可能動到檔案。它拿出計畫問你要不要開始時，選擇繼續規劃。一旦同意就會離開唯讀、開始改檔，這時按 `Shift+Tab` 也算同意。
- **Codex 要超出唯讀範圍時才會問你**，不是每改一行問一次。畫面沒列出要改的內容，就不要同意，自己改副本。

用別的助手，就先查它的官方權限說明。指令查核日 2026-12-22：[Claude Code 權限模式](https://code.claude.com/docs/en/permission-modes)、Codex 0.179.0 的 `codex --help`。

</details>

**設成唯讀，也只用副本練習。** Claude Code 執行的指令仍可能動到檔案，Codex 仍讀得到其他資料夾。一次同意可能包含好幾處修改，先看清楚再按。

小安沒說 `15:00`。確認副本還沒變，再來[改第二行](#cli-1)。

<a id="cli-1"></a>
<a id="動手練習-cli-1在-demo-repo-內先讀取再做一個可復原的小改動"></a>
### 動手練習 CLI-1：改一行，再還原副本

**成果**　只改副本第二行，再把它還原。

**用聊天 App** 就把核對過的提醒貼回副本，只換第二行。例如「提醒：星期五前交海報草稿，時間待確認。」

**想讓助手動手？** 先[讓它改檔前都要問你](#permission-modes)，再貼下面這段。預覽裡只有第二行變了才同意。要是必須開放整個資料夾寫入，就保持唯讀，自己改。

```text
請開啟這份副本：
meeting-copy.txt
只改第二行。
保留「提醒：」開頭。
照第一行寫清楚
要交什麼、哪天交。
沒說幾點就寫
「時間待確認」。
列出改動，不要寄出。
```

1. **比對差異（diff）**　助手說改好了，還是要自己打開副本。第一行要跟原文一樣。第二行保留「星期五前」，把 `15:00` 換成「時間待確認」。
2. **還原副本**　把[原來的兩行](#practice-copy)貼回去。存好再打開，確認兩行都跟原文一樣。

<details markdown="1">
<summary>已經會用 Git？試著改一行專案說明，再還原</summary>

1. 只用能丟掉的練習專案（demo repo）。確認 Git 已追蹤 `README.md`，而且 `git status --short` 沒有輸出。用 [Aider](https://aider.chat/docs/git.html) 的話，啟動時加 `--no-auto-commits`，避免自動提交。
2. 先讓助手只讀專案，找到測試指令，提議在 `README.md` 補一行說明。找不到指令就停。
3. 核對指令後，只改那一行。不要暫存或提交，也別讓其他工具同時修改檔案。
4. 執行 `git diff -- README.md`。只有這一行改過，而且沒有暫存，才用 `git restore -- README.md` 還原。看到別的改動就停。
5. 再用 `git status --short` 確認沒有輸出。

</details>

做到這裡就能[檢查成果](#a1-check)。下面三個問題遇到時再看。

<a id="cli-2"></a>
<a id="動手練習-cli-2讓專案規則被正確讀到"></a>
### CLI-2：下次還要提醒它別猜時間嗎？

**成果**　把「沒說幾點就標待確認」留給下次用。

到 [B3 換兩則通知試試](A2-cli-workflow.md#cli-5)，看助手有沒有讀到規則。

<a id="cli-3"></a>
<a id="動手練習-cli-3用第二個-harness-重跑同一個請求"></a>
### CLI-3：換個助手，它也會先問我嗎？

**成果**　找出助手改檔前會不會先問你。

工具、規則和權限合起來，就是助手的**執行環境（Harness）**。換助手時，先看它能讀哪些檔案、每次改檔前會不會請你確認。看不到修改預覽，就保持唯讀，自己改副本。

想比較兩個助手怎麼讀檔？可以到 [B3 查同一個講義連結](A2-cli-workflow.md#cli-8)。

<a id="cli-4"></a>
<a id="動手練習-cli-4用假憑證觀察認證失敗"></a>
### CLI-4：登入了，怎麼還是不能改檔？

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

<a id="a1-check"></a>

<a id="-進-a2-前的自我檢查"></a>
## ✅ 進 B3 前的自我檢查

- [ ] 我知道誰改了這一行，也知道助手有哪些權限。
- [ ] 我保留了「星期五前」，刪掉了沒人提過的 `15:00`。
- [ ] 我把副本還原了，兩行都跟原文一樣。

接著到 [B3 重複使用規則](A2-cli-workflow.md)。如果想讓助手學你的語氣，試試[用舊提醒當範例](A2-cli-workflow.md#style-practice)。[CLI 助手指南](../../resources/cli-agents-guide.md)可隨時回查。

> **安全提醒**　練習資料夾只放範例。密碼、金鑰和登入資料別貼進對話、問題回報或紀錄檔，也別提交到 Git。
