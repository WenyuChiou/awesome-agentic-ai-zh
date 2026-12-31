# Agent Memory：只記值得記、允許記、能刪掉的事

> **繁體中文** | [简体中文](./agent-memory.zh-Hans.md) | [English](./agent-memory.en.md)

<!-- freshness: canonical=resources/agent-memory.md; verified_on=2026-12-16; scope=memory,privacy,retention,isolation,project-status; max_age_days=90 -->

← [回到 C2：查資料、記偏好](../stages/06-memory-rag.md)

假設你習慣用攝氏看氣溫。下次問天氣時，助手怎麼記得這件事？這就是**代理記憶**（Agent Memory）的用途。設計時，只保存使用者同意、之後還用得上的資料，並讓使用者能查看、修改和刪除。

## 📌 學習目標

完成這頁後，你可以：

1. 分清楚聊天紀錄、context、RAG 與 Memory。
2. 分清短期和長期記憶，也能分辨記住的是事實、經歷，還是做法。
3. 畫出一筆記憶從寫入、搜尋、更新到刪除的生命週期。
4. 為每筆記憶設定擁有者、來源、保存期限與刪除方法。
5. 用固定測試檢查「該記的找得到，不該記的不會留下」。

## 🧩 先把四樣東西分開

<div align="center" markdown="1">

| 核心詞 | 你可以想成 | 實際用途 |
|:---|:---|:---|
| **Chat History（聊天紀錄）** | 這次對話的逐字稿 | 哪些訊息要長期保存、哪些要給模型看，可以分開決定。 |
| **Context（上下文）** | 此刻攤在桌上的資料 | 模型這次實際看到的指示、訊息、工具結果和查回的資料。 |
| **RAG（檢索增強生成）** | 帶著問題去書架找資料 | 先從外部資料找到依據，再交給模型回答。 |
| **Memory（記憶）** | 助理留給下次的短筆記 | 下次對話還要讀回來的資料，必須有寫入與管理規則。 |

</div>

**怎麼判斷：** 產品手冊放知識庫；目前任務做到哪裡放短期 state；經使用者同意保存的偏好才可能進長期 memory。

## 📚 必修閱讀

