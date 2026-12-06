# Agent Memory：只記值得記、允許記、能刪掉的事

[繁體中文](agent-memory.md) | [English](agent-memory.en.md) | [简体中文](agent-memory.zh-Hans.md)

<!-- freshness: canonical=resources/agent-memory.md; verified_on=2026-08-30; scope=memory,privacy,retention,isolation,project-status; max_age_days=90 -->

← [回到 Stage 6：RAG 與 Memory](../stages/06-memory-rag.md)

**Agent Memory（代理記憶）** 像一本有管理規則的筆記本。它不是把所有聊天偷偷存起來；它只保存之後真的需要、使用者允許，而且可以查看、修改與刪除的內容。

## 📌 學習目標

完成這頁後，你可以：

1. 分清楚聊天紀錄、context、RAG 與 Memory。
2. 分清楚短期／長期，以及 semantic／episodic／procedural memory。
3. 畫出一筆記憶從寫入、搜尋、更新到刪除的生命週期。
4. 為每筆記憶設定擁有者、來源、保存期限與刪除方法。
5. 用固定測試檢查「該記的找得到，不該記的不會留下」。

## 🧩 先把四樣東西分開

<div align="center" markdown="1">

| 核心詞 | 小孩版 | 正確意思 |
|:---|:---|:---|
| **Chat History（聊天紀錄）** | 這次對話的逐字稿 | 訊息紀錄；不代表每一則都應永久保存或放進模型 context。 |
| **Context（上下文）** | 這一刻放在桌上的資料 | 本次模型呼叫實際看到的 instructions、messages、工具結果與取回內容。 |
| **RAG** | 有問題時去書架找資料 | 從外部知識來源取回證據，再交給模型回答。 |
| **Memory（記憶）** | 助理留給下次的短筆記 | 跨步驟、thread 或 session 仍需讀回的狀態，必須有寫入與治理規則。 |

</div>

**最重要的判斷：** 產品手冊放知識庫；目前任務做到哪裡放短期 state；經使用者同意保存的偏好才可能進長期 memory。

## 📚 必修閱讀

