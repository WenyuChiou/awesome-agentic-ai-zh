<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 6：工具說明寫清楚，差多少？

對應 [C1 — 工具使用與第一個 Agent Loop](../../../stages/03-tool-use-and-hello-agent.md) 練習 6。
> 🎓 在專案最外層開終端機，先[啟用 `.venv`](../../../resources/setup-guide.md#stage-3)，再輸入 `cd examples/stage-3/06-schema-design`。照下面的指令裝好套件，先執行離線測試。只改一個地方，再重新執行測試。檔案不需要改名，也不需要整份重寫。想看模型怎麼回答，再啟動本機模型。[怎麼用這份教材](../../../docs/HOW_TO_USE.md)

> 📚 **先比較兩份工具說明。** 在 `starter_bad.py` 和 `starter_good.py` 找到 `convert_temperature`。哪一份寫清楚了要傳入的溫度和單位？
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 [Extra08 — 如何寫出好的 Skill](https://github.com/datawhalechina/hello-agents/blob/main/Extra-Chapter/Extra08-如何写出好的Skill.md) 也談到說明怎麼寫。你可以比較一下，助手怎麼知道何時該用某個工具或技能？
> - [OpenAI 的 Function Calling 說明](https://developers.openai.com/api/docs/guides/function-calling) + [工具規格速查表](../../../resources/schema-design-cheatsheet.md)
> - 更多教材看 [C1 精選 Projects](../../../stages/03-tool-use-and-hello-agent.md#-精選-projects)


## 為什麼這題重要

同樣問「攝氏 32 度是華氏幾度？」，模型會選哪個工具？工具規格（Schema）也是**模型收到的提示**。用 `starter_bad` 和 `starter_good` 比較兩種寫法。

1. 讀工具說明（`description`）。你能分辨什麼時候用 `process_data`、什麼時候用 `convert_temperature` 嗎？
2. 看必填欄位（`required`）有沒有列出溫度 `value` 和單位 `unit`。再看 `enum` 是否把單位限於 `celsius` 和 `fahrenheit`。
3. 檢查 `value` 的型別。溫度要用數字（`number`），寫成字串（`string`）就成了文字。

兩個版本都可能選對 `convert_temperature`。再看看 `observation`。`starter_bad.py` 的工具只回一句文字，`starter_good.py` 的工具才會換算溫度。攝氏 32 度應該是華氏 89.6 度。

<a id="怎麼跑--兩條路徑"></a>
## 怎麼跑 — 兩種版本

<a id="path-a默認本機免費4-個-starter"></a>
### 本機版（預設、免費）

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
pip install -r requirements.txt
python test.py
ollama pull qwen2.5:3b

python starter_bad.py # 先看選了哪個工具
python starter_good.py # 再看傳入的溫度、單位和換算結果
```

預算：**$0 API 費用**；不包含硬體、記憶體與電力成本。

<a id="path-banthropic雲端比較"></a>
### 雲端版（Anthropic、拿來比較）

**預算提醒**　跑一次程式，可以先預留 US$0.05。[Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) 的[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)是每百萬個輸入 token 1 美元、每百萬個輸出 token 5 美元。

按上面的單價，一次請求的費用（美元）約為 `(輸入 token 數 × 1 + 輸出 token 數 × 5) ÷ 1,000,000`。工具說明和系統提示也算輸入。

兩個版本各請模型選 1 次工具。各跑一遍就有 2 次請求，兩筆費用加起來，就是這次比較的花費。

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

python starter_bad_anthropic.py
python starter_good_anthropic.py
```

<a id="不花錢驗證程式邏輯mock-based"></a>
## 不花錢驗證程式邏輯

```powershell
python test.py # 測本機版 starter_bad + starter_good
python test_anthropic.py # 測雲端版 starter_*_anthropic
```

兩支測試都用 `unittest.mock`，不會呼叫真的 API，費用是 $0。測試會直接檢查規格本身：good 版有 `required` 和 `enum`，bad 版沒有。

<a id="bad-vs-good-schema-對照"></a>
## 兩份工具規格差在哪裡

| 比什麼 | bad 版 | good 版 |
|---|---|---|
| 說明（`description`） | "Process data." | "Use only to summarize structured JSON table rows. Do not use for temperature conversion." |
| 參數的型別 | 全部是文字（`string`） | 照實際內容用 `number`、`array` |
| 必填欄位（`required`） | 沒寫 | `["value", "unit"]` |
| 可以填的值（`enum`） | 沒限制 | `["celsius", "fahrenheit"]` |
| 程式檢查完參數後，`convert_temperature` 函式收到什麼？ | 只有 `value` | `value` 和 `unit` |

**兩個版本都要傳 `value` 和 `unit`。** 假設模型只傳了 `32`，沒說是攝氏還是華氏，兩邊的程式都會擋下來。差別在於 `bad` 版沒在工具規格裡寫明這兩項必填。就算模型兩項都填對了，`bad` 版的程式也只把 `value` 傳給換算函式。

如果單位填錯，程式會在呼叫函式前回傳 `error`。所以這時看不到 `starter_good.py` 和 `starter_good_anthropic.py` 寫在函式裡的 `retry_hint`（重試建議）。

<a id="兩個-path-的觀察重點教學重點"></a>
## 兩種版本的觀察重點

用 Ollama 試試看。同一份工具規格（Schema），不同模型會選到同一個工具嗎？比較時，保持提示詞、工具規格和題目不變，記下每次的選擇。

| 看什麼 | 怎麼記 |
|---|---|
| bad 版選對幾次 | 同一題問 5 次，數一數選到 `convert_temperature` 幾次 |
| good 版選對幾次 | 一樣問 5 次 |
| 差多少 | 兩個數字相減 |

想在正式產品裡用比較便宜的小模型（例如 qwen、mistral）？工具規格更要寫清楚，再用同一組題目測過。

## 延伸閱讀

更多寫法看[工具規格速查表](../../../resources/schema-design-cheatsheet.md)：用途寫清楚、型別正確、標出必填欄位、限制可以填的值、錯誤也寫清楚。

## 延伸

- **故意改壞 good 版**：拿掉 `enum`，看 qwen 會不會開始填錯單位
- **加第三個工具**：寫一個和 `convert_temperature` 很像的工具，看模型怎麼選
- **接上練習 5 的錯誤訊息**：看 [`../05-error-handling/`](../05-error-handling/)。規格寫清楚，錯誤也寫清楚，才適合正式上線
