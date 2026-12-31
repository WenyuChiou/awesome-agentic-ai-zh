<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 4：先找資料，再請模型回答（RAG）

← 回到 [C2 — 查資料、記偏好](../../../stages/06-memory-rag.md#練習-4完整-rag-流水線)

**RAG（Retrieval-Augmented Generation，檢索增強生成）** 會先找資料，再讓模型看著資料回答。它像開卷考試：先翻到對的頁，再作答。

## 📌 學習目標

- 把 **chunk → embed → retrieve → generate** 四步接起來。
- 看懂 **grounding（依據資料回答）** 與 `top_k`。
- 用假的 LLM 回覆離線測完整流程。
- 分清楚「找錯資料」和「看對資料卻答錯」兩種故障。

## 🔑 核心詞

| 核心詞 | 白話意思 |
|---|---|
| **Retrieval** | 先找回可能有答案的段落 |
| **Generation** | 模型讀段落後組成答案 |
| **Grounding** | 答案要能在提供的資料中找到依據 |
| **Top-k** | 最多拿幾段資料給模型看 |

## 📚 必讀與學習資源

- ★★★★★ [OpenAI Retrieval 官方指南](https://developers.openai.com/api/docs/guides/retrieval)：受管 vector store 與搜尋的第一手做法。
- ★★★★★ [LlamaIndex RAG 官方教學](https://docs.llamaindex.ai/en/stable/understanding/rag/)：拆解 ingestion、index、query。
- ★★★★★ [LangChain RAG 官方教學](https://docs.langchain.com/oss/python/langchain/rag)：比較 two-step 與 agentic RAG。
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **8.4 節** 帶你做一個文件問答助手。你可以從答案往回找，看看引用的段落有沒有提到那條規定。

<sub>資料查核：2026-08-30 UTC。</sub>

<a id="-path-aollama本機免費"></a>
## ▶️ 本機版（Ollama、免費）

在專案最外層開終端機，先[啟用 `.venv`](../../../resources/setup-guide.md#stage-3)，再輸入 `cd examples/stage-6/04-full-rag-pipeline`。接著貼上指令。

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b
python starter.py
```

模型在本機執行，API 費用是 **$0**。

先看休假那一題。`contexts retrieved` 只列出找回幾段。想知道模型看到了什麼？可以在 `starter.py` 找到印出答案的那一行。在它前面加上 `print(result['contexts'])`，兩行的縮排要一樣。對照 `Vacation Policy` 的原文，看看回答有沒有說清楚每年 15 天帶薪假適用於全職員工。

<details markdown="1">
<summary>雲端版（Anthropic）</summary>

這題會問模型兩個問題。估算費用時，兩次的輸入和輸出都要算進去。

這題預設用 `claude-haiku-4-5`。按[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)，每百萬個輸入 token 收 1 美元，每百萬個輸出 token 收 5 美元。

如果這個帳戶只用來練習，建議先設較低的[每月支出上限](https://platform.claude.com/docs/en/api/rate-limits)。例如帳戶允許的話，可以先設 1 美元。共用帳戶請先和管理員確認預算，以免調整上限影響其他人。

<small>模型與費率查核 · 2026-12-29 UTC</small>

```powershell
pip install -r requirements.txt
```

依你用的終端機選一組。看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

**PowerShell**

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

<details markdown="1">
<summary>macOS／Linux 怎麼用 Bash 設定金鑰？</summary>

用 Mac 的話，可以先輸入 `bash` 再按 Enter，切換到 Bash。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

</details>

在同一個終端機視窗執行練習。

```powershell
python starter_anthropic.py
```

```text
費用 = 輸入 token ÷ 1,000,000 × 1
     + 輸出 token ÷ 1,000,000 × 5
```

</details>

**C2 的五個選做練習要花多少錢？** 在自己的電腦上做完五題，模型 API 費用都是 **$0**，但要預留下載時間、硬碟空間和電費。想試雲端版，可以先選一題，看看把文字轉成向量或請模型回答花了多少錢，再決定要不要繼續。

## ✅ 不連 API 的完整檢查

```powershell
python test.py
python test_anthropic.py
```

測試用模擬的模型和向量確認程式有把段落放進提示詞。測試不下載模型、不扣款。真實模型的回答是否符合原文，還要另外核對。

## RAG 四步

```text
文件 → 1. chunk → 2. embed/index → 3. retrieve top-k → 4. generate
```

```python
collection = build_kb(doc)
contexts = retrieve(collection, query, top_k=2)
answer = generate(query, contexts)
```

| 步驟 | 主要設定 | 出錯時會看到什麼 |
|---|---|---|
| **Chunk** | size、overlap、文件結構 | 正確句子被切斷 |
| **Embed / index** | embedding model、資料更新 | 新資料找不到 |
| **Retrieve** | `top_k`、filter、reranker | 拿回錯段落或漏段落 |
| **Generate** | prompt、模型、輸出限制 | context 對，答案仍亂猜 |

## 最小 grounding 規則

```text
只根據提供的 context 回答。
如果 context 沒有答案，就清楚說不知道。
```

再試一題文件裡查不到的問題，例如「公司每天幾點上班？」理想的回答會說明文件沒寫。但模型有時會編出文件裡沒有的細節。正式使用時，還要核對引用、檢查回答並安排人工抽查。

<details markdown="1">
<summary>常見問題與下一步</summary>

- `top_k` 太小會漏資料；太大會把雜訊和 token 成本一起放大。
- 每次問題都重建 index 很浪費；資料沒變時應重用持久化 collection。
- 只測「答得出來」不夠，也要測「資料沒有答案時會拒答」。
- 進階可加入 query rewriting、reranker、citation 與 evaluation；先一次只改一個零件。

</details>

下一步：到[練習 5：記住一項偏好](../05-long-term-memory/README.md)，把外部文件換成使用者說過的事。
