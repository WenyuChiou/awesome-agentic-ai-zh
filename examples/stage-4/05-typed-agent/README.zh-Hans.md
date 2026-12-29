<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 5：答案格式不对，就挡下来（Pydantic AI）

对应 [C3 — Workflow Graph 与 Agent 框架](../../../stages/04-agent-frameworks.zh-Hans.md) 练习 5。
> 🎓 在项目的 `examples/stage-4/05-typed-agent` 文件夹打开终端，按下面的命令装好依赖包，先运行离线测试。只改一个地方，再重新运行测试。文件不需要重命名，也不需要重写整份代码。想看模型怎么回答，再启动本地模型。[怎么用这份教材](../../../docs/HOW_TO_USE.zh-Hans.md)

> 📚 **想学得更深？** 这里只示范重点。想看分章节的教材，可以接着读：
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **6.3 节** 用 AgentScope 做了一个狼人杀游戏。你可以看看程序怎么规定每个角色要用什么格式回答。
> - [Pydantic AI 官方文档](https://ai.pydantic.dev/) + [Instructor library](https://github.com/567-labs/instructor)（另一个让模型按格式回答的库）
> - 更多教材看 [C3 精选 Projects](../../../stages/04-agent-frameworks.zh-Hans.md#-精选-projects)


## 任务

回答问题时，助手还要说自己有多大把握。这题规定它用 **`AnswerWithConfidence`** 这个格式返回答案和信心分数。

```python
class AnswerWithConfidence(BaseModel):
    answer: str
    confidence: float = Field(ge=0.0, le=1.0) # 运行时检查有没有在 0–1 之间
    sources: list[str]
```

Pydantic AI 会做 **格式检查**（schema validation）。`test.py` 里有一题把 `confidence` 填成 `1.1`，超过上限 1，程序就会拦下来。要是填 `0.9`，却把台北写成另一个城市呢？**格式可以通过，城市名称还得自己核对。**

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

**C3 的费用**　在本地做这一道题或做完全部五道题，模型 API 费用都是 **$0**。如果程序需要重试，你会多等一会儿，电脑也会多耗一些电。

<a id="path-banthropic比较云端结果"></a>
### 云端版（Anthropic、拿来比较）

如果改用云端版，这道题默认用的是 `claude-haiku-4-5-20251001`。按[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)，每百万个输入 token 收 1 美元，每百万个输出 token 收 5 美元。假设一次输入 2,000 个 token、输出 1,000 个，这次约花 `(2,000 × 1 + 1,000 × 5) ÷ 1,000,000 = US$0.007`。

回答的格式不符合要求时，程序可能再问一次。第一次试这道题，可以先预留 **US$0.05**，实际费用取决于用量。想算这一章花了多少钱，可以把五道题的云端费用加起来，重试也要算进去。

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

官方来源：[Pydantic AI output](https://ai.pydantic.dev/output/)｜[Pydantic AI testing](https://ai.pydantic.dev/testing/)｜[Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>依赖包与官方链接查核：2026-08-28 UTC。</small>
</details>

## 不花钱验证程序逻辑

```powershell
.\.venv\Scripts\python.exe test.py # 用官方的 TestModel 检查格式规则
.\.venv\Scripts\python.exe test_anthropic.py # 云端版的设置，格式规则相同
```

`test.py` 用 Pydantic AI 官方的 `TestModel` 代替真的模型，不会调用 API。它确认格式不对会被挡下来，例如信心分数超过 1、类型不对、答案空白或没有列来源。

<a id="为什么-type-safe-agent-重要"></a>
## 为什么要规定答案的格式

```
C1 练习 6：格式写在工具规格里，给模型看
    模型看得到，但不一定照做

C3 练习 5：格式写在程序里，由程序检查
    没按格式 → 挡下来 → 请模型重答
    最后收到的答案，格式都合格
    内容对不对，还是要另外查
```

做成真的产品时，差别在这里：

| 模型的回答 | 格式只写在提示词里 | 用 Pydantic AI |
|---|---|---|
| 少了一个字段 | 你的程序要自己处理 | 自动重试，最多到你设置的次数 |
| 类型错（`confidence="high"`） | 后面的程序可能出错停掉 | 挡下来（`ValidationError`），再试一次 |
| 超出范围（`confidence=1.5`） | 后面的程序拿到错的数字 | 挡下来，再试一次 |
| 多了字段 | 看你的程序怎么读 | 看 Pydantic 的格式怎么设置 |

**什么时候用**：后面的程序要读固定字段时，就规定格式。C1 练习 6 教你怎么写规格，这一题让程序按规格检查。内容是不是真的，还是要查证。

## Pydantic AI 核心观念

<a id="agent--output_type"></a>
### 规定输出格式（`output_type`）

```python
agent = Agent(
    model=...,
    output_type=AnswerWithConfidence, # ← 规定模型按这个格式回答
    system_prompt="..."
)
result = agent.run_sync(question)
answer: AnswerWithConfidence = result.output # 已经通过检查
```

**重试成功，答案就一定对吗？** 框架会把格式告诉模型，收到答案后检查格式，必要时按设置重试。通过格式检查，还是不能证明答案正确。

<a id="field-constraints"></a>
### 规定数字的范围（`Field`）

```python
confidence: float = Field(ge=0.0, le=1.0, description="...")
```

`ge` 是大于或等于，`le` 是小于或等于。`confidence` 可以填 0 到 1 之间的数，包括 0 和 1。填 `1.5` 就超过上限，Pydantic 会报告 `ValidationError`。这个示例最多再试 2 次。

<a id="自动-retry"></a>
### 格式不对就重试（`retries`）

```python
Agent(..., retries=2) # 第一次回答后，最多再试 2 次
```

格式不对时，Pydantic AI 会把错误消息交回模型，请它重答。两个版本都用 `starter.py` 里的 `build_agent()`。想多给一次机会，可以把 `retries=2` 改成 `retries=3`。

<a id="两个-path-观察重点"></a>
## 两种版本的观察重点

示例只打印最后的答案。要比较第一次回答就符合格式的比例和实际重试次数，还需要另外记录每次请求。

| 看什么 | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| 第一次回答就符合格式 | 用同一组题目测 | 用同一组题目测 |
| 重试了几次 | 记下实际次数 | 记下实际次数 |
| 信心分数在 0–1 之间 | Pydantic 会检查 | Pydantic 会检查 |
| 来源是一份清单 | Pydantic 会检查 | Pydantic 会检查 |
| 费用 | 看 tokens 和重试次数 | 模型 API $0 |

**这题的重点**：比较模型时，成功率、重试次数、等多久和花多少钱要一起看。不要只看 token 单价，也不要以为大模型重试少，就一定比较省。

## 常见坑

- **格式太复杂**：一层包一层，模型越难填对，你也越难维护。先留最少的字段，测过再决定要不要拆开
- **没写 `description`**：`Field(...)` 少了 `description=`，模型不知道这一栏要填什么，容易填错
- **`retries=0`**：第一次格式不对就直接报错。要重试几次，看你能花多少钱、能等多久，但一定要有上限
- **小模型遇上复杂的格式**：qwen2.5:3b 可能重试好几次还是不对。换大一点的模型，或把格式改简单

## 想看更聪明的答案？

```powershell
$env:MODEL="claude-sonnet-5"; .\.venv\Scripts\python.exe starter_anthropic.py
$env:MODEL="qwen2.5:7b"; .\.venv\Scripts\python.exe starter.py
```

`MODEL` 会一直留在这个终端。想换回默认，执行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="qwen2.5:7b"` 设置，用 `unset MODEL` 换回默认。

## 延伸

- **加上工具**：在函数上面加 `@agent.tool`，助手就能先用工具，再按格式回答
- **边跑边检查**：用 `agent.run_stream(...)`
- **换模型比较**：同一个格式拿 Claude、GPT、Gemini 和本地模型各跑一次，比较通过率、重试次数和费用
- **做成网络服务**：搭配 FastAPI，通过检查的答案可以直接当成 API 的响应
