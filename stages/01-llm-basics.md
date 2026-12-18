# Stage 1 — 認識語言模型

<a id="stage-1--llm-基礎llm-basics" name="user-content-stage-1--llm-基礎llm-basics"></a>

> **繁體中文** | [简体中文](./01-llm-basics.zh-Hans.md) | [English](./01-llm-basics.en.md)

小安、小美和小文想開會，群組裡只有兩個人回覆。能確定三個人什麼時候都有空嗎？

你把留言貼給 ChatGPT、Claude 或 Gemini 時，背後的**大型語言模型**會讀取文字，再一小段一小段寫出回答。它的英文全名是 **Large Language Model（LLM）**。

<!-- freshness: canonical=stages/01-llm-basics.md; verified_on=2026-09-22; scope=models,pricing,availability,deprecations,model-lifecycle; max_age_days=90 -->

## 📌 學習目標

- 用自己的話說出語言模型怎麼產生回答。
- 回頭對照原文，檢查 AI 的回答有沒有根據。
- 說明模型一次能讀多少文字，以及同一題為什麼可能有不同的答案。
- 分辨何時看留言就夠，何時要請能用工具的助手（**AI Agent**）查行事曆。
- 依需求選擇合適的模型。

<a id="語言模型怎麼回答" name="user-content-語言模型怎麼回答"></a>

## 動手試試看

打開你平常用的 AI 助手，貼上這段話。

```text
小安、小美和小文想開會。

小安：我週二下午有空。
小美：週二下午、週三上午都行。

三個人什麼時候都有空？
```

- **如果它說還要問小文**，就直接補上小文的留言。
- **如果它說三個人週二下午都有空**，先追問一句，看看它找不找得到原文。

```text
請對照我剛貼的留言。
哪一句提到小文有空？
```

接著，在**同一個對話**裡貼上小文的留言。

```text
小文：我週二下午也有空。

現在能確定開會時間了嗎？
```

### 同樣是「週二下午」，差在哪裡？

| 對照留言 | 小文回覆前 | 小文回覆後 |
|---|---|---|
| 誰說週二下午有空？ | 小安、小美 | 小安、小美、小文 |
| 可以約週二下午嗎？ | 可以先問小文 | 三個人都有空 |

小文回覆前，週二下午只是個提議。等他也說有空，才確定三個人都能來。

### 模型回答時，能參考哪些資料？

模型回答時能參考的資訊叫作**上下文（Context）**，例如這三則留言。

## 三個核心詞

### 1. **Token（詞元）**

「週二下午」四個字，算四個詞元嗎？

不一定。**分詞工具（Tokenizer）** 把文字切成小段，每段就是一個詞元。切法因模型而異。模型逐個詞元寫出回答。練習 2 會教你查提問和回答的詞元數。

### 2. **Context Window（上下文視窗）**

一個月的留言，模型一次看得完嗎？

上下文視窗的大小決定模型一次能處理多少詞元。指令、留言和回答共用這個空間。只貼相關留言，留點空間給回答。回答另有長度上限。

### 3. **Temperature（溫度）**

同一題，為什麼說法會變？

溫度影響模型怎麼選下一個詞元。調低時，模型更常選它認為最可能的寫法。調高時，其他說法更容易出現。

複製這段話，開兩個新對話各貼一次。

```text
小安：週二下午有空。
小美：週二下午或週三上午都行。
小文：週二下午也可以。

三個人什麼時候都有空？
請用一句話回答。
```

兩次都應該答「週二下午」。即使溫度相同，說法也可能不同。

小文回覆前，溫度再低也不能確定他有空。

模型怎麼學會選下一個詞元？

<a id="模型怎麼從資料走到-agent" name="user-content-模型怎麼從資料走到-agent"></a>

## 模型怎麼學會？

剛才模型回答「週二下午」。它早就知道大家的行程，還是看了留言才知道？

### 「我週二下午有……」怎麼接？

接「空」很自然，接「課」也說得通。

假設原文是「我週二下午有空」。訓練時，模型先看前面的文字，試著預測下一個詞元。

訓練程式把預測跟原文比一比，再調整影響預測的數值。這些數值叫 **權重**。

用大量文字反覆練習，叫做 **Pre-training（預訓練）**。練出來的 **Base Model（基礎模型）** 已經能接著往下寫。

<!-- model-view:1-3 -->

### 會接話，就會回答你的問題嗎？

你貼了三個人的留言，問「三個人什麼時候都有空？請用一句話回答。」下面哪一種回答幫得上忙？

| 模型怎麼回 | 例子 |
| :--- | :--- |
| 接著寫對話 | 小美說「那要約幾點？」 |
| 回答你的問題 | 三個人週二下午都有空。 |

開發者可以示範怎麼回答，也可以讓模型從回饋中學習。這是 **Post-training（後訓練）** 的一個例子。專門練過怎麼照指令回答的模型，叫做 **Instruct Model（指令模型）**。

拿特定的例子繼續調整模型的權重，叫做 **Fine-tuning（微調）**。後訓練時就可以這樣做。

<!-- model-view:4-5 -->

### 那「週二下午」這個答案從哪裡來？

模型在訓練時學會了怎麼讀留言、照要求回答。 **這三個人哪天有空，得看你這次貼的留言。**

用訓練好的模型讀取這次的內容、產生回答，叫做 **Inference（推論）**。這時模型的權重通常不會變。

<!-- model-view:6 -->

### 如果小文改口了呢？

小文原本說「週二下午也可以」。這次他說週二有課。開一個新對話，把下面這段貼給 AI。

```text
小安：週二下午有空。
小美：週二下午或週三上午都行。
小文：週二下午有課，週三上午有空。

只看這三則留言，
能確定三個人什麼時候都有空嗎？
如果還不能，請告訴我該問誰，
並幫我寫一句話問他。
```

**先看 AI 有沒有直接約週三。** 小美和小文週三上午都可以，小安只說了週二的事。你還得問他一句。

> 小安，你週三上午也有空嗎？

你只換了一則留言，答案就變了。模型不用重新訓練。

### 怎麼教模型先問清楚？

如果模型總是太早敲定時間，開發者可以怎麼教？看總圖第 4 格下方的三種做法。

- **示範怎麼答。** 用「先問小安週三上午有沒有空」當範例，讓模型照著學。這叫 **監督式微調**，英文是 Supervised Fine-Tuning（SFT）。
- **比較兩個答案。** 標出「先問小安」比「直接約週三」更好。直接用這種偏好調整模型，叫 **直接偏好最佳化**，英文是 Direct Preference Optimization（DPO）。
- **讓模型試答，再給分。** 模型根據獎勵學習，叫 **強化學習**，英文是 Reinforcement Learning（RL）。如果獎勵來自人的評價，就用到了 **人類回饋強化學習**，英文是 Reinforcement Learning from Human Feedback（RLHF）。

對照總圖，第 1–5 格說明模型怎麼學，第 6 格是它讀留言作答的時候。

資料 → Pre-training → Base Model → Post-training → Instruct Model

想深入了解，請看[模型訓練與調整選修指南](../resources/model-training-guide.md)。

<details markdown="1" class="model-training-options">
<summary>選讀｜還有哪些調整模型的方法？</summary>

- 讓模型試答同一題好幾次，再比較這些答案，是 **群組相對策略最佳化** 的做法之一，英文是 Group Relative Policy Optimization（GRPO）。
- 只調整少量參數就能微調模型。這類方法叫 **參數高效微調**，英文是 Parameter-Efficient Fine-Tuning（PEFT）。例如 **低秩調適**，英文是 Low-Rank Adaptation（LoRA），可以只訓練額外加上的小矩陣。
- 讓小模型跟著另一個模型學，可以用 **蒸餾（Distillation）**。想用較少的位元表示數值，可以用 **量化（Quantization）**。

</details>

回到最早那兩則留言。小安和小美週二下午都有空，還差小文的回覆。

## Agent 怎麼幫我做事？

如果小文一直沒回覆，還有別的辦法嗎？如果有權查看三人的行事曆，你可以請 **Agent（能使用工具的 AI 助手）** 幫忙查空檔。

- **Model（模型）** 看手上的資訊，判斷下一步。例如，還需要查誰的行事曆？
- **Harness（執行架構）** 提供工具、管好權限，把查到的結果交回模型，也負責在需要時暫停或停止。

可以用 **Model + Harness** 記住這兩個部分。

**執行前先確認權限。** 這次只讓助手查空檔。假設查到三人週二下午都有空，助手就把時間列給你。寄邀請是另一個動作，得另外取得你的同意。

你問：「台北現在幾度？」光看這句話，模型不知道現在的氣溫。如果你的程式接了天氣工具，模型可以請它幫忙查。程式先確認這個工具可以用、城市也填好了，才去查，再把氣溫交給模型回答你。[到 Stage 3 試一次](./03-tool-use-and-hello-agent.md)。

**Prompt（提示詞）** 告訴模型任務和規則。**Tools（工具）** 可以查資料或執行動作。**Memory（記憶）** 保存之後會用到的資訊。**RAG**（Retrieval-Augmented Generation，檢索增強生成）先找資料，再讓模型用找到的資料回答。

![從資料、預訓練、後訓練到推論。右側列出 Agent 系統可搭配的提示詞、RAG、記憶、工具與執行架構。](../resources/diagrams/model-lifecycle-to-agent.png)

圖的左邊先講模型怎麼學。**推論**是拿訓練好的模型來回答問題。圖右邊接著說明，Agent 怎麼用這個模型和工具做事。用工具做事通常不會改變模型權重。

