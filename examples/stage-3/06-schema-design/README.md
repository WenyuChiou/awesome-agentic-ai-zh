<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 6：工具說明寫清楚，差多少？

對應 [C1 — 工具使用與第一個 Agent Loop](../../../stages/03-tool-use-and-hello-agent.md) 練習 6。
> 🎓 **學習模式**：先執行提供的 `starter_bad.py` 和 `starter_good.py`（`python starter_bad.py`、`python starter_good.py`），再只改一個小地方，然後重新執行既有測試：`python test.py` 和 `python test_anthropic.py`。如果測試失敗，就撤銷或修正這一個改動，再試一次。不需要改名檔案，也不需要整份解答重寫。完整方法看 [`docs/HOW_TO_USE.md`](../../../docs/HOW_TO_USE.md)。

> 📚 **先比較兩份工具說明。** 在 `starter_bad.py` 和 `starter_good.py` 找到 `convert_temperature`。哪一份寫清楚了要傳入的溫度和單位？
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents)　分章節的中文教材。**本練習對應 hello-agents 的 [Extra08 — 如何寫出好的 Skill](https://github.com/datawhalechina/hello-agents/blob/main/Extra-Chapter/Extra08-如何写出好的Skill.md)**
> - [OpenAI Function Calling guide](https://developers.openai.com/api/docs/guides/function-calling) + [schema 設計 cheatsheet](../../../resources/schema-design-cheatsheet.md)
> - 完整 references 見 [C1 精選 Projects](../../../stages/03-tool-use-and-hello-agent.md#-精選-projects)


## 為什麼這題重要

同樣問「攝氏 32 度是華氏幾度？」，模型會選哪個工具？工具規格（Schema）也是**模型收到的提示**。用 `starter_bad` 和 `starter_good` 比較兩種寫法。

1. 讀工具說明（`description`）。你能分辨什麼時候用 `process_data`、什麼時候用 `convert_temperature` 嗎？
2. 看必填欄位（`required`）有沒有列出溫度 `value` 和單位 `unit`。再看 `enum` 是否把單位限於 `celsius` 和 `fahrenheit`。
3. 檢查 `value` 的型別。溫度要用數字（`number`），寫成字串（`string`）就成了文字。

用同一組題目測試兩個版本，比較助手選到 `convert_temperature` 的次數。

<a id="怎麼跑--兩條路徑"></a>
## 怎麼跑 — 兩種版本

<a id="path-a默認本機免費4-個-starter"></a>
### 本機版（預設、免費）

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b

python starter_bad.py # 觀察壞 schema 怎麼讓 qwen 挑錯
python starter_good.py # 觀察好 schema 怎麼讓 qwen 挑對
```

預算：**$0 API 費用**；不包含硬體、記憶體與電力成本。

<a id="path-banthropic雲端比較"></a>
### 雲端版（Anthropic、拿來比較）

```powershell
pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "your-key"

python starter_bad_anthropic.py
python starter_good_anthropic.py
```

預算：每次先保留 **$0.05**。實際費用依 `輸入 tokens × $1 / 1,000,000 + 輸出 tokens × $5 / 1,000,000` 計算，Tool Use 還會加入 prompt tokens；價格查核日：`2026-08-27`。

## 不花錢驗證程式邏輯（mock-based）

```powershell
python test.py # 測本機版 starter_bad + starter_good
python test_anthropic.py # 測雲端版 starter_*_anthropic
```

兩條 test 都用 `unittest.mock`、不打真 API、$0/run。每組 test 都直接檢查 schema 結構（good 有 `required` + `enum`、bad 沒有），不只是看 LLM 怎麼選。

## Bad vs Good schema 對照

| 設計面向 | Bad | Good |
|---|---|---|
| Description | "Process data." | "Use only to summarize structured JSON table rows. Do not use for temperature conversion." |
| 參數型別 | 全部 `string` | `number` / `array` / 對應實際型別 |
| Required | 無 | `["value", "unit"]` |
| Enum 收斂 | 無 | `["celsius", "fahrenheit"]` |
| 失敗回傳 | 簡單字串 | 結構化 dict + retry_hint |

<a id="兩個-path-的觀察重點教學重點"></a>
## 兩種版本的觀察重點（教學重點）

用 Ollama 試試看。同一份工具規格（Schema），不同模型會選到同一個工具嗎？比較時，保持提示詞、工具規格和題目不變，記下每次的選擇。

| 觀察項 | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| Bad schema 是否猜對 | 用固定 eval 測量 | 用固定 eval 測量 |
| Good schema 是否選對 | 用固定 eval 測量 | 用固定 eval 測量 |
| Bad／Good 差距 | 用固定 eval 測量 | 用固定 eval 測量 |

換句話說：schema 品質與模型行為要用固定 eval 一起測量。Production 想用便宜 model（qwen / mistral）？schema 必須寫到能上線跑的程度。

## 延伸閱讀

更多 schema 設計規則對照 [`resources/schema-design-cheatsheet.md`](../../../resources/schema-design-cheatsheet.md)：清楚用途、正確型別、必填欄位、enum 收斂、結構化錯誤回傳。

## 延伸

- **故意改壞 good schema**：把一個 enum 拿掉、看 qwen 是否就開始挑錯
- **加第三個工具**：寫一個跟 `convert_temperature` 用途相近但邊界模糊的 tool、看 LLM 怎麼挑
- **接 [`../05-error-handling/`](../05-error-handling/) 的 structured error pattern**：結合 schema 設計 + 錯誤處理、production 級
