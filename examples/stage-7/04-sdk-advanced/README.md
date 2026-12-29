<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 進階選修：一邊顯示答案，一邊確認 Cache

**串流輸出**（Streaming）讓你在回答寫完前就能讀到前幾個字。**提示詞快取**（Prompt caching）則讓模型服務有機會重用先前處理過的相同開頭，例如一大段重複的指令。

對應 [C4 — Agent 上線工程：可測、可看、可停、可恢復](../../../stages/07-multi-agent-production.md) 選修 B。Streaming 與 Cache 是體驗／成本技巧，不取代 Approval、Checkpoint 或 Recovery。

## 🎯 學習目標

- 量自己的 first-token latency 與 total latency，不照抄固定秒數。
- 正確略過空 chunk，並在整條 stream 都空白時報錯。
- 用 `cache_creation_input_tokens` 與 `cache_read_input_tokens` 判斷實際結果。

## 先跑不花模型費的測試

第一行用 `uv` 建立這題專用的 Python 3.11 環境。還沒裝過 `uv`，先照[環境準備](../../../resources/setup-guide.md#install-python)安裝，重開終端機後執行 `uv --version`，看看有沒有出現版本號。

在 `examples/stage-7/04-sdk-advanced` 資料夾開啟 PowerShell。接著依序執行以下指令。macOS／Linux 請用[另一組指令](#macos-linux)。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

看到兩份 `🎉`，表示程式能處理模擬的串流和空白回覆，也有把 `cache_control` 放進請求。測試沒有呼叫雲端模型，無法證明快取有沒有命中。

**C4 的費用**　在本機做這一題或做完全部六題，模型 API 費用都是 **$0**。如果也試了雲端版，這一章的費用就是每次呼叫的費用總和，重跑的也算。

<details markdown="1">
<summary>本機版｜看看 Ollama 如何分段回覆</summary>

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
ollama pull qwen3.5:4b
.\.venv\Scripts\python.exe starter.py
```

本機版會逐段印出文字，最後的 `Total` 是整段回答花的時間。想量第一段文字等了多久，可以看 `starter.py` 裡的 `stream_to_string()`。它會回傳 `first_token_ms` 和 `total_latency_ms`，預設畫面只顯示總秒數。Ollama 不收模型 API 費，硬體、電力和時間仍有成本。

</details>

<details markdown="1">
<summary>雲端版｜看 Anthropic 怎麼分段回覆，再檢查快取</summary>

一次執行會先送出一個串流請求，再送出兩個快取示範請求，三次都按用量計費。

這題預設用 `claude-haiku-4-5-20251001`。按[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)，每百萬個輸入 token 收 1 美元，每百萬個輸出 token 收 5 美元。

寫入 5 分鐘快取時，每百萬個 token 收 1.25 美元。讀取快取時，每百萬個收 0.10 美元。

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
估算費用 =
  normal_input_tokens × $1 / 1M
  + cache_creation_input_tokens × $1.25 / 1M
  + cache_read_input_tokens × $0.10 / 1M
  + output_tokens × $5 / 1M
```

想知道第二次有沒有讀到快取，可以看 `Call 2` 的 `cache_read` 是否大於 0。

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

## 四個重要詞

- **Chunk**：stream 裡一次到達的一小段文字，不一定剛好是一個 token。
- **First-token latency**：從送出請求到第一段可顯示文字的時間。
- **Total latency**：整份回答完成的時間。
- **Cache breakpoint**：告訴 API「前面這段可以重用」的位置。

雲端範例用 Haiku 4.5，快取門檻是 **4,096 tokens**。程式刻意重複同一段參考文字，讓開頭夠長。畫面顯示的字數和 token 數是兩種單位。要知道有沒有用到快取，請看下面兩個用量欄位。

- 畫面的 `cache_create` 對應 `cache_creation_input_tokens`。大於 0 就表示建立了快取。
- 畫面的 `cache_read` 對應 `cache_read_input_tokens`，大於 0 表示讀到了快取。
- 兩者都是 0 時，這次沒有看到建立或讀取的紀錄。可以再檢查開頭的長度、內容是否相同，以及快取是否已過期。

## 只改一件事

雲端版已經替你換好問題了。`starter_anthropic.py` 第一次問 `2+2`，第二次問 `3+3`，兩次共用同一段 `big_system`。直接比較 `Call 1` 和 `Call 2` 的 `cache_read`，第二次有讀到快取嗎？看同一次執行的結果就好，不必改程式或再付費重跑。

## 成功檢查

- [ ] Streaming 時會逐段印字，不會把 `None` 當文字。
- [ ] 整條 stream 沒有文字時會失敗。
- [ ] 我知道雲端範例為什麼要準備長達 4,096 個 token 以上的相同開頭。
- [ ] 你只根據 usage 說「建立／命中／未觀察到」。

<details markdown="1">
<summary>何時值得 Cache、常見問題</summary>

適合：相同的長 system prompt、tool schema 或參考文件會在短時間內重複使用。

不適合：前綴每次都變、內容太短，或下一次呼叫通常超過 cache TTL。

常見問題：

- `cache_control` 放錯段落：把 breakpoint 放在穩定前綴的結尾。
- 第二次改了前綴：空格、工具順序或模型改變，都可能讓它成為不同 cache。
- 只看理論折扣：同時把 write premium、read tokens、未命中與 output tokens 算進去。
- Streaming 中途斷線：正式 UI 要標示未完成，不能把半份答案當成功。

</details>

## 📚 必讀與學習資源

- ⭐⭐⭐⭐⭐ [Anthropic Prompt caching 官方文件](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)：最低長度、TTL、breakpoint 與 usage 欄位的權威來源。
- ⭐⭐⭐⭐⭐ [Anthropic Pricing](https://platform.claude.com/docs/en/about-claude/pricing)：用當期單價重算，不保存舊的固定帳單。
- ⭐⭐⭐⭐ [Anthropic Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing)：非即時大量工作可再研究 batch。
- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **7.4 節** 也示範串流回覆。你可以對照這題，看看程式怎麼把一小段一小段的文字接成完整的回答。

完整清單見 [C4 精選 Projects](../../../stages/07-multi-agent-production.md#-精選-projects)。

<small>套件、cache 條件與連結查核：2026-08-28 UTC。</small>
