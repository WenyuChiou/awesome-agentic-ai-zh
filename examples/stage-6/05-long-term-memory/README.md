<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 5：記住一項偏好

← 回到 [C2 — 查資料、記偏好](../../../stages/06-memory-rag.md#練習-5long-term-memory)

假設你用英文告訴助手「我住在台北，比起 JavaScript，我更喜歡 Python」。

> `I live in Taipei and I prefer Python over JavaScript.`

程式看到 `I live` 或 `I prefer` 這類英文字樣，就把整句存到磁碟。只寫中文時，這條規則不會觸發。

下次開程式，能從同一個資料庫找回這項偏好嗎？這就是這題要驗證的 **Long-term memory（長期記憶）**。

## 📌 學習目標

- 分清楚 **chat history**、**working memory**、**long-term memory**。
- 用 Chroma 的 `PersistentClient` 存下一項使用者偏好。
- 重新開啟同一個資料庫後找回記憶。
- 把相關記憶放進 system prompt，而不是把全部歷史都塞進去。

## 🔑 核心詞

| 核心詞 | 白話意思 |
|---|---|
| **Working memory** | 這次任務眼前正在用的少量資訊 |
| **Long-term memory** | 跨程式重開或跨 session 仍保留的資訊 |
| **Recall** | 用現在的問題找回相關記憶 |
| **Memory policy（記憶規則）** | 決定什麼能記、要更新、要忘記、誰能讀 |

## 📚 必讀與學習資源

- ★★★★★ [Chroma `PersistentClient` 官方文件](https://docs.trychroma.com/reference/python/client)：本練習真正保存到磁碟的基礎。
- ★★★★★ [LangGraph Memory 官方概念頁](https://docs.langchain.com/oss/python/concepts/memory)：分清楚 thread 與跨 thread 記憶。
- ★★★★☆ [Mem0](https://github.com/mem0ai/mem0)：fact extraction、更新與刪除的成熟專案。
- ★★★★☆ [Letta Code](https://github.com/letta-ai/letta-code)：現行 stateful agent 與 working／archival memory 的完整實作。
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **8.2 節** 介紹助手怎麼管理記憶。你可以對照這題，想想使用者改變偏好後，該更新哪一筆紀錄。

<sub>資料查核：2026-08-30 UTC。</sub>

<a id="-path-aollama本機免費"></a>
## ▶️ 本機版（Ollama、免費）

在專案最外層開終端機，先[啟用 `.venv`](../../../resources/setup-guide.md#stage-3)，再輸入 `cd examples/stage-6/05-long-term-memory`。接著貼上指令。

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b
python starter.py
```

程式把資料存在 `.stage06-memory`，API 費用是 **$0**。看第三輪的 `recalled:`，找找提到 Python 的原句。這表示程式能在對話中找回偏好。不過，程式每次啟動都會再說一次同樣的話。想確認它重開後還記不記得上次的偏好，可以看下面的離線測試。

<details markdown="1">
<summary>雲端版（Anthropic）</summary>

只用練習資料就好。

程式會把找到的記憶連同問題一起送給 Claude。這些文字都會算進輸入用量。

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

</details>

**C2 的五個選做練習要花多少錢？** 在自己的電腦上做完五題，模型 API 費用都是 **$0**，但要預留下載時間、硬碟空間和電費。想試雲端版，可以先選一題，看看把文字轉成向量或請模型回答花了多少錢，再決定要不要繼續。

## ✅ 不寫入專案資料夾、不連 API 的檢查

```powershell
python test.py
python test_anthropic.py
```

執行 `python test.py` 後，看看輸出。裡面有一項 `test_persistent_store_survives_new_process`。這個測試用 `PersistentClient` 在暫存資料夾建立資料庫。第一個 Python 程式寫入 `User prefers Python.` 後結束，第二個重新開啟同一個資料庫，直接讀取這句話。測試結束後，暫存資料夾會自動移除。

## 記憶流程

```text
使用者說話
  → 判斷值不值得記
  → remember() 寫入磁碟
  → 下次問題先 recall()
  → 只把相關記憶放進 prompt
```

```python
memory = MemoryStore(path=".stage06-memory")
memory.remember("User prefers Python.")
recalled = memory.recall("Which language should I learn?")
```

## Chat history 和長期記憶不是同一件事

| 比較 | Chat history | Long-term memory |
|---|---|---|
| 用途 | 保持眼前對話連續 | 下次還記得重要事實 |
| 放哪裡 | 當前 messages | 磁碟或外部資料庫 |
| 怎麼讀 | 最近幾輪直接放進 prompt | 先搜尋，再取少量相關內容 |
| 風險 | prompt 變太長 | 記錯人、記過期資料、刪不乾淨 |

如果使用者改口，舊偏好怎麼辦？選讀[記憶的更新與刪除](../../../resources/agent-memory.md#-一筆-memory-的生命週期)。正式上線前，記憶規則還要說清楚如何取得同意、隔開不同使用者的資料、設定保存期限和留下稽核紀錄。

<details markdown="1">
<summary>常見問題與上線前的準備</summary>

- 不要每句都存；先判斷是否真的值得長期保留。
- 同一事實重複出現時，要去重或更新，不要一直新增。
- 使用者搬家或改偏好時，要讓新記憶取代舊記憶。
- 每位使用者必須有獨立 namespace，不能互相看到資料。
- 使用者要求刪除時，要能找到所有副本並確實刪除。
- 需要完整生命週期時，再評估 Mem0、Letta 或 LangGraph persistence。

</details>

完成後，回到 [C2](../../../stages/06-memory-rag.md) 做成功檢查，再前往 [C3](../../../stages/04-agent-frameworks.md)。
