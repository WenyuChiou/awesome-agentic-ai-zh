<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 4：同一题，问不同的模型（Claude / GPT / Gemini）

对应 [Stage 1 — 认识语言模型](../../../stages/01-llm-basics.zh-Hans.md) 练习 4。
> 🎓 在项目的 `examples/stage-1/04-cross-provider` 文件夹打开终端，按下面的命令装好依赖包，先运行离线测试。只改一个地方，再重新运行测试。文件不需要重命名，也不需要重写整份代码。想看模型怎么回答，再设一把云端密钥，或照后面的本地版加上 Ollama。[怎么用这份教材](../../../docs/HOW_TO_USE.zh-Hans.md)

## 为什么要比较

请 Claude、GPT 和 Gemini 回答同一个问题。通用人工智能（AGI）和只能处理特定任务的 AI（narrow AI）有什么不同？收到至少两份回答，就可以比较。

- 哪一份先给定义？哪一份先举例？
- 哪一句最能说清楚两者的差别？
- 哪些例子有帮助？哪里还看不懂？

再看每份回答上方的三个数字。`latency` 是等待的毫秒数，`in` 和 `out` 分别是输入和输出的 token 数。换个问题，结果也可能不同。

## 怎么跑

**预算**　这个程序会向所有已设置密钥的服务各提问一次。只想比较两家，可以先确认当前终端窗口只设置了这两个服务的密钥。这一章如果只用本地的 Ollama，模型 API 费用是 US$0，仍会占用电脑资源、消耗电力。如果也试了云端版，整章的费用要把各家的请求和重试都算进去。

下面用云端模型。没有云端密钥的话，可以先做后面的[本地版](#path-a)，用自己电脑上的 Ollama。

```powershell
pip install -r requirements.txt
python test.py
```

有一家的密钥就能试跑。想比较两家的回答，可以分别运行这两家的命令。程序会跳过没设置密钥的服务。看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

**PowerShell**

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
$env:OPENAI_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'OpenAI API key' -AsSecureString)).Password
```

```powershell
$env:GOOGLE_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Google API key' -AsSecureString)).Password
```

<details markdown="1">
<summary>macOS／Linux 怎么用 Bash 设置密钥？</summary>

如果用 Mac，可以先输入 `bash` 再按 Enter，切换到 Bash。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
read -r -s -p 'OpenAI API key: ' OPENAI_API_KEY && export OPENAI_API_KEY
```

```bash
read -r -s -p 'Google API key: ' GOOGLE_API_KEY && export GOOGLE_API_KEY
```

</details>

在同一个窗口运行练习。

```powershell
python starter.py
```

- **用 `uv` 装 Python** 跳过 `pip` 那行，把 `python` 都换成 `uv run --python 3.12 --with-requirements requirements.txt python`。

预期看到（样本）：

```
prompt: 用 1-2 句话解释 AGI 跟 narrow AI 的差别。
============================================================
⚠ skip call_gemini（没有设置这一家的密钥）

[Anthropic / claude-haiku-4-5]  latency=823ms  in=21 out=58
AGI（通用人工智能）能跨领域学习与解题；narrow AI 只擅长单一任务...

[OpenAI / gpt-6-luna]  latency=612ms  in=24 out=49
Narrow AI 专精于特定任务（如下棋、辨识）、AGI 则具备...

✅ 练习 4 完成：收到 2 份回答。可以看看回答内容、等待时间和用量。
```

