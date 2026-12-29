<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 2：三個工具，選對一個

對應 [C1 — 工具使用與第一個 Agent Loop](../../../stages/03-tool-use-and-hello-agent.md) 練習 2。
> 🎓 在專案最外層開終端機，先[啟用 `.venv`](../../../resources/setup-guide.md#stage-3)，再輸入 `cd examples/stage-3/02-multi-tool-selection`。照下面的指令裝好套件，先執行離線測試。只改一個地方，再重新執行測試。檔案不需要改名，也不需要整份重寫。想看模型怎麼回答，再啟動本機模型。[怎麼用這份教材](../../../docs/HOW_TO_USE.md)

> 📚 **先看助手怎麼選工具。** 找出三個工具的說明。哪一句讓你知道該用 `calculator` 算這道題？
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **7.5 節** 介紹工具系統。想知道助手怎麼從好幾個工具裡選一個，可以從這裡看起。
> - [Anthropic Tool Use Cookbook](https://github.com/anthropics/claude-cookbooks/tree/main/tool_use)（從一個工具、多個工具到同時呼叫，都有可以執行的 notebook）
> - 更多教材看 [C1 精選 Projects](../../../stages/03-tool-use-and-hello-agent.md#-精選-projects)


## 為什麼這題重要

兩個版本都先問「(19 × 42) − 8 等於多少？」模型有三個工具可選。它可以搜尋（`web_search`）、計算（`calculator`）或查行事曆（`calendar_lookup`）。先看 `tool` 是不是 `calculator`，再看 `observation` 裡的答案是不是 `790`。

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

**預算提醒**　跑一次程式，可以先預留 US$0.05。[Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) 的[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)是每百萬個輸入 token 1 美元、每百萬個輸出 token 5 美元。

按上面的單價，一次請求的費用（美元）約為 `(輸入 token 數 × 1 + 輸出 token 數 × 5) ÷ 1,000,000`。工具說明和系統提示也算輸入。

這題只請模型選工具、填入算式，答案由程式自己算。順利跑完，通常只要付 1 次請求的費用。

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

預期看到（本機版）：

```
❓ 問題：What is (19 * 42) - 8? Use the best available tool.（using Ollama qwen2.5:3b）
   tool: calculator
   tool_input: {'expression': '(19 * 42) - 8'}
   observation: 790
✅ 練習 2 通過 — 你已用本機 qwen2.5:3b 跑通 multi-tool selection、$0/run
```

換成「明天有會議嗎？」會選哪個工具？先看 `test.py` 的 `test_llm_selects_calendar`。這個測試模擬模型選了 `calendar_lookup`，查的是範例行程。想換題目，可以改 `starter.py` 或 `starter_anthropic.py`。檔案最後的 `assert` 也要跟著改。這一題要檢查的是 `calendar_lookup`，原本的算式才用 `calculator`。

<a id="不花錢驗證程式邏輯mock-based"></a>
## 不花錢驗證程式邏輯

```powershell
python test.py # 測本機版 starter.py
python test_anthropic.py # 測雲端版 starter_anthropic.py
```

兩支測試都用 `unittest.mock`，不會呼叫真的 API，費用是 $0。本機版的回應是 OpenAI 相容格式，雲端版是 Anthropic 的 content blocks。

<a id="兩條-path-的-sdk-差異"></a>
## 兩種版本的 SDK 差異

只有三個地方不一樣：

| 部分 | 雲端版（Anthropic） | 本機版（OpenAI-compat / Ollama） |
|---|---|---|
| 工具規格怎麼包 | `tools=[{name, description, input_schema}, ...]` | `tools=[{"type": "function", "function": {name, description, parameters}}, ...]` |
| 從哪裡讀到工具呼叫 | `resp.content[i].type == "tool_use"` | `resp.choices[0].message.tool_calls[i]` |
| 參數的格式 | `call.input` 已經是字典（dict） | `call.function.arguments` 是 JSON 字串，要先用 `json.loads(...)` 解開 |

**比較模型時**，請用相同的提示詞、工具規格和測試題。記錄各模型選對工具的比例，也看看它們容易在哪些題目選錯。

## 容易踩坑

工具一多，最常出錯的是說明（`description`）。它要告訴模型**什麼時候該用這個工具**，不是只介紹工具是什麼：

- `calendar_lookup` 只寫「行事曆」，模型可能改用 `web_search`。寫成「查某一天有什麼行程」就清楚了
- `web_search` 查外面的、最近的、不確定的事；`calculator` 只算算式。分工寫得越清楚，模型越不容易選錯
- 同一份說明，不同模型的反應可能不一樣。先別猜哪個比較準，用同一組題目測一次

## 想看更聰明的答案？

預設用固定的型號 `claude-haiku-4-5-20251001`。想比較 Sonnet 時：

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

本機版可以換成 `qwen2.5:7b`。換完用同一組題目再測一次：

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
```

`MODEL` 會一直留在這個終端機。想換回預設，執行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="qwen2.5:7b"` 設定，用 `unset MODEL` 換回預設。

## 延伸

- **多加幾個工具**：在 `TOOLS_SPEC`、`TOOL_IMPL` 和 `TOOL_FIELDS` 各補一筆
- **改成做一步、看一步（ReAct）**：把「只問模型一次」改成迴圈，看 [`../03-react-from-scratch/`](../03-react-from-scratch/)
- **工具規格怎麼寫**：看 [`../06-schema-design/`](../06-schema-design/)，比較寫得清楚和不清楚時，模型選對幾次