<a id="常見的-ai-agent-有哪些" name="user-content-常見的-ai-agent-有哪些"></a>

### Agent 可以幫你做哪些事？

同一個 Agent 可以幫你做不只一種事。

<div class="reader-route-table" role="region" tabindex="0" aria-label="四種常見的 Agent 用途" markdown="1">

| 常見用途 | 例如請它做什麼？ |
| :--- | :--- |
| **個人 Agent（Personal Agent）** | 查行事曆找空檔，等你點頭再寄邀請。 |
| **程式開發 Agent（Coding Agent）** | 修一個程式錯誤，再跑測試確認。 |
| **研究 Agent（Research Agent）** | 找幾個資料來源，核對後整理重點，附上連結。 |
| **業務流程 Agent（Business Workflow Agent）** | 把客服問題分給合適的團隊，拿不準時交給同事。 |

</div>

## 第一次練習怎麼開始？

**用現成的助手**，試完上面的兩次對話，就可以去 [Stage 2 練習怎麼問](02-prompt-engineering.md)。想按自己的時間學，可以[請助手排一份學習計畫](../resources/study-plan.md)。

**想用程式問模型**，就透過 **API**（Application Programming Interface，應用程式介面）送出問題。下面兩種方法選一種。

- **在自己的電腦跑一次**：[練習 1 · 本機 Ollama](#user-content-practice-1-local)。這條路沒有供應商的模型 API 費用。
- **用已有的雲端 API 金鑰跑一次**：[練習 1 · 雲端 Anthropic](#user-content-practice-1-cloud)。先確認費率。

收到回答後，查看回應裡的 `usage`，找出這次輸入和輸出各用了多少個 token。想比較其他型號，再[查模型規格](#user-content-model-reference)。

## 🚪 進入條件

用程式做練習前，先確認要裝什麼、會不會花錢。用本機 Ollama 就不需要雲端金鑰。

<details markdown="1">
<summary>🧭 展開時間、先備、環境與預算</summary>

**時間與先備**

程式練習約需 5–8 小時，可以分一週完成。還不會執行 Python，就先做 [Stage 0 的小工具](00-foundations.md#first-local-exercise)。想了解程式怎麼送出請求，可以再看 HTTP 和 REST。

**環境**

Path A 需要 [Ollama](https://ollama.com)、`pip install openai`，以及 `ollama pull gemma4:e4b`。低記憶體可改用 `gemma4:e2b`。Stage 3 以後的工具呼叫練習才使用 `qwen2.5:3b`；不要把那些 tag 混到本章的聊天範例。Path B 需要 `pip install anthropic` 與 `ANTHROPIC_API_KEY`。

**預算**

本階段的本機路徑為 $0／次（仍會消耗電力與時間）。若每個練習以 3–5 次作為學習量，雲端總額會隨提示長度與型號變化；先以每次 usage 計算，再把預估次數乘上去。每個練習下方都列出單次與本階段估算，這些是教學估算，不是帳單承諾。

</details>

## 📚 必修閱讀

先看 1–3，了解模型怎麼學、怎麼選。需要查型號、token（詞元）或本機設定時，再看 4–7。

1. [OpenAI：模型如何開發](https://openai.com/policies/how-chatgpt-and-our-foundation-models-are-developed/) — 先看資料、訓練與模型之間的關係。
2. [Google Machine Learning：LLM 調整](https://developers.google.com/machine-learning/crash-course/llm/tuning) — 分清 Prompt Engineering、Fine-tuning 與 Distillation。
3. [Anthropic Claude 模型總覽](https://platform.claude.com/docs/en/models/overview) — 型號、context 與價格入口。
4. [OpenAI API 模型文件](https://developers.openai.com/api/docs/models) — 型號與計價欄位。
5. [Google Gemini 模型文件](https://ai.google.dev/gemini-api/docs/models) — GA／Preview 狀態與 context。
6. [Hugging Face LLM Course：Tokenizers](https://huggingface.co/learn/llm-course/chapter6/1) — tokenizer 如何切分文字。
7. [Ollama 官方網站](https://ollama.com) — 本機模型安裝與服務啟動。

## 🛠 動手練習

### 練習 1：LLM API（hello world）

**成果：** 用程式取得模型的回答，再從 `usage` 讀出輸出 token。

**單次預算。** Ollama 的模型 API 費用是 $0。用 Anthropic Haiku 5.5 時，按這次的輸入和輸出用量計費。提示長度不超過 100K token 時，費率是 `$0.10/$0.50`。超過時是 `$0.50/$2.50`，兩組都是每百萬 token 的輸入／輸出美元費率。

**階段預算。** 本機反覆跑仍為 $0。雲端以 3–5 次的實際費用加總。

範例用 **SDK**（Software Development Kit，開發工具包）幫程式送出請求。

<details markdown="1" open>
<summary>📋 <b>起手碼 — Path A（本機 Ollama <code>gemma4:e4b</code>、預設）</b>（複製到 <code>practice_1.py</code>、執行 <code>python practice_1.py</code>）</summary>

<a id="practice-1-local" name="user-content-practice-1-local"></a>

```python
# 需要：pip install openai      (用 OpenAI-compatible SDK 跟 Ollama 溝通)
# 前置：ollama pull gemma4:e4b && ollama serve
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # Ollama 不檢查、隨便填
)

r = client.chat.completions.create(
    model="gemma4:e4b",
    max_tokens=100,
    reasoning_effort="none",
    messages=[{"role": "user", "content": "用一句話自我介紹。"}],
)

# === 自我驗證 ===
choice = r.choices[0]
text = choice.message.content or ""
print("回應：", text)
print("usage:", r.usage)

assert choice.finish_reason == "stop" and text.strip(), f"Expected complete non-empty response; got finish_reason={choice.finish_reason!r}"
assert r.usage.completion_tokens > 0, "output token 應 > 0"
print("✅ 練習 1 通過 — Ollama gemma4:e4b 已能本機回應、$0/次")
```

</details>

<details markdown="1">
<summary>📋 <b>起手碼 — Path B（Anthropic API、選擇性）</b>（複製到 <code>practice_1_anthropic.py</code>）</summary>

<a id="practice-1-cloud" name="user-content-practice-1-cloud"></a>

```python
# 需要：pip install anthropic
# 環境變數：export ANTHROPIC_API_KEY=sk-ant-...
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

client = anthropic.Anthropic()
msg = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=4096,
    output_config={"effort": "low"},
    messages=[{"role": "user", "content": "用一句話自我介紹。"}],
)

# === 自我驗證 ===
text = "".join(block.text for block in msg.content if block.type == "text")
print("回應：", text)
print("usage:", msg.usage)

assert msg.stop_reason in ("end_turn", "max_tokens"), f"非預期 stop_reason: {msg.stop_reason}"
assert len(text) > 0, "回應不應為空"
assert msg.usage.input_tokens > 0 and msg.usage.output_tokens > 0, "token 數應 > 0"
print("✅ 練習 1 通過 — 你已成功打通 Anthropic API")
```

</details>

### 練習 2：Tokens

**成果：** 以同一個提示重複呼叫，觀察語言、temperature 與輸出長度如何改變 token 使用量。單次預算：Ollama $0；Anthropic Haiku 請依該次 input／output usage 與官方費率計算。階段預算：本機為 $0；Path B 以 3–5 組重複測試的實際 `usage` 加總。

<details markdown="1" open>
<summary>📋 <b>起手碼 — Path A（本機 Ollama <code>gemma4:e4b</code>、預設）</b>（複製到 <code>practice_2.py</code>）</summary>

```python
# 需要：pip install openai     (OpenAI-compatible SDK 跟 Ollama 溝通)
# 前置：ollama pull gemma4:e4b && ollama serve
import sys, statistics
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

PROMPTS = {
    "中文": "用一句話描述一隻貓在做什麼。",
    "English": "Describe in one sentence what a cat is doing.",
}

N = 10  # 本機慢、N 小一點；確認 OK 後加大
for label, prompt in PROMPTS.items():
    output_tokens = []
    for _ in range(N):
        r = client.chat.completions.create(
            model="gemma4:e4b",
            max_tokens=80,
            reasoning_effort="none",
            temperature=1.0,  # 拉高 temperature 看 variance
            messages=[{"role": "user", "content": prompt}],
        )
        choice = r.choices[0]
        text = choice.message.content or ""
        assert choice.finish_reason == "stop" and text.strip(), f"Discard incomplete/empty output (finish_reason={choice.finish_reason!r})"
        output_tokens.append(r.usage.completion_tokens)
    print(f"\n[{label}] prompt: {prompt}")
    print(f"  input tokens: {r.usage.prompt_tokens}")
    print(f"  output tokens — min={min(output_tokens)} max={max(output_tokens)} mean={statistics.mean(output_tokens):.1f} stdev={statistics.stdev(output_tokens):.1f}")

# === 自我驗證 ===
assert len(output_tokens) == N and all(n > 0 for n in output_tokens), "應觀察到非空的 output token 數"
print("\n✅ 練習 2 通過 — 已觀察到兩種語言的 output token、本機跑 $0")
print("💡 token 數會受 tokenizer 與實際內容影響；不要只用字數推算，也不要預設某種語言一定較多。")
```

</details>

<details markdown="1">
<summary>📋 <b>起手碼 — Path B（Anthropic API、選擇性）</b>（複製到 <code>practice_2_anthropic.py</code>）</summary>

```python
# 需要：pip install anthropic
import sys, statistics
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

client = anthropic.Anthropic()
PROMPTS = {"中文": "用一句話描述一隻貓在做什麼。", "English": "Describe in one sentence what a cat is doing."}

for label, prompt in PROMPTS.items():
    output_tokens = []
    for _ in range(20):
        msg = client.messages.create(model="claude-haiku-4-5", max_tokens=80, temperature=1.0,
                                     messages=[{"role": "user", "content": prompt}])
        output_tokens.append(msg.usage.output_tokens)
    print(f"[{label}] input={msg.usage.input_tokens} output min/max/mean={min(output_tokens)}/{max(output_tokens)}/{sum(output_tokens)/len(output_tokens):.1f}")
```

主要差異：`client.messages.create()`、`usage.input_tokens` 與 Anthropic content block 的回應形狀，和 Ollama 的 OpenAI-compatible 欄位不同。單次成本請用回應的 token 數計算。

</details>

### 練習 3：Pricing / Latency

**成果：** 把同一個小任務的 token 成本與等待時間分開量測。單次預算：Ollama $0；Anthropic Haiku 依本次 input／output usage 與官方費率計算。階段預算：本機為 $0；若用 Path B，先跑 1 次取得實際輸入／輸出 token，再乘以預計次數，避免直接套用平均值。

<details markdown="1" open>
<summary>📋 <b>起手碼 — Path A（本機 Ollama <code>gemma4:e4b</code>、量 latency）</b>（複製到 <code>practice_3.py</code>）</summary>

```python
# 需要：pip install openai
# 前置：ollama pull gemma4:e4b && ollama serve
import sys, time
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

# 量 5 次 latency 與 output token
latencies = []
output_tokens = []
for _ in range(5):
    t0 = time.time()
    r = client.chat.completions.create(
        model="gemma4:e4b",
        max_tokens=200,
        messages=[{"role": "user", "content": "你好！自我介紹一下。"}],
    )
    latencies.append(time.time() - t0)
    output_tokens.append(r.usage.completion_tokens)

# 統計
avg_latency = sum(latencies) / len(latencies)
out_tok_avg = sum(output_tokens) / len(output_tokens)  # 五次平均
tps = out_tok_avg / avg_latency if avg_latency > 0 else 0

print(f"model: gemma4:e4b (本機)")
print(f"5 次 latency (sec): min={min(latencies):.2f} max={max(latencies):.2f} mean={avg_latency:.2f}")
print(f"avg output: {out_tok_avg} tokens、約 {tps:.1f} tokens/sec")
print(f"\n1000 次成本: $0 (本機)、預計時長: {avg_latency * 1000 / 60:.1f} 分鐘")

# === 自我驗證 ===
assert avg_latency > 0, "latency 應 > 0"
assert out_tok_avg > 0, "output token 應 > 0"
print(f"\n✅ 練習 3 通過 — 本機 model $0 但要花 {avg_latency * 1000 / 60:.0f} 分鐘跑 1000 次")
print("💡 對照 Path B Anthropic：請以實際 input/output usage 與官方費率估算 1000 次成本，再和本機等待時間比較。")
```

</details>

<details markdown="1">
<summary>📋 <b>起手碼 — Path B（Anthropic API、算 $ 成本）</b>（複製到 <code>practice_3_anthropic.py</code>）</summary>

```python
# 需要：pip install anthropic
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

# Anthropic 公開計價（每 1M token、USD）— 跑前對照 https://www.anthropic.com/pricing
PRICING = {
    "claude-haiku-5-5":   {"input": 0.10, "output":  0.50},
    "claude-sonnet-5-5":  {"input": 2.00, "output": 10.00},
    "claude-opus-5-5":    {"input": 4.00, "output": 20.00},
    "claude-fable-5-2":   {"input": 8.00, "output": 40.00},
}

def rates_for(model, input_tokens):
    if model == "claude-haiku-5-5" and input_tokens > 100_000:
        return {"input": 0.50, "output": 2.50}
    return PRICING[model]

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

msg = client.messages.create(model=MODEL, max_tokens=4096,
                             output_config={"effort": "low"},
                             messages=[{"role": "user", "content": "你好！自我介紹一下。"}])
in_tok, out_tok = msg.usage.input_tokens, msg.usage.output_tokens
rates = rates_for(MODEL, in_tok)
cost_one = (in_tok * rates["input"] + out_tok * rates["output"]) / 1_000_000

print(f"model: {MODEL}")
print(f"single: input={in_tok} output={out_tok} → ${cost_one:.6f}")
print("1000-call rate-only illustration (not measured cross-model costs):")
for name in PRICING:
    r = rates_for(name, in_tok)
    c = (in_tok * r["input"] + out_tok * r["output"]) / 1_000_000 * 1000
    print(f"  {name:<22} ${c:.4f}")

# === 自我驗證 ===
assert cost_one > 0, "Cloud LLM 一定有成本"
print(f"\n✅ 練習 3 通過（Anthropic）— 已計算本次成本；跨模型數字只比較單價，須各自重新量測 token")
```

</details>

## 🎯 精選 Projects

### 推薦 Capstone：個人文件摘要成本／品質比較器

挑 3–5 段你有權使用的文字，寫一個小型命令列工具，讓本機 Ollama 和一個 Anthropic 模型分別為每一段寫摘要。記下每次的輸入和輸出 token 數、等待時間和估計費用。用同一張檢查表核對每份摘要漏了哪些重要事實，再決定哪個模型適合你。這個專案用得到本章的三個核心詞，還不用學 RAG 或 Agent。

<details markdown="1">
<summary>📦 Capstone 的驗收清單與其他 Project 入口</summary>

完成後應能展示：

- 同一份輸入的兩條路徑與模型名稱。
- 每次呼叫的 input／output token、延遲與單次成本。
- 一個固定的品質檢查表，而不是只憑主觀印象選模型。
- 一段說明：何時用本機、何時接受雲端成本，以及 context 不足時怎麼分批。

以下表格保留本章原有的 17 個延伸入口；它們是選讀資源，不是本章必做項目。推薦度是編輯判斷，不是 GitHub 熱門度：`⭐⭐⭐⭐⭐` 代表跳過會卡住；本表都是補充入口，所以誠實使用 `⭐⭐⭐⭐`、`⭐⭐⭐` 或歷史參考的 `⭐⭐`，不列會變動的 stars。

<table align="center">
  <thead><tr><th scope="col">分類</th><th scope="col">資源</th><th scope="col">入口</th><th scope="col">推薦度</th><th scope="col">用途／狀態</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方 API 入門</th><td>Anthropic Cookbook</td><td><a href="https://github.com/anthropics/claude-cookbooks">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Claude API notebook；可查 tool use、batch 與 prompt cache。</td></tr>
    <tr><td>Anthropic Courses</td><td><a href="https://github.com/anthropics/courses">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>已封存的官方課程；可看舊範例，動手時請對照下方現行 API Quickstart。</td></tr>
    <tr><td>OpenAI Cookbook</td><td><a href="https://github.com/openai/openai-cookbook">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>OpenAI API、structured output 與 function calling 範例。</td></tr>
    <tr><td>Anthropic Claude API Quickstart</td><td><a href="https://platform.claude.com/docs/en/get-started">官方文件</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>快速完成第一個 Claude API 呼叫。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">中文教材</th><td>datawhalechina/happy-llm</td><td><a href="https://github.com/datawhalechina/happy-llm">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>以中文理解 LLM 原理與訓練流程。</td></tr>
    <tr><td>datawhalechina/llm-universe</td><td><a href="https://github.com/datawhalechina/llm-universe">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>從 API 基礎延伸到知識庫與 RAG。</td></tr>
    <tr><td>datawhalechina/llm-cookbook</td><td><a href="https://github.com/datawhalechina/llm-cookbook">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Andrew Ng 課程的中文改編；更新速度較慢。</td></tr>
    <tr><td>jingyaogong/minimind</td><td><a href="https://github.com/jingyaogong/minimind">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>從零實作小型模型訓練；Apache-2.0。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">英文課程</th><td>Hugging Face — LLM Course</td><td><a href="https://huggingface.co/learn/llm-course/chapter1/1">課程</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Transformer、tokenizer 與 Hugging Face 生態。</td></tr>
    <tr><td>LangChain Academy</td><td><a href="https://academy.langchain.com/">課程</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>官方免費課程；包含 RAG 與 agent。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">本機執行</th><td>ollama/ollama</td><td><a href="https://github.com/ollama/ollama">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>本章 Path A 的本機執行入口。</td></tr>
    <tr><td>ggml-org/llama.cpp</td><td><a href="https://github.com/ggml-org/llama.cpp">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>理解量化與本機推論底層。</td></tr>
    <tr><td>mudler/LocalAI</td><td><a href="https://github.com/mudler/LocalAI">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>提供 OpenAI 相容的 self-host 服務。</td></tr>
    <tr><td>ml-explore/mlx</td><td><a href="https://github.com/ml-explore/mlx">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Apple Silicon 的機器學習框架。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">從零理解</th><td>Karpathy — Let's build GPT from scratch</td><td><a href="https://www.youtube.com/watch?v=kCc8FmEb1nY">影片</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>以 PyTorch 示範從零建立 GPT。</td></tr>
    <tr><td>rasbt/LLMs-from-scratch</td><td><a href="https://github.com/rasbt/LLMs-from-scratch">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>以書本與程式碼深入 tokenizer、attention 與訓練。</td></tr>
    <tr><td>karpathy/LLM101n</td><td><a href="https://github.com/karpathy/LLM101n">GitHub</a></td><td align="center" valign="middle">⭐⭐</td><td>已封存的課程大綱；屬歷史參考，不是現行教學。</td></tr>
  </tbody>
</table>

**其他 Project（按難度）**

- 入門：多語言 token 計數器、單句摘要器、temperature 對照表。
- 中階：跨供應商 prompt 評測器、錯誤重試包裝器、本機模型延遲儀表板。
- 延伸：小型文件分批摘要流程、可配置的模型路由器、隱私資料的本機推論服務。

</details>

### 練習 4：Cross-Provider 比較

**成果：** 用同一提示比較不同供應商的輸出，並記錄差異而不把單次結果當成排名。單次預算：Path A Ollama $0；Path B 依三家 API 的實際 token 計費。階段預算：本機為 $0；雲端先各跑 1 次，再按 3–5 組評測估算。

<details markdown="1">
<summary>🔬 練習 4 詳細路徑（選做）</summary>

- **Path A（Ollama，主要練習）：** 使用 [`examples/stage-1/04-cross-provider/`](../examples/stage-1/04-cross-provider/) 的 Ollama 呼叫，先讓本機結果成為基準。
- **Path B（Anthropic，選擇性）：** 在同一資料集上加入 Anthropic SDK；若也加入 OpenAI／Google，請逐一記錄型號、參數、token 與失敗情況。
- 比較回答風格、長度、格式遵守度與事實遺漏；把結果視為你的任務小評測，不是官方規格或普遍排名。

這個 starter 含三家 SDK 並行呼叫與 table 對照，缺哪家 key 就 skip 哪家；它是 illustrative 範例，不是 chapter-length 教學。

</details>

### 練習 5：Error Handling

**成果：** 為錯誤分類、重試與停止條件寫出可測試的處理流程。單次預算：Path A Ollama $0；Path B 若只用 mock 不產生 API 費用。階段預算：本機與 mock 測試為 $0；若加入雲端整合測試，限制為 1–2 次並按實際 token 加總。

<details markdown="1">
<summary>🧰 練習 5 詳細路徑（選做）</summary>

- **Path A（Ollama，主要練習）：** 先在 [`examples/stage-1/05-error-handling/`](../examples/stage-1/05-error-handling/) 執行 mock-based test，再用本機端點觀察可恢復的網路錯誤。
- **Path B（Anthropic，選擇性）：** 以 Anthropic SDK 的例外型別接上相同的 retry wrapper；API key 錯誤與 context 過長不應無限重試。
- 至少覆蓋錯誤 API key、提示過長與網路中斷；exponential backoff 要有上限與明確的最大嘗試次數。

這個 starter 讓你不用真的斷網就能驗證重試邏輯；它是 illustrative 範例，不是 chapter-length 教學。

</details>

### 練習 6：Local LLM

**成果：** 在自己的電腦上啟動 Ollama，並以 OpenAI-compatible API 呼叫本機模型。單次預算：Ollama $0（另有硬體電力成本）；Path B 雲端依實際 token 計費。階段預算：本機練習為 $0；若用 Anthropic 做一次品質對照，先限制為 1–3 次並記錄 usage。

**進階選讀（未實測）：** [Inkling 2 Mini](https://thinkingmachines.ai/model-card/inkling-2-mini/) 以 Apache 2.0 釋出權重（授權查核：2026-12-01 UTC），支援文字與圖片輸入、文字輸出。可比較多模態部署成本，不取代 Ollama 入門模型。

<details markdown="1">
<summary>🦙 練習 6 詳細路徑（選做）</summary>

**Path A（Ollama，主要可執行路徑）：**

```bash
# 1. 裝 Ollama: https://ollama.com
ollama pull qwen2.5:3b
ollama serve  # 預設 port 11434
```

```python
# 需要：pip install openai
# 前置：Ollama 已 serve、qwen2.5:3b 已 pull
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # Ollama 不檢查、隨便填
)

r = client.chat.completions.create(
    model="qwen2.5:3b",
    messages=[{"role": "user", "content": "用 3 句話介紹什麼是 ReAct。"}],
)

text = r.choices[0].message.content
print("回應：", text)

# === 自我驗證 ===
assert len(text) > 10, "回應太短、Ollama 可能沒跑起來"
print(f"✅ 練習 6 通過 — 你的本機 Ollama 已能透過 OpenAI-compatible API 呼叫")
print(f"💡 跑這次完全沒花錢（除了你的電力）")
```

**Path B（Anthropic，選擇性）：** 把同一個 ReAct 提示送到 `claude-haiku-4-5`，保存回應與 `msg.usage`，再和 Path A 的格式遵守度、延遲及成本比較。不要把雲端結果當成本機模型的規格保證。

若沒有 Ollama，可把 `base_url` 換成 [LM Studio](https://lmstudio.ai)（`http://localhost:1234/v1`）或 [vLLM](https://github.com/vllm-project/vllm) endpoint；介面相同，但模型 tag 與硬體需求要重新確認。

</details>

<a id="場景式模型選擇器" name="user-content-場景式模型選擇器"></a>
<a id="模型在哪裡跑" name="user-content-模型在哪裡跑"></a>

### 查模型規格

<details markdown="1">
<summary>🌐 完整 18 家族資料表（官方規格入口）</summary>

<a id="model-reference" name="user-content-model-reference"></a>

先看你想在哪裡跑模型，再點型號查價格、限制或授權。同一家族有兩種版本時，兩邊都能找到，完整規格放在同一份詳表。

**開放權重** 是可以下載的模型檔案。自行執行前先確認授權與硬體需求。**Frontier Model（前沿模型）** 指供應商能力較高的型號，適合拿較難的任務來比較。

**Typed Decision Model（型別化決策模型）** 從預設答案中選擇、評分或回傳機率。TypeSafe AI 的 **Jev** 屬於這類。聊天、摘要和寫程式請選文字生成模型。程式仍須檢查權限，寄信、付款或刪檔前先請人確認。

**本機／自架（下載後在自己的電腦或伺服器跑）**

<div class="reader-model-picker" markdown="1">

| 型號 | 先知道什麼 |
| :--- | :--- |
| <a href="#user-content-model-family-gemma"><strong>Gemma 4 E4B</strong></a> | 本章本機練習用這個版本。 |
| <a href="#user-content-model-family-llama"><strong>Llama 4</strong></a> | 自行部署前先查硬體和授權。 |
| <a href="#user-content-model-family-phi"><strong>Phi-4</strong></a> | 自行部署前先查硬體和授權。 |
| <a href="#user-content-model-family-qwen"><strong>Qwen3-4B</strong></a> | Qwen 家族的可下載版本。 |
| <a href="#user-content-model-family-deepseek"><strong>DeepSeek V4.1 Flash 1017</strong></a> | DeepSeek 家族的可下載版本。 |

</div>

**雲端 API（透過網路使用供應商的模型）**

<div class="reader-model-picker" markdown="1">

| 型號 | 先知道什麼 |
| :--- | :--- |
| <a href="#user-content-model-family-claude"><strong>Claude Haiku 5.5</strong></a> · <a href="#user-content-model-family-claude"><strong>Claude Opus 5.5</strong></a> | Haiku 可拿來做本章練習。較難的任務再比較 Opus（高階）。 |
| <a href="#user-content-model-family-gpt"><strong>GPT-6.2 Sol</strong></a> · <a href="#user-content-model-family-gpt"><strong>GPT-6.3 Astra</strong></a> | 一般任務可先試 Sol。較難的任務再比較 Astra（高階）。 |
| <a href="#user-content-model-family-gemini"><strong>Gemini 4 Hydrogen</strong></a> · <a href="#user-content-model-family-gemini"><strong>Gemini 4 Neon</strong></a> · <a href="#user-content-model-family-gemini"><strong>Gemini 4 Carbon</strong></a> | 先查模型支援哪些輸入。較難的任務再比較 Carbon（高階）。 |
| <a href="#user-content-model-family-kimi"><strong>Kimi K3.1 Pro</strong></a> | 要讀長文件，先查輸入上限。 |
| <a href="#user-content-model-family-qwen"><strong>Qwen4-Max</strong></a> | Qwen 家族的雲端版本。 |
| <a href="#user-content-model-family-deepseek"><strong>DeepSeek V4.1 Flash</strong></a> | DeepSeek 家族的雲端版本。 |

</div>

**Gemini 4 Carbon** 和 **Gemini 4 Neon** 可透過付費 API 使用。複雜程式先試 Neon，長時間難題再試 Carbon。要讀長文件，也可試 **Kimi K3.1 Pro**。

沒有可靠公開數字就寫「官方未公布」。價格通常是 USD／每 1M token；供應商若用別的單位，就照官方單位記錄。
**快取（cache）** 像重用已讀過的便條：讀取舊內容與寫入新內容可能有不同價格。

這裡按本章介紹的版本分組。大模型可能要用專門的伺服器。

<h3 id="model-access-local">本機或自架</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/gemma.svg" alt="" width="18" height="18" /> Gemma</strong></summary>

<a id="model-family-gemma" name="user-content-model-family-gemma"></a>

<table data-model-family="Gemma" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">目前推薦型號</th><td>Gemma 4：E2B、E4B、12B、26B A4B、31B</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>開放權重</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>小型型號 128K；中型型號 256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>Gemma 4 Terms／license；不是 Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>Edge、本機與受限硬體實驗</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>授權條款須逐項閱讀；硬體需求依型號</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://ai.google.dev/gemma/docs/core">Gemma 核心文件</a> · <a href="https://ai.google.dev/gemma/terms">Gemma Terms</a></td></tr>
  </tbody>
</table>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/llama.svg" alt="" width="18" height="18" /> Llama</strong></summary>

<a id="model-family-llama" name="user-content-model-family-llama"></a>

<table data-model-family="Llama" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">目前推薦型號</th><td>Llama 4 Scout／Maverick</td></tr>
    <tr><td>Llama 3.3 70B（較實用舊基線）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>開放權重</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Scout 10M</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>Llama Community License</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>自架、微調、生態整合</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>Scout 需要 H100 等級硬體；授權不是 Apache／MIT</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://dev.meta.ai/llama">Meta Llama 文件</a></td></tr>
  </tbody>
</table>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/phi.svg" alt="" width="18" height="18" /> Phi</strong></summary>

<a id="model-family-phi" name="user-content-model-family-phi"></a>

<table data-model-family="Phi" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">目前推薦型號</th><td>Phi-4 14B</td></tr>
    <tr><td>Phi-4 mini／multimodal</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>開放權重</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Phi-4 multimodal 128K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>Phi-4 multimodal MIT；依型號查授權</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>小型推理、多模態、edge</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>不宣稱固定 RAM；量化方法會改變硬體需求</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://azure.microsoft.com/en-us/products/phi">Microsoft Phi</a> · <a href="https://huggingface.co/microsoft/Phi-4-multimodal-instruct">Phi-4 multimodal</a></td></tr>
  </tbody>
</table>

</details>

<h3 id="model-access-cloud">雲端 API</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/claude.svg" alt="" width="18" height="18" /> Claude</strong></summary>

<a id="model-family-claude" name="user-content-model-family-claude"></a>

<table data-model-family="Claude" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">目前推薦型號</th><td>Fable 5.2（<code>claude-fable-5-2</code>）</td></tr>
    <tr><td>Mythos 5.2（<code>claude-mythos-5-2</code>）</td></tr>
    <tr><td>Opus 5.5（<code>claude-opus-5-5</code>）</td></tr>
    <tr><td>Sonnet 5.5（<code>claude-sonnet-5-5</code>）</td></tr>
    <tr><td>Haiku 5.5 (<code>claude-haiku-5-5</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>Fable／Opus／Sonnet／Haiku：正式可用；Mythos：限核准使用者</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M context／128K 最大輸出</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>Claude API：Fable／Mythos US$8/$40、Opus US$4/$20、Sonnet US$2/$10、Haiku US$0.10/$0.50 (prompt ≤100K), US$0.50/$2.50 (prompt &gt;100K)（每百萬輸入／輸出 token）；Sonnet cache read US$0.10，Opus US$0.20，Fable／Mythos US$0.20；Fable／Mythos fast mode US$16/$80</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>長文、程式、長時間 Agent 工作流</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>Fable 5.2 要求 30 天資料保留；零資料保留（ZDR）須經 Anthropic 明確授權。不要為了練習自行更改工作區隱私設定。Mythos 5.2 限資安與生命科學核准使用者；Sonnet 5.5 的工具指定與 temperature 設定不同於舊版，升級既有程式前先看遷移指南；雲端夥伴平台價格另查</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://www.anthropic.com/claude-fable-and-mythos-5-2">Fable / Mythos 5.2 release</a> · <a href="https://platform.claude.com/docs/en/models/fable-5-2/overview">Fable 5.2</a> · <a href="https://platform.claude.com/docs/en/models/mythos-5-2/overview">Mythos 5.2</a> · <a href="https://platform.claude.com/docs/en/models/fable-5-2/migration-guide">5.2 migration</a> · <a href="https://platform.claude.com/docs/en/models/overview">Claude 模型總覽</a> · <a href="https://platform.claude.com/docs/en/models/opus-5-5/overview">Opus 5.5</a> · <a href="https://platform.claude.com/docs/en/models/sonnet-5-5/overview">Sonnet 5.5</a> · <a href="https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide">遷移指南</a> · <a href="https://platform.claude.com/docs/en/models/haiku-5-5/overview">Haiku 5.5</a> · <a href="https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide">Haiku 5.5 migration</a> · <a href="https://platform.claude.com/docs/en/about-claude/pricing">Claude API 價格</a></td></tr>
  </tbody>
</table>

Fable 5.2 與 Mythos 5.2 於 2026-11-09 發布。這是文件更新，不是真實 API 評測；既有練習預設模型不變。遷移前檢查 thinking block 相容性、prefix 驗證、computer-use 工具與 advisor 模型配對。

**Haiku 5.5（2026-10-07 發布）** 適合分類、摘要與範圍明確的子代理；複雜程式 Agent 仍先評估 Sonnet／Opus。API ID 是固定的 `claude-haiku-5-5`，沒有日期尾碼或另一個 alias。練習 1、3 改用 5.5；temperature 練習與跨章範例保留 Haiku 4.5 相容基線。5.5 預設 adaptive thinking，須依區塊 `type` 取文字、保留 thinking 區塊並重新計算 token；不能只換 ID。參考 [發布公告](https://www.anthropic.com/claude-haiku-5-5) 與 [Haiku 5.5 遷移指南](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide)。

<small>查核日期 · 2026-10-08 UTC · 2026-11-09 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/openai.svg" alt="" width="18" height="18" /></picture> GPT</strong></summary>

<a id="model-family-gpt" name="user-content-model-family-gpt"></a>

<table data-model-family="GPT" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">目前推薦型號</th><td>GPT-6.3 Astra（<code>gpt-6.3-astra</code>）</td></tr>
    <tr><td>GPT-6.2 Sol（<code>gpt-6.2-sol</code>）</td></tr>
    <tr><td>GPT-6.1 Terra（<code>gpt-6.1-terra</code>）</td></tr>
    <tr><td>GPT-6 Luna（<code>gpt-6-luna</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">狀態</th><td>正式 API 模型，無免費層。</td></tr>
    <tr><td>Astra 6.3 自 2026-12-11 起在 ChatGPT Work 與 Codex 分批開放。適用 Plus、Pro、Business、Edu、Enterprise。API 依用量計費。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1.05M context。最大輸出 128K。Astra 6.3 與 Sol 6.2 最大輸入 922K。</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">價格或授權</th><td>Standard API 短上下文，每百萬文字 token（US$）。順序為輸入／快取讀取／快取寫入（30 分鐘）／輸出。</td></tr>
    <tr><td>Astra 6.3 · $8/$0.40/$10/$40。</td></tr>
    <tr><td>Astra 6.3 Standard 長上下文（超過 272K 輸入）· $16/$0.80/$20/$60。</td></tr>
    <tr><td>Sol 6.2 · $2/$0.10/$2.50/$10。</td></tr>
    <tr><td>Terra 6.1 · $1/$0.05/$1.25/$5。</td></tr>
    <tr><td>Luna · $0.10/$0.01/$0.125/$0.50。</td></tr>
    <tr><td>12 小時快取寫入 · Astra 6.3 短上下文 $20、長上下文 $40。Sol 6.2 $5、Terra 6.1 $2.50、Luna $0.25 為短上下文費率。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">適合做什麼</th><td>Astra 6.3 適合複雜程式或研究。Sol 6.2 適合日常程式和 Agent 工作。</td></tr>
    <tr><td>Astra 6.3 可直接接收音訊。要分析影片，透過 Responses API 呼叫影片理解工具。模型回傳文字，工具費另查。Standard 短上下文的音訊每分鐘以 1,200 個輸入 token 計費。</td></tr>
    <tr><td>Terra 6.1 適合看圖與操作畫面。Luna 適合簡單、重複任務。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">限制</th><td>Agent 要呼叫工具，先用 Responses API。Terra 6.1 的 Chat Completions 無法呼叫工具。Astra 6.3 與 Sol 6.2 的固定推理強度從 <code>low</code> 起。</td></tr>
    <tr><td>這四款模型超過 272K 輸入時，整次請求改採長上下文費率。輸入與快取為 2 倍，輸出為 1.5 倍。</td></tr>
    <tr><td>Batch 為 Standard 半價，Fast 為 2 倍，皆依同等上下文長度計算。Astra 6.3 不支援 Flex 或 Ultrafast。Terra 6.1／Luna 有半價 Flex。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">官方來源</th><td><a href="https://developers.openai.com/api/docs/models/gpt-6.3-astra">GPT-6.3 Astra</a> · <a href="https://developers.openai.com/api/docs/models/gpt-6.2-sol">GPT-6.2 Sol</a></td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/models/gpt-6.1-terra">GPT-6.1 Terra</a> · <a href="https://developers.openai.com/api/docs/models/gpt-6-luna">GPT-6 Luna</a></td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/pricing">OpenAI API 價格</a> · <a href="https://openai.com/index/introducing-gpt-6-3-astra/">GPT-6.3 Astra 官方發布</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-11 UTC · Astra 6.3 API 與價格 · 其他 GPT 型號 2026-10-26／2026-11-19 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/gemini.svg" alt="" width="18" height="18" /> Gemini</strong></summary>

<a id="model-family-gemini" name="user-content-model-family-gemini"></a>

<table data-model-family="Gemini" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">目前推薦型號</th><td>Gemini 4 Hydrogen（<code>gemini-4-hydrogen</code>）</td></tr>
    <tr><td>Gemini 4 Neon（<code>gemini-4-neon</code>）</td></tr>
    <tr><td>Gemini 4 Carbon（<code>gemini-4-carbon</code>）</td></tr>
    <tr><td>Gemini 3.8 Flash</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">狀態</th><td>Hydrogen：stable。AI Studio／Gemini API 有免費與付費層。配額依 project、model 與 tier 而異。帳號可用性須另查。</td></tr>
    <tr><td>Neon／Carbon：正式可用，無免費層。Carbon 自 2026-11-10 開放付費 API。</td></tr>
    <tr><td>Flash：正式可用。</td></tr>
    <tr><td>退場提醒。 Google 已宣布棄用 Gemini 4 Argon（<code>gemini-4-argon</code>）。2026-12-15 起，AI Studio 不再提供該選項。舊 API 請求會轉到 Gemini 4 Carbon，並依 Carbon 收費。<a href="https://aistudio.google.com/docs/changelog#12-01-2026">官方遷移公告</a></td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Context</th><td>Flash：1,048,576 context／65,536 最大輸出。</td></tr>
    <tr><td>Carbon：輸入與輸出共用 1,048,576 token。預設同步輸出上限 65,536。</td></tr>
    <tr><td>Neon：輸入與輸出共用 1,048,576 token。預設同步輸出上限 65,536。</td></tr>
    <tr><td>Hydrogen：1,048,576 tokens 為輸入、thinking 與輸出共用的統一視窗。預設同步上限 65,536 含 thinking＋輸出。Long decode 須提高 max_output_tokens。搭配 background execution 或 client-side continuation。仍受共用視窗限制。</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">價格或授權</th><td>Standard API，每百萬 token（US$）。依各列標示讀取價格。</td></tr>
    <tr><td>Hydrogen Standard：每百萬 tokens 輸入／輸出（含 thinking）$1.50/$7.50。隱式快取輸入 $0.075。工具費另計。</td></tr>
    <tr><td>Neon：輸入／快取／輸出 $3/$0.15/$15。</td></tr>
    <tr><td>Carbon 至 2026-11-30：輸入／快取／輸出 $2/$0.10/$10。</td></tr>
    <tr><td>Carbon 自 2026-12-01：輸入／快取／輸出 $4/$0.20/$20。</td></tr>
    <tr><td>每百萬 token，US$。Flash：2026-12-31 前輸入／輸出 $0.75/$3.75。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">適合做什麼</th><td>Hydrogen：多模態輸入、文字輸出。支援 function calling 與 structured outputs。作為 Agent 比較選項。官方動態／未實測參考。</td></tr>
    <tr><td>Carbon 適合長時間、多步驟的程式工作。</td></tr>
    <tr><td>Neon 適合較複雜的程式或分析，兼顧完成速度。</td></tr>
    <tr><td>Flash 用於多模態與 Agent 練習。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">限制</th><td>需要長輸出時，先查型號是否支援 long decode 與 1M 共用視窗。</td></tr>
    <tr><td>Carbon／Neon 只支援自動快取。輸出費含推理 token，工具可能另計費。</td></tr>
    <tr><td>本章仍先用本機模型練習。</td></tr>
    <tr><td>Hydrogen 僅支援 implicit caching。不支援 explicit caching、Live API 或圖片／音訊生成。免費層內容可用於產品改善。Standard 付費層不使用，詳見條款。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方來源</th><td><a href="https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash">Gemini 3.8 Flash</a> · <a href="https://ai.google.dev/gemini-api/docs/pricing">Gemini API 定價</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-carbon">Carbon 規格</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/">正式開放</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-neon">Neon 規格</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/">發布公告</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-hydrogen">Hydrogen specs</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-4-hydrogen">Hydrogen pricing</a> · <a href="https://aistudio.google.com/docs/whats-new-gemini-4-hydrogen">Hydrogen migration</a> · <a href="https://aistudio.google.com/docs/terms">Terms</a> · <a href="https://aistudio.google.com/docs/rate-limits">Rate limits</a> · <a href="https://aistudio.google.com/docs/long-decode">Long decode</a></td></tr>
  </tbody>
</table>

<small>查核日期 · Gemini 家族 2026-10-29 UTC · Hydrogen 2026-11-15 UTC · Neon／Carbon 2026-11-19 UTC · Argon 退場與語音模型 2026-12-03 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/grok.png" alt="" width="18" height="18" /> Grok</strong></summary>

<a id="model-family-grok" name="user-content-model-family-grok"></a>

<table data-model-family="Grok" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">目前推薦型號</th><td>Grok 4.7（<code>grok-4.7</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>正式可用</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>500K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>xAI API：每百萬 token 輸入／cache hit／輸出 US$2/$0.50/$6；提示達 200K 時，整次請求改用 US$4/$1/$12</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>程式、工具呼叫與多步 Agent 任務</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>美國區域端點另加 10%；伺服器工具呼叫可能另計費</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://docs.x.ai/developers/models/grok-4.7">Grok 4.7 規格</a> · <a href="https://docs.x.ai/developers/pricing">xAI 價格</a></td></tr>
  </tbody>
</table>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/jev-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/jev.svg" alt="" width="18" height="18" /></picture> Jev（TypeSafe AI）</strong></summary>

<a id="model-family-jev" name="user-content-model-family-jev"></a>

<table data-model-family="Jev（TypeSafe AI）" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">目前推薦型號</th><td>TypeSafe direct：穩定 Jev 1.13（<code>jev-1.13.0</code>／<code>jev-latest</code>）</td></tr>
    <tr><td>Preview Jev 1.14（<code>jev-1.14.0</code>／<code>jev-preview</code>）</td></tr>
    <tr><td>Cloudflare route：<code>typesafe/jev</code></td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>1.13：正式模型；1.14：Preview。服務仍為 Early access</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>TypeSafe direct：64K／request，<code>state</code> 加最長 question 上限 32K。Cloudflare route：32K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>TypeSafe direct：US$0.042／百萬 input token，output 不計費。Cloudflare route：以 Cloudflare dashboard 為準</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>固定選項分類、路由、rubric 評分與 guardrail 判斷</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>不產生自由文字；機率不等於正確。程式與 Eval 決定門檻、權限與 fallback。262K 長 context 與圖片須另啟用，屬 experimental，不是預設</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://docs.typesafe.ai/models">TypeSafe 模型規格</a> · <a href="https://docs.typesafe.ai/introduction">Jev 入門</a> · <a href="https://typesafe.ai/blog/introducing-system-one-models-and-jev">Early access 公告</a> · <a href="https://developers.cloudflare.com/ai/models/typesafe/jev/">Cloudflare route</a> · <a href="https://docs.typesafe.ai/images">圖片限制</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-10-15 UTC</small>

</details>

<h3 id="model-access-both">同一家族兩種都有</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/qwen.svg" alt="" width="18" height="18" /> Qwen</strong></summary>

<a id="model-family-qwen" name="user-content-model-family-qwen"></a>

<table data-model-family="Qwen" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">目前推薦型號</th><td>Qwen4-Max（<code>qwen4-max</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>Alibaba Cloud Model Studio 正式提供的託管 API</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M tokens</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>API 依地區與部署範圍定價。以美國維吉尼亞區的 Virginia 部署為例。標準呼叫每百萬 token 的輸入價為 USD 1.50，輸出價為 USD 4.50。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>可用文字、圖片或影片當輸入，並以文字回傳；適合試作需要工具呼叫或結構化輸出的工作流。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>此處介紹的是託管 API，不是開放權重，也不取代本機練習的型號。自架時另查開放權重版本的授權與硬體需求；雲端使用前確認區域、端點與價格。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://www.alibabacloud.com/help/en/model-studio/qwen4-max">Qwen4-Max · Alibaba Cloud Model Studio</a> · <a href="https://huggingface.co/Qwen/Qwen3-4B">Qwen3-4B 官方模型卡</a></td></tr>
  </tbody>
</table>

<p class="model-release-note"><code>qwen4-max-preview</code> 已於 2026-11-25 退役。舊 ID 轉到 <code>qwen4-max</code>。按正式價格計費。 <a href="https://help.aliyun.com/en/model-studio/newly-released-models">Alibaba Cloud Model Studio</a></p>

<small>查核日期 · 2026-11-30 UTC · 官方文件，未實測 API</small>

<p class="model-release-note">想自架可另看 <a href="https://huggingface.co/Qwen/Qwen4-35B-A3B">Qwen4-35B-A3B</a>。權重採 Apache 2.0。<a href="https://ollama.com/library/qwen4">Ollama</a> 常用版本約 36–37 GB，這是下載大小，實際需要多少記憶體還要看設定。</p>

<small>Qwen4-35B-A3B 權重與下載大小 · 2026-12-11 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/deepseek.svg" alt="" width="18" height="18" /> DeepSeek</strong></summary>

<a id="model-family-deepseek" name="user-content-model-family-deepseek"></a>

<table data-model-family="DeepSeek" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">目前推薦型號</th><td>V4.1 Flash 1017（<code>deepseek-flash</code>）</td></tr>
    <tr><td>V4 Pro 0813（<code>deepseek-v4-pro</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>兩者 API 正式可用；Flash 1017 另有開放權重。舊 V4 Flash 已退役。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M context／384K 最大輸出</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td><p>美元（US$）／每百萬 token；以下依尖峰／離峰列。</p><p>Flash 未命中快取輸入 US$0.30/$0.15、輸出 US$1.20/$0.60、快取命中輸入 US$0.006/$0.003。</p><p>Pro 未命中快取輸入 US$1.32/$0.66、輸出 US$3.96/$1.98、快取命中輸入 US$0.044/$0.022。</p><p>Flash 1017 開放權重為 MIT；自架硬體與執行費另計。</p></td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>推理、程式與大量 token 任務</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td><p>舊 <code>deepseek-v4-flash</code> 仍導向 Flash 1017。舊 <code>deepseek-v4-flash-vision-exp</code> 同樣導向新版。舊名可用，不代表舊模型仍在服務。</p><p>尖峰：週一至五 UTC 01:00–04:00、06:00–10:00。中國公眾假期不算尖峰；其餘時間為離峰。</p><p>Flash 1017 權重是大型模型，不當作一般筆電的起手式。</p></td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://api-docs.deepseek.com/quick_start/pricing/">DeepSeek 模型與價格</a> · <a href="https://api-docs.deepseek.com/updates/">更新紀錄</a> · <a href="https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017">Flash 1017 官方權重</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-10-23 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/kimi-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/kimi.svg" alt="" width="18" height="18" /></picture> Kimi</strong></summary>

<a id="model-family-kimi" name="user-content-model-family-kimi"></a>

<table data-model-family="Kimi" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">目前推薦型號</th><td>Kimi K3.1 Pro（<code>kimi-k3.1-pro</code>）</td></tr>
    <tr><td>Kimi K3.1 Pro Highspeed（<code>kimi-k3.1-pro-highspeed</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>API 正式可用。首次儲值至少 US$1 後解鎖。Moonshot 已提供<a href="https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/main">官方權重分片</a>。採自訂 <code>kimi-k3.1-pro</code> 授權。硬體需求高，不適合入門本機練習。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1,048,576 token。</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">價格或授權</th><td>國際 API，每百萬 token，US$ 輸入／cache 讀／cache 寫（5 分鐘）／輸出；未含稅。</td></tr>
    <tr><td>Pro $2/$0.20/$2/$10。</td></tr>
    <tr><td>Highspeed $4/$0.20/$4/$20。</td></tr>
    <tr><td>重複前綴自動快取；1 小時保留另有寫入費率。API 按量計費，不等於 Kimi 會員或 Kimi Code 訂閱。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>長程式任務、看圖與影片、整理長文件。先用自己的任務測試，不把供應商分數當成成果保證。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">限制</th><td>固定開啟思考。<code>reasoning_effort</code> 可選 <code>low</code>／<code>high</code>／<code>max</code>，預設 <code>max</code>。工具對話須保留完整 assistant 訊息。</td></tr>
    <tr><td>K3 是前一代。K2 系列自 2026-10-31 不再開放新帳號，官方計畫於 2026 年底退役；不是已全部停用。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart">K3.1 Pro 指南</a> · <a href="https://platform.kimi.ai/docs/models">型號與遷移</a> · <a href="https://platform.kimi.ai/">國際 API 價格</a> · <a href="https://platform.kimi.ai/docs/pricing/chat">計費說明</a> · <a href="https://platform.kimi.ai/docs/guide/context-caching">快取計費</a></td></tr>
  </tbody>
</table>

<p class="model-release-note">阿里雲 Model Studio 另提供低延遲託管選項 <code>kimi-k3.1-pro-prime</code>，不是 Moonshot 直連的 API 型號，也不是另一套權重。 <a href="https://help.aliyun.com/en/model-studio/newly-released-models">Alibaba Cloud Model Studio</a></p>

<small>查核日期 · 2026-10-26 UTC · 2026-11-30 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/minimax.svg" alt="" width="18" height="18" /> MiniMax</strong></summary>

<a id="model-family-minimax" name="user-content-model-family-minimax"></a>

<table data-model-family="MiniMax" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">目前推薦型號</th><td>MiniMax M4（<code>MiniMax-M4</code>）</td></tr>
    <tr><td>MiniMax M3.1 Flash（<code>MiniMax-M3.1-Flash</code>）</td></tr>
    <tr><td>MiniMax M3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>M4／M3.1 Flash：MiniMax API 可用<br />M3：舊版 API，也提供開放權重</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>M4／M3：1M token。M3.1 Flash：以端點文件為準</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">價格或授權</th><td>每百萬輸入／快取讀取／輸出 token</td></tr>
    <tr><td>M4：US$0.80/$0.05/$3.10</td></tr>
    <tr><td>M3.1 Flash：US$0.15/$0.015/$0.60</td></tr>
    <tr><td>M3 權重採 MiniMax Community License</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>M4：跨多步的程式或視覺任務。M3.1 Flash：反覆處理簡單文字任務。M3：需要自架時比較</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>M4 權重仍待發布。自架或散布 M3 權重前先讀授權</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://platform.minimax.io/docs/pricing/overview">MiniMax API</a> · <a href="https://www.minimax.io/blog/m4">MiniMax M4</a> · <a href="https://huggingface.co/MiniMaxAI/MiniMax-M3">MiniMax M3</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-11 UTC · 官方文件，未實測 API</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/muse.webp" alt="" width="18" height="18" /> Muse</strong></summary>

<a id="model-family-muse" name="user-content-model-family-muse"></a>

<table data-model-family="Muse" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">目前推薦型號</th><td>Muse Wonder（<code>muse-wonder-1.0</code>）</td></tr>
    <tr><td>Muse Spark 1.3（<code>muse-spark-1.3</code>／<code>muse-spark-1.3-contributor</code>）</td></tr>
    <tr><td>Muse Ember 1.1（<code>muse-ember-1.1</code>）</td></tr>
    <tr><td>Muse Glimmer 30B</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>Wonder／Spark：Preview API；Ember：API 可用（僅 Standard 模式）；Glimmer：開放權重</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Wonder／Spark／Ember：1,048,576；Glimmer：131K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>每百萬輸入／cache hit／輸出 token。Wonder Standard：US$4/$0.20/$20。Spark Standard：US$1.25/$0.15/$4.25。Spark Contributor：US$0.10/$0.002/$0.20，允許 Meta 用內容訓練模型。Glimmer：Apache 2.0<br />Ember 1.1 Standard：US$0.07/$0.002/$0.35。長輸入不加價</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>Wonder 比較長任務與多檔程式工作。Spark 做較聚焦的雲端工作；Glimmer 做本機 Agent。Ember 可用來反覆做分類、擷取欄位或呼叫工具。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>產品 Muse、API 模型、開放權重是不同東西。Wonder API 沒有 Contributor。Wonder Full 只在特定 Muse Code 訂閱提供，不能用 max effort 取得。Spark 1.3 音訊支援仍不完整</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://dev.meta.ai/docs/models">Meta Model API 模型</a> · <a href="https://dev.meta.ai/docs/pricing-rate-limits">價格與資料方案</a> · <a href="https://huggingface.co/meta-models/Muse-Glimmer-30B">Muse Glimmer</a> · <a href="https://dev.meta.ai/docs/muse-ember">Muse Ember</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-11 UTC · 官方文件，未實測 API</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/mistral.svg" alt="" width="18" height="18" /> Mistral</strong></summary>

<a id="model-family-mistral" name="user-content-model-family-mistral"></a>

<table data-model-family="Mistral" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">目前推薦型號</th><td>Mistral Large 4（<code>mistral-large-4-0</code>）</td></tr>
    <tr><td>Medium 3.5（<code>mistral-medium-3-5-26-04</code>）</td></tr>
    <tr><td>Small 4（<code>mistral-small-4-0-26-03</code>）</td></tr>
    <tr><td>Large 3</td></tr>
    <tr><td>Ministral 3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>Large 4 可透過 Mistral API 使用。權重已於 2026-10-29 釋出。Small 4 正式可用。Medium 3.5 已棄用，新專案請選 Large 4。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Large 4：1M。Medium 3.5／Small 4：256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>每百萬 token，US$。Large 4 輸入／cache／輸出：US$0.70/$0.07/$2.10；權重採 Mistral Ecosystem Open-Weight License。Medium 3.5 權重採 Modified MIT。Small 4：$0.15/$0.60，Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>比較推理、視覺、程式與工具使用。想自架時，先選已有權重和授權的型號</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>Large 4 是開放權重，不代表完全開源；經營 Model-as-a-Service 業務的商業使用須另取得授權。自架須先評估記憶體與推論環境，不是一般筆電入門模型。不要把整個家族都當成 Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://docs.mistral.ai/models/mistral-large-4">Large 4 規格與價格</a> · <a href="https://mistral.ai/news/mistral-large-4-oss/">權重發布與授權說明</a> · <a href="https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B">官方模型卡</a> · <a href="https://docs.mistral.ai/resources/release-notes">發布狀態</a> · <a href="https://docs.mistral.ai/models/mistral-medium-3-5-26-04">Medium 3.5</a> · <a href="https://docs.mistral.ai/models/mistral-small-4-0-26-03">Small 4</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-11-25 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/hunyuan.svg" alt="" width="18" height="18" /> Hunyuan</strong></summary>

<a id="model-family-hunyuan" name="user-content-model-family-hunyuan"></a>

<table data-model-family="Hunyuan" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">目前推薦型號</th><td><code>Hy3</code>（TokenHub）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>正式可用</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>API：cache hit／輸入／輸出各 CNY 0.25／1／4，每百萬 tokens</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>中文推理與 Tencent Cloud 整合</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td><code>hy3-preview</code> 已於 2026-08-31 下線；Hy4 仍是 Preview</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://cloud.tencent.com/document/product/1823/130051">TokenHub 模型列表</a> · <a href="https://cloud.tencent.com/document/product/1823/130055">TokenHub 定價</a> · <a href="https://cloud.tencent.com/announce/detail/2391">Hy3 遷移公告</a> · <a href="https://huggingface.co/tencent/Hunyuan-A13B-Instruct">Hunyuan-A13B-Instruct (可下載權重)</a></td></tr>
  </tbody>
</table>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/glm.svg" alt="" width="18" height="18" /> GLM</strong></summary>

<a id="model-family-glm" name="user-content-model-family-glm"></a>

<table data-model-family="GLM" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">目前推薦型號</th><td>GLM-5.4 (<code>glm-5.4</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>Z.ai Model API 可用</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M token，輸出上限 128K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>API：輸入／cache hit／輸出各 US$1.40／$0.26／$4.40，每百萬 tokens</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>可讀文字、圖片或檔案，回傳文字。適合多步工具任務或看著畫面寫程式</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>推理一律啟用。可下載的 GLM-5.3 權重另見官方模型卡</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://docs.z.ai/guides/llm/glm-5.4">GLM-5.4</a> · <a href="https://docs.z.ai/guides/overview/pricing">Z.ai API</a> · <a href="https://huggingface.co/zai-org/GLM-5.3">GLM-5.3</a></td></tr>
  </tbody>
</table>

<p class="model-release-note">也可用 <a href="https://mistral.ai/news/glm-5-4/">Mistral Cloud</a> 的託管 API。Claude Code 的 Coding Plan 可用 <code>glm-5.4[1m]</code>，用量和 Model API 分開。 <a href="https://zcode.z.ai/en/docs/qa">ZCode FAQ</a></p>

<small>查核日期 · 2026-12-11 UTC · 官方文件，未實測 API</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/mimo-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/mimo.svg" alt="" width="18" height="18" /></picture> MiMo</strong></summary>

<a id="model-family-mimo" name="user-content-model-family-mimo"></a>

<table data-model-family="MiMo" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">目前推薦型號</th><td>MiMo V2.6 Pro（<code>mimo-v2.6-pro</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>正式可用 API</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M context／128K 最大輸出</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>Xiaomi API：每百萬 token 輸入／cache hit／輸出 US$0.435/$0.0036/$0.87；官方另列 CNY 3/0.025/6</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>長任務、工具呼叫與多模態輸入的 Agent</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>要確認帳號可用地區、配額與實際帳單；不要把供應商自述 benchmark 當跨模型排名</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://mimo.mi.com/models/en-US/mimo-v2.6-pro">MiMo V2.6 Pro 規格與價格</a> · <a href="https://mimo.mi.com/docs/en-US/api/model/list-models">MiMo API 模型列表</a> · <a href="https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL">MiMo-V2.6-Pro-RL (可下載權重)</a></td></tr>
  </tbody>
</table>

</details>

<h3 id="model-access-archive">歷史資料</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/yi-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/yi.svg" alt="" width="18" height="18" /></picture> Yi</strong></summary>

<a id="model-family-yi" name="user-content-model-family-yi"></a>

<table data-model-family="Yi" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">目前推薦型號</th><td>Yi-34B／Yi-9B 及 200K 變體</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>凍結／歷史</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>200K（部分舊型號）</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>官方 repo 授權；現行 API 價格官方未公布</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>重現既有 Yi 實驗、自架歷史基線</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>官方 repo 未證明目前仍有維護或現行 frontier 後繼型號；新專案先選現行型號</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://github.com/01-ai/Yi">01.AI Yi repository</a></td></tr>
  </tbody>
</table>

</details>

<details markdown="1">
<summary>按任務找模型時要查什麼？</summary>

- **寫程式或用工具**：先用自己的小題目比較 GPT-6.2 Sol、GPT-6.3 Astra 或 Gemini 4 Neon，確認模型支援需要的工具。
- **長文件、圖片或影音**：先查 Gemini 4 Hydrogen 或 Kimi K3.1 Pro 支援哪些輸入，再用自己的資料試一次。
- **中文文字任務**：可用同一題比較 DeepSeek V4.1 Flash 和 GLM-5.3 的答案，再看價格、輸出上限和可用性。
- **在固定選項中分類或評分**：Jev 1.13（服務 Early access）回傳 Choice、Score 或 Noul 的機率結果。低信心時請人或另一個模型複查。要執行高風險動作，先請人批准。
- **離線或自己部署**：先確認 Llama 4、Qwen3-4B 或 Gemma 4 的授權與硬體需求，再測實際速度。

</details>

想做會聽、能即時用聲音回答的 Agent，可選讀 [Gemini 4 Live](https://aistudio.google.com/docs/models/gemini-4-live)。要做即時語音翻譯，另看 [Gemini 4 Live Translate](https://aistudio.google.com/docs/models/gemini-4-live-translate)。兩者使用 Live API，執行前先看[官方價格](https://aistudio.google.com/docs/pricing#gemini-4-live)。

**API 與決策模型選讀**：完成一般請求後，再依任務需求比較。

- **Ultrafast（加價低延遲服務層）**：讓 Astra／Sol 6.2 等支援的模型更快回應。先查 [官方指南](https://developers.openai.com/api/docs/guides/ultrafast-mode)與當期費率。
- **持續推理（Persistent Reasoning）** · 先把一個任務交給 Astra 分步做，做完一步就看結果，再決定下一步。這是 API 的實驗功能，單次推理時限最長 24 小時。先讀 [官方指南](https://developers.openai.com/api/docs/guides/persistent-reasoning)，再決定工具權限、費用與何時停下來請人確認。
<!-- decision-electives:start -->
- **Decisions API（判斷介面，正式可用）**：讓 `gpt-6-luna` 從固定答案中分類、評分或估計機率。每次請求最多 400 個問題，不會自己執行工具。一般未命中快取輸入為 US$0.10／百萬 token，不收輸出 token 費。快取、長上下文與區域加價另查 [官方指南](https://developers.openai.com/api/docs/guides/decisions)；這不是一般文字生成的價格。
- **Clef（可自架的決策模型）**：把文字、圖片與固定選項交給它，取回各答案的機率，不用它寫文章。Cloudflare 的 27B 權重採 Apache-2.0；它不是 Jev 的型號，也不是聊天模型。[官方模型卡](https://huggingface.co/Cloudflare/clef) 的實測環境使用 H200，不能據此保證一般筆電可跑。這裡只提供選讀，未實測本機執行。

兩者的分數都不是行動許可。先用自己的案例檢查錯誤，再由程式檢查權限；不確定或高風險時交給人。
<!-- decision-electives:end -->

<small>Persistent Reasoning（持續推理）查核 · 2026-12-11 UTC</small>

<small>GPT 選讀查核 · 2026-10-15 UTC</small>

<small>Decisions 與 Clef 選讀查核 · 2026-10-23 UTC</small>

<small>全表查核 · 2026-09-22 UTC</small>

</details>

<details markdown="1">
<summary>🧪 補充解釋、排錯與個人評測工具</summary>

**為什麼 temperature 會改變輸出**

LLM 每一步都會預測下一個 token 的機率分布，再依設定選出候選。低 temperature 讓分布更集中；高 temperature 讓較少見的候選也有機會被選到。`max_tokens` 是輸出上限，不是保證輸出長度。這個模型只是理解參數的簡化圖像；實際行為仍依供應商實作。

**常見問題**

- `Connection refused`：確認 `ollama serve` 正在執行，且 `base_url` 的 port 是 11434。
- 找不到模型：先用 `ollama list`，再以 `ollama pull gemma4:e4b` 安裝；不要自行猜測 tag。
- 回應被截斷：先檢查 `finish_reason`，再確認模型的 context window。若 `finish_reason="length"` 且答案未完成，可適度提高 `max_tokens` 或縮短回答要求；若提示與對話歷史超出 context window，則縮短輸入。
- Ollama 回傳空白內容或 `finish_reason="length"`：`max_tokens` 限制單次生成；回報者使用 `gemma4:e4b` 搭配 Ollama 0.34.2 時，thinking 可能會耗用這個上限。兩個 Path A 範例設為 `reasoning_effort="none"`，並只接受 `finish_reason="stop"` 且非空白的 `content`；此設定僅有該模型／版本的證據，換版或換模型前請先確認相容性。這是單次輸出上限，不是付費 API 額度。
- API 失敗：先保存型號、狀態碼與 request id；只有暫時性網路／服務錯誤才重試，認證與 context 錯誤應先修正輸入。
- 成本對不上：把 input 與 output 分開乘單價；快取命中、批次與方案可能改變實際價格。

**第三方 benchmark**

[Artificial Analysis](https://artificialanalysis.ai/)、[Arena AI](https://arena.ai/leaderboard/chat/text)、[LLM Leaderboard](https://llmleaderboard.com/)、[Hugging Face Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard) 與 [SuperCLUE](https://www.superclueai.com/) 可作為個人任務的評測工具。它們不是供應商的官方規格，也不能取代你的資料、提示與延遲測試。

</details>

## 自我檢查

- [ ] 少了小文的回覆，我能說出哪兩人有空、還缺誰的資料。
- [ ] 我能說明為什麼可以查空檔，卻還不能寄邀請。
- [ ] 我能用自己的話說出 token、context window 和 temperature 各影響什麼。

**有做程式練習的話，再檢查這兩項。**

- [ ] 我用本機或雲端 API 跑完練習 1，能從 `usage` 找到輸入和輸出 token 數。
- [ ] 我能用這兩個數字和雲端費率估算費用，說出選本機或雲端的理由和限制。

> ✅ 到 [Stage 2 — Prompt Engineering](02-prompt-engineering.md)，試著把「資料不夠就先問我」寫進要求。
