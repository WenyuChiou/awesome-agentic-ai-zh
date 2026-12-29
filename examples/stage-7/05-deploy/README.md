<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 核心練習：把 Agent 放進 FastAPI 與 Docker

這個服務有兩個可以透過 HTTP 呼叫的網址（端點）。用 `/health` 檢查服務有沒有在執行。用 `/chat` 送出問題，取得模型的回答。

對應 [C4 — Agent 上線工程：可測、可看、可停、可恢復](../../../stages/07-multi-agent-production.md) 核心練習 4。先完成 Eval、Observability 與 Safe Execution，再把服務交給別人使用。

## 🎯 學習目標

- 用 **Pydantic** 擋住空白、過長文字與過大的 `max_tokens`。
- `/health` 回傳 `ok`，表示程式還在執行（**liveness**）。它沒有呼叫模型，所以還不知道服務能不能處理真正的請求（**readiness**）。
- 用非 root container、loopback port 與 read-only filesystem 縮小風險。

## 先跑不開 Server 的測試

第一行用 `uv` 建立這題專用的 Python 3.11 環境。還沒裝過 `uv`，先照[環境準備](../../../resources/setup-guide.md#install-python)安裝，重開終端機後執行 `uv --version`，看看有沒有出現版本號。

在 `examples/stage-7/05-deploy` 資料夾開啟 PowerShell，依序執行以下指令。macOS／Linux 請用[另一組指令](#macos-linux)。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

看到兩份 `🎉`，代表 200、422、429、502、503 與輸入界線都有離線測試。TestClient 不會開真實網路 port。

**C4 的費用**　在本機做這一題或做完全部六題，模型 API 費用都是 **$0**。如果也試了雲端版，這一章的費用就是每次呼叫的費用總和，重跑的也算。

<details markdown="1">
<summary>本機版｜讓 FastAPI 把問題交給 Ollama</summary>

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
ollama pull qwen3.5:4b
.\.venv\Scripts\python.exe -m uvicorn starter:app --host 127.0.0.1 --port 8000
```

服務會一直開著。另開一個 PowerShell，送出問題：

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/chat `
  -ContentType "application/json" `
  -Body '{"message":"請用一句話解釋 Agent。","max_tokens":100}'
```

收到回覆後，先看 `answer` 是否回答了問題，再用 `request_id` 對照伺服器紀錄。Ollama 不收模型 API 費，硬體、電力和時間仍有成本。

</details>

<details markdown="1">
<summary>雲端版｜讓 FastAPI 把問題交給 Anthropic</summary>

如果本機版還在執行，可以先按 Ctrl+C 停下來。兩個版本都用連接埠 `8000`。接著可以用上面同一個問題試試雲端版。

只查 `/health` 不會呼叫模型。每次把問題送到 `/chat` 並通過檢查後，程式才會請模型回答，按用量計費。

這題預設用 `claude-haiku-4-5-20251001`。按[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)，每百萬個輸入 token 收 1 美元，每百萬個輸出 token 收 5 美元。

如果這個帳戶只用來練習，建議先設較低的[每月支出上限](https://platform.claude.com/docs/en/api/rate-limits)。例如帳戶允許的話，可以先設 1 美元。共用帳戶請先和管理員確認預算，以免調整上限影響其他人。

<small>模型與費率查核 · 2026-12-29 UTC</small>

**PowerShell** 看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe -m uvicorn starter_anthropic:app --host 127.0.0.1 --port 8000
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
./.venv/bin/python -m uvicorn starter:app --host 127.0.0.1 --port 8000
```

服務會一直開著。另開一個終端機，送出問題：

```bash
curl -s -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"請用一句話解釋 Agent。","max_tokens":100}'
```

想換成 Claude 試試看，可以在啟動本機版的終端機按 Ctrl+C，讓出連接埠 `8000`。設定金鑰並啟動雲端版後，再送一次上面的請求，會依用量計費。

**Bash** 用 Mac 的話，可以先輸入 `bash` 再按 Enter，切換到 Bash。 看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python -m uvicorn starter_anthropic:app --host 127.0.0.1 --port 8000
```

</details>

## 五個重要詞

- **Endpoint**：服務對外提供的一個入口，例如 `POST /chat`。
- **Schema validation**：先檢查輸入形狀與範圍，不合規就回 422。
- **Liveness** 用來確認程式還在執行。`/health` 裡的 `model` 只列出設定的模型名稱。
- **Request ID** 是每次請求的編號。你可以用它查到 `chat()` 這次花了多久。紀錄裡不會留下完整的提示詞。
- **Non-root container**：container 內的程序不是系統管理員，能減少部分傷害。

| 狀況 | HTTP code | 呼叫端怎麼做 |
|---|---:|---|
| 成功回答 | 200 | 使用答案 |
| 輸入缺少或超出範圍 | 422 | 修正 request，不要重試原資料 |
| 供應商限流 | 429 | 等候並依 `Retry-After`／backoff 重試 |
| 模型回空答案 | 502 | 記錄並有限次重試或轉人工 |
| 上游連線失敗 | 503 | 稍後有限次重試 |
| 未預期的程式錯誤 | 500 | 告警並修程式 |

## 只改一件事

在本機版的 `/chat` 請求裡，把 `max_tokens` 從 `100` 改成 `1001`。上限是 `1000`，所以應該收到 `422`。可以在伺服器視窗核對狀態碼。

**模型收到請求了嗎？** 兩份測試都有 `test_chat_rejects_excessive_max_tokens`。看到 `422`，只知道這份輸入被拒絕了。程式會不會已經問過模型？想確認呼叫次數，可以在 `test.py` 裡用 `patch("starter.agent_call")` 模擬模型呼叫。送出同一份請求後，用 `assert_not_called()` 確認呼叫次數為 0。

## 成功檢查

- [ ] 我能在 `health()` 裡找到回傳的狀態和模型名稱，確認 `/health` 沒有呼叫 Ollama 或 Anthropic。
- [ ] 空白 message、4,001 字元和 `max_tokens=1001` 都被拒絕。
- [ ] Log 有 request ID，但沒有完整使用者 Prompt 或 API key。
- [ ] 你知道 Docker 設定只是縮小風險，不能把它當成 sandbox。

<details markdown="1">
<summary>用較安全的預設值啟動 Docker</summary>

```powershell
docker build -t stage7-agent-api .
```

本機版（Ollama）：

```powershell
docker run --rm --read-only --tmpfs /tmp `
  -p 127.0.0.1:8000:8000 `
  -e OLLAMA_API_BASE=http://host.docker.internal:11434/v1 `
  stage7-agent-api
```

雲端版（Anthropic）：

```powershell
docker run --rm --read-only --tmpfs /tmp `
  -p 127.0.0.1:8000:8000 `
  -e ANTHROPIC_API_KEY `
  stage7-agent-api `
  uvicorn starter_anthropic:app --host 0.0.0.0 --port 8000
```

macOS／Linux 用這兩段。第一段連到本機的 Ollama，第二段用 Claude。

```bash
docker run --rm --read-only --tmpfs /tmp \
  --add-host=host.docker.internal:host-gateway \
  -p 127.0.0.1:8000:8000 \
  -e OLLAMA_API_BASE=http://host.docker.internal:11434/v1 \
  stage7-agent-api
```

```bash
docker run --rm --read-only --tmpfs /tmp \
  -p 127.0.0.1:8000:8000 \
  -e ANTHROPIC_API_KEY \
  stage7-agent-api \
  uvicorn starter_anthropic:app --host 0.0.0.0 --port 8000
```

在 Linux 上，Ollama 預設只收本機連線，容器會連不到。先照 [Ollama 說明](https://docs.ollama.com/faq)設定 `OLLAMA_HOST`，並用防火牆擋住外面的連線。

這些設定提供非 root、loopback port 與 read-only filesystem。仍不能把它當成 sandbox，也沒有替你加入 TLS、authentication、authorization、rate limit、egress policy 或 secret manager。

</details>

<details markdown="1">
<summary>常見問題與上線前的準備</summary>

- 對外服務先加 authentication、authorization、TLS 與 rate limit。
- liveness 保持便宜；若需要 readiness，另做有 timeout 和快取的依賴檢查。
- API key 放 secret manager 或受保護的環境變數，不寫進 image、程式或 README。
- 設定 request body、併發、timeout、重試與每日 token 上限。
- 需要 streaming 時，用 SSE／WebSocket 並處理中斷與取消。
- 正式部署前掃描 image 與 Python dependencies，再鎖定可重現版本。

</details>

## 📚 必讀與學習資源

- ⭐⭐⭐⭐⭐ [FastAPI 官方教學](https://fastapi.tiangolo.com/tutorial/)：schema、errors、dependencies 與部署的第一手文件。
- ⭐⭐⭐⭐⭐ [Dockerfile best practices](https://docs.docker.com/build/building/best-practices/)：建立較小、可更新且非 root 的 image。
- ⭐⭐⭐⭐⭐ [Docker port publishing](https://docs.docker.com/engine/network/port-publishing/)：理解為什麼 `127.0.0.1:8000:8000` 比預設公開所有介面更保守。
- ⭐⭐⭐⭐ [`awesome-harness-engineering`](https://github.com/ai-boost/awesome-harness-engineering)：需要更多 harness pattern 時使用。
- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **13.1 節** 用旅行助手介紹 FastAPI。從使用者送出問題開始，看看哪個步驟負責檢查收到的資料。

完整清單見 [C4 精選 Projects](../../../stages/07-multi-agent-production.md#-精選-projects)。

<small>套件、部署文件與連結查核：2026-08-28 UTC。</small>
