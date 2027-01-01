<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 4：同一題，問不同的模型（Claude / GPT / Gemini）

對應 [Stage 1 — 認識語言模型](../../../stages/01-llm-basics.md) 練習 4。
> 🎓 在專案的 `examples/stage-1/04-cross-provider` 資料夾開終端機，照下面的指令裝好套件，先執行離線測試。只改一個地方，再重新執行測試。檔案不需要改名，也不需要整份重寫。想看模型怎麼回答，再設一把雲端金鑰，或照後面的本機版加上 Ollama。[怎麼用這份教材](../../../docs/HOW_TO_USE.md)


## 為什麼要比較

請 Claude、GPT 和 Gemini 回答同一題。通用人工智慧（AGI）和只能處理特定任務的 AI（narrow AI）有什麼不同？收到至少兩份回答，就可以比一比。

- 哪一份先給定義？哪一份先舉例？
- 哪一句最能說清楚兩者的差別？
- 哪些例子有幫助？哪裡還看不懂？

再看每份回答上方的三個數字。`latency` 是等了幾毫秒，`in` 和 `out` 分別是輸入和輸出的 token 數。換個問題，結果也可能不同。

## 怎麼跑

**預算**　這支程式會向所有已設定金鑰的服務各問一次。只想比較兩家，可以先確認這個終端機視窗裡只設了那兩家的金鑰。這一章如果只用本機的 Ollama，模型 API 費用是 US$0，仍會用到電腦資源和電力。如果也試了雲端版，整章的費用要把各家的請求和重試都算進去。

