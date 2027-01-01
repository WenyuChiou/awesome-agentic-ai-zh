<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 5：错误处理与自动重试

对应 [Stage 1 — 认识语言模型](../../../stages/01-llm-basics.zh-Hans.md) 练习 5。
> 🎓 在项目的 `examples/stage-1/05-error-handling` 文件夹打开终端，按下面的命令装好依赖包，先运行离线测试。只改一个地方，再重新运行测试。文件不需要重命名，也不需要重写整份代码。想看模型怎么回答，再启动本地模型。[怎么用这份教材](../../../docs/HOW_TO_USE.zh-Hans.md)

## 为什么这题重要

在 C1 之后的章节，助手可能要多次调用 API。遇到错误时，先找出原因，再决定要不要重试。

- 请求过于频繁（Rate limit，429）。先查看服务的用量限制。
- 连接突然中断（connection reset）。先确认网络已恢复。
- 验证失败（401）。检查 API 密钥是否正确，换过密钥后也要更新设置。
- 请求有误（400）。可能是对话记录太长，先看错误信息怎么说。

**什么时候值得重试？** 暂时超出速率限制或网络中断，可以等一下再试。密钥错误或内容太长，就要先修正请求。

<a id="怎么跑--两条路径"></a>
## 怎么跑 — 两种版本

<a id="path-a默认本机免费"></a>
### 本地版（默认，免费）

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

`starter.py` 会先尝试连接一个没有响应的端口。看到 `APIConnectionError` 是预期结果。接着，程序会连接 Ollama，请模型回复一个表情符号。这次收到回复了吗？

```powershell
pip install -r requirements.txt
python test.py
ollama pull gemma4:e4b
python starter.py
```

**预算**　程序最后会把一段很长的文字交给 Ollama，看看它怎么处理。这一章如果只用本地的 Ollama，模型 API 费用是 US$0，仍会占用电脑资源、消耗电力。如果也试了云端版，整章的费用要把各家的请求和重试都算进去。

用 `uv` 装 Python 的话，跳过 `pip` 那行，把 `python` 都换成 `uv run --python 3.12 --with-requirements requirements.txt python`。

<a id="path-banthropic想看真实-cloud-错误"></a>
### 云端版（Anthropic，看真的出错时的样子）

云端版会先故意使用错误的密钥。看到 `AuthenticationError` 后，程序才会用你设置的密钥请模型回一个表情符号。最后再测试过长的输入。

**预算**　情境 2 会请 `claude-haiku-4-5` 回一个表情符号。[Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) 的[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)是每百万个输入 token 1 美元、每百万个输出 token 5 美元。

假设这次输入 100 个 token、输出 30 个，费用约为 `(100 × 1 + 30 × 5) ÷ 1,000,000 = US$0.00025`。同样用量跑两次约 US$0.0005。这只算情境 2。整个练习的费用，要把每一笔收费加起来，重试时产生的费用也算。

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

本地版会打印类似这样的结果：

```
[情境 1] 故意连到一个没人回应的端口
  ✅ 抓到 APIConnectionError
  💡 上线时：等一下再试。网络中断通常是暂时的

[情境 2] 正常问一次，失败会自动重试（要先打开 Ollama）
  ✅ 成功，收到回答：👋

[情境 3] 内容太长，超过模型一次读得下的量
  ⚠ Ollama 没有报错，可能直接切掉了一部分。云端通常会回 400

✅ 练习 5 完成：连接中断可以重试，密钥错误要先修正。费用 $0
```

<a id="不花钱验证程序逻辑不需真的断网"></a>
## 不花钱测试（不用真的断网）

```powershell
python test.py            # 测本地版
python test_anthropic.py  # 测云端版
```

6 个 test 都用 `unittest.mock` 做出假错误，等待时间也是假的，马上就跑完。中间的 `⚠ attempt … fail` 就是这些假错误，不用处理。

```
✅ test_no_retry_when_success_first_time
✅ test_retry_on_connection_error_then_success
✅ test_retry_on_rate_limit
✅ test_raise_after_max_attempts
✅ test_no_retry_on_auth_error
✅ test_exponential_backoff_delays

🎉 all pass — 該重試的有重試，不該重試的馬上停
```

> **为什么先用本地练习？** 本地的 Ollama 没有用量限制，看不到真的 429 错误。测试改用假错误，马上就能重现，也不用花钱。

<a id="程序结构走查"></a>
## 程序在做什么

| 段 | 在做什么 |
|---|---|
| `RETRIABLE = (APIConnectionError, RateLimitError)` | 只有这两种错误值得重试，其他的直接停 |
| `with_retry(fn, ...)` | 失败后等 1、2、4 秒再试（各加一点随机时间），最多重试 3 次 |
| `demo_bad_key()` | 故意出错。本地版连到没人响应的端口，云端版用错的密钥 |
| `demo_with_retry()` | 正常问一次，应该第一次就成功 |
| `demo_too_long_prompt()` | 丢一段超长的内容，看会发生什么 |

<a id="两个-sdk-的-exception-class-对应表"></a>
## 两个 SDK 的错误名称对照

| Anthropic SDK | OpenAI SDK（Ollama 也用这个） | 意思 | 要重试吗？ |
|---|---|---|---|
| `anthropic.APIConnectionError` | `openai.APIConnectionError` | 网络连不上 | ✅ |
| `anthropic.RateLimitError` | `openai.RateLimitError` | 请求太频繁（429） | ✅ |
| `anthropic.AuthenticationError` | `openai.AuthenticationError` | 密钥错误（401） | ❌ |
| `anthropic.APIStatusError` | `openai.APIStatusError` | 其他 HTTP 错误 | 看状态码 |

两边的错误名称一样，重试的写法也相同。换 SDK 时，改 `import` 那几行就好。

## 常见坑

1. **不分错误一律重试**：密钥打错（401）时，试几次都还是 401，只是白等。所以程序用 `RETRIABLE` 列出值得重试的错误。
2. **大家同时重试**：1000 个程序同时被挡，1 秒后又一起重试，就会再被挡一次。用 `random.uniform(0, 0.3)` 让每个程序多等一点点，时间就会错开（jitter）。
3. **先算要等多久。** 本例的 `max_attempts=4` 包含第一次尝试，最多再试 3 次。假设改成重试 8 次，从 1 秒起，每次等候时间加倍，光是等待就要 `1+2+4+8+16+32+64+128 = 255` 秒，还没算随机增加的时间（jitter）。
4. **没记下试了几次**：正式上线时，把重试次数记下来，突然变多就发通知。这样才知道服务出了问题。
5. **没看 `Retry-After`**：被限速时，服务会在这个字段告诉你要等多久。SDK 会自动处理。自己写重试时别漏掉。

## 延伸

- **换一种随机等待**：试试 [decorrelated jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)，每个程序等的时间会更分散。
- **连续失败就先停一阵子**：这种做法叫断路器（circuit breaker）。连续失败几次后，先暂停调用。
- **改用 [tenacity](https://github.com/jd/tenacity)**：正式上线时，用现成的依赖包比自己写重试可靠。
- **不同错误等不同时间**：429、500、502、503 可以分开设置。
- **工具出错怎么办？** 看 [C1 的错误处理示例](../../stage-3/05-error-handling/)。把错误整理好交给模型，让它决定下一步。
