# 知識工作者延伸路線（For Knowledge Workers）

> **繁體中文** | [简体中文](./for-knowledge-worker.zh-Hans.md) | [English](./for-knowledge-worker.en.md)

<!-- freshness: canonical=branches/for-knowledge-worker.md; verified_on=2026-12-22; scope=apps,connectors,mcp,workflow-automation,permissions,project-status; max_age_days=90 -->

> [← 回主路線](../README.md) · 第一次用助手，也可以直接試下面的會議紀錄練習。先試做一次，經常要做的事再考慮接工具。

<a id="使用情境辦公場景--ai-怎麼幫"></a>
## 📌 這條路幫你做什麼

會議上說，星期五要發布說明頁。那小林整理的常見問題，也要在星期五前交嗎？請助手列出待辦事項，再回頭看看原話。換成真正的會議紀錄前，先確認你有權把內容交給這個工具。

你也可以用同樣的方法整理電子郵件、週報、產品需求、研究摘要和**知識庫**。

<a id="choose-your-route"></a>
### 接下來走哪一條？

先做這一頁的第一個練習。想再往下學，照你要做的事挑一條。

<div class="reader-table-picker" align="center" markdown="1">

| 你想做的事 | 走哪一條 | 從這裡開始 |
|:---|:---|:---|
| 整理會議紀錄、信件和週報 | **路線 A** | [A1 交代事情](../tracks/personal/A1-read-messages.md) |
| 連上行事曆或雲端硬碟 | **路線 A** | [A2 連接與權限](../tracks/personal/A2-check-calendar.md) |
| 每週都做的事，串成一套流程 | **路線 A** | [A3 做成 Skill](../tracks/personal/A3-save-the-method.md)，再到 [A4 串成流程](../tracks/personal/A4-every-sunday.md) |
| 一次改很多份檔案，或改小工具 | **路線 B** | [B1 想清楚](../tracks/cli/A1-cli-intro.md) |
| 做一個同事也能用的工具 | **路線 C** | [C1 工具與迴圈](../stages/03-tool-use-and-hello-agent.md) |

</div>

