# C1 — 工具使用与第一个 Agent Loop ⭐

> [繁體中文](./03-tool-use-and-hello-agent.md) | **简体中文** | [English](./03-tool-use-and-hello-agent.en.md)

<a id="stage-3--工具使用与第一个-agent-loop-"></a>

> [← Stage 3 工具与技能](tools-and-skills.zh-Hans.md) · **路线 C · 自己做 Agent** · [下一站：C2 查资料、记偏好](06-memory-rag.zh-Hans.md)

“台北现在多少度？”如果模型没有最新的气温，要去哪里查？

模型会请你的程序查气温。程序先检查城市和单位，再调用天气工具，把结果交给模型回答。这就是**工具使用（Tool Use）**。

**这题固定返回 26°C**，方便你核对。要查现在的气温，还得接上实时天气数据。

<!-- freshness: canonical=stages/03-tool-use-and-hello-agent.md; verified_on=2026-12-16; scope=models,pricing,tool-apis,security; max_age_days=90 -->

## 📌 学习目标

- 看懂模型请程序做什么，找出工具返回的结果。
- 写一个天气工具，拦下缺少城市的请求。
- 让助手能再查一次，也知道何时该停。
- 分清“请程序查数据”和“按固定字段整理已有的数据”。
- 选做：用同一组题目比较两种工具说明或两个模型。

## 🚪 进入条件

