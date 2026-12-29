# Schema Evolution：把模糊 schema 一步步变清楚

> [繁體中文](./schema-evolution.md) | **简体中文** | [English](./schema-evolution.en.md)

> 这个温度换算工具需要两项数据，温度和单位。下面用四步改写工具规格（schema），让模型知道怎么填。程序仍要逐项检查。

## Iteration 0：原始坏 schema

```json
{
    "name": "convert",
    "description": "Convert a value.",
    "parameters": {
        "type": "object",
        "properties": {
            "value": {"type": "string"},
            "unit": {"type": "string"}
        }
    }
}
```

这份 schema 有四个问题：工作说不清楚、数字被当成文字、字段可漏掉、单位写法没有限制。

每次都问“Convert 32 Celsius to Fahrenheit”。记录模型有没有调用工具、程序能不能读出参数、类型和必填字段是否正确，以及输入是否通过检查。

接下来四步只摘录要改的字段，完整的 JSON 放在第 4 步后面。

## Iteration 1：说清楚何时使用

```text
"description": "Use this when the user asks to convert temperatures between Fahrenheit and Celsius."
```

这一步缩小工具的工作边界，但还没有限制 args。

## Iteration 2：使用正确类型

```text
"value": {
    "type": "number",
    "description": "Temperature value to convert"
}
```

`value` 现在应该是数字。程序仍要拒绝 `NaN`、不合理范围或其他错误输入。

## Iteration 3：标出必填字段

```text
"required": ["value", "unit"]
```

这告诉 model 两个字段都要填。程序仍要处理缺值，不能直接执行。

## Iteration 4：限制可接受的值

```text
"unit": {
    "type": "string",
    "enum": ["celsius", "fahrenheit"],
    "description": "Unit of the input value"
}
```

### 最终 schema

这是完整的工具规格。JSON 里的 `additionalProperties` 设为 `false`，表示工具不接受规格以外的字段。

```json
{
    "name": "convert_temperature",
    "description": "Use this when the user asks to convert temperatures between Fahrenheit and Celsius.",
    "parameters": {
        "type": "object",
        "properties": {
            "value": {"type": "number", "description": "Temperature value to convert"},
            "unit": {
                "type": "string",
                "enum": ["celsius", "fahrenheit"],
                "description": "Unit of the input value"
            }
        },
        "required": ["value", "unit"],
        "additionalProperties": false
    }
}
```

## 四步各自解决什么

| 步骤 | 加入的约束 | 消除的模糊处 |
|---|---|---|
| 1 | 清楚的 `description` | 何时该用这个 tool |
| 2 | `type: number` | 数字是不是文字 |
| 3 | `required` | 哪些字段不能少 |
| 4 | `enum`、`additionalProperties: false` | 可以填哪些值、能不能多放字段 |

## 怎样做公平的本机检查

1. 先固定案例集、model 版本、temperature、tool choice 和 SDK 版本。
2. 每个案例运行多次，记录原始 response，不只看最终答案。
3. 分开计算“有 tool call”“JSON 可解析”“args 通过程序验证”。
4. 结果只代表这份案例与设置，不可变成所有 model 都适用的保证。

**结论**：更清楚的 schema 会少一点猜测，但 model 输出仍是不可信输入。先验证，再调用真正的工具。

完整可跑版本：[C1 schema design](https://github.com/WenyuChiou/awesome-agentic-ai-zh/tree/main/examples/stage-3/06-schema-design)，包含 bad/good starter 与三语 README。
