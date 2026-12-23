<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 4：再多几步，把倍数换成百分比

对应 [C1 — 工具使用与第一个 Agent Loop](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md) 练习 4。
> 🎓 **学习模式**：先运行提供的 `starter.py`（`python starter.py`），然后只改一个小地方，再重新运行现有测试 `python test.py`。如果测试失败，就撤销或修正这一个改动，再试一次。不需要重命名文件，也不需要重写整份解答。完整方法见 [`docs/HOW_TO_USE.zh-Hans.md`](../../../docs/HOW_TO_USE.zh-Hans.md)。

> 📚 **先跟踪两个人口数字。** 找到 `lookup_population` 的两次查询结果，再看传给 `divide` 的是哪两个数字。哪个是分母？
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents)　分章节的中文教材。**本练习对应 hello-agents 的 planning / multi-step workflow 章节**
> - [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)（什么时候该拆步骤、什么时候不要）
> - 完整 references 见 [C1 精选 Projects](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md#-精选-projects)


## 为什么这题重要

台北的人口是纽约的百分之几？沿用练习 3 的 ReAct 循环，让模型把任务拆成 **3–5 步**。例如，先用工具分别查两地人口，再相除、换算成百分比。

比较不同模型时，请用相同的题目、提示词和工具。逐步记录哪里成功、哪里失败，有没有漏掉步骤或提早停止。这就是这一题的评测（Eval）。

<a id="怎么跑--两条路径"></a>
## 怎么跑 — 两种版本

<a id="path-a默认本机免费"></a>
### 本地版（默认、免费）

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b
python starter.py
```

预算：**$0 API 费用**；不包含硬件、内存与电力成本。

<a id="path-banthropic云端比较"></a>
### 云端版（Anthropic、拿来比较）

```powershell
pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "your-key"
python starter_anthropic.py
```

预算：每次先预留 **$0.10**。实际费用按 `输入 tokens × $1 / 1,000,000 + 输出 tokens × $5 / 1,000,000` 计算，Tool Use 还会加入 prompt tokens；价格核查日：`2026-08-27`。

预期看到（本地版，理想 4 步走完）：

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

## 不花钱验证程序逻辑（mock-based）

```powershell
python test.py            # 测本地版 starter.py
python test_anthropic.py  # 测云端版 starter_anthropic.py
```

两个测试都用 `unittest.mock`，不会调用真的 API，费用是 $0。本地版的响应是 OpenAI 兼容格式，云端版是 Anthropic 的 content blocks。

## 观念提醒

多步任务的核心不是“模型很会算”、而是把复杂任务拆成可靠的小步：

- **每个工具只做一件事。** `divide(a, b)` 负责除法。当 `b=0`，它会报告 `division_by_zero` 错误。
- **LLM 负责规划**：决定下一步要调用哪个工具、何时停
- **`max_iter=8` 是必要安全网**：避免模型一直要求工具而没收尾
- **每轮 messages 一直长**：assistant response + tool_result 都接回去、LLM 才看得到历史

<a id="两个-path-观察重点"></a>
## 两种版本的观察重点

| 观察项 | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| 走完 4 步 | 用固定 eval 测量 | 用固定 eval 测量 |
| 中间步骤顺序 | 用固定 eval 测量 | 用固定 eval 测量 |
| 收尾判断 | 用固定 eval 测量 | 用固定 eval 测量 |
| 预算预留 | $0.10 | $0 API 费用 |

这恰好是 C1 练习 4 的教学重点——**同样 ReAct loop、不同 model、在哪一步开始崩**。Production 选 model 时，用固定 eval 测量行为与成本。

## 想看更聪明的答案？

默认用固定 ID `claude-haiku-4-5-20251001`。想比较 sonnet 时：

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

或在本地版换更大 model：

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
$env:MODEL = "mistral-nemo:12b"; python starter.py
```

`MODEL` 会一直留在这个终端。想换回默认，执行 `Remove-Item Env:MODEL`（macOS／Linux 用 `unset MODEL`）。

## 延伸

- **加更多 tool**：在 `TOOLS_SPEC`、`TOOL_IMPL` 和 `TOOL_ARGUMENTS` 各补一笔
- **加 retry / error handling**：看 [`../05-error-handling/`](../05-error-handling/) 怎么处理 tool 失败
- **schema 设计**：看 [`../06-schema-design/`](../06-schema-design/) 比较 bad / good schema