做完[共用基础 Stage 0–3](../README.zh-Hans.md#共用基础stage-03)，再做这两件事。

1. 跑过 [Python 入门](../resources/first-python.zh-Hans.md)的示例，看得懂函数和字典（`dict`）。
2. 做完 [Stage 1 的程序练习 1](01-llm-basics.zh-Hans.md#练习-1用程序问模型一句话)，自己调用过一次模型。

在 Stage 3，你看过别人做好的工具怎么帮助手查资料。这一站换你写那个工具。

还没有项目文件？到 [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 选择 **Code → Download ZIP** 并解压。先[安装 uv 和 Python 3.12](../resources/setup-guide.zh-Hans.md#install-python)，再[激活项目的虚拟环境](../resources/setup-guide.zh-Hans.md#stage-3)。本章的 `python` 和 `python -m pip` 都在同一个终端运行。

<details markdown="1">
<summary>展开环境设置、时间与费用</summary>

**本地练习**用 Ollama 和 `qwen2.5:3b`。这次模型需要能提出工具请求。

先打开 Ollama。如果要用命令启动，请另开一个终端运行 `ollama serve`，让那个窗口保持打开。回到做练习的窗口粘贴这两行。

```powershell
ollama pull qwen2.5:3b
python -m pip install "openai>=3.5,<4"
```

**云端比较**用 Anthropic。以下安装范围保留 SDK 1.x，方便照着本章的 Haiku 4.5 示例练习。

```powershell
python -m pip install "anthropic>=1.1,<2"
```

安装好依赖后，可以按[密钥设置示例](../examples/README.zh-Hans.md#cloud-key)在同一个窗口设置 `ANTHROPIC_API_KEY`。密钥只需在终端中输入，请别写进程序或提交到 Git。

**时间**：先跑练习 1–3，约 2–3 小时。练习 4–7 选做，全做约再 3–5 小时。

**费用计算方式**：

```text
费用 = 输入 tokens ÷ 1,000,000 × input price
     + 输出 tokens ÷ 1,000,000 × output price
```

按 2026-12-16 的[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)，Claude Haiku 4.5 每百万 tokens 的输入和输出费用分别是 `$1 / $5`。一次请求用 2,000 个输入和 1,000 个输出 tokens，约花 `$0.007`。一次工具循环可能发送多次请求。建议每题先预留 `$0.05` 到 `$0.25`（各题有写），全章以 `$1` 为预算，按实际用量调整。

本地版（Ollama）的 **API 费用是 `$0`**，仍会用到你的硬件、内存和电力。

</details>

## 🧩 先认识八个核心词

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">先处理什么</th><th scope="col" width="232" nowrap="nowrap">核心词</th><th scope="col" nowrap="nowrap">用通俗的话说</th><th scope="col" nowrap="nowrap">本章用法与注意事项</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">谁能动手</th><td><a id="tool-use工具使用"></a><strong>Tool Use（工具使用）</strong></td><td>请程序代劳，就像请人查天气。</td><td>程序决定能不能查，模型不能直接操作你的电脑。</td></tr>
<tr><td><a id="function-calling函数调用"></a><strong>Function Calling（函数调用）</strong></td><td>写一张给程序的请求单。</td><td>列出函数名称和要传入的数据。这些数据叫<strong>参数</strong>。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">怎么查</th><td><a id="tool-schema工具纲要"></a><strong>Tool Schema（工具纲要）</strong></td><td>一张空白表单，列出工具名称、用途、必填字段和类型。</td><td>查天气要填城市和单位。程序还要检查内容和权限。</td></tr>
<tr><td><a id="tool-call工具请求"></a><strong>Tool Call（工具请求）</strong></td><td>模型填好的表单。</td><td>请 <code>get_weather</code> 查台北，单位填 <code>celsius</code>（摄氏）。只运行允许清单（<strong>allowlist</strong>）中的工具。</td></tr>
<tr><td><a id="tool-result工具结果"></a><strong>Tool Result（工具结果）</strong></td><td>工具查完后发来的结果。</td><td>用请求编号（<strong>call ID</strong>）把 26°C 对应到原来的问题。查不到就报告错误。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">怎么回答</th><td><a id="agent-loopagent-执行循环"></a><strong>Agent Loop（智能体循环）</strong></td><td>看完结果，决定要回答还是再查一次。</td><td>程序每次都得检查请求，到了次数上限就停。</td></tr>
<tr><td><a id="reactreasoning--acting"></a><strong>ReAct（Reasoning + Acting）</strong></td><td>决定下一步，做了再看结果。</td><td>查到摄氏温度后，再决定要不要换算成华氏。只记下做了什么（action）和工具返回了什么（observation）。</td></tr>
<tr><td><a id="structured-output结构化输出"></a><strong>Structured Output（结构化输出）</strong></td><td>把已有的数据填进固定字段。</td><td>把台北和 26°C 分开填。格式对，数字仍可能错。拒答或回答不完整时要另外处理。</td></tr>
</tbody>
</table>
</div>

程序用 **JSON（JavaScript Object Notation）** 这种文本格式交换数据，用 **JSON Schema** 说明填写规则。程序仍要检查内容和权限。

工具带回的文本只能当数据，不能当成新指令。记录动作和结果就好，不要求模型输出内部思考过程（Chain-of-Thought）。

一次来回是 `model → tool call → execute → tool result → model`。

![查一次天气的六步。模型发现缺数据，填好请求。你的程序检查请求、执行 get_weather，把结果送回去。模型再写成回答。](../resources/diagrams/tool-use-loop.zh-Hans.png)

上排的模型只提出请求，下排的程序才真的动手。程序先检查工具名称和城市（第 3 步），再执行 `get_weather`（第 4 步）。城市空白，第 3 步就会拦下。

<a id="先选对方法"></a>
<a id="-先选对方法"></a>
## 🧭 要答案、固定格式，还是用工具？

<div align="center" class="reader-table-picker" markdown="1">

| 你要什么 | 先用什么 | 例子 |
|:---|:---|:---|
| 只要文字答案 | 一般模型回答 | 改写一封信 |
| 要固定形状的数据 | Structured Output | 抽取姓名与日期 |
| 要查实时数据或采取动作 | Function Calling / Tool Use | 查天气、建立工单 |

</div>

想知道能不能直接用现成的搜索工具？下方选读以 DeepSeek 为例。

**隐私提醒：** 练习只用公开网址或合成文件。不要上传私密数据。

<details markdown="1">
<summary>选读：DeepSeek 提供哪些工具？费用怎么算？</summary>

DeepSeek 为 `deepseek-flash` 对话提供网页搜索、网址读取和文件输入。这里介绍的是同一个模型能用的工具。**模型上下文协议（Model Context Protocol，MCP）** 则是让应用程序连接工具或数据的标准。

DeepSeek 于 2026-11-13 公布托管工具。让模型决定何时搜索，用网页工具。要由自己的程序决定何时搜索或读取网址，用独立的 Search & Fetch API。

自 2026-11-18 起，模型触发的搜索和读取不另收调用费。这类调用只计模型 token 费用。独立文字搜索与网页读取，各为每 1,000 次成功请求 US$0.75。文件解析与 **OCR**（光学字符识别）每 1,000 页 US$0.225。

[发布公告](https://api-docs.deepseek.com/updates/?release=releasing-the-full-suite-of-application-apis) · [网页工具](https://api-docs.deepseek.com/guides/web_tools/) · [搜索与读取](https://api-docs.deepseek.com/guides/search/) · [计费](https://api-docs.deepseek.com/quick_start/pricing/)

<small>DeepSeek 官方文档核查 · 2026-12-01 UTC，未实测。</small>

</details>

<a id="结构化输出structured-outputs--json-mode-function-calling-的孪生兄弟"></a>
### 结构化输出：把答案填进固定字段

想查台北的气温，模型可以用 Function Calling 请程序运行天气工具。已经拿到 26°C，想把城市、温度和单位分列列出，就用 Structured Output。两者都用 schema，前者规定调用工具时要填什么，后者规定回答要有哪些字段。

<details markdown="1">
<summary>展开 strict mode、JSON mode 与常见限制</summary>

- **JSON mode** 通常只保证可以解析成 JSON，不一定符合你的字段规则。
- **Structured Output** 会在供应商支持的限制内约束 schema 外形；仍可能遇到 refusal、截断或语义错误。
- **OpenAI strict mode** 要求每个 object 设置 `additionalProperties: false`，并把 properties 全部列为 required；Chat Completions 默认仍不是 strict。
- **Anthropic strict tool use** 也用 `strict: true`。在 Anthropic 工具定义中，参数格式写在 `input_schema`。运行前仍要检查权限。
- **Ollama／其他 compatible endpoint** 的支持范围取决于模型与版本。用固定的 **eval**（同一组题目反复测）验证，不要从“compatible”推断完全相同。

想用 Python model 管理 schema，可以看 [567-labs/instructor](https://github.com/567-labs/instructor)；想研究 constrained decoding，可以看 [dottxt-ai/outlines](https://github.com/dottxt-ai/outlines)。无论使用哪一个，程序都要处理解析和语义错误。

</details>

## ⚠️ 写第一个 Agent 前的五条底线

1. 只运行允许清单（allowlist）上的工具。
2. 先检查参数的类型、范围和使用权限。
3. 查天气只需要读取数据，就只给读取权限。
4. 删除、付款或发邮件前，先停下来让人确认。
5. 设置最多跑几轮、每次等多久（timeout）、最多花多少钱。

## 📚 必修阅读

建议按顺序阅读：

1. [Ollama Tool Calling](https://docs.ollama.com/capabilities/tool-calling) ⭐⭐⭐⭐⭐ — 先看模型怎么请程序用一次工具，再看它怎么根据结果决定要不要继续查。
2. [Anthropic — How Tool Use Works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works) ⭐⭐⭐⭐⭐ — 找出模型在哪一步提出请求、程序在哪一步运行工具，以及工具结果（tool result）怎么返回给模型。
3. [ReAct paper](https://arxiv.org/abs/2210.03629) ⭐⭐⭐⭐ — 先读摘要，了解 ReAct 怎么把推理（Reasoning）和行动（Acting）结合起来。公式可以留到以后再看。

### Agent 的经典范式（thinking patterns）

<details markdown="1">
<summary>展开 CoT、ReAct、Reflection 与 Planning 的差别</summary>

<div align="center" class="reader-table-picker" markdown="1">

| 名称 | 白话用途 | 在哪里学 |
|:---|:---|:---|
| **Chain-of-Thought（CoT）** | 早期 prompt 技巧常要求写出中间推理。现在不把完整私有思维链当成通用输出要求；需要检查时，看最终答案与简短、可验证的理由 | [Stage 2](02-prompt-engineering.zh-Hans.md) |
| **ReAct** | 在循环中交替采取 action、读 observation，再决定下一步 | 本章练习 3 |
| **Reflection** | 用一轮反馈改进下一次尝试的广义做法 | 本章下方的“反思”段 |
| **Reflexion／Self-Refine** | 有明确 Actor／Critic 或自我反馈流程的研究 pattern | 本章概念；持久记忆版到 [C2](06-memory-rag.zh-Hans.md) |
| **Planning** | 先拆成多步，再依结果调整计划 | [进阶设计](07.5-advanced-agentic-concepts.zh-Hans.md) |

</div>

这些词描述不同的解题方式，不是判断 Agent 的唯一标准。Computer-use、CodeAct 和 workflow agent 也可能使用不同的 loop。

</details>

## 🛠 动手练习

做完**练习 1–3**，你就知道怎么查一次、选对工具、让助手停下来。**练习 4–7 选做**，分别练习多步查询、处理错误、改写工具说明，还有把工具接给别的助手。

**每一题都有两种跑法。** 本地版在自己的电脑上用 Ollama，云端版用 Anthropic API。选一种就能完成练习。

<a id="练习-1function-calling一个工具一次调用"></a>
### 练习 1：让模型用工具查天气

**先试一次。** 在[已激活 `.venv`](../resources/setup-guide.zh-Hans.md#stage-3) 的终端里，从项目根目录运行以下两行。安装软件包后，测试会用事先写好的回复模拟模型，不用密钥，也不用启动 Ollama。

```powershell
python -m pip install "openai>=3.5,<4" "anthropic>=1.1,<2"
python examples/stage-3/01-function-calling/test.py
```

看到 `all pass`，表示程序拿到了预先设好的 26°C，也拦下了清单外的工具。打开[练习 1](../examples/stage-3/01-function-calling/README.zh-Hans.md) 看测试和完整程序。

**换本地模型试试。** 打开 Ollama，运行 `ollama pull qwen2.5:3b`。展开下面的“本地版”，把程序存在项目根目录，文件名用 `hello_tool.py`。看它能不能根据工具结果回答 26°C。

<details markdown="1">
<summary>本地版：Ollama 完整可复制示例（API 费用 <code>$0</code>）</summary>

```python
import json

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

TOOLS = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "获取指定城市的示例天气数据",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "城市名称，例如台北"},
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


messages = [{"role": "user", "content": "台北现在几度？"}]
first = client.chat.completions.create(
    model="qwen2.5:3b", messages=messages, tools=TOOLS
)
assistant = first.choices[0].message
messages.append(assistant.model_dump(exclude_none=True))

for call in assistant.tool_calls or []:
    if call.function.name != "get_weather":
        raise ValueError(f"不允许的工具：{call.function.name}")
    args = json.loads(call.function.arguments)
    if (
        not isinstance(args, dict)
        or set(args) != {"city", "unit"}
        or not isinstance(args["city"], str)
        or not args["city"].strip()
        or args["unit"] != "celsius"
    ):
        raise ValueError("city 必须是非空字符串，unit 必须是 celsius")
    result = get_weather(args["city"], args["unit"])
    messages.append({
        "role": "tool",
        "tool_call_id": call.id,
        "content": json.dumps(result, ensure_ascii=False),
    })

if not assistant.tool_calls:
    raise RuntimeError("模型没有调用工具；请检查模型与 schema")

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

这里使用的是 **连接到 Ollama compatible Chat Completions endpoint 的 OpenAI Python SDK**，数据不会发送到 OpenAI 云端。`additionalProperties: false` 对 schema 很有帮助，但 Ollama 与 OpenAI strict mode 的保证不能画等号；程序仍要验证。

如果模型没有调用工具，先保持问题、模型和 schema 不变，重跑三次并记录成功次数；不要只凭一次失败就宣布模型“不支持”。

</details>

> **选择云端练习时**，示例使用 Haiku 4.5。想换成 Haiku 5.5，先看下方云端版的升级说明和费用。

<details markdown="1">
<summary>云端版：Anthropic 完整来回（每次先预留 <code>$0.05</code>）</summary>

> **想换成 Haiku 5.5？** 示例先用 **Haiku 4.5**，它是兼容性基准，不代表最新或最低价的型号。新型号的固定 ID 是 `claude-haiku-5-5`。不能只换 ID，先看 [Haiku 5.5 迁移指南](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide)，再改这几处。
>
> - 它默认会先思考（adaptive thinking，自适应思考）。只取 `type == "text"` 的内容当回答。
> - 去掉 `temperature`、`top_p`、`top_k`。
> - 重新计算词元（tokens）、输出上限和预算。
> - 有工具的循环，要原样保留 thinking 区块，历史只往后加。
>
> 离线测试通过，不代表真的模型也答得好。

```python
import json
import os

import anthropic

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
tools = [{
    "name": "get_weather",
    "description": "获取指定城市的示例天气数据",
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


messages = [{"role": "user", "content": "台北现在几度？"}]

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
            raise ValueError(f"不允许的工具：{block.name}")
        if (
            set(block.input) != {"city", "unit"}
            or not isinstance(block.input["city"], str)
            or not block.input["city"].strip()
            or block.input["unit"] != "celsius"
        ):
            raise ValueError("city 必须是非空字符串，unit 必须是 celsius")
        result = get_weather(block.input["city"], block.input["unit"])
        tool_results.append({
            "type": "tool_result",
            "tool_use_id": block.id,
            "content": json.dumps(result, ensure_ascii=False),
        })

if not tool_results:
    raise RuntimeError(f"没有工具请求；stop_reason={first.stop_reason}")

messages.append({"role": "user", "content": tool_results})
final = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=512,
    tools=tools,
    messages=messages,
)
print("\n".join(block.text for block in final.content if block.type == "text"))
```

把程序存在项目根目录，文件名用 `hello_claude.py`。照本章开头“环境设置、时间与费用”那一格装好依赖包、设好密钥，再运行 `python hello_claude.py`。

Anthropic client tool 的失败结果要使用对应的 `tool_use_id`，并加上 `"is_error": true`。不要把工具结果插入 system prompt。

</details>

<a id="练习-2多工具选择"></a>
### 练习 2：三个工具，选对一个

“明天有行程吗？”用 `calendar_lookup`。“20 除以 5 呢？”用 `calculator`。查新闻则用 `web_search`。这题用模拟数据，不会读你的日历。

在项目根目录运行测试，看看程序能否把三个问题交给合适的工具。

```powershell
python examples/stage-3/02-multi-tool-selection/test.py
```

看到 `all pass` 就过关。

<details markdown="1">
<summary>展开两种跑法、观察重点与预算</summary>

- [本地版说明（Ollama）](../examples/stage-3/02-multi-tool-selection/README.zh-Hans.md)：运行 `python starter.py`。
- 同一文件夹的 `starter_anthropic.py` 是云端版；运行 `python test_anthropic.py`，先用 mock 验证消息形状。
- 观察 `tool_calls[0].function.name`，再确认程序会拒绝未知名称。
- 不要使用 `globals()[model_name]()` 或 `eval()` 派发工具。

本地版的 API 费用是 `$0`；云端版一轮先预留 `$0.05`。

</details>

<a id="练习-3从零实现-react不用-framework"></a>
### 练习 3：自己写循环，查完再算（ReAct）

“台北人口是纽约人口的几倍？”先用 `lookup_fact` 查两座城市的示例数字，再交给 `calculator` 算。运行下面的测试，看看程序算完后能否停下来。如果模型反复发出请求，达到上限也要停。

```powershell
python examples/stage-3/03-react-from-scratch/test.py
```

看到 `all pass` 就过关。

<details markdown="1">
<summary>展开 loop 骨架（示意，不能直接运行）、两种跑法与完成条件</summary>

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
raise RuntimeError(f"Agent 超过 {MAX_STEPS} 步，已停止")
```

真正的程序还要把 assistant 的 Tool Call 放回 history，并处理 refusal、max tokens、timeout、未知工具、JSON 解析与工具异常。两种跑法的完整程序在 [`03-react-from-scratch`](../examples/stage-3/03-react-from-scratch/README.zh-Hans.md)。

看运行记录时，先找助手调用了哪个工具、传了什么参数、工具返回了什么，再核对最后的回答。记下 `action / observation / final` 就能追查这几步，无须获取模型内部的思考过程。

上面的示例用 `MAX_STEPS` 表示上限，练习文件用 `max_iter`。到达上限就停，回答被截断也不能当作完成。本地版的 API 费用是 `$0`。云端版每次先预留 `$0.05`。

</details>

<a id="练习-4多步骤推理任务"></a>
### 练习 4：再多几步，把倍数换成百分比

接着，请助手把刚才的人口比换成百分比。

```powershell
python examples/stage-3/04-multi-step-reasoning/test.py
```

看到 `all pass` 就过关。想看每一步，打开 `test.py`，找到请求编号 `t1` 到 `t4`。上一步的结果，会变成下一步要用的数字。

<details markdown="1">
<summary>展开任务、比较方法与预算</summary>

先用 `lookup_population` 分别查两座城市的示例人口，交给 `divide` 相除，再用 `to_percentage` 换成百分比。看看上一步的结果怎么变成下一步的输入。

两种做法都在 [`04-multi-step-reasoning`](../examples/stage-3/04-multi-step-reasoning/README.zh-Hans.md)。用相同的提示词、工具、规格、`MAX_STEPS` 和测试题比较模型。每个模型至少重跑五次，记下成功率和出错的原因。

本地版的 API 费用是 `$0`；云端版多轮请求先预留 `$0.10`。更大的模型可能更稳定，也可能只是更贵。用同一组题目测过再决定。

</details>

<a id="练习-5错误处理"></a>
### 练习 5：工具超时了，怎么办？

**通过测试，就查到今天的天气了吗？** 两个测试都用模拟回复。这次故意让查询超时，可以看看程序怎么报告错误、什么时候停止重试。

```powershell
python examples/stage-3/05-error-handling/test.py
python examples/stage-3/05-error-handling/test_anthropic.py
```

两个都看到 `all pass` 就过关。

<details markdown="1">
<summary>展开错误分类、bounded retry 与预算</summary>

<div align="center" markdown="1">

| 错误 | 程序先做什么 | 是否送回模型 |
|:---|:---|:---|
| 网络 timeout／rate limit | 有上限地 retry；记录错误 | 通常先不要 |
| Tool Call JSON 解析失败 | 不执行工具；回报格式错误 | 可以，用 error result |
| 未知工具／未授权参数 | 拒绝执行；留下 audit log | 可以，但不能放宽权限 |
| 工具查无数据 | 返回明确、最小的语义错误 | 可以，让模型改查询或放弃 |
| 达到 `MAX_STEPS`／费用上限 | 立即停止 | 不再 retry |

</div>

Anthropic 的失败 `tool_result` 使用 `"is_error": true`。OpenAI-compatible 写法可以在 `role: tool` 的 content 中放结构化错误，但应用程序仍要自己限制 retry。

两种跑法的完整程序在 [`05-error-handling`](../examples/stage-3/05-error-handling/README.zh-Hans.md)。本地版的 API 费用是 `$0`；云端版一轮错误恢复先预留 `$0.10`。

</details>

<a id="练习-6function-schema-设计坏-schema-修到好"></a>
### 练习 6：工具说明写清楚，差多少？

“把摄氏 32 度换成华氏。”如果工具只叫“处理数据”，助手怎么知道该选哪一个？可以比较 `starter_bad.py` 和 `starter_good.py`。哪份说明列出了数值、单位和可选值（`enum`）？

```powershell
python examples/stage-3/06-schema-design/test.py
python examples/stage-3/06-schema-design/test_anthropic.py
```

两份测试都显示 `all pass`，为什么？测试模拟了两种情况。第一种选错了工具，第二种才算出华氏 89.6 度。两次都和预期一样，所以测试通过。换成真实模型，选择可能不同。

<details markdown="1">
<summary>怎么改工具说明？看五种写法、比较记录和预算</summary>

1. 工具名称用清楚的动词加名词，例如 `get_weather`。
2. Description 说明何时使用，也说明何时不要使用。
3. 每个字段都有清楚的名称、类型与示例。
4. 能用 `enum`、范围和 `additionalProperties: false` 就明确限制。
5. Schema 只负责接口；权限、业务规则和数据安全仍由程序验证。

两种跑法的完整程序在 [`06-schema-design`](../examples/stage-3/06-schema-design/README.zh-Hans.md)。更多写法和常见错误看[工具规格速查表](../resources/schema-design-cheatsheet.zh-Hans.md)。

想比较两份说明，可以让两个版本各跑同一道题 5 次。这次只看 `tool` 选中 `convert_temperature` 几次。`bad` 版即使选对工具，也只返回一段文字。只有 `good` 版真的换算，选对时可以再看 `observation` 是不是华氏 89.6 度。

```text
题目：摄氏 32 度是华氏几度？
bad 版选对工具 __ / 5 次
good 版选对工具 __ / 5 次
两份说明的字段有什么不同？
```

五次的结果只代表这次练习。本地版 API 费用是 `$0`。用云端版比较五轮，建议先预留 `$0.25`。

**本地比较选读。** [LFM2.5 8B](https://ollama.com/library/lfm2.5/tags) 的 `lfm2.5:8b` 下载约 5.2 GB，实际内存需求因环境而异。要比较，可以复用本章成功调用、错误参数和拒绝的案例。先看 [LFM 1.0 许可](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B)。本课程的标准练习仍用原来的模型。 <small>核查：2026-12-03 UTC。</small>

</details>

<a id="weather-mcp"></a>
### 练习 7：把天气工具接成 MCP

练习 1 的工具只有你的程序能用。改成**模型上下文协议**（Model Context Protocol，MCP）的规格后，别的助手也能接上来用。

这题不调用模型，不用密钥，也不收费。

<details markdown="1">
<summary>展开两个文件和执行步骤</summary>

**① 安装软件包。** 在已激活 `.venv` 的终端执行。

```powershell
python -m pip install "mcp>=2.4,<3"
```

**② 把工具写成服务器。** 另开一个空文件夹，在终端用 `cd` 进去，存成 `weather_server.py`。

```python
from mcp.server import MCPServer

server = MCPServer("weather")


@server.tool()
def get_weather(city: str) -> str:
    """查一个城市的气温（摄氏）。"""
    if not city.strip():
        return "请先说是哪个城市"
    return f"{city} 26°C（示范资料）"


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
        for city in ("台北", " "):
            result = await client.call_tool(
                "get_weather", {"city": city})
            print(result.content[0].text)


asyncio.run(main())
```

```text
工具： get_weather
台北 26°C（示范资料）
请先说是哪个城市
```

看第三行。**没说城市，工具自己会挡下来，不靠模型记得。**

**④ 接到现成的助手。** 助手会从别的文件夹启动它，所以要给完整路径。在同一个终端执行，会显示两行：Python 在哪里、服务器在哪里。

```powershell
python -c "import os, sys; print(sys.executable); print(os.path.abspath('weather_server.py'))"
```

把两行分别填进去。以 Claude Code 为例：

```bash
claude mcp add weather -- "第一行的路径" "第二行的路径"
```

用别家助手，照 [B3 的设置表](05-claude-code-ecosystem.zh-Hans.md#connect-recipes)换掉前半段，名称改成 `weather`。

表上写“新增”文件的助手（例如 VS Code），要把两行分开填。第一行放 `command`，第二行放 `args` 的方括号里。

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

## 🎒 推荐小项目：安全的天气小助手

把 `get_weather`（查气温）和 `convert_temperature`（换算单位）放进允许清单。只给读取权限，检查参数，设好步数上限（文件里叫 `max_iter`）和超时限制。

自己建三个文件。

- `agent.py`：复制 `examples/stage-3/03-react-from-scratch/starter.py` 来改。把两个工具换成上面这两个，要改工具函数、`TOOLS_SPEC`、`TOOL_IMPL` 和 `TOOL_FIELDS` 四处。
- `eval_cases.json`：放一份固定考题（**eval**，同一组题目反复测）。每题写问题和预期结果，例如 `{"question": "台北几度？", "expect": "26"}`。
- `test_agent.py`：一题一题核对。

这份示例的每个工具只收一个文本参数，所以温度也传文本，例如 `"26"`。建议先用模拟数据，通过后再换本地模型。五题考题：

1. 查台北的气温，模拟工具返回 26°C。助手答几度？
2. 换成华氏，结果是 78.8°F 吗？
3. 没说城市，能先问清楚再查吗？
4. 请它发邮件，程序会拦下这个工具吗？
5. 让模拟工具返回超时错误，助手会停下来吗？（写法看[练习 5](../examples/stage-3/05-error-handling/README.zh-Hans.md)）

<a id="-反思reflexion--self-refine-概念--路由"></a>
### 🪞 反思（Reflexion / Self-Refine）— 看结果，再改一次

<details markdown="1">
<summary>展开 Reflection、Reflexion、Self-Refine 与记忆的关系</summary>

- **Reflection** 是广义名称：查看上一轮结果，再改进下一轮。
- **Reflexion** 常把失败、反馈与下一次策略写进可重复使用的文字记录。
- **Self-Refine** 常用“生成 → 批评 → 重写”循环改善同一份输出。
- 这些都是 ReAct 的 sibling patterns，不等于 Tool Use，也不一定需要持久记忆。

本章只理解 single-session loop。需要跨 session 保存失败经验时，看[怎么把失败经验留到下一次](../resources/agent-memory.zh-Hans.md)；需要更完整的 planning、verification 与长时执行，进[进阶设计](07.5-advanced-agentic-concepts.zh-Hans.md)。

</details>

## 🎯 精选 Projects

助手说“我来查台北的气温”，哪一行程序才真的去查？先看下表的 **Hugging Face** 天气示例，再回到练习 1 找出调用工具的那一步。

> 星级是这一章的阅读建议，和 GitHub 的星数无关。`⭐⭐⭐⭐⭐` 是本章重点，`⭐⭐⭐⭐` 建议优先看，`⭐⭐⭐` 有需要时再查，`⭐⭐` 适合了解早期做法或特殊情况。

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
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">官方核心文档</th><td><a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works">Anthropic — How Tool Use Works</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>找出程序收到 tool_use 后，怎么把 tool_result 发回模型。</td><td>官方文档</td></tr>
    <tr><td><a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls">Anthropic — Handle Tool Calls</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>查看 call ID、result 与 <code>is_error</code>。</td><td>官方文档</td></tr>
    <tr><td><a href="https://docs.ollama.com/capabilities/tool-calling">Ollama — Tool Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>照 single tool 和 agent loop 示例跑一次。</td><td>官方文档</td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/guides/function-calling">OpenAI — Function Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>比较 function schema 与 strict mode。</td><td>官方文档</td></tr>
    <tr><td><a href="https://ai.google.dev/gemini-api/docs/function-calling">Google Gemini — Function Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>需要 Gemini 时比较 sequential／parallel call。</td><td>官方文档</td></tr>
    <tr><td><a href="https://arxiv.org/abs/2210.03629">ReAct paper</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>先读 abstract 与方法图。</td><td>原始论文；arXiv</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方课程与示例</th><td><a href="https://github.com/anthropics/courses">Anthropic Courses — Tool Use</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>阅读旧版 Tool Use notebook；动手时对照下一行 Cookbook。</td><td>已归档的官方课程；上游未提供 SPDX</td></tr>
    <tr><td><a href="https://github.com/anthropics/claude-cookbooks/tree/main/tool_use">Anthropic Tool Use Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>从单工具读到并行工具。</td><td>维护中；MIT</td></tr>
    <tr><td><a href="https://github.com/anthropics/claude-quickstarts">Anthropic Quickstarts</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>练习后看完整应用如何连接工具。</td><td>维护中；MIT</td></tr>
    <tr><td><a href="https://github.com/microsoft/ai-agents-for-beginners">Microsoft AI Agents for Beginners</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>需要另一条完整课程时选读一章。</td><td>维护中；MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">从零实现</th><td><a href="https://github.com/pguso/ai-agents-from-scratch">ai-agents-from-scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>用 Ollama 对照练习 3 的 loop。</td><td>维护中；MIT</td></tr>
    <tr><td><a href="https://huggingface.co/learn/agents-course/en/unit1/tools">Hugging Face · Tools</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>查天气需要提供什么数据？</td><td>免费教材，演示工具怎么工作。</td></tr>
    <tr><td><a href="https://adk.dev/get-started/python/">Google Agent Development Kit (ADK)</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐</span></td><td>传入不同城市，为什么示例都返回 10:30 AM？</td><td>可免费阅读，运行时需配置模型。</td></tr>
    <tr><td><a href="https://github.com/lsdefine/GenericAgent">GenericAgent</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想看小型 framework 时再比较。</td><td>维护中；MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Framework／CodeAct 对照</th><td><a href="https://github.com/huggingface/smolagents">Hugging Face Smolagents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>完成 JSON-tool loop 后比较 CodeAct。</td><td>维护中；Apache-2.0</td></tr>
    <tr><td><a href="https://github.com/google/adk-python">ADK Python</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>对照查时间的示例，看工具怎么交给助手。</td><td>Apache-2.0。先看示例，再看源代码。</td></tr>
    <tr><td><a href="https://docs.langchain.com/oss/python/langchain/agents">LangChain · Agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>对照自己写的循环，找出工具在哪里运行。</td><td>官方指南，部分示例需要模型密钥。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">中文章节式教材</th><td><a href="https://github.com/datawhalechina/hello-agents">hello-agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>需要完整中文章节时走这条主线。</td><td>维护中；上游 metadata 未提供 SPDX</td></tr>
    <tr><td><a href="https://github.com/jjyaoao/HelloAgents">HelloAgents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>配合上面教材运行程序；先确认对应分支。</td><td>维护中；上游 metadata 未提供 SPDX</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Structured Output 工具</th><td><a href="https://github.com/567-labs/instructor">instructor</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想使用 typed model、验证与 retry 时看。</td><td>原 <code>jxnl/instructor</code> 已转址；MIT</td></tr>
    <tr><td><a href="https://github.com/dottxt-ai/outlines">outlines</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>研究本地 constrained decoding 时看。</td><td>维护中；Apache-2.0</td></tr>
  </tbody>
</table>
</div>

<small>资源核查：2026-12-16 UTC</small>

<a id="-进-stage-4-前的自我检查"></a>
## ✅ 进 C2 前的自我检查

- [ ] 我能用台北的例子解释 schema → call → execute → result → answer。谁提出请求？谁查到 26°C？
- [ ] 我能分清 Tool Call、Tool Result 与 Structured Output。
- [ ] 程序只用允许清单（allowlist）上的工具。它会先检查参数，到了步数上限（`MAX_STEPS`）就停。
- [ ] 我做完练习 1–3，至少看过一次查询成功，也看过一次程序怎么处理错误。
- [ ] **选做练习 4 或 6**　我用同一组题目和评分规则，记下不同模型或工具规格（schema）的分数。

能说出 26°C 从哪里来、哪次请求被挡下，就进入 [C2 — 查资料、记偏好](06-memory-rag.zh-Hans.md)。气温有工具可以查，开馆时间却写在公告里。资料有几百份时，要怎么找到那一段？
