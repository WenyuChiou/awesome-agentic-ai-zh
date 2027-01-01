# C3 — 去看星星，周六还是周日好？教助手先列步骤

> [繁體中文](./04-agent-frameworks.md) | **简体中文** | [English](./04-agent-frameworks.en.md)

<a id="stage-4--workflow-graph-与-agent-框架"></a>

> [← C2 查资料、记偏好](06-memory-rag.zh-Hans.md) · **路线 C · 自己做 Agent** · [下一站：B、C 共用](harness-and-loop.zh-Hans.md)

<a id="c3--排流程workflow-graph-与-agent-框架"></a>
<!-- freshness: canonical=stages/04-agent-frameworks.md; verified_on=2026-12-16; scope=frameworks,releases,maintenance,licenses,security; max_age_days=90 -->

C2 最后那一题，助手没答出来，或只查了周六。要做的事一多，它边想边做，就容易漏掉。

这一站请它**先把步骤列出来，程序再一步一步照着做**。最后写好约朋友的消息，停下来问你要不要发出。

```text
你问：想去星光馆看星星，周六还是周日好？
计划 1　翻公告：星光馆看星星
计划 2　查天气：周六
计划 3　查天气：周日
做完 1　星光馆参观公告｜屋顶星空台
做完 2　周六：很可能下雨，降雨概率 80%
做完 3　周日：不太会下雨，降雨概率 10%
草稿：听说周日的星光馆屋顶星空台开放，而且降雨概率只有10%……
停在这里等你
同意就运行 python starter.py y，不要就换成 n
```

