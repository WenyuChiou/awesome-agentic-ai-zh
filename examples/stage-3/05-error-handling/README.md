<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 5：工具逾時了，怎麼辦？

對應 [C1 — 工具使用與第一個 Agent Loop](../../../stages/03-tool-use-and-hello-agent.md) 練習 5。
> 🎓 **學習模式**：先執行提供的 `starter.py`（`python starter.py`），再只改一個小地方，然後重新執行既有測試 `python test.py`。如果測試失敗，就撤銷或修正這一個改動，再試一次。不需要改名檔案，也不需要整份解答重寫。完整方法看 [`docs/HOW_TO_USE.md`](../../../docs/HOW_TO_USE.md)。

> 📚 **先找第一次查天氣的結果。** 讀讀 `error` 和 `retry_hint`，再看助手下一步做了什麼。
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents)　分章節的中文教材。**本練習對應 hello-agents 的 Extra Chapter 錯誤處理 / circuit breaker**
> - [規則 5 結構化錯誤回傳](../../../resources/schema-design-cheatsheet.md)（本 repo 既有 cheatsheet）
> - 完整 references 見 [C1 精選 Projects](../../../stages/03-tool-use-and-hello-agent.md#-精選-projects)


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
ollama pull qwen2.5:3b
python starter.py
```

預算：**$0 API 費用**；不包含硬體、記憶體與電力成本。

<a id="path-banthropic雲端比較"></a>
### 雲端版（Anthropic、拿來比較）

```powershell
pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "your-key"
python starter_anthropic.py
```

預算：每次先保留 **$0.10**。實際費用依 `輸入 tokens × $1 / 1,000,000 + 輸出 tokens × $5 / 1,000,000` 計算，Tool Use 還會加入 prompt tokens；價格查核日：`2026-08-27`。

預期看到（本機版，理想 retry 走法）：

```
❓ 問題：Will it rain in Taipei today?（using Ollama qwen2.5:3b）
------------------------------------------------------------
[step 0] tool: fetch_weather({'city': 'Taipei'}) → {'error': 'network timeout', 'retry_hint': 'try again in 1s'}
[step 1] tool: fetch_weather({'city': 'Taipei'}) → {'city': 'Taipei', 'forecast': 'rain', 'temperature_c': 24}
------------------------------------------------------------
✅ 最終答案：It will rain in Taipei today (24°C).
✅ 練習 5 通過 — 你已用本機 qwen2.5:3b 看見 tool error 在 ReAct loop 裡是 data 不是 exception、$0/run
```

## 不花錢驗證程式邏輯（mock-based）

```powershell
python test.py # 測本機版 starter.py
python test_anthropic.py # 測雲端版 starter_anthropic.py
```

兩條 test 都用 `unittest.mock`、不打真 API、$0/run。

## 設計提醒

錯誤也應該是結構化資料，讓 LLM 有 context 做決策：

| Bad | Good |
|---|---|
| `raise Exception("failed")` | `return {"error": "network timeout", "retry_hint": "try again in 1s"}` |
| `return "failed"` | `return {"error": "...", "category": "transient", "retry_hint": "..."}` |
| 無限 retry | `max_iter` safety + 業務層 retry quota |

只回傳 `"failed"` 讓模型不知道下一步；加入 `retry_hint`、錯誤類型與可恢復建議，模型才有足夠 context 做決策。retry 次數也要有限制，否則 agent 會在壞掉的工具前面無限打轉。

<a id="兩個-path-觀察重點"></a>
## 兩種版本的觀察重點

**模型收到 `retry_hint` 後做了什麼？** 用相同的提示詞、錯誤訊息和測試題，記錄它是照建議重試、忽略提示，還是直接停止。C4 會說明如何用這些評測結果挑選上線的模型。

| 觀察項 | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| 看到 retry_hint 就 retry | 用固定 eval 測量 | 用固定 eval 測量 |
| 連續失敗後 graceful end | 用固定 eval 測量 | 用固定 eval 測量 |
| 錯誤類型分流（transient vs permanent） | 用固定 eval 測量 | 用固定 eval 測量 |

## 想看更聰明的答案？

預設用固定 ID `claude-haiku-4-5-20251001`。想比較 sonnet 時：

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

或在本機版換更大 model：

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
```

`MODEL` 會一直留在這個終端機。想換回預設，執行 `Remove-Item Env:MODEL`（macOS／Linux 用 `unset MODEL`）。

## 延伸

- **加 retry quota**：在 loop 加 `error_count`、超過 N 次就放棄
- **加上斷路器（circuit breaker）。** 查天氣接連失敗，就暫停一會兒。要是每個人都立刻重試，天氣服務會收到更多請求，更難恢復。
- **錯誤分類**：transient（429 / connection）vs permanent（401 / 400）、不同處理
- **Production 級**：看 [`../../stage-1/05-error-handling/`](../../stage-1/05-error-handling/) 的 API-level retry wrapper（exponential backoff + jitter）
