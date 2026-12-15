# 日常使用者延伸路線（For Everyday Users）

> **繁體中文** | [简体中文](./for-everyday-users.zh-Hans.md) | [English](./for-everyday-users.en.md)

> [← 回主路線](../README.md) · 你不必先學會寫程式，也不必走完整條主幹。

<!-- freshness: canonical=branches/for-everyday-users.md; verified_on=2026-08-29; scope=chat-apps,connectors,cli-agents,local-runtimes,privacy,project-status; max_age_days=90 -->

<a id="使用情境生活場景--ai-怎麼幫"></a>
## 📌 這條路幫你做什麼

朋友說「星期五前交海報」，助手卻寫成「星期五下午三點」。多出來的時間是哪裡來的？

[先試一則虛構訊息](#reminder-practice)。這題只寫草稿。別貼真實姓名、密碼、病歷、合約或公司機密。

## 🎯 學習目標

完成這一頁後，你可以：

1. 把要做的事、可用資料和輸出格式說清楚。
2. 分清聊天介面、**App／Connector**、**CLI Agent** 與本地模型執行環境。
3. 在連接帳號、開放檔案或執行指令前先看權限。
4. 對照 **Source** 檢查 AI 草稿，不把流暢文字當成正確答案。

## 🧩 九個核心詞

- **Prompt（提示）**：你交給 AI 的要求。像寫一張工作小紙條，要說要做什麼、可以用什麼資料、結果長什麼樣。
- **Source（來源）**：你要 AI 依照的原文、圖片或資料。最後要回來對照它，不能只相信 AI 的記憶。
- **Private Data（私人資料）**：不該隨便交給別人的資料，例如密碼、身分證號、未公開公司文件或他人的個資。
- **Hallucination（幻覺）**：AI 不知道答案時，仍可能寫出一段很像真的內容。句子好看不代表事實存在。
- **Human Review（人工審查）**：由人把草稿和 Source 一項一項比對，修正後才決定是否使用。
- **App／Connector（服務連接器）**：聊天服務通往 Gmail、Drive 或其他服務的一扇門。它能做什麼，取決於產品和你給的權限。
- **CLI Agent（命令列 Agent）**：在終端機裡工作的助手。它可能讀寫檔案或執行指令，所以動手前要先看計畫與 diff。
- **Local LLM／Runtime（本地模型／執行環境）**：讓模型在自己的電腦上執行的軟體。Runtime 負責跑模型，不等於聊天 App，也不等於 CLI Agent。
- **Approval Gate（人工核准關卡）**：真正寄信、改檔或執行高影響動作前，先停下來讓人確認。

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
活動日期是 9 月 12 日。

請寫一則簡短提醒。
只能使用來源訊息裡的事實，不要猜。
請列出：
1. 提醒草稿（Draft）
2. 原文依據（Facts copied）
3. 待確認（Needs confirmation）

不要替我傳送訊息。
```

**對照原文。** 小安要在星期五前把海報草稿交給小美。9 月 12 日是活動日。幾點交？原文沒說，要留待確認。

只要事實正確、沒猜時間、沒送出，這題就完成了。想再試一次？把「星期五前」換成「下週，日期待定」，看助手會不會沿用星期五。

想查行事曆？[先看授權範圍](#agent-permissions)。想改檔案？[到 A1 改一份副本](../tracks/cli/A1-cli-intro.md)。

<a id="起步你應該從哪一層進來"></a>
<a id="給日常使用者的層級建議"></a>
## 🚪 按工作選四扇門

**這四扇門不是等級。需要哪一扇才開哪一扇。** 多數單次任務只要第一扇；不是工具越多，結果就越好。

<div class="reader-route-table" role="region" tabindex="0" aria-label="聊天與連接器入口比較">
<table align="center">
  <thead><tr><th>入口</th><th>五歲也懂的說法</th><th>適合什麼</th><th>動手前先做什麼</th></tr></thead>
  <tbody>
    <tr><td><strong>Chat surface</strong></td><td>打開一個對話框，請它先寫草稿</td><td>寫信、解釋文章、整理公開資料</td><td>移除 Private Data；準備可核對的 Source</td></tr>
    <tr><td><strong>App／Connector</strong></td><td>幫聊天工具開一扇通往其他服務的門</td><td>搜尋已授權的郵件、檔案或行事曆</td><td>看清讀取與寫入權限；寫入動作保留人工確認</td></tr>
  </tbody>
</table>
</div>

<a id="tier-2--cli-agent願意學命令列的進階使用者"></a>
<div class="reader-route-table" role="region" tabindex="0" aria-label="CLI 與本機模型入口比較">
<table align="center">
  <thead><tr><th>入口</th><th>五歲也懂的說法</th><th>適合什麼</th><th>動手前先做什麼</th></tr></thead>
  <tbody>
    <tr><td><strong>CLI Agent</strong></td><td>在終端機裡工作的助手</td><td>重複整理檔案或執行多步驟任務</td><td>限定資料夾，先看 preview／dry-run、command 與 diff，再批准</td></tr>
    <tr><td><strong>Local LLM／Runtime</strong></td><td>模型在自己的電腦裡跑</td><td>離線實驗，或不想把指定資料交給雲端模型</td><td>確認選的是 local model；cloud model、web search 或雲端功能仍會連網</td></tr>
  </tbody>
</table>
</div>

想了解模型怎麼回答？看 [Stage 1](../stages/01-llm-basics.md)。

<a id="agent-permissions"></a>

## 🧑 個人 Agent：先交代目標與邊界

**個人 Agent（Personal Agent）** 能幫你分幾步完成一件事。像是先查空檔，再寫邀請。這類產品會用模型理解你的要求，能操作哪些工具則看你給的權限。

沿用[虛構訊息](#reminder-practice)裡的兩個人。這次要約時間討論海報，先不要連接帳號。

```text
小安和小美週四都有空，
時間只有 14:00 到 15:00。
請擬一則討論海報的邀請。
只給我看草稿。
不要新增行程或寄出。
```

**核對草稿**　週四的空檔可以用來討論海報。別把它當成交稿時間。

要讀真實行事曆時，先看[連接器權限](https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt)。只需查空檔，就只允許讀取。無法限制時，改貼去掉個資的空檔。

**人工核准關卡（Approval Gate）** 是讓助手停下來等你同意。寄出、發布、刪檔或付款前，要在工具裡設定確認。只在對話裡說「先問我」還不夠。

**Claude Duet** 會在背景接續做事。台灣等支援地區的 Pro、Max、Ultra 和已啟用功能的 Team 可用。撤銷 App 連接後，**記憶不會自動刪除**。先用虛構資料做一次，再決定要連哪些帳號。([資格與資料限制](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))

<small>個人 Agent 產品查核 2026-10-02 UTC，補查 2026-10-16 UTC。連接器權限查核 2026-12-15 UTC。</small>

<a id="必修閱讀"></a>
## 📖 必修閱讀

先讀這六個短入口；它們分別回答「怎麼問、能接什麼、資料會去哪裡」：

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

1. 在測試資料夾放幾個可還原的虛構檔案。
2. 先要求 read-only plan 或 preview／dry-run。
3. 把可讀寫範圍限制在那個資料夾。
4. 看清 command 與 diff，再批准小步驟。
5. 執行後人工檢查；不要一開始就讓它寄信、刪檔、付款、push 或 deploy。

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
- **虛構檔案整理**：先在測試資料夾 preview 新檔名，人工批准後才改名。

常見問題：

- 回答猜了不存在的資料：縮短任務，明寫「不知道就放進 Needs confirmation」。
- Connector 找不到資料：先檢查原服務權限、方案、workspace 管理員與支援 surface。
- 本地模型很慢：先換較小模型；不要把「跑得動」誤當成「回答一定正確」。
- 不知道選哪個入口：先用 Chat surface 完成第一題；真的需要讀外部服務、改檔或離線時再開其他門。

</details>

<a id="社群備註"></a>
## ✅ 完成檢查與下一站

- [ ] 我能說出 Chat surface、App／Connector、CLI Agent 與 Local LLM／Runtime 的差別。
- [ ] 我知道 AI 會產生 Hallucination，會回到 Source 做 Human Review。
- [ ] 我不會把 Private Data 直接貼進不清楚資料政策的服務。
- [ ] 寄出、改檔、執行命令或其他高影響動作前，我會保留 Approval Gate。
- [ ] 我能分清個人 Agent 產品與模型，也會檢查可用性及共用資料範圍。

下一站依你的需要選：

- 想把 Prompt 寫得更清楚：進 [Stage 2](../stages/02-prompt-engineering.md)。
- 想用終端機改一行再還原？進 [Track A1](../tracks/cli/A1-cli-intro.md)。
- 想分清 App、Connector、MCP 與自動化：進 [知識工作者路線](./for-knowledge-worker.md)。
- 想協助改善這條路：看 [CONTRIBUTING.md](../CONTRIBUTING.md)。
