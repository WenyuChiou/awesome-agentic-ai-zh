<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 4：讓它寫程式，還是只准用工具？（Smolagents）

對應 [C3 — Workflow Graph 與 Agent 框架](../../../stages/04-agent-frameworks.md) 練習 4。
> 🎓 在專案的 `examples/stage-4/04-codeact-vs-json-tool` 資料夾開終端機，照下面的指令裝好套件，先執行離線測試。只改一個地方，再重新執行測試。檔案不需要改名，也不需要整份重寫。想看模型怎麼回答，再啟動本機模型。[怎麼用這份教材](../../../docs/HOW_TO_USE.md)

> 📚 **想學得更深？** 這裡只示範重點。想看分章節的教材，可以接著讀：
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **7.4.5 節** 用 FunctionCallAgent 示範如何用 JSON 呼叫工具。想和 CodeAct 比較，可以接著看下面的 smolagents 範例。
> - [Smolagents 官方範例](https://github.com/huggingface/smolagents/tree/main/examples)
> - 更多教材看 [C3 精選 Projects](../../../stages/04-agent-frameworks.md#-精選-projects)


<a id="兩種-agent-action-路線對照"></a>
## 兩種做法差在哪裡

| 做法 | 模型怎麼請求做事 | 哪些框架這樣做 |
|---|---|---|
| **JSON tool** | 回一段 JSON：`{"name": "tool_x", "arguments": {...}}` | OpenAI function calling、LangGraph、CrewAI |
| **CodeAct** | 直接寫一段 Python，由框架執行 | Hugging Face Smolagents |

還記得 [C1 練習 3](../../stage-3/03-react-from-scratch/README.md) 怎麼算台北和紐約的人口比嗎？當時模型用 JSON 請求程式查人口、做除法。這次用 **CodeAct**，讓模型自己寫 Python 算同一題。執行前先想想，這段程式需要讀到你電腦上的哪些檔案？

<a id="怎麼跑--兩條路徑"></a>
## 怎麼跑 — 兩種版本

> ⚠️ **每個練習都需要自己的 Python 3.11 虛擬環境（`.venv`）。** 不同框架可能需要不同版本的套件。請只安裝這一題的 `requirements.txt`，不要合併其他練習的套件清單。

離線測試 `test.py` 和 `test_anthropic.py` 都不用啟動 Docker。要執行本機版或雲端版，先啟動 Docker，確認 `docker version` 成功。接著跑 `test_docker_smoke.py` 檢查容器。
>
> 模型寫的程式只能在容器裡執行，別直接在主機上跑。這個示範容器仍可能連網，請把密碼和私密資料留在容器外。

<a id="path-a默認本機免費"></a>
### 本機版（預設、免費）

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
ollama pull qwen2.5:3b
docker version
.\.venv\Scripts\python.exe test_docker_smoke.py
.\.venv\Scripts\python.exe starter.py
```

**C3 的費用**　在本機做這一題或做完全部五題，模型 API 費用都是 **$0**。Docker 也會用到電腦資源。小模型有時得多改幾次，範例把步數上限 `max_steps` 設成 4。

<a id="path-banthropic比較雲端結果"></a>
### 雲端版（Anthropic、拿來比較）

如果改用雲端版，這題預設用的是 `anthropic/claude-haiku-4-5-20251001`。按[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)，每百萬個輸入 token 收 1 美元，每百萬個輸出 token 收 5 美元。假設一次輸入 2,000 個 token、輸出 1,000 個，這次約花 `(2,000 × 1 + 1,000 × 5) ÷ 1,000,000 = US$0.007`。

CodeAct 可能會分幾步完成任務，每次請模型回答都會計費。第一次試這題，可以先預留 **US$0.10**，實際費用依用量而定。想算整章花了多少錢，可以把五題的雲端費用加起來，重試也要算進去。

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
docker version
./.venv/bin/python test.py
./.venv/bin/python test_docker_smoke.py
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

價格公式：`input_tokens / 1,000,000 × $1 + output_tokens / 1,000,000 × $5`。

官方來源：[Secure code execution](https://huggingface.co/docs/smolagents/tutorials/secure_code_execution)｜[Python executors](https://huggingface.co/docs/smolagents/reference/python_executors)｜[Docker port publishing](https://docs.docker.com/engine/network/port-publishing/)｜[Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>套件與官方連結查核：2026-08-28 UTC。</small>
</details>

## 不花錢驗證程式邏輯

```powershell
.\.venv\Scripts\python.exe test.py # 只放行四則運算和指定的工具，並檢查容器的限制
.\.venv\Scripts\python.exe test_anthropic.py # 雲端版的設定，安全限制相同
```

這兩個離線測試**不會**執行模型寫的程式碼，也不需要開 Docker。`test_docker_smoke.py` 要自己動手跑：它會真的啟動容器，確認主機連得上，而且控制用的連接埠只開給自己的電腦（`127.0.0.1`）。先確定 `docker version` 成功再跑。這個容器還是可以上網，測試通過不代表它已經斷網。

## CodeAct 是怎麼運作的

模型不回 JSON，而是**回一段 Python 程式碼**：

````
（你）Find Taipei population, divide by NYC, give ratio.

（模型回答）
```python
pop_taipei = lookup_fact(query="Taipei population") # 2602000
pop_nyc = lookup_fact(query="New York population") # 8336000
ratio = calculator(expression=f"{pop_taipei}/{pop_nyc}") # 0.3121
print(ratio)
```

（Smolagents 執行這段程式碼，把 print 的結果交回給模型）
````

這份範例把程式碼放進 Docker 容器執行，並加上幾道限制。控制用的連接埠只開給自己的電腦（`127.0.0.1`）；多餘的系統權限都拿掉，也不能提升權限；記憶體、程序數和步數都有上限。但是容器**仍可能連到外部網路，或主機上的其他服務**，所以它只適合練習，不能直接拿去上線。真的要執行來路不明的程式碼，還要用防火牆擋住對外連線，或改用專門隔離的遠端沙箱。

## CodeAct vs JSON tool 對照

| 比什麼 | JSON tool | CodeAct |
|---|---|---|
| 模型回什麼 | 一段 JSON | 一段 Python |
| 怎麼記住中間結果 | 程式把工具結果寫進對話紀錄 | 存進變數（`pop_taipei = ...`） |
| 要算好幾步時 | 模型看完工具結果，再決定下一步 | 一次寫好幾行 |
| 每一輪的 tokens | 較少 | 較多，因為程式碼比較長 |
| 小模型做得來嗎 | 比較容易，格式固定 | 比較難，要寫出能跑的 Python |
| 出錯時看哪裡 | 每次工具呼叫的內容 | 程式碼的執行紀錄 |
| 安全 | 只准用列出的工具，並檢查參數 | 當成不可信的程式碼：要隔離、限制權限和資源 |
| 適合 | 一步就好、範圍清楚的事 | 要算好幾步、要用到中間結果的事 |

**Hugging Face 的理由**：程式碼可以把幾個動作組在一起重複使用，也能把前一步的結果存起來，交給下一步。

<a id="兩個-path-觀察重點"></a>
## 兩種版本的觀察重點

| 看什麼 | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| 寫的 Python 能不能跑 | 用同一組測試題 | 用同一組測試題 |
| 有沒有重複使用變數 | 看執行紀錄 | 看執行紀錄 |
| 比例算對了嗎 | 核對最後的數字 | 核對最後的數字 |
| 做了幾步 | 最多 4 步（`max_steps=4`） | 最多 4 步（`max_steps=4`） |
| 模型 API 費用 | 看 tokens 和步數 | $0 |

**這題的重點**：CodeAct 會執行模型寫的程式碼，所以比 JSON 工具多一種風險。先別猜哪個模型或做法比較好，用相同的任務比較成功率、步數、成本和安全限制。

## 常見坑

- **函式的說明文字（docstring）也是提示**：Smolagents 會把 `@tool` 函式的 docstring 交給模型看。寫得不清楚，模型就不知道什麼時候該用它
- **以為放進 Docker 就安全了**：這份範例只是縮小權限。上線前還要檢查容器裡裝了什麼、有哪些權限、連得到哪裡、資源上限和執行紀錄
- **`max_steps` 不夠用**　可以先查是哪一步一直重複。把上限調高可能花更多錢，程式也可能繼續重複同一個動作。
- **模型寫的程式有語法錯誤**：Smolagents 會把錯誤交回給模型改，但會多用幾步。要不要換模型，看測試結果再決定

## 想看更聰明的答案？

```powershell
$env:MODEL="anthropic/claude-sonnet-5"; .\.venv\Scripts\python.exe starter_anthropic.py
$env:MODEL="qwen2.5:7b"; .\.venv\Scripts\python.exe starter.py
```

`MODEL` 會一直留在這個終端機。想換回預設，執行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="qwen2.5:7b"` 設定，用 `unset MODEL` 換回預設。

## 延伸

- **多加幾個工具**：在函式上面加 `@tool` 就好，Smolagents 會自己讀 docstring 當說明
- **換成 `ToolCallingAgent`**：Smolagents 也能用 JSON 呼叫工具，拿同一題比一次
- **改用 Hugging Face 的線上模型**：用 `InferenceClientModel`，就不必在自己的電腦跑 Ollama
- **看 [Anthropic Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)**：Anthropic 建議先用最簡單的做法，真的需要才加複雜度
