<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 1：让模型用工具查天气

对应 [C1 — 工具使用与第一个 Agent Loop](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md) 练习 1。

这题只做一件事：模型说“请调用 `get_weather`”，你的 Python 程序检查参数、执行工具，再把结果交回模型。跑完后，你会亲眼看到：

`问题 → Tool Call → 程序检查并执行 → Tool Result → 最后回答`

**Tool Call** 是模型提出的工具请求。**Tool Result** 是你的程序执行后交回去的结果。模型提出请求，不代表它有权直接执行程序。

## 第一个动作

在项目最外层（包含 `stages` 和 `examples` 的文件夹）打开终端。新开的窗口要先[激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3)。粘贴这三行，先用模拟的天气数据跑一次测试。

```powershell
cd examples/stage-3/01-function-calling
python -m pip install -r requirements.txt
python test.py
```

看到 `all pass` 就表示测试通过。接下来选择本机或云端，在同一个窗口继续。

<a id="path-aollama本机api-费用-0"></a>
## 本地版：Ollama（API 费用 `$0`）

先打开 Ollama。如果它已经在运行，直接跳到下一段命令。

需要手动启动时，**另开一个终端**运行 `ollama serve`。让那个窗口保持打开。回到刚才跑测试的窗口，下载模型并运行示例。

```powershell
ollama pull qwen2.5:3b
python starter.py
```

天气工具固定返回 26°C，方便你核对结果。最后看到 `C1 Exercise 1 Ollama check passed`，就表示模型这次让程序调用了天气工具。

本地版使用 OpenAI Python SDK 连接到 `http://localhost:11434/v1`，数据不会发送到 OpenAI 云端。

<a id="path-banthropic需要-api-key"></a>
## 云端版：Anthropic（需要 API key）

在刚才跑测试的窗口粘贴命令。如果你直接跳到了这里，先完成上面的“第一个动作”。

程序默认使用 `claude-haiku-4-5-20251001`，这个名称指定了模型版本。云端版也用模拟的天气数据，固定返回 26°C。

**预算提醒**　运行一次程序，可以先预留 US$0.05。[Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) 的[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)是每百万个输入 token 1 美元、每百万个输出 token 5 美元。

按照上面的单价，一次请求的费用（美元）约为 `(输入 token 数 × 1 + 输出 token 数 × 5) ÷ 1,000,000`。工具说明和系统提示也算输入。

这道题顺利跑完，程序会调用模型 2 次。第一次请它选择工具、填入城市。查到气温后，第二次请它写出回答。可以把两次的费用加起来，例如 `US$0.001 + US$0.002 = US$0.003`。

C1 第 1–6 题如果只用本地模型，API 费用是 US$0。第 7 题练习连接 MCP 工具，不会调用模型。想知道这一章花了多少钱，可以把各题的云端费用加起来，重试也要算进去。换模型时，记得用新模型的单价。

<small>模型 ID 与标准费率核对 · 2026-12-29 UTC</small>

**PowerShell** 看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
python starter_anthropic.py
```

<details markdown="1">
<summary>macOS/Linux 命令</summary>

**Bash** 如果用 Mac，可以先输入 `bash` 再按 Enter，切换到 Bash。 看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
python starter_anthropic.py
```

</details>

## 不花钱的自我检查

这两个测试使用假的模型响应，不连接 Ollama，也不调用 Anthropic API：

```powershell
python test.py
python test_anthropic.py
```

你应该看到两次 `all pass`。测试也会故意送入坏 JSON、多余字段与不存在的工具，确认程序会先挡下它们。

## 你正在保护什么

- **Allowlist**：只有 `get_weather` 可以执行；模型乱说别的工具名称也不行。
- **参数验证**　两个版本都要填城市名称（`city`）。留空或多填一个字段，都会收到错误提示。本地版还要填 `unit`，值只能是 `celsius`。云端版只接收 `city`。
- **结果配对**：每个结果都带回原本的 `tool_call_id` 或 `tool_use_id`。
- **错误标记**：云端版失败时会加上 `is_error: true`，让模型知道这不是正常结果。

## 完成条件

- [ ] 本地版或云端版至少成功运行一次。
- [ ] 两个离线测试都显示 `all pass`。
- [ ] 你能用自己的话说出“模型只提出请求，程序才真正执行”。
- [ ] 你能指出程序在哪里检查工具名称与参数。

## 官方参考

- [OpenAI Function Calling](https://developers.openai.com/api/docs/guides/function-calling)
- [Anthropic：How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
- [Anthropic：Handle tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)
- [Ollama OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility)

文档与 SDK 核查日：`2026-08-27`。

> 📚 **想看完整章节？** 这里仅教学第一个最小循环。接着读：
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **7.5 节** 有工具调用的例子。你可以对照刚才的天气工具，看看程序怎么把结果交回助手。
> - [Anthropic Tool Use Cookbook](https://github.com/anthropics/claude-cookbooks/tree/main/tool_use)：从单一工具走到多工具的官方 notebook。
> - [C1 精选 Projects](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md#-精选-projects)：回到学习地图挑下一个资源。
