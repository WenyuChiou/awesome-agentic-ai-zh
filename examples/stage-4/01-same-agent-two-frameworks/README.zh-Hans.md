<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 1：同一段简介，用两个框架各做一次（LangGraph、CrewAI）

对应 [C3 — Workflow Graph 与 Agent 框架](../../../stages/04-agent-frameworks.zh-Hans.md) 练习 1。
> 🎓 先运行两个离线测试。只改一个地方，再重新运行测试。文件不需要重命名，也不需要重写整份代码。想看两套框架写的摘要，再启动本地模型。[怎么用这份教材](../../../docs/HOW_TO_USE.zh-Hans.md)

> 📚 **想学得更深？** 这里只示范重点。想看分章节的教材，可以接着读：
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的**第六章**用四个小项目，带你比较 AutoGen、AgentScope、CAMEL 和 LangGraph。
> - [LangGraph Quickstart](https://docs.langchain.com/oss/python/langgraph/quickstart) + [CrewAI 官方文档](https://docs.crewai.com/)
> - 更多教材看 [C3 精选 Projects](../../../stages/04-agent-frameworks.zh-Hans.md#-精选-projects)


## 任务

做一个能**先查资料、再写摘要**的助手。

- 两个版本都请助手介绍台北（`summarize what you know about Taipei`）。
- 助手可以调用 `search`，从示例知识库找资料。
- 模型把查到的资料整理成 1–2 句话。

用 **LangGraph** 和 **CrewAI** 各运行一次。打开两份程序，找到 `taipei` 那条记录。两段摘要里，哪些说法能在这条记录里找到？有哪一句需要另外核实？

<a id="怎么跑--两条路径--两个-framework"></a>
## 怎么跑 — 两种版本、两个框架

> ⚠️ **每个练习都需要单独的 Python 3.11 虚拟环境（`.venv`）。** 不同框架可能需要不同版本的依赖包。请只安装这道题的 `requirements.txt`，不要合并其他练习的依赖清单。

<a id="local-comparison"></a>

<a id="path-a默认本机免费"></a>
### 本地版（默认、免费）

在项目的 `examples/stage-4/01-same-agent-two-frameworks` 文件夹打开终端，先跑两个离线测试。两次都看到 `all pass` 再往下做。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_crewai.py
```

要比较两份摘要，先启动 Ollama。也可以另开终端运行 `ollama serve`，保持打开，再回到原来的终端。

```powershell
ollama pull qwen2.5:3b

.\.venv\Scripts\python.exe starter.py # LangGraph + Ollama
.\.venv\Scripts\python.exe starter_crewai.py # CrewAI + Ollama（对照）
```

**C3 的费用**　在本地做这一道题或做完全部五道题，模型 API 费用都是 **$0**。下载模型需要时间，还会占用电脑内存、消耗电力。

<a id="path-banthropic比较云端结果"></a>
### 云端版（Anthropic、拿来比较）

如果改用云端版，这道题默认用的是 `claude-haiku-4-5-20251001`。按[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)，每百万个输入 token 收 1 美元，每百万个输出 token 收 5 美元。假设一次输入 2,000 个 token、输出 1,000 个，这次约花 `(2,000 × 1 + 1,000 × 5) ÷ 1,000,000 = US$0.007`。

程序只运行一次，框架就可能多次调用模型。第一次试这道题，可以先预留 **US$0.05**，实际费用取决于用量。想算这一章花了多少钱，可以把五道题的云端费用加起来，重试也要算进去。

<small>模型与费率核查 · 2026-12-29 UTC</small>

**PowerShell** 看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe starter_anthropic.py # LangGraph + Claude
```

<details markdown="1">
<summary>macOS／Linux 命令与核查信息</summary>

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
./.venv/bin/python test_crewai.py
ollama pull qwen2.5:3b
./.venv/bin/python starter.py
./.venv/bin/python starter_crewai.py
```

如果用 Mac，可以先输入 `bash` 再按 Enter，切换到 Bash。 想换成 Claude 试试，可以在 Bash 依次运行下面两行。看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python starter_anthropic.py
```

官方来源：[LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview)｜[CrewAI docs](https://docs.crewai.com/)｜[Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>依赖包与官方链接查核：2026-08-28 UTC。</small>
</details>

<a id="不花钱验证程序逻辑mock-based"></a>
## 不花钱验证程序逻辑

```powershell
.\.venv\Scripts\python.exe test.py # LangGraph 行为
.\.venv\Scripts\python.exe test_anthropic.py # 云端版的行为
.\.venv\Scripts\python.exe test_crewai.py # CrewAI 行为
```

<a id="两个-framework-的并排比较"></a>
## 两个框架并排比较

| 比什么 | LangGraph | CrewAI |
|---|---|---|
| 主要零件 | `StateGraph`、节点（node）、边（edge） | `Agent`、`Task`、`Crew` |
| 先想什么 | “数据走到哪一步” | “谁负责哪件事” |
| 循环谁控制 | 你自己画出每个分岔 | `Crew.kickoff()` 帮你处理 |
| 摘要有误时先查哪里 | `starter.py` 的 `tool_node` 怎么把搜索结果放进 `messages` | `starter_crewai.py` 的 `Task` 要求助手根据什么写摘要 |
| 适合 | 有分岔、要看清楚每一步的流程 | 想先说好角色和任务怎么分工 |
| 上手难度 | 中到高 | 低 |

### LangGraph 风格（精简）

```python
g = StateGraph(State)
g.add_node("agent", agent_node)
g.add_node("tools", tool_node)
g.add_conditional_edges("agent", should_continue, {"tools": "tools", END: END})
g.add_edge("tools", "agent")
```

“我自己画出整张图：要记哪些数据、哪一步接哪一步、什么时候走哪条路（`should_continue`）。”

### CrewAI 风格（精简）

```python
researcher = Agent(role="Researcher", goal="...", tools=[search], llm=MODEL)
task = Task(description=query, expected_output="...", agent=researcher)
crew = Crew(agents=[researcher], tasks=[task])
crew.kickoff()
```

“我只说谁负责、要完成什么、可以用什么工具，其他交给框架安排。”

## 观察重点

1. **少写程序的代价**：CrewAI 帮你包好很多步骤，程序比较短；出错时，要多往里面找几层
2. **小模型跑不跑得动**：两边都要实测；角色描述、工具说明和任务长度都会影响结果
3. **看得到多少**：LangGraph 看得到每一步的状态怎么变；CrewAI 比较容易只看到最后的结果
4. **先试哪一个**：要看清楚每一步，先试 LangGraph；想先把分工说清楚，先试 CrewAI。最后用自己的任务比一次

## 常见坑

- **LangGraph 忘了写 `bind_tools`**：要写 `llm.bind_tools([search])`，模型才看得到工具。没写，它不知道有 `search` 可以用
- **CrewAI 的模型名称少了前面那段**：要写供应商，例如 `"ollama/qwen2.5:3b"`，不是 `"qwen2.5:3b"`。写错可能连到别家服务，所以运行前先把设置打印出来确认
- **CrewAI 返回的不是一段文字**：`crew.kickoff()` 返回的是 `CrewOutput` 对象。要保存或比对文字，先用 `str(result)` 转换

## 想看更聪明的答案？

```powershell
$env:MODEL="claude-sonnet-5"; .\.venv\Scripts\python.exe starter_anthropic.py
$env:MODEL="qwen2.5:7b"; .\.venv\Scripts\python.exe starter.py
```

`MODEL` 会一直留在这个终端。想换回默认，执行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="qwen2.5:7b"` 设置，用 `unset MODEL` 换回默认。

## 延伸

- **边跑边显示（streaming）**：LangGraph 用 `graph.stream(...)`，每做完一步就看到状态；CrewAI 创建时写 `Crew(..., stream=True)`，再调用 `crew.kickoff()`
- **记住每一步（checkpoint）**：LangGraph 加上 `InMemorySaver`，就能回到前面某一步重看
- **请人确认再继续（Human-in-the-loop）**：练习 3 会做