1. [LangChain：Memory overview](https://docs.langchain.com/oss/python/concepts/memory) — 先理解 thread-scoped short-term memory、跨 session long-term memory，以及 semantic／episodic／procedural 三種類型。
2. [LangGraph：Add and manage memory](https://docs.langchain.com/oss/python/langgraph/add-memory) — 看 checkpointer、store、namespace 與 semantic search 的實作邊界。
3. [CoALA paper](https://arxiv.org/abs/2309.02427) — 用一個共同框架理解 language agent 的 memory 結構與操作。
4. [Generative Agents paper](https://arxiv.org/abs/2304.03442) — 看 recency、importance、relevance 與 reflection 的經典研究設計。
5. [Mem0](https://github.com/mem0ai/mem0) 或 [Letta Code](https://github.com/letta-ai/letta-code) — 選一個現行實作，觀察狀態怎麼保存與取回。[Letta 專案入口](https://github.com/letta-ai/letta)目前是 landing page；現行 source 與 App Server 都在 Letta Code。

## ⏱ 兩種時間範圍

- **Short-term Memory（短期記憶）**：只服務一個 thread 或目前任務，例如訊息、上傳檔案、工具結果與做到哪一步。LangGraph 通常把它放在 thread-scoped state，透過 checkpointer 保存。
- **Long-term Memory（長期記憶）**：跨 thread 或 session 仍需要，例如使用者允許保存的偏好、專案事實或可重用經驗。它必須用 namespace 隔離不同使用者與應用。

短期不等於「只放 RAM」；長期也不等於「永遠不刪」。差別在取回範圍與生命週期，不是硬碟或記憶體的名稱。

## 🧠 三種內容類型

<div align="center" markdown="1">

| 類型 | 記什麼 | 例子 | 風險 |
|:---|:---|:---|:---|
| **Semantic Memory（語意記憶）** | 較穩定的事實 | 使用者偏好短答、專案使用 Python 3.13 | 事實會過期或互相衝突 |
| **Episodic Memory（情節記憶）** | 發生過的事件與結果 | 上次部署在哪一步失敗、哪個修法有效 | 成功一次不代表永遠適用 |
| **Procedural Memory（程序記憶）** | 做事規則與步驟 | 發版前要跑哪些 gate | 惡意內容可能污染未來行為 |

</div>

**Semantic memory** 和 **semantic search** 不是同一件事：前者是記住的「內容類型」，後者是依意思相近來搜尋的「取回方法」。

## 🔄 一筆 Memory 的生命週期

1. **提議寫入**：先判斷是否真的需要跨 session 使用。
2. **取得同意**：敏感資料或個人偏好要讓使用者知道保存目的。
3. **正規化**：保存簡短事實，不直接把整段聊天當記憶。
4. **加上 metadata**：至少有 owner、source、created_at、updated_at、expires_at 與 sensitivity。
5. **隔離保存**：用 user／workspace／agent namespace 分開，查詢前先套權限。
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
| 只需恢復同一個工作流程 | **Checkpoint／thread state** | 真正需要跨 thread 分享時 |

</div>

**先從資料表開始。** 能用明確欄位保存的內容，不必先做向量搜尋；能用短期 state 解決的問題，不必先做永久記憶。

## 🛡️ Memory 的安全底線

- 預設不保存密碼、API key、付款資料、醫療秘密或未經同意的個資。
- 不讓不同使用者、tenant、workspace 或 agent 共用同一個未隔離 namespace。
- 取回前做權限檢查；不能先拿到秘密再靠 prompt 要模型「不要說」。
- 記憶內容是不可信輸入。寫入前做 schema、來源與 prompt-injection 檢查。
- 每筆記憶要能回答「誰寫的、從哪裡來、何時更新、何時刪」。
- 刪除要涵蓋主要儲存、搜尋索引、cache 與依政策管理的備份。

## 🛠 一個最小 Memory 練習

只保存一項無敏感性的偏好，例如「回答先給短版」。

1. 寫入偏好與 `user_id`、來源、時間、保存期限。
2. 用另一個 thread 搜尋並讀回。
3. 把偏好改成「先給表格」，確認舊值不再被使用。
4. 刪除偏好，再搜尋一次，結果必須為空。
5. 用另一個 `user_id` 查詢，不能看到前一位使用者的內容。

**完成條件：** add、search、update、delete 與 user isolation 五項測試都通過；只會 `add` 不算完成。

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

**TencentDB 閱讀提示（僅此項查核：2026-10-16 UTC）：** Chat Memory 保存對話中萃取的事實與經驗；Skill 保存可重用步驟；LLM-Wiki 整理文件；CodeGraph 建立程式符號與呼叫關係。後兩者主要是知識檢索資產，不宜全部等同個人長期記憶。先完成上面的最小練習，再觀察團隊如何管理這四種資產。<a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/README.md">查核版本 README</a>／<a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/LICENSE">MIT 授權</a>。

</details>

## 🎯 精選 Projects 與學習資源

評分代表「對這張學習地圖的教學價值」，不是專案品質排行榜。先選一種 memory 形狀，再選工具。

<small>既有項目查核：2026-08-30 UTC；新增項目查核：2026-10-15 UTC</small>

本機或自架不代表沒有模型與儲存成本。
評估 memory 工具時，除了寫入與搜尋，也要測更新與刪除。
還要測使用者／workspace 隔離，以及惡意內容會不會污染後續行為。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精選專案與學習資源">
<table align="center">
  <thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="9" align="center" valign="middle" width="80">Memory layer</th><td><div data-field="entry"><strong><a href="https://github.com/mem0ai/mem0">Mem0</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 第一次做跨 session memory</div><div data-field="learn"><strong>能學什麼：</strong> library、server、cloud 與搜尋生命週期</div></td><td><div data-field="status"><strong>狀態／限制：</strong> Apache-2.0；OSS 與 managed 能力分開看</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/langchain-ai/langmem">LangMem</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 已使用 LangGraph 的團隊</div><div data-field="learn"><strong>能學什麼：</strong> hot-path／background memory</div></td><td><div data-field="status"><strong>狀態／限制：</strong> MIT；先理解 LangGraph store</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/letta-ai/letta">Letta 專案入口</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 先分清 Letta 的產品範圍</div><div data-field="learn"><strong>能學什麼：</strong> 現行安裝、文件與 source 去向</div></td><td><div data-field="status"><strong>狀態／限制：</strong> landing page；退役 V1 server 只留在 archive branch</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/letta-ai/letta-code">Letta Code</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 建立 stateful agent 或 App Server</div><div data-field="learn"><strong>能學什麼：</strong> agent harness、git-backed MemFS、長期 identity</div></td><td><div data-field="status"><strong>狀態／限制：</strong> 現行 source；產品型 agent harness，不是通用 memory DB</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/vshulcz/deja-vu">deja-vu</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 先用磁碟上已經存在的記憶</div><div data-field="learn"><strong>能學什麼：</strong> 從 coding agent 的 session 檔案做 episodic memory；預設是詞彙檢索（BM25），不需要 embedding；可選的 <code>deja embed</code> 另外加上語意召回</div></td><td><div data-field="status"><strong>狀態／限制：</strong> MIT；預設只在本機。若設定遠端 embedding 端點，會把已遮蔽憑證的索引文字送到那裡；用本機 Ollama 或 LM Studio 則不離開本機</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/hindsightai/hindsight">Hindsight</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 想比較明確 memory 操作的讀者</div><div data-field="learn"><strong>能學什麼：</strong> <code>retain</code> ／ <code>recall</code> ／ <code>reflect</code>：保存、搜尋、根據記憶推理並回答</div></td><td><div data-field="status"><strong>狀態／限制：</strong> MIT；不要把供應商 benchmark 當成自己的品質證據</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/volcengine/OpenViking">OpenViking</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐（進階）</span></td><td><div data-field="audience"><strong>適合誰：</strong> 要整理大量 agent context 的團隊</div><div data-field="learn"><strong>能學什麼：</strong> 用類檔案系統組織 resource、memory 與 skill</div></td><td><div data-field="status"><strong>狀態／限制：</strong> 主專案 AGPL-3.0。CLI／examples 分別授權。README 另有重寫限制文字。</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/TencentCloud/TencentDB-Agent-Memory">TencentDB Agent Memory</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 想研究跨 Agent 記憶共享與治理的團隊</div><div data-field="learn"><strong>能學什麼：</strong> Chat Memory、Skill、LLM-Wiki、CodeGraph 的分工；資產擁有者、版本、可見性與 Agent 綁定</div></td><td><div data-field="status"><strong>狀態／限制：</strong> MIT；可自架，預設 SQLite；記憶抽取仍需模型端點。完整部署較重，先檢查網路、權限與資料流</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/SparkofSpike/Brain4Agent">Brain4Agent</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 中文／日文／韓文短查詢、且不想為檢索付模型成本</div><div data-field="learn"><strong>能學什麼：</strong> 用字元 bigram 做 CJK 檢索（不需要斷詞模型）；索引端與查詢端用不同分詞；<code>corpus_missing</code>／<code>missing_terms</code> 把「語料沒有」與「這條會話沒有」分開回報；<code>supersede</code> 更正與 <code>as_of</code> 回查</div></td><td><div data-field="status"><strong>狀態／限制：</strong> Apache-2.0；單一 SQLite 檔、CLI 與 stdio MCP。只有詞彙檢索（BM25），沒有向量或圖。CJK 優勢的實測數字是中文；日／韓／越有支援與測試但未做基準。</div></td></tr>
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

自架不等於離線：預設儲存在本機，抽取與 Proxy 仍使用設定的模型端點，不強制使用騰訊雲。完整 Docker 範例的 Gateway Bearer 驗證預設關閉，Knowledge 部分只讀端點也不要求服務金鑰；不要直接對不可信網路開放。匯入聊天、文件或程式碼前，先確認資料授權、模型供應商與保存／刪除範圍。參閱<a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/deploy/global-images/.env.example">部署設定</a>與<a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/MemoryKnowledge/src/middleware/auth.ts">服務驗證邊界</a>。本項是文件與設定查核，未驗證性能或隔離保證。

OpenViking 整合前先讀 [LICENSE](https://github.com/volcengine/OpenViking/blob/main/LICENSE)。

## ✅ 自我檢查

- [ ] 我不會把 Chat History、Context、RAG 與 Memory 當成同一件事。
- [ ] 每筆長期 memory 都有 owner、source、時間與刪除方法。
- [ ] 我能解釋 semantic memory 和 semantic search 的差別。
- [ ] 我測過更新、刪除、過期與跨使用者隔離，不只測寫入和搜尋。
- [ ] 敏感資料預設不寫入，使用者能看見並控制被保存的內容。

← [回到 Stage 6：RAG 與 Memory](../stages/06-memory-rag.md)