先手写，再换成现成的框架，看看它省下什么。[直接开始做](#stage4-practice)也可以。

<a id="-先看一张选择地图"></a>

## 📌 学习目标

- 请模型先列步骤，再由程序一步一步照着做。
- 看计划就知道漏了或多了哪一步。
- 用 LangGraph 排顺序、存进度，关掉窗口也能接着做。
- 发出消息这种收不回来的事，先停下来等你同意。

## 🚪 进入条件

做完 [C2](06-memory-rag.zh-Hans.md) 的练习 1 和 2，留着你写的 `my_search.py`，练习 2 会接着用。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

**时间**：练习 1–3 约 2 到 3 小时。选做的练习挑有兴趣的就好。

**本地版**用 Ollama，**API 费用是 `$0`**。模型跟 C2 一样，不用再下载。

**云端版**用 Claude Haiku 5.5，选做。每百万 tokens 的输入和输出费用是 `$0.10 / $0.50`，跑一次先预留 `$0.01`。翻公告还是用你电脑上的 Ollama。

后面“想多练一点”的云端版用 Haiku 4.5，每百万 tokens 是 `$1 / $5`。每题的预算上限写在各自的说明里。

<small>[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)核查 · 2026-12-22 UTC</small>

</details>

<a id="-先认识八个核心词"></a>
## 🧩 先认识七个核心词

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什么时候用</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>先排好顺序</th><td nowrap><strong>Plan-and-Solve（先计划再动手）</strong></td><td>先列出步骤，再照着做。</td><td>三步：翻公告、查周六、查周日。</td></tr>
<tr><td nowrap><strong>Workflow（工作流程）</strong></td><td>由程序决定先后的一串步骤。</td><td>列步骤、去查、写草稿、等你回答。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" nowrap>交给框架</th><td nowrap><strong>Framework（框架）</strong></td><td>别人写好、可以直接套用的一套程序。</td><td>用 LangGraph 排顺序、存进度。</td></tr>
<tr><td nowrap><strong>Graph（流程图）</strong></td><td>一格做一件事，叫<strong>节点（Node）</strong>；箭头叫<strong>边（Edge）</strong>。</td><td>四个节点，查资料那格会重复做。</td></tr>
<tr><td nowrap><strong>State（状态）</strong></td><td>做到哪里、手上有什么，都记在这里。</td><td>计划、查到的资料、草稿。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>停下来等你</th><td nowrap><strong>Checkpoint（检查点）</strong></td><td>把目前的状态存成文件。</td><td>关掉窗口，明天再回答也行。</td></tr>
<tr><td nowrap><strong>Human-in-the-loop（HITL，人工批准）</strong></td><td>重要的一步，先等人点头。</td><td>你回答 <code>y</code> 才发出。</td></tr>
</tbody>
</table>
</div>

![由左到右：模型列步骤、程序做一步、模型写草稿，再停下来等你。还有步骤就重复做。你说 y 才发出，说 n 就不发。](../resources/diagrams/trip-plan-flow.zh-Hans.png)

<a id="-先分清loopframework-与-graph"></a>
<details markdown="1">
<summary>C1 也会自己决定下一步，差在哪里？</summary>

<table align="center">
<thead><tr><th scope="col">写法</th><th scope="col">谁决定下一步</th><th scope="col">适合什么</th></tr></thead>
<tbody>
<tr><th scope="row">C1 的 ReAct</th><td>模型。看完结果，再想下一步</td><td>事先不知道要查几次</td></tr>
<tr><th scope="row">C3 的 Plan-and-Solve</th><td>模型先列好，程序照着做</td><td>步骤多，怕漏掉</td></tr>
<tr><th scope="row">固定的流程</th><td>全部由程序写好</td><td>每次步骤都一样</td></tr>
</tbody>
</table>

三种可以混着用。能固定的就固定，比较好检查，也比较省。

</details>

## 📚 必修阅读

建议先读第 1 篇，后面两篇边做边看。英文看不懂可以先跳过，不影响练习。

1. <a href="https://www.anthropic.com/engineering/building-effective-agents">Building Effective Agents</a> ⭐⭐⭐⭐⭐ — 英文。看什么时候用固定流程，什么时候才交给 Agent 决定。
2. <a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter4/%E7%AC%AC%E5%9B%9B%E7%AB%A0%20%E6%99%BA%E8%83%BD%E4%BD%93%E7%BB%8F%E5%85%B8%E8%8C%83%E5%BC%8F%E6%9E%84%E5%BB%BA.md">Hello-Agents 第四章</a> ⭐⭐⭐⭐⭐ — 简中。先看 4.3 节，练习 2 做的就是这个。
3. <a href="https://docs.langchain.com/oss/python/langgraph/workflows-agents">LangGraph Workflows and Agents</a> ⭐⭐⭐⭐⭐ — 英文，练习 3 会用到。看流程怎么画成图。

## 🛠 动手练习

<a id="stage4-practice"></a>
练习文件都放在 `examples/trip/zh-Hans/C3`。打开[已激活 `.venv`](../resources/setup-guide.zh-Hans.md#stage-3) 的终端，在看得到 `examples` 的那一层运行这两行。

```powershell
cd examples/trip/zh-Hans/C3
python -m pip install -r requirements.txt
```

### 练习 1：先跑一次，看它怎么照计划做

**① 先不用模型。** 计划和草稿都是事先写好的。最后问你要不要发出，输入 `y` 或 `n`。示范不会留下文件。

```powershell
python demo.py
python demo.py 2
```

第二次，模型多列了一步“订车票”。程序只认得“翻公告”和“查天气”，所以做的还是那三步。

**② 换成真的模型。** 打开 Ollama，再运行这一行。

```powershell
python starter.py
```

它列出三步、一步一步做完、写好草稿，然后**程序就结束了**。这时消息还没发出。

**③ 回答它。** 可以先关掉窗口，等一下再回来。

```powershell
python starter.py y
```

看到“发出了”，再打开 `outbox.txt` 找刚才那条消息。练习时不会真的发出。

再运行一次同样的命令，它会说“没有草稿在等你”，不会多发一条。

<a id="stage4-plan"></a>
### 练习 2：从空白文件开始，自己写一个

先把 C2 写的翻公告程序和公告复制过来。

```powershell
cp ../C2/my_search.py .
cp -r ../C2/notices .
```

没留着的话，第一行改用 `cp ../C2/search.py my_search.py`。

新建 `my_plan.py`。每做完一步，就跑一次 `python my_plan.py`。

这次用不到 `my_agent.py`，记偏好也先放着。步骤先列好了，就不用让模型边做边挑工具。两个都留着：想到什么问什么，用 `my_agent.py`；步骤固定、最后要发出东西，用这一个。

**① 只请模型列步骤。**

```python
from openai import OpenAI

QUESTION = "想去星光馆看星星，周六还是周日好？"
PLANNER = """你负责列计划，先不要回答。一行写一步，只有这两种步骤：
翻公告：哪一馆的什么事
查天气：周六 或 周日

例如“周六还是周日去月河馆拍照好？”的计划是：
翻公告：月河馆拍照
查天气：周六
查天气：周日"""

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
    return [line for line in lines if line.startswith(("翻公告：", "查天气："))][:5]


print(make_plan(QUESTION))
```

会打印三步：翻公告、查周六、查周日。

- **`PLANNER`**　说好只有两种步骤，再给一个例子。小模型没看到例子，常常自己发明步骤。
- **`startswith`**　认不得的那一行就不要。模型列什么，不代表程序就要做什么。
- **`[:5]`**　最多留 5 步，免得没完没了。

**② 一步一步做。** 删掉最后那行 `print`，换成这一段。

```python
from my_search import search

RAIN = {"周六": 80, "周日": 10}  # 练习用的降雨概率


def do(step):
    kind, what = step.split("：", 1)
    if kind == "翻公告":
        return search(what, top=1)[0]
    if what not in RAIN:
        return f"{what}：查不到这天的天气"
    return f"{what}：{'很可能' if RAIN[what] >= 50 else '不太会'}下雨，降雨概率 {RAIN[what]}%"


if __name__ == "__main__":
    notes = []
    for step in make_plan(QUESTION):
        print("计划：", step)
        notes.append(do(step))
        print("查到：", notes[-1])
```

三步都做了，一步也没漏。**这里不让模型决定**，程序照着计划去查就好。翻公告还是会用到 Ollama。

天气为什么要写“很可能下雨”？实际试过，只写“降雨概率 80%”，小模型反而挑了周六。结果写白话一点，它比较不会看错。

**③ 查齐了，再请模型写草稿。** 把这一段贴在 `if __name__` 的上面。

```python
WRITER = "根据查到的资料，写一条邀请朋友的消息，最多三句。只约天气比较好的那一天，不要提另一天。写出星期几、几点、去哪里、为什么选这天。"


def write(notes):
    return ask(WRITER, f"问题：{QUESTION}\n\n查到的资料：\n" + "\n".join(notes)).strip()


def send(draft):
    with open("outbox.txt", "a", encoding="utf-8") as file:
        file.write(draft + "\n---\n")
```

**④ 问你，才发出。** 在文件最后面加上这几行。前面的空格也要复制，`draft` 跟 `for` 对齐。

```python
    draft = write(notes)
    print("草稿：", draft)
    if input("要发出吗？(y/n) ").strip().lower() == "y":
        send(draft)
        print("发出了，存在 outbox.txt")
    else:
        print("好，没有发出")
```

先删掉练习 1 留下的 `outbox.txt`。跑两次，一次回答 `n`，一次回答 `y`，再打开它，只会有一条。

`send` 是程序在做，模型自己发不出去。**收不回来的事，交给程序拦比较保险**，只在规则里拜托模型不太够。

卡住时，可以对照 `plan.py`。它多了几个参数，方便测试，做的事一样。

<a id="stage4-graph"></a>
<a id="-什么是-multi-agent-framework"></a>
<a id="-什么是-agent-framework"></a>
### 练习 3：换成 LangGraph，明天再回答也行

练习 2 有个麻烦。它问“要发出吗？”时，你把窗口关掉，刚才查的、写的就全没了。

自己存进度也行，只是换个流程就要重写。**框架**把这些做好了。这里用免费的 LangGraph。

新建 `my_graph.py`。

**① 先把步骤连起来。** 做事的程序都是练习 2 写好的，直接拿来用。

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
    print("计划：", steps)
    return {"plan": steps, "notes": []}


def work_node(state):
    step = state["plan"][len(state["notes"])]
    print("做这一步：", step)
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

- **`State`**　写好要记住哪三样东西。
- **每个 `_node`**　读现在的状态，做一件事，再把改过的交回去。
- **`add_edge`**　做完这格，固定去下一格。
- **`add_conditional_edges`**　先问 `where_next`。还有步骤就再做一步，做完了才写草稿。
- **`compile()` 和 `invoke(…)`**　把流程图变成能跑的程序，再从头跑一次。这时还没查到东西，所以 `notes` 是空的。

跑 `python my_graph.py`。会看到计划、每一步和草稿，还不会问你。

**② 加上存盘，也让它停下来问你。** 删掉最后三行，从 `graph.add_edge("write", END)` 开始，换成这一段。

```python
import sqlite3
import sys

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.types import Command, interrupt


def approve_node(state):
    if interrupt("要发出吗？").lower() == "y":
        send(state["draft"])
        print("发出了，存在 outbox.txt")
    else:
        print("好，没有发出")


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
        print("没有草稿在等你。先运行 python my_graph.py")
else:
    app.invoke({"notes": []}, trip)
    print("停在这里等你")
```

- **`interrupt`**　停在这里等你，这就是 Human-in-the-loop。你之后回答的 `y` 或 `n`，就是它拿到的值。
- **`SqliteSaver`**　每做完一格，就把状态存进 `my_progress.db`。存下来的每一份都是 Checkpoint。
- **`thread_id`**　替这趟出游取个名字，下次才找得到同一份进度。
- **`sys.argv`**　命令后面多打的字。`python my_graph.py y` 的 `y` 就在这里。
- **`Command(resume=…)`**　把你的回答，交给刚才停住的那一格。
- **`get_state(trip).next`**　看现在停在哪一格。真的停在 `approve`，才收你的回答。你没看过的草稿，不会发出去。

**③ 停下来，关掉，再接着做。**

```powershell
python my_graph.py
```

看到草稿后，把终端关掉。重新打开，[激活 `.venv`](../resources/setup-guide.zh-Hans.md#stage-3)，回到同一个文件夹，再回答它。

```powershell
python my_graph.py y
```

它没有重新列计划，也没有重查，直接发出刚才那份草稿。再回答一次，它会说“没有草稿在等你”。

**框架省下什么？** 你写的 `make_plan`、`do`、`write` 一行都没改。它帮你管的是顺序、进度和暂停。只有三步、当场就回答，练习 2 的写法就够用。

写好的版本在 `starter.py`。它多一道检查：计划是空的，就不写草稿。

<details markdown="1">
<summary>跟写的不一样？先看这几种</summary>

- **`No module named 'my_search'`**　终端不在 `examples/trip/zh-Hans/C3`，或还没把文件复制过来。
- **`No module named 'langgraph'`**　`.venv` 还没激活，或还没装第三方库。
- **cmd 说不认得 `cp`**　改用文件资源管理器复制。
- **计划是空的 `[]`**　模型没照格式写。确认 `PLANNER` 里用的是全角冒号“：”。
- **草稿写的理由不对劲**　小模型常这样。先跑 `python my_plan.py`，看“查到”有没有错，再看草稿。
- **`Expected node …` 或 `KeyError: 'draft'`**　节点交回的名字，要跟 `State` 里写的一样。
- **`IndentationError`**　练习 2 的 ④，前面的空格要一起复制。
- **想从头来过**　直接删掉 `my_progress.db` 和 `outbox.txt`。
- **`Connection error`**　Ollama 还没打开。
- **还是不行**　看 C3 的 [README](../examples/trip/C3/README.zh-Hans.md)。

</details>

<details markdown="1">
<summary>想用云端模型跑跑看？（Anthropic，先预留 <code>$0.01</code>）</summary>

照[密钥设置示例](../examples/README.zh-Hans.md#cloud-key)设好 `ANTHROPIC_API_KEY`，再运行这两行。翻公告还是用你电脑上的 Ollama，要先打开。

```powershell
python starter_anthropic.py
python starter_anthropic.py y
```

问题和找到的公告会送到 Anthropic，别放不能外流的数据。

想先确认程序没写坏，运行 `python test.py` 和 `python test_anthropic.py`，不用模型也不用密钥。看到 `all pass` 就好。

</details>

<a id="stage4-debug"></a>
## 🩺 结果不对劲，先看计划

- **计划少一步**　在 `PLANNER` 的例子里，补上那种步骤。
- **计划多一步，或写错馆名**　模型有时会照抄例子。先打印计划看一眼，再让程序动手。
- **计划对，查到的不对**　问题在 `do`，跟模型无关。
- **都查对了，草稿却漏掉时间**　模型常这样。下一站教它写完先检查，没写到就重写。

<a id="-推荐小项目有人先检查的研究摘要流程"></a>
<a id="-推荐小项目写一篇台北旅游简介确认后再发布"></a>
## 🎒 推荐小项目：换成你自己的三步

挑一件你常做、步骤差不多的事，例如“看冰箱剩什么 → 查食谱 → 写购物清单”。

1. 改掉 `PLANNER` 里的两种步骤和例子。
2. 在 `do` 里，替每种步骤写好要做的事。先用假数据就好。
3. 最后一步停下来问你，再把结果存成文件。

**换上自己的三步前，先分清楚哪些收不回来。** 发邮件、付款、删文件，都放在你同意之后。查资料那几步，只让它读，不让它改。

<a id="练习-1同一段简介用两个框架各做一次"></a>
<a id="练习-2一个查一个写一个审稿"></a>
<a id="练习-3写好先暂停你同意才发布"></a>
<a id="练习-4让它写代码还是只准用工具"></a>
<a id="练习-5答案格式不对就挡下来"></a>
## 🔎 想多练一点？挑一题就好

都是选做，不做也能直接往下走。

<a id="练习-1同一个-agent两个-framework"></a>
<a id="练习-2多-agent-角色分配"></a>
<a id="练习-3图式-workflow"></a>
<a id="练习-4codeact-vs-json-tool"></a>
<a id="练习-5类型安全-agent"></a>
<table align="center">
<thead><tr><th scope="col">你可能会想问</th><th scope="col">练习</th></tr></thead>
<tbody>
<tr><th scope="row">换一个框架，写起来差多少？</th><td><a href="../examples/stage-4/01-same-agent-two-frameworks/README.zh-Hans.md">同一段简介，用 LangGraph 和 CrewAI 各做一次</a></td></tr>
<tr><th scope="row">分给三个助手，会比较好吗？</th><td><a href="../examples/stage-4/02-multi-agent-roles/README.zh-Hans.md">一个查、一个写、一个审稿</a></td></tr>
<tr><th scope="row">流程有岔路，怎么画？</th><td><a href="../examples/stage-4/03-graph-workflow/README.zh-Hans.md">先判断要不要查，写好再等你同意</a></td></tr>
<tr><th scope="row">让它直接写程序，会怎样？</th><td><a href="../examples/stage-4/04-codeact-vs-json-tool/README.zh-Hans.md">写程序（CodeAct）和用工具，比比看</a>。本地版要装 Docker，在隔离的环境里跑</td></tr>
<tr><th scope="row">怎么拦下格式不对的答案？</th><td><a href="../examples/stage-4/05-typed-agent/README.zh-Hans.md">用 Pydantic 检查每一格</a></td></tr>
</tbody>
</table>

<a id="-一个做还是分工做先看选择地图"></a>
<a id="-先分清loopgraph-与-framework"></a>
<a id="五种协作-pattern"></a>
<a id="什么是-agent-framework"></a>
<a id="依需求选工具"></a>
## 📖 想多懂一点？

<a id="两个维度先分清楚workflow-vs-agent--single-vs-multi"></a>
<a id="什么时候真的需要-multi-agent不要硬上"></a>
<table align="center">
<thead><tr><th scope="col">你遇到什么</th><th scope="col">接着看</th></tr></thead>
<tbody>
<tr><th scope="row">想分给好几个助手做<br>（Multi-Agent）</th><td>先让一个做完。真的做不好，再看<a href="../resources/agent-build-reference.zh-Hans.md#agent-patterns">查阅页：一个做，还是分工做？</a></td></tr>
<tr><th scope="row">不知道选哪个框架</th><td><a href="../resources/agent-build-reference.zh-Hans.md#agent-frameworks">查阅页：21 个项目比一比</a></td></tr>
<tr><th scope="row">想看 LangGraph 的另一个例子</th><td><a href="https://huggingface.co/learn/agents-course/en/unit2/langgraph/first_graph">Hugging Face：把信件分类</a>，英文</td></tr>
<tr><th scope="row">想比较四种框架的写法</th><td><a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter6/%E7%AC%AC%E5%85%AD%E7%AB%A0%20%E6%A1%86%E6%9E%B6%E5%BC%80%E5%8F%91%E5%AE%9E%E8%B7%B5.md">Hello-Agents 第六章</a>，简中，LangGraph 在 6.5 节</td></tr>
<tr><th scope="row">想用现成的助手分工</th><td><a href="../resources/coding-agent-reference.zh-Hans.md#track-b-start">怎么把工作交给子助手（B3 查阅页）</a></td></tr>
</tbody>
</table>

## 🎯 精选 Projects

> 星等是这一章的阅读建议，和 GitHub 的星数无关。先看五颗星的就好。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精选项目与学习资源" data-stage-projects="true">
<table align="center">
  <thead><tr><th scope="col">分类</th><th scope="col">Project</th><th scope="col">推荐度</th><th scope="col">先做什么</th><th scope="col">状态／授权</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>排流程</th><td><a href="https://github.com/langchain-ai/langgraph">LangGraph</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>做完练习 3，再看官方的 Overview。</td><td>MIT</td></tr>
    <tr><td><a href="https://learn.microsoft.com/en-us/agent-framework/overview/">Microsoft Agent Framework</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>平常用 .NET 或 Microsoft 工具时看。</td><td>MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>分工合作</th><td><a href="https://github.com/openai/openai-agents-python">OpenAI Agents SDK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想看助手之间怎么交接时看。</td><td>MIT</td></tr>
    <tr><td><a href="https://github.com/crewAIInc/crewAI">CrewAI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想快速排出“查、写、审”三个角色时看。</td><td>MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" nowrap>其他写法</th><td><a href="https://github.com/anthropics/claude-agent-sdk-python">Claude Agent SDK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想让程序叫 Claude Code 改文件时看，先设好权限。</td><td>MIT，另有 Anthropic 商业条款</td></tr>
    <tr><td><a href="https://github.com/huggingface/smolagents">Smolagents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想让模型写程序来做事时看，要在隔离环境跑。</td><td>Apache-2.0</td></tr>
    <tr><td><a href="https://github.com/pydantic/pydantic-ai">Pydantic AI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想检查每一格的格式时看。内容还是要自己核对。</td><td>MIT</td></tr>
    <tr><td><a href="https://github.com/google/adk-python">Google ADK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>平常用 Gemini 时看。</td><td>Apache-2.0</td></tr>
  </tbody>
</table>
</div>

<small>项目状态与授权核查于 2026-12-31 UTC。</small>

<a id="-进-stage-5-前的自我检查"></a>
## ✅ 往下走之前的自我检查

- [ ] 我能说出哪些步骤交给模型，哪些由程序做。
- [ ] 我的 `my_plan.py` 会列出三步，一步也没漏。
- [ ] 回答 `n` 就没有发出，回答 `y` 只发一条。
- [ ] 我关掉窗口再打开，`my_graph.py` 还接得下去。
- [ ] 我知道什么时候练习 2 的写法就够用。

再看一次刚才的草稿，它写了“晚上 7 点”吗？实际试过，常常没写，朋友也不知道几点集合。

下两页是路线 B、C 共用的。先教它[写完自己检查，没过再改](harness-and-loop.zh-Hans.md)，再[请另一个助手挑错](review-and-trim.zh-Hans.md)，然后就进 C4。
