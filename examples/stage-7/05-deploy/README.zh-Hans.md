<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 核心练习：把 Agent 放进 FastAPI 与 Docker

这个服务有两个可以通过 HTTP 调用的网址（端点）。用 `/health` 检查服务有没有在运行。用 `/chat` 发送问题，取得模型的回答。

对应 [C4 — Agent 上线工程：可测、可看、可停、可恢复](../../../stages/07-multi-agent-production.zh-Hans.md) 核心练习 4。先完成 Eval、Observability 与 Safe Execution，再把服务交给别人使用。

## 🎯 学习目标

- 用 **Pydantic** 挡住空白、过长文字与过大的 `max_tokens`。
- `/health` 返回 `ok`，表示程序还在运行（**liveness**）。它没有调用模型，所以还不知道服务能不能处理真实请求（**readiness**）。
- 用非 root container、loopback port 与 read-only filesystem 缩小风险。

## 先跑不开 Server 的测试

第一行用 `uv` 为这道题创建独立的 Python 3.11 环境。如果还没装过 `uv`，先按[环境准备](../../../resources/setup-guide.zh-Hans.md#install-python)里的步骤安装，重新打开终端后运行 `uv --version`，看看有没有显示版本号。

在 `examples/stage-7/05-deploy` 文件夹打开 PowerShell，依次运行以下命令。macOS／Linux 请用[另一组命令](#macos-linux)。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

看到两份 `🎉`，代表 200、422、429、502、503 与输入界线都有离线测试。TestClient 不会开真实网络 port。

**C4 的费用**　在本地做这道题或做完全部六道题，模型 API 费用都是 **$0**。如果也试了云端版，这一章的费用就是每次调用的费用总和，重复运行的也算。

<details markdown="1">
<summary>本地版｜让 FastAPI 把问题交给 Ollama</summary>

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
ollama pull qwen3.5:4b
.\.venv\Scripts\python.exe -m uvicorn starter:app --host 127.0.0.1 --port 8000
```

服务会一直开着。另开一个 PowerShell，发送问题：

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/chat `
  -ContentType "application/json" `
  -Body '{"message":"请用一句话解释 Agent。","max_tokens":100}'
```

收到回复后，先看 `answer` 是否回答了问题，再用 `request_id` 对照服务器日志。Ollama 不收模型 API 费，硬件、电力和时间仍有成本。

</details>

<details markdown="1">
<summary>云端版｜让 FastAPI 把问题交给 Anthropic</summary>

如果本地版还在运行，可以先按 Ctrl+C 停下来。两个版本都用端口 `8000`。接下来可以用上面同一个问题试试云端版。

只查 `/health` 不会调用模型。每次把问题发到 `/chat` 并通过检查后，程序才会请模型回答，按用量计费。

这道题默认用 `claude-haiku-4-5-20251001`。按[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)，每百万个输入 token 收 1 美元，每百万个输出 token 收 5 美元。

如果这个账号只用来练习，建议先设置较低的[每月支出上限](https://platform.claude.com/docs/en/api/rate-limits)。例如账号允许的话，可以先设为 1 美元。如果用的是共享账号，建议先和管理员确认预算，以免调整上限影响其他人。

<small>模型与费率核查 · 2026-12-29 UTC</small>

**PowerShell** 看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe -m uvicorn starter_anthropic:app --host 127.0.0.1 --port 8000
```

```text
估算费用 = (input_tokens × $1 / 1M) + (output_tokens × $5 / 1M)
```

</details>

<a id="macos-linux"></a>
<details markdown="1">
<summary>macOS／Linux 指令</summary>

先跑测试，再用 Ollama 试一次。本地版不花模型费。

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
./.venv/bin/python test_anthropic.py
ollama pull qwen3.5:4b
./.venv/bin/python -m uvicorn starter:app --host 127.0.0.1 --port 8000
```

服务会一直开着。另开一个终端，发送问题：

```bash
curl -s -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"请用一句话解释 Agent。","max_tokens":100}'
```

想换成 Claude 试试，可以在启动本地版的终端按 Ctrl+C，释放端口 `8000`。设置密钥并启动云端版后，再发送一次上面的请求，会按用量计费。

**Bash** 如果用 Mac，可以先输入 `bash` 再按 Enter，切换到 Bash。 看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python -m uvicorn starter_anthropic:app --host 127.0.0.1 --port 8000
```

</details>

## 五个重要词

- **Endpoint**：服务对外提供的一个入口，例如 `POST /chat`。
- **Schema validation**：先检查输入形状与范围，不合规就回 422。
- **Liveness** 用来确认程序还在运行。`/health` 里的 `model` 只列出设置的模型名称。
- **Request ID** 是每次请求的编号。你可以用它查到 `chat()` 这次花了多长时间。日志里不会留下完整的提示词。
- **Non-root container**：container 内的程序不是系统管理员，能减少部分伤害。

| 状况 | HTTP code | 调用端怎么做 |
|---|---:|---|
| 成功回答 | 200 | 使用答案 |
| 输入缺少或超出范围 | 422 | 修正 request，不要重试原数据 |
| 供应商限流 | 429 | 等候并依 `Retry-After`／backoff 重试 |
| 模型回空答案 | 502 | 记录并有限次重试或转人工 |
| 上游连接失败 | 503 | 稍后有限次重试 |
| 未预期的程序错误 | 500 | 告警并修程序 |

## 只改一件事

在本地版的 `/chat` 请求里，把 `max_tokens` 从 `100` 改成 `1001`。上限是 `1000`，所以应该收到 `422`。可以在服务器窗口核对状态码。

**模型收到请求了吗？** 两份测试都有 `test_chat_rejects_excessive_max_tokens`。看到 `422`，只知道这份输入被拒绝了。程序会不会已经问过模型？想确认调用次数，可以在 `test.py` 中用 `patch("starter.agent_call")` 模拟模型调用。发送同一份请求后，用 `assert_not_called()` 确认调用次数为 0。

## 成功检查

- [ ] 我能在 `health()` 里找到返回的状态和模型名称，确认 `/health` 没有调用 Ollama 或 Anthropic。
- [ ] 空白 message、4,001 字符和 `max_tokens=1001` 都被拒绝。
- [ ] Log 有 request ID，但没有完整用户 Prompt 或 API key。
- [ ] 你知道 Docker 设置只能降低风险，并不是完整的 sandbox。

<details markdown="1">
<summary>用较安全的默认值启动 Docker</summary>

```powershell
docker build -t stage7-agent-api .
```

本地版（Ollama）：

```powershell
docker run --rm --read-only --tmpfs /tmp `
  -p 127.0.0.1:8000:8000 `
  -e OLLAMA_API_BASE=http://host.docker.internal:11434/v1 `
  stage7-agent-api
```

云端版（Anthropic）：

```powershell
docker run --rm --read-only --tmpfs /tmp `
  -p 127.0.0.1:8000:8000 `
  -e ANTHROPIC_API_KEY `
  stage7-agent-api `
  uvicorn starter_anthropic:app --host 0.0.0.0 --port 8000
```

macOS／Linux 用这两段。第一段连到本机的 Ollama，第二段用 Claude。

```bash
docker run --rm --read-only --tmpfs /tmp \
  --add-host=host.docker.internal:host-gateway \
  -p 127.0.0.1:8000:8000 \
  -e OLLAMA_API_BASE=http://host.docker.internal:11434/v1 \
  stage7-agent-api
```

```bash
docker run --rm --read-only --tmpfs /tmp \
  -p 127.0.0.1:8000:8000 \
  -e ANTHROPIC_API_KEY \
  stage7-agent-api \
  uvicorn starter_anthropic:app --host 0.0.0.0 --port 8000
```

在 Linux 上，Ollama 默认只接受本机连接，容器会连不到。先按 [Ollama 说明](https://docs.ollama.com/faq)设置 `OLLAMA_HOST`，并用防火墙挡住外面的连接。

这些设置提供非 root 用户、loopback port 和 read-only filesystem。仍不能把它们当成 sandbox，也不会替你加入 TLS、authentication、authorization、rate limit、egress policy 或 secret manager。

</details>

<details markdown="1">
<summary>常见问题与上线前的准备</summary>

- 对外服务先加 authentication、authorization、TLS 与 rate limit。
- liveness 保持便宜；若需要 readiness，另做有 timeout 和缓存的依赖检查。
- API key 放 secret manager 或受保护的环境变量，不写进 image、程序或 README。
- 设置 request body、并发、timeout、重试与每日 token 上限。
- 需要 streaming 时，用 SSE／WebSocket 并处理中断与取消。
- 正式部署前扫描 image 与 Python dependencies，再锁定可重现版本。

</details>

## 📚 必读与学习资源

- ⭐⭐⭐⭐⭐ [FastAPI 官方教学](https://fastapi.tiangolo.com/tutorial/)：schema、errors、dependencies 与部署的第一手文件。
- ⭐⭐⭐⭐⭐ [Dockerfile best practices](https://docs.docker.com/build/building/best-practices/)：创建较小、可更新且非 root 的 image。
- ⭐⭐⭐⭐⭐ [Docker port publishing](https://docs.docker.com/engine/network/port-publishing/)：理解为什么 `127.0.0.1:8000:8000` 比默认公开所有界面更保守。
- ⭐⭐⭐⭐ [`awesome-harness-engineering`](https://github.com/ai-boost/awesome-harness-engineering)：需要更多 harness pattern 时使用。
- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **13.1 节** 用旅行助手介绍 FastAPI。从用户发出问题开始，看看哪一步负责检查收到的数据。

完整清单见 [C4 精选 Projects](../../../stages/07-multi-agent-production.zh-Hans.md#-精选-projects)。

<small>依赖包、部署文档与链接核查：2026-08-28 UTC。</small>