1. [LangChain：Memory overview](https://docs.langchain.com/oss/python/concepts/memory) — 先分清短期和長期記憶，再看 semantic／episodic／procedural 三種類型。
2. [LangGraph：Add and manage memory](https://docs.langchain.com/oss/python/langgraph/add-memory) — 看 LangGraph 怎麼存進度、怎麼分開每個人的資料。學完 C3 再細讀也可以。
3. [CoALA paper](https://arxiv.org/abs/2309.02427) — 用一個共同框架理解 language agent 的 memory 結構與操作。
4. [Generative Agents 論文](https://arxiv.org/abs/2304.03442) 看研究者怎麼根據時間遠近、重要性和相關性選出記憶，再從經歷中整理出心得（Reflection）。
5. [Mem0](https://github.com/mem0ai/mem0) 或 [Letta Code](https://github.com/letta-ai/letta-code) — 選一個現行實作，觀察狀態怎麼保存與取回。[Letta 專案入口](https://github.com/letta-ai/letta)目前是 landing page；現行 source 與 App Server 都在 Letta Code。

## ⏱ 兩種時間範圍

- **Short-term Memory（短期記憶）**：只服務一段對話（**thread**）或目前的任務，例如訊息、上傳檔案、工具結果與做到哪一步。LangGraph 用 **checkpointer**（存進度的元件，C3 會用到）保存它。
- **Long-term Memory（長期記憶）**：換一段對話仍需要，例如使用者允許保存的偏好、專案事實或可重用經驗。要用 **namespace**（分開每個人資料的標籤）隔離不同使用者與應用。

短期不等於「只放 RAM」；長期也不等於「永遠不刪」。差別在取回範圍與生命週期，不是硬碟或記憶體的名稱。

## 🧠 三種內容類型

<div align="center" markdown="1">

| 類型 | 記什麼 | 例子 | 風險 |
|:---|:---|:---|:---|
| **Semantic Memory（語意記憶）** | 較穩定的事實 | 使用者偏好短答、專案使用 Python 3.13 | 事實會過期或互相衝突 |
| **Episodic Memory（情節記憶）** | 發生過的事件與結果 | 上次部署在哪一步失敗、哪個修法有效 | 成功一次不代表永遠適用 |
| **Procedural Memory（做法記憶）** | 做事規則與步驟 | 發版前要跑哪些 gate | 惡意內容可能污染未來行為 |

</div>

**Semantic memory** 和 **semantic search** 不是同一件事：前者是記住的「內容類型」，後者是依意思相近來搜尋的「取回方法」。

## 🔄 一筆 Memory 的生命週期

1. **提議寫入**：先問一句，下次對話還用得到嗎？
2. **取得同意**：敏感資料或個人偏好要讓使用者知道保存目的。
3. **正規化**：保存簡短事實，不直接把整段聊天當記憶。
4. **補上說明（metadata）**。記下是誰的資料（`owner`）、來源（`source`）、建立與更新時間（`created_at`、`updated_at`）、到期時間（`expires_at`）和敏感程度（`sensitivity`）。
5. **隔離保存**：每位使用者、每個工作區用自己的 namespace，查詢前先檢查權限。
6. **搜尋與使用**：只取回與目前任務相關的少量記憶，並保留來源。
7. **更新或解決衝突**：新資訊不能悄悄和舊資訊並存；要標記版本或取代關係。
8. **刪除與忘記**：使用者可查看、修改、刪除；過期資料自動清除，備份也要有處理規則。

## 🧱 先選最簡單的設計

<div align="center" markdown="1">

| 問題 | 先用什麼 | 何時升級 |
|:---|:---|:---|
| 欄位固定，例如語言、時區、通知偏好 | **直接狀態表** | 欄位種類變多或需要模糊搜尋時 |
| 內容較自由，例如短摘要或可重用經驗 | **可搜尋文字 memory** | 關係、時間與衝突成為主要問題時 |
| 人、事件與關係會隨時間改變 | **Temporal Knowledge Graph** | 只有測試證明一般資料表／搜尋不夠時 |
| 只要接著做同一件工作 | **Checkpoint（存下的進度）** | 換一段對話也要用到時 |

</div>

**先從資料表開始。** 能用明確欄位保存的內容，不必先做向量搜尋；能用短期 state 解決的問題，不必先做永久記憶。

## 🛡️ Memory 的安全底線

- 預設不保存密碼、API key、付款資料、醫療秘密或未經同意的個資。
- 每個使用者、組織（tenant）、工作區和助手都要分開管理存取權限，避免讀到別人的記憶。
- 取回前做權限檢查；不能先拿到秘密再靠 prompt 要模型「不要說」。
- 記憶內容是不可信輸入。寫入前做 schema、來源與 prompt-injection 檢查。
- 每筆記憶要能回答「誰寫的、從哪裡來、何時更新、何時刪」。
- 刪除要涵蓋主要儲存、搜尋索引、cache 與依政策管理的備份。

網頁裡夾一句像偏好的話，助理可能當成你說的存起來，之後每次對話都帶著。這叫**記憶污染**（Memory Poisoning）。存之前，先看兩件事：

1. **誰說的？** 使用者自己說的可以存。網頁、文件和工具的內容，先放待確認區。
2. **要存什麼？** 請人確認時，給完整原文和來源，別只給摘要。

存了之後也要定期看，認不出來源的就刪掉。使用者自己貼上的網頁，程式分不出來，還是會存。[C2 的長期記憶練習](../examples/stage-6/05-long-term-memory/README.md#memory-source)示範怎麼擋。

## 🛠 一個最小 Memory 練習

這次只存一項不敏感的偏好。假設你告訴助手「請記住，查車次時我想先看早班車。」

[C2 的長期記憶練習](../examples/stage-6/05-long-term-memory/README.md) 的 `MemoryStore` 用 `remember` 存偏好，用 `recall` 查偏好。可以加上更新、刪除和 `user_id`，每人用不同的 `path`。

1. 寫入偏好與 `user_id`、來源、時間、保存期限。這些欄位可以放進 ChromaDB 的 `metadatas`。
2. 關掉程式再開一次，用同一個 `user_id` 搜尋，確認還讀得到這筆偏好。
3. **趁資料還在，先測隔離。** 換成另一位使用者的 `user_id`，用同樣的條件搜尋，確認看不到這筆偏好。再切回原使用者，確認仍讀得到。
4. 把偏好改成「先看午班車」。重新開啟程式再查，確認只讀到新偏好。
5. 刪除偏好，用原來的 `user_id` 搜尋，確認沒有這筆紀錄。如果有接上助手，再開新對話，看看它會不會重新問你想搭哪一班車。

**完成條件**　依序測試新增（add）、搜尋（search）、使用者隔離（user isolation）、更新（update）和刪除（delete）。測試隔離時，只有原來的使用者看得到偏好。

<details markdown="1">
<summary>Hot path、Background 與衝突處理</summary>

- **Hot path write**：回答前立刻寫入，結果最新，但會增加延遲，錯誤也直接影響使用者。
- **Background write**：回覆後非同步整理，互動較快，但要處理失敗、重試與晚到更新。
- 同一事實有新舊版本時，保存時間、來源與有效範圍；不要只依向量相似度隨機挑一筆。
- 先把「模型建議的 memory」放入待確認區，再由規則或使用者核准，適合高風險內容。

</details>

<details markdown="1">
<summary>常見失敗與排查順序</summary>

1. 找不到：先看 namespace、權限、filter 與保存是否成功。
2. 找到舊資料：看 update 是否留下互相衝突的版本，以及 cache 是否刷新。
3. 記太多：提高寫入門檻、縮短保存期限，不要只擴大 context window。
4. 記錯：保留來源與信心，讓使用者能修改，不把模型推測直接當事實。
5. 刪不乾淨：追蹤主庫、索引、cache、事件串流與備份的刪除路徑。

</details>

## 🎯 精選 Projects 與學習資源

星等代表各個專案對學習這個主題有多大幫助。先決定要記住哪些資料、要記多久，再選工具。

<small>記憶管理與專案資料查核於 2026-12-16 UTC。TencentDB 部署範例沿用下文指定的版本。</small>

本機或自架不代表沒有模型與儲存成本。
除了寫入和搜尋，也要測試更新和刪除。
確認不同使用者和工作區的資料彼此隔離，並測試惡意內容會不會影響之後的回答。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精選專案與學習資源">
<table align="center">
  <thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="8" align="center" valign="middle" width="80">Memory layer</th><td><div data-field="entry"><strong><a href="https://github.com/mem0ai/mem0">Mem0</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 第一次做跨 session memory</div><div data-field="learn"><strong>能學什麼：</strong> library、server、cloud 與搜尋生命週期</div></td><td><div data-field="status"><strong>狀態／限制：</strong> Apache-2.0；OSS 與 managed 能力分開看</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/langchain-ai/langmem">LangMem</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 已使用 LangGraph 的團隊</div><div data-field="learn"><strong>能學什麼：</strong> hot-path／background memory</div></td><td><div data-field="status"><strong>狀態／限制：</strong> MIT；先理解 LangGraph store</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/letta-ai/letta">Letta 專案入口</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 先分清 Letta 的產品範圍</div><div data-field="learn"><strong>能學什麼：</strong> 現行安裝、文件與 source 去向</div></td><td><div data-field="status"><strong>狀態／限制：</strong> landing page；退役 V1 server 只留在 archive branch</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/letta-ai/letta-code">Letta Code</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 建立 stateful agent 或 App Server</div><div data-field="learn"><strong>能學什麼：</strong> agent harness、git-backed MemFS、長期 identity</div></td><td><div data-field="status"><strong>狀態／限制：</strong> 現行 source；產品型 agent harness，不是通用 memory DB</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/vshulcz/deja-vu">deja-vu</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 先用磁碟上已經存在的記憶</div><div data-field="learn"><strong>能學什麼：</strong> 從 coding agent 的 session 檔案做 episodic memory；預設是詞彙檢索（BM25），不需要 embedding；可選的 <code>deja embed</code> 另外加上語意召回</div></td><td><div data-field="status"><strong>狀態／限制：</strong> MIT。索引與搜尋預設在本機執行。程式會檢查更新。使用遠端 embedding 端點時，會送出已遮蔽憑證的索引文字。若要讓文字留在本機，可選本機的 Ollama 或 LM Studio。</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/hindsightai/hindsight">Hindsight</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 想比較明確 memory 操作的讀者</div><div data-field="learn"><strong>能學什麼：</strong> <code>retain</code> ／ <code>recall</code> ／ <code>reflect</code>：保存、搜尋、根據記憶推理並回答</div></td><td><div data-field="status"><strong>狀態／限制：</strong> MIT；不要把供應商 benchmark 當成自己的品質證據</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/volcengine/OpenViking">OpenViking</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐（進階）</span></td><td><div data-field="audience"><strong>適合誰：</strong> 要整理大量 agent context 的團隊</div><div data-field="learn"><strong>能學什麼：</strong> 用類檔案系統組織 resource、memory 與 skill</div></td><td><div data-field="status"><strong>狀態／限制：</strong> 主專案 AGPL-3.0。CLI／examples 分別授權。README 另有重寫限制文字。</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/TencentCloud/TencentDB-Agent-Memory">TencentDB Agent Memory</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 想讓不同助手共用記憶的團隊</div><div data-field="learn"><strong>能學什麼：</strong> Chat Memory 記下對話中的事實與經驗，Skill 保存可重用的步驟。LLM-Wiki 整理文件，CodeGraph 記錄函式等名稱和呼叫關係，後兩者主要用來查資料。可比較這些資料的擁有者、版本、誰能查看，以及哪些助手可以使用。</div></td><td><div data-field="status"><strong>狀態／限制：</strong> MIT。下方查核版本預設使用 SQLite，整理記憶還要連上模型服務。自己架設前，可以先查網路、權限和資料會送到哪裡。</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">時間與關係</th><td><div data-field="entry"><strong><a href="https://github.com/getzep/graphiti">Graphiti</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 關係會隨時間改變的應用</div><div data-field="learn"><strong>能學什麼：</strong> bi-temporal facts、temporal graph</div></td><td><div data-field="status"><strong>狀態／限制：</strong> Apache-2.0；需要圖資料庫與治理</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/getzep/zep">Zep examples</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 評估 Zep Cloud 的團隊</div><div data-field="learn"><strong>能學什麼：</strong> 整合與範例入口</div></td><td><div data-field="status"><strong>狀態／限制：</strong> 舊 Community Edition 已移到 legacy／deprecated</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://docs.langchain.com/oss/python/concepts/memory">LangChain Memory overview</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 想先學清楚概念的讀者</div><div data-field="learn"><strong>能學什麼：</strong> thread state、store、三種 memory 類型</div></td><td><div data-field="status"><strong>狀態／限制：</strong> 框架文件；概念可移植，API 需看版本</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">研究與評測</th><td><div data-field="entry"><strong><a href="https://arxiv.org/abs/2309.02427">CoALA</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 研究 agent memory 架構</div><div data-field="learn"><strong>能學什麼：</strong> working、episodic、semantic、procedural</div></td><td><div data-field="status"><strong>狀態／限制：</strong> 分析框架，不是可安裝產品</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://arxiv.org/abs/2304.03442">Generative Agents</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 研究反思與記憶取回</div><div data-field="learn"><strong>能學什麼：</strong> recency、importance、relevance</div></td><td><div data-field="status"><strong>狀態／限制：</strong> 經典研究，不是 production 標準答案</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://arxiv.org/abs/2303.11366">Reflexion</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 研究經驗回饋的讀者</div><div data-field="learn"><strong>能學什麼：</strong> verbal feedback 與下一次嘗試</div></td><td><div data-field="status"><strong>狀態／限制：</strong> reflection 只有持久保存後才成為跨 session memory</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/mem0ai/memory-benchmarks">Mem0 Memory Benchmarks</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 要測 memory quality 的開發者</div><div data-field="learn"><strong>能學什麼：</strong> 資料集與可重跑評測入口</div></td><td><div data-field="status"><strong>狀態／限制：</strong> 供應商維護；自行加入 isolation／deletion 測試</div></td></tr>
  </tbody>
</table>
</div>

**TencentDB Agent Memory**（查核日期 2026-10-16 UTC）。可以參考<a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/README.md">查核版本 README</a>／<a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/LICENSE">MIT 授權</a>。

以下設定以 2026-10-16 查核的版本為準。自架不等於離線：預設儲存在本機，抽取與 Proxy 仍使用設定的模型端點，不強制使用騰訊雲。完整 Docker 範例的 Gateway Bearer 驗證預設關閉，Knowledge 部分只讀端點也不要求服務金鑰；不要直接對不可信網路開放。匯入聊天、文件或程式碼前，先確認資料授權、模型供應商與保存／刪除範圍。參閱<a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/deploy/global-images/.env.example">部署設定</a>與<a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/MemoryKnowledge/src/middleware/auth.ts">服務驗證邊界</a>。本項是文件與設定查核，未驗證性能或隔離保證。

OpenViking 整合前先讀 [LICENSE](https://github.com/volcengine/OpenViking/blob/main/LICENSE)。

## ✅ 自我檢查

- [ ] 我不會把 Chat History、Context、RAG 與 Memory 當成同一件事。
- [ ] 每筆長期 memory 都有 owner、source、時間與刪除方法。
- [ ] 我能用查車次的例子，分清要記住的偏好（semantic memory）和找回它的一種方法（semantic search）。
- [ ] 我測過更新、刪除與跨使用者隔離，不只測寫入和搜尋。
- [ ] 敏感資料預設不寫入，使用者能看見並控制被保存的內容。

← [回到 C2：查資料、記偏好](../stages/06-memory-rag.md)
