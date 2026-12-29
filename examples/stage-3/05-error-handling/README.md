<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 5：工具逾時了，怎麼辦？

對應 [C1 — 工具使用與第一個 Agent Loop](../../../stages/03-tool-use-and-hello-agent.md) 練習 5。
> 🎓 在專案最外層開終端機，先[啟用 `.venv`](../../../resources/setup-guide.md#stage-3)，再輸入 `cd examples/stage-3/05-error-handling`。照下面的指令裝好套件，先執行離線測試。只改一個地方，再重新執行測試。檔案不需要改名，也不需要整份重寫。想看模型怎麼回答，再啟動本機模型。[怎麼用這份教材](../../../docs/HOW_TO_USE.md)

> 📚 **先找第一次查天氣的結果。** 讀讀 `error` 和 `retry_hint`，再看助手下一步做了什麼。
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **Extra09** 記錄了作者遇過的問題。例如，工具連續失敗時，可以暫時停用，以免助手一直重試。
> - [規則 5 結構化錯誤回傳](../../../resources/schema-design-cheatsheet.md)（本專案的速查表）
> - 更多教材看 [C1 精選 Projects](../../../stages/03-tool-use-and-hello-agent.md#-精選-projects)


## 為什麼這題重要

查天氣時連線逾時，助手會怎麼做？這題讓 `fetch_weather(city)` 第一次回傳**錯誤訊息和重試建議**（`{"error": "network timeout", "retry_hint": "try again in 1s"}`），第二次才成功。觀察 ReAct 迴圈把訊息交給模型後，模型會重試、改問法，還是停止。

**這題把預期的工具錯誤放進字典（dict）回傳**，讓模型看得到原因。直接拋出例外（raise）卻沒有處理，程式就會中斷。

<a id="怎麼跑--兩條路徑"></a>
## 怎麼跑 — 兩種版本

<a id="path-a默認本機免費"></a>
### 本機版（預設、免費）

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
pip install -r requirements.txt
python test.py
ollama pull qwen2.5:3b
python starter.py
```

預算：**$0 API 費用**；不包含硬體、記憶體與電力成本。

<a id="path-banthropic雲端比較"></a>
### 雲端版（Anthropic、拿來比較）

**預算提醒**　跑一次程式，可以先預留 US$0.10。[Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) 的[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)是每百萬個輸入 token 1 美元、每百萬個輸出 token 5 美元。

按上面的單價，一次請求的費用（美元）約為 `(輸入 token 數 × 1 + 輸出 token 數 × 5) ÷ 1,000,000`。工具說明和系統提示也算輸入。

這題刻意讓天氣工具第一次查詢失敗。程式會把錯誤交給模型，請它決定下一步。每輪問模型 1 次，預設最多跑 5 輪。估算這次花費時，也要算進處理錯誤的那一輪。

C1 第 1–6 題如果只用本機模型，API 費用是 US$0。第 7 題練習串接 MCP 工具，不會呼叫模型。想知道整章花了多少錢，可以把各題的雲端費用加起來，重試也要算進去。換模型時，記得用新模型的單價。

<small>模型 ID 與標準費率核對 · 2026-12-29 UTC</small>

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

預期看到（本機版，模型有照建議重試時）：

```
❓ 問題：Will it rain in Taipei today?（using Ollama qwen2.5:3b）
------------------------------------------------------------
[step 0] tool: fetch_weather({'city': 'Taipei'}) → {'error': 'network timeout', 'retry_hint': 'try again in 1s'}
[step 1] tool: fetch_weather({'city': 'Taipei'}) → {'city': 'Taipei', 'forecast': 'rain', 'temperature_c': 24}
------------------------------------------------------------
✅ 最終答案：It will rain in Taipei today (24°C).
✅ 練習 5 通過 — 你已用本機 qwen2.5:3b 看見 tool error 在 ReAct loop 裡是 data 不是 exception、$0/run
```

<a id="不花錢驗證程式邏輯mock-based"></a>
## 不花錢驗證程式邏輯

```powershell
python test.py # 測本機版 starter.py
python test_anthropic.py # 測雲端版 starter_anthropic.py
```

兩支測試都用 `unittest.mock`，不會呼叫真的 API，費用是 $0。

## 設計提醒

錯誤也要寫清楚，模型才知道下一步怎麼做：

| 不清楚的寫法 | 清楚的寫法 |
|---|---|
| `raise Exception("failed")` | `return {"error": "network timeout", "retry_hint": "try again in 1s"}` |
| `return "failed"` | `return {"error": "...", "category": "transient", "retry_hint": "..."}` |
| 失敗就一直重試 | `max_iter` 限制總輪數，再限制同一個工具最多重試幾次 |

只回 `"failed"`，模型不知道該重試還是放棄。加上錯誤類型和 `retry_hint`，它才能判斷。重試次數也要設上限，不然助手會一直卡在壞掉的工具前面。

<a id="兩個-path-觀察重點"></a>
## 兩種版本的觀察重點

**模型收到 `retry_hint` 後做了什麼？** 用相同的提示詞、錯誤訊息和測試題，記錄它是照建議重試、忽略提示，還是直接停止。C4 會說明如何用這些評測結果挑選上線的模型。

| 看什麼 | 怎麼試 |
|---|---|
| 會不會照 `retry_hint` 重試 | 直接跑一次，看第一次失敗後有沒有再查 |
| 一直失敗時會不會停 | 把 `starter.py` 最下面的 `[True, False]` 改成五個 `True`，看它會老實說查不到，還是編一個天氣 |
| 分不分得出兩種錯誤 | 先改回 `[True, False]`，再把 `network timeout` 改成 `permission denied`，拿掉 `retry_hint`，看它還會不會重試 |

比較前兩次執行的 `tool:` 紀錄。哪一次真的查到了 `temperature_c`？如果只看到錯誤，助手能根據什麼報出氣溫？

## 想看更聰明的答案？

預設用固定的型號 `claude-haiku-4-5-20251001`。想比較 Sonnet 時：

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

或在本機版換大一點的模型：

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
```

`MODEL` 會一直留在這個終端機。想換回預設，執行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="qwen2.5:7b"` 設定，用 `unset MODEL` 換回預設。

## 延伸

- **限制重試次數**：在迴圈裡加 `error_count`，失敗超過幾次就放棄
- **加上斷路器（circuit breaker）。** 查天氣接連失敗，就暫停一會兒。要是每個人都立刻重試，天氣服務會收到更多請求，更難恢復。
- **把錯誤分成兩種**：暫時的（429 請求太多、連線失敗）等一下再試；不會自己好的（401 沒有權限、400 請求寫錯）就別重試
- **正式上線要更完整**：看 [`../../stage-1/05-error-handling/`](../../stage-1/05-error-handling/)。每次重試多等一會兒，再加一點隨機時間，避免大家同時重試
