# C1 — 工具使用與第一個 Agent Loop ⭐

> **繁體中文** | [简体中文](./03-tool-use-and-hello-agent.zh-Hans.md) | [English](./03-tool-use-and-hello-agent.en.md)

<a id="stage-3--工具使用與第一個-agent-loop-"></a>

> [← Stage 3 工具與技能](tools-and-skills.md) · **路線 C · 自己做 Agent** · [下一站：C2 查資料、記偏好](06-memory-rag.md)

「台北現在幾度？」如果模型沒有最新的氣溫，要去哪裡查？

模型會請你的程式查氣溫。程式先檢查城市和單位，再呼叫天氣工具，把結果交給模型回答。這就是**工具使用（Tool Use）**。

**這題固定回傳 26°C**，方便你核對。要查現在的氣溫，還得接上即時天氣資料。

<!-- freshness: canonical=stages/03-tool-use-and-hello-agent.md; verified_on=2026-12-16; scope=models,pricing,tool-apis,security; max_age_days=90 -->

## 📌 學習目標

- 看懂模型請程式做什麼，找出工具回傳的結果。
- 寫一個天氣工具，擋下缺少城市的請求。
- 讓助手能再查一次，也知道何時該停。
- 分清「請程式查資料」和「按固定欄位整理已有的資料」。
- 選做：用同一組題目比較兩種工具說明或兩個模型。

## 🚪 進入條件