想估算这次花了多少钱？可以按[比较费用](#延伸)的方法，把 `in` 和 `out` 的用量换算成美元。

这道题用 [Gemini 3.6 Flash](https://aistudio.google.com/docs/models/gemini-3.6-flash) 时，[回答和思考的用量](https://aistudio.google.com/docs/thinking)都算输出。假设回答用了 50 个 token，思考用了 30 个，程序会显示 `out=80`。用[输出单价](https://aistudio.google.com/docs/pricing#gemini-3.6-flash)估算时，这 30 个已经算进去了。如果看到 `out=?`，说明用量不完整，这次就先不估算。

<small>Gemini 3.6 Flash 型号与输出计费核对 · 2026-12-29 UTC · [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) 型号核对 · 2027-01-01 UTC · 没有实际调用</small>

## 不花钱验证程序逻辑

```powershell
python test.py
```

这 6 项测试都能离线运行。需要模型回答的地方会用模拟数据。有些测试会特意不设置密钥，所以看到 `⚠ skip` 很正常。下面列出通过的项目，最后一行会显示 `🎉 all pass`。

```
✅ test_skip_when_no_key
✅ test_compare_returns_only_valid_replies
✅ test_reply_dataclass_shape
✅ test_compare_one_provider_set
✅ test_openai_request_uses_reasoning_model_limit
✅ test_gemini_output_includes_thinking_once
```

<a id="程序结构走查"></a>
## 程序在做什么

| 段 | 在做什么 |
|---|---|
| `Reply` | 三家返回的格式都不同。这里整理成同样的几个字段，例如回答、用了多少词元、等了多久 |
| `call_claude / call_openai / call_gemini` | 各问一家。没有密钥就返回 `None` |
| `compare(prompt)` | 三家各问一次，跳过 `None`，把收到的回答排成清单 |
| `__main__` | 打印对照表，再做自我验证 |

## 常见坑

1. **三家的写法不一样**：Anthropic 用 `messages.create`、OpenAI 用 `chat.completions.create`、Google 用 `models.generate_content`。先整理成同样的字段，才能放在一起比。
2. **词元（token）的字段名称不同**：Anthropic 是 `input_tokens / output_tokens`，OpenAI 是 `prompt_tokens / completion_tokens`，Google 是 `prompt_token_count / (candidates_token_count + thoughts_token_count)`。
3. **少一把密钥就整个停掉**：没设密钥的那家跳过就好。正式上线时也一样，一家连不上，其他家还要能回答。
4. **没记下等待时间**：跑完才想比谁快，已经来不及。正式上线后，可以靠这个数字决定先问哪一家。
5. **昨天能跑，今天说找不到模型**：型号会停用。这道题原本用 `gpt-5-mini`，OpenAI 在 2026-12-11 停用它。官方建议改用 `gpt-6.1-terra`。这道题只问一句话，所以选了更便宜的 `gpt-6-luna`。遇到这种错误，可以先查[官方的停用清单](https://developers.openai.com/api/docs/deprecations)，再挑一个还能用的型号。

## 想加更多家？

OpenRouter、Mistral、Cohere、Groq 等服务也有和 OpenAI 兼容的网址，但不是换掉 `base_url` 就一定能用。还要核对型号、登录方式、支持的参数、工具格式（tool schema）、返回字段（response／usage）、速率限制和错误信息：

```python
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"],
)
```

<a id="path-a"></a>

<a id="-path-b--加上本机-ollama-当第-4-家对照"></a>
## 🦙 本地版：加上 Ollama 当第 4 家对照

先打开 Ollama，再执行 `ollama pull gemma4:e4b` 下载模型。

打开 `starter.py`，把下面这段粘贴在 `def compare` 的上面。它和 `call_openai` 很像，只是换了网址、模型和回答长度的设置。

```python
def call_ollama(prompt: str) -> Reply | None:
    """问本地的 Ollama。没打开就返回 None，程序会跳过它。"""
    import requests
    try:
        requests.get("http://localhost:11434/api/tags", timeout=2)
    except Exception:
        return None  # Ollama 没跑
    from openai import OpenAI
    client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    t0 = time.time()
    r = client.chat.completions.create(
        model="gemma4:e4b",
        max_tokens=200,
        reasoning_effort="none",  # 先关掉思考，不然 200 个 token 可能在回答前就用完
        messages=[{"role": "user", "content": prompt}],
    )
    return Reply(
        provider="Ollama-local",
        model="gemma4:e4b",
        text=r.choices[0].message.content or "",
        in_tokens=r.usage.prompt_tokens,
        out_tokens=r.usage.completion_tokens,
        latency_ms=int((time.time() - t0) * 1000),
    )
```

接着在 `compare()` 找到 `for fn in (call_claude, call_openai, call_gemini):`，在 `call_gemini` 后面加上 `, call_ollama`。保存后再跑一次 `python starter.py`。

一个云端密钥都没有，也会看到 Ollama 的回答。看到 `⚠ skip call_ollama`，说明 Ollama 还没打开。

本地不用付 API 费用，但会花下载空间、电力和等待时间。哪个更快、答得更好，要在你的电脑上用同一题试过才知道。

## 延伸

- **比较费用**　可以参考 [Stage 1 计价练习](../../../stages/01-llm-basics.zh-Hans.md#练习-3pricing--latency) 里的 `PRICING`。填入各模型的输入和输出单价，再加一列显示预估费用（美元）。
- **多跑几次再比**：在 `compare()` 里加一个循环，同一题问五次，看等待时间差多少。
- **请另一个模型打分**：让第四个模型给每份回答打分。做法在 [C4 的选做练习](../../stage-7/02-eval/README.zh-Hans.md)。
