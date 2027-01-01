# Agent 安全入門：重要動作先問人

> **繁體中文** | [简体中文](./agent-security.zh-Hans.md) | [English](./agent-security.en.md)

假設 AI 幫你找三份資料、寫一份摘要。它可以讀資料和寫草稿。要把摘要發出去，先讓你看過並同意。

## 📌 學習目標

- 看出哪些事可以讓 AI 自己做，哪些事要先問人。
- 連接新工具前，查清楚它能碰什麼，以及資料會去哪裡。
- **路線 C**：看測試紀錄，確認拒絕時沒有發布，重跑時沒有多發布一次。

## 🧩 先認識三個核心詞

- **最小權限（Least Privilege）**：只給用得上的鑰匙。寫摘要只要能讀資料，不必給它刪檔權限。
- **人工核准（Human Approval）**：動手前讓人確認。系統先停下來，讓你看清楚要發什麼、發到哪裡。得到同意後才發布。
- **執行紀錄（Execution Log）** 可以用來核對程式允許了哪些動作、擋下哪些要求，以及工具有沒有真的執行。紀錄裡不該有密碼或金鑰。

## 🧭 跟著同一個例子走

走路線 B？讀第 3 步就好，再回到原本那一頁。第 1、2、4 步是路線 C 的程式練習。

1. [C2：查資料、記偏好](../stages/06-memory-rag.md)。資料裡可能夾一句很像你偏好的話。存進長期記憶前，先看是誰說的。選做的[長期記憶練習](../examples/stage-6/05-long-term-memory/README.md#memory-source)用離線測試示範怎麼擋，也列出擋不住的情況。
2. [C3：設計工具權限](../stages/04-agent-frameworks.md)。讓 AI 讀指定資料，發布前由程式停下來等你。
3. [B3：接工具前先檢查](../stages/05-claude-code-ecosystem.md)。程式可以透過**模型上下文協定（Model Context Protocol，MCP）** 連接工具。別人分享的**技能（Skill）** 會告訴助手怎麼做，也可能附有程式。可以先讀說明和程式，看看需要哪些權限。只想整理摘要，為什麼要讀通訊錄？想不出理由，就先別開放。
4. [C4：動手驗證](../stages/07-multi-agent-production.md)。再試選做的「先停下、存好，再安全地繼續」，看到 `8/8 passed` 就表示離線測試通過。再照[手動步驟](../examples/stage-7/06-safe-execution/README.md)核准一次、拒絕一次，看紀錄裡各多了幾筆。都不用金鑰。

**關鍵習慣**：網頁、文件和工具傳回的內容都當成資料。要執行什麼，仍由程式依權限和核准結果決定。參考[選修章：提示注入](../stages/08-agent-interfaces.md)。

## 📚 建議閱讀

- [OWASP Agent 應用風險指南](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)：先看工具權限、第三方零件和人工核准的風險。
- [MCP 官方安全指南](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)：接外部工具時，用它查權限、憑證和本機執行的注意事項。

## ✅ 完成檢查

- [ ] 我能指出誰會在發布前停下流程。
- [ ] 我能說出工具可以讀、改與傳出的資料，以及怎麼停用它。
- [ ] **路線 C**：我照手動步驟核對過紀錄，拒絕沒有多出一筆，核准後重跑仍只有 1 筆。
