<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 3：自己写循环，查完再算（ReAct）

对应 [C1 — 工具使用与第一个 Agent Loop](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md) 练习 3。
> 🎓 在项目最外层打开终端，先[激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3)，再输入 `cd examples/stage-3/03-react-from-scratch`。按下面的命令装好依赖包，先运行离线测试。只改一个地方，再重新运行测试。文件不需要重命名，也不需要重写整份代码。想看模型怎么回答，再启动本地模型。[怎么用这份教材](../../../docs/HOW_TO_USE.zh-Hans.md)

> 📚 **第一次读程序，先找三个地方。** 助手怎么请求使用工具？程序怎么把结果交回去？循环什么时候会停？
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **4.2 节** 介绍 ReAct。你可以对照 [`learn_version` 分支](https://github.com/jjyaoao/HelloAgents/tree/learn_version) 的代码，看看助手怎么根据工具的结果决定下一步。
> - [ReAct 原论文](https://arxiv.org/abs/2210.03629)（Yao et al. 2022 第 3 节） + [ai-agents-from-scratch](https://github.com/pguso/ai-agents-from-scratch)（用本地模型从零做起）
> - 更多教材看 [C1 精选 Projects](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md#-精选-projects)


## 为什么从零写

**ReAct**（Reasoning + Acting）让助手一边判断、一边行动。每做完一步，先看结果，再决定下一步。

```
while not done:
    thought = 模型看完到目前为止的对话，说出下一步要做什么
    action = 模型请求用一个工具
    observation = 工具的结果，交回给模型
```

C3 会用到的框架（LangGraph、CrewAI）把这个循环包起来了。**自己写过一次**，才知道：

- 为什么 `messages` 这份对话记录越来越长
- 工具结果怎么靠编号对回原本的请求（本地版叫 `tool_call_id`，云端版叫 `tool_use_id`）
- 模型怎么表示“还要用工具”或“答完了”（本地版看 `finish_reason`，云端版看 `stop_reason`）
- 为什么一定要设 `max_iter` 这个次数上限

先在 `react_loop` 里找到 `max_iter`，看看用完最后一次机会时，程序会返回什么。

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

按照上面的单价，一次请求的费用（美元）约为 `(输入 token 数 × 1 + 输出 token 数 × 5) ÷ 1,000,000`。工具说明和系统提示也算输入。

直接运行示例时，程序每轮调用模型 1 次，最多运行 5 轮。实际运行了几轮，就把这几次请求的费用加起来。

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
python starter_anthropic.py
```

预期看到（本地版）。程序显示繁体字，模型每次用的句子也可能不同：

```
❓ 问题：'台北人口' 除以 '纽约人口'、答案保留 4 位小数。（using Ollama qwen2.5:3b）
------------------------------------------------------------
[step 0] assistant: 我先查台北人口...
           tool: lookup_fact({'query': '台北人口'}) → 2602000
[step 1] assistant: 接着查纽约人口...
           tool: lookup_fact({'query': '纽约人口'}) → 8336000
[step 2] assistant: 计算比例...
           tool: calculator({'expression': '2602000 / 8336000'}) → 0.3121...
[step 3] assistant: 答案是 0.3121...
------------------------------------------------------------
✅ 最终答案：台北人口除以纽约人口约 0.3121
   共 4 轮
✅ 练习 3 通过 — 你已用本机 qwen2.5:3b 跑通 ReAct + tool use、$0/run
```

## 不花钱验证程序逻辑

```powershell
python test.py            # 测本地版 starter.py
python test_anthropic.py  # 测云端版 starter_anthropic.py
```

两个测试都用 `unittest.mock`，不会调用真的 API，费用是 $0。本地版的响应是 OpenAI 兼容格式，云端版是 Anthropic 的 content blocks。

`test.py` 不会连上 Ollama。它用 `unittest.mock.MagicMock` 换掉连接的那一段，拿写好的回复检查你的循环。运行 `test.py` 会看到：

```
✅ test_calculator_basic
✅ test_calculator_rejects_unsafe_expressions
✅ test_lookup_fact
✅ test_react_loop_single_tool_call
✅ test_react_loop_multi_step
✅ test_react_loop_respects_max_iter

🎉 all pass — 本地版 ReAct loop 逻辑正确
```

<a id="程序结构走查"></a>
## 程序怎么把查到的人口交给下一步？

打开 `starter.py`，找出台北的示例人口 `2602000`。`lookup_fact` 查到这个数字后，`react_loop` 会把它放进对话记录 `messages`。等两地的人口都查到了，模型就能请 `calculator` 算 `2602000 / 8336000`。

| 段 | 在做什么 |
|---|---|
| `tool_calculator` | 计算器。只收数字和 `+ - * /`，不用 `eval` |
| `tool_lookup_fact` | 假的数据库，不用联网 |
| `TOOLS_SPEC` | 给模型看的工具说明 |
| `TOOL_IMPL` | 工具名称对应到哪个函数 |
| `TOOL_FIELDS` | 每个工具只收哪个字段 |
| `execute_tool` | 先检查名称和参数，通过才执行 |
| `react_loop` | 把工具结果交回模型，让它决定要继续查询、计算，还是回答 |

本地版运行时设置了 `max_iter=5`。跑完 5 轮还没得到答案，程序就会停下来并显示警告。

## 常见坑

1. **忘记把模型的回答加进 `messages`**：下一轮模型看不到自己刚才请了什么，就会一直重复同一步
2. **工具结果没带编号**（`tool_call_id`，云端版是 `tool_use_id`）：模型不知道这个结果是回答哪一次请求
3. **`while True` 没设 `max_iter`**：工具结果写得不清楚，模型可能一直调用，所以一定要设上限
4. **把模型写的算式直接交给 `eval`**：`eval` 什么代码都会运行，别人可能借此控制你的电脑（远程代码执行，RCE）。只拦几个字符不够，`ast.literal_eval` 也不是用来算数的。这里的 `calculator` 只放行加减乘除，还限制算式长度、括号层数、步骤数和数字大小

## 想看更聪明的答案？

默认用固定的型号 `claude-haiku-4-5-20251001`。想比较 Sonnet 时：

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

或在 `starter_anthropic.py` 改 `MODEL = ...` 那行。

`MODEL` 会一直留在这个终端。想换回默认，执行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="claude-sonnet-5"` 设置，用 `unset MODEL` 换回默认。

## 延伸

- **多加几个工具**：在 `TOOLS_SPEC`、`TOOL_IMPL` 和 `TOOL_FIELDS` 各补一条
- **边跑边显示（streaming）**：把 `client.messages.create(...)` 换成 `with client.messages.stream(...) as s:`，模型写到哪，屏幕就显示到哪
- **重复的内容先存起来（Prompt Caching）**：在 `system=` 或 `tools=` 加上 `cache_control={"type":"ephemeral"}`。重复送出的内容会比较便宜，token 数不会变少。Haiku 4.5 要 4,096 tokens 以上才会生效，这题的提示太短。做法看 [C4 的示例](../../stage-7/04-sdk-advanced/README.zh-Hans.md)
- **试用 [LangGraph](https://langchain-ai.github.io/langgraph/) 或 [Pydantic AI](https://ai.pydantic.dev/)**，看看框架会帮你处理循环里的哪些步骤。