下面用雲端模型。沒有雲端金鑰的話，可以先做後面的[本機版](#path-a)，用自己電腦上的 Ollama。

```powershell
pip install -r requirements.txt
python test.py
```

有一家的金鑰就能試跑。想比較兩家的回答，可以分別執行這兩家的指令。程式會略過沒設金鑰的服務。看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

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
<summary>macOS／Linux 怎麼用 Bash 設定金鑰？</summary>

用 Mac 的話，可以先輸入 `bash` 再按 Enter，切換到 Bash。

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

在同一個終端機視窗執行練習。

```powershell
python starter.py
```

- **用 `uv` 裝 Python** 跳過 `pip` 那行，把 `python` 都換成 `uv run --python 3.12 --with-requirements requirements.txt python`。

預期看到（樣本）：

```
prompt: 用 1-2 句話解釋 AGI 跟 narrow AI 的差別。
============================================================
⚠ skip call_gemini（沒有設定這一家的金鑰）

[Anthropic / claude-haiku-4-5]  latency=823ms  in=21 out=58
AGI（通用人工智慧）能跨領域學習與解題；narrow AI 只擅長單一任務...

[OpenAI / gpt-6-luna]  latency=612ms  in=24 out=49
Narrow AI 專精於特定任務（如下棋、辨識）、AGI 則具備...

✅ 練習 4 完成：收到 2 份回答。可以看看回答內容、等待時間和用量。
```

想估算這次花了多少錢？可以照[比較費用](#延伸)的做法，把 `in` 和 `out` 的用量換算成美元。

這一題用 [Gemini 3.6 Flash](https://aistudio.google.com/docs/models/gemini-3.6-flash) 時，[回答和思考的用量](https://aistudio.google.com/docs/thinking)都算輸出。假設回答用了 50 個 token，思考用了 30 個，程式會顯示 `out=80`。用[輸出單價](https://aistudio.google.com/docs/pricing#gemini-3.6-flash)估算時，這 30 個已經算進去了。如果看到 `out=?`，代表用量不完整，這次就先不估算。

<small>Gemini 3.6 Flash 型號與輸出計費核對 · 2026-12-29 UTC · [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) 型號核對 · 2027-01-01 UTC · 沒有實際呼叫</small>

## 不花錢驗證程式邏輯

```powershell
python test.py
```

這 6 項測試都能離線執行。需要模型回答的地方會用模擬資料。有幾項測試會刻意不設定金鑰，所以看到 `⚠ skip` 很正常。下面列出通過的項目，最後一行會顯示 `🎉 all pass`。

```
✅ test_skip_when_no_key
✅ test_compare_returns_only_valid_replies
✅ test_reply_dataclass_shape
✅ test_compare_one_provider_set
✅ test_openai_request_uses_reasoning_model_limit
✅ test_gemini_output_includes_thinking_once
```

<a id="程式結構走查"></a>
## 程式在做什麼

| 段 | 在做什麼 |
|---|---|
| `Reply` | 三家回傳的格式都不同。這裡整理成同樣幾欄，例如回答、用了多少詞元、等了多久 |
| `call_claude / call_openai / call_gemini` | 各問一家。沒有金鑰就回傳 `None` |
| `compare(prompt)` | 三家各問一次，跳過 `None`，把收到的回答排成清單 |
| `__main__` | 印出對照表，再做自我驗證 |

## 常見坑

1. **三家的寫法不一樣**：Anthropic 用 `messages.create`、OpenAI 用 `chat.completions.create`、Google 用 `models.generate_content`。先整理成同樣的欄位，才能放在一起比。
2. **詞元（token）的欄位名稱不同**：Anthropic 是 `input_tokens / output_tokens`，OpenAI 是 `prompt_tokens / completion_tokens`，Google 是 `prompt_token_count / (candidates_token_count + thoughts_token_count)`。
3. **少一把金鑰就整個停掉**：沒設金鑰的那家跳過就好。正式上線時也一樣，一家連不上，其他家還要能回答。
4. **沒記下等待時間**：跑完才想比誰快，已經來不及。正式上線後，可以靠這個數字決定先問哪一家。
5. **昨天能跑，今天說找不到模型**：型號會停用。這一題原本用 `gpt-5-mini`，OpenAI 在 2026-12-11 停用它。官方建議改用 `gpt-6.1-terra`。這一題只問一句話，所以選了更便宜的 `gpt-6-luna`。遇到這種錯誤，可以先查[官方的停用清單](https://developers.openai.com/api/docs/deprecations)，再挑一個還能用的型號。

## 想加更多家？

OpenRouter、Mistral、Cohere、Groq 等服務也有和 OpenAI 相容的網址，但不是換掉 `base_url` 就一定能用。還要核對型號、登入方式、支援的參數、工具格式（tool schema）、回傳欄位（response／usage）、速率限制和錯誤訊息：

```python
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"],
)
```

<a id="path-a"></a>

<a id="-path-b--加上本機-ollama-當第-4-家對照"></a>
## 🦙 本機版：加上 Ollama 當第 4 家對照

先打開 Ollama，再執行 `ollama pull gemma4:e4b` 下載模型。

打開 `starter.py`，把下面這段貼在 `def compare` 的上面。它和 `call_openai` 很像，只是換了網址、模型和回答長度的設定。

```python
def call_ollama(prompt: str) -> Reply | None:
    """問本機的 Ollama。沒打開就回傳 None，程式會跳過它。"""
    import requests
    try:
        requests.get("http://localhost:11434/api/tags", timeout=2)
    except Exception:
        return None  # Ollama 沒跑
    from openai import OpenAI
    client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    t0 = time.time()
    r = client.chat.completions.create(
        model="gemma4:e4b",
        max_tokens=200,
        reasoning_effort="none",  # 先關掉思考，不然 200 個 token 可能在回答前就用完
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

接著在 `compare()` 找到 `for fn in (call_claude, call_openai, call_gemini):`，在 `call_gemini` 後面加上 `, call_ollama`。存檔後再跑一次 `python starter.py`。

一把雲端金鑰都沒有，也會看到 Ollama 的回答。看到 `⚠ skip call_ollama`，代表 Ollama 還沒打開。

本機不用付 API 費用，但會花下載空間、電力和等待時間。哪個比較快、答得比較好，要在你的電腦上用同一題試過才知道。

## 延伸

- **比較費用**　可以參考 [Stage 1 計價練習](../../../stages/01-llm-basics.md#練習-3pricing--latency) 的 `PRICING` 寫法。填入各模型的輸入和輸出單價，再加一欄顯示預估費用（美元）。
- **多跑幾次再比**：在 `compare()` 裡加一個迴圈，同一題問五次，看等待時間差多少。
- **請另一個模型打分**：讓第四個模型替每份回答評分。做法在 [C4 的選做練習](../../stage-7/02-eval/README.md)。
