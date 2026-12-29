<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 2：一個查、一個寫、一個審稿（CrewAI）

對應 [C3 — Workflow Graph 與 Agent 框架](../../../stages/04-agent-frameworks.md) 練習 2。
> 🎓 在專案的 `examples/stage-4/02-multi-agent-roles` 資料夾開終端機，照下面的指令裝好套件，先執行離線測試。只改一個地方，再重新執行測試。檔案不需要改名，也不需要整份重寫。想看模型怎麼回答，再啟動本機模型。[怎麼用這份教材](../../../docs/HOW_TO_USE.md)

> 📚 **想學得更深？** 這裡只示範重點。想看分章節的教材，可以接著讀：
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 有兩個分工的例子。**6.2 節**用 AutoGen 組成軟體開發團隊，**6.4 節**用 CAMEL 讓兩個助手合寫一本電子書。
> - [CrewAI Examples repo](https://github.com/crewAIInc/crewAI-examples)（官方範例，有照順序做和由主管分派兩種；⚠️ 2026-04 已封存，仍可參考）
> - 更多教材看 [C3 精選 Projects](../../../stages/04-agent-frameworks.md#-精選-projects)


## 任務

讓 3 個助手合作寫一篇部落格文章的開頭。第一個找資料，第二個寫稿，第三個檢查稿子。

```
Researcher → Writer → Critic
  (找資料) (寫稿) (審稿、PASS/ISSUES)
```

CrewAI 會把找到的資料交給第二個助手，請它寫兩句開頭。**第三個助手同時看得到資料和草稿**，可以逐句核對，指出哪些說法在資料裡找不到。

<a id="怎麼跑--兩條路徑"></a>
## 怎麼跑 — 兩種版本

> ⚠️ **每個練習都需要自己的 Python 3.11 虛擬環境（`.venv`）。** 不同框架可能需要不同版本的套件。請只安裝這一題的 `requirements.txt`，不要合併其他練習的套件清單。

<a id="path-a默認本機免費"></a>
### 本機版（預設、免費）

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
ollama pull qwen2.5:3b
.\.venv\Scripts\python.exe starter.py
```

**C3 的費用**　在本機做這一題或做完全部五題，模型 API 費用都是 **$0**。如果想知道這三個角色在自己的電腦上要跑多久，可以計時看看。電腦、模型和提示詞都會影響速度。

<a id="path-banthropic比較雲端結果"></a>
### 雲端版（Anthropic、拿來比較）

如果改用雲端版，這題預設用的是 `anthropic/claude-haiku-4-5-20251001`。按[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)，每百萬個輸入 token 收 1 美元，每百萬個輸出 token 收 5 美元。假設一次輸入 2,000 個 token、輸出 1,000 個，這次約花 `(2,000 × 1 + 1,000 × 5) ÷ 1,000,000 = US$0.007`。

找資料、寫稿和審稿都可能用到模型。如果重試，費用還會增加。第一次試這題，可以先預留 **US$0.10**，實際費用依用量而定。想算整章花了多少錢，可以把五題的雲端費用加起來，重試也要算進去。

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

官方來源：[CrewAI docs](https://docs.crewai.com/)｜[LiteLLM docs](https://docs.litellm.ai/)｜[Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>套件與官方連結查核：2026-08-28 UTC。</small>
</details>

## 不花錢驗證程式邏輯

```powershell
.\.venv\Scripts\python.exe test.py # 角色、任務、交接與停止條件
.\.venv\Scripts\python.exe test_anthropic.py # 雲端版的行為
```

離線測試用範例資料模擬交接，檢查 3 個角色、3 件任務的順序和停止條件。模型寫的開頭好不好，要另外讀過才知道。

<a id="crewai-multi-agent-核心觀念"></a>
## CrewAI 怎麼安排三個助手

<a id="agent"></a>
### 角色（`Agent`）

```python
researcher = Agent(
    role="Researcher",
    goal="...", # 一句話說怎樣算做好
    backstory="...", # 背景設定，也會寫進提示詞
    tools=[search],
    llm=MODEL,
)
```

**重點**：`role` 和 `goal` 都會寫進提示詞。別只寫「Agent」，寫清楚它負責什麼，例如「Researcher who finds factual data」（負責查證事實的研究員）。

<a id="task"></a>
### 任務（`Task`）

```python
research_task = Task(
    description="Search for X and report findings.",
    expected_output="A 1-2 sentence factual entry.",
    agent=researcher,
)
```

**重點**：`expected_output` 告訴模型怎樣算合格。「兩句話、用主動語氣的開場」比「一些文字」清楚。有沒有變好，拿自己的任務比一次。

<a id="context-dependency"></a>
### 誰看得到誰的結果（`context`）

```python
write_task = Task(..., context=[research_task]) # 寫稿的看得到查到的資料
critic_task = Task(..., context=[research_task, write_task]) # 審稿的兩份都看得到
```

**重點**：`context` 決定這件任務看得到哪些前面的結果。`critic_task` 列了兩件，所以審稿的助手看得到資料，也看得到草稿。

<a id="sequential-vs-hierarchical-process"></a>
### 照順序做，或由主管分派（`process`）

```python
Crew(..., process=Process.sequential) # 一個做完，換下一個
Crew(..., process=Process.hierarchical) # 一個主管分派工作，要設 manager_llm
```

這題用 `sequential`，順序最容易看懂。`hierarchical` 多一個主管，邊做邊決定下一件交給誰。等你有評測和停止條件，再試這一種。

<a id="兩個-path-觀察重點"></a>
## 兩種版本的觀察重點

**怎麼知道審稿的助手有沒有漏看？** 本機版和雲端版預設只印出最後的審稿結果。如果結果以 `ISSUES` 開頭，畫面上可能只有問題清單，沒有草稿。

想自己核對，可以打開 `starter.py`，在 `run()` 裡的 `result = crew.kickoff()` 下一行加上這兩行。縮排照下面的範例就好。本機版和雲端版共用這個 `run()`，改一次就可以了。

```python
    for task in result.tasks_output:
        print(task.raw)
```

再跑一次，就能依序看到查到的資料、草稿和審稿結果。雲端版重跑會另外計費。

| 想確認什麼？ | 可以怎麼查？ |
|:---|:---|
| 第一個助手真的用過 `search` 嗎？ | 光看這三份文字還無法確定。要確認，還得另外記錄工具呼叫。 |
| 草稿有根據嗎？ | 把草稿的兩句話逐句對照第一個助手查到的資料。 |
| 審稿時漏掉什麼？ | 你在資料裡找不到的說法，審稿的助手有指出來嗎？ |
| 要等多久？ | 用同一個題目，分別記下本機和雲端等了多久。 |
| 模型 API 費用怎麼算？ | 本機版的 API 費用是 $0。雲端版要把每次呼叫的輸入和輸出用量都算進去。 |

假設第一個助手漏查了一個數字，後面兩個助手可能都沒注意到。這時可以先看它查到了什麼、交給下一個助手哪些資料，再決定要改提示詞、工具或停止條件。

## 常見坑

- **`expected_output` 太籠統**：只寫「Some output」，模型不知道怎樣算做好。改成「A 2-sentence blog intro paragraph in active voice」，再用同一組題目比一次
- **`context` 列少了**：沒寫 `context` 時，照順序做的 CrewAI 會把前面所有結果都傳下去；一旦寫了，就只傳你列的那些。`critic_task` 只列 `write_task`，審稿的就看不到原始資料
- **小模型帶三個角色**：可能比較慢，也可能漏掉一步。先看執行紀錄；需要時再比較 `qwen2.5:7b` 或 Claude
- **小心 `allow_delegation=True`**：打開後，角色可以互相請對方幫忙，也可能一直推來推去停不下來。一開始建議用 `False`

## 想看更聰明的答案？

```powershell
$env:MODEL="anthropic/claude-sonnet-5"; .\.venv\Scripts\python.exe starter_anthropic.py
$env:MODEL="ollama/qwen2.5:7b"; .\.venv\Scripts\python.exe starter.py
```

`MODEL` 會一直留在這個終端機。想換回預設，執行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="ollama/qwen2.5:7b"` 設定，用 `unset MODEL` 換回預設。

## 延伸

- **加一個主管**：`process=Process.hierarchical` 加上 `manager_llm=...`，由它決定誰做哪件事
- **加上記憶**：設定 `memory=True`，下次執行還記得以前的事。存記憶和找記憶時，預設會用 OpenAI 的 embedding 服務，需要金鑰；想全部留在自己的電腦，要另外設定 `embedder`
- **一次跑很多題**：`crew.kickoff_for_each(...)` 處理一批輸入，`crew.kickoff_async(...)` 是非同步執行。想邊跑邊顯示，一樣加 `stream=True`
- **邊跑邊顯示（streaming）**：建立 `Crew(..., stream=True)`，再呼叫 `crew.kickoff()`
- **請人確認再繼續（Human-in-the-loop）**：練習 3 用 LangGraph 示範；CrewAI 可以在任務上設定 `human_input=True`
