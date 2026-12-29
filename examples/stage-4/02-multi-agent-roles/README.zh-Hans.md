<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 2：一个查、一个写、一个审稿（CrewAI）

对应 [C3 — Workflow Graph 与 Agent 框架](../../../stages/04-agent-frameworks.zh-Hans.md) 练习 2。
> 🎓 在项目的 `examples/stage-4/02-multi-agent-roles` 文件夹打开终端，按下面的命令装好依赖包，先运行离线测试。只改一个地方，再重新运行测试。文件不需要重命名，也不需要重写整份代码。想看模型怎么回答，再启动本地模型。[怎么用这份教材](../../../docs/HOW_TO_USE.zh-Hans.md)

> 📚 **想学得更深？** 这里只示范重点。想看分章节的教材，可以接着读：
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 有两个分工的例子。**6.2 节**用 AutoGen 组成软件开发团队，**6.4 节**用 CAMEL 让两个助手合写一本电子书。
> - [CrewAI Examples repo](https://github.com/crewAIInc/crewAI-examples)（官方示例，有按顺序做和由主管分派两种；⚠️ 2026-04 已归档，仍可参考）
> - 更多教材看 [C3 精选 Projects](../../../stages/04-agent-frameworks.zh-Hans.md#-精选-projects)


## 任务

让 3 个助手合作写一篇博客文章的开头。第一个找资料，第二个写稿，第三个检查稿子。

```
Researcher → Writer → Critic
  (找资料) (写稿) (审稿、PASS/ISSUES)
```

CrewAI 会把找到的资料交给第二个助手，请它写两句开头。**第三个助手同时看得到资料和草稿**，可以逐句核对，指出哪些说法在资料里找不到。

<a id="怎么跑--两条路径"></a>
## 怎么跑 — 两种版本

> ⚠️ **每个练习都需要单独的 Python 3.11 虚拟环境（`.venv`）。** 不同框架可能需要不同版本的依赖包。请只安装这道题的 `requirements.txt`，不要合并其他练习的依赖清单。

<a id="path-a默认本机免费"></a>
### 本地版（默认、免费）

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
ollama pull qwen2.5:3b
.\.venv\Scripts\python.exe starter.py
```

**C3 的费用**　在本地做这一道题或做完全部五道题，模型 API 费用都是 **$0**。想知道这三个角色在自己的电脑上要跑多久，可以计时看看。电脑、模型和提示词都会影响速度。

<a id="path-banthropic比较云端结果"></a>
### 云端版（Anthropic、拿来比较）

如果改用云端版，这道题默认用的是 `anthropic/claude-haiku-4-5-20251001`。按[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)，每百万个输入 token 收 1 美元，每百万个输出 token 收 5 美元。假设一次输入 2,000 个 token、输出 1,000 个，这次约花 `(2,000 × 1 + 1,000 × 5) ÷ 1,000,000 = US$0.007`。

查资料、写稿和审稿都可能用到模型。如果重试，费用还会增加。第一次试这道题，可以先预留 **US$0.10**，实际费用取决于用量。想算这一章花了多少钱，可以把五道题的云端费用加起来，重试也要算进去。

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

官方来源：[CrewAI docs](https://docs.crewai.com/)｜[LiteLLM docs](https://docs.litellm.ai/)｜[Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>依赖包与官方链接查核：2026-08-28 UTC。</small>
</details>

## 不花钱验证程序逻辑

```powershell
.\.venv\Scripts\python.exe test.py # 角色、任务、交接与停止条件
.\.venv\Scripts\python.exe test_anthropic.py # 云端版的行为
```

离线测试用示例数据模拟交接，检查 3 个角色、3 项任务的顺序和停止条件。模型写的开头好不好，要另外读过才知道。

<a id="crewai-multi-agent-核心观念"></a>
## CrewAI 怎么安排三个助手

<a id="agent"></a>
### 角色（`Agent`）

```python
researcher = Agent(
    role="Researcher",
    goal="...", # 一句话说怎样算做好
    backstory="...", # 背景设定，也会写进提示词
    tools=[search],
    llm=MODEL,
)
```

**重点**：`role` 和 `goal` 都会写进提示词。别只写“Agent”，写清楚它负责什么，例如“Researcher who finds factual data”（负责查证事实的研究员）。

<a id="task"></a>
### 任务（`Task`）

```python
research_task = Task(
    description="Search for X and report findings.",
    expected_output="A 1-2 sentence factual entry.",
    agent=researcher,
)
```

**重点**：`expected_output` 告诉模型怎样算合格。“两句话、用主动语气的开场”比“一些文字”清楚。有没有变好，拿自己的任务比一次。

<a id="context-dependency"></a>
### 谁看得到谁的结果（`context`）

```python
write_task = Task(..., context=[research_task]) # 写稿的看得到查到的资料
critic_task = Task(..., context=[research_task, write_task]) # 审稿的两份都看得到
```

**重点**：`context` 决定这件任务看得到哪些前面的结果。`critic_task` 列了两件，所以审稿的助手看得到资料，也看得到草稿。

<a id="sequential-vs-hierarchical-process"></a>
### 按顺序做，或由主管分派（`process`）

```python
Crew(..., process=Process.sequential) # 一个做完，换下一个
Crew(..., process=Process.hierarchical) # 一个主管分派工作，要设 manager_llm
```

这题用 `sequential`，顺序最容易看懂。`hierarchical` 多一个主管，边做边决定下一件交给谁。等你有评测和停止条件，再试这一种。

<a id="两个-path-观察重点"></a>
## 两种版本的观察重点

**怎么知道审稿的助手有没有漏看？** 本地版和云端版默认只打印最后的审稿结果。如果结果以 `ISSUES` 开头，屏幕上可能只有问题清单，没有草稿。

想自己核对，可以打开 `starter.py`，在 `run()` 里的 `result = crew.kickoff()` 下一行加上这两行。缩进照下面的示例就好。本地版和云端版共用这个 `run()`，改一次就可以了。

```python
    for task in result.tasks_output:
        print(task.raw)
```

再运行一次，就能依次看到查到的资料、草稿和审稿结果。云端版重新运行会另外计费。

| 想确认什么？ | 可以怎么查？ |
|:---|:---|
| 第一个助手真的用过 `search` 吗？ | 光看这三份文字还无法确定。要确认，还得另外记录工具调用。 |
| 草稿有依据吗？ | 把草稿的两句话逐句对照第一个助手查到的资料。 |
| 审稿时漏掉了什么？ | 你在资料里找不到的说法，审稿的助手指出来了吗？ |
| 要等多久？ | 用同一个题目，分别记下本地和云端等了多久。 |
| 模型 API 费用怎么算？ | 本地版的 API 费用是 $0。云端版要把每次调用的输入和输出用量都算进去。 |

假设第一个助手漏查了一个数字，后面两个助手可能都没注意到。这时可以先看它查到了什么、交给下一个助手哪些资料，再决定要改提示词、工具还是停止条件。

## 常见坑

- **`expected_output` 太笼统**：只写“Some output”，模型不知道怎样算做好。改成“A 2-sentence blog intro paragraph in active voice”，再用同一组题目比一次
- **`context` 列少了**：没写 `context` 时，按顺序做的 CrewAI 会把前面所有结果都传下去；一旦写了，就只传你列的那些。`critic_task` 只列 `write_task`，审稿的就看不到原始资料
- **小模型带三个角色**：可能比较慢，也可能漏掉一步。先看运行记录；需要时再比较 `qwen2.5:7b` 或 Claude
- **小心 `allow_delegation=True`**：打开后，角色可以互相请对方帮忙，也可能一直推来推去停不下来。一开始建议用 `False`

## 想看更聪明的答案？

```powershell
$env:MODEL="anthropic/claude-sonnet-5"; .\.venv\Scripts\python.exe starter_anthropic.py
$env:MODEL="ollama/qwen2.5:7b"; .\.venv\Scripts\python.exe starter.py
```

`MODEL` 会一直留在这个终端。想换回默认，执行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="ollama/qwen2.5:7b"` 设置，用 `unset MODEL` 换回默认。

## 延伸

- **加一个主管**：`process=Process.hierarchical` 加上 `manager_llm=...`，由它决定谁做哪件事
- **加上记忆**：设置 `memory=True`，下次运行还记得以前的事。存记忆和找记忆时，默认会用 OpenAI 的 embedding 服务，需要密钥；想全部留在自己的电脑，要另外设置 `embedder`
- **一次跑很多题**：`crew.kickoff_for_each(...)` 处理一批输入，`crew.kickoff_async(...)` 是异步执行。想边跑边显示，一样加 `stream=True`
- **边跑边显示（streaming）**：创建 `Crew(..., stream=True)`，再调用 `crew.kickoff()`
- **请人确认再继续（Human-in-the-loop）**：练习 3 用 LangGraph 示范；CrewAI 可以在任务上设置 `human_input=True`
