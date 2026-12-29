<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

<a id="練習-3寫好先暫停你同意才發布langgraph"></a>
# 練習 3：模擬審稿，核准或退回草稿（LangGraph）

對應 [C3 — Workflow Graph 與 Agent 框架](../../../stages/04-agent-frameworks.md) 練習 3。
> 🎓 在專案的 `examples/stage-4/03-graph-workflow` 資料夾開終端機，照下面的指令裝好套件，先執行離線測試。只改一個地方，再重新執行測試。檔案不需要改名，也不需要整份重寫。想看模型怎麼回答，再啟動本機模型。[怎麼用這份教材](../../../docs/HOW_TO_USE.md)

> 📚 **想學得更深？** 這裡只示範重點。想看分章節的教材，可以接著讀：
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **6.5 節** 也用到 LangGraph。你可以對照這題，看看流程在哪裡分成兩條路。
> - [LangGraph interrupts (human-in-the-loop)](https://docs.langchain.com/oss/python/langgraph/interrupts) + [LangGraph time-travel docs](https://docs.langchain.com/oss/python/langgraph/use-time-travel)
> - 更多教材看 [C3 精選 Projects](../../../stages/04-agent-frameworks.md#-精選-projects)


## 任務

**這次只演練審稿流程，程式不會把文章貼到網站上。** 本機版預先設好一次同意、一次拒絕。雲端版只示範同意。執行時不用輸入決定。

`classify → [search?] → respond → [HITL] → final`

- **`classify_node`** 讀取問題，決定是否需要查資料（`needs_search`）。
- **條件分支**讓流程分成兩條路。`needs_search=True` 時先執行 `search`，否則直接到 `respond` 寫草稿。
- 這一步要等人決定，稱為**人工確認（Human-in-the-loop，HITL）**。`review_node` 會呼叫 `interrupt()` 暫停流程。範例用預先設定的決定讓流程繼續。
- **`final_node`** 會在草稿前標出結果。核准（`approved=True`）時顯示 `PUBLISHED`。拒絕（`approved=False`）時顯示 `REJECTED`。

這題用 LangGraph 示範 **graph state（圖狀態）**、**checkpoint（檢查點）**、`interrupt()` 與 `Command(resume=...)`。你可以看見流程停在哪裡，以及它如何從同一個 `thread_id` 繼續。

<a id="怎麼跑--兩條路徑"></a>
## 怎麼跑 — 兩種版本

> ⚠️ **每個練習都需要自己的 Python 3.11 虛擬環境（`.venv`）。** 不同框架可能需要不同版本的套件。請只安裝這一題的 `requirements.txt`，不要合併其他練習的套件清單。

<a id="path-aollama本機"></a>
### 本機版（Ollama）

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
ollama pull qwen2.5:3b
.\.venv\Scripts\python.exe starter.py
```

**C3 的費用**　在本機做這一題或做完全部五題，模型 API 費用都是 **$0**。`starter.py` 會請 Ollama 寫草稿，其他步驟由固定的 Python 程式處理。

<a id="path-banthropic比較雲端結果"></a>
### 雲端版（Anthropic、拿來比較）

如果改用雲端版，這題預設用的是 `claude-haiku-4-5-20251001`。按[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)，每百萬個輸入 token 收 1 美元，每百萬個輸出 token 收 5 美元。假設一次輸入 2,000 個 token、輸出 1,000 個，這次約花 `(2,000 × 1 + 1,000 × 5) ÷ 1,000,000 = US$0.007`。

這題只要寫一小段草稿，但模型可能得多試幾次，重試也會計費。第一次試這題，可以先預留 **US$0.05**，實際費用依用量而定。想算整章花了多少錢，可以把五題的雲端費用加起來，重試也要算進去。

<small>模型與費率查核 · 2026-12-29 UTC</small>

**PowerShell** 看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe starter_anthropic.py
```

<details markdown="1">
<summary>macOS／Linux 指令與查核資訊</summary>

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
ollama pull qwen2.5:3b
./.venv/bin/python starter.py
```

用 Mac 的話，可以先輸入 `bash` 再按 Enter，切換到 Bash。 想換成 Claude 試試看，可以在 Bash 依序執行下面兩行。看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python starter_anthropic.py
```

官方來源：[LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)｜[LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence)｜[Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>套件與官方連結查核：2026-08-28 UTC。</small>
</details>

## 不花錢驗證程式邏輯

```powershell
.\.venv\Scripts\python.exe test.py # 真的走過分支、暫停和繼續
.\.venv\Scripts\python.exe test_anthropic.py # 雲端版的設定，用同一張圖
```

## LangGraph 圖結構（精簡）

```python
g = StateGraph(State)
g.add_node("classify", classify_node)
g.add_node("search", search_node)
g.add_node("respond", respond_node)
g.add_node("review", review_node)
g.add_node("final", final_node)

g.add_edge(START, "classify")
g.add_conditional_edges("classify", should_search, {"search": "search", "respond": "respond"})
g.add_edge("search", "respond")
g.add_edge("respond", "review")
g.add_edge("review", "final")
g.add_edge("final", END)

graph = g.compile(checkpointer=InMemorySaver())
```

## HITL 怎麼運作

```python
# 第一段：review_node 呼叫 interrupt()，圖就把資料存進 checkpoint 並停下來
config = {"configurable": {"thread_id": "demo"}}
state_before = graph.invoke({"query": ...}, config=config)
# state_before["__interrupt__"] 會帶出草稿與問題

# 第二段：人回答後，用同一個 thread_id 接著做
state_after = graph.invoke(Command(resume=True), config=config)
```

**重點**：`interrupt()` 是「先停一下」；`Command(resume=True/False)` 是「帶著人的回答繼續」。做成真的產品時，這個回答可以來自網頁上的按鈕，或一則 Slack 訊息。

<a id="為什麼這個-pattern-重要"></a>
## 為什麼要停下來問人

| 助手要做的事 | 沒有先問人 | 先問人（HITL） |
|---|---|---|
| 寄一封信 | 直接寄出去 | 先給你看草稿，同意才寄 |
| 改正式環境的設定 | 直接改 | 先列出會改什麼，核准才改 |
| 退款 | 自動退 | 超過一定金額，等人審核 |

**會動到外面的事（side effect）**，先想出錯會怎樣。寄信、退款、改正式環境的設定，通常要有人核准、檢查權限，並留下紀錄。只是讀資料、風險很低的，不必每次都問。

<a id="兩個-path-觀察重點"></a>
## 兩種版本的觀察重點

兩種版本用同一張流程圖。**比較時，挑兩邊都核准的台北人口題**，看看 `respond` 用不同模型寫出的草稿。

節點裡只做一件事：停下來，拿到答案後記進狀態。

```python
from langgraph.types import interrupt

def review_node(state):
    approved = interrupt({"draft": state["draft"], "question": "Approve?"})
    return {"approved": approved}
```

呼叫這張圖的程式拿到人的答案後，用同一個 `thread_id` 繼續：

```python
from langgraph.types import Command

human_answer = True
result = graph.invoke(Command(resume=human_answer), config=config)
```

## 常見坑

- **沒設 `checkpointer`**：流程沒地方存進度，停下來以後就接不回去
- **`thread_id` 不一致**：第一段 `invoke` 和 `Command(resume=...)` 要用同一個設定，不然找不到上次停在哪裡
- **在 `interrupt()` 之前就寄信或扣款**：繼續時，這個節點會從頭再跑一次，可能寄兩次。把這些動作放到核准之後，再加上避免重複執行的編號（idempotency key）
- **分岔函式回錯名稱**：`should_search` 回傳的字，要和 `add_conditional_edges` 第三個參數裡列的一樣（`search` 或 `respond`），不然找不到下一步

## 想看更聰明的答案？

可以換一個模型比較。也可以把進度從記憶體改存到資料庫，關掉程式也不會不見。選資料庫前，先讀官方的 persistence 文件，再試一次中斷後能不能接回來。

## 延伸

- **查資料失敗就重試**：寫成 `g.add_node("search", search_node, retry_policy=RetryPolicy(max_attempts=3))`，`RetryPolicy` 從 `langgraph.types` 匯入
- **多問幾次**：在不同的審核節點呼叫 `interrupt()`，每次都寫清楚要人核准什麼
- **回到前面某一步（time travel）**：`graph.get_state_history(config)` 會列出每個檢查點，可以從其中一個重新開始
- **邊跑邊顯示（streaming）**：用 `for state in graph.stream(...)`，每做完一步就看到狀態
