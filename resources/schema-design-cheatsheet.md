# 工具規格速查表（Function Schema）

> **繁體中文** | [简体中文](./schema-design-cheatsheet.zh-Hans.md) | [English](./schema-design-cheatsheet.en.md)

> 做 [C1 — 工具使用與第一個 Agent Loop](../stages/03-tool-use-and-hello-agent.md) 的練習時，怎麼告訴模型一個工具需要哪些資料？這裡用 5 條原則和 5 個常見錯誤，帶你寫工具或函式的規格（Schema）。

> 模型和程式都會參考這份規格。即使規格寫得清楚，程式仍要檢查輸入，也要用固定案例評測。規格查核於 2026-08-27 UTC。

---

## 5 條黃金規則

### 規則 1：description 是寫給 LLM 看的，不是 docstring

模型會一起看 tool name、`description`、schema 與對話內容，決定要不要提出 Tool Call。所以要：

- ✅ 寫**情境**（when）跟**做什麼**（what）：`"當使用者問特定城市的當前天氣時呼叫"`
- ❌ 不要寫實作細節：`"使用 OpenWeather API v2.5 取得 JSON"`

對照：

```python
# 壞
"description": "Get weather data."

# 好
"description": "Get current weather for a specified city. Use this when the user asks about the current weather, temperature, humidity, or 'is it raining' for any specific location. Do NOT use for forecasts (use get_forecast instead) or historical data."
```

### 規則 2：參數用對 type，模糊處用 enum 收斂

LLM 對 `type: string` 自由度高、容易亂傳。能用窄型別就用：

<div align="center" markdown="1">

| 模糊 | 收斂 |
|:---|:---|
| `unit: string`（攝氏？華氏？kelvin？） | `unit: enum["celsius", "fahrenheit"]` |
| `priority: string`（low/中/HIGH？） | `priority: enum["low", "medium", "high"]` |
| `count: string`（"五個"？） | `count: integer` |
| `enabled: string`（"true" / "True"） | `enabled: boolean` |
| `tags: string`（"a,b,c"？JSON？） | `tags: array of string` |

</div>

### 規則 3：required vs optional 分清楚

- 在一般 JSON Schema 裡，`required` 列出一定要出現的欄位。欄位能不能填 `null`，要看這個欄位的規格。
- 有預設值不代表供應商一定會替你填值；程式要明確套用 default。
- 這裡用 **OpenAI strict mode**。`properties` 裡的每個欄位都要列入 `required`，並設定 `additionalProperties: false`。如果某個欄位可以填 `null`，`type` 要允許 `null`。這個欄位有用 `enum` 列出選項時，選項裡也要有 `null`。
- Anthropic、Ollama 和其他相容服務對嚴格模式的支援各有不同，使用前請查各自的規格。

回到查天氣的例子。就算使用者沒指定溫度單位，這個工具仍要求 `city` 和 `unit` 兩個欄位都出現。沿用規則 2 的兩個選項，再加上 `null`，`unit` 就可以這樣寫。

`{"type":["string","null"],"enum":["celsius","fahrenheit",null]}`

下面兩筆資料，哪一筆符合規格？

- `{"city":"Taipei","unit":null}` 符合規格。`unit` 有出現，使用者沒指定單位。
- `{"city":"Taipei"}` 不符合規格。整個 `unit` 欄位都不見了。

```python
# 壞：把 timezone 列 required，LLM 會亂編「Asia/Taipei」即便使用者沒提到
"required": ["city", "timezone"]

# 一般非 strict schema 的簡化例子
"required": ["city"],
"properties": {
    "timezone": {"type": "string", "default": "UTC", "description": "..."}
}
```

### 規則 4：tool name + parameter name 要自說明

LLM 看到 `do_thing(x, y, z)` 跟看到 `get_weather(city, unit)` 用法完全不同。

- ✅ `get_user_profile(user_id)`
- ❌ `fetch(id)` 或 `process_data(input)`

工具名稱用動詞開頭。例如查庫存（query）、更新數量（mutation）、送出訂單（action）。只看名字，就能分辨哪一步會改動資料或真的下單。

### 規則 5：error 回傳要讓 LLM 可以恢復

