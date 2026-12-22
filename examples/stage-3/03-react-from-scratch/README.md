<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 3：從零實作 ReAct（不用 framework）

對應 [C1 — 工具使用與第一個 Agent Loop](../../../stages/03-tool-use-and-hello-agent.md) 練習 3。
> 🎓 **學習模式**：先執行提供的 `starter.py`（`python starter.py`），再只改一個小地方，然後重新執行既有測試 `python test.py`。如果測試失敗，就撤銷或修正這一個改動，再試一次。不需要改名檔案，也不需要整份解答重寫。完整方法看 [`docs/HOW_TO_USE.md`](../../../docs/HOW_TO_USE.md)。

> 📚 **第一次讀程式，先找三個地方。** 助手怎麼請求使用工具？程式怎麼把結果交回去？迴圈什麼時候會停？
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents)　分章節的中文教材。**本練習對應 hello-agents 的 ReAct 章節（搭配 [`learn_version` 分支](https://github.com/jjyaoao/HelloAgents/tree/learn_version)）**
> - [ReAct 原論文](https://arxiv.org/abs/2210.03629)（Yao et al. 2022 第 3 節） + [pguso/ai-agents-from-scratch](https://github.com/pguso/ai-agents-from-scratch)（本機 LLM 從零實作）
> - 完整 references 見 [C1 精選 Projects](../../../stages/03-tool-use-and-hello-agent.md#-精選-projects)


## 為什麼從零寫

**ReAct（Reasoning + Acting）**讓助手一邊判斷、一邊行動。每做完一步，先看結果，再決定下一步。

```
while not done:
    thought = LLM 看完目前 context、講出下一步要做什麼
    action = LLM 呼叫一個 tool
    observation = tool 執行結果、餵回去給 LLM
```

LangGraph / CrewAI 把這個 loop 藏起來了。你**自己寫過一次**才知道：

- 為什麼 messages array 一直長
- tool_use_id 跟 tool_result 怎麼配對
- stop_reason 為什麼是 `tool_use` 或 `end_turn`
- max_iter 為什麼是 safety net

先在 `react_loop` 裡找到 `max_iter`，看看用完最後一次機會時，程式會回傳什麼。

## 怎麼跑 — 兩條路徑

### Path A（預設、本機免費）

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b
python starter.py
```

預算：**$0 API 費用**；不包含硬體、記憶體與電力成本。

### Path B（Anthropic、雲端比較）

```powershell
pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "your-key"
python starter_anthropic.py
```

預算：每次先保留 **$0.05**。實際費用依 `輸入 tokens × $1 / 1,000,000 + 輸出 tokens × $5 / 1,000,000` 計算，Tool Use 還會加入 prompt tokens；價格查核日：`2026-08-27`。

預期看到（Path A、本機）。模型每次用的句子可能不同：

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

## 不花錢驗證程式邏輯（mock-based）

```powershell
python test.py # 驗 Path A (Ollama) starter.py 邏輯
python test_anthropic.py # 驗 Path B (Anthropic) starter_anthropic.py 邏輯
```

兩條 test 都用 `unittest.mock`、不打真 API、$0/run。Path A 用 OpenAI-compat response shape、Path B 用 Anthropic content blocks。

`test.py` 不會連上 Ollama。它用 `unittest.mock.MagicMock` 換掉連線的那一段，拿寫好的回覆檢查你的迴圈。跑 `test.py` 會看到：

```
✅ test_calculator_basic
✅ test_calculator_rejects_unsafe_expressions
✅ test_lookup_fact
✅ test_react_loop_single_tool_call
✅ test_react_loop_multi_step
✅ test_react_loop_respects_max_iter

🎉 all pass — Ollama path ReAct loop 邏輯正確
```

## 程式結構走查

打開 `starter.py`，照這個順序找：

| 段 | 在做什麼 |
|---|---|
| `tool_calculator` | 計算器。只收數字和 `+ - * /`，不用 `eval` |
| `tool_lookup_fact` | 假的資料庫，不用連網 |
| `TOOLS_SPEC` | 給模型看的工具說明 |
| `TOOL_IMPL` | 工具名稱對應到哪個函式 |
| `TOOL_FIELDS` | 每個工具只收哪個欄位 |
| `execute_tool` | 先檢查名稱和參數，通過才執行 |
| `react_loop` | 主迴圈。把工具結果放回 `messages`，到 `max_iter` 就停 |

## 常見坑

1. **忘記把 assistant response 加進 messages**：下一輪 LLM 就看不到自己上一輪講過什麼、會 loop forever
2. **tool_result 沒帶 `tool_use_id`**：LLM 無法配對哪個 result 對應哪個 call
3. **`while True` 沒 max_iter**：tool 結果寫得不好、LLM 會無限呼叫；safety net 一定要設
4. **未過濾的 eval**：不要把 model text 送進 `eval`，否則可能造成 RCE；不要靠字元 whitelist 或 `ast.literal_eval` 做算術。改用明確的 AST operator allowlist，並限制輸入長度、AST 深度、節點數與數字／結果大小。

## 想看更聰明的答案？

預設用固定 ID `claude-haiku-4-5-20251001`。想比較 sonnet 時：

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

或在 `starter_anthropic.py` 改 `MODEL = ...` 那行。

`MODEL` 會一直留在這個終端機。想換回預設，執行 `Remove-Item Env:MODEL`（macOS／Linux 用 `unset MODEL`）。

## 延伸

- **加更多 tool**：在 `TOOLS_SPEC`、`TOOL_IMPL` 和 `TOOL_FIELDS` 各補一筆
- **加 streaming**：把 `client.messages.create(...)` 換成 `with client.messages.stream(...) as s:`、邊跑邊印
- **加 prompt cache**：在 `system=` 或 `tools=` 帶 `cache_control={"type":"ephemeral"}` 重複 call 省 90% token
- **試用 [LangGraph](https://langchain-ai.github.io/langgraph/) 或 [Pydantic AI](https://ai.pydantic.dev/)**，看看框架會幫你處理迴圈裡的哪些步驟。
