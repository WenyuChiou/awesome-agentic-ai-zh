<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 6：工具说明写清楚，差多少？

对应 [C1 — 工具使用与第一个 Agent Loop](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md) 练习 6。
> 🎓 在项目最外层打开终端，先[激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3)，再输入 `cd examples/stage-3/06-schema-design`。按下面的命令装好依赖包，先运行离线测试。只改一个地方，再重新运行测试。文件不需要重命名，也不需要重写整份代码。想看模型怎么回答，再启动本地模型。[怎么用这份教材](../../../docs/HOW_TO_USE.zh-Hans.md)

> 📚 **先比较两份工具说明。** 在 `starter_bad.py` 和 `starter_good.py` 找到 `convert_temperature`。哪一份写清楚了要传入的温度和单位？
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 [Extra08 — 如何写出好的 Skill](https://github.com/datawhalechina/hello-agents/blob/main/Extra-Chapter/Extra08-如何写出好的Skill.md) 也谈到说明怎么写。你可以比较一下，助手怎么知道什么时候该用某个工具或技能？
> - [OpenAI 的 Function Calling 说明](https://developers.openai.com/api/docs/guides/function-calling) + [工具规格速查表](../../../resources/schema-design-cheatsheet.zh-Hans.md)
> - 更多教材看 [C1 精选 Projects](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md#-精选-projects)


## 为什么这题重要

同样问“摄氏 32 度是华氏几度？”，模型会选哪个工具？工具规格（Schema）也是**模型收到的提示**。用 `starter_bad` 和 `starter_good` 比较两种写法。

1. 读工具说明（`description`）。你能分辨什么时候用 `process_data`、什么时候用 `convert_temperature` 吗？
2. 看必填字段（`required`）有没有列出温度 `value` 和单位 `unit`。再看 `enum` 是否把单位限定为 `celsius` 和 `fahrenheit`。
3. 检查 `value` 的类型。温度要用数字（`number`），写成字符串（`string`）就成了文本。

两个版本都可能选对 `convert_temperature`。再看看 `observation`。`starter_bad.py` 的工具只返回一句文字，`starter_good.py` 的工具才会换算温度。摄氏 32 度应该是华氏 89.6 度。

<a id="怎么跑--两条路径"></a>
## 怎么跑 — 两种版本

<a id="path-a默认本机免费4-个-starter"></a>
### 本地版（默认、免费）

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
pip install -r requirements.txt
python test.py
ollama pull qwen2.5:3b

python starter_bad.py # 先看选了哪个工具
python starter_good.py # 再看传入的温度、单位和换算结果
```

预算：**$0 API 费用**；不包含硬件、内存与电力成本。

<a id="path-banthropic云端比较"></a>
### 云端版（Anthropic、拿来比较）

**预算提醒**　运行一次程序，可以先预留 US$0.05。[Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) 的[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)是每百万个输入 token 1 美元、每百万个输出 token 5 美元。

按照上面的单价，一次请求的费用（美元）约为 `(输入 token 数 × 1 + 输出 token 数 × 5) ÷ 1,000,000`。工具说明和系统提示也算输入。

两个版本各请模型选择 1 次工具。各运行一遍就有 2 次请求，两笔费用加起来，就是这次比较的费用。

C1 第 1–6 题如果只用本地模型，API 费用是 US$0。第 7 题练习连接 MCP 工具，不会调用模型。想知道这一章花了多少钱，可以把各题的云端费用加起来，重试也要算进去。换模型时，记得用新模型的单价。

<small>模型 ID 与标准费率核对 · 2026-12-29 UTC</small>

```powershell
pip install -r requirements.txt
```

根据你使用的终端选择一组。看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

**PowerShell**

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

<details markdown="1">
<summary>macOS／Linux 怎么用 Bash 设置密钥？</summary>

如果用 Mac，可以先输入 `bash` 再按 Enter，切换到 Bash。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

</details>

在同一个窗口运行练习。

```powershell

python starter_bad_anthropic.py
python starter_good_anthropic.py
```

<a id="不花钱验证程序逻辑mock-based"></a>
## 不花钱验证程序逻辑

```powershell
python test.py            # 测本地版 starter_bad + starter_good
python test_anthropic.py  # 测云端版 starter_*_anthropic
```

两个测试都用 `unittest.mock`，不会调用真的 API，费用是 $0。测试会直接检查规格本身：good 版有 `required` 和 `enum`，bad 版没有。

<a id="bad-vs-good-schema-对照"></a>
## 两份工具规格差在哪里

| 比什么 | bad 版 | good 版 |
|---|---|---|
| 说明（`description`） | "Process data." | "Use only to summarize structured JSON table rows. Do not use for temperature conversion." |
| 参数的类型 | 全部是文字（`string`） | 按实际内容用 `number`、`array` |
| 必填字段（`required`） | 没写 | `["value", "unit"]` |
| 可以填的值（`enum`） | 没限制 | `["celsius", "fahrenheit"]` |
| 程序检查完参数后，`convert_temperature` 函数收到什么？ | 只有 `value` | `value` 和 `unit` |

**两个版本都要传 `value` 和 `unit`。** 假设模型只传了 `32`，没说是摄氏还是华氏，两边的程序都会拒绝这次请求。区别在于 `bad` 版没在工具规范里写明这两项必填。就算模型两项都填对了，`bad` 版的程序也只把 `value` 传给换算函数。

如果单位填错，程序会在调用函数前返回 `error`。所以这时看不到 `starter_good.py` 和 `starter_good_anthropic.py` 写在函数里的 `retry_hint`（重试建议）。

<a id="两个-path-的观察重点教学重点"></a>
## 两种版本的观察重点

用 Ollama 试试看。面对同一份工具规格（Schema），不同模型会选同一个工具吗？比较时，保持提示词、工具规格和题目不变，记下每次的选择。

| 看什么 | 怎么记 |
|---|---|
| bad 版选对几次 | 同一题问 5 次，数一数选到 `convert_temperature` 几次 |
| good 版选对几次 | 一样问 5 次 |
| 差多少 | 两个数字相减 |

想在正式产品里用比较便宜的小模型（例如 qwen、mistral）？工具规格更要写清楚，再用同一组题目测过。

## 延伸阅读

更多写法看[工具规格速查表](../../../resources/schema-design-cheatsheet.zh-Hans.md)：用途写清楚、类型正确、标出必填字段、限制可以填的值、错误也写清楚。

## 延伸

- **故意改坏 good 版**：拿掉 `enum`，看 qwen 会不会开始填错单位
- **加第三个工具**：写一个和 `convert_temperature` 很像的工具，看模型怎么选
- **接上练习 5 的错误消息**：看 [`../05-error-handling/`](../05-error-handling/)。规格写清楚，错误也写清楚，才适合正式上线
