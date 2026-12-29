<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 5：工具超时了，怎么办？

对应 [C1 — 工具使用与第一个 Agent Loop](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md) 练习 5。
> 🎓 在项目最外层打开终端，先[激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3)，再输入 `cd examples/stage-3/05-error-handling`。按下面的命令装好依赖包，先运行离线测试。只改一个地方，再重新运行测试。文件不需要重命名，也不需要重写整份代码。想看模型怎么回答，再启动本地模型。[怎么用这份教材](../../../docs/HOW_TO_USE.zh-Hans.md)

> 📚 **先找第一次查天气的结果。** 读读 `error` 和 `retry_hint`，再看助手下一步做了什么。
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **Extra09** 记录了作者遇到的问题。例如，工具连续失败时，可以暂时停用，以免助手一直重试。
> - [规则 5 结构化错误返回](../../../resources/schema-design-cheatsheet.zh-Hans.md)（本项目的速查表）
> - 更多教材看 [C1 精选 Projects](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md#-精选-projects)


## 为什么这题重要

查天气时连接超时，助手会怎么做？这题让 `fetch_weather(city)` 第一次返回**错误信息和重试建议**（`{"error": "network timeout", "retry_hint": "try again in 1s"}`），第二次才成功。观察 ReAct 循环把消息交给模型后，模型会重试、改问法，还是停止。

**这题把预期的工具错误放进字典（dict）返回**，让模型看得到原因。直接抛出异常（raise）却没有处理，程序就会中断。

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

**预算提醒**　运行一次程序，可以先预留 US$0.10。[Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) 的[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)是每百万个输入 token 1 美元、每百万个输出 token 5 美元。

按照上面的单价，一次请求的费用（美元）约为 `(输入 token 数 × 1 + 输出 token 数 × 5) ÷ 1,000,000`。工具说明和系统提示也算输入。

这道题故意让天气工具第一次查询失败。程序会把错误交给模型，请它决定下一步。每轮调用模型 1 次，默认最多运行 5 轮。估算本次费用时，也要算上处理错误的那一轮。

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

预期看到（本地版，模型按建议重试了时）。程序显示繁体字：

```
❓ 问题：Will it rain in Taipei today?（using Ollama qwen2.5:3b）
------------------------------------------------------------
[step 0] tool: fetch_weather({'city': 'Taipei'}) → {'error': 'network timeout', 'retry_hint': 'try again in 1s'}
[step 1] tool: fetch_weather({'city': 'Taipei'}) → {'city': 'Taipei', 'forecast': 'rain', 'temperature_c': 24}
------------------------------------------------------------
✅ 最终答案：It will rain in Taipei today (24°C).
✅ 练习 5 通过 — 你已用本机 qwen2.5:3b 看见 tool error 在 ReAct loop 里是 data 不是 exception、$0/run
```

<a id="不花钱验证程序逻辑mock-based"></a>
## 不花钱验证程序逻辑

```powershell
python test.py            # 测本地版 starter.py
python test_anthropic.py  # 测云端版 starter_anthropic.py
```

两个测试都用 `unittest.mock`，不会调用真的 API，费用是 $0。

## 设计提醒

错误也要写清楚，模型才知道下一步怎么做：

| 不清楚的写法 | 清楚的写法 |
|---|---|
| `raise Exception("failed")` | `return {"error": "network timeout", "retry_hint": "try again in 1s"}` |
| `return "failed"` | `return {"error": "...", "category": "transient", "retry_hint": "..."}` |
| 失败就一直重试 | `max_iter` 限制总轮数，再限制同一个工具最多重试几次 |

只回 `"failed"`，模型不知道该重试还是放弃。加上错误类型和 `retry_hint`，它才能判断。重试次数也要设上限，不然助手会一直卡在坏掉的工具前面。

<a id="两个-path-观察重点"></a>
## 两种版本的观察重点

**模型收到 `retry_hint` 后做了什么？** 用相同的提示词、错误信息和测试题，记录它是照建议重试、忽略提示，还是直接停止。C4 会说明如何用这些评测结果挑选上线的模型。

| 看什么 | 怎么试 |
|---|---|
| 会不会按 `retry_hint` 重试 | 直接跑一次，看第一次失败后有没有再查 |
| 一直失败时会不会停 | 把 `starter.py` 最下面的 `[True, False]` 改成五个 `True`，看它会老实说查不到，还是编一个天气 |
| 分不分得出两种错误 | 先改回 `[True, False]`，再把 `network timeout` 改成 `permission denied`，去掉 `retry_hint`，看它还会不会重试 |

比较前两次运行的 `tool:` 记录。哪一次真的查到了 `temperature_c`？如果只看到错误，助手能根据什么报出气温？

## 想看更聪明的答案？

默认用固定的型号 `claude-haiku-4-5-20251001`。想比较 Sonnet 时：

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

或在本地版换大一点的模型：

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
```

`MODEL` 会一直留在这个终端。想换回默认，执行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="qwen2.5:7b"` 设置，用 `unset MODEL` 换回默认。

## 延伸

- **限制重试次数**：在循环里加 `error_count`，失败超过几次就放弃
- **加上断路器（circuit breaker）。** 查天气接连失败，就暂停一会儿。如果每个人都立刻重试，天气服务会收到更多请求，更难恢复。
- **把错误分成两种**：暂时的（429 请求太多、连接失败）等一下再试；不会自己好的（401 没有权限、400 请求写错）就别重试
- **正式上线要更完整**：看 [`../../stage-1/05-error-handling/`](../../stage-1/05-error-handling/)。每次重试多等一会儿，再加一点随机时间，避免大家同时重试
