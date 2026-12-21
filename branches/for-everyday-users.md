# 日常使用者延伸路線（For Everyday Users）

> **繁體中文** | [简体中文](./for-everyday-users.zh-Hans.md) | [English](./for-everyday-users.en.md)

> [← 回主路線](../README.md) · 你可以直接從這個練習開始，不用先學寫程式或讀完其他章節。

<!-- freshness: canonical=branches/for-everyday-users.md; verified_on=2026-08-29; scope=chat-apps,connectors,cli-agents,local-runtimes,privacy,project-status; max_age_days=90 -->

<a id="使用情境生活場景--ai-怎麼幫"></a>
## 📌 這條路幫你做什麼

朋友說「星期五前交海報」，助手卻寫成「星期五下午三點」。多出來的時間是哪裡來的？

[先試一則虛構訊息](#reminder-practice)。這題只寫草稿。別貼真實姓名、密碼、病歷、合約或公司機密。

## 🎯 學習目標

1. 說清楚要做什麼、用哪些資料、怎麼回覆。
2. 按任務選聊天、連接服務、終端機或本機模型。
3. 連帳號、讀檔或跑指令前，先查看權限。
4. 對照原文找出多寫的細節，決定草稿能不能用。

## 🧩 九個核心詞

- **Prompt（提示）**：交給助手的便條。寫下任務、可用資料和想要的結果。
- **Source（來源）**：原始訊息、圖片或資料。用它來核對答案。
- **Private Data（私人資料）**：密碼、證件號碼、公司內部文件或別人的個資。
- **Hallucination（幻覺）**：助手把沒根據的事說得像真的。例如，通知只寫星期五，它卻加了下午三點。
- **Human Review（人工審查）**：你逐項核對草稿，修正後再決定是否採用。
- **App／Connector（服務連接器）**　把訊息貼進聊天 App 就能寫草稿。想讓助手自己去 Gmail 或 Drive 找資料，才需要連接服務。部分產品也把這種連接功能叫 App。能查什麼取決於你的授權。
- 在終端機裡，你可以用文字下指令。這種操作方式叫**命令列介面（Command-Line Interface，CLI）**。能在這裡讀檔、改檔或跑指令的助手叫 **CLI Agent**。先限制讀取範圍、關閉寫入，再看計畫和預計的改動。
- **大型語言模型（Large Language Model，LLM）** 也能直接在你的電腦上執行。表裡的 **Local LLM／Runtime** 分別指本機模型和執行環境。模型負責回答，執行環境是讓它跑起來的軟體。
- **Approval Gate（人工核准關卡）**：寄信、改檔等重要動作前，工具先停下來等你確認。

<!-- connector-safety:start -->
**連接帳號前，先問四件事：**

1. **讀什麼？** 只開放這次任務需要的資料。
2. **送去哪？** 先看哪些服務會收到資料。
3. **能改什麼？** 寄信、改檔或付款前，保留 **Approval Gate**。
4. **怎麼收回？** 找到停止任務、撤銷連接與刪除已存資料的方法。
<!-- connector-safety:end -->

<a id="reminder-practice"></a>
## 🛠 第一個練習：把虛構訊息變成可核對的提醒

打開你常用的 AI 助手，貼上這段**虛構**訊息。先不用連行事曆。

```text
來源訊息：
小安要在星期五前
把海報草稿交給小美。
活動在 9 月 12 日。

請寫一則提醒。
只能使用來源訊息裡的事實。
不要猜，也不要替我傳送。

1. 提醒草稿（Draft）
2. 原文依據
（Facts copied）
3. 待確認
（Needs confirmation）
```

**對照原文。** 小安要在星期五前把海報草稿交給小美。9 月 12 日是活動日。原文沒說幾點交，這一欄要留待確認。

內容正確、沒猜時間，也沒送出，就完成了。想再試一次？把交稿期限「星期五前」改成「下週，日期待定」。提醒裡還有星期五嗎？活動日有沒有跟著變？

想試試十幾封信一起來的情況？[請助手整理報價，再核對週報](../CAPSTONE.md#track-a-project)。

想約時間？[讓助手比對兩人的空檔](#agent-permissions)。想改檔？[到 A1 改一份副本](../tracks/cli/A1-cli-intro.md)。

<a id="起步你應該從哪一層進來"></a>
<a id="給日常使用者的層級建議"></a>
<a id="-按工作選四扇門"></a>

## 🚪 寫草稿、查行事曆、改檔案，各用什麼工具？

**按需要選一種就好。** 寫草稿，用對話框就夠了。想查行程，再讓助手讀取行事曆。

<div class="reader-route-table" role="region" tabindex="0" aria-label="聊天與連接器入口比較">
<table align="center">
  <thead><tr><th>工具</th><th>怎麼用，先注意什麼</th></tr></thead>
  <tbody>
    <tr><td><strong>Chat surface</strong></td><td>在對話框寫信、解釋文章或整理公開資料。貼上前刪掉私人資料，保留原文方便核對。</td></tr>
    <tr><td><strong>App／Connector</strong></td><td>連上郵件、檔案或行事曆，只開放這次要查的資料。改資料或寄信前，讓助手先問你。</td></tr>
  </tbody>
</table>
</div>

<a id="tier-2--cli-agent願意學命令列的進階使用者"></a>
<div class="reader-route-table" role="region" tabindex="0" aria-label="CLI 與本機模型入口比較">
<table align="center">
  <thead><tr><th>工具</th><th>怎麼用，先注意什麼</th></tr></thead>
  <tbody>
    <tr><td><strong>CLI Agent</strong></td><td>在終端機整理一批檔案或接著做幾個步驟。先設成只能讀取練習資料夾。看過指令和預計的改動，再決定要不要執行。</td></tr>
    <tr><td><strong>Local LLM／Runtime</strong></td><td>想離線練習或讓資料留在電腦上，先確認用的是本機模型。雲端模型、網頁搜尋和其他雲端功能仍會連網。</td></tr>
  </tbody>
</table>
</div>

想了解模型怎麼回答？看 [Stage 1](../stages/01-llm-basics.md)。

<a id="agent-permissions"></a>

<a id="-個人-agent先交代目標與邊界"></a>
## <img class="course-symbol" src="../resources/ui/course/everyday-users.webp" width="28" height="28" alt=""> 個人 Agent：先交代目標與邊界

**個人助手（Personal Agent）** 能接手一連串小事。你交代目標，模型幫忙判斷下一步。能查哪些資料、能做哪些動作，取決於產品和授權。

[上次的小安和小美](#reminder-practice)想討論海報。先不要連接帳號，直接貼上虛構的空檔。

```text
週四有空的時間。
小安 14:00–15:00
小美 14:30–16:00
找出兩人都有空的時段，
草擬討論海報的邀請。
約不到就問我。
不要新增行程或寄出。
```

**先核對，再換條件。** 兩人都有空的是 14:30–15:00。把小美的空檔改成 15:30–16:00。這次時間對不上，助手應該問你還有哪天方便。

助手先問了你，也沒擅自改行程？就可以[試試用助手整理報價](../CAPSTONE.md#track-a-project)。

想試著把同一套做法用兩次？只用手機就能[整理兩則通知](../tracks/cli/A2-cli-workflow.md#cli-5)，做到第二則就可以停。

**選做 · 連接自己的行事曆**

要查自己的行事曆？先看[連接器權限](https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt)。只查空檔就只開讀取。做不到時，手動貼上去掉個資的時段。

在工具中設好 **人工核准關卡（Approval Gate）**。寄出、發布、刪檔或付款前都要你確認。只在對話裡說「先問我」擋不住操作。

找不到只讀或核准設定？先別連帳號。把上面兩個人的空檔貼給助手，請它寫一封邀請信，留在對話裡就好。

**Claude Duet** 會在背景接續做事。台灣等支援地區的 Pro、Max、Ultra 和已啟用功能的 Team 可用。撤銷 App 連接後，**記憶不會自動刪除**。先用虛構資料做一次，再決定要連哪些帳號。([資格與資料限制](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))

<small>個人 Agent 產品查核 2026-10-02 UTC，補查 2026-10-16 UTC。連接器權限查核 2026-12-15 UTC。</small>

<a id="learn-from-source"></a>

**想靠助手學新東西？** GitHub 是分享程式和教材的網站。專案的檔案和修改紀錄放在 **儲存庫（Repository，簡稱 Repo）**。

打開 [prompts.chat](https://github.com/f/prompts.chat) 的專案說明（**README**），找到列出 ChatGPT 和 Claude 的那一句。把原句貼在這段話下面。

```text
用這句話考我一題。
等我回答，再引用原句，
指出我說對了哪裡，
還有哪些話缺少根據。
```

例如，原文說提示可以用在不同助手上。它有保證每個助手的答案一樣嗎？沒有。換一份你想學的工具說明，再試一次。

想讓草稿讀起來更像你寫的？[給助手看一段你寫過的文字](../tracks/cli/A2-cli-workflow.md#style-practice)，看看它能不能照你的習慣寫。

<a id="必修閱讀"></a>
## 📖 必修閱讀

依你要做的事，先讀一份。寫草稿看 1 或 2，接服務看 3 或 4，查隱私或本機設定看 5 或 6。

1. [OpenAI — Prompt engineering best practices for ChatGPT](https://help.openai.com/en/articles/10032626-how-do-i-prompt-chatgpt-effectively)：學會把要求與 context 說清楚。
2. [Anthropic — Get started with Claude](https://support.claude.com/en/articles/8114491-get-started-with-claude)：用一般對話方式開始，再逐步補充限制。
3. [OpenAI — Apps in ChatGPT](https://help.openai.com/en/articles/11487775-connectors-in)：Apps 的能力會因方案、地區、workspace 與管理員設定而不同。
4. [Anthropic — When to use desktop and web connectors](https://support.claude.com/en/articles/11725091-when-to-use-desktop-and-web-connectors)：分清 remote connector 與本機 desktop extension。
5. [Google — Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961?hl=en)：連接資料前先看 activity、人工審查與第三方政策。
6. [Ollama — FAQ](https://docs.ollama.com/faq)：分清本機執行、cloud model、web search 與 `local-only` 設定。

想系統學 Prompt、zero-shot、one-shot、few-shot 與查證方法，再進 [Stage 2 — Prompt Engineering](../stages/02-prompt-engineering.md)。

<a id="-精選-projects"></a>
## ⭐ 精選 Projects 與學習資源

星等是教材的編輯推薦度，依初學者價值、文件與安全限制評估。三星是可互相比較的選讀範例。評分依官方文件的教學價值，產品未實測。其他資源查核於 `2026-08-29 UTC`，個人 Agent 最初複核於 `2026-10-16 UTC`。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="資源表（分類、用途與限制）">
<table align="center">
  <thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">聊天介面</th><td><div data-field="entry"><strong><a href="https://claude.ai">Claude</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">雲端 Chat surface</div><div data-field="use">閱讀、寫作與反覆討論</div></td><td><div data-field="status">正式可用；商業雲端服務</div><div data-field="limits">功能依方案與地區；重要內容仍要對照 Source</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://chatgpt.com">ChatGPT</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">雲端 Chat surface</div><div data-field="use">一般問答、語音與多種工作入口</div></td><td><div data-field="status">正式可用；商業雲端服務</div><div data-field="limits">仍會出錯；高影響結果要 Human Review</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://gemini.google.com">Gemini</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">Google 的雲端 Chat surface</div><div data-field="use">問答與符合資格的 Google 服務連接</div></td><td><div data-field="status">正式可用；商業雲端服務</div><div data-field="limits">先看 activity 與人工審查設定，不放機密資料</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://perplexity.ai">Perplexity</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">帶來源入口的雲端搜尋助手</div><div data-field="use">找候選來源與建立查證起點</div></td><td><div data-field="status">正式可用；商業雲端服務</div><div data-field="limits">引用不等於內容正確；要逐一打開來源</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="8" align="center" valign="middle" width="80">個人 Agent</th><td><div data-field="entry"><strong><a href="https://learn.chatgpt.com/docs/dots">OpenAI dots</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">個人 Agent 產品／官方文件</div><div data-field="use">適合誰：想學持續任務與核准邊界的日常使用者。教什麼：先用虛構資料學目標、工具與核准邊界。</div></td><td><div data-field="status">依方案開放，部分逐步開放；商業雲端服務</div><div data-field="limits">依方案、年齡、地區與管理員設定；帳號可能尚未開放</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://support.claude.com/en/articles/17631495-get-started-with-claude-duet">Claude Duet</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">個人 Agent 產品／官方文件</div><div data-field="use">適合誰：比較持續任務的日常使用者。教什麼：先限制資料，再核准對外動作。</div></td><td><div data-field="status">台灣等支援地區可用。Pro、Max、Ultra、Team · 商業雲端服務</div><div data-field="limits">Team 須啟用。Enterprise 可申請私測。解除連接後，記憶不會自動刪除</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/"><img class="aaz-brand-icon" src="../resources/ui/brands/muse.webp" alt='' width="24" height="24" /> Meta Muse</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">個人 Agent 產品／官方介紹</div><div data-field="use">適合誰：想練跨 App 草擬的日常使用者與小商家。教什麼：學跨 App 草擬與行動前人工批准。</div></td><td><div data-field="status">限區可用 · 包含台灣 · 商業雲端服務</div><div data-field="limits">能連接哪些服務依地區和帳號而定。重要對外動作須經批准</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://docs.x.ai/grok-bot/overview"><img class="aaz-brand-icon" src="../resources/ui/brands/grok-bot.png" alt='' width="24" height="24" /> Grok Bot</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">個人 Agent 產品／官方文件</div><div data-field="use">適合誰：想比較持續任務與共用資料的日常使用者。教什麼：學持續任務與共用電腦的資料邊界。</div></td><td><div data-field="status">Grok Bot 1.0 · 依方案開放 · 商業雲端服務</div><div data-field="limits">同帳號的 Bots 共用檔案與登入。共用前先查看權限</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://instinct.com/">Instinct</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">訊息／通話式個人代理</div><div data-field="use">適合誰：比較生活任務委派的使用者。教什麼：模型訓練與授權範圍。</div></td><td><div data-field="status">商業服務；資格須查帳號</div><div data-field="limits">18 歲以上；訓練退出有例外</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://tab.bot/">Tab</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">訊息式個人代理</div><div data-field="use">適合誰：比較跨工具委派的使用者。教什麼：候補、付款核准與帳密隔離。</div></td><td><div data-field="status">Private beta；商業服務</div><div data-field="limits">候補不保證開放；付款限部分測試使用者</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://www.tomo.ai/about">Tomo</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">Mapo Labs 個人 AI</div><div data-field="use">適合誰：追蹤目標與日常安排的使用者。教什麼：長期情境與群聊資料邊界。</div></td><td><div data-field="status">付費方案；商業服務</div><div data-field="limits">授權人員可能審閱對話；群聊涉及他人資料</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://poke.com/">Poke</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">新創出身的訊息式個人代理</div><div data-field="use">適合誰：比較郵件與行事曆自動化的使用者。教什麼：主動提醒、方案及產品歸屬變化。</div></td><td><div data-field="status">免費／付費方案；已加入 Cognition</div><div data-field="limits">核對用量與額外費用；檢查 Maximum Privacy</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">官方入門與安全指南</th><td><div data-field="entry"><strong><a href="https://help.openai.com/en/articles/10032626-how-do-i-prompt-chatgpt-effectively">OpenAI Prompt Guide</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">ChatGPT 官方指引</div><div data-field="use">學清楚、具體與逐步改寫 Prompt</div></td><td><div data-field="status">現行；官方指引</div><div data-field="limits">好 Prompt 不能保證正確，仍要查證</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://support.claude.com/en/articles/8114491-get-started-with-claude">Claude Get Started</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Claude 官方入門</div><div data-field="use">第一次聊天與基本操作</div></td><td><div data-field="status">現行；官方指引</div><div data-field="limits">方案有使用限制；不要假設所有功能都可用</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://help.openai.com/en/articles/11487775-connectors-in">Apps in ChatGPT</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">App／Connector 官方說明</div><div data-field="use">了解搜尋、同步與外部 action</div></td><td><div data-field="status">商業；商業雲端服務</div><div data-field="limits">能力與權限不同；高影響 action 保留人工確認</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://support.google.com/gemini/answer/13594961?hl=en">Gemini Privacy Hub</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Gemini 官方隱私指引</div><div data-field="use">連接 Google 或第三方資料前檢查設定</div></td><td><div data-field="status">現行；官方隱私指引</div><div data-field="limits">可能處理敏感內容；不要連接不願交給 reviewer 的機密資料</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">CLI Agent</th><td><div data-field="entry"><strong><a href="https://github.com/anthropics/claude-code">Claude Code</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Anthropic CLI Agent</div><div data-field="use">在指定工作區讀檔、改檔與執行任務</div></td><td><div data-field="status">活躍；商業服務；repo 未標示標準開源授權</div><div data-field="limits">先設定 permission，批准前先看 command／diff</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/openai/codex">Codex</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">OpenAI coding agent</div><div data-field="use">app／CLI／IDE／cloud 工作</div></td><td><div data-field="status">活躍；repo 程式碼為 Apache-2.0，app／cloud 依服務條款</div><div data-field="limits">用 approval 限制寫檔、命令與外部 action</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/anomalyco/opencode">OpenCode</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">可連多種 provider 的 coding agent／harness</div><div data-field="use">在終端機或 desktop 使用模型做多步驟任務</div></td><td><div data-field="status">活躍；MIT</div><div data-field="limits">provider 仍需帳號／API key；用 permission 與 AGENTS.md 限定範圍</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/google-gemini/gemini-cli">Gemini CLI</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">Google CLI Agent</div><div data-field="use">在終端機使用 Gemini 與工具</div></td><td><div data-field="status">活躍；Apache-2.0</div><div data-field="limits">修改前看 diff／command；sandbox 只能降低風險</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Local LLM Runtime</th><td><div data-field="entry"><strong><a href="https://github.com/ollama/ollama">Ollama</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">本地模型執行環境</div><div data-field="use">下載並在自己的電腦執行模型</div></td><td><div data-field="status">活躍；MIT</div><div data-field="limits">確認使用 local model；cloud model 與 web search 不是本機推論</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://lmstudio.ai/">LM Studio</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">圖形化本地模型執行環境</div><div data-field="use">用桌面介面載入已下載模型</div></td><td><div data-field="status">商業；商業桌面應用程式</div><div data-field="limits">本地功能可離線；cloud models、搜尋等雲端功能仍會連網</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" width="80">Prompt 素材</th><td><div data-field="entry"><strong><a href="https://github.com/f/prompts.chat">prompts.chat</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">社群 Prompt 範例庫</div><div data-field="use">找句型，再改成自己的任務</div></td><td><div data-field="status">活躍；MIT／CC0</div><div data-field="limits">範例品質不一；不要直接貼 Private Data</div></td></tr>
  </tbody>
</table>
</div>

選讀 · [QwenPaw](https://github.com/agentscope-ai/QwenPaw) ⭐⭐⭐（Apache-2.0）可把個人 Agent 跑在自己的電腦或主機上。用虛構的三筆待辦比一比：同樣請它每天整理一份摘要，用本機模型時，哪些資料留在電腦裡？改用雲端模型或連接聊天 App 時，資料會送去哪裡？ <small>授權查核 · 2026-12-11 UTC</small>

<details markdown="1">
<summary>🔐 帳號、資料、權限與費用</summary>

- App／Connector 是否出現，會受**方案、地區、workspace**、裝置與管理員設定影響。沒有看到功能，不代表你操作錯了。
- 連接前先問：它會讀什麼？會把什麼送給哪個服務？能不能寫回？怎麼撤銷？
- 搜尋和草擬通常是低影響動作；寄信、改行事曆、刪檔或購買是寫入動作，必須保留 Approval Gate 與人工確認。
- 雲端產品的免費額度、訂閱與 API 費用會變；操作前直接看產品目前顯示的方案，不在教材保存固定價格。
- 不確定能不能上傳時，先不要上傳。公開可讀也不等於你有權把別人的內容交給第三方服務處理。

個人 Agent 產品細節（2026-10-16 UTC；文件查核，未實測）：

- [Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) 在自己的雲端電腦工作，沿用 Claude 的記憶、Skills 和連接器，也計入方案用量。台灣等支援地區已免候補。檢查它準備對外寄出的內容，再決定是否批准。([開放公告](https://claude.com/changelog/claude-duet-out-of-research-preview))

- [OpenAI dots](https://learn.chatgpt.com/docs/dots) 是能在背景繼續做事的雲端助手。先用虛構資料試一項任務，查看它做了什麼，再決定是否讓它接觸私人資料。Pro 100、Pro 200、Pro 500 適用於支援地區的 18 歲以上使用者，包含歐洲經濟區、英國與瑞士。Plus 正向同樣符合年齡和地區資格的帳號逐步開放。工作區另有方案和管理員設定。 可用性查核：2026-12-03 UTC。
- [Meta Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) 可跨 App 工作。台灣於 **2026-12-10** 上線，香港、南韓、紐西蘭和歐盟也在支援名單。可先請它整理三家餐廳，再由你確認是否訂位。Meta 說明發布、傳送與花費前須請你批准。Muse 是個人 Agent，Muse Spark 是模型，Muse Code 是在終端機工作的程式開發 Agent。([支援市場及商務連接器](https://www.facebook.com/business/news/more-ways-to-grow-your-small-business-with-muse))
- [Grok Bot](https://docs.x.ai/grok-bot/overview) 能在雲端電腦用瀏覽器、檔案與終端機工作。同帳號的 Bots 共用檔案、瀏覽器工作階段與 App 登入。[Grok Bot 1.0](https://grok.com/news/grok-bot-1-0) 的 Team、Enterprise 可在 Slack 或 Microsoft Teams 共用 Bot。The X Subscription 的 Premium、Super 和 Ultra 包含 Grok Bot，Grok、Grok Bot 和 Grok Build 共用每週用量。要寫程式可另看 [Grok Build](https://docs.x.ai/build/overview)。([方案文件](https://docs.grok.com/x-subscription/grok-bot))

<small>Claude Duet、Meta Muse、Grok Bot 查核日期 · 2026-12-11 UTC</small>
- [Instinct](https://instinct.com/)（Spear Street Technology）：透過文字或通話交代生活任務，官方展示購物與訂票等用途。[條款](https://instinct.com/terms)要求年滿 18 歲；公開入口未列完整價格與地區資格，應以帳號當下資訊為準。[隱私政策](https://instinct.com/privacy-policy)允許部分資料用於模型訓練，提供退出設定但有例外；不要假設每個對外動作都會自動停下來確認。
- [Tab](https://tab.bot/)（Terrasoft）：在訊息裡委派工作，保留前次情境，使用自己的電腦、瀏覽器與已連接帳號，也能代打電話。[目前為 private beta](https://tab.bot/terms)，候補不保證開放時間、價格或功能；付款功能只限部分測試使用者。[官方安全說明](https://tab.bot/security)要求付款綁定具體交易與批准，密碼及卡號走獨立流程，不貼在訊息裡。
- [Tomo](https://www.tomo.ai/about)（Mapo Labs）：小團隊的個人 AI，記住對話情境、主動提醒，並連接郵件與行事曆，適合比較目標追蹤及日常安排。提供付費方案，價格與訊息額度可能因使用者而異。[隱私政策](https://www.tomo.ai/privacy)說明授權人員可能審閱對話；加入群聊也會處理其他參與者的資料，先確認分享範圍。
- [Poke](https://poke.com/)（The Interaction Company，已[加入 Cognition](https://cognition.com/blog/interaction)）：在訊息介面使用個人情境、連接服務與主動提醒，可處理郵件、行事曆及自動化。[方案](https://poke.com/pricing)有免費與付費層級，用量限制與額外費用要另查。[隱私政策](https://poke.com/privacy)提供 Maximum Privacy 的模型訓練排除設定；先看設定再連接私人帳號。

</details>

<details markdown="1">
<summary>🧪 CLI Agent 與本地模型進階步驟</summary>

CLI Agent 的安全起手式：

1. 在練習資料夾放幾份可還原的虛構檔案。
2. 先用工具設定權限，只能讀取這個資料夾，關閉寫入。做不到就停在這裡，改用聊天視窗手動貼上虛構內容。
3. 請助手列出打算修改的檔案和改法，先預演（dry-run）。
4. 自己核對指令（command）和修改前後的差異（diff），確認後才批准這一步，只開放需要的權限。
5. 執行後自己再檢查一次。練習時別讓助手寄信、刪檔、付款、推送（push）或部署（deploy）。

官方邊界：

- [Gemini CLI tools](https://geminicli.com/docs/reference/tools/) 會在修改工具前顯示 action；[sandbox 文件](https://geminicli.com/docs/cli/sandbox/) 也提醒 sandbox 不是零風險保證。
- [OpenCode permissions](https://opencode.ai/docs/agents/) 可對 edit、bash 與外部資料夾設定 ask／allow／deny；[provider 文件](https://opencode.ai/docs/providers/) 顯示模型連線仍需要對應帳號、OAuth、API key 或環境設定。
- Ollama 可以啟用 [cloud models](https://docs.ollama.com/cloud)。只要純本機模式時，依 FAQ 設定 `disable_ollama_cloud` 或 `OLLAMA_NO_CLOUD=1`。
- LM Studio 的[離線說明](https://lmstudio.ai/docs/app/offline)指出，已下載模型、chat、文件與 local server 可以離線使用；[隱私說明](https://lmstudio.ai/app-privacy)區分本地處理與 cloud models／web search。

</details>

<a id="可以建的流程按使用頻率"></a>
<details markdown="1">
<summary>🧰 更多流程、替代方案與疑難排解</summary>

可以慢慢加入的低風險流程：

- **語言練習**：請 AI 扮演對話伙伴；每次只糾正兩個錯誤，最後由你核對教材。
- **週記草稿**：只用你願意放進工具的筆記；先列事實，再寫摘要。
- **公開文章摘要**：附上原文，要求每個重點指出 Source 段落；自己打開原文檢查。
- **虛構檔案整理**　先把工具設成只能讀取練習資料夾，再預覽新檔名。自己核對後，才批准這次改名。

常見問題：

- 回答猜了不存在的資料：縮短任務，明寫「不知道就放進 Needs confirmation」。
- Connector 找不到資料：先檢查原服務權限、方案、workspace 管理員與支援 surface。
- 本地模型很慢：先換較小模型；不要把「跑得動」誤當成「回答一定正確」。
- 不知道用哪個工具？先用對話框（Chat surface）做第一題。需要讀取行事曆、改檔案或離線使用時，再回來看比較表。

</details>

<a id="社群備註"></a>
## ✅ 完成檢查與下一站

- [ ] 我知道何時用聊天、連接器、命令列助手或本機模型。
- [ ] 我能分清交稿日和活動日，也知道原文沒寫幾點交。
- [ ] 我知道哪些私人資料不能貼。
- [ ] 會改動資料或執行指令時，我知道怎麼要求人工核准。
- [ ] 我能分清助手產品和模型，也知道要查哪些存取權限。

- 想把 Prompt 寫得更清楚：進 [Stage 2](../stages/02-prompt-engineering.md)。
- 想用終端機改一行再還原？進 [Track A1](../tracks/cli/A1-cli-intro.md)。
- 想分清 App、Connector、MCP 與自動化：進 [知識工作者路線](./for-knowledge-worker.md)。
- 想協助改善這條路：看 [CONTRIBUTING.md](../CONTRIBUTING.md)。
