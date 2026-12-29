<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 核心練習：看見 Agent 裡面發生什麼

**Observability（可觀測性）** 像幫 Agent 裝儀表板：它慢了、錯了或花太多 token 時，你知道是哪一步。

對應 [C4 — Agent 上線工程：可測、可看、可停、可恢復](../../../stages/07-multi-agent-production.md) 核心練習 2。

## 🎯 學習目標

- 認識 **Request ID、Span、Latency、Usage、Error** 五個核心訊號。
- 用同一個 request ID 串起一次工作裡的多個步驟。
- 看懂用量（`usage`）從哪裡來，以及為什麼本機版顯示 `0` 時還不能斷定沒用到 token。

## 先跑不花模型費的測試

第一行用 `uv` 建立這題專用的 Python 3.11 環境。還沒裝過 `uv`，先照[環境準備](../../../resources/setup-guide.md#install-python)安裝，重開終端機後執行 `uv --version`，看看有沒有出現版本號。

在 `examples/stage-7/03-observability` 資料夾開啟 PowerShell。接著依序執行以下指令。macOS／Linux 請用[另一組指令](#macos-linux)。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

兩份測試都出現 `🎉`，表示模擬的成功和失敗案例通過了。測試會檢查步驟、耗時、錯誤和用量的紀錄方式。如果想知道自己的模型會回報哪些用量，可以接著跑本機版。

**C4 的費用**　在本機做這一題或做完全部六題，模型 API 費用都是 **$0**。如果也試了雲端版，這一章的費用就是每次呼叫的費用總和，重跑的也算。

<details markdown="1">
<summary>本機版｜看看 Ollama 回答問題時留下哪些紀錄</summary>

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
ollama pull qwen3.5:4b
.\.venv\Scripts\python.exe starter.py
```

看 `Trace summary` 裡的 `input_tokens` 和 `output_tokens`。兩個數字都從 `0` 開始，收到 `usage` 才會累加。**看到 `0`，也可能是 Ollama 沒回傳用量。** 單看摘要分不出來，所以不能用這個數字估算費用。

Ollama 不收模型 API 費，硬體、電力和時間仍有成本。

</details>

<details markdown="1">
<summary>雲端版｜看看 Anthropic 回報的用量</summary>

程式會請模型算一次 2 + 2，再把回覆中的用量（`usage`）記下來。看畫面上的 `trace`，就能知道這次輸入和輸出各用了多少個 token。

這題預設用 `claude-haiku-4-5-20251001`。按[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)，每百萬個輸入 token 收 1 美元，每百萬個輸出 token 收 5 美元。

如果這個帳戶只用來練習，建議先設較低的[每月支出上限](https://platform.claude.com/docs/en/api/rate-limits)。例如帳戶允許的話，可以先設 1 美元。共用帳戶請先和管理員確認預算，以免調整上限影響其他人。

<small>模型與費率查核 · 2026-12-29 UTC</small>

**PowerShell** 看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe starter_anthropic.py
```

```text
估算費用 = (input_tokens × $1 / 1M) + (output_tokens × $5 / 1M)
```

</details>

<a id="macos-linux"></a>
<details markdown="1">
<summary>macOS／Linux 指令</summary>

先跑測試，再用 Ollama 試一次。本機版不花模型費。

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
./.venv/bin/python test_anthropic.py
ollama pull qwen3.5:4b
./.venv/bin/python starter.py
```

想換成 Claude 試試看，可以接著用下面的指令。這一步會按用量計費，費率在上方的雲端版說明裡。

**Bash** 用 Mac 的話，可以先輸入 `bash` 再按 Enter，切換到 Bash。 看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python starter_anthropic.py
```

</details>

## 五個重要詞

- **Request ID**：一次請求的識別碼，像包裹追蹤號碼。
- **Span**：請求裡的一小步，例如 search 或 llm_call。
- **Latency**：這一步花了多久。
- **Usage** 是模型服務回傳的輸入和輸出 token 數。本機摘要裡的 `0` 也可能是初始值。
- **Error**：失敗的步驟與安全的錯誤類別，例如 `ValueError`；記完仍要把 exception 往上拋，不把可能含 secret 的完整訊息寫進 log。

```text
request_id
├─ span: search      → latency
└─ span: llm_call    → latency + usage + error
```

這份 starter 用小型 `TraceContext` 教原理。正式環境通常使用 OpenTelemetry，再把資料送到觀測平台。

## 只改一件事

在 `starter.py` 找到 `trace_span(ctx, "search")`。把 `search` 改成 `retrieve_context`，再跑一次本機版。看看兩行 `span=` 紀錄。`retrieve_context` 和 `llm_call` 前面的請求編號一樣嗎？摘要裡的 `span_count` 應該是 `2`。

## 成功檢查

- [ ] 一次請求只有一個 request ID。
- [ ] 每個步驟都有名稱與 latency。
- [ ] 空模型回覆會留下 error，再拋出例外。
- [ ] Log 不包含 API key、完整 Prompt 或原始 exception 訊息。

<details markdown="1">
<summary>常見問題與上線前的準備</summary>

正式服務至少要能回答：哪一步慢、哪一種錯誤最多、一次用了多少 token，以及哪個版本開始變差。

常見問題：

- 只記整體時間：看不出 search 還是模型慢。
- 吞掉 exception：外層誤以為成功。應該「記錄後再 raise」。
- 把 Prompt 或原始 exception 訊息全寫入 log：可能洩漏個資、文件或 secret。先記安全的錯誤類別，再做 redaction 與存取控制。
- 紀錄留得越多，儲存費用和隱私風險也越高。可以先決定哪些請求要留紀錄（sampling）、保留多久（retention），以及到期後怎麼刪除。
- 自行換算 token 卻標成 provider usage：估算與供應商欄位要分開命名。

</details>

## 📚 必讀與學習資源

- ⭐⭐⭐⭐⭐ [Langfuse](https://github.com/langfuse/langfuse)：開源 traces、evals 與 prompt 管理。
- ⭐⭐⭐⭐ [Arize Phoenix](https://github.com/Arize-ai/phoenix)：OpenTelemetry 導向的觀測工具；Elastic License 2.0（ELv2）限制對外提供託管服務。
- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **12.2 節** 介紹怎麼評估工具呼叫。之後如果替助手加上工具，還可以記下它選了哪個工具、傳了哪些參數。
- ⭐⭐⭐⭐ [LangSmith](https://smith.langchain.com/)：適合 LangChain／LangGraph 生態。
- ⭐⭐⭐⭐ [Helicone](https://www.helicone.ai/)：可用 proxy 方式收集 LLM 請求資料。
- ⭐⭐⭐⭐ [Datadog LLM Observability](https://www.datadoghq.com/product/llm-observability/)：適合已使用 Datadog APM 的團隊。
- ⭐⭐⭐⭐ [Anthropic Console](https://console.anthropic.com/)：查看 Claude API usage 與帳務資料。

完整清單見 [C4 精選 Projects](../../../stages/07-multi-agent-production.md#-精選-projects)。

<small>套件與連結查核：2026-08-28 UTC。</small>
