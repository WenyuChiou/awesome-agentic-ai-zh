<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Core exercise: Put an agent behind FastAPI and Docker

The service exposes two HTTP endpoints. Use `/health` to check that the service is running and `/chat` to ask the model a question and get its answer.

Pairs with core exercise 4 in [C4 — Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable](../../../stages/07-multi-agent-production.en.md). Complete Eval, Observability, and Safe Execution first, then make the service available to others.

## 🎯 Learning goals

- Use **Pydantic** to reject blank or oversized text and excessive `max_tokens`.
- When `/health` returns `ok`, the program is running (**liveness**). It never calls the model, so you still don’t know whether the service can handle real requests (**readiness**).
- Reduce risk with a non-root container, loopback port, and read-only filesystem.

## Run the tests without starting a server

The first command uses `uv` to create a Python 3.11 environment for this exercise. If you need to [install `uv`](../../../resources/setup-guide.en.md#install-python), reopen your terminal afterwards and check that `uv --version` prints a version number.

Open PowerShell in `examples/stage-7/05-deploy` and run these commands in order. On macOS or Linux, use the [macOS/Linux commands](#macos-linux).

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

Two `🎉` messages mean the offline tests cover 200, 422, 429, 502, 503, and input boundaries. TestClient opens no real network port.

**C4 costs**　Running one exercise or all six locally costs **$0** in model API fees. If you also try cloud versions, add the charges for all calls across the chapter, including any repeats.

<details markdown="1">
<summary>Local · Send questions from FastAPI to Ollama</summary>

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
ollama pull qwen3.5:4b
.\.venv\Scripts\python.exe -m uvicorn starter:app --host 127.0.0.1 --port 8000
```

The server keeps running. Open another PowerShell window and send a question:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/chat `
  -ContentType "application/json" `
  -Body '{"message":"Explain an agent in one sentence.","max_tokens":100}'
```

Check whether `answer` addresses the question. Use `request_id` to find the same request in the server logs. Ollama charges no model API fee. Hardware, electricity and time still have costs.

</details>

<details markdown="1">
<summary>Cloud · Send questions from FastAPI to Anthropic</summary>

If the local server is running, stop it with Ctrl+C first. Both versions use port `8000`. You can try the same question with the cloud version.

Checking `/health` makes no model call. Each valid request to `/chat` asks the model for a reply and incurs usage charges.

The default model is `claude-haiku-4-5-20251001`. At [standard rates](https://platform.claude.com/docs/en/about-claude/pricing), a million input tokens cost US$1 and a million output tokens cost US$5.

For a dedicated practice account, consider setting a low [monthly spending limit](https://platform.claude.com/docs/en/api/rate-limits), such as US$1 if your account allows it. On a shared account, check the budget with the administrator first. Changing the limit can affect everyone.

<small>Model and rates checked · 2026-12-29 UTC</small>

**PowerShell** At the prompt, paste your key and press Enter. Your input stays hidden.

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe -m uvicorn starter_anthropic:app --host 127.0.0.1 --port 8000
```

```text
estimated cost = (input_tokens × $1 / 1M) + (output_tokens × $5 / 1M)
```

</details>

<a id="macos-linux"></a>
<details markdown="1">
<summary>Commands for macOS and Linux</summary>

Run the tests, then try it with Ollama. The local version has no model fees.

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
./.venv/bin/python test_anthropic.py
ollama pull qwen3.5:4b
./.venv/bin/python -m uvicorn starter:app --host 127.0.0.1 --port 8000
```

The service keeps running. Open another terminal and send a question:

```bash
curl -s -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Explain an agent in one sentence.","max_tokens":100}'
```

To try Claude, press Ctrl+C in the local server’s terminal to free port `8000`. Set your key and start the cloud server, then send the request above again. This request is billed by usage.

**Bash** On a Mac, type `bash` and press Enter to start Bash. At the prompt, paste your key and press Enter. Your input stays hidden.

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python -m uvicorn starter_anthropic:app --host 127.0.0.1 --port 8000
```

</details>

## Five important terms

- **Endpoint**: one entry offered by a service, such as `POST /chat`.
- **Schema validation**: checks input shape and limits first; invalid input receives 422.
- **Liveness** tells you the program is running. The `model` field in `/health` gives the configured model name.
- A **request ID** lets you trace a request. The `chat()` handler logs the ID and timing without the full prompt.
- **Non-root container**: the process is not the container administrator, reducing some possible damage.

| Situation | HTTP code | What the client should do |
|---|---:|---|
| Answer returned | 200 | use the answer |
| Input is missing or outside limits | 422 | fix the request; do not retry unchanged data |
| Provider rate limit | 429 | wait and follow `Retry-After` or backoff |
| Model returns an empty answer | 502 | record it, then retry a bounded number of times or ask a human |
| Upstream connection fails | 503 | retry later, with a limit |
| Unexpected program error | 500 | alert and fix the program |

## Change one thing

In the local `/chat` request, change `max_tokens` from `100` to `1001`. The limit is `1000`, so expect `422`. Check the status code in the server terminal.

**Did the request reach the model?** Both versions of `test_chat_rejects_excessive_max_tokens` check only for `422`, which establishes that the input was rejected. To check the call count as well, you could wrap the request in `test.py` with `patch("starter.agent_call")` and use `assert_not_called()` on the mock to verify 0 calls.

## Success check

- [ ] I can find the status and model name in `health()` and verify that `/health` calls neither Ollama nor Anthropic.
- [ ] A blank message, 4,001 characters, and `max_tokens=1001` are rejected.
- [ ] Logs have a request ID but no full user prompt or API key.
- [ ] You know these Docker settings reduce risk; do not treat them as a sandbox.

<details markdown="1">
<summary>Start Docker with safer teaching defaults</summary>

```powershell
docker build -t stage7-agent-api .
```

Local version (Ollama):

```powershell
docker run --rm --read-only --tmpfs /tmp `
  -p 127.0.0.1:8000:8000 `
  -e OLLAMA_API_BASE=http://host.docker.internal:11434/v1 `
  stage7-agent-api
```

Cloud version (Anthropic):

```powershell
docker run --rm --read-only --tmpfs /tmp `
  -p 127.0.0.1:8000:8000 `
  -e ANTHROPIC_API_KEY `
  stage7-agent-api `
  uvicorn starter_anthropic:app --host 0.0.0.0 --port 8000
```

On macOS or Linux, use these two blocks. The first connects to Ollama on your computer. The second uses Claude.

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

On Linux, Ollama accepts only local connections by default, so the container can’t reach it. First set `OLLAMA_HOST` as described in the [Ollama FAQ](https://docs.ollama.com/faq), and block outside connections with a firewall.

These settings provide a non-root user, loopback port, and read-only filesystem. Do not treat them as a sandbox; they do not add TLS, authentication, authorization, rate limiting, egress policy, or a secret manager.

</details>

<details markdown="1">
<summary>Common issues and what to check before launch</summary>

- Add authentication, authorization, TLS, and rate limiting before exposing the service.
- Keep liveness cheap. If you need readiness, build a separate dependency check with a timeout and caching.
- Store API keys in a secret manager or protected environment variables, never in an image, program, or README.
- Set request-body, concurrency, timeout, retry, and daily token limits.
- For streaming, use SSE or WebSocket and handle interruption and cancellation.
- Scan the image and Python dependencies, then pin reproducible versions before production deployment.

</details>

## 📚 Required reading and learning resources

- ⭐⭐⭐⭐⭐ [FastAPI official tutorial](https://fastapi.tiangolo.com/tutorial/): primary documentation for schemas, errors, dependencies, and deployment.
- ⭐⭐⭐⭐⭐ [Dockerfile best practices](https://docs.docker.com/build/building/best-practices/): build smaller, updateable, non-root images.
- ⭐⭐⭐⭐⭐ [Docker port publishing](https://docs.docker.com/engine/network/port-publishing/): understand why `127.0.0.1:8000:8000` is more conservative than publishing on every interface.
- ⭐⭐⭐⭐ [`awesome-harness-engineering`](https://github.com/ai-boost/awesome-harness-engineering): explore additional harness patterns.
- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) shows how a travel assistant uses FastAPI in **Section 13.1**. You can follow a user’s question through the code to find the step that checks the incoming data.

See the full list in [C4 curated projects](../../../stages/07-multi-agent-production.en.md#-curated-projects).

<small>Packages, deployment documents, and links checked: 2026-08-28 UTC.</small>
