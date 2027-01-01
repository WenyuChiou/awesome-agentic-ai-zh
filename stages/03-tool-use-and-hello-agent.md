# C1 — 週末哪天適合出門？寫一個會自己查的助手

> **繁體中文** | [简体中文](./03-tool-use-and-hello-agent.zh-Hans.md) | [English](./03-tool-use-and-hello-agent.en.md)

<a id="stage-3--工具使用與第一個-agent-loop-"></a>
<a id="c1--工具使用與第一個-agent-loop-"></a>

<!-- freshness: canonical=stages/03-tool-use-and-hello-agent.md; verified_on=2026-12-16; scope=models,pricing,tool-apis,security; max_age_days=90 -->

> [← Stage 3 工具與技能](tools-and-skills.md) · **路線 C · 自己做 Agent** · [下一站：C2 查資料、記偏好](06-memory-rag.md)

「這週末哪天比較適合出門？」直接問模型，它可能講得頭頭是道，其實根本沒看過天氣。

想要答案靠得住，就讓它先查再說。這一站，你會用幾十行 Python 寫出一個小助手，**會自己查天氣，查完就停**。做好會像這樣。

```text
你問：週六和週日，哪天比較適合出門走走？
第 1 輪　請求：get_weather {"day": "週六"}
　　　　結果：{"日子": "週六", "氣溫": 26, "降雨機率": 80}
第 1 輪　請求：get_weather {"day": "週日"}
　　　　結果：{"日子": "週日", "氣溫": 29, "降雨機率": 10}
第 2 輪　回答：週日。降雨機率只有 10%，週六有 80%。
```

