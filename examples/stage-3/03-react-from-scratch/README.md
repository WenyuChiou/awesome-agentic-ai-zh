<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 3：自己寫迴圈，查完再算（ReAct）

對應 [C1 — 工具使用與第一個 Agent Loop](../../../stages/03-tool-use-and-hello-agent.md) 練習 3。
> 🎓 在專案最外層開終端機，先[啟用 `.venv`](../../../resources/setup-guide.md#stage-3)，再輸入 `cd examples/stage-3/03-react-from-scratch`。照下面的指令裝好套件，先執行離線測試。只改一個地方，再重新執行測試。檔案不需要改名，也不需要整份重寫。想看模型怎麼回答，再啟動本機模型。[怎麼用這份教材](../../../docs/HOW_TO_USE.md)

> 📚 **第一次讀程式，先找三個地方。** 助手怎麼請求使用工具？程式怎麼把結果交回去？迴圈什麼時候會停？
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **4.2 節** 介紹 ReAct。你可以對照 [`learn_version` 分支](https://github.com/jjyaoao/HelloAgents/tree/learn_version) 的程式，看看助手怎麼根據工具的結果決定下一步。
> - [ReAct 原論文](https://arxiv.org/abs/2210.03629)（Yao et al. 2022 第 3 節） + [ai-agents-from-scratch](https://github.com/pguso/ai-agents-from-scratch)（用本機模型從零做起）
> - 更多教材看 [C1 精選 Projects](../../../stages/03-tool-use-and-hello-agent.md#-精選-projects)


## 為什麼從零寫

**ReAct**（Reasoning + Acting）讓助手一邊判斷、一邊行動。每做完一步，先看結果，再決定下一步。

```
while not done:
    thought = 模型看完到目前為止的對話，說出下一步要做什麼
    action = 模型請求用一個工具
    observation = 工具的結果，交回給模型
```

C3 會用到的框架（LangGraph、CrewAI）把這個迴圈包起來了。**自己寫過一次**，才知道：

- 為什麼 `messages` 這份對話紀錄越來越長
- 工具結果怎麼靠編號對回原本的請求（本機版叫 `tool_call_id`，雲端版叫 `tool_use_id`）
- 模型怎麼表示「還要用工具」或「答完了」（本機版看 `finish_reason`，雲端版看 `stop_reason`）
- 為什麼一定要設 `max_iter` 這個次數上限

先在 `react_loop` 裡找到 `max_iter`，看看用完最後一次機會時，程式會回傳什麼。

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

直接執行範例時，程式每輪會問模型 1 次，最多跑 5 輪。實際跑了幾輪，就把那幾次請求的費用加起來。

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

預期看到（本機版）。模型每次用的句子可能不同：

```
❓ 問題：'台北人口' 除以 '紐約人口'、答案保留 4 位小數。（using Ollama qwen2.5:3b）
------------------------------------------------------------
[step 0] assistant: 我先查台北人口...
           tool: lookup_fact({'query': '台北人口'}) → 2602000
[step 1] assistant: 接著查紐約人口...
           tool: lookup_fact({'query': '紐約人口'}) → 8336000
[step 2] assistant: 計算比例...
           tool: calculator({'expression': '2602000 / 8336000'}) → 0.3121...
[step 3] assistant: 答案是 0.3121...
------------------------------------------------------------
✅ 最終答案：台北人口除以紐約人口約 0.3121
   共 4 輪
✅ 練習 3 通過 — 你已用本機 qwen2.5:3b 跑通 ReAct + tool use、$0/run
```

<a id="不花錢驗證程式邏輯mock-based"></a>
## 不花錢驗證程式邏輯

```powershell
python test.py # 測本機版 starter.py
python test_anthropic.py # 測雲端版 starter_anthropic.py
```

兩支測試都用 `unittest.mock`，不會呼叫真的 API，費用是 $0。本機版的回應是 OpenAI 相容格式，雲端版是 Anthropic 的 content blocks。

`test.py` 不會連上 Ollama。它用 `unittest.mock.MagicMock` 換掉連線的那一段，拿寫好的回覆檢查你的迴圈。跑 `test.py` 會看到：

```
✅ test_calculator_basic
✅ test_calculator_rejects_unsafe_expressions
✅ test_lookup_fact
✅ test_react_loop_single_tool_call
✅ test_react_loop_multi_step
✅ test_react_loop_respects_max_iter

🎉 all pass — 本機版 ReAct loop 邏輯正確
```

<a id="程式結構走查"></a>
## 程式怎麼把查到的人口交給下一步？

打開 `starter.py`，找出台北的範例人口 `2602000`。`lookup_fact` 查到這個數字後，`react_loop` 會把它放進對話紀錄 `messages`。等兩地的人口都查到了，模型就能請 `calculator` 算 `2602000 / 8336000`。

| 段 | 在做什麼 |
|---|---|
| `tool_calculator` | 計算器。只收數字和 `+ - * /`，不用 `eval` |
| `tool_lookup_fact` | 假的資料庫，不用連網 |
| `TOOLS_SPEC` | 給模型看的工具說明 |
| `TOOL_IMPL` | 工具名稱對應到哪個函式 |
| `TOOL_FIELDS` | 每個工具只收哪個欄位 |
| `execute_tool` | 先檢查名稱和參數，通過才執行 |
| `react_loop` | 把工具結果交回模型，讓它決定要再查、計算，還是回答 |

本機版執行時設了 `max_iter=5`。跑完 5 輪還沒得到答案，程式就會停下來並顯示警告。

## 常見坑

1. **忘記把模型的回答加進 `messages`**：下一輪模型看不到自己剛才請了什麼，就會一直重複同一步
2. **工具結果沒帶編號**（`tool_call_id`，雲端版是 `tool_use_id`）：模型不知道這個結果是回答哪一次請求
3. **`while True` 沒設 `max_iter`**：工具結果寫得不清楚，模型可能一直呼叫，所以一定要設上限
4. **把模型寫的算式直接交給 `eval`**：`eval` 什麼程式碼都會執行，別人可能藉此控制你的電腦（遠端程式碼執行，RCE）。只擋幾個字元不夠，`ast.literal_eval` 也不是用來算數的。這裡的 `calculator` 只放行加減乘除，還限制算式長度、括號層數、步驟數和數字大小

## 想看更聰明的答案？

預設用固定的型號 `claude-haiku-4-5-20251001`。想比較 Sonnet 時：

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

或在 `starter_anthropic.py` 改 `MODEL = ...` 那行。

`MODEL` 會一直留在這個終端機。想換回預設，執行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="claude-sonnet-5"` 設定，用 `unset MODEL` 換回預設。

## 延伸

- **多加幾個工具**：在 `TOOLS_SPEC`、`TOOL_IMPL` 和 `TOOL_FIELDS` 各補一筆
- **邊跑邊顯示（streaming）**：把 `client.messages.create(...)` 換成 `with client.messages.stream(...) as s:`，模型寫到哪，畫面就顯示到哪
- **重複的內容先存起來（Prompt Caching）**：在 `system=` 或 `tools=` 加上 `cache_control={"type":"ephemeral"}`。重複送出的內容會比較便宜，token 數不會變少。Haiku 4.5 要 4,096 tokens 以上才會生效，這題的提示太短。做法看 [C4 的範例](../../stage-7/04-sdk-advanced/README.md)
- **試用 [LangGraph](https://langchain-ai.github.io/langgraph/) 或 [Pydantic AI](https://ai.pydantic.dev/)**，看看框架會幫你處理迴圈裡的哪些步驟。
