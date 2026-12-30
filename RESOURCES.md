# 相關資源

> **繁體中文** | [简体中文](./RESOURCES.zh-Hans.md) | [English](./RESOURCES.en.md)

> [← 回主路線](README.md)

## 📌 先選你現在要做的事

需要時再看　[開源專案入門](resources/github-guide.md) · [第一次跑 Python 範例](resources/first-python.md)

不用把整份清單讀完。先選一件現在要做的事：

<div align="center" markdown="1" class="reader-table-picker reader-table-picker--task" role="region" tabindex="0" aria-label="依需求選資源">

| 我現在想要…… | 從這裡開始 |
|:---|:---|
| 從頭學 AI Agent | [Stage 0](stages/00-foundations.md)<br>⭐⭐⭐⭐⭐ |
| 了解模型怎麼學習、怎麼回答問題 | [模型訓練與調整指南](resources/model-training-guide.md)<br>⭐⭐⭐⭐⭐ |
| 查一個不懂的詞 | [名詞表](resources/glossary.md)<br>⭐⭐⭐⭐⭐ |
| 選一個 CLI Agent | [CLI 助手指南](resources/cli-agents-guide.md)<br>⭐⭐⭐⭐ |
| 把 Agent 接到外部工具 | [MCP／Skills 目錄](resources/mcp-skills-catalog.md)<br>⭐⭐⭐⭐⭐ |
| 跟著步驟做一個小作品 | [Cookbook](resources/cookbook.md)<br>⭐⭐⭐⭐ |

</div>

<a id="三個核心用語mcp--skills--plugins"></a>
## 🧩 三個核心詞：MCP、Skill、Plugin

**MCP**（Model Context Protocol，模型上下文協定）是一套公開的連接規則。不同的 AI 助手都能用同樣的方式連接資料和工具。連上後能做什麼，還要看伺服器設定、帳號權限和你同意的操作。

一份 **Skill**（技能）列出助手可以反覆照做的步驟，還能附上腳本、範本和參考資料。不同助手存放和讀取技能的方式可能不同。

有些助手可以安裝 **Plugin**（外掛），一次加入多項功能。外掛可以包含技能、指令、遇到特定事件就執行的動作（hook）或 MCP 設定。MCP 規格沒有規定外掛格式，換個助手可能就得換一套外掛。

