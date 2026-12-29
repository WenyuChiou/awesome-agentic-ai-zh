<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 4：让它写代码，还是只准用工具？（Smolagents）

对应 [C3 — Workflow Graph 与 Agent 框架](../../../stages/04-agent-frameworks.zh-Hans.md) 练习 4。
> 🎓 在项目的 `examples/stage-4/04-codeact-vs-json-tool` 文件夹打开终端，按下面的命令装好依赖包，先运行离线测试。只改一个地方，再重新运行测试。文件不需要重命名，也不需要重写整份代码。想看模型怎么回答，再启动本地模型。[怎么用这份教材](../../../docs/HOW_TO_USE.zh-Hans.md)

> 📚 **想学得更深？** 这里只示范重点。想看分章节的教材，可以接着读：
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **7.4.5 节** 用 FunctionCallAgent 演示如何用 JSON 调用工具。想和 CodeAct 比较，可以接着看下面的 smolagents 示例。
> - [Smolagents 官方示例](https://github.com/huggingface/smolagents/tree/main/examples)
> - 更多教材看 [C3 精选 Projects](../../../stages/04-agent-frameworks.zh-Hans.md#-精选-projects)


<a id="两种-agent-action-路线对照"></a>
## 两种做法差在哪里

| 做法 | 模型怎么请求做事 | 哪些框架这样做 |
|---|---|---|
| **JSON tool** | 回一段 JSON：`{"name": "tool_x", "arguments": {...}}` | OpenAI function calling、LangGraph、CrewAI |
| **CodeAct** | 直接写一段 Python，由框架执行 | Hugging Face Smolagents |

还记得 [C1 练习 3](../../stage-3/03-react-from-scratch/README.zh-Hans.md) 怎么算台北和纽约的人口比吗？当时模型用 JSON 请求程序查人口、做除法。这次用 **CodeAct**，让模型自己写 Python 算同一道题。运行前先想想，这段程序需要读取你电脑上的哪些文件？

<a id="怎么跑--两条路径"></a>
## 怎么跑 — 两种版本

> ⚠️ **每个练习都需要单独的 Python 3.11 虚拟环境（`.venv`）。** 不同框架可能需要不同版本的依赖包。请只安装这道题的 `requirements.txt`，不要合并其他练习的依赖清单。

离线测试 `test.py` 和 `test_anthropic.py` 都不用启动 Docker。要运行本地版或云端版，先启动 Docker，确认 `docker version` 成功。接着运行 `test_docker_smoke.py` 检查容器。
>
> 模型写的程序只能在容器里运行，别直接在主机上运行。这个示例容器仍可能联网，请把密码和私密数据留在容器外。

<a id="path-a默认本机免费"></a>
### 本地版（默认、免费）

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
ollama pull qwen2.5:3b
docker version
.\.venv\Scripts\python.exe test_docker_smoke.py
.\.venv\Scripts\python.exe starter.py
```

**C3 的费用**　在本地做这一道题或做完全部五道题，模型 API 费用都是 **$0**。Docker 也会占用电脑资源。小模型有时得多改几次，所以示例把步数上限 `max_steps` 设为 4。

<a id="path-banthropic比较云端结果"></a>
### 云端版（Anthropic、拿来比较）

如果改用云端版，这道题默认用的是 `anthropic/claude-haiku-4-5-20251001`。按[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)，每百万个输入 token 收 1 美元，每百万个输出 token 收 5 美元。假设一次输入 2,000 个 token、输出 1,000 个，这次约花 `(2,000 × 1 + 1,000 × 5) ÷ 1,000,000 = US$0.007`。

CodeAct 可能分几步完成任务，每次请求模型回答都会计费。第一次试这道题，可以先预留 **US$0.10**，实际费用取决于用量。想算这一章花了多少钱，可以把五道题的云端费用加起来，重试也要算进去。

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
docker version
./.venv/bin/python test.py
./.venv/bin/python test_docker_smoke.py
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

价格公式：`input_tokens / 1,000,000 × $1 + output_tokens / 1,000,000 × $5`。

官方来源：[Secure code execution](https://huggingface.co/docs/smolagents/tutorials/secure_code_execution)｜[Python executors](https://huggingface.co/docs/smolagents/reference/python_executors)｜[Docker port publishing](https://docs.docker.com/engine/network/port-publishing/)｜[Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<small>依赖包与官方链接查核：2026-08-28 UTC。</small>
</details>

## 不花钱验证程序逻辑

```powershell
.\.venv\Scripts\python.exe test.py # 只放行四则运算和指定的工具，并检查容器的限制
.\.venv\Scripts\python.exe test_anthropic.py # 云端版的设置，安全限制相同
```

这两个离线测试**不会**运行模型写的代码，也不需要开 Docker。`test_docker_smoke.py` 要自己动手跑：它会真的启动容器，确认主机连得上，而且控制用的端口只开给自己的电脑（`127.0.0.1`）。先确定 `docker version` 成功再跑。这个容器还是可以上网，测试通过不代表它已经断网。

## CodeAct 是怎么运作的

模型不回 JSON，而是**回一段 Python 代码**：

````
（你）Find Taipei population, divide by NYC, give ratio.

（模型回答）
```python
pop_taipei = lookup_fact(query="Taipei population") # 2602000
pop_nyc = lookup_fact(query="New York population") # 8336000
ratio = calculator(expression=f"{pop_taipei}/{pop_nyc}") # 0.3121
print(ratio)
```

（Smolagents 运行这段代码，把 print 的结果交回给模型）
````

这份示例把代码放进 Docker 容器运行，并加上几道限制。控制用的端口只开给自己的电脑（`127.0.0.1`）；多余的系统权限都拿掉，也不能提升权限；内存、进程数和步数都有上限。但是容器**仍可能连到外部网络，或主机上的其他服务**，所以它只适合练习，不能直接拿去上线。真的要运行来路不明的代码，还要用防火墙挡住对外连接，或改用专门隔离的远程沙箱。

## CodeAct vs JSON tool 对照

| 比什么 | JSON tool | CodeAct |
|---|---|---|
| 模型回什么 | 一段 JSON | 一段 Python |
| 怎么记住中间结果 | 程序把工具结果写进对话记录 | 存进变量（`pop_taipei = ...`） |
| 要算好几步时 | 模型看完工具结果，再决定下一步 | 一次写好几行 |
| 每一轮的 tokens | 较少 | 较多，因为代码比较长 |
| 小模型做得来吗 | 比较容易，格式固定 | 比较难，要写出能跑的 Python |
| 出错时看哪里 | 每次工具调用的内容 | 代码的运行记录 |
| 安全 | 只准用列出的工具，并检查参数 | 当成不可信的代码：要隔离、限制权限和资源 |
| 适合 | 一步就好、范围清楚的事 | 要算好几步、要用到中间结果的事 |

**Hugging Face 的理由**：代码可以把几个动作组在一起重复使用，也能把前一步的结果存起来，交给下一步。

<a id="两个-path-观察重点"></a>
## 两种版本的观察重点

| 看什么 | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| 写的 Python 能不能跑 | 用同一组测试题 | 用同一组测试题 |
| 有没有重复使用变量 | 看运行记录 | 看运行记录 |
| 比例算对了吗 | 核对最后的数字 | 核对最后的数字 |
| 做了几步 | 最多 4 步（`max_steps=4`） | 最多 4 步（`max_steps=4`） |
| 模型 API 费用 | 看 tokens 和步数 | $0 |

**这题的重点**：CodeAct 会执行模型写的代码，所以比 JSON 工具多一种风险。先别猜哪个模型或做法比较好，用相同的任务比较成功率、步数、成本和安全限制。

## 常见坑

- **函数的说明文字（docstring）也是提示**：Smolagents 会把 `@tool` 函数的 docstring 交给模型看。写得不清楚，模型就不知道什么时候该用它
- **以为放进 Docker 就安全了**：这份示例只是缩小权限。上线前还要检查容器里装了什么、有哪些权限、连得到哪里、资源上限和运行记录
- **`max_steps` 不够用**　可以先查是哪一步一直重复。调高上限可能多花钱，程序也可能继续重复同一个操作。
- **模型写的程序有语法错误**：Smolagents 会把错误交回给模型改，但会多用几步。要不要换模型，看测试结果再决定

## 想看更聪明的答案？

```powershell
$env:MODEL="anthropic/claude-sonnet-5"; .\.venv\Scripts\python.exe starter_anthropic.py
$env:MODEL="qwen2.5:7b"; .\.venv\Scripts\python.exe starter.py
```

`MODEL` 会一直留在这个终端。想换回默认，执行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="qwen2.5:7b"` 设置，用 `unset MODEL` 换回默认。

## 延伸

- **多加几个工具**：在函数上面加 `@tool` 就好，Smolagents 会自己读 docstring 当说明
- **换成 `ToolCallingAgent`**：Smolagents 也能用 JSON 调用工具，拿同一题比一次
- **改用 Hugging Face 的在线模型**：用 `InferenceClientModel`，就不必在自己的电脑跑 Ollama
- **看 [Anthropic Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)**：Anthropic 建议先用最简单的做法，真的需要才加复杂度
