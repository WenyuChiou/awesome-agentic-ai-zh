<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 3：同一份文件，三種切法

← 回到 [C2 — 查資料、記偏好](../../../stages/06-memory-rag.md#練習-3chunking-對照)

**切分**（Chunking）是把長文件分成幾段。每段太長，細節容易被忽略。每段太短，一句話可能只剩一半。這次試試不同長度，看看哪一種比較容易找到完整答案。

## 📌 學習目標

- 比較三種切法。一種用固定字數（**fixed-length**）。另外兩種按段落（**paragraph-based**）或標題（**heading-aware**）切。
- 觀察每段的長度（**chunk size**）和相鄰兩段重複的字數（**overlap**）怎麼影響搜尋結果。
- 用同一份文件問同樣的問題，看看哪種切法比較容易找到完整答案。
- 如果每段最多 200 字，兩段能重複 200 字嗎？你會看到程式為什麼拒絕這個設定。

## 🔑 核心詞

| 核心詞 | 白話意思 |
|---|---|
| **Chunk** | 長文件切出來的一小段 |
| **Chunk size** | 每段最多可以有幾個字 |
| **Overlap** | 前後兩段重複保留的文字，避免句子剛好被切斷 |
| **Retrieval** | 用問題找回最有用的段落 |

## 📚 必讀與學習資源

- ★★★★★ [LangChain text splitters 官方概念頁](https://docs.langchain.com/oss/python/integrations/splitters)：從簡單切法開始。
- ★★★★★ [LlamaIndex Semantic Splitter 官方 API](https://docs.llamaindex.ai/en/stable/api_reference/node_parsers/semantic_splitter/)：需要語意斷點時再進階。
- ★★★★☆ [Unstructured 官方文件](https://docs.unstructured.io/)：PDF、DOCX、HTML 等複雜格式的解析入口。
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **8.3 節** 介紹怎麼切分文件。如果答案剛好跨了兩段，讓前後兩段重疊一小段文字會有幫助嗎？

<sub>資料查核：2026-08-30 UTC。</sub>

<a id="-先直接跑-path-a本機與廠商無關免費"></a>
## ▶️ 先直接跑本機版（免費，用哪家模型都一樣）

在專案最外層開終端機，先[啟用 `.venv`](../../../resources/setup-guide.md#stage-3)，再輸入 `cd examples/stage-6/03-chunking-comparison`。接著貼上指令。

```powershell
pip install -r requirements.txt
python starter.py
```

第一次執行可能下載本機 embedding 模型，API 費用是 **$0**。

<details markdown="1">
<summary>選用版（預覽：這一步之後怎麼接到 Claude）</summary>

`starter_anthropic.py` 也在本機切文件。它用夜市美食這一題試三種切法，只印出各自切成幾段，API 費用是 **$0**。在[練習 4](../04-full-rag-pipeline/README.md)，程式會按標題切分，再找出相關段落交給模型回答。

```powershell
python starter_anthropic.py
```

</details>

**C2 的五個選做練習要花多少錢？** 在自己的電腦上做完五題，模型 API 費用都是 **$0**，但要預留下載時間、硬碟空間和電費。想試雲端版，可以先選一題，看看把文字轉成向量或請模型回答花了多少錢，再決定要不要繼續。

```powershell
python test.py
python test_anthropic.py
```

`test.py` 顯示 `all pass`，表示三種切分規則和重疊範圍檢查都通過了。`test_anthropic.py` 只檢查選用版能否載入。兩個測試都不下載模型。哪種切法能保留完整答案，還要回到原文看。

## 三種切法

| 策略 | 怎麼切 | 適合什麼 |
|---|---|---|
| **Fixed-length** | 每 N 個字切一段 | 沒有清楚格式的 log 或聊天紀錄 |
| **Paragraph-based** | 遇到空白行就切 | 段落整齊的文章 |
| **Heading-aware** | 遇到 `#`、`##` 或 `###` 標題就切 | README、wiki、規格書 |

```python
fixed = chunk_fixed(text, chunk_size=200, overlap=40)
paragraphs = chunk_paragraphs(text)
headings = chunk_headings(text)
```

`overlap` 必須滿足：

```text
0 <= overlap < chunk_size
```

每段 200 字，相鄰兩段重複 40 字。下一段的起點就往後移 160 字（200 − 40）。如果 200 字全都重複，程式就會一直讀到同一段。這時會看到 `ValueError`，可以把重複字數改成 0 到 199 之間的整數。

## 怎麼判斷哪種比較好

先看 `starter.py` 的 `How much does the MRT cost?`。原文 `SAMPLE_DOC` 的 `Transit` 段落寫著 `NT$20-65`。哪種切法把捷運和票價留在同一段？

畫面只顯示第一名的前 80 個字元。沒看到票價時，先把 `best['chunk'][:80]` 改成 `best['chunk']` 再跑一次。票價可能在預覽沒顯示的地方。想比較三種切法，可以用同一組問題，看看各自排在最前面的 `k` 段（`top-k`）。這個範例取兩段（`k=2`），兩段都在 `entry['top']` 裡。

| 要看什麼 | 問自己 |
|---|---|
| **Recall** | 正確段落有沒有被找回來？ |
| **Precision** | 找回來的段落裡，有多少真的有用？ |
| **完整性** | 答案需要的句子有沒有被切到兩邊？ |
| **成本** | chunk 變多後，embedding 與儲存量增加多少？ |

<details markdown="1">
<summary>常見問題與進階做法</summary>

- Chunk 太大：一段塞太多主題，向量會變得模糊。
- Chunk 太小：答案需要的前後文可能分散在不同段。
- PDF 不等於純文字：先處理欄位、表格、頁首頁尾，再切分。
- CJK 文字不要用 byte 數硬切；用 Python 字串、tokenizer 或結構化 parser。
- 進階做法：先按 heading 切大段，再在段內用固定長度切小段。

</details>

下一步：到[練習 4：先找資料，再請模型回答（RAG）](../04-full-rag-pipeline/README.md)，把切分、embedding、搜尋和回答接起來。
