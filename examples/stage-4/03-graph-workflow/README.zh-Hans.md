<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

<a id="练习-3写好先暂停你同意才发布langgraph"></a>
# 练习 3：模拟审稿，批准或退回草稿（LangGraph）

对应 [C3 — Workflow Graph 与 Agent 框架](../../../stages/04-agent-frameworks.zh-Hans.md) 练习 3。
> 🎓 在项目的 `examples/stage-4/03-graph-workflow` 文件夹打开终端，按下面的命令装好依赖包，先运行离线测试。只改一个地方，再重新运行测试。文件不需要重命名，也不需要重写整份代码。想看模型怎么回答，再启动本地模型。[怎么用这份教材](../../../docs/HOW_TO_USE.zh-Hans.md)

> 📚 **想学得更深？** 这里只示范重点。想看分章节的教材，可以接着读：
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **6.5 节** 也用到了 LangGraph。你可以对照这道题，看看流程在哪里分成两条路。
> - [LangGraph interrupts (human-in-the-loop)](https://docs.langchain.com/oss/python/langgraph/interrupts) + [LangGraph time-travel docs](https://docs.langchain.com/oss/python/langgraph/use-time-travel)
> - 更多教材看 [C3 精选 Projects](../../../stages/04-agent-frameworks.zh-Hans.md#-精选-projects)


## 任务

**这次只演练审稿流程，程序不会把文章发到网站上。** 本地版预先设置了一次同意、一次拒绝。云端版只演示同意。运行时不用输入决定。

`classify → [search?] → respond → [HITL] → final`

- **`classify_node`** 读取问题，决定是否需要查资料（`needs_search`）。
- **条件分支**让流程分成两条路。`needs_search=True` 时先运行 `search`，否则直接到 `respond` 写草稿。
- 这一步要等人决定，称为**人工确认（Human-in-the-loop，HITL）**。`review_node` 会调用 `interrupt()` 暂停流程。示例用预先设定的决定让流程继续。
- **`final_node`** 会在草稿前标出结果。批准（`approved=True`）时显示 `PUBLISHED`。拒绝（`approved=False`）时显示 `REJECTED`。

这题用 LangGraph 示范 **graph state（图状态）**、**checkpoint（检查点）**、`interrupt()` 与 `Command(resume=...)`。你可以看见流程停在哪里，以及它如何从同一个 `thread_id` 继续。

<a id="怎么跑--两条路径"></a>
## 怎么跑 — 两种版本

> ⚠️ **每个练习都需要单独的 Python 3.11 虚拟环境（`.venv`）。** 不同框架可能需要不同版本的依赖包。请只安装这道题的 `requirements.txt`，不要合并其他练习的依赖清单。

<a id="path-aollama本机"></a>
### 本地版（Ollama）

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
ollama pull qwen2.5:3b
.\.venv\Scripts\python.exe starter.py
```

**C3 的费用**　在本地做这一道题或做完全部五道题，模型 API 费用都是 **$0**。`starter.py` 会请 Ollama 写草稿，其他步骤由固定的 Python 代码处理。

<a id="path-banthropic比较云端结果"></a>
### 云端版（Anthropic、拿来比较）

如果改用云端版，这道题默认用的是 `claude-haiku-4-5-20251001`。按[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)，每百万个输入 token 收 1 美元，每百万个输出 token 收 5 美元。假设一次输入 2,000 个 token、输出 1,000 个，这次约花 `(2,000 × 1 + 1,000 × 5) ÷ 1,000,000 = US$0.007`。

这道题只要写一小段草稿，但模型可能需要多试几次，重试也会计费。第一次试这道题，可以先预留 **US$0.05**，实际费用取决于用量。想算这一章花了多少钱，可以把五道题的云端费用加起来，重试也要算进去。

<small>模型与费率核查 · 2026-12-29 UTC</small>

**PowerShell** 看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe starter_anthropic.py
```

<details markdown="1">
<summary>macOS／Linux 命令与核查信息</summary>

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
ollama pull qwen2.5:3b
./.venv/bin/python starter.py
```

如果用 Mac，可以先输入 `bash` 再按 Enter，切换到 Bash。 想换成 Claude 试试，可以在 Bash 依次运行下面两行。看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python starter_anthropic.py
```

官方来源：[LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)｜[LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence)｜[Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>依赖包与官方链接查核：2026-08-28 UTC。</small>
</details>

## 不花钱验证程序逻辑

```powershell
.\.venv\Scripts\python.exe test.py # 真的走过分支、暂停和继续
.\.venv\Scripts\python.exe test_anthropic.py # 云端版的设置，用同一张图
```

## LangGraph 图结构（精简）

```python
g = StateGraph(State)
g.add_node("classify", classify_node)
g.add_node("search", search_node)
g.add_node("respond", respond_node)
g.add_node("review", review_node)
g.add_node("final", final_node)

g.add_edge(START, "classify")
g.add_conditional_edges("classify", should_search, {"search": "search", "respond": "respond"})
g.add_edge("search", "respond")
g.add_edge("respond", "review")
g.add_edge("review", "final")
g.add_edge("final", END)

graph = g.compile(checkpointer=InMemorySaver())
```

## HITL 怎么运作

```python
# 第一段：review_node 调用 interrupt()，图就把资料存进 checkpoint 并停下来
config = {"configurable": {"thread_id": "demo"}}
state_before = graph.invoke({"query": ...}, config=config)
# state_before["__interrupt__"] 会带出草稿与问题

# 第二段：人回答后，用同一个 thread_id 接着做
state_after = graph.invoke(Command(resume=True), config=config)
```

**重点**：`interrupt()` 是“先停一下”；`Command(resume=True/False)` 是“带着人的回答继续”。做成真的产品时，这个回答可以来自网页上的按钮，或一条 Slack 消息。

<a id="为什么这个-pattern-重要"></a>
## 为什么要停下来问人

| 助手要做的事 | 没有先问人 | 先问人（HITL） |
|---|---|---|
| 发一封邮件 | 直接发出去 | 先给你看草稿，同意才发 |
| 改正式环境的设置 | 直接改 | 先列出会改什么，核准才改 |
| 退款 | 自动退 | 超过一定金额，等人审核 |

**会动到外面的事（side effect）**，先想出错会怎样。发邮件、退款、改正式环境的设置，通常要有人核准、检查权限，并留下记录。只是读取资料、风险很低的，不必每次都问。

<a id="两个-path-观察重点"></a>
## 两种版本的观察重点

两个版本用同一张流程图。**比较时，挑两边都批准的台北人口题**，看看 `respond` 用不同模型写出的草稿。

节点里只做一件事：停下来，拿到答案后记进状态。

```python
from langgraph.types import interrupt

def review_node(state):
    approved = interrupt({"draft": state["draft"], "question": "Approve?"})
    return {"approved": approved}
```

调用这张图的程序拿到人的答案后，用同一个 `thread_id` 继续：

```python
from langgraph.types import Command

human_answer = True
result = graph.invoke(Command(resume=human_answer), config=config)
```

## 常见坑

- **没设 `checkpointer`**：流程没地方存进度，停下来以后就接不回去
- **`thread_id` 不一致**：第一段 `invoke` 和 `Command(resume=...)` 要用同一个设置，不然找不到上次停在哪里
- **在 `interrupt()` 之前就发邮件或扣款**：继续时，这个节点会从头再跑一次，可能发两次。把这些动作放到核准之后，再加上避免重复运行的编号（idempotency key）
- **分岔函数回错名称**：`should_search` 返回的字，要和 `add_conditional_edges` 第三个参数里列的一样（`search` 或 `respond`），不然找不到下一步

## 想看更聪明的答案？

可以换一个模型比较。也可以把进度从内存改存到数据库，关掉程序也不会丢。选数据库前，先读官方的 persistence 文档，再试一次中断后能不能接回来。

## 延伸

- **查资料失败就重试**：写成 `g.add_node("search", search_node, retry_policy=RetryPolicy(max_attempts=3))`，`RetryPolicy` 从 `langgraph.types` 导入
- **多问几次**：在不同的审核节点调用 `interrupt()`，每次都写清楚要人核准什么
- **回到前面某一步（time travel）**：`graph.get_state_history(config)` 会列出每个检查点，可以从其中一个重新开始
- **边跑边显示（streaming）**：用 `for state in graph.stream(...)`，每做完一步就看到状态
