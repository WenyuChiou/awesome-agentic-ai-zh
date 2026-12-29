<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 2：三个工具，选对一个

对应 [C1 — 工具使用与第一个 Agent Loop](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md) 练习 2。
> 🎓 在项目最外层打开终端，先[激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3)，再输入 `cd examples/stage-3/02-multi-tool-selection`。按下面的命令装好依赖包，先运行离线测试。只改一个地方，再重新运行测试。文件不需要重命名，也不需要重写整份代码。想看模型怎么回答，再启动本地模型。[怎么用这份教材](../../../docs/HOW_TO_USE.zh-Hans.md)

> 📚 **先看助手怎么选工具。** 找出三个工具的说明。哪一句让你知道该用 `calculator` 算这道题？
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **7.5 节** 介绍工具系统。想知道助手怎么从多个工具里选一个，可以从这里看起。
> - [Anthropic Tool Use Cookbook](https://github.com/anthropics/claude-cookbooks/tree/main/tool_use)（从一个工具、多个工具到同时调用，都有可以运行的 notebook）
> - 更多教材看 [C1 精选 Projects](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md#-精选-projects)


## 为什么这题重要

两个版本都先问“(19 × 42) − 8 等于多少？”模型有三个工具可选。它可以搜索（`web_search`）、计算（`calculator`）或查日历（`calendar_lookup`）。先看 `tool` 是不是 `calculator`，再看 `observation` 里的答案是不是 `790`。

<a id="怎么跑--两条路径"></a>
## 怎么跑 — 两种版本

<a id="path-a默认本机免费"></a>
### 本地版（默认、免费）

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
pip install -r requirements.txt
python test.py
ollama pull qwen2.5:3b
python starter.py
```

预算：**$0 API 费用**；不包含硬件、内存与电力成本。

<a id="path-banthropic云端比较"></a>
### 云端版（Anthropic、拿来比较）

**预算提醒**　运行一次程序，可以先预留 US$0.05。[Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) 的[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)是每百万个输入 token 1 美元、每百万个输出 token 5 美元。

估算一次请求的费用（美元），可以用 `(输入 token 数 × 1 + 输出 token 数 × 5) ÷ 1,000,000`。工具说明和系统提示也算输入。程序可能发送多次请求，总费用是这几次的总和。换模型时，单价也要跟着换。

<small>模型 ID 与标准费率核对 · 2026-12-29 UTC</small>

```powershell
pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "your-key"
python starter_anthropic.py
```

macOS／Linux 把第二行换成 `export ANTHROPIC_API_KEY="your-key"`。

预期看到（本地版）。程序显示繁体字：

```
❓ 问题：What is (19 * 42) - 8? Use the best available tool.（using Ollama qwen2.5:3b）
   tool: calculator
   tool_input: {'expression': '(19 * 42) - 8'}
   observation: 790
✅ 练习 2 通过 — 你已用本机 qwen2.5:3b 跑通 multi-tool selection、$0/run
```

换成“明天有会议吗？”会选哪个工具？先看 `test.py` 里的 `test_llm_selects_calendar`。这个测试模拟模型选了 `calendar_lookup`，查的是示例日程。想换题目，可以改 `starter.py` 或 `starter_anthropic.py`。文件末尾的 `assert` 也要跟着改。这道题要检查的是 `calendar_lookup`，原来的算式才用 `calculator`。

<a id="不花钱验证程序逻辑mock-based"></a>
## 不花钱验证程序逻辑

```powershell
python test.py            # 测本地版 starter.py
python test_anthropic.py  # 测云端版 starter_anthropic.py
```

两个测试都用 `unittest.mock`，不会调用真的 API，费用是 $0。本地版的响应是 OpenAI 兼容格式，云端版是 Anthropic 的 content blocks。

<a id="两条-path-的-sdk-差异"></a>
## 两种版本的 SDK 差异

只有三个地方不一样：

| 部分 | 云端版（Anthropic） | 本地版（OpenAI-compat / Ollama） |
|---|---|---|
| 工具规格怎么包 | `tools=[{name, description, input_schema}, ...]` | `tools=[{"type": "function", "function": {name, description, parameters}}, ...]` |
| 从哪里读到工具调用 | `resp.content[i].type == "tool_use"` | `resp.choices[0].message.tool_calls[i]` |
| 参数的格式 | `call.input` 已经是字典（dict） | `call.function.arguments` 是 JSON 字符串，要先用 `json.loads(...)` 解开 |

**比较模型时**，请使用相同的提示词、工具规格和测试题。记录各模型选对工具的比例，也看看它们容易在哪些题目选错。

## 容易踩坑

工具一多，最常出错的是说明（`description`）。它要告诉模型**什么时候该用这个工具**，不是只介绍工具是什么：

- `calendar_lookup` 只写“日历”，模型可能改用 `web_search`。写成“查某一天有什么行程”就清楚了
- `web_search` 查外面的、最近的、不确定的事；`calculator` 只算算式。分工写得越清楚，模型越不容易选错
- 同一份说明，不同模型的反应可能不一样。先别猜哪个比较准，用同一组题目测一次

## 想看更聪明的答案？

默认用固定的型号 `claude-haiku-4-5-20251001`。想比较 Sonnet 时：

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

本地版可以换成 `qwen2.5:7b`。换完用同一组题目再测一次：

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
```

`MODEL` 会一直留在这个终端。想换回默认，执行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="qwen2.5:7b"` 设置，用 `unset MODEL` 换回默认。

## 延伸

- **多加几个工具**：在 `TOOLS_SPEC`、`TOOL_IMPL` 和 `TOOL_FIELDS` 各补一条
- **改成做一步、看一步（ReAct）**：把“只问模型一次”改成循环，看 [`../03-react-from-scratch/`](../03-react-from-scratch/)
- **工具规格怎么写**：看 [`../06-schema-design/`](../06-schema-design/)，比较写得清楚和不清楚时，模型选对几次