第一次用 AI 助手？讀完 [Stage 0](../stages/00-foundations.md)，就能先試路線 A。走路線 B、C，建議先讀完[共用基礎 Stage 0–3](../README.md#共用基礎stage-03)，約一週。

## 🎯 學習目標

完成後，你可以：

1. 從原文找出決定、負責人、期限與證據，不讓 AI 猜空白。
2. 分清一次性聊天、**App／Connector**、**MCP Server** 與工作流自動化。
3. 先檢查資料與權限，再讓工具讀取或修改公司系統。
4. 讓會寄信、改資料或建立任務的流程先停在人工核准關卡。

## 🧩 九個核心詞

- **Source（來源）**：原始 Email、逐字稿、文件或資料列。AI 的答案要能指回它。
- **Action Item（待辦事項）**：有人要完成的一件事；至少要寫清楚做什麼、誰負責、何時完成。
- **Knowledge Base（知識庫）**：把可重用資料放在固定地方，讓人和工具之後找得到。
- **Private Data（私人資料）**：公司內部、客戶、員工或個人資料。沒有政策與權限前，不要交給新工具。
- **Human Review（人工審查）**：人要對照 Source，檢查內容、語氣、收件人和缺漏，再決定能不能使用。
- **App／Connector（服務內連接器）**：AI 服務裡連到 Gmail、Drive、Slack 等來源的橋。ChatGPT 已把 Connector 改稱 App；別家仍可能使用 Connector。
- **MCP Server（MCP 伺服器）**：照 MCP 這套共用規格做好的小程式。支援 MCP 的助手接上它，就能拿資料或用工具。它不是 ChatGPT App，也不代表公司已核准。
- **Workflow Automation（工作流自動化）**：條件一出現，系統就自動做事。例如有人送出表單，系統就新增一筆待辦。「有人送出表單」是觸發條件（trigger），「新增待辦」是要做的事（action）。
- **Approval Gate（人工核准關卡）**：流程先停下來，等人確認後才寄信、貼文、改資料或刪除內容。

**這三個名稱不能互換。** App／Connector 是 AI 服務裡的橋。MCP Server 是另外接上的小程式。Workflow Automation 是條件一出現就自己跑的流程。同一個產品可能三種都有。

<a id="first-exercise"></a>
<a id="-第一個練習把會議紀錄變成可核對的行動表"></a>
## 🛠 第一個練習：把會議紀錄整理成待辦清單

下面是**虛構**（fictional）的會議紀錄。直接複製到聊天工具就好，別貼私人資料（Private Data）。

```text
只根據下面的會議紀錄，
把決議和待辦整理成表格。
每列都要附一小段原話。

請依序列出六欄。
決議（Decision）
待辦（Action Item）
負責人（Owner）
期限（Due date）
原話（Source sentence）
待確認
（Needs confirmation）

負責人可寫姓名或職稱。
負責人或期限沒寫，
只在缺的欄位填「未知」，
並在 Needs confirmation
填「是」。
不要猜名字或日期。
不要寄出、發到群組
或寫回其他系統。

會議紀錄
團隊決定週五發布說明頁。
小林會整理常見問題。
客服主管要在 9 月 3 日前
確認回覆範本。
要不要寄信給所有客戶，
會後再決定。
```

**你來核對（Human Review）。** 週五要發布的是說明頁。小林的期限應該是「未知」。誰負責發布也沒寫，負責人填「未知」。9 月 3 日前要確認範本的是客服主管。寄不寄信還沒決定。分享前，再查一次有沒有敏感資料、收件人對不對。

<a id="second-exercise"></a>
## 🛠 第二個練習：看懂一張表

主管問：「這三個月，哪個月賣得最好？」表上只有訂單和退貨。先自己猜一個月份，再貼給助手。數字是虛構的，不用連公司帳號。

```text
主管問我：
「這三個月，
哪個月賣得最好？」

只看下面這張表回答。
1. 用三句話說重點。
2. 每一句附上
   用到的數字和算式。
3. 列出這張表
   看不出來的事。
不要猜原因。

月份｜訂單｜退貨
10 月｜200｜10
11 月｜300｜30
12 月｜160｜4
（12 月只算到 15 日）
```

**拿計算機對一次。**

<table align="center">
<thead><tr><th scope="col">月份</th><th scope="col">訂單減退貨</th><th scope="col">退貨占訂單</th><th scope="col">平均一天幾筆</th></tr></thead>
<tbody>
<tr><th scope="row">10 月</th><td>190</td><td>5%</td><td>200 ÷ 31，約 6.5</td></tr>
<tr><th scope="row">11 月</th><td>270</td><td>10%</td><td>300 ÷ 30，等於 10</td></tr>
<tr><th scope="row">12 月</th><td>156</td><td>2.5%</td><td>160 ÷ 15，約 10.7</td></tr>
</tbody>
</table>

**11 月訂單最多，扣掉退貨也是。12 月平均一天最多。** 兩句都對，看你怎麼算「賣得好」。12 月只過了半個月，之後訂單和退貨都還會變。回覆時兩種算法都寫上，再問主管想看哪一種。

**再看它有沒有老實說不知道。** 表上沒有金額，也沒寫為什麼退貨。助手要是說「11 月有促銷，所以賣得好」，那是它猜的，別放進報告。

**換成自己的表格前，先問公司能不能貼給這個工具。** 可以的話，拿掉客戶名字和電話，欄位名稱照原樣貼上。

<a id="層級建議"></a>
## 📚 先選一個入口

<div class="reader-route-table" role="region" tabindex="0" aria-label="知識工作者入口比較">
<table align="center">
<thead>
<tr>
<th scope="col" align="left">你的需求</th>
<th scope="col" align="left">先用什麼</th>
<th scope="col" align="left">何時再升級</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">偶爾整理一份公開或已核准的文字</td>
<td align="left"><strong>一次性聊天</strong></td>
<td align="left">同一件事開始反覆做時</td>
</tr>
<tr>
<td align="left">要從公司 Gmail、Drive、Slack 或 Microsoft 365 找來源</td>
<td align="left">組織核准的 <strong>App／Connector</strong></td>
<td align="left">現成連接器做不到，且管理員同意自訂連線時</td>
</tr>
<tr>
<td align="left">每次有新 Email／表單就要跑相同步驟</td>
<td align="left"><strong>Workflow Automation</strong></td>
<td align="left">先用測試資料跑通，再加入人工核准關卡</td>
</tr>
</tbody>
</table>
</div>

不要因為看見 MCP 就先裝 MCP。先問：「現有服務內的 App／Connector 能不能安全完成？」只有需要自訂工具，或要換助手也能用時，才走路線 B，在 [B3](../stages/05-claude-code-ecosystem.md) 練習接 MCP。

<a id="閱讀"></a>
## 📖 必修閱讀

1. [OpenAI — Connected apps in ChatGPT](https://help.openai.com/en/articles/11487775-connectors-in)：認識 App 能搜尋、同步與執行哪些動作，以及方案、地區與管理員限制。
2. [Anthropic — Skills、Connectors 與 Plugins 統一目錄](https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory)：先分清三種東西，不把安裝視為安全核准。
3. [Google — 工作／學校帳號的 Gemini Connected Apps](https://support.google.com/gemini/answer/14959807?co=GENIE.Platform%3DDesktop)：確認管理員、帳號與 Source 限制，並核對可能過時的回答。
4. [Microsoft — Understand Copilot connectors](https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-connectors)：確認 connector 只會看到使用者原本有權限的內容。
5. [Model Context Protocol — 官方 MCP Registry](https://modelcontextprotocol.io/registry/about)：官方的 MCP Server 目錄，還在預覽（Preview）。上架只核對名稱和基本資料，不代表程式碼通過安全審查。
6. [Zapier — Classic Zaps quick start guide](https://help.zapier.com/hc/en-us/articles/22234847450893-Zap-workflows-quick-start-guide)：用 trigger、action、測試與發布理解自動化的基本形狀。

<a id="精選-projects"></a>
## ⭐ 精選工具、專案與官方入口

星星是這份教材的推薦度，不是 GitHub 上的星數。雲端服務先問管理員；自架工具也要自行處理更新、備份、權限與資料流。

<small>資料查核：2026-12-22 UTC</small>

<a id="工作流工具"></a>
<strong>工作流工具：</strong>只有重複工作才需要；第一版先停在草稿或人工核准關卡。

<a id="知識工作者-skills"></a>
<strong>知識工作者 Skills：</strong>Skill 是可重用做法，不是自動取得公司系統權限。

<a id="知識管理--個人-ai"></a>
<strong>知識管理／個人 AI：</strong>自架不等於資料一定留在本機，還要看模型供應商和 connector 設定。

<a id="對知識工作者有用的-mcp-server"></a>
<strong>MCP Server：</strong>先從官方 Registry 看來源，再檢查程式碼、權限、憑證與會執行的 action。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="資源表（分類、用途與限制）">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">AI 工作空間與組織內 App</th><td><div data-field="entry"><strong><a href="https://help.openai.com/en/articles/11487775-connectors-in">ChatGPT Apps</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">在 ChatGPT 內搜尋來源或執行已允許的動作</div></td><td><div data-field="status">商業；商業雲端服務</div><div data-field="limits">功能依方案、地區與管理員而異；外部動作保留人工確認</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory">Claude directory</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">尋找 Skills、Connectors 與 Plugins</div></td><td><div data-field="status">商業；商業雲端服務</div><div data-field="limits">三者用途不同；組織資料先由管理員核准</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://support.google.com/gemini/answer/14959807?co=GENIE.Platform%3DDesktop">Gemini Connected Apps</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">在 Gemini 使用 Gmail、Drive、Calendar 等工作來源</div></td><td><div data-field="status">商業；商業雲端服務</div><div data-field="limits">可用性依帳號與管理員；回答仍要回到來源核對</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-connectors">Microsoft 365 Copilot connectors</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">搜尋 Microsoft 365 與組織核准的外部內容</div></td><td><div data-field="status">商業；商業雲端服務</div><div data-field="limits">只應看到原本有權限的內容；需授權與管理員設定</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">工作流自動化</th><td><div data-field="entry"><strong><a href="https://github.com/n8n-io/n8n">n8n</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">自架或雲端串接多個服務與 AI 步驟</div></td><td><div data-field="status">活躍；Sustainable Use License</div><div data-field="limits">不是一般 MIT；自架安全、更新、備份與憑證由你負責</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://academy.make.com/courses/FoundationC01?pc=workflow">Make</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">用視覺化 scenario 串接雲端服務</div></td><td><div data-field="status">商業；商業雲端服務</div><div data-field="limits">先用測試資料；執行量、錯誤重跑與費用都要監看</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://learn.microsoft.com/en-us/training/powerplatform/power-automate">Power Automate</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">在 Microsoft 生態建立 trigger 與 action</div></td><td><div data-field="status">商業；商業雲端服務</div><div data-field="limits">方案、connector 與資料政策由組織管理員控制</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://help.zapier.com/hc/en-us/articles/22234847450893-Zap-workflows-quick-start-guide">Zapier</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">快速建立雲端 App 間的重複流程</div></td><td><div data-field="status">商業；商業雲端服務</div><div data-field="limits">發布前逐步測試；寫回 trigger 來源可能造成無限迴圈</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">視覺化 AI builder</th><td><div data-field="entry"><strong><a href="https://github.com/langflow-ai/langflow">Langflow</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">把 AI、資料與工具流程畫成節點</div></td><td><div data-field="status">活躍；MIT</div><div data-field="limits">範例能跑，不代表能正式上線；登入驗證、金鑰保管和監控都要補上</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/langgenius/dify">Dify</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">用介面建立 AI workflow、知識庫與應用</div></td><td><div data-field="status">活躍；修改版 Apache-2.0</div><div data-field="limits">多租戶與移除品牌等情境有額外商用條件</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">知識工作空間</th><td><div data-field="entry"><strong><a href="https://github.com/khoj-ai/khoj">Khoj</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">自架個人知識助理與文件問答</div></td><td><div data-field="status">活躍；AGPL-3.0</div><div data-field="limits">先確認 AGPL 與資料設定；自架後仍要管理模型與備份</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/lobehub/lobehub">LobeHub</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">部署聊天、知識庫與團隊 AI workspace</div></td><td><div data-field="status">活躍；LobeHub Community License</div><div data-field="limits">開發並散布衍生作品前要確認商業授權條件</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/Mintplex-Labs/anything-llm">AnythingLLM</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">自架文件問答、workspace 與 agent</div></td><td><div data-field="status">活躍；MIT</div><div data-field="limits">資料是否外送仍取決於模型供應商、embedder 與 connector 設定</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Skill 與協定入口</th><td><div data-field="entry"><strong><a href="https://github.com/obra/superpowers">superpowers</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">把腦力激盪、規劃與檢查做成可重用 Skill</div></td><td><div data-field="status">活躍；MIT</div><div data-field="limits">範例偏開發流程；它不是公司的人工核准關卡，使用前要改成你的規則</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://modelcontextprotocol.io/registry/about">官方 MCP Registry</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">查公開 MCP Server 登記的名稱、版本和來源</div></td><td><div data-field="status">Preview；官方目錄</div><div data-field="limits">核對過名稱不等於安全；它不是安全審查或推薦榜</div></td></tr>
</tbody>
</table>
</div>

<a id="可以建的流程按使用頻率"></a>
## 🧪 更多辦公用法

**選讀 · Gemini agent for business** 可從 Google Workspace 啟動多步任務。例如，先把 Gmail 裡的待辦整理進 Sheets，再由你核對。2026-12-09 起分批擴大到全球，開放時間依帳號與組織而異。可設定來處理重複任務的 **minis** 仍是預覽（[Google Cloud 說明](https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent)）。

<small>可用性查核 · 2026-12-11 UTC</small>

<details markdown="1">
<summary>進階辦公流程與產品經理用法</summary>

<div align="center" markdown="1">

| 工作 | 安全的第一版 | 之後才自動化 |
|:---|:---|:---|
| Email 分流 | 匯出幾封已去識別的測試信，只產生分類與回信草稿 | 管理員核准來源後才讀收件匣；寄出前保留人工核准關卡 |
| 會議 → 待辦事項 | 用逐字稿整理成表格，每一列都附上原話 | 寫進待辦系統前，請主持人確認負責人和期限 |
| Weekly report | 人工提供已核准指標，AI 只整理差異與待辦 | 固定抓資料後仍保留來源連結與發送前審查 |
| 產品需求 | 把虛構的使用者回饋分成問題、證據、假設與下一步 | 連接工單系統前，限制它能動的專案、欄位和動作 |
| Knowledge Base | 先對少量文件提出分類草稿 | 批次改標籤前先備份，並抽樣核對錯誤分類 |

</div>

</details>

## 🙋 帳號、費用與常見問題

<details markdown="1">
<summary>🔐 帳號、資料、權限與費用檢查</summary>

- 先問組織是否核准工具、帳號、地區與資料用途。
- 只開工作需要的最小權限；讀取和寫入分開核准。
- 金鑰和密碼放在工具保管密碼的地方，不貼進對話、文件或截圖。
- 用虛構或去識別資料測試；高風險的動作保留人工核准關卡。
- 查看方案、執行次數、模型與儲存費用；設定預算提醒。
- 不再使用時中止 workflow、撤銷連線並刪除不需要的測試資料。

</details>

<details markdown="1">
<summary>🧯 替代方案與排錯</summary>

- 找不到資料：先確認自己能否直接打開 Source，再查帳號、日期範圍、同步與管理員設定。
- 同一份會議紀錄整理兩次，小林的「整理常見問題」出現了兩次嗎？先比對負責人和工作內容。有會議日期或唯一編號（ID），也一起比對。不確定就先請人確認。用自動化流程時，再查「新增待辦」這個動作（action）會不會又符合觸發條件（trigger），讓流程重跑。
- AI 補猜 Owner／Due date：要求每列附 Source sentence；缺資料就填 Needs confirmation。
- 不確定要不要 MCP：先用服務內 App／Connector；只有現成橋接做不到時再評估 MCP Server。
- 自架太重：先使用組織已核准的雲端服務；自架不是隱私與安全的捷徑。

</details>

## ✅ 完成檢查與下一站

- [ ] 我能指出哪一句是決議，哪一件事還在等人確認。
- [ ] 我說得出「賣得最好」為什麼有兩種算法，也知道那張表看不出什麼。
- [ ] 我能分清用聊天整理資料、連接工具和自動執行的差別。
- [ ] 我查過資料能不能用，也知道怎麼讓助手在改動資料前先等人核准。
- [ ] 我知道這次要用哪個工具，也知道哪些可以先不裝。

**想用手機接著練嗎？** 會議沒提到期限，朋友約吃飯也常忘了說時間。你可以到 [A1](../tracks/personal/A1-read-messages.md) 練習找出還要確認的事。想一次核對多封信，可以試試[用助手比價](../CAPSTONE.md#track-a-project)。

**下一站，挑一個。**

- 每週會議都要整理一次：把步驟[做成 Skill](../tracks/personal/A3-save-the-method.md)。
- 想讓它每週自己開始：先做 A3，再看 [A4 串成流程](../tracks/personal/A4-every-sunday.md)。寄出前會先停下來問你。
- 想接公司的資料：先問[五個問題](../stages/05-claude-code-ecosystem.md#before-you-connect)。要自己動手接，得先做完路線 B 的 B1–B2，再到 [B3](../stages/05-claude-code-ecosystem.md) 練只讀的連接。
- 想做成同事也能用的工具：走路線 C，從 [C1](../stages/03-tool-use-and-hello-agent.md) 開始。
