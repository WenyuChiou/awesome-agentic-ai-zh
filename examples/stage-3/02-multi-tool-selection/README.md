<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 2：三個工具，選對一個

對應 [C1 — 工具使用與第一個 Agent Loop](../../../stages/03-tool-use-and-hello-agent.md) 練習 2。
> 🎓 **學習模式**：先執行提供的 `starter.py`（`python starter.py`），再只改一個小地方，然後重新執行既有測試 `python test.py`。如果測試失敗，就撤銷或修正這一個改動，再試一次。不需要改名檔案，也不需要整份解答重寫。完整方法看 [`docs/HOW_TO_USE.md`](../../../docs/HOW_TO_USE.md)。

> 📚 **先看助手怎麼選工具。** 找出三個工具的說明。哪一句讓你知道該用 `calculator` 算這道題？
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents)　分章節的中文教材。**本練習對應 hello-agents 的 tool-calling / multi-tool dispatch 章節**
> - [Anthropic Tool Use Cookbook](https://github.com/anthropics/claude-cookbooks/tree/main/tool_use)（單工具→多工具→parallel 完整 notebook）
> - 完整 references 見 [C1 精選 Projects](../../../stages/03-tool-use-and-hello-agent.md#-精選-projects)


## 為什麼這題重要

問模型「明天有會議嗎？」它會選搜尋（`web_search`）、計算（`calculator`），還是查行事曆（`calendar_lookup`）？試著改寫工具規格（Schema）中的名稱（`name`）、說明（`description`）或參數（`parameters`），看看模型的選擇有沒有變。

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

預算：每次先保留 **$0.05**。實際費用依 `輸入 tokens × $1 / 1,000,000 + 輸出 tokens × $5 / 1,000,000` 計算，Tool Use 還會加入 prompt tokens；價格查核日：`2026-08-27`。

預期看到（本機版）：

```
❓ 問題：What is (19 * 42) - 8? Use the best available tool.（using Ollama qwen2.5:3b）
   tool: calculator
   tool_input: {'expression': '(19 * 42) - 8'}
   observation: 790
✅ 練習 2 通過 — 你已用本機 qwen2.5:3b 跑通 multi-tool selection、$0/run
```

## 不花錢驗證程式邏輯（mock-based）

```powershell
python test.py # 測本機版 starter.py
python test_anthropic.py # 測雲端版 starter_anthropic.py
```

兩支測試都用 `unittest.mock`，不會呼叫真的 API，費用是 $0。本機版的回應是 OpenAI 相容格式，雲端版是 Anthropic 的 content blocks。

<a id="兩條-path-的-sdk-差異"></a>
## 兩種版本的 SDK 差異

三個關鍵差異（其他完全一樣）：

| 部分 | 雲端版（Anthropic） | 本機版（OpenAI-compat / Ollama） |
|---|---|---|
| Schema 包法 | `tools=[{name, description, input_schema}, ...]` | `tools=[{"type": "function", "function": {name, description, parameters}}, ...]` |
| 抓 tool call | `resp.content[i].type == "tool_use"` | `resp.choices[0].message.tool_calls[i]` |
| input 格式 | `call.input` 是 dict（自動 parse） | `call.function.arguments` 是 JSON string、要 `json.loads(...)` |

**比較模型時**，請用相同的提示詞、工具規格和測試題。記錄各模型選對工具的比例，也看看它們容易在哪些題目選錯。

## 容易踩坑

多工具選擇最常見的錯誤是 description 寫得太像「一般說明文件」，而不是「給模型做決策的判斷規則」：

- `calendar_lookup` 描述只說「行事曆」就會跟 `web_search` 邊界模糊；明寫「查特定日期事件」才好
- `web_search` 適合「外部 / 近期 / 不確定資訊」、`calculator` 只處理算式；邊界寫越清楚、模型越少誤判
- 不同模型對 description 品質的反應可能不同；不要預設哪一個一定較穩，用同一組固定 eval 實測

## 想看更聰明的答案？

預設用固定 ID `claude-haiku-4-5-20251001`。想比較 sonnet 時：

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

或在本機版換 `qwen2.5:7b`；行為和成本要用固定 eval 實測：

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
```

`MODEL` 會一直留在這個終端機。想換回預設，執行 `Remove-Item Env:MODEL`（macOS／Linux 用 `unset MODEL`）。

## 延伸

- **加更多 tool**：在 `TOOLS_SPEC`、`TOOL_IMPL` 和 `TOOL_FIELDS` 各補一筆
- **改成多輪 ReAct**：把單輪 call 包進 while loop，看 [`../03-react-from-scratch/`](../03-react-from-scratch/)
- **schema 細節**：看 [`../06-schema-design/`](../06-schema-design/) 比較 bad / good schema 對選擇正確率的影響