想讓助手照你的習慣回覆客戶的改期信，先試 [A3](branches/for-everyday-users.md#make-a-skill)。想讓助手讀 Google 試算表，跟著 [B3](stages/05-claude-code-ecosystem.md) 做一次。想比較 App／Connector、CLI Agent 和 MCP Server，請看 [CLI 助手指南](resources/cli-agents-guide.md)。

## 📚 五個安全起點

先從官方入口或完整教材開始，再挑社群專案。星等是本專案的編輯評分，不是 GitHub stars。

<div align="center" markdown="1" class="reader-table-picker reader-table-picker--source" role="region" tabindex="0" aria-label="依需求選資源">

| 起點 | 先學什麼 |
|:---|:---|
| [Official MCP Registry](https://registry.modelcontextprotocol.io/)<br>⭐⭐⭐⭐⭐ | 找已發布的 MCP Server；安裝前仍要檢查維護者、權限與來源 |
| [servers](https://github.com/modelcontextprotocol/servers)<br>⭐⭐⭐⭐⭐ | 看 MCP 伺服器怎麼運作。這些是教學範例，正式上線前仍須另行評估 |
| [skills](https://github.com/anthropics/skills)<br>⭐⭐⭐⭐⭐ | 看 Agent Skill 的資料夾、指令與資源怎麼組在一起 |
| [github-mcp-server](https://github.com/github/github-mcp-server)<br>⭐⭐⭐⭐⭐ | 看官方範例如何用 OAuth 授權、選擇工具和管理儲存庫權限 |
| [hello-agents](https://github.com/datawhalechina/hello-agents)<br>⭐⭐⭐⭐⭐ | 用中文教材系統學 Agent 原理與實作 |

</div>

> ⚠️ **先限制讀取範圍**。MCP Server 可能讀取、建立、傳送或刪除真實資料。先在測試環境中，只開放必要的讀取權限（read-only）。每次寫入、傳送或刪除前，都要先取得 **Human Approval（人工核准）**。

<a id="daily-tool-integrations"></a>
<a id="接日常工具常用-mcp-server--skill"></a>
## 🔌 常用整合分類

下面直接顯示精選專案與官方入口。從你需要的分類開始看；更長的補充清單才放在收合選單。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精選資源表">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">筆記／知識庫</th><td><div data-field="entry"><strong><a href="https://developers.notion.com/guides/mcp/overview">Notion MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 搜尋、建立與更新 Notion 內容</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 官方 hosted MCP；需要使用者 OAuth，權限跟著登入者</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/MarkusPfundstein/mcp-obsidian">mcp-obsidian</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 透過 Obsidian REST API 讀寫 vault</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 社群專案；只授予需要的 vault 與寫入範圍</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://support.google.com/gemininotebook/answer/16164461">Gemini Notebook（舊名 NotebookLM）</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 用自己的來源做摘要、問答與學習材料</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> Google 服務；地區、帳號與功能可用性會變</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/teng-lin/notebooklm-py">notebooklm-py</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 用 Python／CLI 操作 Gemini Notebook</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 非官方介面；Google 改版時可能失效</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">辦公文件</th><td><div data-field="entry"><strong><a href="https://github.com/anthropics/skills">skills</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 閱讀 Agent Skills 範例與文件工作流程</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 官方範例；各 Claude surface 可用的內建 Skill 不完全相同</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/tfriedel/claude-office-skills">claude-office-skills</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 參考 Office 文件自動化流程</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 早期社群整理；作者建議改看官方 Skills</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://developers.google.com/workspace/guides/configure-mcp-servers">Google Workspace MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 連接 Gmail、Drive、Docs、Sheets、Slides、Calendar 與 Chat</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 官方 <strong>Developer Preview</strong>；每個產品有獨立 server，使用 OAuth 2.0，並受使用者／組織治理</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">開發協作</th><td><div data-field="entry"><strong><a href="https://github.com/github/github-mcp-server">GitHub MCP Server</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 查詢與處理 issue、PR 與 repository</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 官方 MCP；使用 OAuth 或最小權限 token，高影響寫入前要人工核准</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://support.atlassian.com/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/">Atlassian Rovo MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 搜尋或更新 Jira、Confluence 與 Bitbucket 工作</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 官方 hosted remote MCP；使用 OAuth 2.1，權限跟著登入者；寫入真實資料前要人工核准</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://linear.app/docs/mcp">Linear MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 搜尋與更新 Linear issue／project</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 官方 hosted remote MCP，使用 Streamable HTTP；另有官方 read-only 選項</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://docs.slack.dev/ai/mcp-overview/">Slack MCP</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 搜尋 Slack，也能傳訊息與管理 canvas</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 官方 MCP；傳送或改動內容前要求人工確認</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">研究工作流</th><td><div data-field="entry"><strong><a href="https://github.com/WenyuChiou/ai-research-skills">ai-research-skills</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 把研究步驟整理成可重用 Skills</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 社群專案；只安裝與目前任務有關的 Skill</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/WenyuChiou/research-hub">research-hub</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 串接 Zotero、Obsidian 與研究流程</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 社群 workspace；先看資料位置、備份與權限</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/WenyuChiou/zotero-skills">zotero-skills</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 用 Skill 整理 Zotero 資料</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 社群 Skill；批次修改前先備份 library</div></td></tr>
<tr><td><div data-field="entry"><strong><a href="https://github.com/WenyuChiou/codex-delegate">codex-delegate</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 把範圍清楚的重複工作交給另一個 Agent</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 社群工具；委派前鎖定檔案、驗收與停止條件</div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" width="80">中文生態</th><td><div data-field="entry"><strong><a href="https://github.com/leemysw/feishu-docx">feishu-docx</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use"><strong>用途：</strong> 在飛書（Lark）文件與 Markdown 間轉換</div></td><td><div data-field="limits"><strong>狀態／限制：</strong> 社群工具；先確認文件分享與寫入權限</div></td></tr>
</tbody>
</table>
</div>

<a id="research-workflow"></a>
<a id="研究工作流本-repo-維護者出品"></a>
<a id="topic-awesome-lists"></a>
<a id="同主題的清單型-awesome-lists"></a>
<details markdown="1">
<summary>展開更多清單、課程與設計工具</summary>

- [MCP Registry](https://registry.modelcontextprotocol.io/)：找已發布 Server 的官方 discovery 入口。
- [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)：依分類瀏覽社群 Server；安裝前自行審查。
- [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)：Claude Code 社群資源。
- [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills)：Agent Skills 社群清單。
- [Canva MCP](https://www.canva.dev/docs/mcp/)：官方 remote MCP；功能、方案與權限依帳號而異，不先記固定工具數。
- [課程清單](resources/courses.md)：按學習目標挑課程，不把證書當成學位。
- [Agent 工具怎麼分](resources/agent-paradigms.md)：看一個工具能做什麼、在哪裡用、在哪裡執行。

</details>

<a id="還有什麼"></a>
## ✅ 下一站

- 有詞看不懂：查[名詞表](resources/glossary.md)。
- 想直接動手：從 [Cookbook](resources/cookbook.md) 挑一個小作品來做。
- 想知道模型怎麼訓練出來：看[模型訓練與調整指南](resources/model-training-guide.md)。
- 想幫忙修改或翻譯：先看[貢獻指南](CONTRIBUTING.md)和[寫作規範](resources/style-guide.md)。
