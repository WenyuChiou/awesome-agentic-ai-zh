# C1 — 周末哪天适合出门？写一个会自己查的助手

> [繁體中文](./03-tool-use-and-hello-agent.md) | **简体中文** | [English](./03-tool-use-and-hello-agent.en.md)

<a id="stage-3--工具使用与第一个-agent-loop-"></a>
<a id="c1--工具使用与第一个-agent-loop-"></a>

<!-- freshness: canonical=stages/03-tool-use-and-hello-agent.md; verified_on=2026-12-16; scope=models,pricing,tool-apis,security; max_age_days=90 -->

> [← Stage 3 工具与技能](tools-and-skills.zh-Hans.md) · **路线 C · 自己做 Agent** · [下一站：C2 查资料、记偏好](06-memory-rag.zh-Hans.md)

“这周末哪天比较适合出门？”直接问模型，它可能讲得头头是道，其实根本没看过天气。

想要答案靠得住，就让它先查再说。这一站，你会用几十行 Python 写出一个小助手，**会自己查天气，查完就停**。做好会像这样。

```text
你问：周六和周日，哪天比较适合出门走走？
第 1 轮　请求：get_weather {"day": "周六"}
　　　　结果：{"日子": "周六", "气温": 26, "降雨概率": 80}
第 1 轮　请求：get_weather {"day": "周日"}
　　　　结果：{"日子": "周日", "气温": 29, "降雨概率": 10}
第 2 轮　回答：周日。降雨概率只有 10%，周六有 80%。
```

