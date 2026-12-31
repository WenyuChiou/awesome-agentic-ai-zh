<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 5：錯誤處理與自動重試

對應 [Stage 1 — 認識語言模型](../../../stages/01-llm-basics.md) 練習 5。
> 🎓 在專案的 `examples/stage-1/05-error-handling` 資料夾開終端機，照下面的指令裝好套件，先執行離線測試。只改一個地方，再重新執行測試。檔案不需要改名，也不需要整份重寫。想看模型怎麼回答，再啟動本機模型。[怎麼用這份教材](../../../docs/HOW_TO_USE.md)


## 為什麼這題重要

在 C1 之後的章節，助手可能要多次呼叫 API。遇到錯誤時，先找出原因，再決定要不要重試。

- 請求過於頻繁（Rate limit，429）。先查看服務的用量限制。
- 連線突然中斷（connection reset）。先確認網路已恢復。
- 驗證失敗（401）。檢查 API 金鑰是否正確，換過金鑰後也要更新設定。
- 請求有誤（400）。可能是對話紀錄太長，先看錯誤訊息怎麼說。

**什麼時候值得重試？** 暫時超出速率限制或網路中斷，可以等一下再試。金鑰錯誤或內容太長，就要先修正請求。

<a id="怎麼跑--兩條路徑"></a>
## 怎麼跑 — 兩種版本

<a id="path-a默認本機免費"></a>
### 本機版（預設，免費）

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

`starter.py` 會先試著連到一個沒人回應的連接埠。看到 `APIConnectionError` 是預期結果。接著，程式會連到 Ollama，請模型回一個表情符號。這次有收到回覆嗎？

```powershell
pip install -r requirements.txt
python test.py
ollama pull gemma4:e4b
python starter.py
```

**預算**　程式最後會把一段很長的文字交給 Ollama，看看它怎麼處理。這一章如果只用本機的 Ollama，模型 API 費用是 US$0，仍會用到電腦資源和電力。如果也試了雲端版，整章的費用要把各家的請求和重試都算進去。

用 `uv` 裝 Python 的話，跳過 `pip` 那行，把 `python` 都換成 `uv run --python 3.12 --with-requirements requirements.txt python`。

<a id="path-banthropic想看真實-cloud-錯誤"></a>
### 雲端版（Anthropic，看真的出錯時的樣子）

雲端版先故意用錯誤的金鑰。看到 `AuthenticationError` 後，程式才會用你設定的金鑰請模型回一個表情符號。最後再測試過長的輸入。

**預算**　情境 2 會請 `claude-haiku-4-5` 回一個表情符號。[Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) 的[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)是每百萬個輸入 token 1 美元、每百萬個輸出 token 5 美元。

假設這次輸入 100 個 token、輸出 30 個，費用約為 `(100 × 1 + 30 × 5) ÷ 1,000,000 = US$0.00025`。同樣用量跑兩次約 US$0.0005。這只算情境 2。整次練習的費用，要把每一筆收費加起來，重試時產生的費用也算。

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

本機版會印出類似這樣的結果：

```
[情境 1] 故意連到一個沒人回應的連接埠
  ✅ 抓到 APIConnectionError
  💡 上線時：等一下再試。網路中斷通常是暫時的

[情境 2] 正常問一次，失敗會自動重試（要先打開 Ollama）
  ✅ 成功，收到回答：👋

[情境 3] 內容太長，超過模型一次讀得下的量
  ⚠ Ollama 沒有報錯，可能直接切掉了一部分。雲端通常會回 400

✅ 練習 5 完成：連線中斷可以重試，金鑰錯誤要先修正。費用 $0
```

<a id="不花錢驗證程式邏輯不需真的斷網"></a>
## 不花錢測試（不用真的斷網）

```powershell
python test.py            # 測本機版
python test_anthropic.py  # 測雲端版
```

6 個 test 都用 `unittest.mock` 做出假錯誤，等待時間也是假的，馬上就跑完。中間的 `⚠ attempt … fail` 就是這些假錯誤，不用處理。

```
✅ test_no_retry_when_success_first_time
✅ test_retry_on_connection_error_then_success
✅ test_retry_on_rate_limit
✅ test_raise_after_max_attempts
✅ test_no_retry_on_auth_error
✅ test_exponential_backoff_delays

🎉 all pass — 該重試的有重試，不該重試的馬上停
```

> **為什麼先用本機練習？** 本機的 Ollama 沒有用量限制，看不到真的 429 錯誤。測試改用假錯誤，馬上就能重現，也不用花錢。

<a id="程式結構走查"></a>
## 程式在做什麼

| 段 | 在做什麼 |
|---|---|
| `RETRIABLE = (APIConnectionError, RateLimitError)` | 只有這兩種錯誤值得重試，其他的直接停 |
| `with_retry(fn, ...)` | 失敗後等 1、2、4 秒再試（各加一點隨機時間），最多重試 3 次 |
| `demo_bad_key()` | 故意出錯。本機版連到沒人回應的連接埠，雲端版用錯的金鑰 |
| `demo_with_retry()` | 正常問一次，應該第一次就成功 |
| `demo_too_long_prompt()` | 丟一段超長的內容，看會發生什麼事 |

<a id="兩個-sdk-的-exception-class-對應表"></a>
## 兩個 SDK 的錯誤名稱對照

| Anthropic SDK | OpenAI SDK（Ollama 也用這個） | 意思 | 要重試嗎？ |
|---|---|---|---|
| `anthropic.APIConnectionError` | `openai.APIConnectionError` | 網路連不上 | ✅ |
| `anthropic.RateLimitError` | `openai.RateLimitError` | 請求太頻繁（429） | ✅ |
| `anthropic.AuthenticationError` | `openai.AuthenticationError` | 金鑰錯誤（401） | ❌ |
| `anthropic.APIStatusError` | `openai.APIStatusError` | 其他 HTTP 錯誤 | 看狀態碼 |

兩邊的錯誤名稱一樣，重試的寫法也相同。換 SDK 時，改 `import` 那幾行就好。

## 常見坑

1. **不分錯誤一律重試**：金鑰打錯（401）時，試幾次都還是 401，只是白等。所以程式用 `RETRIABLE` 列出值得重試的錯誤。
2. **大家同時重試**：1000 個程式同時被擋，1 秒後又一起重試，就會再被擋一次。用 `random.uniform(0, 0.3)` 讓每個程式多等一點點，時間就會錯開（jitter）。
3. **先算要等多久。** 本例的 `max_attempts=4` 包含第一次嘗試，最多再試 3 次。假設改成重試 8 次，從 1 秒起，每次等候時間加倍，光是等待就要 `1+2+4+8+16+32+64+128 = 255` 秒，還沒算隨機增加的時間（jitter）。
4. **沒記下試了幾次**：正式上線時，把重試次數記下來，突然變多就發通知。這樣才知道服務出了問題。
5. **沒看 `Retry-After`**：被限速時，服務會在這個欄位告訴你要等多久。SDK 會自動處理。自己寫重試時別漏掉。

## 延伸

- **換一種隨機等待**：試試 [decorrelated jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)，每個程式等的時間會更分散。
- **連續失敗就先停一陣子**：這種做法叫斷路器（circuit breaker）。連續失敗幾次後，先暫停呼叫。
- **改用 [tenacity](https://github.com/jd/tenacity)**：正式上線時，用現成的套件比自己寫重試可靠。
- **不同錯誤等不同時間**：429、500、502、503 可以分開設定。
- **工具出錯怎麼辦？** 看 [C1 的錯誤處理範例](../../stage-3/05-error-handling/)。把錯誤整理好交給模型，讓它決定下一步。
