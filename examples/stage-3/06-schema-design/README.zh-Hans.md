<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 6：工具说明写清楚，差多少？

对应 [C1 — 工具使用与第一个 Agent Loop](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md) 练习 6。
> 🎓 **学习模式**：先运行提供的 `starter_bad.py` 和 `starter_good.py`（`python starter_bad.py`、`python starter_good.py`），然后只改一个小地方，再重新运行现有测试：`python test.py` 和 `python test_anthropic.py`。如果测试失败，就撤销或修正这一个改动，再试一次。不需要重命名文件，也不需要重写整份解答。完整方法见 [`docs/HOW_TO_USE.zh-Hans.md`](../../../docs/HOW_TO_USE.zh-Hans.md)。

> 📚 **先比较两份工具说明。** 在 `starter_bad.py` 和 `starter_good.py` 找到 `convert_temperature`。哪一份写清楚了要传入的温度和单位？
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents)　分章节的中文教材。**本练习对应 hello-agents 的 [Extra08 — 如何写出好的 Skill](https://github.com/datawhalechina/hello-agents/blob/main/Extra-Chapter/Extra08-如何写出好的Skill.md)**
> - [OpenAI Function Calling guide](https://developers.openai.com/api/docs/guides/function-calling) + [schema 设计 cheatsheet](../../../resources/schema-design-cheatsheet.zh-Hans.md)
> - 完整 references 见 [C1 精选 Projects](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md#-精选-projects)


## 为什么这题重要

同样问“摄氏 32 度是华氏几度？”，模型会选哪个工具？工具规格（Schema）也是**模型收到的提示**。用 `starter_bad` 和 `starter_good` 比较两种写法。

1. 读工具说明（`description`）。你能分辨什么时候用 `process_data`、什么时候用 `convert_temperature` 吗？
2. 看必填字段（`required`）有没有列出温度 `value` 和单位 `unit`。再看 `enum` 是否把单位限定为 `celsius` 和 `fahrenheit`。
3. 检查 `value` 的类型。温度要用数字（`number`），写成字符串（`string`）就成了文本。

用同一组题目测试两个版本，比较助手选到 `convert_temperature` 的次数。

<a id="怎么跑--两条路径"></a>
## 怎么跑 — 两种版本

<a id="path-a默认本机免费4-个-starter"></a>
### 本地版（默认、免费）

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b

python starter_bad.py    # 观察坏 schema 怎么让 qwen 挑错
python starter_good.py   # 观察好 schema 怎么让 qwen 挑对
```

预算：**$0 API 费用**；不包含硬件、内存与电力成本。

<a id="path-banthropic云端比较"></a>
### 云端版（Anthropic、拿来比较）

```powershell
pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "your-key"

python starter_bad_anthropic.py
python starter_good_anthropic.py
```

预算：每次先预留 **$0.05**。实际费用按 `输入 tokens × $1 / 1,000,000 + 输出 tokens × $5 / 1,000,000` 计算，Tool Use 还会加入 prompt tokens；价格核查日：`2026-08-27`。

## 不花钱验证程序逻辑（mock-based）

```powershell
python test.py            # 测本地版 starter_bad + starter_good
python test_anthropic.py  # 测云端版 starter_*_anthropic
```

两条 test 都用 `unittest.mock`、不打真 API、$0/run。每组 test 都直接检查 schema 结构（good 有 `required` + `enum`、bad 没有），不只是看 LLM 怎么选。

## Bad vs Good schema 对照

| 设计面向 | Bad | Good |
|---|---|---|
| Description | "Process data." | "Use only to summarize structured JSON table rows. Do not use for temperature conversion." |
| 参数类型 | 全部 `string` | `number` / `array` / 对应实际类型 |
| Required | 无 | `["value", "unit"]` |
| Enum 收敛 | 无 | `["celsius", "fahrenheit"]` |
| 失败返回 | 简单字符串 | 结构化 dict + retry_hint |

<a id="两个-path-的观察重点教学重点"></a>
## 两种版本的观察重点（教学重点）

用 Ollama 试试看。面对同一份工具规格（Schema），不同模型会选同一个工具吗？比较时，保持提示词、工具规格和题目不变，记下每次的选择。

| 观察项 | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| Bad schema 是否猜对 | 用固定 eval 测量 | 用固定 eval 测量 |
| Good schema 是否选对 | 用固定 eval 测量 | 用固定 eval 测量 |
| Bad／Good 差距 | 用固定 eval 测量 | 用固定 eval 测量 |

换句话说：schema 质量与模型行为要用固定 eval 一起测量。Production 想用便宜 model（qwen / mistral）？schema 必须写到能上线跑的程度。

## 延伸阅读

更多 schema 设计规则对照 [`resources/schema-design-cheatsheet.zh-Hans.md`](../../../resources/schema-design-cheatsheet.zh-Hans.md)：清楚用途、正确类型、必填字段、enum 收敛、结构化错误返回。

## 延伸

- **故意改坏 good schema**：把一个 enum 拿掉、看 qwen 是否就开始挑错
- **加第三个工具**：写一个跟 `convert_temperature` 用途相近但边界模糊的 tool、看 LLM 怎么挑
- **接 [`../05-error-handling/`](../05-error-handling/) 的 structured error pattern**：结合 schema 设计 + 错误处理、production 级