天气是练习用的固定数字，方便你核对。[直接开始做](#trip-run)也可以。

## 📌 学习目标

- 分清楚哪一步是模型做的，哪一步是你的程序做的。
- 从空白文件开始，写出工具、工具说明和循环。
- 模型填错时拦下来，问太多次就停。
- 看懂它查了什么，再决定要不要相信答案。

![C1 会查天气，C2 会翻公告，C3 照计划做，共用章节自己检查，C4 交给朋友用。](../resources/diagrams/trip-roadmap.zh-Hans.png)

路线 C 都在做同一个出游小助手，一站多一项本事。这一站先让它会查天气。

## 🚪 进入条件

做完[共用基础 Stage 0–3](../README.zh-Hans.md#共用基础stage-03)，再准备这两件事。

1. 跑过 [Python 入门](../resources/first-python.zh-Hans.md)的示例，看得懂函数和字典（`dict`）。
2. 做完 [Stage 1 的程序练习 1](01-llm-basics.zh-Hans.md#练习-1用程序问模型一句话)，自己用程序问过一次模型。

在 Stage 3，你看过别人做好的工具。这一站换你写。

**平常就在写代码？** 可以先走这条短的，其他的有需要再回头补。

1. C1 的[练习 2](#trip-build)　自己写工具和循环。
2. C3 的[练习 2](04-agent-frameworks.zh-Hans.md#stage4-plan)和[练习 3](04-agent-frameworks.zh-Hans.md#stage4-graph)　先列步骤，停下来等你同意。
3. C4 的[练习 1](07-multi-agent-production.zh-Hans.md#核心练习-1eval)和[练习 3](07-multi-agent-production.zh-Hans.md#stage7-send)　出考题，断电重跑也不会多做一次。

跳过 C2 也没关系，后面有现成的 `search.py` 可以复制。每站开头的安装命令还是要跑，也要先装 <a href="https://ollama.com/download">Ollama</a>，下载这两个模型。

```powershell
ollama pull qwen2.5:3b
ollama pull qwen3-embedding:0.6b
```

还没有项目文件？到 [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 选 **Code → Download ZIP** 并解压。先[安装 uv 和 Python 3.12](../resources/setup-guide.zh-Hans.md#install-python)，再[激活项目的虚拟环境](../resources/setup-guide.zh-Hans.md#stage-3)。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

**时间**：练习 1–3 约 2 小时。选做的练习挑有兴趣的就好，全做约再 4–6 小时。

**本地版**用 Ollama 和 `qwen2.5:3b`，下载约 1.9 GB。**API 费用是 `$0`**，只会用到你的电脑和电力。

**云端版**用 Anthropic，选做。费用这样算。

```text
费用 = 输入 tokens ÷ 1,000,000 × input price
     + 输出 tokens ÷ 1,000,000 × output price
```

出游小助手用 Claude Haiku 5.5，每百万 tokens 的输入和输出费用是 `$0.10 / $0.50`（提示不超过 100K tokens）。跑一次约问两次模型，先预留 `$0.01` 就够。

选做的旧练习用 Haiku 4.5，每百万 tokens 是 `$1 / $5`，每题先预留 `$0.05` 到 `$0.25`，各题都有。想换成新模型，先看[要改哪些地方](../examples/README.zh-Hans.md#newer-model)。全章备 `$1` 就够。

<small>[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)核查 · 2026-12-22 UTC</small>

</details>

<a id="-先认识八个核心词"></a>
## 🧩 先认识六个核心词

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什么时候用</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" nowrap>查一次</th><td nowrap><a id="tool-use工具使用"></a><a id="function-calling函数调用"></a><strong>Tool Use（工具使用）</strong></td><td>模型自己不会查，请你的程序代劳。也叫 <strong>Function Calling（函数调用）</strong>。</td><td>周六会不会下雨，由你的程序去查。</td></tr>
<tr><td nowrap><a id="tool-schema工具纲要"></a><strong>Tool Schema（工具说明）</strong></td><td>一张空白表单，写着工具叫什么、能做什么、要填什么。</td><td><code>get_weather</code> 能查天气，要填 <code>day</code>。</td></tr>
<tr><td nowrap><a id="tool-call工具请求"></a><strong>Tool Call（工具请求）</strong></td><td>模型填好的那张表单。这时候还没有人去查。</td><td>这次填的是 <code>{"day": "周六"}</code>。</td></tr>
<tr><td nowrap><a id="tool-result工具结果"></a><strong>Tool Result（工具结果）</strong></td><td>程序查完，交回给模型看的数据。</td><td>这次是 26 度，降雨概率 80%。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>做完才停</th><td nowrap><a id="agent-loopagent-执行循环"></a><strong>Agent Loop（助手的循环）</strong></td><td>问模型、用工具、交回结果，再问一次，直到它回答。</td><td>最多问五次，避免停不下来。</td></tr>
<tr><td nowrap><a id="reactreasoning--acting"></a><strong>ReAct（Reasoning + Acting）</strong></td><td>看到结果，再想下一步。</td><td>看到周六会下雨，才建议周日。</td></tr>
</tbody>
</table>
</div>

一次来回是这样：模型填单，你的程序去查，再把结果交回模型。

![查一次天气的六步。模型发现缺数据，填好请求。你的程序检查请求、查天气，把结果送回去。模型再写成回答。](../resources/diagrams/tool-use-loop.zh-Hans.png)

上排的模型只负责填单子，下排的程序才真的去查。模型填错时，程序会先拦下来，再把原因送回去。

<a id="先选对方法"></a>
<a id="-先选对方法"></a>
<a id="-要答案固定格式还是用工具"></a>
**每件事都需要工具吗？** 改写一封信、解释一个词，直接问就好。要查会变的数据，或要动手做事，才需要工具。

## 📚 必修阅读

建议依序读，读完再动手会顺很多。

1. [Ollama Tool Calling](https://docs.ollama.com/capabilities/tool-calling) ⭐⭐⭐⭐⭐ — 先看“用一次工具”，再看“循环用工具”的示例。
2. [Anthropic — How Tool Use Works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works) ⭐⭐⭐⭐⭐ — 找出模型在哪一步停下来等你，你的程序在哪一步接手。
3. [Hello-Agents 第一章](https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter1/%E7%AC%AC%E4%B8%80%E7%AB%A0%20%E5%88%9D%E8%AF%86%E6%99%BA%E8%83%BD%E4%BD%93.md) ⭐⭐⭐⭐⭐ — 简中教材。看 1.3 节，它也做了一个查天气的旅行助手，可以比比看哪里不一样。

## 🛠 动手练习

<a id="trip-run"></a>
练习文件都放在 `examples/trip/zh-Hans/C1`。打开[已激活 `.venv`](../resources/setup-guide.zh-Hans.md#stage-3) 的终端，在看得到 `examples` 的那一层运行这两行。

```powershell
cd examples/trip/zh-Hans/C1
python -m pip install -r requirements.txt
```

<a id="练习-1function-calling一个工具一次调用"></a><a id="练习-1让模型用工具查天气"></a>
### 练习 1：先跑一次，它问了模型几次？

**① 先不用模型。** 这次的回复是事先写好的，检查和查天气是真的在跑。

```powershell
python demo.py
```

**② 换成真的模型。** 打开 Ollama（还没装就先到[官网](https://ollama.com/download)下载），再运行这两行。第一次要等模型下载。

```powershell
ollama pull qwen2.5:3b
python starter.py
```

看到它建议**周日**就对了，句子不用一模一样。

**③ 对照画面，找出谁做了什么。**

<table align="center">
<thead><tr><th scope="col">画面上</th><th scope="col">谁做的</th><th scope="col">叫什么</th></tr></thead>
<tbody>
<tr><th scope="row">请求</th><td>模型填的</td><td>Tool Call</td></tr>
<tr><th scope="row">结果</th><td>你的程序查的</td><td>Tool Result</td></tr>
<tr><th scope="row">第 1 轮、第 2 轮</th><td>你的程序问模型</td><td>Agent Loop</td></tr>
</tbody>
</table>

它问了模型 **2 次**。第一次，模型说想查哪两天。第二次，模型看完结果才回答。

**它只查了一天，或把两天说反了呢？** 小模型有时会这样。所以先看它查了什么，再看它说了什么。对不起来，就信查到的。

<a id="trip-build"></a>
<a id="练习-3从零实现-react不用-framework"></a><a id="练习-3自己写循环查完再算react"></a>
### 练习 2：从空白文件开始，自己写一个

在同一个文件夹新建 `my_agent.py`。每做完一步，就跑一次 `python my_agent.py`，看看多了什么。

**① 先写一个普通的函数。** 这一步还没有 AI。

```python
import json

WEATHER = {
    "周六": {"气温": 26, "降雨概率": 80},
    "周日": {"气温": 29, "降雨概率": 10},
}


def get_weather(day):
    return {"日子": day, **WEATHER[day]}


print(get_weather("周六"))
```

会打印周六的天气。看到了，就把最后的 `print` 删掉。

**② 写一份工具说明。** 模型看不到你的程序，只看得到这份说明。接在文件最后面，这一步还不会打印东西。

```python
TOOLS = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "查台北某一天的气温和降雨概率，一次查一天",
        "parameters": {
            "type": "object",
            "properties": {
                "day": {"type": "string", "description": "想查星期几，例如 周六"},
            },
            "required": ["day"],
        },
    },
}]
```

JSON（JavaScript Object Notation）是用字段和值整理数据的格式。拿它来说明每一格要填什么，就叫 **JSON Schema**。

**③ 问一次模型，看它回什么。** 一样接在最后面。

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
messages = [
    {"role": "system", "content": "你是出游小助手。只根据查到的天气，用简体中文简短回答。"},
    {"role": "user", "content": "周六和周日，哪天比较适合出门走走？"},
]


def ask_model():
    reply = client.chat.completions.create(model="qwen2.5:3b", messages=messages, tools=TOOLS, temperature=0)
    return reply.choices[0].message


reply = ask_model()
print("回答：", reply.content)
for call in reply.tool_calls or []:
    print("请求：", call.function.name, call.function.arguments)
```

```text
回答：
请求： get_weather {"day":"周六"}
请求： get_weather {"day":"周日"}
```

**回答是空的。** 它没有去查，只交给你两张填好的单子。接下来要换你的程序动手。

**④ 加上循环。** 删掉 ③ 最后四行，从 `reply = ask_model()` 开始，换成这一段。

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
    print("问了 5 次还没有答案，先停。")
```

再跑一次，它会查两天，然后回答。画面比练习 1 简单，只有“查到”和“回答”。看过结果再想下一步，就是 ReAct。**这就是你的第一个 Agent。**

多出来的几行在做这些事。

- **`messages.append(...)`**　模型不会记得上一轮。把它填的单子和查到的结果都接在后面，下次一起送回去。
- **`tool_call_id`**　单子的编号，模型才知道哪个结果对到哪张单子。
- **`range(5)`**　最多问 5 次。
- **最后的 `else`**　它跟 `for` 对齐，不是打错。5 次都没有回答，才会跑到这里。
- **`temperature=0`**　上一步就写好了。让回答比较固定，不会每次差很多。

<details markdown="1">
<summary>看不懂某一行？</summary>

- **`**WEATHER[day]`**　把那一天的气温和降雨概率，放进同一个字典。
- **`json.loads(...)`**　模型填的单子是一串文本，先转成字典，才拿得到 `day`。
- **`json.dumps(...)`**　反过来，把字典转成文本，才能交回给模型。
- **`reply.model_dump(exclude_none=True)`**　把模型的回复转成字典，没填的字段就不留。

</details>

<a id="trip-guard"></a>
### 练习 3：问它周五，会怎样？

**① 换个问题试试。** 把 `messages` 里的问题换成“周五适合出门吗？”，再跑一次。最后一行会是这样。

```text
KeyError: '周五'
```

程序直接崩溃了。你的数据里没有周五，模型却照样填了。

**② 动手前先检查。** 把这个函数贴在 `for step in range(5):` 的上面。

```python
def use_tool(name, args):
    if not isinstance(args, dict):
        return "格式不对"
    if name != "get_weather":
        return f"没有 {name} 这个工具"
    if args.get("day") not in list(WEATHER):
        return "没有这天的天气，只有周六和周日"
    return get_weather(args["day"])
```

再把循环里 `day = …` 和 `result = …` 这两行，换成下面两行。

```python
        args = json.loads(call.function.arguments)
        result = use_tool(call.function.name, args)
```

**③ 再问一次周五。** 这次会打印“没有这天的天气，只有周六和周日”，模型多半会老实说没有周五的资料。拦下来时，把原因写清楚还给它，它才知道怎么接。

试完后，把问题改回“周六和周日，哪天比较适合出门走走？”。

只让模型用你列出来的工具，这份名单叫**允许清单（allowlist）**。例如它自己填了 `send_email`，名单上没有，程序就不会执行。

**④ 看看停不下来的样子。** 这次的模型一直要查周六，从来不回答。

```powershell
python demo.py 3
```

问到第 5 次，程序就停了。真的用云端模型时，每多问一次都要付钱，所以一定要有上限。

> **答案看起来很顺，就是对的吗？** 如果在 `day` 的说明里加上 `"enum": ["周六", "周日"]`，它就只能选这两天。这时再问周五，`qwen2.5:3b` 试了 4 次都改查周日，还当成周五的天气。所以先看它查了哪一天，再看答案。

写好的版本在 `by_hand.py`，卡住时可以对照。你的 `my_agent.py` 先留着，C2 会接着用。

<details markdown="1">
<summary>想用云端模型跑跑看？（Anthropic，先预留 <code>$0.01</code>）</summary>

照[密钥设置示例](../examples/README.zh-Hans.md#cloud-key)设好 `ANTHROPIC_API_KEY`，再运行这一行。密钥只在终端输入，别写进程序里。

```powershell
python starter_anthropic.py
```

工具和检查完全没改，只换了问模型的方式。打开文件，可以找到三个不同的地方。

- 工具说明的字段叫 `input_schema`。
- 模型要用工具时，`stop_reason` 会是 `tool_use`。
- 拦下来的结果要加上 `"is_error": True`。

这里用的是 Haiku 5.5。它会先思考再回答，所以要把整份回复原样放回对话，别只挑文字。

想先确认程序没写坏，运行 `python test.py` 和 `python test_anthropic.py`，不用模型也不用密钥。看到 `all pass` 就好。这只检查程序，不代表模型每次都答对。

</details>

<a id="-推荐小项目安全的天气小助手"></a>
## 🎒 推荐小项目：换成你自己的工具

平常有什么事，每次都要自己翻、自己找？复制一份 `my_agent.py`，把天气换成自己的数据。

<table align="center">
<thead><tr><th scope="col">想问什么</th><th scope="col">工具做什么</th><th scope="col">要填什么</th></tr></thead>
<tbody>
<tr><th scope="row">冰箱还有蛋吗？</th><td>查你列的食材</td><td>食材名称</td></tr>
<tr><th scope="row">这班公交车几点来？</th><td>查你抄的时刻表</td><td>站名</td></tr>
<tr><th scope="row">上次在哪里剪头发？</th><td>查你的笔记</td><td>关键字</td></tr>
</tbody>
</table>

数据、函数、工具说明、检查，四个地方一起改。改好后问它三题：查得到的、查不到的，还有跟工具无关的。

用云端版时，这些数据会送到模型公司，不想让人看到的先别放。

<a id="-写第一个-agent-前的五条底线"></a>
**换上自己的工具前，建议先看这五件事。** 后面每一站都会用到。

1. 只运行允许清单上的工具，别用 `eval()` 运行模型给的文字。
2. 先检查模型填的内容，再动手。
3. 只需要读，就只给读的权限。
4. 要删除、付款或发邮件，先停下来问人。C3 会教怎么做。
5. 设好最多问几次、等多久、花多少钱。

工具带回来的文字只能当数据，不能当成新指令。

## 🔎 想多练一点？挑一题就好

这些都是选做，也都有本地版和云端版。不做也能直接去 C2。

<a id="练习-2多工具选择"></a><a id="练习-2三个工具选对一个"></a>
<a id="练习-4多步骤推理任务"></a><a id="练习-4再多几步把倍数换成百分比"></a>
<a id="练习-5错误处理"></a><a id="练习-5工具超时了怎么办"></a>
<a id="练习-6function-schema-设计坏-schema-修到好"></a><a id="练习-6工具说明写清楚差多少"></a>
<table align="center">
<thead><tr><th scope="col">你可能会想问</th><th scope="col">练习</th></tr></thead>
<tbody>
<tr><th scope="row">只要一个工具，最短怎么写？</th><td><a href="../examples/stage-3/01-function-calling/README.zh-Hans.md">查一次台北气温</a></td></tr>
<tr><th scope="row">有三个工具，它会选对吗？</th><td><a href="../examples/stage-3/02-multi-tool-selection/README.zh-Hans.md">三个工具，选对一个</a></td></tr>
<tr><th scope="row">查完还要算，怎么接？</th><td><a href="../examples/stage-3/03-react-from-scratch/README.zh-Hans.md">查人口，再算倍数</a><br><a href="../examples/stage-3/04-multi-step-reasoning/README.zh-Hans.md">再把倍数换成百分比</a></td></tr>
<tr><th scope="row">工具一直没响应，怎么办？</th><td><a href="../examples/stage-3/05-error-handling/README.zh-Hans.md">超时了，要不要重试？</a></td></tr>
<tr><th scope="row">说明写清楚，差很多吗？</th><td><a href="../examples/stage-3/06-schema-design/README.zh-Hans.md">同一个工具，两种说明</a><br><a href="../resources/schema-design-cheatsheet.zh-Hans.md">工具说明速查表</a></td></tr>
</tbody>
</table>

<a id="weather-mcp"></a><a id="练习-7把天气工具接成-mcp"></a>
### 选做：把天气工具接成 MCP

你的工具现在只有自己的程序能用。照 **MCP**（Model Context Protocol，接工具的共同规格）改写后，Claude Code、Codex 这些现成的助手也能接上来用。这题不调用模型，也不收费。

<details markdown="1">
<summary>展开两个文件和执行步骤</summary>

**① 安装软件包。** 在已激活 `.venv` 的终端执行。

```powershell
python -m pip install "mcp>=2.4,<3"
```

**② 把工具写成服务器。** 另开一个空文件夹，在终端用 `cd` 进去，存成 `weather_server.py`。

```python
from mcp.server import MCPServer

WEATHER = {"周六": "26 度，降雨概率 80%", "周日": "29 度，降雨概率 10%"}
server = MCPServer("weather")


@server.tool()
def get_weather(day: str) -> str:
    """查台北某一天的气温和降雨概率，例如 周六。"""
    return WEATHER.get(day, "没有这天的天气，只有周六和周日")


if __name__ == "__main__":
    server.run()
```

函数名称、类型和说明文字，会自动变成别人看到的工具说明。写清楚，助手才知道什么时候该用。

**③ 假装是助手，试着连上去。** 在同一个文件夹存成 `try_server.py`，再执行 `python try_server.py`。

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
        for day in ("周六", "周五"):
            result = await client.call_tool(
                "get_weather", {"day": day})
            print(result.content[0].text)


asyncio.run(main())
```

```text
工具： get_weather
26 度，降雨概率 80%
没有这天的天气，只有周六和周日
```

看第三行。**没有周五的资料，工具自己会说，不靠模型记得。**

**④ 接到现成的助手。** 助手会从别的文件夹启动它，所以要给完整路径。在同一个终端执行，会显示两行：Python 在哪里、服务器在哪里。

```powershell
python -c "import os, sys; print(sys.executable); print(os.path.abspath('weather_server.py'))"
```

把两行分别填进去。以 Claude Code 为例：

```bash
claude mcp add weather -- "第一行的路径" "第二行的路径"
```

用别家助手，照 [B3 的设置表](05-claude-code-ecosystem.zh-Hans.md#connect-recipes)换掉前半段，名称改成 `weather`。

表上写“新建”文件的助手（例如 VS Code），要把两行分开填。第一行放 `command`，第二行放 `args` 的方括号里。

```json
{
  "mcpServers": {
    "weather": {
      "type": "stdio",
      "command": "第一行的路径",
      "args": ["第二行的路径"]
    }
  }
}
```

Windows 的路径要写成 `C:\\Users\\...`，反斜杠打两次。

</details>

<a id="structured-output结构化输出"></a>
<a id="结构化输出structured-outputs--json-mode-function-calling-的孪生兄弟"></a>
<a id="结构化输出把答案填进固定字段"></a>
### 选读：只想要固定格式，也要用工具吗？

想从一封信抽出姓名和日期，不用查任何东西，用 **Structured Output（结构化输出）** 就好。它规定的是回答要有哪些字段。格式对，内容仍可能错。

<details markdown="1">
<summary>各家怎么设置？有什么要注意？</summary>

- **JSON mode**　只保证格式是 JSON，不保证有你要的字段。
- **Structured Output**　会照你定的字段回答。各家支持的写法不一样，模型也可能拒答，或写到一半就断了，所以程序还是要检查。
- **OpenAI 的 strict mode**　每个对象都要写 `additionalProperties: false`，字段也要全部列进 `required`。用 Chat Completions 时，要自己打开。
- **Anthropic 的 strict tool use**　一样写 `strict: true`，字段说明放在 `input_schema`。
- **Ollama 和其他兼容的服务**　支持多少，要看模型和版本。用同一组题目多试几次才知道。

想用 Python 的类定字段，可以看 [instructor](https://github.com/567-labs/instructor)。想在自己电脑上限制输出格式，可以看 [outlines](https://github.com/dottxt-ai/outlines)。

</details>

<details markdown="1">
<summary>搜索工具一定要自己写吗？以 DeepSeek 为例</summary>

不一定。有些模型服务已经附了搜索工具，由对方去查。DeepSeek 的 `deepseek-flash` 有两种用法。

- **让模型决定什么时候查**　用它的网页工具。不另外收调用费，只算 tokens。
- **由你的程序决定**　用独立的搜索与读取 API，每 1,000 次成功请求 US$0.75。

[发布公告](https://api-docs.deepseek.com/updates/?release=releasing-the-full-suite-of-application-apis) · [网页工具](https://api-docs.deepseek.com/guides/web_tools/) · [搜索与读取](https://api-docs.deepseek.com/guides/search/) · [计费](https://api-docs.deepseek.com/quick_start/pricing/)

<small>DeepSeek 官方文档核查 · 2026-12-01 UTC，未实测。</small>

</details>

## 📖 想多懂一点？

<a id="agent-的经典范式thinking-patterns"></a>
<a id="-反思reflexion--self-refine-概念--路由"></a><a id="-反思reflexion--self-refine-看结果再改一次"></a>
手写 Agent 有三种经典做法。这一站用的是第一种，另外两种等你遇到那个麻烦再学。

<table align="center">
<thead><tr><th scope="col">做法</th><th scope="col">什么时候需要</th><th scope="col">在哪里学</th></tr></thead>
<tbody>
<tr><th scope="row">ReAct<br>边看边想</th><td>不知道要查几次</td><td>这一站<br><a href="https://arxiv.org/abs/2210.03629">论文</a>，看摘要就好</td></tr>
<tr><th scope="row">Plan-and-Solve<br>先列计划</th><td>步骤一多，会漏掉</td><td><a href="04-agent-frameworks.zh-Hans.md">C3 排流程</a></td></tr>
<tr><th scope="row">Reflection<br>做完再检查</th><td>第一次常常写不好</td><td><a href="harness-and-loop.zh-Hans.md">B、C 共用</a></td></tr>
</tbody>
</table>

[Hello-Agents 第四章](https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter4/%E7%AC%AC%E5%9B%9B%E7%AB%A0%20%E6%99%BA%E8%83%BD%E4%BD%93%E7%BB%8F%E5%85%B8%E8%8C%83%E5%BC%8F%E6%9E%84%E5%BB%BA.md)把三种都手写了一次，想看完整程序可以读它。

## 🎯 精选 Projects

> 星等是这一章的阅读建议，和 GitHub 的星数无关。先看五颗星的就好。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精选项目与学习资源" data-stage-projects="true">
<table align="center">
  <thead>
    <tr>
      <th scope="col">分类</th>
      <th scope="col">资源</th>
      <th scope="col">推荐度</th>
      <th scope="col">先做什么</th>
      <th scope="col">状态／授权</th>
    </tr>
  </thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle" nowrap>官方文档</th><td><a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works">Anthropic — How Tool Use Works</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看模型在哪里停下来，等你的程序接手。</td><td>官方文档</td></tr>
    <tr><td><a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls">Anthropic — Handle Tool Calls</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>工具失败时，看结果怎么还给模型。</td><td>官方文档</td></tr>
    <tr><td><a href="https://docs.ollama.com/capabilities/tool-calling">Ollama — Tool Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>照着示例跑一次，再跟你写的比一比。</td><td>官方文档</td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/guides/function-calling">OpenAI — Function Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想换 OpenAI 的模型时看。</td><td>官方文档</td></tr>
    <tr><td><a href="https://ai.google.dev/gemini-api/docs/function-calling">Google Gemini — Function Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想换 Gemini 时看。</td><td>官方文档</td></tr>
    <tr><td><a href="https://arxiv.org/abs/2210.03629">ReAct paper</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看摘要和第一张图就好。</td><td>原始论文；arXiv</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" nowrap>官方课程<br>与示例</th><td><a href="https://github.com/anthropics/claude-cookbooks/tree/main/tool_use">Anthropic Tool Use Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>从一个工具，练到一次用好几个。</td><td>维护中；MIT</td></tr>
    <tr><td><a href="https://github.com/anthropics/claude-quickstarts">Anthropic Quickstarts</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想看完整的应用怎么接工具时看。</td><td>维护中；MIT</td></tr>
    <tr><td><a href="https://github.com/microsoft/ai-agents-for-beginners">Microsoft AI Agents for Beginners</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想换一套课程学时，挑一章读。</td><td>维护中；MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>自己动手写</th><td><a href="https://github.com/pguso/ai-agents-from-scratch">ai-agents-from-scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>用 TypeScript 和本地模型从零写起，也有 Python 版。对照你在练习 2 写的循环。</td><td>维护中；MIT</td></tr>
    <tr><td><a href="https://huggingface.co/learn/agents-course/en/unit1/tools">Hugging Face · Tools</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>查天气需要提供什么数据？</td><td>免费教材，演示工具怎么工作。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>跟框架比一比</th><td><a href="https://github.com/huggingface/smolagents">Hugging Face Smolagents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>这里的助手用写程序来调用工具，可以比比看。</td><td>维护中；Apache-2.0</td></tr>
    <tr><td><a href="https://github.com/google/adk-python">ADK Python</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>对照查时间的示例，看工具怎么交给助手。</td><td>Apache-2.0。先看示例，再看源代码。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>一章一章读</th><td><a href="https://github.com/datawhalechina/hello-agents">hello-agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想一章一章完整读时看这套。先看第一章和第四章。</td><td>维护中；CC BY-NC-SA 4.0</td></tr>
    <tr><td><a href="https://github.com/datawhalechina/how-agentic">How-Agentic</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>同一位作者的新书。先看第一章，用一个旅行助手讲循环。</td><td>维护中；CC BY-NC-SA 4.0，有英文版</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>固定格式</th><td><a href="https://github.com/567-labs/instructor">instructor</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想让答案一定有固定字段时看。</td><td>原 <code>jxnl/instructor</code> 已跳转；MIT</td></tr>
    <tr><td><a href="https://github.com/dottxt-ai/outlines">outlines</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想在自己电脑上限制输出格式时看。</td><td>维护中；Apache-2.0</td></tr>
  </tbody>
</table>
</div>

<small>资源核查：2026-12-16 UTC · How-Agentic 2026-12-30 UTC</small>

<a id="-进-stage-4-前的自我检查"></a>
## ✅ 进 C2 前的自我检查

- [ ] 我能指着画面说出哪一行是模型填的，哪一行是程序查的。
- [ ] 我的 `my_agent.py` 会查两天，再建议周日。
- [ ] 问周五时，它会说没有数据，不会崩溃。
- [ ] 我知道问到第几次会停，也知道为什么要停。
- [ ] 我会先看它查了什么，再相信答案。

天气会查了，那星光馆周日几点开门？答案写在一长串公告里，不是填一个日子就查得到。到 [C2](06-memory-rag.zh-Hans.md) 教它翻公告。
