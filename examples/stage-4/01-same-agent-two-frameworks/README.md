<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 1：同一段簡介，用兩個框架各做一次（LangGraph、CrewAI）

對應 [C3 — Workflow Graph 與 Agent 框架](../../../stages/04-agent-frameworks.md) 練習 1。
> 🎓 先執行兩個離線測試。只改一個地方，再重新執行測試。檔案不需要改名，也不需要整份重寫。想看兩套框架寫的摘要，再啟動本機模型。[怎麼用這份教材](../../../docs/HOW_TO_USE.md)

> 📚 **想學得更深？** 這裡只示範重點。想看分章節的教材，可以接著讀：
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的**第六章**用四個小專案，帶你比較 AutoGen、AgentScope、CAMEL 和 LangGraph。
> - [LangGraph Quickstart](https://docs.langchain.com/oss/python/langgraph/quickstart) + [CrewAI 官方文件](https://docs.crewai.com/)
> - 更多教材看 [C3 精選 Projects](../../../stages/04-agent-frameworks.md#-精選-projects)


## 任務

做一個能**先查資料、再寫摘要**的助手。

- 兩個版本都請助手介紹台北（`summarize what you know about Taipei`）。
- 助手可以呼叫 `search`，從範例知識庫找資料。
- 模型把查到的資料整理成 1–2 句話。

用 **LangGraph** 和 **CrewAI** 各跑一次。打開兩份程式，找到 `taipei` 那筆資料。兩段摘要裡，哪些說法能在這筆資料裡找到？有哪一句需要另外查證？

<a id="怎麼跑--兩條路徑--兩個-framework"></a>
## 怎麼跑 — 兩種版本、兩個框架

> ⚠️ **建議每個練習各建一個 Python 3.11 虛擬環境（`.venv`）。** 不同框架可能需要不同版本的套件。在各自的環境裡只裝這一題的 `requirements.txt`，比較不容易遇到版本衝突。

<a id="local-comparison"></a>

<a id="path-a默認本機免費"></a>
### 本機版（預設、免費）

在專案的 `examples/stage-4/01-same-agent-two-frameworks` 資料夾開終端機，先跑兩個離線測試。兩次都看到 `all pass` 再往下做。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_crewai.py
```

要比較兩份摘要，先啟動 Ollama。也可以另開終端機執行 `ollama serve`，保持開啟，再回到原來的終端機。

```powershell
ollama pull qwen2.5:3b

.\.venv\Scripts\python.exe starter.py # LangGraph + Ollama
.\.venv\Scripts\python.exe starter_crewai.py # CrewAI + Ollama（對照）
```

預算：模型 API 是 **$0**；電腦記憶體、電力與下載時間仍有成本。

<a id="path-banthropic比較雲端結果"></a>
### 雲端版（Anthropic、拿來比較）

```powershell
$env:ANTHROPIC_API_KEY="sk-ant-..."
.\.venv\Scripts\python.exe starter_anthropic.py # LangGraph + Claude
```

預設固定型號：`claude-haiku-4-5-20251001`。Haiku 4.5 每百萬個輸入 tokens 收 **$1**，輸出 tokens 收 **$5**。一次請求用 2,000 個輸入、1,000 個輸出 tokens，費用是 `2,000 / 1,000,000 × $1 + 1,000 / 1,000,000 × $5 = $0.007`。框架可能呼叫好幾次，所以先把供應商的花費上限設為 **$0.05**。這是估算，不是帳單。

<details markdown="1">
<summary>macOS／Linux 指令與查核資訊</summary>

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
./.venv/bin/python test_crewai.py
ollama pull qwen2.5:3b
./.venv/bin/python starter.py
./.venv/bin/python starter_crewai.py

# 只有想比較 Claude 時才需要下面兩行
export ANTHROPIC_API_KEY="sk-ant-..."
./.venv/bin/python starter_anthropic.py
```

官方來源：[LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview)｜[CrewAI docs](https://docs.crewai.com/)｜[Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>套件、模型型號、價格與官方連結查核：2026-08-28 UTC。</small>
</details>

<a id="不花錢驗證程式邏輯mock-based"></a>
## 不花錢驗證程式邏輯

```powershell
.\.venv\Scripts\python.exe test.py # LangGraph 行為
.\.venv\Scripts\python.exe test_anthropic.py # 雲端版的行為
.\.venv\Scripts\python.exe test_crewai.py # CrewAI 行為
```

<a id="兩個-framework-的並排比較"></a>
## 兩個框架並排比較

| 比什麼 | LangGraph | CrewAI |
|---|---|---|
| 主要零件 | `StateGraph`、節點（node）、連線（edge） | `Agent`、`Task`、`Crew` |
| 先想什麼 | 「資料走到哪一步」 | 「誰負責哪件事」 |
| 迴圈誰控制 | 你自己畫出每個分岔 | `Crew.kickoff()` 幫你處理 |
| 摘要有誤時先查哪裡 | `starter.py` 的 `tool_node` 怎麼把搜尋結果放進 `messages` | `starter_crewai.py` 的 `Task` 要求助手根據什麼寫摘要 |
| 適合 | 有分岔、要看清楚每一步的流程 | 想先說好角色和任務怎麼分工 |
| 上手難度 | 中到高 | 低 |

### LangGraph 風格（精簡）

```python
g = StateGraph(State)
g.add_node("agent", agent_node)
g.add_node("tools", tool_node)
g.add_conditional_edges("agent", should_continue, {"tools": "tools", END: END})
g.add_edge("tools", "agent")
```

「我自己畫出整張圖：要記哪些資料、哪一步接哪一步、什麼時候走哪條路（`should_continue`）。」

### CrewAI 風格（精簡）

```python
researcher = Agent(role="Researcher", goal="...", tools=[search], llm=MODEL)
task = Task(description=query, expected_output="...", agent=researcher)
crew = Crew(agents=[researcher], tasks=[task])
crew.kickoff()
```

「我只說誰負責、要完成什麼、可以用什麼工具，其他交給框架安排。」

## 觀察重點

1. **少寫程式的代價**：CrewAI 幫你包好很多步驟，程式比較短；出錯時，要多往裡面找幾層
2. **小模型跑不跑得動**：兩邊都要實測；角色描述、工具說明和任務長度都會影響結果
3. **看得到多少**：LangGraph 看得到每一步的狀態怎麼變；CrewAI 比較容易只看到最後的結果
4. **先試哪一個**：要看清楚每一步，先試 LangGraph；想先把分工說清楚，先試 CrewAI。最後用自己的任務比一次

## 常見坑

- **LangGraph 忘了寫 `bind_tools`**：要寫 `llm.bind_tools([search])`，模型才看得到工具。沒寫，它不知道有 `search` 可以用
- **CrewAI 的模型名稱少了前面那段**：要寫供應商，例如 `"ollama/qwen2.5:3b"`，不是 `"qwen2.5:3b"`。寫錯可能連到別家服務，所以執行前先印出設定確認
- **CrewAI 回傳的不是一段文字**：`crew.kickoff()` 回傳的是 `CrewOutput` 物件。要存檔或比對文字，先用 `str(result)` 轉換

## 想看更聰明的答案？

```powershell
$env:MODEL="claude-sonnet-5"; .\.venv\Scripts\python.exe starter_anthropic.py
$env:MODEL="qwen2.5:7b"; .\.venv\Scripts\python.exe starter.py
```

`MODEL` 會一直留在這個終端機。想換回預設，執行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="qwen2.5:7b"` 設定，用 `unset MODEL` 換回預設。

## 延伸

- **邊跑邊顯示（streaming）**：LangGraph 用 `graph.stream(...)`，每做完一步就看到狀態；CrewAI 建立時寫 `Crew(..., stream=True)`，再呼叫 `crew.kickoff()`
- **記住每一步（checkpoint）**：LangGraph 加上 `InMemorySaver`，就能回到前面某一步重看
- **請人確認再繼續（Human-in-the-loop）**：練習 3 會做
