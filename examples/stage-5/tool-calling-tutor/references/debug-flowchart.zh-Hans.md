# Debug Flowchart：“为什么 LLM 不调用我的 tool”

> [繁體中文](./debug-flowchart.md) | **简体中文** | [English](./debug-flowchart.en.md)

> 对照 `SKILL.md` 的 Step 2。模型没用工具看 A，参数有误看 B，重复或漏掉步骤看 C。还没写工具规格，就从 D 开始。

## Section A — Symptom (a)：LLM 完全不触发 tool_calls

LLM 看到了 `tools=[...]`，却只返回文字。先逐项确认：

```text
[ ] finish_reason 是 "tool_calls" 还是 "stop"？
[ ] message.tool_calls 是空的吗？
[ ] user 的问题真的需要外部工具吗？
[ ] 发出的 tool schema 符合当前 SDK 格式吗？
```

### 先检查这 5 项

#### 1. `description` 太模糊

```python
# ❌ 看不出何时使用
{"name": "get_data", "description": "Get data."}

# ✅ 说清楚使用时机
{"name": "get_weather", "description": "Use this when the user asks about current weather, forecasts, or temperatures for a city."}
```

#### 2. 多个 tool 的工作重叠

```python
# ❌ search 和 lookup 看起来一样
{"name": "search", "description": "Find information."}
{"name": "lookup", "description": "Look up data."}

# ✅ 各自说清楚能做和不能做的事
{"name": "web_search", "description": "Use for current external information. Do not use for facts already provided by the user."}
{"name": "fact_lookup", "description": "Use for stored facts. Do not use for live news or prices."}
```

#### 3. 问题根本不需要 tool

“什么是 Python？”通常不需要天气或计算工具。没有 tool call 不一定是 bug。

#### 4. Schema 结构不符合 SDK

OpenAI-compatible 格式需要 `{"type": "function", "function": {...}}`；Anthropic 格式使用 `input_schema`。不同 client 的验证与报错方式可能不同，所以要检查实际发出的 request、收到的 response 和应用程序 log。

#### 5. 当前组合没有可用的 tool-calling 支持

查看当前 SDK 与 model 的官方文档，再用一个**固定小测试（fixture）** 确认。它像每次都考同一道题。比较时保持 model、设置和问题不变；不要只看 model 名称或大小猜结果。

## Section B — Symptom (b)：tool 被调用，但 args 错

```python
# 预期
convert_temperature(value=32, unit="celsius")

# 可能收到
convert_temperature(value="32 Celsius", unit="")
```

| 看到的问题 | Schema 修法 | 程序仍要做什么 |
|---|---|---|
| 数字变成文字 | `type: "number"` | 再检查类型和范围 |
| 少了字段 | `required` | 缺值时返回清楚错误 |
| 同一单位有多种写法 | `enum` | 只接受 allowlist 内的值 |

完整例子见 [`schema-evolution.zh-Hans.md`](schema-evolution.zh-Hans.md)。

## Section C — Symptom (c)：ReAct loop 跑不停

如果同一步一直重复，先检查三件事。

1. 把助手的完整回复加回 `messages`。
2. 每个结果都要带回对应的 `tool_call_id` 或 `tool_use_id`。
3. 结果要能回答问题。只返回 `"ok"` 看不出天气。`{"city":"Taipei","forecast":"rain"}` 才看得出地点和预报。

用 `MAX_STEPS` 限制总步数。达到上限就停下来，说明还有哪些事没做完。

<a id="section-d--symptom-d多步任务漏了一步"></a>
<a id="section-d-symptom-d多步任务漏了一步"></a>
### (c) 多步任务漏了一步

例如，助手查完两地人口，算出比例就停了。题目问的是百分比，还少了哪一步？

1. 用同一道题目重新运行，记录工具实际调用的顺序。
2. 在 `to_percentage` 的 `description` 里写清楚顺序。可以写 `Call this last after dividing.`
3. 请助手列一份简短、可核对的计划，只写步骤和工具名称。不要要求、保存或公开模型的隐藏推理。

可跑的多步示例：[C1 multi-step reasoning](https://github.com/WenyuChiou/awesome-agentic-ai-zh/tree/main/examples/stage-3/04-multi-step-reasoning)。

## Section D (d) 第一次写工具规格

想做温度换算工具，还不知道该接收哪些数据？回到 `SKILL.md` 的 Step 2 (d)，先确认使用的 SDK。再依次说明工具用途、使用时机、参数类型、字段限制和错误处理。对照[温度换算示例](schema-evolution.zh-Hans.md)，看看 `value` 和 `unit` 怎么写。