天氣是練習用的固定數字，方便你核對。[直接開始做](#trip-run)也可以。

## 📌 學習目標

- 分清楚哪一步是模型做的，哪一步是你的程式做的。
- 從空白檔案開始，寫出工具、工具說明和迴圈。
- 模型填錯時擋下來，問太多次就停。
- 看懂它查了什麼，再決定要不要相信答案。

![C1 會查天氣，C2 會翻公告，C3 照計畫做，共用章節自己檢查，C4 交給朋友用。](../resources/diagrams/trip-roadmap.png)

路線 C 都在做同一個出遊小助手，一站多一項本事。這一站先讓它會查天氣。

## 🚪 進入條件

做完[共用基礎 Stage 0–3](../README.md#共用基礎stage-03)，再準備這兩件事。

1. 跑過 [Python 入門](../resources/first-python.md)的範例，看得懂函式和字典（`dict`）。
2. 做完 [Stage 1 的程式練習 1](01-llm-basics.md#練習-1用程式問模型一句話)，自己用程式問過一次模型。

在 Stage 3，你看過別人做好的工具。這一站換你寫。

**平常就在寫程式？** 可以先走這條短的，其他的有需要再回頭補。

1. C1 的[練習 2](#trip-build)　自己寫工具和迴圈。
2. C3 的[練習 2](04-agent-frameworks.md#stage4-plan)和[練習 3](04-agent-frameworks.md#stage4-graph)　先列步驟，停下來等你同意。
3. C4 的[練習 1](07-multi-agent-production.md#核心練習-1eval)和[練習 3](07-multi-agent-production.md#stage7-send)　出考題，斷電重跑也不會多做一次。

跳過 C2 也沒關係，後面有現成的 `search.py` 可以複製。每站開頭的安裝指令還是要跑，也要先裝 <a href="https://ollama.com/download">Ollama</a>，下載這兩個模型。

```powershell
ollama pull qwen2.5:3b
ollama pull qwen3-embedding:0.6b
```

還沒有專案檔案？到 [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 選 **Code → Download ZIP** 並解壓縮。先[安裝 uv 和 Python 3.12](../resources/setup-guide.md#install-python)，再[啟用專案的虛擬環境](../resources/setup-guide.md#stage-3)。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

**時間**：練習 1–3 約 2 小時。選做的練習挑有興趣的就好，全做約再 4–6 小時。

**本機版**用 Ollama 和 `qwen2.5:3b`，下載約 1.9 GB。**API 費用是 `$0`**，只會用到你的電腦和電力。

**雲端版**用 Anthropic，選做。費用這樣算。

```text
費用 = 輸入 tokens ÷ 1,000,000 × input price
     + 輸出 tokens ÷ 1,000,000 × output price
```

出遊小助手用 Claude Haiku 5.5，每百萬 tokens 的輸入和輸出費用是 `$0.10 / $0.50`（提示不超過 100K tokens）。跑一次約問兩次模型，先預留 `$0.01` 就夠。

選做的舊練習用 Haiku 4.5，每百萬 tokens 是 `$1 / $5`，每題先預留 `$0.05` 到 `$0.25`，各題有寫。想換成新模型，先看[要改哪些地方](../examples/README.md#newer-model)。全章抓 `$1` 就好。

<small>[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)查核 · 2026-12-22 UTC</small>

</details>

<a id="-先認識八個核心詞"></a>
## 🧩 先認識六個核心詞

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什麼時候用</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" nowrap>查一次</th><td nowrap><a id="tool-use工具使用"></a><a id="function-calling函式呼叫"></a><strong>Tool Use（工具使用）</strong></td><td>模型自己不會查，請你的程式代勞。也叫 <strong>Function Calling（函式呼叫）</strong>。</td><td>週六會不會下雨，由你的程式去查。</td></tr>
<tr><td nowrap><a id="tool-schema工具綱要"></a><strong>Tool Schema（工具說明）</strong></td><td>一張空白表單，寫著工具叫什麼、能做什麼、要填什麼。</td><td><code>get_weather</code> 能查天氣，要填 <code>day</code>。</td></tr>
<tr><td nowrap><a id="tool-call工具請求"></a><strong>Tool Call（工具請求）</strong></td><td>模型填好的那張表單。這時候還沒有人去查。</td><td>這次填的是 <code>{"day": "週六"}</code>。</td></tr>
<tr><td nowrap><a id="tool-result工具結果"></a><strong>Tool Result（工具結果）</strong></td><td>程式查完，交回給模型看的資料。</td><td>這次是 26 度，降雨機率 80%。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>一直做到好</th><td nowrap><a id="agent-loopagent-執行迴圈"></a><strong>Agent Loop（助手的迴圈）</strong></td><td>問模型、用工具、交回結果，再問一次，直到它回答。</td><td>最多問五次，避免停不下來。</td></tr>
<tr><td nowrap><a id="reactreasoning--acting"></a><strong>ReAct（Reasoning + Acting）</strong></td><td>看到結果，再想下一步。</td><td>看到週六會下雨，才建議週日。</td></tr>
</tbody>
</table>
</div>

一次來回是這樣：模型填單，你的程式去查，再把結果交回模型。

![查一次天氣的六步。模型發現缺資料，填好請求。你的程式檢查請求、查天氣，把結果送回去。模型再寫成回答。](../resources/diagrams/tool-use-loop.png)

上排的模型只負責填單子，下排的程式才真的去查。模型填錯時，程式會先擋下來，再把原因送回去。

<a id="先選對方法"></a>
<a id="-先選對方法"></a>
<a id="-要答案固定格式還是用工具"></a>
**每件事都需要工具嗎？** 改寫一封信、解釋一個詞，直接問就好。要查會變的資料，或要動手做事，才需要工具。

## 📚 必修閱讀

建議依序讀，讀完再動手會順很多。

1. [Ollama Tool Calling](https://docs.ollama.com/capabilities/tool-calling) ⭐⭐⭐⭐⭐ — 先看「用一次工具」，再看「一直用到好」的範例。
2. [Anthropic — How Tool Use Works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works) ⭐⭐⭐⭐⭐ — 找出模型在哪一步停下來等你，你的程式在哪一步接手。
3. [Hello-Agents 第一章](https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter1/%E7%AC%AC%E4%B8%80%E7%AB%A0%20%E5%88%9D%E8%AF%86%E6%99%BA%E8%83%BD%E4%BD%93.md) ⭐⭐⭐⭐⭐ — 簡中教材。看 1.3 節，它也做了一個查天氣的旅行助手，可以比比看哪裡不一樣。

## 🛠 動手練習

<a id="trip-run"></a>
練習檔都放在 `examples/trip/C1`。打開[已啟用 `.venv`](../resources/setup-guide.md#stage-3) 的終端機，在看得到 `examples` 的那一層執行這兩行。

```powershell
cd examples/trip/C1
python -m pip install -r requirements.txt
```

<a id="練習-1function-calling一個工具一次呼叫"></a><a id="練習-1讓模型用工具查天氣"></a>
### 練習 1：先跑一次，它問了模型幾次？

**① 先不用模型。** 這次的回覆是事先寫好的，檢查和查天氣是真的在跑。

```powershell
python demo.py
```

**② 換成真的模型。** 打開 Ollama（還沒裝就先到[官網](https://ollama.com/download)下載），再執行這兩行。第一次要等模型下載。

```powershell
ollama pull qwen2.5:3b
python starter.py
```

看到它建議**週日**就對了，句子不用一模一樣。

**③ 對照畫面，找出誰做了什麼。**

<table align="center">
<thead><tr><th scope="col">畫面上</th><th scope="col">誰做的</th><th scope="col">叫什麼</th></tr></thead>
<tbody>
<tr><th scope="row">請求</th><td>模型填的</td><td>Tool Call</td></tr>
<tr><th scope="row">結果</th><td>你的程式查的</td><td>Tool Result</td></tr>
<tr><th scope="row">第 1 輪、第 2 輪</th><td>你的程式問模型</td><td>Agent Loop</td></tr>
</tbody>
</table>

它問了模型 **2 次**。第一次，模型說想查哪兩天。第二次，模型看完結果才回答。

**它只查了一天，或把兩天說反了呢？** 小模型有時會這樣。所以先看它查了什麼，再看它說了什麼。對不起來，就信查到的。

<a id="trip-build"></a>
<a id="練習-3從零實作-react不用-framework"></a><a id="練習-3自己寫迴圈查完再算react"></a>
### 練習 2：從空白檔案開始，自己寫一個

在同一個資料夾新增 `my_agent.py`。每做完一步，就跑一次 `python my_agent.py`，看看多了什麼。

**① 先寫一個普通的函式。** 這一步還沒有 AI。

```python
import json

WEATHER = {
    "週六": {"氣溫": 26, "降雨機率": 80},
    "週日": {"氣溫": 29, "降雨機率": 10},
}


def get_weather(day):
    return {"日子": day, **WEATHER[day]}


print(get_weather("週六"))
```

會印出週六的天氣。看到了，就把最後的 `print` 刪掉。

**② 寫一份工具說明。** 模型看不到你的程式，只看得到這份說明。接在檔案最後面，這一步還不會印出東西。

```python
TOOLS = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "查台北某一天的氣溫和降雨機率，一次查一天",
        "parameters": {
            "type": "object",
            "properties": {
                "day": {"type": "string", "description": "想查星期幾，例如 週六"},
            },
            "required": ["day"],
        },
    },
}]
```

JSON（JavaScript Object Notation）是用欄位和值整理資料的格式。拿它來說明每一格要填什麼，就叫 **JSON Schema**。

**③ 問一次模型，看它回什麼。** 一樣接在最後面。

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
messages = [
    {"role": "system", "content": "你是出遊小助手。只根據查到的天氣，用繁體中文簡短回答。"},
    {"role": "user", "content": "週六和週日，哪天比較適合出門走走？"},
]


def ask_model():
    reply = client.chat.completions.create(model="qwen2.5:3b", messages=messages, tools=TOOLS, temperature=0)
    return reply.choices[0].message


reply = ask_model()
print("回答：", reply.content)
for call in reply.tool_calls or []:
    print("請求：", call.function.name, call.function.arguments)
```

```text
回答：
請求： get_weather {"day":"週六"}
請求： get_weather {"day":"週日"}
```

**回答是空的。** 它沒有去查，只交給你兩張填好的單子。接下來要換你的程式動手。

**④ 加上迴圈。** 刪掉 ③ 最後四行，從 `reply = ask_model()` 開始，換成這一段。

```python
for step in range(5):
    reply = ask_model()
    if not reply.tool_calls:
        print("回答：", reply.content)
        break
    messages.append(reply.model_dump(exclude_none=True))
    for call in reply.tool_calls:
        day = json.loads(call.function.arguments)["day"]
        result = get_weather(day)
        print("查到：", result)
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": json.dumps(result, ensure_ascii=False),
        })
else:
    print("問了 5 次還沒有答案，先停。")
```

再跑一次，它會查兩天，然後回答。畫面比練習 1 簡單，只有「查到」和「回答」。看過結果再想下一步，就是 ReAct。**這就是你的第一個 Agent。**

多出來的幾行在做這些事。

- **`messages.append(...)`**　模型不會記得上一輪。把它填的單子和查到的結果都接在後面，下次一起送回去。
- **`tool_call_id`**　單子的編號，模型才知道哪個結果對到哪張單子。
- **`range(5)`**　最多問 5 次。
- **最後的 `else`**　它跟 `for` 對齊，不是打錯。5 次都沒有回答，才會跑到這裡。
- **`temperature=0`**　上一步就寫好了。讓回答比較固定，不會每次差很多。

<details markdown="1">
<summary>看不懂某一行？</summary>

- **`**WEATHER[day]`**　把那一天的氣溫和降雨機率，放進同一個字典。
- **`json.loads(...)`**　模型填的單子是一串文字，先轉成字典，才拿得到 `day`。
- **`json.dumps(...)`**　反過來，把字典轉成文字，才能交回給模型。
- **`reply.model_dump(exclude_none=True)`**　把模型的回覆轉成字典，沒填的欄位就不留。

</details>

<a id="trip-guard"></a>
### 練習 3：問它週五，會怎樣？

**① 換個問題試試。** 把 `messages` 裡的問題換成「週五適合出門嗎？」，再跑一次。最後一行會是這樣。

```text
KeyError: '週五'
```

程式直接當掉了。你的資料裡沒有週五，模型卻照樣填了。

**② 動手前先檢查。** 把這個函式貼在 `for step in range(5):` 的上面。

```python
def use_tool(name, args):
    if not isinstance(args, dict):
        return "格式不對"
    if name != "get_weather":
        return f"沒有 {name} 這個工具"
    if args.get("day") not in list(WEATHER):
        return "沒有這天的天氣，只有週六和週日"
    return get_weather(args["day"])
```

再把迴圈裡 `day = …` 和 `result = …` 這兩行，換成下面兩行。

```python
        args = json.loads(call.function.arguments)
        result = use_tool(call.function.name, args)
```

**③ 再問一次週五。** 這次會印出「沒有這天的天氣，只有週六和週日」，模型多半會老實說沒有週五的資料。擋下來時，把原因寫清楚還給它，它才知道怎麼接。

試完後，把問題改回「週六和週日，哪天比較適合出門走走？」。

只讓模型用你列出來的工具，這份名單叫**允許清單（allowlist）**。例如它自己填了 `send_email`，名單上沒有，程式就不會執行。

**④ 看看停不下來的樣子。** 這次的模型一直要查週六，從來不回答。

```powershell
python demo.py 3
```

問到第 5 次，程式就停了。真的用雲端模型時，每多問一次都要付錢，所以一定要有上限。

> **答案看起來很順，就是對的嗎？** 如果在 `day` 的說明裡加上 `"enum": ["週六", "週日"]`，它就只能選這兩天。這時再問週五，`qwen2.5:3b` 試了 4 次都改查週六，也沒說自己換了日子。所以先看它查了哪一天，再看答案。

寫好的版本在 `by_hand.py`，卡住時可以對照。你的 `my_agent.py` 先留著，C2 會接著用。

<details markdown="1">
<summary>想用雲端模型跑跑看？（Anthropic，先預留 <code>$0.01</code>）</summary>

照[金鑰設定範例](../examples/README.md#cloud-key)設好 `ANTHROPIC_API_KEY`，再執行這一行。金鑰只在終端機輸入，別寫進程式。

```powershell
python starter_anthropic.py
```

工具和檢查完全沒改，只換了問模型的方式。打開檔案，可以找到三個不同的地方。

- 工具說明的欄位叫 `input_schema`。
- 模型要用工具時，`stop_reason` 會是 `tool_use`。
- 擋下來的結果要加上 `"is_error": True`。

這裡用的是 Haiku 5.5。它會先思考再回答，所以要把整份回覆原樣放回對話，別只挑文字。

想先確認程式沒寫壞，執行 `python test.py` 和 `python test_anthropic.py`，不用模型也不用金鑰。看到 `all pass` 就好。這只檢查程式，不代表模型每次都答對。

</details>

<a id="-推薦小專案安全的天氣小幫手"></a>
## 🎒 推薦小專案：換成你自己的工具

平常有什麼事，每次都要自己翻、自己找？複製一份 `my_agent.py`，把天氣換成自己的資料。

<table align="center">
<thead><tr><th scope="col">想問什麼</th><th scope="col">工具做什麼</th><th scope="col">要填什麼</th></tr></thead>
<tbody>
<tr><th scope="row">冰箱還有蛋嗎？</th><td>查你列的食材</td><td>食材名稱</td></tr>
<tr><th scope="row">這班公車幾點來？</th><td>查你抄的時刻表</td><td>站名</td></tr>
<tr><th scope="row">上次在哪裡剪頭髮？</th><td>查你的筆記</td><td>關鍵字</td></tr>
</tbody>
</table>

資料、函式、工具說明、檢查，四個地方一起改。改好後問它三題：查得到的、查不到的，還有跟工具無關的。

用雲端版時，這些資料會送到模型公司，不想讓人看到的先別放。

<a id="-寫第一個-agent-前的五條底線"></a>
**換上自己的工具前，建議先看這五件事。** 後面每一站都會用到。

1. 只執行允許清單上的工具，別用 `eval()` 執行模型給的文字。
2. 先檢查模型填的內容，再動手。
3. 只需要讀，就只給讀的權限。
4. 要刪除、付款或寄信，先停下來問人。C3 會教怎麼做。
5. 設好最多問幾次、等多久、花多少錢。

工具帶回來的文字只能當資料，不能當成新指令。

## 🔎 想多練一點？挑一題就好

這些都是選做，也都有本機版和雲端版。不做也能直接去 C2。

<a id="練習-2多工具選擇"></a><a id="練習-2三個工具選對一個"></a>
<a id="練習-4多步驟推理任務"></a><a id="練習-4再多幾步把倍數換成百分比"></a>
<a id="練習-5錯誤處理"></a><a id="練習-5工具逾時了怎麼辦"></a>
<a id="練習-6function-schema-設計壞-schema-修到好"></a><a id="練習-6工具說明寫清楚差多少"></a>
<table align="center">
<thead><tr><th scope="col">你可能會想問</th><th scope="col">練習</th></tr></thead>
<tbody>
<tr><th scope="row">只要一個工具，最短怎麼寫？</th><td><a href="../examples/stage-3/01-function-calling/README.md">查一次台北氣溫</a></td></tr>
<tr><th scope="row">有三個工具，它會選對嗎？</th><td><a href="../examples/stage-3/02-multi-tool-selection/README.md">三個工具，選對一個</a></td></tr>
<tr><th scope="row">查完還要算，怎麼接？</th><td><a href="../examples/stage-3/03-react-from-scratch/README.md">查人口，再算倍數</a><br><a href="../examples/stage-3/04-multi-step-reasoning/README.md">再把倍數換成百分比</a></td></tr>
<tr><th scope="row">工具一直沒回應，怎麼辦？</th><td><a href="../examples/stage-3/05-error-handling/README.md">逾時了，要不要重試？</a></td></tr>
<tr><th scope="row">說明寫清楚，差很多嗎？</th><td><a href="../examples/stage-3/06-schema-design/README.md">同一個工具，兩種說明</a><br><a href="../resources/schema-design-cheatsheet.md">工具說明速查表</a></td></tr>
</tbody>
</table>

<a id="weather-mcp"></a><a id="練習-7把天氣工具接成-mcp"></a>
### 選做：把天氣工具接成 MCP

你的工具現在只有自己的程式能用。照 **MCP**（Model Context Protocol，接工具的共同規格）改寫後，Claude Code、Codex 這些現成的助手也能接上來用。這題不呼叫模型，也不收費。

<details markdown="1">
<summary>展開兩個檔案和執行步驟</summary>

**① 安裝套件。** 在已啟用 `.venv` 的終端機執行。

```powershell
python -m pip install "mcp>=2.4,<3"
```

**② 把工具寫成伺服器。** 另開一個空資料夾，在終端機用 `cd` 進去，存成 `weather_server.py`。

```python
from mcp.server import MCPServer

WEATHER = {"週六": "26 度，降雨機率 80%", "週日": "29 度，降雨機率 10%"}
server = MCPServer("weather")


@server.tool()
def get_weather(day: str) -> str:
    """查台北某一天的氣溫和降雨機率，例如 週六。"""
    return WEATHER.get(day, "沒有這天的天氣，只有週六和週日")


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
        for day in ("週六", "週五"):
            result = await client.call_tool(
                "get_weather", {"day": day})
            print(result.content[0].text)


asyncio.run(main())
```

```text
工具： get_weather
26 度，降雨機率 80%
沒有這天的天氣，只有週六和週日
```

看第三行。**沒有週五的資料，工具自己會說，不靠模型記得。**

**④ 接到現成的助手。** 助手會從別的資料夾啟動它，所以要給完整路徑。在同一個終端機執行，會印出兩行：Python 在哪裡、伺服器在哪裡。

```powershell
python -c "import os, sys; print(sys.executable); print(os.path.abspath('weather_server.py'))"
```

把兩行分別填進去。以 Claude Code 為例：

```bash
claude mcp add weather -- "第一行的路徑" "第二行的路徑"
```

用別家助手，照 [B3 的設定表](05-claude-code-ecosystem.md#connect-recipes)換掉前半段，名稱改成 `weather`。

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

<a id="structured-output結構化輸出"></a>
<a id="結構化輸出structured-outputs--json-mode-function-calling-的孿生兄弟"></a>
<a id="結構化輸出把答案填進固定欄位"></a>
### 選讀：只想要固定格式，也要用工具嗎？

想從一封信抽出姓名和日期，不用查任何東西，用 **Structured Output（結構化輸出）** 就好。它規定的是回答要有哪些欄位。格式對，內容仍可能錯。

<details markdown="1">
<summary>各家怎麼設定？有什麼要注意？</summary>

- **JSON mode**　只保證格式是 JSON，不保證有你要的欄位。
- **Structured Output**　會照你定的欄位回答。各家支援的寫法不一樣，模型也可能拒答，或寫到一半就斷了，所以程式還是要檢查。
- **OpenAI 的 strict mode**　每個物件都要寫 `additionalProperties: false`，欄位也要全部列進 `required`。用 Chat Completions 時，要自己打開。
- **Anthropic 的 strict tool use**　一樣寫 `strict: true`，欄位說明放在 `input_schema`。
- **Ollama 和其他相容的服務**　支援多少，要看模型和版本。用同一組題目多試幾次才知道。

想用 Python 的類別定欄位，可以看 [instructor](https://github.com/567-labs/instructor)。想在自己電腦上限制輸出格式，可以看 [outlines](https://github.com/dottxt-ai/outlines)。

</details>

<details markdown="1">
<summary>搜尋工具一定要自己寫嗎？以 DeepSeek 為例</summary>

不一定。有些模型服務已經附了搜尋工具，由對方去查。DeepSeek 的 `deepseek-flash` 有兩種用法。

- **讓模型決定什麼時候查**　用它的網頁工具。不另外收呼叫費，只算 tokens。
- **由你的程式決定**　用獨立的搜尋與讀取 API，每 1,000 次成功請求 US$0.75。

[發布公告](https://api-docs.deepseek.com/updates/?release=releasing-the-full-suite-of-application-apis) · [網頁工具](https://api-docs.deepseek.com/guides/web_tools/) · [搜尋與讀取](https://api-docs.deepseek.com/guides/search/) · [計費](https://api-docs.deepseek.com/quick_start/pricing/)

<small>DeepSeek 官方文件查核 · 2026-12-01 UTC，未實測。</small>

</details>

## 📖 想多懂一點？

<a id="agent-的經典範式thinking-patterns"></a>
<a id="-反思reflexion--self-refine-概念--路由"></a><a id="-反思reflexion--self-refine-看結果再改一次"></a>
手寫 Agent 有三種經典做法。這一站用的是第一種，另外兩種等你遇到那個麻煩再學。

<table align="center">
<thead><tr><th scope="col">做法</th><th scope="col">什麼時候需要</th><th scope="col">在哪裡學</th></tr></thead>
<tbody>
<tr><th scope="row">ReAct<br>邊看邊想</th><td>不知道要查幾次</td><td>這一站<br><a href="https://arxiv.org/abs/2210.03629">論文</a>，看摘要就好</td></tr>
<tr><th scope="row">Plan-and-Solve<br>先列計畫</th><td>步驟一多，會漏掉</td><td><a href="04-agent-frameworks.md">C3 排流程</a></td></tr>
<tr><th scope="row">Reflection<br>做完再檢查</th><td>第一次常常寫不好</td><td><a href="harness-and-loop.md">B、C 共用</a></td></tr>
</tbody>
</table>

[Hello-Agents 第四章](https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter4/%E7%AC%AC%E5%9B%9B%E7%AB%A0%20%E6%99%BA%E8%83%BD%E4%BD%93%E7%BB%8F%E5%85%B8%E8%8C%83%E5%BC%8F%E6%9E%84%E5%BB%BA.md)把三種都手寫了一次，想看完整程式可以讀它。

## 🎯 精選 Projects

> 星等是這一章的閱讀建議，和 GitHub 的星數無關。先看五顆星的就好。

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
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle" nowrap>官方文件</th><td><a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works">Anthropic — How Tool Use Works</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看模型在哪裡停下來，等你的程式接手。</td><td>官方文件</td></tr>
    <tr><td><a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls">Anthropic — Handle Tool Calls</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>工具失敗時，看結果怎麼還給模型。</td><td>官方文件</td></tr>
    <tr><td><a href="https://docs.ollama.com/capabilities/tool-calling">Ollama — Tool Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>照著範例跑一次，再跟你寫的比一比。</td><td>官方文件</td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/guides/function-calling">OpenAI — Function Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想換 OpenAI 的模型時看。</td><td>官方文件</td></tr>
    <tr><td><a href="https://ai.google.dev/gemini-api/docs/function-calling">Google Gemini — Function Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想換 Gemini 時看。</td><td>官方文件</td></tr>
    <tr><td><a href="https://arxiv.org/abs/2210.03629">ReAct paper</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看摘要和第一張圖就好。</td><td>原始論文；arXiv</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" nowrap>官方課程<br>與範例</th><td><a href="https://github.com/anthropics/claude-cookbooks/tree/main/tool_use">Anthropic Tool Use Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>從一個工具，練到一次用好幾個。</td><td>維護中；MIT</td></tr>
    <tr><td><a href="https://github.com/anthropics/claude-quickstarts">Anthropic Quickstarts</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想看完整的應用怎麼接工具時看。</td><td>維護中；MIT</td></tr>
    <tr><td><a href="https://github.com/microsoft/ai-agents-for-beginners">Microsoft AI Agents for Beginners</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想換一套課程學時，挑一章讀。</td><td>維護中；MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>自己動手寫</th><td><a href="https://github.com/pguso/ai-agents-from-scratch">ai-agents-from-scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>用 TypeScript 和本機模型從零寫起，也有 Python 版。對照你在練習 2 寫的迴圈。</td><td>維護中；MIT</td></tr>
    <tr><td><a href="https://huggingface.co/learn/agents-course/en/unit1/tools">Hugging Face · Tools</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>查天氣需要提供什麼資料？</td><td>免費教材，示範工具怎麼運作。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>跟框架比一比</th><td><a href="https://github.com/huggingface/smolagents">Hugging Face Smolagents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>這裡的助手用寫程式來呼叫工具，可以比比看。</td><td>維護中；Apache-2.0</td></tr>
    <tr><td><a href="https://github.com/google/adk-python">ADK Python</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>對照查時間的範例，看工具怎麼交給助手。</td><td>Apache-2.0。先看範例，再看原始碼。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>一章一章讀</th><td><a href="https://github.com/datawhalechina/hello-agents">hello-agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想一章一章完整讀時看這套。先看第一章和第四章。</td><td>維護中；CC BY-NC-SA 4.0</td></tr>
    <tr><td><a href="https://github.com/datawhalechina/how-agentic">How-Agentic</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>同一位作者的新書。先看第一章，用一個旅行助手講迴圈。</td><td>維護中；CC BY-NC-SA 4.0，有英文版</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>固定格式</th><td><a href="https://github.com/567-labs/instructor">instructor</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想讓答案一定有固定欄位時看。</td><td>原 <code>jxnl/instructor</code> 已轉址；MIT</td></tr>
    <tr><td><a href="https://github.com/dottxt-ai/outlines">outlines</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想在自己電腦上限制輸出格式時看。</td><td>維護中；Apache-2.0</td></tr>
  </tbody>
</table>
</div>

<small>資源查核：2026-12-16 UTC · How-Agentic 2026-12-30 UTC</small>

<a id="-進-stage-4-前的自我檢查"></a>
## ✅ 進 C2 前的自我檢查

- [ ] 我能指著畫面說出哪一行是模型填的，哪一行是程式查的。
- [ ] 我的 `my_agent.py` 會查兩天，再建議週日。
- [ ] 問週五時，它會說沒有資料，不會當掉。
- [ ] 我知道問到第幾次會停，也知道為什麼要停。
- [ ] 我會先看它查了什麼，再相信答案。

天氣會查了，那星光館週日幾點開門？答案寫在一長串公告裡，不是填一個日子就查得到。到 [C2](06-memory-rag.md) 教它翻公告。
