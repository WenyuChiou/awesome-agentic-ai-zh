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

在项目的 `examples/stage-7/04-sdk-advanced` 文件夹打开 PowerShell，直接复制。macOS／Linux 用[另一组指令](#macos-linux)。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

看到两份 `🎉`，代表 streaming、空回复和 cache_control 的离线合约都通过。

<details markdown="1">
<summary>本地版：用 Ollama 看 Streaming</summary>

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
ollama pull qwen3.5:4b
.\.venv\Scripts\python.exe starter.py
```

Ollama 不收模型 API 费，但硬件、电力与时间仍有成本。记下你自己的第一段文字时间和总时间；模型、电脑、Prompt 与当下负载都会影响结果。

</details>

<details markdown="1">
<summary>云端版：用 Anthropic 看 Streaming 与 Prompt caching</summary>

```powershell
$env:ANTHROPIC_API_KEY = "粘贴你的密钥"
.\.venv\Scripts\python.exe starter_anthropic.py
```

程序默认用 `claude-haiku-4-5-20251001`。Haiku 4.5 的一般 input/output 单价是 `$1 / 1M` 与 `$5 / 1M` tokens。5 分钟 cache write 为一般 input 的 1.25 倍，cache read 为 0.1 倍：

```text
估算费用 =
  normal_input_tokens × $1 / 1M
  + cache_creation_input_tokens × $1.25 / 1M
  + cache_read_input_tokens × $0.10 / 1M
  + output_tokens × $5 / 1M
```

先在供应商 Console 设置 `$1` spend limit。实际是否创建或读到 cache，以 usage 字段为准，不以“第二次调用”猜测。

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

想比较 Claude，再执行这两行，会按用量计费。

```bash
export ANTHROPIC_API_KEY="粘贴你的密钥"
./.venv/bin/python starter_anthropic.py
```

</details>

## 四个重要词

- **Chunk**：stream 里一次到达的一小段文字，不一定刚好是一个 token。
- **First-token latency**：从发送请求到第一段可显示文字的时间。
- **Total latency**：整份回答完成的时间。
- **Cache breakpoint**：告诉 API“前面这段可以重用”的位置。

这个示例使用 Haiku 4.5。官方最低可缓存长度是 **4,096 tokens**，所以程序故意创建远长于门槛的重复参考文字。程序仍不会宣称一定命中，而是显示：

- `cache_creation_input_tokens > 0`：供应商 usage 显示已创建 cache。
- `cache_read_input_tokens > 0`：供应商回报读到 cache。
- 两者都是 0：没有观察到创建或命中，请检查长度、前缀是否完全相同与 TTL。

## 只改一件事

把第二次问题改掉，但保持 `big_system` 完全相同。再看第二次 usage 是否出现 `cache_read_input_tokens`。

## 成功检查

- [ ] Streaming 时会逐段印字，不会把 `None` 当文字。
- [ ] 整条 stream 没有文字时会失败。
- [ ] Cache 示例内容明显跨过 4,096-token 门槛。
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
- ⭐⭐⭐⭐⭐ [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents)：需要章节式背景时使用。

完整清单见 [C4 精选 Projects](../../../stages/07-multi-agent-production.zh-Hans.md#-精选-projects)。

<small>模型、价格、依赖包、cache 条件与链接核查：2026-08-28 UTC。</small>
