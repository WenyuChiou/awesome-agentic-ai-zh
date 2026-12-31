# C3 — 去看星星，週六還是週日好？教助手先列步驟

> **繁體中文** | [简体中文](./04-agent-frameworks.zh-Hans.md) | [English](./04-agent-frameworks.en.md)

<a id="stage-4--workflow-graph-與-agent-框架"></a>
<a id="c3--排流程workflow-graph-與-agent-框架"></a>

> [← C2 查資料、記偏好](06-memory-rag.md) · **路線 C · 自己做 Agent** · [下一站：B、C 共用](harness-and-loop.md)

<!-- freshness: canonical=stages/04-agent-frameworks.md; verified_on=2026-12-16; scope=frameworks,releases,maintenance,licenses,security; max_age_days=90 -->

C2 最後那一題，助手翻了公告，卻忘了查天氣。要做的事一多，它邊想邊做，就容易漏掉。

這一站請它**先把步驟列出來，程式再一步一步照著做**。最後寫好約朋友的訊息，停下來問你要不要送出。

```text
你問：想去星光館看星星，週六還是週日好？
計畫 1　翻公告：星光館看星星
計畫 2　查天氣：週六
計畫 3　查天氣：週日
做完 1　星光館參觀公告｜屋頂星空台
做完 2　週六：很可能下雨，降雨機率 80%
做完 3　週日：不太會下雨，降雨機率 10%
草稿：我想週日去星光館看星星，因為週日的降雨機率只有10%……
停在這裡等你
同意就執行 python starter.py y，不要就換成 n
```

