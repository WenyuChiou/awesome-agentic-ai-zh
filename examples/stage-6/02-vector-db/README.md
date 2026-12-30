<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 2：存進向量資料庫，按意思找

← 回到 [C2 — 查資料、記偏好](../../../stages/06-memory-rag.md#練習-2vector-db)

用不同的字問同一個問題，還能找到同一份文件嗎？把文件和代表它們的向量存進**向量資料庫（Vector DB）**，再試著用意思相近的問題搜尋。

## 📌 學習目標

- 說出 **vector database**、**semantic search**、**keyword search** 的差別。
- 把 8 份文件存進 Chroma collection。
- 用同一個問題比較語意搜尋和字面搜尋。
- 知道 `EphemeralClient` 與 `PersistentClient` 何時使用。

## 🔑 核心詞

| 核心詞 | 白話意思 |
|---|---|
| **Collection** | 裝文件、向量和 metadata 的一個抽屜 |
| **Semantic search** | 比較意思，不要求文字一模一樣 |
| **Keyword search** | 尋找相同字詞，專有名詞很準，但同義詞容易漏 |
| **Metadata filter** | 先用標籤縮小範圍，例如只找 `category=tech` |

## 📚 必讀與學習資源

- ★★★★★ [Chroma Clients 官方文件](https://docs.trychroma.com/reference/python/client)：分清楚記憶體與磁碟儲存。
- ★★★★★ [Chroma Embedding Functions 官方文件](https://docs.trychroma.com/docs/embeddings/embedding-functions)：看 collection 如何建立向量。
- ★★★★☆ [VectorDBBench](https://github.com/zilliztech/VectorDBBench)：需要比較大型部署時，再用自己的負載做 benchmark。
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **8.3 節** 介紹向量怎麼存、怎麼查。你可以想想，換個問法，還找得到剛才存的那句話嗎？

<sub>資料查核：2026-08-30 UTC。</sub>

<a id="-先直接跑-path-a本機與廠商無關免費"></a>
## ▶️ 先直接跑本機版（免費，用哪家模型都一樣）

在專案最外層開終端機，先[啟用 `.venv`](../../../resources/setup-guide.md#stage-3)，再輸入 `cd examples/stage-6/02-vector-db`。接著貼上指令。

```powershell
pip install -r requirements.txt
python starter.py
```

本練習使用本機 Chroma，API 費用是 **$0**。第一次執行可能會下載本機 embedding 模型。

在畫面上找到 `Semantic search` 和 `Keyword search`。兩邊都在找喝咖啡的地方。哪些文件編號兩邊都有？順序一樣嗎？

<details markdown="1">
<summary>選用版（預覽：這一步之後怎麼接到 Claude）</summary>

`starter_anthropic.py` 也在本機查 Chroma。它用 `coffee in Asian cities` 搜尋，列出兩筆語意搜尋結果，API 費用是 **$0**。[練習 4](../04-full-rag-pipeline/README.md) 才會把找到的段落交給 Ollama 或 Claude 回答。

```powershell
python starter_anthropic.py
```

</details>

**C2 的五個選做練習要花多少錢？** 在自己的電腦上做完五題，模型 API 費用都是 **$0**，但要預留下載時間、硬碟空間和電費。想試雲端版，可以先選一題，看看把文字轉成向量或請模型回答花了多少錢，再決定要不要繼續。

```powershell
python test.py
python test_anthropic.py
```

測試不下載模型。Vector DB 不綁定 Claude、OpenAI 或 Ollama，所以選用版重用同一套儲存與搜尋程式。

## 兩種搜尋怎麼選

| 需求 | Keyword search | Semantic search |
|---|---|---|
| 找完全相同的編號或名稱 | 很適合 | 可能混淆 |
| 找換句話說的內容 | 容易漏 | 很適合 |
| 要簡單、快速 | 很適合 | 要先做 embedding |
| 這題怎麼找 | 比對字串，依文件原本的順序列出符合的項目 | 按向量距離由近到遠排列 |

如果想查[產品 AB-123 的保固](../../../resources/advanced-rag.md#-先看症狀再選方法)，可以按關鍵字的符合程度替文件排名。**BM25** 是其中一種排名方法，這題只做簡單的字串比對，不用另外安裝。

把關鍵字和向量搜尋的結果合在一起，就是 **hybrid search（混合搜尋）**。想試其他工具，可以到 [C2 的精選專案](../../../stages/06-memory-rag.md#-精選-projects-與學習資源)看看 Qdrant 和 Weaviate。

## Chroma 的兩種儲存方式

```python
# 練習與測試：關掉程式後資料消失
client = chromadb.EphemeralClient()

# 本機需要留下資料：重新開程式還讀得到
client = chromadb.PersistentClient(path="./chroma_db")
```

官方文件把 `PersistentClient` 定位為本機開發與測試用；正式大型服務通常改用 server-backed Chroma 或其他受管服務。

## 程式流程

```python
collection = build_collection()
index_docs(collection, DOCS)
results = semantic_query(collection, "where to drink coffee", top_k=3)
```

1. 建立 collection。
2. 寫入 `id`、文件與 metadata。
3. 查詢並取回距離最近的 `top-k` 筆。

<details markdown="1">
<summary>常見問題與進階做法</summary>

- `index_docs()` 會略過已經存過的 `id`。想更新同一份文件時，可以用 `.upsert()`。
- 建立與查詢必須使用相同 embedding function。
- `top_k` 太大會帶回雜訊；先用真實問題測 `3`、`5`、`10`。
- 需要磁碟保存時，把 `build_collection(path="./chroma_db")` 傳入清楚的資料夾。
- 比較搜尋方法時，用同一組問題看看合併結果後找回了哪些原本漏掉的文件。

</details>

下一步：先在[練習 3：同一份文件，三種切法](../03-chunking-comparison/README.md)學會怎麼切文件，再組成完整的 RAG。
