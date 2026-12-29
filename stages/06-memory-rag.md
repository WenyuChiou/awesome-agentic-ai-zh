# C2 — 查資料、記偏好

> **繁體中文** | [简体中文](./06-memory-rag.zh-Hans.md) | [English](./06-memory-rag.en.md)

<a id="stage-6--查資料記偏好"></a>

> [← C1 工具與迴圈](03-tool-use-and-hello-agent.md) · **路線 C · 自己做 Agent** · [下一站：C3 排流程](04-agent-frameworks.md)

<!-- freshness: canonical=stages/06-memory-rag.md; verified_on=2026-12-16; scope=rag,retrieval,embeddings,vector-stores,memory,evaluation,project-status; max_age_days=90 -->

<a id="stage-6--rag-與-memory先找資料再記住重要的事"></a>

在 C1，氣溫有工具可以查。要是答案寫在幾百份文件裡，怎麼找到要看的那一段？拿虛構的星光館來試試。你問「星光館週二幾點開？」

助手先找到星光館的公告「週一休館，週二至週日上午 9 點開館」，再回答「週二上午 9 點。出處是星光館的開館公告。」

先找資料，再根據資料回答，叫做**檢索增強生成**，英文是 **Retrieval-Augmented Generation（RAG）**。

你又說「下次也請先說時間，再列出處」。經你同意，助手可以存下這個偏好，下次再讀出來。這就是**記憶（Memory）**。開館時間可能會改，下次還是要查公告。

<a id="agent-需要的兩種-context-能力"></a>
<a id="-context-engineering-是什麼先定位"></a>
<a id="五層-stack-中的位置"></a>
<a id="本-stage-處理-4-個-sub-problem-中的-2-個lance-martin-2025-framework"></a>
<a id="4-個常被搞混的概念--一張表分清楚"></a>
<a id="rag-vs-long-context-vs-fine-tuning--何時用什麼"></a>
<a id="-進入條件"></a>
<a id="-單元指引漸進式-flow"></a>
<a id="-adaptive--agentic-rag--self-rag--crag--adaptive-rag讓-retrieval-變成可判斷的流程"></a>

## 📌 學習目標

1. 分清楚哪些事要重新查，哪些事可以記住。
2. 把長文件分成小段，找出能回答問題的那一段。
3. 對照原文，檢查答案有沒有根據。
4. 用同一組問題比較兩種找法。

## 🧩 先認識七個核心詞

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">先處理什麼</th><th scope="col" width="232" nowrap="nowrap">核心詞</th><th scope="col" nowrap="nowrap">用白話怎麼說</th><th scope="col" nowrap="nowrap">本章用法與注意事項</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">怎麼回答</th><td><strong>Retrieval（檢索）</strong></td><td>從一大堆文件裡，找出可能有答案的段落。</td><td>找到星光館的開館公告。</td></tr>
<tr><td><strong>Retrieval-Augmented Generation（RAG）</strong></td><td>把找到的段落交給模型，請它依據原文回答。</td><td>依公告回答「週二上午 9 點」。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">怎麼找</th><td><strong>Embedding（嵌入向量）</strong></td><td>用一串數字表示一段話的意思。</td><td>「幾點開」和「開館時間」用字不同，意思卻相近。</td></tr>
<tr><td><strong>Vector Store／Vector Database</strong></td><td>向量資料庫會保存這些數字，方便比對意思。</td><td>用問題去找意思接近的段落。</td></tr>
<tr><td><strong>Chunk（文字片段）</strong></td><td>從長文件切出的一小段文字。這個動作叫切分（Chunking）。</td><td>讓館名和開館時間留在同一段。</td></tr>
<tr><td><strong>Reranking（重新排序）</strong></td><td>把找回來的段落再評分一次。</td><td>問幾點開，就把開館公告排在交通資訊前面。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">留下什麼</th><td><strong>Memory（記憶）</strong></td><td>存下以後還需要的事，用到時再讀回來。</td><td>記住你偏好的回答順序。別把整段對話都存下來。</td></tr>
</tbody>
</table>
</div>

![分成三塊。知識庫先把公告讀進來、切小段再存好。RAG 遇到問題就找段落、排順序、附上出處。Memory 經你同意才記下偏好，下次用得上。](../resources/diagrams/rag-memory-map.png)

假設星光館改了開館時間。左上方的知識庫要更新，右上方的 RAG 才查得到新公告。下方的 Memory 照樣記得「先說時間，再列出處」。

