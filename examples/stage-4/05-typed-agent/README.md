<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 5：答案格式不對，就擋下來（Pydantic AI）

對應 [C3 — Workflow Graph 與 Agent 框架](../../../stages/04-agent-frameworks.md) 練習 5。
> 🎓 在專案的 `examples/stage-4/05-typed-agent` 資料夾開終端機，照下面的指令裝好套件，先執行離線測試。只改一個地方，再重新執行測試。檔案不需要改名，也不需要整份重寫。想看模型怎麼回答，再啟動本機模型。[怎麼用這份教材](../../../docs/HOW_TO_USE.md)

> 📚 **想學得更深？** 這裡只示範重點。想看分章節的教材，可以接著讀：
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **6.3 節** 用 AgentScope 做了一個狼人殺遊戲。你可以看看程式怎麼規定每個角色要用什麼格式回答。
> - [Pydantic AI 官方文件](https://ai.pydantic.dev/) + [Instructor library](https://github.com/567-labs/instructor)（另一個讓模型照格式回答的套件）
> - 更多教材看 [C3 精選 Projects](../../../stages/04-agent-frameworks.md#-精選-projects)


## 任務

回答問題時，助手還要說自己有多大把握。這題規定它用 **`AnswerWithConfidence`** 這個格式回傳答案和信心分數。

```python
class AnswerWithConfidence(BaseModel):
    answer: str
    confidence: float = Field(ge=0.0, le=1.0) # 執行時檢查有沒有在 0–1 之間
    sources: list[str]
```

Pydantic AI 會做 **格式檢查**（schema validation）。`test.py` 裡有一題把 `confidence` 填成 `1.1`，超過上限 1，程式就會擋下來。要是填 `0.9`，卻把台北寫成另一個城市呢？**格式可以通過，城市名稱還得自己核對。**

<a id="怎麼跑--兩條路徑"></a>
## 怎麼跑 — 兩種版本

> ⚠️ **每個練習都需要自己的 Python 3.11 虛擬環境（`.venv`）。** 不同框架可能需要不同版本的套件。請只安裝這一題的 `requirements.txt`，不要合併其他練習的套件清單。

<a id="path-a默認本機免費"></a>
### 本機版（預設、免費）

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
ollama pull qwen2.5:3b
.\.venv\Scripts\python.exe starter.py
```

**C3 的費用**　在本機做這一題或做完全部五題，模型 API 費用都是 **$0**。如果程式需要重試，你要多等一下，電腦也會多耗點電。

<a id="path-banthropic比較雲端結果"></a>
### 雲端版（Anthropic、拿來比較）

如果改用雲端版，這題預設用的是 `claude-haiku-4-5-20251001`。按[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)，每百萬個輸入 token 收 1 美元，每百萬個輸出 token 收 5 美元。假設一次輸入 2,000 個 token、輸出 1,000 個，這次約花 `(2,000 × 1 + 1,000 × 5) ÷ 1,000,000 = US$0.007`。

回答的格式不符合要求時，程式可能會再問一次。第一次試這題，可以先預留 **US$0.05**，實際費用依用量而定。想算整章花了多少錢，可以把五題的雲端費用加起來，重試也要算進去。

<small>模型與費率查核 · 2026-12-29 UTC</small>

**PowerShell** 看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe starter_anthropic.py
```

<details markdown="1">
<summary>macOS／Linux 指令與查核資訊</summary>

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
ollama pull qwen2.5:3b
./.venv/bin/python starter.py
```

用 Mac 的話，可以先輸入 `bash` 再按 Enter，切換到 Bash。 想換成 Claude 試試看，可以在 Bash 依序執行下面兩行。看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python starter_anthropic.py
```

官方來源：[Pydantic AI output](https://ai.pydantic.dev/output/)｜[Pydantic AI testing](https://ai.pydantic.dev/testing/)｜[Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>套件與官方連結查核：2026-08-28 UTC。</small>
</details>

## 不花錢驗證程式邏輯

```powershell
.\.venv\Scripts\python.exe test.py # 用官方的 TestModel 檢查格式規則
.\.venv\Scripts\python.exe test_anthropic.py # 雲端版的設定，格式規則相同
```

`test.py` 用 Pydantic AI 官方的 `TestModel` 代替真的模型，不會呼叫 API。它確認格式不對會被擋下來，例如信心分數超過 1、型別不對、答案空白或沒有列來源。

<a id="為什麼-type-safe-agent-重要"></a>
## 為什麼要規定答案的格式

```
C1 練習 6：格式寫在工具規格裡，給模型看
    模型看得到，但不一定照做

C3 練習 5：格式寫在程式裡，由程式檢查
    沒照格式 → 擋下來 → 請模型重答
    最後收到的答案，格式都合格
    內容對不對，還是要另外查
```

做成真的產品時，差別在這裡：

| 模型的回答 | 格式只寫在提示詞裡 | 用 Pydantic AI |
|---|---|---|
| 少了一個欄位 | 你的程式要自己處理 | 自動重試，最多到你設定的次數 |
| 型別錯（`confidence="high"`） | 後面的程式可能出錯停掉 | 擋下來（`ValidationError`），再試一次 |
| 超出範圍（`confidence=1.5`） | 後面的程式拿到錯的數字 | 擋下來，再試一次 |
| 多了欄位 | 看你的程式怎麼讀 | 看 Pydantic 的格式怎麼設定 |

**什麼時候用**：後面的程式要讀固定欄位時，就規定格式。C1 練習 6 教你怎麼寫規格，這一題讓程式照規格檢查。內容是不是真的，還是要查證。

## Pydantic AI 核心觀念

<a id="agent--output_type"></a>
### 規定輸出格式（`output_type`）

```python
agent = Agent(
    model=...,
    output_type=AnswerWithConfidence, # ← 規定模型照這個格式回答
    system_prompt="..."
)
result = agent.run_sync(question)
answer: AnswerWithConfidence = result.output # 已經通過檢查
```

**重試成功，答案就一定對嗎？** 框架會把格式告訴模型，收到答案後檢查格式，必要時依設定重試。通過格式檢查，還是不能證明答案正確。

<a id="field-constraints"></a>
### 規定數字的範圍（`Field`）

```python
confidence: float = Field(ge=0.0, le=1.0, description="...")
```

`ge` 是大於或等於，`le` 是小於或等於。`confidence` 可以填 0 到 1 之間的數，包含 0 和 1。填 `1.5` 就超過上限，Pydantic 會回報 `ValidationError`。這個範例最多再試 2 次。

<a id="自動-retry"></a>
### 格式不對就重試（`retries`）

```python
Agent(..., retries=2) # 第一次回答後，最多再試 2 次
```

格式不對時，Pydantic AI 會把錯誤訊息交回模型，請它重答。兩個版本都用 `starter.py` 裡的 `build_agent()`。想多給一次機會，可以把 `retries=2` 改成 `retries=3`。

<a id="兩個-path-觀察重點"></a>
## 兩種版本的觀察重點

範例只印出最後的答案。要比較第一次回答就符合格式的比例和實際重試次數，還需要另外記錄每次請求。

| 看什麼 | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| 第一次就照格式回答 | 用同一組題目測 | 用同一組題目測 |
| 重試了幾次 | 記下實際次數 | 記下實際次數 |
| 信心分數在 0–1 之間 | Pydantic 會檢查 | Pydantic 會檢查 |
| 來源是一份清單 | Pydantic 會檢查 | Pydantic 會檢查 |
| 費用 | 看 tokens 和重試次數 | 模型 API $0 |

**這題的重點**：比較模型時，成功率、重試次數、等多久和花多少錢要一起看。不要只看 token 單價，也不要以為大模型重試少，就一定比較省。

## 常見坑

- **格式太複雜**：一層包一層，模型越難填對，你也越難維護。先留最少的欄位，測過再決定要不要拆開
- **沒寫 `description`**：`Field(...)` 少了 `description=`，模型不知道這一欄要填什麼，容易填錯
- **`retries=0`**：第一次格式不對就直接報錯。要重試幾次，看你能花多少錢、能等多久，但一定要有上限
- **小模型遇上複雜的格式**：qwen2.5:3b 可能重試好幾次還是不對。換大一點的模型，或把格式改簡單

## 想看更聰明的答案？

```powershell
$env:MODEL="claude-sonnet-5"; .\.venv\Scripts\python.exe starter_anthropic.py
$env:MODEL="qwen2.5:7b"; .\.venv\Scripts\python.exe starter.py
```

`MODEL` 會一直留在這個終端機。想換回預設，執行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="qwen2.5:7b"` 設定，用 `unset MODEL` 換回預設。

## 延伸

- **加上工具**：在函式上面加 `@agent.tool`，助手就能先用工具，再照格式回答
- **邊跑邊檢查**：用 `agent.run_stream(...)`
- **換模型比較**：同一個格式拿 Claude、GPT、Gemini 和本機模型各跑一次，比較通過率、重試次數和費用
- **做成網路服務**：搭配 FastAPI，通過檢查的答案可以直接當成 API 的回應
