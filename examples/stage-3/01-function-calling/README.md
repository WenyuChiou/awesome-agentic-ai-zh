<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 1：讓模型用工具查天氣

對應 [C1 — 工具使用與第一個 Agent Loop](../../../stages/03-tool-use-and-hello-agent.md) 練習 1。

這題只做一件事：模型說「請呼叫 `get_weather`」，你的 Python 程式檢查參數、執行工具，再把結果交回模型。跑完後，你會親眼看到：

`問題 → Tool Call → 程式檢查並執行 → Tool Result → 最後回答`

**Tool Call** 是模型提出的工具請求。**Tool Result** 是你的程式執行後交回去的結果。模型提出請求，不代表它有權直接執行程式。

## 第一個動作

在專案最外層（放著 `stages` 和 `examples` 的資料夾）開啟終端機。新開的視窗要先[啟用 `.venv`](../../../resources/setup-guide.md#stage-3)。貼上這三行，先用模擬的天氣資料跑一次測試。

```powershell
cd examples/stage-3/01-function-calling
python -m pip install -r requirements.txt
python test.py
```

看到 `all pass` 就表示測試通過。接下來選本機或雲端，在同一個視窗繼續。

<a id="path-aollama本機api-費-0"></a>
## 本機版：Ollama（API 費 `$0`）

先打開 Ollama。如果它已經在執行，直接跳到下一段指令。

需要手動啟動時，**另開一個終端機**執行 `ollama serve`。讓那個視窗保持開著。回到剛才跑測試的視窗，下載模型並執行範例。

```powershell
ollama pull qwen2.5:3b
python starter.py
```

天氣工具固定回傳 26°C，方便你核對結果。最後看到 `C1 Exercise 1 Ollama check passed`，就表示模型這次有請程式呼叫天氣工具。

本機版使用 OpenAI Python SDK 連到 `http://localhost:11434/v1`，資料不會送到 OpenAI 雲端。

<a id="path-banthropic需要-api-key"></a>
## 雲端版：Anthropic（需要 API key）

在剛才跑測試的視窗貼上指令。如果你直接跳到這裡，先完成上面的「第一個動作」。

程式預設使用 `claude-haiku-4-5-20251001`，這個名稱指定了模型版本。雲端版也用模擬的天氣資料，固定回傳 26°C。

**預算提醒**　跑一次程式，可以先預留 US$0.05。[Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) 的[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)是每百萬個輸入 token 1 美元、每百萬個輸出 token 5 美元。

按上面的單價，一次請求的費用（美元）約為 `(輸入 token 數 × 1 + 輸出 token 數 × 5) ÷ 1,000,000`。工具說明和系統提示也算輸入。

這題順利跑完，程式會問模型 2 次。第一次請它選工具、填入城市。查到氣溫後，第二次請它寫出回答。可以把兩次的費用加起來，例如 `US$0.001 + US$0.002 = US$0.003`。

C1 第 1–6 題如果只用本機模型，API 費用是 US$0。第 7 題練習串接 MCP 工具，不會呼叫模型。想知道整章花了多少錢，可以把各題的雲端費用加起來，重試也要算進去。換模型時，記得用新模型的單價。

<small>模型 ID 與標準費率核對 · 2026-12-29 UTC</small>

**PowerShell** 看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
python starter_anthropic.py
```

<details markdown="1">
<summary>macOS／Linux 指令</summary>

**Bash** 用 Mac 的話，可以先輸入 `bash` 再按 Enter，切換到 Bash。 看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
python starter_anthropic.py
```

</details>

## 不花錢的自我檢查

這兩個測試使用假的模型回應，不連 Ollama，也不呼叫 Anthropic API：

```powershell
python test.py
python test_anthropic.py
```

你應該看到兩次 `all pass`。測試也會故意送入壞 JSON、多餘欄位與不存在的工具，確認程式會先擋下來。

## 你正在保護什麼

- **Allowlist**：只有 `get_weather` 可以執行；模型亂說別的工具名稱也不行。
- **參數驗證**　兩個版本都要填城市名稱（`city`）。留白或多填一個欄位，都會收到錯誤訊息。本機版還要填 `unit`，值只能是 `celsius`。雲端版只收 `city`。
- **結果配對**：每個結果都帶回原本的 `tool_call_id` 或 `tool_use_id`。
- **錯誤標記**：雲端版失敗時會加上 `is_error: true`，讓模型知道這不是正常結果。

## 完成條件

- [ ] 本機版或雲端版至少成功跑一次。
- [ ] 兩個離線測試都顯示 `all pass`。
- [ ] 你能用自己的話說出「模型只提出請求，程式才真正執行」。
- [ ] 你能指出程式在哪裡檢查工具名稱與參數。

## 官方參考

- [OpenAI Function Calling](https://developers.openai.com/api/docs/guides/function-calling)
- [Anthropic：How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
- [Anthropic：Handle tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)
- [Ollama OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility)

文件與 SDK 查核日：`2026-08-27`。

> 📚 **想看完整章節？** 這裡只教第一個最小迴圈。接著讀：
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **7.5 節** 有工具呼叫的例子。你可以對照剛才的天氣工具，看看程式怎麼把結果交回助手。
> - [Anthropic Tool Use Cookbook](https://github.com/anthropics/claude-cookbooks/tree/main/tool_use)：從單一工具走到多工具的官方 notebook。
> - [C1 精選 Projects](../../../stages/03-tool-use-and-hello-agent.md#-精選-projects)：回到學習地圖挑下一個資源。