### 一張表先選對方法

<div class="reader-table-picker" align="center" markdown="1">

| 手邊有什麼 | 怎麼做 | 什麼時候用 |
|:---|:---|:---|
| 一份公告 | 直接貼給助手 | 這次用完就好。要一次讀完很長的文件，模型得能容納這麼多文字（**長上下文，Long context**）。 |
| 幾百份景點介紹 | 先找再答（**RAG**） | 每次問的景點不同。 |
| 下次還要用的偏好 | 經同意再記（**Memory**） | 你希望每次都先看到時間。 |
| 許多示範答案 | [微調模型（**Fine-tuning**）](../resources/model-training-guide.md) | 要用範例訓練模型，讓它學會固定的答法。開館時間仍要另查。 |

</div>

## 🚪 進入條件與閱讀路線

先做完 [C1](03-tool-use-and-hello-agent.md) 練習 1–3。

- **先練查資料。** 從[練習 1](#stage6-practice) 做到第 4 題，看答案跟原文對不對得上。
- **再換你試。** 到[星光館小專案](#stage6-museum)查開館時間和票價，做完再[自我檢查](#stage6-check)。想讓助手記住偏好，再做[練習 5](#stage6-memory)。

<details markdown="1">
<summary>時間、環境、費用與資料安全</summary>

- 建議分 5–6 次做，每次 1–2 小時。
- 用 C1 建好的 `.venv`。每次做一題，安裝步驟見該題的說明文件。
- 五題的本機版都不收模型呼叫費。第一次執行要從 Hugging Face 下載模型，會用到網路和硬碟空間。連不上時，先跑該題說明裡的離線測試，或把環境變數 `HF_ENDPOINT` 設成你信任的鏡像站再試。
- 雲端版第 1 題用 OpenAI，第 4、5 題用 Claude，依用量計費。第 2、3 題的選用版仍在本機。
- 只用獲准的測試資料。別把密碼、存取憑證、醫療資料或未經授權的公司文件傳到外部服務。
- 雲端金鑰放在環境變數裡，別寫進程式或提交到 Git。

</details>

## 📚 必修閱讀

先讀第 1 篇。後面三篇配合練習讀。

1. [LangChain Retrieval](https://docs.langchain.com/oss/python/deepagents/retrieval) — 先看一份文件怎麼分段、保存，再被找回來。
2. [LlamaIndex concepts](https://developers.llamaindex.ai/python/framework/getting_started/concepts/) — 做練習 1 時，看看怎麼先整理文件，讓下次提問時更容易找到答案。
3. [Chroma getting started](https://docs.trychroma.com/docs/overview/getting-started) — 做練習 2 時，跟著範例存一段文字，再把它找回來。
4. [LangGraph Agentic RAG](https://docs.langchain.com/oss/python/langgraph/agentic-rag) — 做完練習 4，再看助手怎麼決定要不要查資料。

<a id="-動手練習基礎-illustrative-練習"></a>

## 🛠 動手練習

在專案資料夾打開終端機，也就是看得到 `README.md` 和 `examples` 的那一層。先[啟用 C1 建好的 `.venv`](../resources/setup-guide.md#stage-3)。

一次做一題，整段複製就能執行本機版。Windows、macOS、Linux 都一樣，最後一行會回到專案資料夾。第一次安裝會下載 PyTorch，檔案很大，建議接 Wi-Fi。

**先用範例資料。** 練習 4、5 需要 Ollama。開始前，先照該題說明啟動 Ollama 並下載 `qwen2.5:3b`。還沒裝好，就把 `starter.py` 換成 `test.py`，先跑離線測試。

<a id="stage6-practice"></a>

<a id="練習-1embeddings"></a>
<a id="練習-1把兩句話變成-embedding"></a>

### 練習 1：從 100 句話找出意思最接近的 5 句

**先找意思相近的句子。** 程式把 100 句話轉成數字，再用「I love programming in Python」找出最相近的 5 句。每行的相似度（**similarity**，畫面上寫成 `sim`）越高，表示模型認為兩句越像。

第一次會下載模型。本機版免金鑰，不用付費。

```bash
cd examples/stage-6/01-embeddings
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

排第一的句子跟 Python 或寫程式有關嗎？[雲端版範例](../examples/stage-6/01-embeddings/README.md)改用 OpenAI，費用按輸入的文字單位（token）數量計算。

<a id="練習-2vector-db"></a>

<a id="練習-2把-embedding-放進-vector-database"></a>
### 練習 2：存進向量資料庫，按意思找

**換個找法，結果一樣嗎？** 程式會把 8 篇短文存進向量資料庫 Chroma。看到 `Indexed 8 docs` 後，比較兩份清單。一份按意思找，一份按關鍵字找。

```bash
cd examples/stage-6/02-vector-db
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

問題裡有 `coffee`。哪一篇兩份清單都有？順序一樣嗎？[練習 2 說明](../examples/stage-6/02-vector-db/README.md)的兩種做法都在本機執行，不用付費。請勿放入個資。

<a id="練習-3chunking-對照"></a>

<a id="練習-3比較三種-chunking-方法"></a>
### 練習 3：同一份文件，三種切法

**如果文件很長呢？** 程式把同一份旅遊指南按固定字數、段落、標題各切一次，再問相同的 5 個問題。

```bash
cd examples/stage-6/03-chunking-comparison
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

每題會印出排名最前面那段的開頭。選一題，對照原文，看哪種切法保留了完整答案。[練習 3 說明](../examples/stage-6/03-chunking-comparison/README.md)的兩種做法都在本機執行，不用付費。

<a id="練習-4完整-rag-流水線"></a>

<a id="練習-4串起完整-rag"></a>
### 練習 4：先找資料，再請模型回答（RAG）

先用範例附的新人手冊練習，稍後再換回星光館的公告。程式會列出 3 題各找到幾段，以及模型的回答。

```bash
cd examples/stage-6/04-full-rag-pipeline
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

打開 `starter.py`，找到 `15 days`。模型回答的休假天數跟原文一樣嗎？[練習 4 說明](../examples/stage-6/04-full-rag-pipeline/README.md)列出本機版的準備步驟。選用 Claude 會依用量計費。

<a id="stage6-memory"></a>

<a id="練習-5long-term-memory"></a>

### 練習 5：記住一項偏好

**成果：** 把一項偏好存進 `.stage06-memory`，在同一次執行中讀回來。想試試重開程式後還在不在，看[練習 5 說明](../examples/stage-6/05-long-term-memory/README.md)。

```bash
cd examples/stage-6/05-long-term-memory
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

這個範例**沒先問你**，就存下 `I live in Taipei and I prefer Python over JavaScript.`，意思是住在台北，比較喜歡 Python。自己做的時候，要先問再存。請在 `recalled` 那一行找找看，有沒有這項偏好。選用 Claude 會依用量計費。

<a id="stage6-museum"></a>
<a id="推薦小專案會翻資料也會記偏好的助理"></a>

## 🎒 推薦小專案：會翻資料、也會記偏好的助理

準備 3–5 份獲准使用的小文件，其中一份是星光館的開館公告，先別放票價。

**不用從零開始。** 複製練習 4 的 `starter.py`，把 `KB_DOC` 換成你的公告，每份前面加一行 `## 公告名稱`。再把問題換成下面兩題。檔案最後的自我驗證是查新人手冊用的，請先刪掉。公告寫中文的話，`EMBED_MODEL` 建議換成 `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`，會再下載一個模型。

1. 先按意思找。問「星光館週二幾點開？」，在 `generate()` 的提示裡加一句，請助手列出公告名稱和原句。
2. 問「票價多少？」公告沒寫，就該答「查不到票價」。保留兩題的回答和出處，C4 會用到。
3. 改用關鍵字找。把 `rag()` 裡 `contexts =` 那一行換成 `contexts = keyword_retrieve(doc, query, top_k)`，重問這兩題。中文要用空格隔開關鍵字，例如「星光館 開館」。記下兩次找到的原文和答案。哪次找到公告？有沒有亂猜票價？

**選做記憶功能。** 讓助手問「下次也先告訴你時間，再列出處，好嗎？」使用者同意後才儲存。請自己加上查看、修改、刪除的功能。重開程式，確認偏好還在。刪除後再重開，確認它不見了。

<a id="-rag-基礎流水線"></a>
## 🌐 RAG 怎麼從文件找到答案？

<details markdown="1">
<summary>資料怎麼進去，答案怎麼出來</summary>

**先整理資料。** 把文件切成小段，每段留下出處。遇到「週二開館」這種看不出是哪個景點的句子，可以先補上館名。

**問題來了，再找答案。** 可以先換個問法，把不同找法的結果合起來，再把最有用的段落排前面。最後用原文當證據，回答時附上來源。

- **2-step RAG** 每題都先查再答。先用這個做法，比較容易看出哪一步出了錯。
- **Agentic RAG** 讓助手決定要不要查，或換個問法再查一次。
- **Hybrid RAG** 把固定步驟和助手的判斷接起來。例如先查公告，資料不足才由助手決定是否再查。
- **Hybrid Search（混合搜尋）** 只管怎麼找。它把按字詞找和按意思找的結果合起來。

![上排先做一次，把公告讀入、切段、轉成數字，再連同出處存好。下排每次提問都走，先找相關段落，照原文回答，再附上出處。虛線框的三步可以晚點再加。](../resources/diagrams/rag-pipeline-overview.png)

先看上排，公告怎麼存進去？再看下排，問題怎麼找回原文？回到章首的星光館公告，圈出寫著開館時間的那一句。虛線框可以留到下次再看。

<div class="reader-table-picker" align="center" markdown="1">

| 步驟 | 要做什麼 | 以星光館為例 |
|:---|:---|:---|
| Load | 讀入文件 | 打開景點指南 |
| Split（也叫 Chunking） | 切成段落 | 把開館公告切出來 |
| Embed | 把文字轉成數字 | 讓用字不同的問題也有機會找到公告 |
| Store | 一起保存內容、數字與出處 | 留下館名和公告名稱 |
| Retrieve | 找相關段落 | 找到公告和交通資訊 |
| Rerank（可選） | 重新排序 | 讓開館公告排在前面 |
| Generate | 請模型依原文回答 | 週二上午 9 點 |
| Cite／Evaluate | 標出來源並核對 | 回到公告檢查星期和時間 |

</div>

負責找資料的部分叫做**檢索器（Retriever）**。它可以查向量資料庫（vector database），也可以搜尋網站。想找特定館名，可以用 **Best Matching 25（BM25）** 按關鍵字排序。查表格裡的時間，可以用**結構化查詢語言**，英文是 **Structured Query Language（SQL）**。

</details>

<a id="-rag-進階技巧縱覽--2025-2026-三條主軸"></a>
<a id="-contextual-retrieval--anthropic-的-prompt-caching-解法"></a>
<a id="-hybrid-search--reranking--production-rag-的兩個常見強化元件"></a>
<a id="-常用-memory--rag-工具推薦按用途分類"></a>
<a id="query-transformations--hyde--multi-query--rag-fusion"></a>
<a id="-raptor--階層式遞迴-retrievaliclr-2024"></a>
<a id="-dspy--不寫-prompt用-program-自動-optimizepath-3-paradigm"></a>
<a id="stage-6--上下文管理context-engineeringrag-與-memory"></a>
<a id="先把名詞切開retrieval--rag--vector-store--memory-不是同一件事"></a>
<a id="-5-個可上線使用的-memory-layer按-use-case-挑"></a>
<a id="2024-2026-最新-memory-作品--三條主軸"></a>
<a id="-進階-reasoning--reflection--2024-2026-思潮--兩個-track-都看"></a>
<a id="path-1prompt-based-reflection--reasoning傳統做法"></a>
<a id="path-2trained-in-reasoning--reflection2024-2026-大轉折"></a>
<a id="兩條路怎麼選"></a>

## 🧭 想深入？把 RAG 與 Memory 分開學

練習中遇到哪一種情況？

### [進階 RAG：先找出哪一步壞了，再加新技巧](../resources/advanced-rag.md)

**明明有公告，卻答不出來？** 先看有沒有找到公告。找到了卻排得太後面，再檢查排序。答案散在幾份文件裡時，再學怎麼一起查。

### [Agent Memory：只記值得記、允許記、能刪掉的事](../resources/agent-memory.md)

**換個對話就忘了？** 先想想你希望助手記住什麼。記住「我喜歡簡短的回答」這項偏好，屬於**語意記憶（Semantic Memory）**。記住「我上次查過星光館」這件事，屬於**情節記憶（Episodic Memory）**。第三種是**記住怎麼做（Procedural Memory）**。例如，先找公告，再核對時間。

接著學怎麼更新、刪除記憶，讓過期的資料失效，並把不同人的資料分開。

<a id="-精選-projects範本--spec--範例-collection"></a>

## 🎯 精選 Projects 與學習資源

照練習 2 的做法，在 **Chroma** 新建一組資料，存入章首公告。問「星光館週二幾點開？」哪一句能證明是 9 點？若答案排得太後面，看看 [Hugging Face 的重新排序範例](https://huggingface.co/learn/cookbook/en/advanced_rag)。

- 有明確的館名，可以用 **Best Matching 25（BM25）**。它會把比較符合關鍵字的文件排在前面。
- 時間存在表格裡？用**結構化查詢語言**，也就是 **Structured Query Language（SQL）** 查出星光館週二的開館時間。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精選專案與學習資源">
<table align="center">
  <thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">文件問答</th><td><div data-field="entry"><strong><a href="https://github.com/run-llama/llama_index">LlamaIndex</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 第一次做文件問答</div><div data-field="learn"><strong>能學什麼：</strong> 整理文件、找段落、用原文回答</div></td><td><div data-field="status"><strong>狀態／限制：</strong> MIT，先跑官方範例再加套件</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/deepset-ai/haystack">Haystack</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 想比較不同找法</div><div data-field="learn"><strong>能學什麼：</strong> 替換其中一步，讓問題走不同路線</div></td><td><div data-field="status"><strong>狀態／限制：</strong> Apache-2.0，先用一套框架就好</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/infiniflow/ragflow">RAGFlow</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 想看完整的網頁應用</div><div data-field="learn"><strong>能學什麼：</strong> 看文件怎麼匯入、搜尋、顯示</div></td><td><div data-field="status"><strong>狀態／限制：</strong> Apache-2.0，架設比教學範例費工</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">向量搜尋</th><td><div data-field="entry"><strong><a href="https://github.com/chroma-core/chroma">Chroma</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 第一次在本機按意思搜尋</div><div data-field="learn"><strong>能學什麼：</strong> 建立一組資料，存入文字再查回來</div></td><td><div data-field="status"><strong>狀態／限制：</strong> Apache-2.0，上線前還要調整設定</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/qdrant/qdrant">Qdrant</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 需要自己架設或交給廠商管理</div><div data-field="learn"><strong>能學什麼：</strong> 合併關鍵字和意思相近的結果</div></td><td><div data-field="status"><strong>狀態／限制：</strong> Apache-2.0，要規劃服務與備份</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/weaviate/weaviate">Weaviate</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 想先定好資料欄位</div><div data-field="learn"><strong>能學什麼：</strong> 把 BM25 和向量搜尋接起來</div></td><td><div data-field="status"><strong>狀態／限制：</strong> wl/ 目錄另需企業授權，其餘採 BSD-3-Clause。先用少量資料試</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/pgvector/pgvector">pgvector</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 已經用 PostgreSQL</div><div data-field="learn"><strong>能學什麼：</strong> 在同一個資料庫用 SQL 查表格和向量</div></td><td><div data-field="status"><strong>狀態／限制：</strong> PostgreSQL 擴充套件，仍要調整索引和查詢方式</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">評測與完整產品</th><td><div data-field="entry"><strong><a href="https://github.com/vibrantlabsai/ragas">Ragas</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 想反覆檢查回答品質</div><div data-field="learn"><strong>能學什麼：</strong> 用同一組問題比較兩次結果</div></td><td><div data-field="status"><strong>狀態／限制：</strong> Apache-2.0，評分方式要由人確認</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/onyx-dot-app/onyx">Onyx</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>適合誰：</strong> 想了解完整的助手怎麼運作</div><div data-field="learn"><strong>能學什麼：</strong> 從匯入文件、查資料一路看到對話與管理</div></td><td><div data-field="status"><strong>狀態／限制：</strong> 適合看架構，第一次練習先用小範例</div></td></tr>
  </tbody>
</table>
</div>

<small>資料與專案狀態查核於 2026-12-16 UTC。</small>

<a id="stage6-check"></a>

<a id="-進入-stage-7-前的自我檢查"></a>
## ✅ 進 C3 前的自我檢查

- [ ] 我能說出找公告、依公告回答和記住偏好有什麼不同。
- [ ] 我能解釋為什麼要分段，以及怎麼用數字找出意思相近的段落。
- [ ] 我會對照原文檢查時間，也會測試公告沒寫票價時助手怎麼答。
- [ ] 我用同一組問題比較過兩種找法。
- [ ] 如果有做記憶功能，我確認只存獲准的資料，使用者也能查看、修改和刪除。

想請助手寫一篇旅遊簡介，哪一步先做？誰來決定能不能發布？到 [C3 — 排流程](04-agent-frameworks.md)把步驟畫出來。

把開館時間、票價這兩題和你的紀錄留著，到 C4 會拿來出考卷。