程式先捕捉錯誤，再決定是否把最小、可處理的錯誤結果交回模型。錯誤可以結構化：

```json
{
    "error": "City not found",
    "code": "INVALID_CITY",
    "retry_hint": "Check spelling, or try a major city nearby"
}
```

而不是只回 `"Error 500"`。Anthropic client tool 用 `is_error: true` 標示失敗；其他 API 有自己的格式。無論哪一家，程式都要設定最大重試、timeout 和停止條件。

---

## 5 個常見 Anti-Pattern

### Anti-1：「萬用工具」（God Tool）

```python
# 壞：一個 tool 做所有事
def do_database_op(operation: str, table: str, data: str) -> str:
    """Do anything with the database."""
```

這種工具把讀取、建立和修改混在一起，也很難配置最小權限。改成 `query_users`、`create_order`、`update_inventory` 等用途清楚的工具，再用固定 eval 檢查選擇是否改善。

### Anti-2：description 是 docstring

```python
# 壞
"description": "GET /api/v2/weather endpoint. Returns JSON. See API docs."

# 好
"description": "Get current weather for a city. Returns temperature in C/F, humidity, and conditions."
```

LLM 不是程式，它要的是 **「這個 tool 什麼時候有用」**。

### Anti-3：所有東西都是 string

```python
# 壞
{"properties": {
    "count": {"type": "string"},     # LLM 可能傳 "five"
    "active": {"type": "string"},    # LLM 可能傳 "yes"
    "list": {"type": "string"}       # LLM 可能傳 "[a, b, c]" 或 "a, b, c"
}}

# 好
{"properties": {
    "count": {"type": "integer", "minimum": 1, "maximum": 100},
    "active": {"type": "boolean"},
    "list": {"type": "array", "items": {"type": "string"}}
}}
```

### Anti-4：只看一次成功就宣布 schema 很好

清楚的例子可以幫模型理解輸入，但不能證明 schema 一定可靠。固定 5–10 個正常、模糊與惡意案例，讓壞版與好版跑同一組題目。

```python
"description": "Search products by query text, such as 'red shoes'. Do not use for product ID lookup; use get_product_by_id."
```

記錄工具選擇、參數是否合法、程式是否拒絕未授權輸入；不要只評最後一句話好不好看。

### Anti-5：沉默的失敗

Tool 失敗只回 `null` 或 `{}`，模型可能把空資料當成功。回傳明確狀態，例如：

- 成功 → `{"success": true, "data": {...}}`
- 失敗 → `{"success": false, "error": "...", "retry_hint": "..."}`

這個 JSON 外形只是應用程式約定，不是所有 API 的強制格式。程式仍要處理模型忽略錯誤、反覆重試或提早停止的情況。

---

## Schema 演進的小建議

- 增加參數前先查服務的規格。一般情況可以加選填欄位和預設值。上面的嚴格設定下，欄位仍須列入 `required`。若規格允許，可用 `null` 表示未指定值。
- 改參數含義 → 開新 tool（`get_weather_v2`），舊的標 deprecated 一段時間再下
- description 改了要重新跑同一組 eval；不要假設文字小改一定沒有行為差異
- 上線前可以挑 5 到 10 個常見問題，用 [promptfoo](https://github.com/promptfoo/promptfoo) 檢查模型有沒有選對工具。

---

## 延伸閱讀

- [Anthropic — Define Tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) — 官方 schema 與 description 指南
- [Anthropic — Handle Tool Calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) — Tool Result 與 `is_error`
- [OpenAI — Function Calling](https://developers.openai.com/api/docs/guides/function-calling) 說明怎麼定義函式的輸入規格，以及嚴格模式（strict mode）會檢查什麼。
- [C1 — 工具使用與第一個 Agent Loop](../stages/03-tool-use-and-hello-agent.md) — 主要動手練習
- [B3 5.2 — MCP 基礎](../stages/05-claude-code-ecosystem.md#52--mcpmodel-context-protocol-基礎) 也會用到工具規格。換成 MCP 伺服器後，可以比較由哪個應用程式連接、權限怎麼設定，以及資料怎麼傳遞。
