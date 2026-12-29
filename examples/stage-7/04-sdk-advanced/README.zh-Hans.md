<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 进阶选修：一边显示答案，一边确认 Cache

**流式输出**（Streaming）让你在回答写完前就能读到前几个字。**提示词缓存**（Prompt caching）则让模型服务有机会复用先前处理过的相同开头，例如一大段重复的指令。

对应 [C4 — Agent 上线工程：可测、可看、可停、可恢复](../../../stages/07-multi-agent-production.zh-Hans.md) 选修 B。Streaming 与 Cache 是体验／成本技巧，不取代 Approval、Checkpoint 或 Recovery。

## 🎯 学习目标

- 量自己的 first-token latency 与 total latency，不照抄固定秒数。
- 正确略过空 chunk，并在整条 stream 都空白时报错。
- 用 `cache_creation_input_tokens` 与 `cache_read_input_tokens` 判断实际结果。

## 先跑不花模型费的测试

第一行用 `uv` 为这道题创建独立的 Python 3.11 环境。如果还没装过 `uv`，先按[环境准备](../../../resources/setup-guide.zh-Hans.md#install-python)里的步骤安装，重新打开终端后运行 `uv --version`，看看有没有显示版本号。

在 `examples/stage-7/04-sdk-advanced` 文件夹打开 PowerShell。接着依次运行以下命令。macOS／Linux 请用[另一组命令](#macos-linux)。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

看到两份 `🎉`，说明程序能处理模拟的流式输出和空白回复，也把 `cache_control` 放进了请求。测试没有调用云端模型，无法证明缓存是否命中。

**C4 的费用**　在本地做这道题或做完全部六道题，模型 API 费用都是 **$0**。如果也试了云端版，这一章的费用就是每次调用的费用总和，重复运行的也算。

<details markdown="1">
<summary>本地版｜看看 Ollama 如何分段回复</summary>

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
ollama pull qwen3.5:4b
.\.venv\Scripts\python.exe starter.py
```

本地版会逐段打印文字，最后的 `Total` 是整段回答花的时间。想测量等到第一段文字的时间，可以看 `starter.py` 里的 `stream_to_string()`。它会返回 `first_token_ms` 和 `total_latency_ms`，默认界面只显示总秒数。Ollama 不收模型 API 费，硬件、电力和时间仍有成本。

</details>

<details markdown="1">
<summary>云端版｜看 Anthropic 如何分段回复，再检查缓存</summary>

运行一次会先发出一个流式请求，再发出两个缓存示例请求，三次都按用量计费。

这道题默认用 `claude-haiku-4-5-20251001`。按[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)，每百万个输入 token 收 1 美元，每百万个输出 token 收 5 美元。

写入 5 分钟缓存时，每百万个 token 收 1.25 美元。读取缓存时，每百万个收 0.10 美元。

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
估算费用 =
  normal_input_tokens × $1 / 1M
  + cache_creation_input_tokens × $1.25 / 1M
  + cache_read_input_tokens × $0.10 / 1M
  + output_tokens × $5 / 1M
```

想知道第二次有没有读到缓存，可以看 `Call 2` 的 `cache_read` 是否大于 0。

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

## 四个重要词

- **Chunk**：stream 里一次到达的一小段文字，不一定刚好是一个 token。
- **First-token latency**：从发送请求到第一段可显示文字的时间。
- **Total latency**：整份回答完成的时间。
- **Cache breakpoint**：告诉 API“前面这段可以重用”的位置。

云端示例使用 Haiku 4.5，缓存门槛是 **4,096 tokens**。程序特意重复同一段参考文字，保证开头足够长。屏幕显示的单词数和 token 数是两种单位。要知道有没有用到缓存，请看下面两个用量字段。

- 屏幕上的 `cache_create` 对应 `cache_creation_input_tokens`。大于 0 就表示创建了缓存。
- 屏幕上的 `cache_read` 对应 `cache_read_input_tokens`，大于 0 表示读到了缓存。
- 两者都是 0 时，这次没有看到创建或读取的记录。可以再检查开头的长度、内容是否相同，以及缓存是否已过期。

## 只改一件事

云端版已经替你换好问题了。`starter_anthropic.py` 第一次问 `2+2`，第二次问 `3+3`，两次共用同一段 `big_system`。直接比较 `Call 1` 和 `Call 2` 的 `cache_read`，第二次读到缓存了吗？看同一次运行的结果就够了，不用改程序或再付费重跑。

## 成功检查

- [ ] Streaming 时会逐段印字，不会把 `None` 当文字。
- [ ] 整条 stream 没有文字时会失败。
- [ ] 我知道云端示例为什么要准备长达 4,096 个 token 以上的相同开头。
- [ ] 你只根据 usage 说“创建／命中／未观察到”。

<details markdown="1">
<summary>何时值得 Cache、常见问题</summary>

适合：相同的长 system prompt、tool schema 或参考文件会在短时间内重复使用。

不适合：前缀每次都变、内容太短，或下一次调用通常超过 cache TTL。

常见问题：

- `cache_control` 放错段落：把 breakpoint 放在稳定前缀的结尾。
- 第二次改了前缀：空格、工具顺序或模型改变，都可能让它成为不同 cache。
- 只看理论折扣：同时把 write premium、read tokens、未命中与 output tokens 算进去。
- Streaming 中途断线：正式 UI 要标示未完成，不能把半份答案当成功。

</details>

## 📚 必读与学习资源

- ⭐⭐⭐⭐⭐ [Anthropic Prompt caching 官方文档](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)：最低长度、TTL、breakpoint 与 usage 字段的权威来源。
- ⭐⭐⭐⭐⭐ [Anthropic Pricing](https://platform.claude.com/docs/en/about-claude/pricing)：用当期单价重算，不保存旧的固定账单。
- ⭐⭐⭐⭐ [Anthropic Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing)：非即时大量工作可再研究 batch。
- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **7.4 节** 也演示了流式回复。你可以对照这道题，看看程序怎么把一小段一小段的文字拼成完整的回答。

完整清单见 [C4 精选 Projects](../../../stages/07-multi-agent-production.zh-Hans.md#-精选-projects)。

<small>依赖包、cache 条件与链接核查：2026-08-28 UTC。</small>