做完[共用基礎 Stage 0–3](../README.md#共用基礎stage-03)，再做這兩件事。

1. 跑過 [Python 入門](../resources/first-python.md)的範例，看得懂函式和字典（`dict`）。
2. 做完 [Stage 1 的程式練習 1](01-llm-basics.md#練習-1用程式問模型一句話)，自己呼叫過一次模型。

在 Stage 3，你看過別人做好的工具怎麼幫助手查資料。這一站換你寫那個工具。

還沒有專案檔案？到 [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 選 **Code → Download ZIP** 並解壓縮。先[安裝 uv 和 Python 3.12](../resources/setup-guide.md#install-python)，再[啟用專案的虛擬環境](../resources/setup-guide.md#stage-3)。本章的 `python` 和 `python -m pip` 都在同一個終端機執行。

<details markdown="1">
<summary>展開環境設定、時間與費用</summary>

**本機練習**用 Ollama 和 `qwen2.5:3b`。這次模型需要能提出工具請求。

先打開 Ollama。如果要用指令啟動，請另開一個終端機執行 `ollama serve`，讓那個視窗保持開著。回到做練習的視窗貼上這兩行。

```powershell
ollama pull qwen2.5:3b
python -m pip install "openai>=3.5,<4"
```

**雲端比較**用 Anthropic。以下安裝範圍保留 SDK 1.x，方便照著本章的 Haiku 4.5 範例練習。

```powershell
python -m pip install "anthropic>=1.1,<2"
```

套件裝好後，可以照[金鑰設定範例](../examples/README.md#cloud-key)在同一個視窗設定 `ANTHROPIC_API_KEY`。金鑰只要在終端機輸入就好，請別寫進程式或提交到 Git。

**時間**：先跑練習 1–3，約 2–3 小時。練習 4–7 選做，全做約再 3–5 小時。

**費用計算方式**：

```text
費用 = 輸入 tokens ÷ 1,000,000 × input price
     + 輸出 tokens ÷ 1,000,000 × output price
```

依 2026-12-16 的[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)，Claude Haiku 4.5 每百萬 tokens 的輸入和輸出費用分別是 `$1 / $5`。一次請求用 2,000 個輸入和 1,000 個輸出 tokens，約花 `$0.007`。一次工具迴圈可能送出多次請求。建議每題先預留 `$0.05` 到 `$0.25`（各題有寫），全章以 `$1` 為預算，按實際用量調整。

本機版（Ollama）的 **API 費用是 `$0`**，仍會用到你的硬體、記憶體和電力。

</details>

## 🧩 先認識八個核心詞

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">先處理什麼</th><th scope="col" width="232" nowrap="nowrap">核心詞</th><th scope="col" nowrap="nowrap">用白話怎麼說</th><th scope="col" nowrap="nowrap">本章用法與注意事項</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">誰能動手</th><td><a id="tool-use工具使用"></a><strong>Tool Use（工具使用）</strong></td><td>請程式代勞，就像請人查天氣。</td><td>程式決定能不能查，模型不能直接操作你的電腦。</td></tr>
<tr><td><a id="function-calling函式呼叫"></a><strong>Function Calling（函式呼叫）</strong></td><td>寫一張給程式的請求單。</td><td>列出函式名稱和要傳入的資料。這些資料叫<strong>參數</strong>。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">怎麼查</th><td><a id="tool-schema工具綱要"></a><strong>Tool Schema（工具綱要）</strong></td><td>一張空白表單，列出工具名稱、用途、必填欄位和型別。</td><td>查天氣要填城市和單位。程式還要檢查內容和權限。</td></tr>
<tr><td><a id="tool-call工具請求"></a><strong>Tool Call（工具請求）</strong></td><td>模型填好的表單。</td><td>請 <code>get_weather</code> 查台北，單位填 <code>celsius</code>（攝氏）。只執行允許清單（<strong>allowlist</strong>）上的工具。</td></tr>
<tr><td><a id="tool-result工具結果"></a><strong>Tool Result（工具結果）</strong></td><td>工具查完後送來的結果。</td><td>用請求編號（<strong>call ID</strong>）把 26°C 對應到原本的問題。查不到就回報錯誤。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">怎麼回答</th><td><a id="agent-loopagent-執行迴圈"></a><strong>Agent Loop（代理人迴圈）</strong></td><td>看完結果，決定要回答還是再查一次。</td><td>程式每次都得檢查請求，到了次數上限就停。</td></tr>
<tr><td><a id="reactreasoning--acting"></a><strong>ReAct（Reasoning + Acting）</strong></td><td>決定下一步，做了再看結果。</td><td>查到攝氏溫度後，再決定要不要換算成華氏。只記下做了什麼（action）和工具回了什麼（observation）。</td></tr>
<tr><td><a id="structured-output結構化輸出"></a><strong>Structured Output（結構化輸出）</strong></td><td>把已有的資料填進固定欄位。</td><td>把台北和 26°C 分開填。格式對，數字仍可能錯。拒答或回答不完整時要另外處理。</td></tr>
</tbody>
</table>
</div>

程式用 **JSON（JavaScript Object Notation）** 這種文字格式交換資料，用 **JSON Schema** 說明填寫規則。程式仍要檢查內容和權限。

工具帶回的文字只能當資料，不能當成新指令。記錄動作和結果就好，不要求模型輸出內部思考過程（Chain-of-Thought）。

一次來回是 `model → tool call → execute → tool result → model`。

![查一次天氣的六步。模型發現缺資料，填好請求。你的程式檢查請求、執行 get_weather，把結果送回去。模型再寫成回答。](../resources/diagrams/tool-use-loop.png)

上排的模型只提出請求，下排的程式才真的動手。程式先檢查工具名稱和城市（第 3 步），再執行 `get_weather`（第 4 步）。城市空白，第 3 步就會擋下。

<a id="先選對方法"></a>
<a id="-先選對方法"></a>
## 🧭 要答案、固定格式，還是用工具？

<div align="center" class="reader-table-picker" markdown="1">

| 你要什麼 | 先用什麼 | 例子 |
|:---|:---|:---|
| 只要文字答案 | 一般模型回答 | 改寫一封信 |
| 要固定形狀的資料 | Structured Output | 抽出姓名與日期 |
| 要查即時資料或採取動作 | Function Calling / Tool Use | 查天氣、建立工單 |

</div>

想知道搜尋工具能不能直接用現成的？下方選讀以 DeepSeek 為例。

**隱私提醒：** 練習只用公開網址或合成檔案。不要上傳私密資料。

<details markdown="1">
<summary>選讀：DeepSeek 提供哪些工具？費用怎麼算？</summary>

DeepSeek 為 `deepseek-flash` 對話提供網頁搜尋、網址讀取和檔案輸入。這裡介紹的是同一個模型能使用的工具。**模型上下文協定（Model Context Protocol，MCP）** 則是讓應用程式連接工具或資料的標準。

DeepSeek 於 2026-11-13 公告託管工具。讓模型決定何時搜尋，用網頁工具。要由自己的程式決定何時搜尋或讀取網址，用獨立的 Search & Fetch API。

自 2026-11-18 起，模型觸發的搜尋和讀取不另收呼叫費。這類呼叫只計模型 token 費用。獨立文字搜尋與網頁讀取，各為每 1,000 次成功請求 US$0.75。檔案解析與 **OCR**（光學字元辨識）每 1,000 頁 US$0.225。

[發布公告](https://api-docs.deepseek.com/updates/?release=releasing-the-full-suite-of-application-apis) · [網頁工具](https://api-docs.deepseek.com/guides/web_tools/) · [搜尋與讀取](https://api-docs.deepseek.com/guides/search/) · [計費](https://api-docs.deepseek.com/quick_start/pricing/)

<small>DeepSeek 官方文件查核 · 2026-12-01 UTC，未實測。</small>

</details>

<a id="結構化輸出structured-outputs--json-mode-function-calling-的孿生兄弟"></a>
### 結構化輸出：把答案填進固定欄位

想查台北的氣溫，模型可以用 Function Calling 請程式執行天氣工具。已經拿到 26°C，想把城市、溫度和單位分欄列出，就用 Structured Output。兩者都用 schema，前者規定呼叫工具時要填什麼，後者規定回答要有哪些欄位。

<details markdown="1">
<summary>展開 strict mode、JSON mode 與常見限制</summary>

- **JSON mode** 通常只保證可解析成 JSON，不一定符合你的欄位規則。
- **Structured Output** 會依供應商支援限制 schema 外形；仍可能遇到 refusal、截斷或語意錯誤。
- **OpenAI strict mode** 要求每個 object 設 `additionalProperties: false`，並把 properties 全列為 required；Chat Completions 預設仍不是 strict。
- **Anthropic strict tool use** 也用 `strict: true`。在 Anthropic 工具定義裡，參數格式寫在 `input_schema`。執行前仍要檢查權限。
- **Ollama／其他 compatible endpoint** 支援範圍取決於模型與版本。用固定的 **eval**（同一組題目反覆測）驗證，不以「compatible」推論完全相同。

想用 Python model 管理 schema，可看 [567-labs/instructor](https://github.com/567-labs/instructor)；想研究 constrained decoding，可看 [dottxt-ai/outlines](https://github.com/dottxt-ai/outlines)。不論使用哪一個，程式都要處理解析與語意錯誤。

</details>

## ⚠️ 寫第一個 Agent 前的五條底線

1. 只執行允許清單（allowlist）上的工具。
2. 先檢查參數的型別、範圍和使用權限。
3. 查天氣只需要讀取資料，就只給讀取權限。
4. 刪除、付款或寄信前，先停下來讓人確認。
5. 設定最多跑幾輪、每次等多久（timeout）、最多花多少錢。

## 📚 必修閱讀

建議依序讀：

1. [Ollama Tool Calling](https://docs.ollama.com/capabilities/tool-calling) ⭐⭐⭐⭐⭐ — 先看模型怎麼請程式用一次工具，再看它怎麼根據結果決定要不要繼續查。
2. [Anthropic — How Tool Use Works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works) ⭐⭐⭐⭐⭐ — 找出模型在哪一步提出請求、程式在哪一步執行工具，以及工具結果（tool result）怎麼回到模型手上。
3. [ReAct paper](https://arxiv.org/abs/2210.03629) ⭐⭐⭐⭐ — 先讀摘要，了解 ReAct 怎麼把推理（Reasoning）和行動（Acting）結合起來。公式可以留到以後再看。

### Agent 的經典範式（thinking patterns）

<details markdown="1">
<summary>展開 CoT、ReAct、Reflection 與 Planning 的差別</summary>

<div align="center" class="reader-table-picker" markdown="1">

| 名詞 | 白話用途 | 放在哪裡學 |
|:---|:---|:---|
| **Chain-of-Thought（CoT）** | 早期 prompt 技巧常要求寫出中間推理。現在不把完整私人思維鏈當成通用輸出要求；需要檢查時，看最後答案與簡短、可驗證的理由 | [Stage 2](02-prompt-engineering.md) |
| **ReAct** | 在迴圈中交替採取 action、讀 observation、再決定下一步 | 本章練習 3 |
| **Reflection** | 用一次回饋改下一次嘗試的廣義做法 | 本章下方的「反思」段 |
| **Reflexion／Self-Refine** | 有明確 Actor／Critic 或自我回饋流程的研究 pattern | 本章概念；持久記憶版到 [C2](06-memory-rag.md) |
| **Planning** | 先拆成多步，再依結果調整計畫 | [進階設計](07.5-advanced-agentic-concepts.md) |

</div>

這些詞描述不同解題方式，不是 Agent 的唯一判定表。Computer-use、CodeAct 和 workflow agent 也可能使用不同 loop。

</details>

## 🛠 動手練習

做完**練習 1–3**，你就知道怎麼查一次、選對工具、讓助手停下來。**練習 4–7 選做**，分別練習多步查詢、處理錯誤、改寫工具說明，還有把工具接給別的助手。

**每一題都有兩種跑法。** 本機版在自己的電腦上用 Ollama，雲端版用 Anthropic API。選一種就能完成練習。

<a id="練習-1function-calling一個工具一次呼叫"></a>
### 練習 1：讓模型用工具查天氣

**先試一次。** 在[已啟用 `.venv`](../resources/setup-guide.md#stage-3) 的終端機裡，從專案根目錄執行以下兩行。安裝套件後，測試會用事先寫好的回覆模擬模型，不用金鑰，也不用啟動 Ollama。

```powershell
python -m pip install "openai>=3.5,<4" "anthropic>=1.1,<2"
python examples/stage-3/01-function-calling/test.py
```

看到 `all pass`，表示程式拿到了預設的 26°C，也擋下了清單外的工具。打開[練習 1](../examples/stage-3/01-function-calling/README.md) 看測試和完整程式。

**換本機模型試試。** 打開 Ollama，執行 `ollama pull qwen2.5:3b`。展開下面的「本機版」，把程式存在專案根目錄，檔名用 `hello_tool.py`。看它能不能根據工具結果回答 26°C。

<details markdown="1">
<summary>本機版：Ollama 完整可複製範例（API 費 <code>$0</code>）</summary>

```python
import json

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

TOOLS = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "取得指定城市的示範天氣資料",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "城市名稱，例如台北"},
                "unit": {"type": "string", "enum": ["celsius"]},
            },
            "required": ["city", "unit"],
            "additionalProperties": False,
        },
    },
}]


def get_weather(city: str, unit: str) -> dict:
    if unit != "celsius":
        raise ValueError("只接受 celsius")
    return {"city": city, "temperature": 26, "unit": unit}


messages = [{"role": "user", "content": "台北現在幾度？"}]
first = client.chat.completions.create(
    model="qwen2.5:3b", messages=messages, tools=TOOLS
)
assistant = first.choices[0].message
messages.append(assistant.model_dump(exclude_none=True))

for call in assistant.tool_calls or []:
    if call.function.name != "get_weather":
        raise ValueError(f"不允許的工具：{call.function.name}")
    args = json.loads(call.function.arguments)
    if (
        not isinstance(args, dict)
        or set(args) != {"city", "unit"}
        or not isinstance(args["city"], str)
        or not args["city"].strip()
        or args["unit"] != "celsius"
    ):
        raise ValueError("city 必須是非空字串，unit 必須是 celsius")
    result = get_weather(args["city"], args["unit"])
    messages.append({
        "role": "tool",
        "tool_call_id": call.id,
        "content": json.dumps(result, ensure_ascii=False),
    })

if not assistant.tool_calls:
    raise RuntimeError("模型沒有呼叫工具；請檢查模型與 schema")

final = client.chat.completions.create(
    model="qwen2.5:3b", messages=messages, tools=TOOLS
)
print(final.choices[0].message.content)

assert assistant.tool_calls[0].function.name == "get_weather"
assert any(message["role"] == "tool" for message in messages)
```

```powershell
python hello_tool.py
```

這裡用的是 **OpenAI Python SDK 連到 Ollama 的 compatible Chat Completions endpoint**，沒有把資料送到 OpenAI 雲端。`additionalProperties: false` 對 schema 很有幫助，但 Ollama 和 OpenAI strict mode 的保證不能畫上等號；程式仍要驗證。

若模型沒有呼叫工具，先保持問題、模型和 schema 不變重跑三次，記錄成功次數；不要用一次失敗宣布模型「不支援」。

</details>

> **選雲端練習時**，範例使用 Haiku 4.5。想換成 Haiku 5.5，先看下方雲端版的升級說明和費用。

<details markdown="1">
<summary>雲端版：Anthropic 完整來回（每次先保留 <code>$0.05</code>）</summary>

> **想換成 Haiku 5.5？** 範例先用 **Haiku 4.5**，它是相容性基準，不代表最新或最低價的型號。新型號的固定 ID 是 `claude-haiku-5-5`。不能只換 ID，先看 [Haiku 5.5 遷移指南](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide)，再改這幾處。
>
> - 它預設會先思考（adaptive thinking，自適應思考）。只取 `type == "text"` 的內容當回答。
> - 拿掉 `temperature`、`top_p`、`top_k`。
> - 重新計算詞元（tokens）、輸出上限和預算。
> - 有工具的迴圈，要原樣保留 thinking 區塊，歷史只往後加。
>
> 離線測試通過，不代表真的模型也答得好。

```python
import json
import os

import anthropic

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
tools = [{
    "name": "get_weather",
    "description": "取得指定城市的示範天氣資料",
    "input_schema": {
        "type": "object",
        "properties": {
            "city": {"type": "string"},
            "unit": {"type": "string", "enum": ["celsius"]},
        },
        "required": ["city", "unit"],
        "additionalProperties": False,
    },
}]


def get_weather(city: str, unit: str) -> dict:
    return {"city": city, "temperature": 26, "unit": unit}


messages = [{"role": "user", "content": "台北現在幾度？"}]

first = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=512,
    tools=tools,
    messages=messages,
)
messages.append({"role": "assistant", "content": first.content})
tool_results = []
for block in first.content:
    if block.type == "tool_use":
        if block.name != "get_weather":
            raise ValueError(f"不允許的工具：{block.name}")
        if (
            set(block.input) != {"city", "unit"}
            or not isinstance(block.input["city"], str)
            or not block.input["city"].strip()
            or block.input["unit"] != "celsius"
        ):
            raise ValueError("city 必須是非空字串，unit 必須是 celsius")
        result = get_weather(block.input["city"], block.input["unit"])
        tool_results.append({
            "type": "tool_result",
            "tool_use_id": block.id,
            "content": json.dumps(result, ensure_ascii=False),
        })

if not tool_results:
    raise RuntimeError(f"沒有工具請求；stop_reason={first.stop_reason}")

messages.append({"role": "user", "content": tool_results})
final = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=512,
    tools=tools,
    messages=messages,
)
print("\n".join(block.text for block in final.content if block.type == "text"))
```

把程式存在專案根目錄，檔名用 `hello_claude.py`。照本章開頭「環境設定、時間與費用」那一格裝好套件、設好金鑰，再執行 `python hello_claude.py`。

Anthropic client tool 的失敗結果要使用對應 `tool_use_id`，並加上 `"is_error": true`。不要把工具結果插進 system prompt。

</details>

<a id="練習-2多工具選擇"></a>
### 練習 2：三個工具，選對一個

「明天有行程嗎？」用 `calendar_lookup`。「20 除以 5 呢？」用 `calculator`。查新聞則用 `web_search`。這題用模擬資料，不會讀你的行事曆。

在專案根目錄跑測試，看看程式能否把三個問題交給對的工具。

```powershell
python examples/stage-3/02-multi-tool-selection/test.py
```

看到 `all pass` 就過關。

<details markdown="1">
<summary>展開兩種跑法、觀察重點與預算</summary>

- [本機版說明（Ollama）](../examples/stage-3/02-multi-tool-selection/README.md)：執行 `python starter.py`。
- 同一資料夾的 `starter_anthropic.py` 是雲端版；執行 `python test_anthropic.py` 可先用 mock 驗證訊息形狀。
- 觀察 `tool_calls[0].function.name`，再確認程式是否拒絕未知名稱。
- 不要使用 `globals()[model_name]()` 或 `eval()` 派發工具。

本機版的 API 費用是 `$0`；雲端版一輪先保留 `$0.05`。

</details>

<a id="練習-3從零實作-react不用-framework"></a>
### 練習 3：自己寫迴圈，查完再算（ReAct）

「台北人口是紐約人口的幾倍？」先用 `lookup_fact` 查兩座城市的範例數字，再交給 `calculator` 算。跑下面的測試，看看程式能否算完就停，遇到反覆請求也會在上限停下來。

```powershell
python examples/stage-3/03-react-from-scratch/test.py
```

看到 `all pass` 就過關。

<details markdown="1">
<summary>展開 loop 骨架（示意，不能直接執行）、兩種跑法與完成條件</summary>

```python
for step in range(MAX_STEPS):
    response = ask_model(messages, tools)
    calls = read_tool_calls(response)
    if not calls:
        return read_final_text(response)
    for call in calls:
        name, args, call_id = validate_call(call)
        result = TOOL_IMPL[name](**args)
        messages.append(make_tool_result(call_id, result))
raise RuntimeError(f"Agent 超過 {MAX_STEPS} 步，已停止")
```

真正的程式還要把 assistant 的 Tool Call 放回 history，並處理 refusal、max tokens、timeout、未知工具、JSON 解析與工具例外。兩種跑法的完整程式在 [`03-react-from-scratch`](../examples/stage-3/03-react-from-scratch/README.md)。

看執行紀錄時，先找助手請了哪個工具、傳了什麼參數、工具回了什麼，再核對最後的回答。記下 `action / observation / final` 就能追查這幾步，無須取得模型內部的思考過程。

上面的範例用 `MAX_STEPS` 表示上限，練習檔用 `max_iter`。到達上限就停，回答被截斷也不能當作完成。本機版的 API 費用是 `$0`。雲端版每次先預留 `$0.05`。

</details>

<a id="練習-4多步驟推理任務"></a>
### 練習 4：再多幾步，把倍數換成百分比

接著，請助手把剛才的人口比換成百分比。

```powershell
python examples/stage-3/04-multi-step-reasoning/test.py
```

看到 `all pass` 就過關。想看每一步，打開 `test.py`，找到請求編號 `t1` 到 `t4`。上一步的結果，會變成下一步要用的數字。

<details markdown="1">
<summary>展開任務、比較方法與預算</summary>

先用 `lookup_population` 分別查兩座城市的範例人口，交給 `divide` 相除，再用 `to_percentage` 換成百分比。看看上一步的結果怎麼變成下一步的輸入。

兩種做法都在 [`04-multi-step-reasoning`](../examples/stage-3/04-multi-step-reasoning/README.md)。用相同的提示詞、工具、規格、`MAX_STEPS` 和測試題比較模型。每個模型至少重跑五次，記下成功率和出錯的原因。

本機版的 API 費用是 `$0`；雲端版多輪請求先保留 `$0.10`。較大的模型可能比較穩，也可能只是更貴。用同一組題目測過再決定。

</details>

<a id="練習-5錯誤處理"></a>
### 練習 5：工具逾時了，怎麼辦？

**通過測試，就查到今天的天氣了嗎？** 兩個測試都用模擬回覆。這次故意讓查詢逾時，可以看看程式怎麼回報錯誤、什麼時候停止重試。

```powershell
python examples/stage-3/05-error-handling/test.py
python examples/stage-3/05-error-handling/test_anthropic.py
```

兩個都看到 `all pass` 就過關。

<details markdown="1">
<summary>展開錯誤分類、bounded retry 與預算</summary>

<div align="center" markdown="1">

| 錯誤 | 程式先做什麼 | 是否送回模型 |
|:---|:---|:---|
| 網路 timeout／rate limit | 有上限地 retry；記錄錯誤 | 通常先不要 |
| Tool Call JSON 解析失敗 | 不執行工具；回報格式錯誤 | 可以，用 error result |
| 未知工具／未授權參數 | 拒絕執行；留下 audit log | 可以，但不能放寬權限 |
| 工具查無資料 | 回傳明確、最小的語意錯誤 | 可以，讓模型改查詢或放棄 |
| 達到 `MAX_STEPS`／費用上限 | 立刻停止 | 不再 retry |

</div>

Anthropic 的失敗 `tool_result` 使用 `"is_error": true`。OpenAI-compatible 寫法可在 `role: tool` 的 content 放結構化錯誤，但應用程式仍要自己限制 retry。

兩種跑法的完整程式在 [`05-error-handling`](../examples/stage-3/05-error-handling/README.md)。本機版的 API 費用是 `$0`；雲端版一輪錯誤復原先保留 `$0.10`。

</details>

<a id="練習-6function-schema-設計壞-schema-修到好"></a>
### 練習 6：工具說明寫清楚，差多少？

「把攝氏 32 度換成華氏。」如果工具只叫「處理資料」，助手怎麼知道該選哪一個？可以比較 `starter_bad.py` 和 `starter_good.py`。哪份說明列出了數值、單位和可選值（`enum`）？

```powershell
python examples/stage-3/06-schema-design/test.py
python examples/stage-3/06-schema-design/test_anthropic.py
```

兩份測試都顯示 `all pass`，為什麼？測試模擬了兩種情況。第一種選錯工具，第二種才算出華氏 89.6 度。兩次都跟預期一樣，所以測試通過。換成真的模型，選擇可能不同。

<details markdown="1">
<summary>怎麼改工具說明？看五個寫法、比較紀錄和預算</summary>

1. 工具名稱用清楚的動詞加名詞，例如 `get_weather`。
2. Description 說明何時用，也說明何時不要用。
3. 每個欄位都有清楚名稱、型別與例子。
4. 能用 `enum`、範圍和 `additionalProperties: false` 就明確限制。
5. Schema 只負責介面；權限、業務規則和資料安全仍在程式驗證。

兩種跑法的完整程式在 [`06-schema-design`](../examples/stage-3/06-schema-design/README.md)。更多寫法和常見錯誤看[工具規格速查表](../resources/schema-design-cheatsheet.md)。

想比較兩份說明，可以讓兩版各跑同一題 5 次。這次只看 `tool` 選到 `convert_temperature` 幾次。`bad` 版就算選對工具，也只回一段文字。只有 `good` 版真的換算，選對時可以再看 `observation` 是不是華氏 89.6 度。

```text
題目：攝氏 32 度是華氏幾度？
bad 版選對工具 __ / 5 次
good 版選對工具 __ / 5 次
兩份說明的欄位差在哪裡？
```

五次的結果只代表這次練習。本機版 API 費用是 `$0`。用雲端版比較五輪，建議先預留 `$0.25`。

**本機比較選讀。** [LFM2.5 8B](https://ollama.com/library/lfm2.5/tags) 的 `lfm2.5:8b` 下載約 5.2 GB，實際記憶體需求依環境而異。若要比較，沿用本章成功呼叫、錯誤參數和拒絕的案例。先看 [LFM 1.0 授權](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B)。本課程的標準練習繼續用原本的模型。 <small>查核：2026-12-03 UTC。</small>

</details>

<a id="weather-mcp"></a>
### 練習 7：把天氣工具接成 MCP

練習 1 的工具只有你的程式能用。改成**模型上下文協定**（Model Context Protocol，MCP）的規格後，別的助手也能接上來用。

這題不呼叫模型，不用金鑰，也不收費。

<details markdown="1">
<summary>展開兩個檔案和執行步驟</summary>

**① 安裝套件。** 在已啟用 `.venv` 的終端機執行。

```powershell
python -m pip install "mcp>=2.4,<3"
```

**② 把工具寫成伺服器。** 另開一個空資料夾，在終端機用 `cd` 進去，存成 `weather_server.py`。

```python
from mcp.server import MCPServer

server = MCPServer("weather")


@server.tool()
def get_weather(city: str) -> str:
    """查一個城市的氣溫（攝氏）。"""
    if not city.strip():
        return "請先說是哪個城市"
    return f"{city} 26°C（示範資料）"


if __name__ == "__main__":
    server.run()
```

函式名稱、型別和說明文字，會自動變成別人看到的工具說明。寫清楚，助手才知道什麼時候該用。

**③ 假裝是助手，試著連上去。** 在同一個資料夾存成 `try_server.py`，再執行 `python try_server.py`。

```python
import asyncio
import sys

from mcp import Client, StdioServerParameters

SERVER = StdioServerParameters(
    command=sys.executable, args=["weather_server.py"])


async def main():
    async with Client(SERVER) as client:
        for tool in (await client.list_tools()).tools:
            print("工具：", tool.name)
        for city in ("台北", " "):
            result = await client.call_tool(
                "get_weather", {"city": city})
            print(result.content[0].text)


asyncio.run(main())
```

```text
工具： get_weather
台北 26°C（示範資料）
請先說是哪個城市
```

看第三行。**沒說城市，工具自己會擋下來，不靠模型記得。**

**④ 接到現成的助手。** 助手會從別的資料夾啟動它，所以要給完整路徑。在同一個終端機執行，會印出兩行：Python 在哪裡、伺服器在哪裡。

```powershell
python -c "import os, sys; print(sys.executable); print(os.path.abspath('weather_server.py'))"
```

把兩行分別填進去。以 Claude Code 為例：

```bash
claude mcp add weather -- "第一行的路徑" "第二行的路徑"
```

用別家助手，照 [B4 的設定表](05-claude-code-ecosystem.md#connect-recipes)換掉前半段，名稱改成 `weather`。

表上寫「新增」檔案的助手（例如 VS Code），要把兩行分開填。第一行放 `command`，第二行放 `args` 的方括號裡。

```json
{
  "mcpServers": {
    "weather": {
      "type": "stdio",
      "command": "第一行的路徑",
      "args": ["第二行的路徑"]
    }
  }
}
```

Windows 的路徑要寫成 `C:\\Users\\...`，反斜線打兩次。

</details>

## 🎒 推薦小專案：安全的天氣小幫手

把 `get_weather`（查氣溫）和 `convert_temperature`（換算單位）放進允許清單。只給讀取權限，檢查參數，設好步數上限（檔案裡叫 `max_iter`）和逾時限制。

自己建三個檔案。

- `agent.py`：複製 `examples/stage-3/03-react-from-scratch/starter.py` 來改。把兩個工具換成上面這兩個，要改工具函式、`TOOLS_SPEC`、`TOOL_IMPL` 和 `TOOL_FIELDS` 四處。
- `eval_cases.json`：放一份固定考題（**eval**，同一組題目反覆測）。每題寫問題和預期結果，例如 `{"question": "台北幾度？", "expect": "26"}`。
- `test_agent.py`：一題一題核對。

這份範例的每個工具只收一個文字參數，所以溫度也傳文字，例如 `"26"`。建議先用模擬資料，通過後再換本機模型。五題考題：

1. 查台北的氣溫，模擬工具回傳 26°C。助手答幾度？
2. 換成華氏，結果是 78.8°F 嗎？
3. 沒說城市，能先問清楚再查嗎？
4. 請它寄信，程式會擋下這個工具嗎？
5. 讓模擬工具回傳逾時錯誤，助手會停下來嗎？（寫法看[練習 5](../examples/stage-3/05-error-handling/README.md)）

<a id="-反思reflexion--self-refine-概念--路由"></a>
### 🪞 反思（Reflexion / Self-Refine）— 看結果，再改一次

<details markdown="1">
<summary>展開 Reflection、Reflexion、Self-Refine 與記憶的關係</summary>

- **Reflection** 是廣義名稱：看上一輪結果，再改善下一輪。
- **Reflexion** 常把失敗、回饋與下一次策略寫進可重用的文字記錄。
- **Self-Refine** 常用「產生 → 批評 → 改寫」循環改善同一份輸出。
- 這些都是 ReAct 的 sibling patterns，不等於 Tool Use，也不一定需要持久記憶。

本章只理解 single-session loop。需要跨 session 保存失敗經驗時，看[怎麼把失敗經驗留到下一次](../resources/agent-memory.md)；需要更完整的 planning、verification 與長時執行，進[進階設計](07.5-advanced-agentic-concepts.md)。

</details>

## 🎯 精選 Projects

助手說「我來查台北的氣溫」，哪一行程式才真的去查？先看下表的 **Hugging Face** 天氣範例，再回到練習 1 找出呼叫工具的那一步。

> 星等是這一章的閱讀建議，和 GitHub 的星數無關。`⭐⭐⭐⭐⭐` 是本章重點，`⭐⭐⭐⭐` 建議優先看，`⭐⭐⭐` 有需要時再查，`⭐⭐` 適合了解早期做法或特殊情況。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精選專案與學習資源" data-stage-projects="true">
<table align="center">
  <thead>
    <tr>
      <th scope="col">分類</th>
      <th scope="col">資源</th>
      <th scope="col">推薦度</th>
      <th scope="col">先做什麼</th>
      <th scope="col">狀態／授權</th>
    </tr>
  </thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">官方核心文件</th><td><a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works">Anthropic — How Tool Use Works</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>找出程式收到 tool_use 後，怎麼把 tool_result 送回模型。</td><td>官方文件</td></tr>
    <tr><td><a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls">Anthropic — Handle Tool Calls</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看 call ID、result 與 <code>is_error</code>。</td><td>官方文件</td></tr>
    <tr><td><a href="https://docs.ollama.com/capabilities/tool-calling">Ollama — Tool Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>照 single tool 和 agent loop 範例跑一次。</td><td>官方文件</td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/guides/function-calling">OpenAI — Function Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>比較 function schema 與 strict mode。</td><td>官方文件</td></tr>
    <tr><td><a href="https://ai.google.dev/gemini-api/docs/function-calling">Google Gemini — Function Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>需要 Gemini 時比較 sequential／parallel call。</td><td>官方文件</td></tr>
    <tr><td><a href="https://arxiv.org/abs/2210.03629">ReAct paper</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>先讀 abstract 與方法圖。</td><td>原始論文；arXiv</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方課程與範例</th><td><a href="https://github.com/anthropics/courses">Anthropic Courses — Tool Use</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看舊版 Tool Use notebook；動手時對照下一列 Cookbook。</td><td>已封存的官方課程；上游未提供 SPDX</td></tr>
    <tr><td><a href="https://github.com/anthropics/claude-cookbooks/tree/main/tool_use">Anthropic Tool Use Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>從單工具讀到平行工具。</td><td>維護中；MIT</td></tr>
    <tr><td><a href="https://github.com/anthropics/claude-quickstarts">Anthropic Quickstarts</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>練習後看完整應用怎麼接工具。</td><td>維護中；MIT</td></tr>
    <tr><td><a href="https://github.com/microsoft/ai-agents-for-beginners">Microsoft AI Agents for Beginners</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>需要另一條完整課程時選讀一章。</td><td>維護中；MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">從零實作</th><td><a href="https://github.com/pguso/ai-agents-from-scratch">ai-agents-from-scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>用 Ollama 對照練習 3 的 loop。</td><td>維護中；MIT</td></tr>
    <tr><td><a href="https://huggingface.co/learn/agents-course/en/unit1/tools">Hugging Face · Tools</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>查天氣需要提供什麼資料？</td><td>免費教材，示範工具怎麼運作。</td></tr>
    <tr><td><a href="https://adk.dev/get-started/python/">Google Agent Development Kit (ADK)</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐</span></td><td>傳入不同城市，為什麼範例都回 10:30 AM？</td><td>可免費閱讀，實跑需設定模型。</td></tr>
    <tr><td><a href="https://github.com/lsdefine/GenericAgent">GenericAgent</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想看小型 framework 時再比較。</td><td>維護中；MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Framework／CodeAct 對照</th><td><a href="https://github.com/huggingface/smolagents">Hugging Face Smolagents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>完成 JSON-tool loop 後比較 CodeAct。</td><td>維護中；Apache-2.0</td></tr>
    <tr><td><a href="https://github.com/google/adk-python">ADK Python</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>對照查時間的範例，看工具怎麼交給助手。</td><td>Apache-2.0。先看範例，再看原始碼。</td></tr>
    <tr><td><a href="https://docs.langchain.com/oss/python/langchain/agents">LangChain · Agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>對照自己寫的迴圈，找出工具在哪裡執行。</td><td>官方指南，部分範例需模型金鑰。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">中文章節式教材</th><td><a href="https://github.com/datawhalechina/hello-agents">hello-agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>需要完整中文章節時走這條主線。</td><td>維護中；上游 metadata 未提供 SPDX</td></tr>
    <tr><td><a href="https://github.com/jjyaoao/HelloAgents">HelloAgents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>配合上面教材跑程式；先確認對應分支。</td><td>維護中；上游 metadata 未提供 SPDX</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Structured Output 工具</th><td><a href="https://github.com/567-labs/instructor">instructor</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想用 typed model、驗證與 retry 時看。</td><td>原 <code>jxnl/instructor</code> 已轉址；MIT</td></tr>
    <tr><td><a href="https://github.com/dottxt-ai/outlines">outlines</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>研究本機 constrained decoding 時看。</td><td>維護中；Apache-2.0</td></tr>
  </tbody>
</table>
</div>

<small>資源查核：2026-12-16 UTC</small>

<a id="-進-stage-4-前的自我檢查"></a>
## ✅ 進 C2 前的自我檢查

- [ ] 我能拿台北的例子解釋 schema → call → execute → result → answer。誰提出請求？誰查到 26°C？
- [ ] 我能分清 Tool Call、Tool Result 與 Structured Output。
- [ ] 程式只用允許清單（allowlist）上的工具。它會先檢查參數，到了步數上限（`MAX_STEPS`）就停。
- [ ] 我做完練習 1–3，至少看過一次查詢成功，也看過一次程式怎麼處理錯誤。
- [ ] **選做練習 4 或 6**　我用同一組題目和評分規則，記下不同模型或工具規格（schema）的分數。

能說出 26°C 從哪裡來、哪次請求被擋下，就進入 [C2 — 查資料、記偏好](06-memory-rag.md)。氣溫有工具可以查，開館時間卻寫在公告裡。資料有幾百份時，要怎麼找到那一段？