先自己手寫，再換成現成的框架，看看它幫你省下什麼。[直接開始做](#stage4-practice)也可以。

<a id="-先看一張選擇地圖"></a>

## 📌 學習目標

- 請模型先列步驟，再由程式一步一步照著做。
- 看計畫就知道漏了或多了哪一步。
- 用 LangGraph 排順序、存進度，關掉視窗也能接著做。
- 送出訊息這種收不回來的事，先停下來等你同意。

## 🚪 進入條件

做完 [C2](06-memory-rag.md) 的練習 1 和 2，留著你寫的 `my_search.py`，練習 2 會接著用。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

**時間**：練習 1–3 約 2 到 3 小時。選做的練習挑有興趣的就好。

**本機版**用 Ollama，**API 費用是 `$0`**。模型跟 C2 一樣，不用再下載。

**雲端版**用 Claude Haiku 5.5，選做。每百萬 tokens 的輸入和輸出費用是 `$0.10 / $0.50`，跑一次先預留 `$0.01`。翻公告還是用你電腦上的 Ollama。

後面「想多練一點」的雲端版用 Haiku 4.5，每百萬 tokens 是 `$1 / $5`。每題的預算上限寫在各自的說明裡。

<small>[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)查核 · 2026-12-22 UTC</small>

</details>

<a id="-先認識八個核心詞"></a>
## 🧩 先認識七個核心詞

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什麼時候用</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>先排好順序</th><td nowrap><strong>Plan-and-Solve（先計畫再動手）</strong></td><td>先列出步驟，再照著做。</td><td>三步：翻公告、查週六、查週日。</td></tr>
<tr><td nowrap><strong>Workflow（工作流程）</strong></td><td>由程式決定先後的一串步驟。</td><td>列步驟、去查、寫草稿、等你回答。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" nowrap>交給框架</th><td nowrap><strong>Framework（框架）</strong></td><td>別人寫好、可以直接套用的一套程式。</td><td>用 LangGraph 排順序、存進度。</td></tr>
<tr><td nowrap><strong>Graph（流程圖）</strong></td><td>一格做一件事，叫<strong>節點（Node）</strong>；箭頭叫<strong>連線（Edge）</strong>。</td><td>四個節點，查資料那格會重複做。</td></tr>
<tr><td nowrap><strong>State（狀態）</strong></td><td>做到哪裡、手上有什麼，都記在這裡。</td><td>計畫、查到的資料、草稿。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>停下來等你</th><td nowrap><strong>Checkpoint（檢查點）</strong></td><td>把目前的狀態存成檔案。</td><td>關掉視窗，明天再回答也行。</td></tr>
<tr><td nowrap><strong>Human-in-the-loop（HITL，人工核准）</strong></td><td>重要的一步，先等人點頭。</td><td>你回答 <code>y</code> 才送出。</td></tr>
</tbody>
</table>
</div>

![由左到右：模型列步驟、程式做一步、模型寫草稿，再停下來等你。還有步驟就重複做。你說 y 才送出，說 n 就不送。](../resources/diagrams/trip-plan-flow.png)

<a id="-先分清loopframework-與-graph"></a>
<details markdown="1">
<summary>C1 也會自己決定下一步，差在哪裡？</summary>

<table align="center">
<thead><tr><th scope="col">寫法</th><th scope="col">誰決定下一步</th><th scope="col">適合什麼</th></tr></thead>
<tbody>
<tr><th scope="row">C1 的 ReAct</th><td>模型。看完結果，再想下一步</td><td>事先不知道要查幾次</td></tr>
<tr><th scope="row">C3 的 Plan-and-Solve</th><td>模型先列好，程式照著做</td><td>步驟多，怕漏掉</td></tr>
<tr><th scope="row">固定的流程</th><td>全部由程式寫好</td><td>每次步驟都一樣</td></tr>
</tbody>
</table>

三種可以混著用。能固定的就固定，比較好檢查，也比較省。

</details>

## 📚 必修閱讀

建議先讀第 1 篇，後面兩篇邊做邊看。英文看不懂可以先跳過，不影響練習。

1. <a href="https://www.anthropic.com/engineering/building-effective-agents">Building Effective Agents</a> ⭐⭐⭐⭐⭐ — 英文。看什麼時候用固定流程，什麼時候才交給 Agent 決定。
2. <a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter4/%E7%AC%AC%E5%9B%9B%E7%AB%A0%20%E6%99%BA%E8%83%BD%E4%BD%93%E7%BB%8F%E5%85%B8%E8%8C%83%E5%BC%8F%E6%9E%84%E5%BB%BA.md">Hello-Agents 第四章</a> ⭐⭐⭐⭐⭐ — 簡中。先看 4.3 節，練習 2 做的就是這個。
3. <a href="https://docs.langchain.com/oss/python/langgraph/workflows-agents">LangGraph Workflows and Agents</a> ⭐⭐⭐⭐⭐ — 英文，練習 3 會用到。看流程怎麼畫成圖。

## 🛠 動手練習

<a id="stage4-practice"></a>
練習檔都放在 `examples/trip/C3`。打開[已啟用 `.venv`](../resources/setup-guide.md#stage-3) 的終端機，在看得到 `examples` 的那一層執行這兩行。

```powershell
cd examples/trip/C3
python -m pip install -r requirements.txt
```

### 練習 1：先跑一次，看它怎麼照計畫做

**① 先不用模型。** 計畫和草稿都是事先寫好的。最後問你要不要送出，輸入 `y` 或 `n`。示範不會留下檔案。

```powershell
python demo.py
python demo.py 2
```

第二次，模型多列了一步「訂車票」。程式只認得「翻公告」和「查天氣」，所以做的還是那三步。

**② 換成真的模型。** 打開 Ollama，再執行這一行。

```powershell
python starter.py
```

它列出三步、一步一步做完、寫好草稿，然後**程式就結束了**。這時訊息還沒送出。

**③ 回答它。** 可以先關掉視窗，等一下再回來。

```powershell
python starter.py y
```

看到「送出了」，再打開 `outbox.txt` 找剛才那則訊息。練習時不會真的寄出。

再執行一次同樣的指令，它會說「沒有草稿在等你」，不會多送一則。

<a id="stage4-plan"></a>
### 練習 2：從空白檔案開始，自己寫一個

先把 C2 寫的翻公告程式和公告複製過來。

```powershell
cp ../C2/my_search.py .
cp -r ../C2/notices .
```

沒留著的話，第一行改用 `cp ../C2/search.py my_search.py`。

新增 `my_plan.py`。每做完一步，就跑一次 `python my_plan.py`。

這次用不到 `my_agent.py`，記偏好也先放著。步驟先列好了，就不用讓模型邊做邊挑工具。兩支程式都留著：想到什麼問什麼，用 `my_agent.py`；步驟固定、最後要送出東西，用這一支。

**① 只請模型列步驟。**

```python
from openai import OpenAI

QUESTION = "想去星光館看星星，週六還是週日好？"
PLANNER = """你負責列計畫，先不要回答。一行寫一步，只有這兩種步驟：
翻公告：哪一館的什麼事
查天氣：週六 或 週日

例如「週六還是週日去月河館拍照好？」的計畫是：
翻公告：月河館拍照
查天氣：週六
查天氣：週日"""

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


def ask(rules, text):
    reply = client.chat.completions.create(
        model="qwen2.5:3b",
        temperature=0,
        messages=[{"role": "system", "content": rules}, {"role": "user", "content": text}],
    )
    return reply.choices[0].message.content


def make_plan(question):
    lines = [line.strip() for line in ask(PLANNER, question).splitlines()]
    return [line for line in lines if line.startswith(("翻公告：", "查天氣："))][:5]


print(make_plan(QUESTION))
```

會印出三步：翻公告、查週六、查週日。

- **`PLANNER`**　說好只有兩種步驟，再給一個例子。小模型沒看到例子，常常自己發明步驟。
- **`startswith`**　認不得的那一行就不要。模型列什麼，不代表程式就要做什麼。
- **`[:5]`**　最多留 5 步，免得沒完沒了。

**② 一步一步做。** 刪掉最後那行 `print`，換成這一段。

```python
from my_search import search

RAIN = {"週六": 80, "週日": 10}  # 練習用的降雨機率


def do(step):
    kind, what = step.split("：", 1)
    if kind == "翻公告":
        return search(what, top=1)[0]
    if what not in RAIN:
        return f"{what}：查不到這天的天氣"
    return f"{what}：{'很可能' if RAIN[what] >= 50 else '不太會'}下雨，降雨機率 {RAIN[what]}%"


if __name__ == "__main__":
    notes = []
    for step in make_plan(QUESTION):
        print("計畫：", step)
        notes.append(do(step))
        print("查到：", notes[-1])
```

三步都有做，一步也沒漏。**這裡不讓模型決定**，程式照著計畫去查就好。翻公告還是會用到 Ollama。

天氣為什麼要寫「很可能下雨」？實際試過，只寫「降雨機率 80%」，小模型反而挑了週六。查到的結果寫得白話一點，它比較不會看錯。

**③ 查齊了，再請模型寫草稿。** 把這一段貼在 `if __name__` 的上面。

```python
WRITER = "根據查到的資料，用繁體中文寫一則約朋友的訊息，最多三句。寫出星期幾、幾點、去哪裡、為什麼選這天。只寫資料裡有的事。"


def write(notes):
    return ask(WRITER, f"問題：{QUESTION}\n\n查到的資料：\n" + "\n".join(notes)).strip()


def send(draft):
    with open("outbox.txt", "a", encoding="utf-8") as file:
        file.write(draft + "\n---\n")
```

**④ 問你，才送出。** 在檔案最後面加上這幾行。前面的空格也要複製，`draft` 跟 `for` 對齊。

```python
    draft = write(notes)
    print("草稿：", draft)
    if input("要送出嗎？(y/n) ").strip().lower() == "y":
        send(draft)
        print("送出了，存在 outbox.txt")
    else:
        print("好，沒有送出")
```

先刪掉練習 1 留下的 `outbox.txt`。跑兩次，一次回答 `n`，一次回答 `y`，再打開它，只會有一則。

`send` 是程式在做，模型自己送不出去。**收不回來的事，交給程式擋比較保險**，只在規則裡拜託模型不太夠。

卡住時，可以對照 `plan.py`。它多了幾個參數，是為了測試時能換掉模型，做的事一樣。

<a id="stage4-graph"></a>
<a id="-什麼是-multi-agent-framework"></a>
<a id="-什麼是-agent-framework"></a>
### 練習 3：換成 LangGraph，明天再回答也行

練習 2 有個麻煩。它問「要送出嗎？」時，你把視窗關掉，剛才查的、寫的就全沒了。

自己存進度也行，只是換個流程就要重寫。**框架**把這些做好了。這裡用免費的 LangGraph。

新增 `my_graph.py`。

**① 先把步驟連起來。** 做事的程式都是練習 2 寫好的，直接拿來用。

```python
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from my_plan import QUESTION, do, make_plan, send, write


class State(TypedDict):
    plan: list
    notes: list
    draft: str


def plan_node(state):
    steps = make_plan(QUESTION)
    print("計畫：", steps)
    return {"plan": steps, "notes": []}


def work_node(state):
    step = state["plan"][len(state["notes"])]
    print("做這一步：", step)
    return {"notes": state["notes"] + [do(step)]}


def write_node(state):
    draft = write(state["notes"])
    print("草稿：", draft)
    return {"draft": draft}


def where_next(state):
    return "work" if len(state["notes"]) < len(state["plan"]) else "write"


graph = StateGraph(State)
graph.add_node("plan", plan_node)
graph.add_node("work", work_node)
graph.add_node("write", write_node)
graph.add_edge(START, "plan")
graph.add_conditional_edges("plan", where_next, ["work", "write"])
graph.add_conditional_edges("work", where_next, ["work", "write"])

graph.add_edge("write", END)
app = graph.compile()
app.invoke({"notes": []})
```

- **`State`**　寫好要記住哪三樣東西。
- **每個 `_node`**　讀現在的狀態，做一件事，再把改過的交回去。
- **`add_edge`**　做完這格，固定去下一格。
- **`add_conditional_edges`**　先問 `where_next`。還有步驟就再做一步，做完了才寫草稿。
- **`compile()` 和 `invoke(…)`**　把流程圖變成能跑的程式，再從頭跑一次。這時還沒查到東西，所以 `notes` 是空的。

跑 `python my_graph.py`。會看到計畫、每一步和草稿，還不會問你。

**② 加上存檔，也讓它停下來問你。** 刪掉最後三行，從 `graph.add_edge("write", END)` 開始，換成這一段。

```python
import sqlite3
import sys

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.types import Command, interrupt


def approve_node(state):
    if interrupt("要送出嗎？").lower() == "y":
        send(state["draft"])
        print("送出了，存在 outbox.txt")
    else:
        print("好，沒有送出")


graph.add_node("approve", approve_node)
graph.add_edge("write", "approve")
graph.add_edge("approve", END)

saver = SqliteSaver(sqlite3.connect("my_progress.db", check_same_thread=False))
app = graph.compile(checkpointer=saver)
trip = {"configurable": {"thread_id": "看星星"}}

if len(sys.argv) > 1:
    if app.get_state(trip).next == ("approve",):
        app.invoke(Command(resume=sys.argv[1]), trip)
    else:
        print("沒有草稿在等你。先執行 python my_graph.py")
else:
    app.invoke({"notes": []}, trip)
    print("停在這裡等你")
```

- **`interrupt`**　停在這裡等你，這就是 Human-in-the-loop。你之後回答的 `y` 或 `n`，就是它拿到的值。
- **`SqliteSaver`**　每做完一格，就把狀態存進 `my_progress.db`。存下來的每一份都是 Checkpoint。
- **`thread_id`**　替這趟出遊取個名字，下次才找得到同一份進度。
- **`sys.argv`**　指令後面多打的字。`python my_graph.py y` 的 `y` 就在這裡。
- **`Command(resume=…)`**　把你的回答，交給剛才停住的那一格。
- **`get_state(trip).next`**　看現在停在哪一格。真的停在 `approve`，才收你的回答。你沒看過的草稿，不會送出去。

**③ 停下來，關掉，再接著做。**

```powershell
python my_graph.py
```

看到草稿後，把終端機關掉。重新打開，[啟用 `.venv`](../resources/setup-guide.md#stage-3)，回到同一個資料夾，再回答它。

```powershell
python my_graph.py y
```

它沒有重新列計畫，也沒有重查，直接送出剛才那份草稿。再回答一次，它會說「沒有草稿在等你」。

**框架省下什麼？** 你寫的 `make_plan`、`do`、`write` 一行都沒改。它幫你管的是順序、進度和暫停。只有三步、當場就回答，練習 2 的寫法就很夠用。

寫好的版本在 `starter.py`。它多一道檢查：計畫是空的，就不寫草稿。

<details markdown="1">
<summary>跟寫的不一樣？先看這幾種</summary>

- **`No module named 'my_search'`**　終端機不在 `examples/trip/C3`，或還沒把檔案複製過來。
- **`No module named 'langgraph'`**　`.venv` 還沒啟用，或還沒裝套件。
- **cmd 說不認得 `cp`**　改用檔案總管複製。
- **計畫是空的 `[]`**　模型沒照格式寫。確認 `PLANNER` 裡用的是全形冒號「：」。
- **草稿寫的理由怪怪的**　小模型常這樣。先跑 `python my_plan.py`，看「查到」有沒有錯，再看草稿。
- **`Expected node …` 或 `KeyError: 'draft'`**　節點交回的名字，要跟 `State` 裡寫的一樣。
- **`IndentationError`**　練習 2 的 ④，前面的空格要一起複製。
- **想從頭來過**　直接刪掉 `my_progress.db` 和 `outbox.txt`。
- **`Connection error`**　Ollama 還沒打開。
- **還是不行**　看這個資料夾的 [README](../examples/trip/C3/README.md)。

</details>

<details markdown="1">
<summary>想用雲端模型跑跑看？（Anthropic，先預留 <code>$0.01</code>）</summary>

照[金鑰設定範例](../examples/README.md#cloud-key)設好 `ANTHROPIC_API_KEY`，再執行這兩行。翻公告還是用你電腦上的 Ollama，要先打開。

```powershell
python starter_anthropic.py
python starter_anthropic.py y
```

問題和找到的公告會送到 Anthropic，別放不能外流的資料。

想先確認程式沒寫壞，執行 `python test.py` 和 `python test_anthropic.py`，不用模型也不用金鑰。看到 `all pass` 就好。

</details>

<a id="stage4-debug"></a>
## 🩺 結果怪怪的，先看計畫

- **計畫少一步**　在 `PLANNER` 的例子裡，補上那種步驟。
- **計畫多一步，或寫錯館名**　模型有時會照抄例子裡的「拍照」。先印出計畫看一眼，再讓程式動手。
- **計畫對，查到的不對**　問題在 `do`，跟模型無關。
- **都查對了，草稿卻漏掉時間**　模型常這樣。下一站教它寫完先檢查，沒寫到就重寫。

<a id="-推薦小專案有人先檢查的研究摘要流程"></a>
<a id="-推薦小專案寫一篇台北旅遊簡介確認後再發布"></a>
## 🎒 推薦小專案：換成你自己的三步

挑一件你常做、步驟差不多的事，例如「看冰箱剩什麼 → 查食譜 → 寫購物清單」。

1. 改掉 `PLANNER` 裡的兩種步驟和例子。
2. 在 `do` 裡，替每種步驟寫好要做的事。先用假資料就好。
3. 最後一步停下來問你，再把結果存成檔案。

**換上自己的三步前，先分清楚哪些收不回來。** 寄信、付款、刪檔案，都放在你同意之後。查資料那幾步，只讓它讀，不讓它改。

<a id="練習-1同一段簡介用兩個框架各做一次"></a>
<a id="練習-2一個查一個寫一個審稿"></a>
<a id="練習-3寫好先暫停你同意才發布"></a>
<a id="練習-4讓它寫程式還是只准用工具"></a>
<a id="練習-5答案格式不對就擋下來"></a>
## 🔎 想多練一點？挑一題就好

都是選做，不做也能直接往下走。

<a id="練習-1同一個-agent兩個-framework"></a>
<a id="練習-2多-agent-角色分配"></a>
<a id="練習-3圖式-workflow"></a>
<a id="練習-4codeact-vs-json-tool"></a>
<a id="練習-5型別安全-agent"></a>
<table align="center">
<thead><tr><th scope="col">你可能會想問</th><th scope="col">練習</th></tr></thead>
<tbody>
<tr><th scope="row">換一個框架，寫起來差多少？</th><td><a href="../examples/stage-4/01-same-agent-two-frameworks/README.md">同一段簡介，用 LangGraph 和 CrewAI 各做一次</a></td></tr>
<tr><th scope="row">分給三個助手，會比較好嗎？</th><td><a href="../examples/stage-4/02-multi-agent-roles/README.md">一個查、一個寫、一個審稿</a></td></tr>
<tr><th scope="row">流程有岔路，怎麼畫？</th><td><a href="../examples/stage-4/03-graph-workflow/README.md">先判斷要不要查，寫好再等你同意</a></td></tr>
<tr><th scope="row">讓它直接寫程式，會怎樣？</th><td><a href="../examples/stage-4/04-codeact-vs-json-tool/README.md">寫程式（CodeAct）和用工具，比比看</a>。本機版要裝 Docker，在隔離的環境裡跑</td></tr>
<tr><th scope="row">怎麼擋下格式不對的答案？</th><td><a href="../examples/stage-4/05-typed-agent/README.md">用 Pydantic 檢查每一格</a></td></tr>
</tbody>
</table>

<a id="-一個做還是分工做先看選擇地圖"></a>
<a id="-先分清loopgraph-與-framework"></a>
<a id="五種協作-pattern"></a>
<a id="什麼是-agent-framework"></a>
<a id="依需求選工具"></a>
## 📖 想多懂一點？

<a id="兩個維度先分清楚workflow-vs-agent--single-vs-multi"></a>
<a id="什麼時候真的需要-multi-agent不要硬上"></a>
<table align="center">
<thead><tr><th scope="col">你遇到什麼</th><th scope="col">接著看</th></tr></thead>
<tbody>
<tr><th scope="row">想分給好幾個助手做<br>（Multi-Agent）</th><td>先讓一個做完。真的做不好，再看<a href="../resources/agent-build-reference.md#agent-patterns">查閱頁：一個做，還是分工做？</a></td></tr>
<tr><th scope="row">不知道選哪個框架</th><td><a href="../resources/agent-build-reference.md#agent-frameworks">查閱頁：21 個專案比一比</a></td></tr>
<tr><th scope="row">想看 LangGraph 的另一個例子</th><td><a href="https://huggingface.co/learn/agents-course/en/unit2/langgraph/first_graph">Hugging Face：把信件分類</a>，英文</td></tr>
<tr><th scope="row">想比較四種框架的寫法</th><td><a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter6/%E7%AC%AC%E5%85%AD%E7%AB%A0%20%E6%A1%86%E6%9E%B6%E5%BC%80%E5%8F%91%E5%AE%9E%E8%B7%B5.md">Hello-Agents 第六章</a>，簡中，LangGraph 在 6.5 節</td></tr>
<tr><th scope="row">想用現成的助手分工</th><td><a href="../resources/coding-agent-reference.md#track-b-start">怎麼把工作交給子助手（B3 查閱頁）</a></td></tr>
</tbody>
</table>

## 🎯 精選 Projects

> 星等是這一章的閱讀建議，和 GitHub 的星數無關。先看五顆星的就好。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精選專案與學習資源" data-stage-projects="true">
<table align="center">
  <thead><tr><th scope="col">分類</th><th scope="col">Project</th><th scope="col">推薦度</th><th scope="col">先做什麼</th><th scope="col">狀態／授權</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>排流程</th><td><a href="https://github.com/langchain-ai/langgraph">LangGraph</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>做完練習 3，再看官方的 Overview。</td><td>MIT</td></tr>
    <tr><td><a href="https://learn.microsoft.com/en-us/agent-framework/overview/">Microsoft Agent Framework</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>平常用 .NET 或 Microsoft 工具時看。</td><td>MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>分工合作</th><td><a href="https://github.com/openai/openai-agents-python">OpenAI Agents SDK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想看助手之間怎麼交接時看。</td><td>MIT</td></tr>
    <tr><td><a href="https://github.com/crewAIInc/crewAI">CrewAI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想快速排出「查、寫、審」三個角色時看。</td><td>MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" nowrap>其他寫法</th><td><a href="https://github.com/anthropics/claude-agent-sdk-python">Claude Agent SDK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想讓程式叫 Claude Code 改檔案時看，先設好權限。</td><td>MIT，另有 Anthropic 商業條款</td></tr>
    <tr><td><a href="https://github.com/huggingface/smolagents">Smolagents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想讓模型寫程式來做事時看，要在隔離環境跑。</td><td>Apache-2.0</td></tr>
    <tr><td><a href="https://github.com/pydantic/pydantic-ai">Pydantic AI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想檢查每一格的格式時看。內容還是要自己核對。</td><td>MIT</td></tr>
    <tr><td><a href="https://github.com/google/adk-python">Google ADK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>平常用 Gemini 時看。</td><td>Apache-2.0</td></tr>
  </tbody>
</table>
</div>

<small>專案狀態與授權查核於 2026-12-31 UTC。</small>

<a id="-進-stage-5-前的自我檢查"></a>
## ✅ 往下走之前的自我檢查

- [ ] 我能說出哪些步驟交給模型，哪些由程式做。
- [ ] 我的 `my_plan.py` 會列出三步，一步也沒漏。
- [ ] 回答 `n` 就沒有送出，回答 `y` 只送一則。
- [ ] 我關掉視窗再打開，`my_graph.py` 還接得下去。
- [ ] 我知道什麼時候練習 2 的寫法就夠用。

再看一次剛才的草稿，它有寫「晚上 7 點」嗎？實際試過，常常沒寫到，朋友收到也不知道幾點集合。

下兩頁是路線 B、C 共用的。先教它[寫完自己檢查，沒過再改](harness-and-loop.md)，再[請另一個助手挑錯](review-and-trim.md)，然後就進 C4。
