<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 核心练习：看见 Agent 里面发生什么

**Observability（可观测性）** 像帮 Agent 装仪表板：它慢了、错了或花太多 token 时，你知道是哪一步。

对应 [C4 — Agent 上线工程：可测、可看、可停、可恢复](../../../stages/07-multi-agent-production.zh-Hans.md) 核心练习 2。

## 🎯 学习目标

- 认识 **Request ID、Span、Latency、Usage、Error** 五个核心信号。
- 用同一个 request ID 串起一次工作里的多个步骤。
- 看懂用量（`usage`）从哪里来，以及为什么本地版显示 `0` 时还不能断定没用到 token。

## 先跑不花模型费的测试

第一行用 `uv` 为这道题创建独立的 Python 3.11 环境。如果还没装过 `uv`，先按[环境准备](../../../resources/setup-guide.zh-Hans.md#install-python)里的步骤安装，重新打开终端后运行 `uv --version`，看看有没有显示版本号。

在 `examples/stage-7/03-observability` 文件夹打开 PowerShell。接着依次运行以下命令。macOS／Linux 请用[另一组命令](#macos-linux)。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

两份测试都出现 `🎉`，说明模拟的成功和失败案例通过了。测试会检查步骤、耗时、错误和用量的记录方式。如果想知道自己的模型会返回哪些用量信息，可以接着运行本地版。

**C4 的费用**　在本地做这道题或做完全部六道题，模型 API 费用都是 **$0**。如果也试了云端版，这一章的费用就是每次调用的费用总和，重复运行的也算。

<details markdown="1">
<summary>本地版｜看看 Ollama 回答问题时留下哪些记录</summary>

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
ollama pull qwen3.5:4b
.\.venv\Scripts\python.exe starter.py
```

看 `Trace summary` 里的 `input_tokens` 和 `output_tokens`。两个数字都从 `0` 开始，收到 `usage` 才会累加。**看到 `0`，也可能是 Ollama 没有返回用量。** 只看摘要分不出来，所以不能用这个数字估算费用。

Ollama 不收模型 API 费，硬件、电力和时间仍有成本。

</details>

<details markdown="1">
<summary>云端版｜看看 Anthropic 返回的用量</summary>

程序会请模型算一次 2 + 2，再把回复中的用量（`usage`）记录下来。看屏幕上的 `trace`，就能知道这次输入和输出各用了多少个 token。

这道题默认用 `claude-haiku-4-5-20251001`。按[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)，每百万个输入 token 收 1 美元，每百万个输出 token 收 5 美元。

如果这个账号只用来练习，建议先设置较低的[每月支出上限](https://platform.claude.com/docs/en/api/rate-limits)。例如账号允许的话，可以先设为 1 美元。如果用的是共享账号，建议先和管理员确认预算，以免调整上限影响其他人。

<small>模型与费率核查 · 2026-12-29 UTC</small>

**PowerShell** 看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe starter_anthropic.py
```

```text
估算费用 = (input_tokens × $1 / 1M) + (output_tokens × $5 / 1M)
```

</details>

<a id="macos-linux"></a>
<details markdown="1">
<summary>macOS／Linux 指令</summary>

先跑测试，再用 Ollama 试一次。本地版不花模型费。

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
./.venv/bin/python test_anthropic.py
ollama pull qwen3.5:4b
./.venv/bin/python starter.py
```

想换成 Claude 试试，可以接着用下面的命令。这一步会按用量计费，费率见上面的云端版说明。

**Bash** 如果用 Mac，可以先输入 `bash` 再按 Enter，切换到 Bash。 看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python starter_anthropic.py
```

</details>

## 五个重要词

- **Request ID**：一次请求的识别码，像包裹追踪号码。
- **Span**：请求里的一小步，例如 search 或 llm_call。
- **Latency**：这一步花了多久。
- **Usage** 是模型服务返回的输入和输出 token 数。本地摘要里的 `0` 也可能是初始值。
- **Error**：失败的步骤与安全的错误类别，例如 `ValueError`；记完仍要把 exception 往上抛。原始 exception 信息可能含有 secret，不能写进 log。

```text
request_id
├─ span: search      → latency
└─ span: llm_call    → latency + usage + error
```

这份 starter 用小型 `TraceContext` 教原理。正式环境通常使用 OpenTelemetry，再把数据送到观测平台。

## 只改一件事

在 `starter.py` 里找到 `trace_span(ctx, "search")`。把 `search` 改成 `retrieve_context`，再运行一次本地版。看看两行 `span=` 记录。`retrieve_context` 和 `llm_call` 前面的请求编号一样吗？摘要里的 `span_count` 应该是 `2`。

## 成功检查

- [ ] 一次请求只有一个 request ID。
- [ ] 每个步骤都有名称与 latency。
- [ ] 空模型回复会留下 error，再抛出异常。
- [ ] Log 不包含 API key、完整 Prompt 或原始 exception 信息。

<details markdown="1">
<summary>常见问题与上线前的准备</summary>

正式服务至少要能回答：哪一步慢、哪一种错误最多、一次用了多少 token，以及哪个版本开始变差。

常见问题：

- 只记整体时间：看不出 search 还是模型慢。
- 吞掉 exception：外层误以为成功。应该“记录后再 raise”。
- 把 Prompt 或原始 exception 信息全写入 log：可能泄漏个人信息、文件或 secret。先记录安全的错误类别，再做 redaction 与访问控制。
- 记录留得越多，存储费用和隐私风险也越高。可以先决定哪些请求要留记录（sampling）、保留多久（retention），以及到期后怎么删除。
- 自行换算 token 却标成 provider usage：估算与供应商字段要分开命名。

</details>

## 📚 必读与学习资源

- ⭐⭐⭐⭐⭐ [Langfuse](https://github.com/langfuse/langfuse)：开源 traces、evals 与 prompt 管理。
- ⭐⭐⭐⭐ [Arize Phoenix](https://github.com/Arize-ai/phoenix)：OpenTelemetry 导向的观测工具；Elastic License 2.0（ELv2）限制对外提供托管服务。
- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **12.2 节** 介绍怎么评估工具调用。以后如果给助手加上工具，还可以记下它选了哪个工具、传了哪些参数。
- ⭐⭐⭐⭐ [LangSmith](https://smith.langchain.com/)：适合 LangChain／LangGraph 生态。
- ⭐⭐⭐⭐ [Helicone](https://www.helicone.ai/)：可用 proxy 方式收集 LLM 请求数据。
- ⭐⭐⭐⭐ [Datadog LLM Observability](https://www.datadoghq.com/product/llm-observability/)：适合已使用 Datadog APM 的团队。
- ⭐⭐⭐⭐ [Anthropic Console](https://console.anthropic.com/)：查看 Claude API usage 与账务数据。

完整清单见 [C4 精选 Projects](../../../stages/07-multi-agent-production.zh-Hans.md#-精选-projects)。

<small>依赖包与链接核查：2026-08-28 UTC。</small>
