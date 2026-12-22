<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 3：从零实现 ReAct（不用 framework）

对应 [C1 — 工具使用与第一个 Agent Loop](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md) 练习 3。
> 🎓 **学习模式**：先运行提供的 `starter.py`（`python starter.py`），然后只改一个小地方，再重新运行现有测试 `python test.py`。如果测试失败，就撤销或修正这一个改动，再试一次。不需要重命名文件，也不需要重写整份解答。完整方法见 [`docs/HOW_TO_USE.zh-Hans.md`](../../../docs/HOW_TO_USE.zh-Hans.md)。

> 📚 **第一次读程序，先找三个地方。** 助手怎么请求使用工具？程序怎么把结果交回去？循环什么时候会停？
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents)　分章节的中文教材。**本练习对应 hello-agents 的 ReAct 章节（搭配 [`learn_version` 分支](https://github.com/jjyaoao/HelloAgents/tree/learn_version)）**
> - [ReAct 原论文](https://arxiv.org/abs/2210.03629)（Yao et al. 2022 第 3 节） + [pguso/ai-agents-from-scratch](https://github.com/pguso/ai-agents-from-scratch)（本机 LLM 从零实现）
> - 完整 references 见 [C1 精选 Projects](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md#-精选-projects)


## 为什么从零写

**ReAct（Reasoning + Acting）**让助手一边判断、一边行动。每做完一步，先看结果，再决定下一步。

```
while not done:
    thought    = LLM 看完目前 context、讲出下一步要做什么
    action     = LLM 调用一个 tool
    observation = tool 执行结果、喂回去给 LLM
```

LangGraph / CrewAI 把这个 loop 藏起来了。你**自己写过一次**才知道：

- 为什么 messages array 一直长
- tool_use_id 跟 tool_result 怎么配对
- stop_reason 为什么是 `tool_use` 或 `end_turn`
- max_iter 为什么是 safety net

先在 `react_loop` 里找到 `max_iter`，看看用完最后一次机会时，程序会返回什么。

## 怎么跑 — 两条路径

### Path A（默认、本机免费）

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b
python starter.py
```

预算：**$0 API 费用**；不包含硬件、内存与电力成本。

### Path B（Anthropic、云端比较）

```powershell
pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "your-key"
python starter_anthropic.py
```

预算：每次先预留 **$0.05**。实际费用按 `输入 tokens × $1 / 1,000,000 + 输出 tokens × $5 / 1,000,000` 计算，Tool Use 还会加入 prompt tokens；价格核查日：`2026-08-27`。

预期看到（Path A、本机）。程序显示繁体字，模型每次用的句子也可能不同：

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
python test.py            # 验 Path A (Ollama) starter.py 逻辑
python test_anthropic.py  # 验 Path B (Anthropic) starter_anthropic.py 逻辑
```

两条 test 都用 `unittest.mock`、不打真 API、$0/run。Path A 用 OpenAI-compat response shape、Path B 用 Anthropic content blocks。

`test.py` 不会连上 Ollama。它用 `unittest.mock.MagicMock` 换掉连线的那一段，拿写好的回复检查你的循环。运行 `test.py` 会看到：

```
✅ test_calculator_basic
✅ test_calculator_rejects_unsafe_expressions
✅ test_lookup_fact
✅ test_react_loop_single_tool_call
✅ test_react_loop_multi_step
✅ test_react_loop_respects_max_iter

🎉 all pass — Ollama path ReAct loop 逻辑正确
```

## 程序结构走查

打开 `starter.py`，照这个顺序找：

| 段 | 在做什么 |
|---|---|
| `tool_calculator` | 计算器。只收数字和 `+ - * /`，不用 `eval` |
| `tool_lookup_fact` | 假的数据库，不用联网 |
| `TOOLS_SPEC` | 给模型看的工具说明 |
| `TOOL_IMPL` | 工具名称对应到哪个函数 |
| `TOOL_FIELDS` | 每个工具只收哪个字段 |
| `execute_tool` | 先检查名称和参数，通过才执行 |
| `react_loop` | 主循环。把工具结果放回 `messages`，到 `max_iter` 就停 |

## 常见坑

1. **忘记把 assistant response 加进 messages**：下一轮 LLM 就看不到自己上一轮讲过什么、会 loop forever
2. **tool_result 没带 `tool_use_id`**：LLM 无法配对哪个 result 对应哪个 call
3. **`while True` 没 max_iter**：tool 结果写得不好、LLM 会无限调用；safety net 一定要设
4. **未过滤的 eval**：不要把 model text 送进 `eval`，否则可能造成 RCE；不要靠字符 whitelist 或 `ast.literal_eval` 做算术。改用明确的 AST operator allowlist，并限制输入长度、AST 深度、节点数与数字／结果大小。

## 想看更聪明的答案？

默认用固定 ID `claude-haiku-4-5-20251001`。想比较 sonnet 时：

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

或在 `starter_anthropic.py` 改 `MODEL = ...` 那行。

`MODEL` 会一直留在这个终端。想换回默认，执行 `Remove-Item Env:MODEL`（macOS／Linux 用 `unset MODEL`）。

## 延伸

- **加更多 tool**：在 `TOOLS_SPEC`、`TOOL_IMPL` 和 `TOOL_FIELDS` 各补一笔
- **加 streaming**：把 `client.messages.create(...)` 换成 `with client.messages.stream(...) as s:`、边跑边印
- **加 prompt cache**：在 `system=` 或 `tools=` 带 `cache_control={"type":"ephemeral"}` 重复 call 省 90% token
- **试用 [LangGraph](https://langchain-ai.github.io/langgraph/) 或 [Pydantic AI](https://ai.pydantic.dev/)**，看看框架会帮你处理循环里的哪些步骤。
