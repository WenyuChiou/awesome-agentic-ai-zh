<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

<div align="center" markdown="1">

![從 Stage 0–2 共用基礎分流到 CLI 與 Agent 路線，共用 Stage 5、8，再依需求選角色路線](resources/diagrams/banner.svg)

# awesome-agentic-ai-zh

**🤖 一張從「AI Agent 是什麼」走到「能做出可靠系統」的學習地圖**

**先選一條路，再一步一步走。重要概念、動手練習與精選資源都幫你排好順序。**

[![License](https://img.shields.io/badge/license-MIT-blue?style=flat)](LICENSE)
[![繁中](https://img.shields.io/badge/語言-繁體中文-red?style=flat)](README.md)
[![简中](https://img.shields.io/badge/語言-简体中文-orange?style=flat)](README.zh-Hans.md)
[![EN](https://img.shields.io/badge/lang-English-blue?style=flat)](README.en.md)
![GitHub stars](https://img.shields.io/github/stars/WenyuChiou/awesome-agentic-ai-zh?style=flat&logo=github)
[![線上文件站](https://img.shields.io/badge/線上閱讀-立即開始-2ea44f?style=flat)](https://wenyuchiou.github.io/awesome-agentic-ai-zh/)

[![Star History 全球排名](https://api.star-history.com/badge?repo=WenyuChiou/awesome-agentic-ai-zh&type=rank)](https://www.star-history.com/wenyuchiou/awesome-agentic-ai-zh)

</div>

> 📱 手機閱讀請使用[線上文件站](https://wenyuchiou.github.io/awesome-agentic-ai-zh/)。

## 🎯 這份地圖幫你做什麼？

**AI Agent**（AI 代理人）是「能為了人的目標，自己判斷下一步並採取行動的 AI 系統」。人給它目標後，它會看目前情況、選擇下一步，必要時使用工具，再依結果繼續、修正、停止，或把控制權交還給人。它可以自動替人完成工作，但只能在人給的規則與權限內行動。只回答一次的聊天機器人，或每一步都固定寫好的腳本，不一定是 Agent。這個 repo 不要求你一開始就懂所有名詞，而是帶你依序完成三件事：

1. **先懂基礎**：LLM（Large Language Model，能讀寫語言的模型）、Prompt、API（Application Programming Interface，讓程式呼叫服務的介面） 與 Token 是什麼。
2. **再做出東西**：讓模型呼叫工具、跑 Agent Loop、讀文件與記住事情。
3. **最後做得可靠**：加入權限、Eval、人工批准、觀測與失敗復原。

這是**學習路線圖、精選資源和可直接執行的小練習**。需要連模型時，每題會說明本機與雲端選項。想深入可讀 [Datawhale Hello-Agents](https://github.com/datawhalechina/hello-agents)。

章節中的重要技術詞第一次出現時會先用白話說明，再保留正式英文。忘記某個詞時，直接查[名詞表](resources/glossary.md)。

## 🚀 現在就開始

> **第一份作業**　[用 Python 讀一筆公開 GitHub 資料](stages/00-foundations.md#first-local-exercise)，並留下一筆本機 commit。不用登入或付費。

1. **完全沒寫過程式**：從 [Stage 0：基礎準備](stages/00-foundations.md)開始；API 或 CLI Agent 不熟時，搭配[零基礎設定指南](resources/setup-guide.md)。
2. **已經會 Python、Git 與 API**：從 [Stage 1：LLM 基礎](stages/01-llm-basics.md)開始。
3. **還不確定要走哪條路**：先看下面的 Track A／Track B 選擇表。

走 Track A 或 Track B 前，先確認 Stage 0–2；只走日常使用者路線的人可以直接打開角色指南。

<div class="reader-route-table" role="region" tabindex="0" aria-label="依需求選擇路線">
<table align="center">
<thead><tr><th scope="col">你現在想做什麼？</th><th scope="col">建議路線</th><th scope="col">路線入口</th></tr></thead>
<tbody>
<tr><td>用 Claude Code、Codex、OpenCode 等 CLI Agent 完成工作</td><td><strong>Track A — CLI Power User</strong></td><td><a href="tracks/cli/A1-cli-intro.md">A1：選一個 CLI Agent</a></td></tr>
<tr><td>自己寫 Agent、工具迴圈、Workflow 與服務</td><td><strong>Track B — Agent Builder</strong></td><td><a href="stages/03-tool-use-and-hello-agent.md">Stage 3：第一個 Agent Loop</a></td></tr>
<tr><td>只想在日常生活安全使用 AI，暫時不寫程式</td><td><strong>日常使用者路線</strong></td><td><a href="branches/for-everyday-users.md">日常使用者指南</a></td></tr>
</tbody>
</table>
</div>

<details markdown="1">
<summary>💻 展開：下載到本機</summary>

```powershell
git clone https://github.com/WenyuChiou/awesome-agentic-ai-zh.git
cd awesome-agentic-ai-zh
```

下載後先開啟 `stages/00-foundations.md`，或依上表直接前往適合你的第一站。

</details>

## 從 Stage 0 到 Stage 8，另有 Stage 7.5 閱讀站

![AI Agent 學習地圖](resources/diagrams/learning-map.png)

這張地圖共有 **8 個主題 Stage + Stage 0 準備關 + Stage 7.5 進階閱讀站**，也就是 **10 個學習站**。Track A／B 讀者先確認 **Stage 0–2 共用基礎**；已經會 Python、Git 與 API 的人可以跳過 Stage 0。日常使用者可以直接走角色指南。

### 共用基礎：Stage 0–2

<div class="reader-route-table" role="region" tabindex="0" aria-label="共用基礎路線比較">
<table align="center">
<thead><tr><th scope="col" width="260">Stage</th><th scope="col">這一步解決什麼？</th><th scope="col">完成後你能做什麼？</th></tr></thead>
<tbody>
<tr><td><strong>0</strong> · <a href="stages/00-foundations.md">基礎準備</a></td><td>電腦與基本工具準備好了嗎？</td><td>用 Python 呼叫公開 API、讀 JSON（JavaScript Object Notation，程式交換資料常用的文字格式），並用 Git 保存成果</td></tr>
<tr><td><strong>1</strong> · <a href="stages/01-llm-basics.md">LLM 基礎</a></td><td>LLM、Token、Context 與模型差在哪裡？</td><td>呼叫一個 LLM，並依需求選雲端或本機模型</td></tr>
<tr><td><strong>2</strong> · <a href="stages/02-prompt-engineering.md">Prompt 設計</a></td><td>怎麼把目標、資料、規則與輸出說清楚？</td><td>用固定案例比較 Zero-Shot、One-Shot、Few-Shot 與 CoT（Chain-of-Thought，以中間步驟處理問題的推理提示方法） 的邊界</td></tr>
</tbody>
</table>
</div>

### Track A：使用 CLI Agent 把工作做完

正式順序是 `A1 → A2 → Stage 5 → A3 → Stage 8`。 Stage 8 建議接著學，不擋 Track A Capstone。

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track A 路線比較">
<table align="center">
<thead><tr><th scope="col" width="260">順序</th><th scope="col">這一步解決什麼？</th><th scope="col">完成後你能做什麼？</th></tr></thead>
<tbody>
<tr><td><strong>A1</strong> · <a href="tracks/cli/A1-cli-intro.md">選一個 CLI Agent</a></td><td>OpenRouter、OpenCode、Pi、Ollama 分別是什麼？</td><td>選對工具並完成第一個小任務</td></tr>
<tr><td><strong>A2</strong> · <a href="tracks/cli/A2-cli-workflow.md">建立可重複流程</a></td><td>怎麼把規則與步驟留給下一次使用？</td><td>寫 Project Instructions、Skill 與可重用工作流程</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.md">Claude Code 生態</a></td><td>MCP、Skills、Plugins、Hooks 與 Subagents 怎麼分？</td><td>先讀核心 5.1–5.4；5.5–5.8 依工作需要選讀</td></tr>
<tr><td><strong>A3</strong> · <a href="tracks/cli/A3-cli-production.md">接進真實工作</a></td><td>怎麼安全連接外部工具、CI 與團隊流程？</td><td>用最小權限、人工檢查與紀錄完成整合</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.md">Agent 操作介面</a></td><td>Agent 怎麼操作瀏覽器、畫面與 Sandbox？</td><td>判斷任務該用 CLI、Browser、Computer Use 還是 API</td></tr>
</tbody>
</table>
</div>

### Track B：從零打造 Agent

<div class="reader-route-table" role="region" tabindex="0" aria-label="Track B 路線比較">
<table align="center">
<thead><tr><th scope="col">順序</th><th scope="col">這一步解決什麼？</th><th scope="col">完成後你能做什麼？</th></tr></thead>
<tbody>
<tr><td><strong>3</strong> · <a href="stages/03-tool-use-and-hello-agent.md">工具使用與第一個 Agent Loop</a></td><td>模型怎麼安全呼叫工具並重複下一步？</td><td>做出有最大輪數、會驗證參數的 Agent Loop</td></tr>
<tr><td><strong>4</strong> · <a href="stages/04-agent-frameworks.md">Workflow Graph 與 Agent 框架</a></td><td>怎麼把多個步驟畫成工作地圖？</td><td>選擇 Workflow、Agent、Graph 與 Framework</td></tr>
<tr><td><strong>5</strong> · <a href="stages/05-claude-code-ecosystem.md">Claude Code 生態</a></td><td>MCP、Skills、Plugins、Hooks 與 Subagents 怎麼合作？</td><td>組合工具、規則與可重用能力</td></tr>
<tr><td><strong>6</strong> · <a href="stages/06-memory-rag.md">Memory · RAG（Retrieval-Augmented Generation，先找相關資料，再依資料回答）</a></td><td>Agent 怎麼查文件、保存與取回重要資訊？</td><td>建立最小 RAG、long-term memory 與 contextual retrieval 流程</td></tr>
<tr><td><strong>7</strong> · <a href="stages/07-multi-agent-production.md">Agent 上線工程：可測、可看、可停、可恢復</a></td><td>Agent 怎麼在真實環境穩定運作？</td><td>加入 Eval、觀測、預算、Human-in-the-loop（HITL，人工批准）與復原</td></tr>
<tr><td><strong>7.5</strong> · <a href="stages/07.5-advanced-agentic-concepts.md">進階 Agentic 概念地圖</a></td><td>還有哪些進階 Pattern 值得認得？</td><td>從 12 個概念選讀 PAR loop、agent-as-judge 等需要的主題</td></tr>
<tr><td><strong>8</strong> · <a href="stages/08-agent-interfaces.md">Agent 操作介面</a></td><td>Agent 怎麼操作 API 以外的真實環境？</td><td>選擇 Computer Use、Browser Use 或 Code Sandbox</td></tr>
</tbody>
</table>
</div>

Stage 4 先看懂 **Workflow Graph**，再用 framework 把它做出來；Stage 7 加入 Eval、觀測、批准與復原，讓流程穩定運作。

> 🔭 **學習順序**：Stage 2 Prompt → Stage 3 **Agent Loop** → Stage 4 **Workflow Graph**／Framework → Stage 5 工具與規則 → Stage 6 **Context Engineering** → Stage 7 production。Prompt、Context、Harness、Loop、Graph 會一起工作；它們不是五層，也不是互相取代的產品世代。

Track A 完成 A3 後，可開始 [Capstone 專案](CAPSTONE.md)。Track B 則先完成 Stage 8（含 Stage 7.5）。用 [PROGRESS.md](PROGRESS.md) 記錄進度。

<details markdown="1">
<summary>⏱️ 查看時間估算（安排參考，不是截止日期）</summary>

- **Track A**：約 8–10 週。重點是使用現成 CLI Agent 完成工作。
- **Track B**：主幹約 16–22 週；每週投入 5–8 小時時，通常需要 5–7 個月。
- **Stage 5** 是工具與規則 Hub：Track A 看怎麼用，Track B 看怎麼組合。
- **Stage 8** 是操作介面 Hub：Track A 看怎麼委派，Track B 看怎麼接進自己的 Agent。

時程只是安排參考。先完成眼前的一步，不需要一次讀完整張地圖。

</details>

### 依你的身分繼續走

![研究、開發、教學、知識工作與日常使用是五種選擇，依需求選讀，不必全部走完](resources/diagrams/branch-decision-tree.svg)

<div class="reader-route-table" role="region" tabindex="0" aria-label="依身分選擇路線">
<table align="center">
<thead><tr><th scope="col">路線</th><th scope="col">適合誰</th><th scope="col">你會處理什麼？</th></tr></thead>
<tbody>
<tr><td>🔬 <a href="branches/for-researcher.md">研究人員</a></td><td>研究生、博後、PI</td><td>文獻證據、可重現流程、Multi-Agent Review</td></tr>
<tr><td>💻 <a href="branches/for-developer.md">開發者</a></td><td>軟體工程師</td><td>CLI Delegation、Code Review、測試與回復</td></tr>
<tr><td>🎓 <a href="branches/for-teacher.md">教師</a></td><td>老師、講師</td><td>備課、回饋、隱私與教學 Prompt</td></tr>
<tr><td>📊 <a href="branches/for-knowledge-worker.md">知識工作者</a></td><td>顧問、PM、分析師</td><td>Email、會議與報告工作流程</td></tr>
<tr><td>👥 <a href="branches/for-everyday-users.md">日常使用者</a></td><td>不一定寫程式的 AI 使用者</td><td>寫作、學習、隱私與安全使用</td></tr>
</tbody>
</table>
</div>

## 💡 怎麼學才不容易卡住？

1. **一次只走一個 Stage**：先回答這一章的核心問題。
2. **核心詞與必讀先看**：它們會直接用在後面的練習。
3. **直接複製第一個指令**：先跑不連網的測試，不必抄一份空白檔案。
4. **一次只改一件事**：改完立刻再跑測試，才知道是哪個改動造成結果。
5. **做到完成條件再往下走**：看懂不等於做得到。

## 📚 先收藏的學習入口

這裡只放最常用入口；完整清單在 [RESOURCES.md](RESOURCES.md)。星號表示**學習優先順序**，不是專案排行榜。

<div class="reader-reference-table" role="region" tabindex="0" aria-label="學習資源比較">
<table align="center">
  <thead><tr><th>用途</th><th>入口</th><th>什麼時候用？</th><th>重要性</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">開始</th><td><a href="resources/setup-guide.md">零基礎設定指南</a></td><td>第一次安裝與執行</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="docs/HOW_TO_USE.md">如何使用這份教材</a></td><td>開始第一個動手練習前</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="PROGRESS.md">學習進度表</a></td><td>想知道下一步或記錄完成項目</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">學習</th><td><a href="resources/glossary.md">核心名詞表</a></td><td>遇到 Token、RAG、MCP 等陌生詞</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="examples/README.md">可執行範例入口</a></td><td>想直接跑離線測試與小型案例</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="resources/cookbook.md">實作 Cookbook</a></td><td>想做 Skill、MCP、Office、Zotero 或本機 LLM</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">查資料</th><td><a href="resources/README.md">資源工具櫃</a></td><td>不知道該查 Guide、Catalog 還是 Cookbook</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
    <tr><td><a href="RESOURCES.md">完整資源清單</a></td><td>想找官方文件、課程、社群與延伸閱讀</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="resources/cli-agents-guide.md">CLI Agent 選擇指南</a></td><td>準備走 Track A 或比較 CLI 工具</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
    <tr><td><a href="resources/courses.md">課程與認證地圖</a></td><td>分清完成證書、技能徽章與認證考試</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
  </tbody>
</table>
</div>

### 認識這些 AI 工具與模型

<ul class="aaz-brand-links" role="list">
<li><a href="https://code.claude.com/docs/en/overview"><img class="aaz-brand-icon" src="resources/ui/brands/claude.svg" alt="" width="24" height="24"> <strong>Anthropic · Claude Code</strong></a> · 終端機程式助手。</li>
<li><a href="https://antigravity.google/"><img class="aaz-brand-icon" src="resources/ui/brands/antigravity.svg" alt="" width="24" height="24"> <strong>Google Antigravity</strong></a> · AI 程式工作環境。</li>
<li><a href="https://openai.com/codex/"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="resources/ui/brands/openai-dark.svg"><img class="aaz-brand-icon" src="resources/ui/brands/openai.svg" alt="" width="24" height="24"></picture> <strong>OpenAI</strong></a> · GPT 模型與 Codex。</li>
<li><a href="https://www.deepseek.com/"><img class="aaz-brand-icon" src="resources/ui/brands/deepseek.svg" alt="" width="24" height="24"> <strong>DeepSeek</strong></a> · 可用 API 呼叫的語言模型。</li>
<li><a href="https://hermes-agent.nousresearch.com/docs/"><img class="aaz-brand-icon" src="resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24"> <strong>Hermes Agent</strong></a> · 可在本機執行的 AI 助手。</li>
<li><a href="https://muse.ai/"><img class="aaz-brand-icon" src="resources/ui/brands/muse.webp" alt="" width="24" height="24" /> <strong>Meta Muse</strong></a> · 跨應用程式做事的個人 Agent。</li>
<li><a href="https://grok.com/product/bot"><img class="aaz-brand-icon" src="resources/ui/brands/grok-bot.png" alt="" width="24" height="24" /> <strong>Grok Bot</strong></a> · 可接手多步工作的 Agent。</li>
</ul>

## 🤝 一起改進這張地圖

- 內容錯誤、失效連結或過時資訊：請開 [Issue](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues)。
- 想補一個專案或學習資源：請附上「它教哪個 Stage 的什麼」。
- 準備送 PR：先看 [CONTRIBUTING.md](CONTRIBUTING.md) 與[寫作規範](resources/style-guide.md)。
- 最近更新內容：查看 [CHANGELOG.md](CHANGELOG.md)。

<details markdown="1">
<summary>🧰 展開：完整貢獻方式與自動檢查</summary>

你可以修正文字、補三語鏡像、回報缺少的主題，或長期維護一個 Stage／角色路線。新增 GitHub 專案連結時，自動檢查會協助查看封存狀態、License 與最近更新；是否收錄仍由 maintainer 依學習價值判斷。

完整角色與規則見 [CONTRIBUTORS.md](CONTRIBUTORS.md)。

</details>

## 🙏 重要啟發與相關專案

- [**Datawhale Hello-Agents**](https://github.com/datawhalechina/hello-agents) — 適合需要完整章節與深度實作的讀者。
- [**Datawhale 社群**](https://github.com/datawhalechina) — 中文機器學習共學社群，提供許多可靠的學習入口。
- [**liyupi/ai-guide**](https://github.com/liyupi/ai-guide) — 偏向廣度資源庫；本 repo 則負責安排學習順序。
- [SpecStream](https://specstream.ai): Live web data engine with cited web search, page extraction, structured datasets, and MCP support for teams and AI agents.

<details markdown="1">
<summary>📖 展開：貢獻者與引用格式</summary>

[![Contributors](https://contrib.rocks/image?repo=WenyuChiou/awesome-agentic-ai-zh)](https://github.com/WenyuChiou/awesome-agentic-ai-zh/graphs/contributors)

```bibtex
@misc{awesome_agentic_ai_zh_2026,
  title = {awesome-agentic-ai-zh: A Structured Learning Roadmap for Agentic AI},
  author = {Chiou, Wenyu},
  year = {2026},
  url = {https://github.com/WenyuChiou/awesome-agentic-ai-zh}
}
```

</details>

## ☕ 支持與聯絡

這份學習地圖採 MIT 授權，會繼續免費公開。歡迎加 ⭐ Star，或開 Issue 回報教材問題。

[Buy Me a Coffee](https://buymeacoffee.com/wenyuchiou)（自願小額支持，不附帶回饋） · [企業贊助或有條件合作](mailto:wenyuchiou1234@gmail.com?subject=%E8%B4%8A%E5%8A%A9%E5%90%88%E4%BD%9C) · [贊助說明](resources/sponsorship.md)

[![Greptile: The War on Bugs](https://www.greptile.com/badge.svg)](https://www.greptile.com/?utm_source=oss_badge&utm_medium=readme&utm_campaign=greptile_for_open_source)

## ⭐ Star 歷史

[![此專案的 GitHub Star 歷史圖](https://api.star-history.com/svg?repos=WenyuChiou/awesome-agentic-ai-zh&type=Date)](https://www.star-history.com/#WenyuChiou/awesome-agentic-ai-zh&Date)

## License

MIT。Maintained by [@WenyuChiou](https://github.com/WenyuChiou)。
