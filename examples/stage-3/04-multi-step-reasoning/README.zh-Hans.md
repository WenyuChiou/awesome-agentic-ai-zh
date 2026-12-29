<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 4：再多几步，把倍数换成百分比

对应 [C1 — 工具使用与第一个 Agent Loop](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md) 练习 4。
> 🎓 在项目最外层打开终端，先[激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3)，再输入 `cd examples/stage-3/04-multi-step-reasoning`。按下面的命令装好依赖包，先运行离线测试。只改一个地方，再重新运行测试。文件不需要重命名，也不需要重写整份代码。想看模型怎么回答，再启动本地模型。[怎么用这份教材](../../../docs/HOW_TO_USE.zh-Hans.md)

> 📚 **先跟踪两个人口数字。** 找到 `lookup_population` 的两次查询结果，再看传给 `divide` 的是哪两个数字。哪个是分母？
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **4.3 节** 介绍先列计划、再一步步执行的做法（Plan-and-Solve）。你也可以先列出这道题的计算步骤，再一步步算。
> - [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)（什么时候该拆步骤、什么时候不要）
> - 更多教材看 [C1 精选 Projects](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md#-精选-projects)


## 为什么这题重要

台北的人口是纽约的百分之几？沿用练习 3 的 ReAct 循环，让模型把任务拆成 **3–5 步**。例如，先用工具分别查两地人口，再相除、换算成百分比。

先用小数字试算。假设两地的人口分别是 2 人和 8 人，`divide` 算出 `2 ÷ 8 = 0.25`。要知道每 100 人相当于多少人，`to_percentage` 会把 0.25 乘以 100，得到 25，也就是 25%。

比较不同模型时，请用相同的题目、提示词和工具。逐步记录哪里成功、哪里失败，有没有漏掉步骤或提早停止。这就是这一题的评测（Eval）。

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

查人口、算比例、换算成百分比，可能要分好几轮。程序每轮调用模型 1 次，默认最多运行 8 轮。把实际运行的每一轮费用加起来，就是这次的花费。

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

预期看到（本地版，刚好 4 步做完时）。程序显示繁体字：

```
❓ 问题：Find Taipei population divided by New York population, then express it as a percentage.（using Ollama qwen2.5:3b）
------------------------------------------------------------
[step 0] tool: lookup_population({'city': 'Taipei'}) → 2602000
[step 1] tool: lookup_population({'city': 'New York'}) → 8336000
[step 2] tool: divide({'a': 2602000, 'b': 8336000}) → 0.3121...
[step 3] tool: to_percentage({'ratio': 0.3121}) → 31.21
------------------------------------------------------------
✅ 最终答案：Taipei is about 31.21% of New York's population.
   共 5 轮
✅ 练习 4 通过 — 你已用本机 qwen2.5:3b 跑通多步 ReAct loop、$0/run
```

<a id="不花钱验证程序逻辑mock-based"></a>
## 不花钱验证程序逻辑

```powershell
python test.py            # 测本地版 starter.py
python test_anthropic.py  # 测云端版 starter_anthropic.py
```

两个测试都用 `unittest.mock`，不会调用真的 API，费用是 $0。本地版的响应是 OpenAI 兼容格式，云端版是 Anthropic 的 content blocks。

## 观念提醒

这一题难的不是算术，是把一件大事拆成几个小步：

- **每个工具只做一件事。** `divide(a, b)` 负责除法。当 `b=0`，它会报告 `division_by_zero` 错误。
- **模型负责安排。** 下一步要用哪个工具、什么时候可以停，由它决定。
- **`max_iter=8` 一定要有。** 模型一直要用工具、却不给答案时，做到第 8 轮就停。
- **`messages` 每一轮都会变长。** 模型的回答和工具的结果都要接回去，下一轮才看得到前面做了什么。

<a id="两个-path-观察重点"></a>
## 两种版本的观察重点

先用这张表核对本地版。想比较云端版，再用同一张表记录结果。

| 看什么 | 怎么判断 |
|---|---|
| 有没有走完 4 步 | 本地版看 `tool:` 那几行，云端版看 `trace` 里的工具名称。少了哪一步？ |
| 顺序对不对 | 先查两地人口，再相除，最后换成百分比 |
| 有没有自己停下来 | 打印了最终答案，不是做到第 8 轮才停 |
| 花多少钱 | 本地版是 $0 API 费用；云端版每次先保留 $0.10 |

能指出两个人口数字怎么变成百分比，就完成了这道题。想比较不同模型，可以用同一组题目，看看从哪一步开始出现差异，再比较费用。

<a id="想看更聪明的答案"></a>
## 选做：用另一个模型试试看

默认用固定的型号 `claude-haiku-4-5-20251001`。想比较 Sonnet 时：

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

如果电脑空间足够，也可以先用 `ollama pull` 下载下列其中一个模型，再运行对应的那一行。

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
$env:MODEL = "mistral-nemo:12b"; python starter.py
```

`MODEL` 会一直留在这个终端。想换回默认，执行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="qwen2.5:7b"` 设置，用 `unset MODEL` 换回默认。

## 延伸

- **多加几个工具**：在 `TOOLS_SPEC`、`TOOL_IMPL` 和 `TOOL_ARGUMENTS` 各补一条
- **工具失败时怎么办**：看 [`../05-error-handling/`](../05-error-handling/)
- **工具规格怎么写**：看 [`../06-schema-design/`](../06-schema-design/)，比较写得清楚和不清楚的两份
