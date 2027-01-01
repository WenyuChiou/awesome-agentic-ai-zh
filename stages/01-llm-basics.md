# Stage 1 — 認識語言模型

> **繁體中文** | [简体中文](./01-llm-basics.zh-Hans.md) | [English](./01-llm-basics.en.md)

<a id="stage-1--llm-基礎llm-basics" name="user-content-stage-1--llm-基礎llm-basics"></a>

「午餐我記錯了，是 130 元。」助手怎麼知道要把午餐的 120 元換掉？它回答時，能參考你前面列的三筆餐費。

換個例子。如果你問 <a class="agent-product" href="https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/"><img class="aaz-brand-icon" src="../resources/ui/brands/muse.webp" alt="" width="24" height="24" align="absmiddle" /> <strong>Meta Muse</strong></a>「東京今天會下雨，出門要帶什麼？」它可能會提醒你帶傘。

助手回答問題時，靠的是**大型語言模型（Large Language Model，LLM）**。你可以把它想成助手的「大腦」。可是，它怎麼會從「下雨」想到「傘」？

<!-- freshness: canonical=stages/01-llm-basics.md; verified_on=2026-12-20; scope=models,pricing,availability,deprecations,model-lifecycle; max_age_days=90 -->

## 📌 學習目標

- 用自己的話說明，模型怎麼接著寫出一句話。
- 分清楚模型能參考哪些資料，一次能處理多少內容。
- 看出哪些資訊還要另外查證。
- 知道什麼時候用雲端模型，什麼時候考慮在自己的電腦上跑。

<a id="語言模型怎麼回答" name="user-content-語言模型怎麼回答"></a>
<a id="動手試試看" name="user-content-動手試試看"></a>
<a id="同樣是週二下午差在哪裡" name="user-content-同樣是週二下午差在哪裡"></a>
<a id="模型回答時能參考哪些資料" name="user-content-模型回答時能參考哪些資料"></a>

### 「今天出門記得帶……」

光看這半句話，你可能想到鑰匙、手機或錢包。前面多了一句「東京今天會下雨」，你是不是更容易想到雨傘？

模型產生文字也有點像接話。文字會先分成一小段一小段，每一段叫作**詞元（Token）**。模型根據前面的內容，估計下一個詞元有哪些可能、各有多大機率。系統選出一個，接到原來的文字後面，再繼續選下一個。

**用現成的助手（A）**，讀到「必修閱讀」前，試答[自我檢查](#自我檢查)前四題，就能接著讀 Stage 2。**請助手改程式（B）**，再看必修閱讀前兩份。**自己寫程式（C）**，先做[第一個練習](#第一次練習怎麼開始)，C1 會用到。

<a id="三個核心詞" name="user-content-三個核心詞"></a>
<a id="1-token詞元" name="user-content-1-token詞元"></a>
<a id="2-context-window上下文視窗" name="user-content-2-context-window上下文視窗"></a>
<a id="3-temperature溫度" name="user-content-3-temperature溫度"></a>

<a id="先認識六個核心詞"></a>
## 🧩 先認識六個核心詞

試著開一個新對話，只說「改成 130 元」。少了前面的餐費明細，助手還知道你指的是午餐嗎？

建議先看懂前三個詞。第四個知道意思就好，最後兩個等寫程式時再回來看。

<div class="reader-core-terms" role="region" tabindex="0" aria-label="語言模型的六個核心詞">
<table align="center">
  <thead><tr><th scope="col">先看什麼？</th><th scope="col">正式核心詞</th><th scope="col">白話說法</th><th scope="col">這次有什麼用？</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">能參考哪些內容？</th><td><strong>Token（詞元）</strong></td><td>模型處理文字的小單位。</td><td>一個字可能拆成幾個詞元，幾個字也可能合成一個詞元。</td></tr>
    <tr><td><strong>Context（上下文）</strong></td><td>這次回答時，模型能參考的內容。</td><td>從「午餐記錯了」看出要改哪一筆。</td></tr>
    <tr><td><strong>Context Window（上下文視窗）</strong></td><td>一次容得下多少詞元，就像桌面能攤開多少資料。</td><td>提問、資料和回答都要占空間。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">下一段文字怎麼選？</th><td><strong>Temperature（溫度）</strong></td><td>調低時，機率高的詞元更容易被選中。</td><td>調高時，其他說法也比較容易出現。</td></tr>
    <tr><td><strong>Top-K</strong></td><td>只留下機率最高的 K 個候選詞元。</td><td>如果 K 是 3，這一步就從前三個裡選一個。</td></tr>
    <tr><td><strong>Top-P</strong></td><td>從機率最高的詞元開始，累加到指定的比例。</td><td>假設只有三個選項，機率是 60%、30%、10%。P 設為 0.9，前兩個加起來正好是 90%，就留下這兩個。</td></tr>
  </tbody>
</table>
</div>

用一般的聊天助手，通常不用自己調這些設定。就算把溫度調得很低，模型也不會因此知道美術館今天有沒有開。

### 說得很像真的，就能放心照做嗎？

「這間美術館每天早上九點開門」聽起來很合理。要是官網明明寫著今天休館，照著這個答案走，就會白跑一趟。

模型有時會編出聽來很像真的內容。這種現象叫**幻覺（Hallucination）**。碰到票價、營業時間，先看資料從哪裡來，再對照你要去的日期。

**執行前先確認權限**。模型可以建議你改去博物館。要替你買票，助手還得有購票權限，也要先問過你。

### 雲端和本機怎麼選？

- **雲端模型**在服務商的電腦上執行。只想試排一趟旅行，用平常開的助手就能開始。
- **本機模型**在自己的裝置上執行。想離線使用，可以先確認電腦跑不跑得動。查最新的開館公告仍然要連網。

想比較型號、用量或費率時，再[查模型規格](#user-content-model-reference)。

## 📚 必修閱讀

先看前兩份，了解模型怎麼學、文字怎麼切成詞元。這些頁面多半是英文，第 2 份還有程式碼，先看文字說明就好。走路線 A 可以先跳過，不影響後面的練習。其餘資料留到選模型或做練習時再查。

1. [OpenAI：模型怎麼學](https://openai.com/policies/how-chatgpt-and-our-foundation-models-are-developed/) — 訓練資料怎麼影響模型？
2. [Hugging Face 分詞範例](https://huggingface.co/learn/llm-course/chapter2/4) — 同一句話，按字、按詞和按詞的一部分來切，結果差在哪裡？
3. [Google：調整語言模型](https://developers.google.com/machine-learning/crash-course/llm/tuning) — 改提示詞、微調和蒸餾有什麼差別？
4. [Anthropic：Claude 模型總覽](https://platform.claude.com/docs/en/models/overview) — 一次能讀多少？怎麼算錢？
5. [OpenAI 模型文件](https://developers.openai.com/api/docs/models) — 查型號和費率。
6. [Google Gemini 模型文件](https://ai.google.dev/gemini-api/docs/models) — 看哪些版本還在預覽，以及一次能讀多少。
7. [Ollama 官網](https://ollama.com) — 安裝並啟動本機服務。

助手查對了開館時間，卻一天排了四個景點。明明說好「不要太趕」，怎麼還是這麼趕？到 [Stage 2 練習寫提示詞](02-prompt-engineering.md)，把想法說得更具體。

<a id="模型怎麼從資料走到-agent" name="user-content-模型怎麼從資料走到-agent"></a>
<a id="我週二下午有怎麼接" name="user-content-我週二下午有怎麼接"></a>
<a id="會接話就會回答你的問題嗎" name="user-content-會接話就會回答你的問題嗎"></a>
<a id="那週二下午這個答案從哪裡來" name="user-content-那週二下午這個答案從哪裡來"></a>
<a id="如果小文改口了呢" name="user-content-如果小文改口了呢"></a>
<a id="怎麼教模型先問清楚" name="user-content-怎麼教模型先問清楚"></a>
<a id="agent-怎麼幫我做事" name="user-content-agent-怎麼幫我做事"></a>

<a id="模型怎麼學會"></a>
## 🎓 模型怎麼學會？

**訓練**時，模型從例子中學習。用學到的東西回答你這次的問題，叫作**推論（Inference）**。

<details markdown="1" class="model-training-options">
<summary>選讀｜從模型訓練到 AI 代理人</summary>

**先學會接話。** 模型用大量資料練習預測下一個詞元，再根據預測和原文的差距，調整影響預測的數值，也就是**權重**。這叫**預訓練（Pre-training）**。練出來的**基礎模型（Base Model）** 已經能接著往下寫。

<!-- model-view:1-3 -->

**再學怎麼照要求回答。** 你問「下雨去哪裡玩？」希望得到的是室內景點建議。開發者可以用示範和回饋做**後訓練（Post-training）**。學過怎麼遵循指令的模型，叫作**指令模型（Instruct Model）**。用特定資料繼續調整權重，叫作**微調（Fine-tuning）**。

- **監督式微調**　給模型看好答案，讓它照著學。這叫 Supervised Fine-Tuning（SFT）。
- **直接偏好最佳化**　用一對回答教模型選出人們比較喜歡的那種寫法。這叫 Direct Preference Optimization（DPO）。
- **強化學習**　讓模型從獎勵中學習，稱為 Reinforcement Learning（RL）。用人的評價來引導它，就是**人類回饋強化學習** Reinforcement Learning from Human Feedback（RLHF）。

<!-- model-view:4-5 -->

**這次你提供了什麼？** 模型在訓練時學到下雨和帶傘的關係。「東京今天會下雨」是你這次告訴它的。**推論（Inference）** 時通常不會改動權重。

<!-- model-view:6 -->

**代理人怎麼查休館日？** 你交代任務的話叫**提示詞（Prompt）**。模型可以建議去查官網。**執行架構（Harness）** 負責檢查權限。沒權限就停止，有權限才能用瀏覽器這類**工具（Tools）** 執行查詢動作。這就是 **Model + Harness** 的分工。

有些代理人能用**記憶（Memory）** 保留你偏好室內景點這類資訊。先找出場館公告，再用查到的資料回答，叫作**檢索增強生成** Retrieval-Augmented Generation（RAG）。

看圖時，先看上排第 1–5 格，了解模型怎麼學。再看右下角第 6 格，看它怎麼回答。左下角的「Agent 系統」，是配在模型外面的功能。

![上排第 1 到 3 格是資料、預訓練和基礎模型。第 4 格是後訓練，用 SFT、DPO、RLHF 三種方法教。第 5 格是指令模型。右下第 6 格是推論，讀這次的問題，寫出回答。左下是 Agent 系統，有提示詞、先查再答（RAG）、記憶、工具和執行架構，箭頭指向推論。](../resources/diagrams/model-lifecycle-to-agent.png)

還有其他做法。**群組相對策略最佳化** Group Relative Policy Optimization（GRPO）會比較同一題的多個回答。**參數高效微調** Parameter-Efficient Fine-Tuning（PEFT）只調整少量參數，例如**低秩調適** Low-Rank Adaptation（LoRA）只訓練額外加上的小矩陣。

讓小模型跟著另一個模型學叫**蒸餾（Distillation）**。用較少位元表示數值叫**量化（Quantization）**。詳見[模型訓練與調整選修指南](../resources/model-training-guide.md)。

</details>

<a id="常見的-ai-agent-有哪些" name="user-content-常見的-ai-agent-有哪些"></a>
<a id="agent-可以幫你做哪些事" name="user-content-agent-可以幫你做哪些事"></a>

想看看還有哪些助手？回到 <a href="00-foundations.md#agent-types" target="_self">Stage 0 的使用例子</a>。也可以[請 AI 陪你練](../resources/study-plan.md)，或[看看程式怎麼查天氣](./03-tool-use-and-hello-agent.md)。

<a id="第一次練習怎麼開始" name="user-content-第一次練習怎麼開始"></a>

<a id="想用程式問模型嗎選讀" name="user-content-想用程式問模型嗎選讀"></a>

## 💻 想用程式問模型嗎？（路線 C 建議先做）

程式透過**應用程式介面（Application Programming Interface，API）** 向模型提問、接收回答。想試寫程式時，選一條路就好。

**只用 App 聊天，也要付 API 費用嗎？** App 內建的聊天功能通常已經包含在你的方案裡。用程式呼叫模型時，才需要看下面的 API 價格。

- 想在自己的電腦上跑，選**本機 Ollama**。免付模型 API 費用。
- 已經有 Anthropic 的 API 金鑰，可以選**雲端 Anthropic**。先看費率再執行。

選好了，先裝好下面的工具，再做[練習 1](#練習-1用程式問模型一句話)。

## 🚪 進入條件

兩種跑法都要先裝 [`uv`](../resources/setup-guide.md#install-python)，它會幫你準備 Python。選本機版的話，再裝 [Ollama](https://ollama.com)，並在終端機執行 `ollama pull gemma4:e4b` 下載模型，不需要雲端金鑰。

第一次開終端機？Windows 在開始功能表搜尋「PowerShell」，macOS 用 Spotlight 搜尋「終端機」。

第一次跑 Python，可以先試[用 Python 查資料的範例](../resources/first-python.md#first-local-exercise)。

<details markdown="1">
<summary>想知道要裝什麼、要花多少時間和錢？</summary>

程式練習約需 5–8 小時，可以分一週做完。只要準備你選的那一種。

- **本機版** 裝好 Ollama 並打開它，再到終端機執行 `ollama pull gemma4:e4b` 下載模型。檔案有好幾 GB，先看看硬碟空間夠不夠。如果電腦記憶體不夠，可以試 `gemma4:e2b`，程式裡的型號也要一起換。
- **雲端版** 可以先照[金鑰設定範例](../examples/README.md#cloud-key)設定 `ANTHROPIC_API_KEY`。在同一個終端機視窗執行程式。關掉視窗後要重設。
- **照設定指南建過 `.env`？** 把練習的程式存在同一個資料夾，指令開頭改成 `uv run --env-file .env` 就好。

別把金鑰貼進對話或寫進程式碼。Python 和套件不用另外裝，`uv` 執行時會準備好。

本機每次的模型 API 費用是 $0，仍會用到電和時間。雲端按用量計費。要估整章的費用，先看每題會送幾次請求，再加總各題費用。

</details>

## 🛠 動手練習

**這三題要在電腦上跑程式，主要給路線 C。** 走路線 A，可以直接做[自我檢查](#自我檢查)的前四題。走路線 B，先看[必修閱讀](#-必修閱讀)的前兩份，再做那四題。

還沒裝工具，建議先看[進入條件](#-進入條件)。練習 1 先看回答，練習 2 數詞元，練習 3 估時間和費用。

<a id="練習-1llm-apihello-world"></a>
### 練習 1：用程式問模型一句話

**成果**　看模型的一句自我介紹，再找用量紀錄 `usage`。

不管走哪條學習路線，都可以選**本機版**或**雲端版**。本機版用自己電腦上的模型，雲端版呼叫 Anthropic 這類雲端服務。

**SDK（Software Development Kit，軟體開發工具包）** 負責送出問題。把下面的範例程式存成 `practice_1.py`，在同一個資料夾開終端機，執行這一行。[`uv`](../resources/setup-guide.md#install-python) 會幫你準備好這個 SDK。

```bash
uv run --python 3.12 --with openai python practice_1.py
```

- 已經有自己的 Python 環境？先執行一次 `python -m pip install openai`，之後執行 `python practice_1.py` 就好。
- 選雲端版的話，把 `openai` 換成 `anthropic`，檔名換成 `practice_1_anthropic.py`。
- 練習 2、3、6 的執行方式一樣，換掉檔名就好。
- 出現錯誤時，可以先對照練習 3 後面的[常見錯誤訊息](#-卡住了先看是哪一種)。

**看用量。** 本機的輸入和輸出詞元數寫在 `prompt_tokens`、`completion_tokens`。雲端寫在 `input_tokens`、`output_tokens`。

**單次預算。** 本機 Ollama 的 API 費用是 $0。雲端 Anthropic Haiku 5.5 按用量計費。每百萬輸入／輸出 token 的美元費率，提示不超過 100K token 時為 `$0.10/$0.50`，超過時為 `$0.50/$2.50`。

<small>費率查核 · 2026-12-22 UTC</small>

**階段預算。** 本機反覆跑仍為 $0。雲端以 3–5 次的實際費用加總。

<details markdown="1" open>
<summary>📋 <b>範例程式 — 本機版（Ollama <code>gemma4:e4b</code>、預設）</b>（複製到 <code>practice_1.py</code>）</summary>

<a id="practice-1-local" name="user-content-practice-1-local"></a>

```python
# 套件：openai（Ollama 也能用它連線）
# 先打開 Ollama，再執行一次 ollama pull gemma4:e4b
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
<summary>📋 <b>範例程式 — 雲端版（Anthropic API、選擇性）</b>（複製到 <code>practice_1_anthropic.py</code>）</summary>

<a id="practice-1-cloud" name="user-content-practice-1-cloud"></a>

```python
# 套件：anthropic
# 金鑰放在環境變數 ANTHROPIC_API_KEY，別寫進這個檔案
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

<a id="練習-2tokens"></a>
### 練習 2：換成英文問，詞元數會一樣嗎？

**成果**　同樣請模型用一句話描述一隻貓，改用英文問，詞元數會一樣嗎？先看輸入，再比較每次回答最短和最長用了多少詞元。

**單次與整章預算**　本機每種語言跑 10 次，API 費用 $0。雲端各跑 20 次，**共 40 次請求**。想先試 4 次？把 `range(20)` 改成 `range(2)`。程式會算出這一題的費用。

<details markdown="1">
<summary>📋 <b>範例程式 — 本機版（Ollama <code>gemma4:e4b</code>、預設）</b>（複製到 <code>practice_2.py</code>）</summary>

```python
# 套件：openai（Ollama 也能用它連線）
# 先打開 Ollama，再執行一次 ollama pull gemma4:e4b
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
<summary>📋 <b>範例程式 — 雲端版（Anthropic API、選擇性）</b>（複製到 <code>practice_2_anthropic.py</code>）</summary>

```python
# 套件：anthropic
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

client = anthropic.Anthropic()
PROMPTS = {"中文": "用一句話描述一隻貓在做什麼。", "English": "Describe in one sentence what a cat is doing."}

total_in = total_out = 0
for label, prompt in PROMPTS.items():
    input_count = 0
    output_tokens = []
    for _ in range(20):
        # 新版 Anthropic 套件不收 temperature，這裡用預設值
        msg = client.messages.create(model="claude-haiku-4-5", max_tokens=80,
                                     messages=[{"role": "user", "content": prompt}])
        input_count += msg.usage.input_tokens
        total_out += msg.usage.output_tokens
        output_tokens.append(msg.usage.output_tokens)
    total_in += input_count
    n = len(output_tokens)
    mean = sum(output_tokens) / n
    print(f"[{label}] input_total={input_count} input_mean={input_count / n:.1f}")
    print(f"output min/max/mean={min(output_tokens)}/{max(output_tokens)}/{mean:.1f}")

print(f"input_total={total_in} output_total={total_out}")
print(f"Estimated USD: {(total_in + 5 * total_out) / 1_000_000:.6f}")
```

這一題用 Haiku 4.5，和練習 1 的 5.5 不同。換模型時，記得更新計費公式裡的單價。按 [Haiku 4.5 標準費率](https://platform.claude.com/docs/en/about-claude/pricing)試算，每百萬詞元輸入 US$1、輸出 US$5。最後兩行是兩種語言合計的用量和費用。

<small>費率查核 · 2026-12-18 UTC</small>

</details>

<a id="練習-3pricing--latency"></a>
### 練習 3：要等多久、花多少錢？

**成果**　請模型自我介紹。本機範例跑 5 次，看平均等了幾秒。這段等待時間叫 **延遲（Latency）**。雲端範例跑 1 次，看這次花了多少錢。

**單次與整章預算**　本機 API 費用 $0。雲端用 Haiku 5.5。把輸入和輸出詞元數各乘上每百萬詞元的單價，加總後除以 1,000,000。用量和費率相近，才能照這次的費用推算 1,000 次。整章要按各題的模型和用量分開算，再加起來。

<details markdown="1">
<summary>📋 <b>範例程式 — 本機版（Ollama <code>gemma4:e4b</code>、量 latency）</b>（複製到 <code>practice_3.py</code>）</summary>

```python
# 套件：openai
# 先打開 Ollama，再執行一次 ollama pull gemma4:e4b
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
print("💡 對照雲端版：請以實際 input/output usage 與官方費率估算 1000 次成本，再和本機等待時間比較。")
```

</details>

<details markdown="1">
<summary>📋 <b>範例程式 — 雲端版（Anthropic API、算 $ 成本）</b>（複製到 <code>practice_3_anthropic.py</code>）</summary>

```python
# 套件：anthropic
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

# Anthropic 公開計價（每 1M token、USD）— 跑前對照 https://www.anthropic.com/pricing
PRICING = {
    "claude-haiku-5-5":   {"input": 0.10, "output":  0.50},
    "claude-sonnet-5-6":  {"input": 2.00, "output": 10.00},
    "claude-opus-5-6":    {"input": 4.00, "output": 20.00},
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

<a id="-卡住了先看是哪一種"></a>

## 🙋 連線、回答或費用有問題？

- **連不上（`Connection error`、`Connection refused`）**　先確認 Ollama 已啟動，再看 `base_url` 的連接埠是不是 `11434`。還沒啟動可以執行 `ollama serve`。
- **找不到模型**　執行 `ollama list`，看看電腦裡有哪些型號。少了這章的預設模型，就執行 `ollama pull gemma4:e4b`。
- **回答只寫了一半**　先看停下來的原因，本機版寫在 `finish_reason`，雲端版寫在 `stop_reason`。看到 `length` 或 `max_tokens`，就是碰到一次回答的詞元上限。可以要求簡短一點，或調高 `max_tokens`。如果是對話太長，先刪掉用不到的內容。
- **雲端請求失敗**　記下型號、狀態碼和請求編號。先檢查金鑰和輸入長度。只有暫時性的連線或服務問題才值得重試。
- **帳單和試算有差距**　先核對輸入和輸出的單價，再查快取、批次和方案費率。
- **同一題，每次答得不太一樣**　這很正常。溫度低，比較容易選到機率高的詞元。溫度高，其他詞元被選到的機會也會增加。

<details markdown="1">
<summary>Ollama 的回答是空的？</summary>

模型可能把詞元花在思考上，還沒回答就碰到 `max_tokens`，這時會看到 `finish_reason="length"`。這是單次輸出上限，不是付費 API 額度。

所以練習 1、2、6 的本機範例用 `reasoning_effort="none"` 關掉思考，也只接受 `finish_reason="stop"` 的完整回答。有人在 `gemma4:e4b` 搭配 Ollama 0.34.2 時遇過這個問題。換模型或用舊版時，再確認一次相容性。

</details>

## 🎯 精選 Projects

<a id="推薦-capstone個人文件摘要成本品質比較器"></a>
### 推薦小專案：比較兩個模型的摘要

挑三則旅行筆記，看看助手能不能分清楚哪些事已經確定。

```text
請用兩句話整理行程。
還沒查到的事標成「待確認」。

第三天要去室內景點。
美術館那天休館。
歷史博物館的開館時間還沒查。
```

**看結果**　美術館休館，歷史博物館的開館時間仍是「待確認」。如果摘要直接說歷史博物館有開，就多加了原文沒有的資訊。

想把它做成自己的摘要工具？挑 3–5 段你有權使用的文字，先列出每段不能漏的事。

1. 用同一個提示詞，請本機 Ollama 和雲端 Anthropic 各寫一份摘要。文字太長就分段。傳到雲端前，先確認你有權分享內容。
2. 記下型號、輸入和輸出的詞元數、等了多久、花了多少錢。
3. 對照清單，看看各漏了什麼。下次你會選哪個模型？為什麼？

<details markdown="1">
<summary>另外幾個可以自己做的小專案</summary>

**其他 Project（按難度）**

- 入門：多語言 token 計數器、單句摘要器、temperature 對照表。
- 中階：跨供應商 prompt 評測器、錯誤重試包裝器、本機模型延遲儀表板。
- 延伸：小型文件分批摘要流程、可配置的模型路由器、隱私資料的本機推論服務。

</details>

**學習資源**

想看程式怎麼寫，先翻官方範例。想知道模型怎麼學，可以從中文教材或英文課程挑一份。星星代表這份地圖的推薦程度。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="學習資源" data-stage-projects="true">
<table align="center">
  <thead><tr><th scope="col">分類</th><th scope="col">資源</th><th scope="col">推薦度</th><th scope="col">用途／狀態</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方 API 入門</th><td><a href="https://github.com/anthropics/claude-cookbooks">Anthropic Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看 Claude 如何用工具、分批處理請求，或重用提示詞。</td></tr>
    <tr><td><a href="https://github.com/anthropics/courses">Anthropic Courses</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>已封存。可以看舊例子，動手時請用下方的 API Quickstart。</td></tr>
    <tr><td><a href="https://github.com/openai/openai-cookbook">OpenAI Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>讓模型按指定格式回答，或請程式執行函式。</td></tr>
    <tr><td><a href="https://platform.claude.com/docs/en/get-started">Anthropic Claude API Quickstart</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>試著用程式問 Claude 一個問題。做雲端版才需要。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">中文教材</th><td><a href="https://github.com/datawhalechina/happy-llm">happy-llm</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>用中文認識語言模型和訓練方法。</td></tr>
    <tr><td><a href="https://github.com/datawhalechina/llm-universe">llm-universe</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>練習接上知識庫，讓模型查過資料再回答。</td></tr>
    <tr><td><a href="https://github.com/datawhalechina/llm-cookbook">llm-cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Andrew Ng 課程的中文改編。更新較慢。</td></tr>
    <tr><td><a href="https://github.com/jingyaogong/minimind">minimind</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>從頭訓練小模型。授權為 Apache-2.0。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">英文課程</th><td><a href="https://huggingface.co/learn/llm-course/chapter1/1">Hugging Face — LLM Course</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看文字怎麼切成詞元，再學 Transformer 如何處理這些詞元。</td></tr>
    <tr><td><a href="https://academy.langchain.com/">LangChain Academy</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>免費官方課程，從查資料回答問題（RAG）學到使用 Agent。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">本機執行</th><td><a href="https://github.com/ollama/ollama">ollama</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>跟著本章的本機版，在自己的電腦上跑模型。</td></tr>
    <tr><td><a href="https://github.com/ggml-org/llama.cpp">llama.cpp</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看模型如何減少佔用的空間，再在本機產生回答。</td></tr>
    <tr><td><a href="https://github.com/mudler/LocalAI">LocalAI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>自己架設相容於 OpenAI API 的服務。</td></tr>
    <tr><td><a href="https://github.com/ml-explore/mlx">mlx</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>用 Apple Silicon 電腦做機器學習。</td></tr>
    <tr><td><a href="https://github.com/raullenchai/Rapid-MLX">Rapid-MLX</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>在 Apple Silicon Mac 上跑本機模型，OpenAI 和 Anthropic 的 SDK 都能連。還沒實測。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">從零理解</th><td><a href="https://www.youtube.com/watch?v=kCc8FmEb1nY">Karpathy — Let's build GPT from scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>跟著影片用 PyTorch 從頭做出 GPT。</td></tr>
    <tr><td><a href="https://github.com/rasbt/LLMs-from-scratch">LLMs-from-scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>對照書和程式碼，深入學分詞、注意力機制和訓練。</td></tr>
    <tr><td><a href="https://github.com/karpathy/LLM101n">LLM101n</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐</span></td><td>課綱已封存，只供回顧。</td></tr>
  </tbody>
</table>
</div>

<small>資料查核 · 2026-12-22 UTC</small>

## 🧪 選做練習 4–6

想多練一點？可以從下面三題挑一題。如果程式跑不起來，也可以查[常見錯誤訊息](#-卡住了先看是哪一種)。

練習 4、5 會用到專案裡的檔案。還沒有的話，到 [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 選 **Code → Download ZIP** 並解壓縮。

<a id="練習-4cross-provider-比較"></a>
### 練習 4：同一題，問不同的模型

**成果**　把同一個問題交給不同模型，看誰漏了重點、誰照你要的格式回答。一次的結果只能說明這一題。

**單次與整章預算**　本機每次和整章都是 $0。雲端每家先跑 1 次，按各家的詞元用量計費。想比 3–5 組題目，再把各組費用加起來。

<details markdown="1">
<summary>選做 4　怎麼拿同一道題目來比？</summary>

複製這一句，兩邊都問同一題。

```text
還沒查開館時間，就能說歷史博物館有開嗎？為什麼？
```

- **本機版** 回到[練習 1](#user-content-practice-1-local)，把請模型自我介紹的那句話換成上面這一題，保留程式裡的雙引號。這一題要說理由，再把 `max_tokens=100` 改成 `300`。
- **雲端版** 打開[跨供應商範例](../examples/stage-1/04-cross-provider/)裡的 `starter.py`，把 `PROMPT` 雙引號裡的文字換成同一題。程式會依序呼叫有設定金鑰的 Anthropic、OpenAI、Google 服務，沒設金鑰的會跳過。至少要有一家能回覆。

把題目、型號、設定、回答和詞元數放在一起看。哪一次沒拿到回答，也記下原因。

</details>

<a id="練習-5error-handling"></a>
### 練習 5：錯誤處理與自動重試

**成果**　網路斷了一下，可以等一下再試。金鑰打錯了，一直重試也沒用。試著讓程式分清楚這兩種情況。

**單次與整章預算**　本機和模擬測試都是 $0。要連上雲端測試，先試 1–2 次，按每次實際用量加總。

<details markdown="1">
<summary>選做 5　怎麼試出程式會不會停？</summary>

- **本機版** 打開[錯誤處理範例](../examples/stage-1/05-error-handling/)，在這個資料夾開終端機，執行 `uv run --python 3.12 --with-requirements requirements.txt python test.py`。測試會模擬連線失敗，不用真的切斷網路。
- **雲端版** 把最後的 `test.py` 換成 `test_anthropic.py`，看模擬結果。只有實際呼叫雲端時才需要金鑰。

暫時連不上時，每次把等待時間加倍再試，這是 **指數退避（Exponential Backoff）**，例如先等 1 秒，再等 2 秒、4 秒。記得限制重試次數。金鑰有誤或輸入太長，就先停下來修正。

</details>

<a id="練習-6local-llm"></a>
### 練習 6：請本機模型解釋一個新名詞

**成果**　請本機模型用三句話解釋一個新名詞，再數數看它寫了幾句。

**單次與整章預算**　本機 API 費用 $0，電費另計。想比較雲端回答，再用 Haiku 4.5 跑 1 次，按練習 2 的費率計算。

**想再試一個可以下載的模型？** [Inkling 2 Mini](https://thinkingmachines.ai/model-card/inkling-2-mini/) 能讀文字和圖片，用文字回答。它採 Apache 2.0 授權（查核：2026-12-01 UTC）。這份教材還沒實測，第一次練習建議先用 `gemma4:e4b`。

<details markdown="1">
<summary>選做 6　用三句話解釋新名詞 · <code>practice_6.py</code></summary>

這次要問的是 **ReAct（Reasoning and Acting，推理與行動）**。舉例來說，先想好要查什麼、動手查，再看結果決定下一步。

**本機版（Ollama）**

沿用練習 1 的 `gemma4:e4b`。到 C1 練習呼叫工具時，再換 `qwen2.5:3b`。

已經裝好 Gemma，也打開了 [Ollama](https://ollama.com)？直接看 Python 程式就好。還沒有的話，先打開 Ollama，再執行這一行下載模型。

```bash
ollama pull gemma4:e4b
```

連不上 Ollama？另開一個終端機執行 `ollama serve`，讓那個視窗開著。

把下面這段存成 `practice_6.py`，用[練習 1](#練習-1用程式問模型一句話) 的方式執行。

```python
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
r = client.chat.completions.create(
    model="gemma4:e4b", max_tokens=200, reasoning_effort="none",
    messages=[{"role": "user", "content": "用 3 句話介紹什麼是 ReAct。"}],
)
choice = r.choices[0]
text = choice.message.content or ""
assert choice.finish_reason == "stop" and text.strip(), f"finish_reason={choice.finish_reason}"
print(text)
print(r.usage)
```

**雲端版（Anthropic）** 把同一句話交給雲端模型。兩邊都只寫了三句嗎？

```python
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

client = anthropic.Anthropic()
msg = client.messages.create(
    model="claude-haiku-4-5", max_tokens=200,
    messages=[{"role": "user", "content": "用 3 句話介紹什麼是 ReAct。"}],
)
text = "".join(block.text for block in msg.content if block.type == "text")
assert msg.stop_reason == "end_turn" and text.strip(), f"stop_reason={msg.stop_reason}"
print(text)
print(msg.usage)
```

也可以試 [LM Studio](https://lmstudio.ai) 或 [vLLM](https://github.com/vllm-project/vllm)。先確認服務位址、模型名稱和硬體需求，再改 `base_url`。

</details>

<a id="場景式模型選擇器" name="user-content-場景式模型選擇器"></a>
<a id="模型在哪裡跑" name="user-content-模型在哪裡跑"></a>
<a id="查模型規格"></a>
## 📖 查模型規格與費用

用 <a class="agent-product" href="https://openai.com/codex/"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Codex</strong></a> 寫程式時，**GPT** 是它能用的模型系列。如果你用的是 <a class="agent-product" href="https://antigravity.google/"><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Google Antigravity</strong></a>，也可以選 **Gemini** 模型。

<details markdown="1">
<summary>查 18 個模型家族的規格、費用和授權</summary>

<a id="model-reference" name="user-content-model-reference"></a>

點家族名稱就能看型號。想在自己的電腦上跑，先查記憶體需求和授權。用雲端服務，先查輸入和輸出各要多少錢。

<div class="reader-model-picker" markdown="1">

| 用法 | 模型家族 |
| :--- | :--- |
| 本機或自架 | <a href="#user-content-model-family-gemma"><strong>Gemma</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-llama"><strong>Llama</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-phi"><strong>Phi</strong></a> |
| 雲端 API | <a href="#user-content-model-family-claude"><strong>Claude</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-gpt"><strong>GPT</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-gemini"><strong>Gemini</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-grok"><strong>Grok</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-jev"><strong>Jev</strong></a> |
| 兩種都有 | <a href="#user-content-model-family-qwen"><strong>Qwen</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-deepseek"><strong>DeepSeek</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-kimi"><strong>Kimi</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-minimax"><strong>MiniMax</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-muse"><strong>Muse</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-mistral"><strong>Mistral</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-hunyuan"><strong>Hunyuan</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-glm"><strong>GLM</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-mimo"><strong>MiMo</strong></a> |
| 歷史資料 | <a href="#user-content-model-family-yi"><strong>Yi</strong></a> |

</div>

這裡按收錄的型號分組。能下載模型檔案，稱為**開放權重**。有些模型很大，得用伺服器才跑得動。標為「兩種都有」的家族，雲端和下載版可能是不同型號。

**怎麼讀規格？**

- **前沿模型（Frontier Model）** 通常指當時能力領先的模型。拿一個自己常做的任務試試，看它能否用你需要的工具、讀完資料並答對問題。
- **快取（Cache）** 讓服務重用讀過的內容。讀取和寫入可能分開計費。

沒有可靠公開數字就寫「官方未公布」。價格通常是 USD／每 1M token；供應商若用別的單位，就照官方單位記錄。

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
    <tr><th scope="row">Context</th><td>E2B / E4B · 128K<br />12B / 26B A4B / 31B · 256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>Gemma 4 採 Apache 2.0。其他版本請查各自的授權。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>Edge、本機與受限硬體實驗</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>授權條款須逐項閱讀；硬體需求依型號</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">官方來源</th><td><a href="https://ai.google.dev/gemma/docs/core">Gemma 核心文件</a> · <a href="https://ai.google.dev/gemma/terms">Gemma Terms</a></td></tr>
    <tr><td><a href="https://gemma.ai/models/gemma-4/model-card/">Gemma 4 官方模型卡</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-21 UTC</small>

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
    <tr><th scope="row">Context</th><td>Llama 4 Scout Instruct · 10M<br />Llama 4 Maverick Instruct · 1M<br />Llama 3.3 70B Instruct · 128K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>Llama Community License</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>自架、微調、生態整合</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>Scout 有 109B 個參數。先確認記憶體和量化方式，再決定在哪裡跑。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://dev.meta.ai/llama">Meta Llama</a> · <a href="https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct">Llama 4</a> · <a href="https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct">Llama 3.3</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-21 UTC</small>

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
    <tr><th scope="row">Context</th><td>Phi-4 14B · 16K<br />Phi-4 mini / multimodal · 128K</td></tr>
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
    <tr><th scope="row">官方來源</th><td><a href="https://azure.microsoft.com/en-us/products/phi">Microsoft Phi</a> · <a href="https://huggingface.co/microsoft/phi-4">Phi-4 14B</a> · <a href="https://huggingface.co/microsoft/Phi-4-mini-instruct">Phi-4 mini</a> · <a href="https://huggingface.co/microsoft/Phi-4-multimodal-instruct">Phi-4 multimodal</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-21 UTC</small>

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
    <tr><td>Opus 5.6（<code>claude-opus-5-6</code>）</td></tr>
    <tr><td>Sonnet 5.6（<code>claude-sonnet-5-6</code>）</td></tr>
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
    <tr><th scope="row">限制</th><td>Opus 5.6 和 Fable 5.2 要求保留資料 30 天。只有符合 Anthropic 資格的組織才能使用零資料保留（ZDR）。請勿為了練習更改工作區的隱私設定。<br />Mythos 5.2 僅開放給通過審核的資安與生命科學使用者。<br />升級到 Opus 或 Sonnet 5.6 時，請移除 <code>temperature</code>、<code>top_p</code> 和 <code>top_k</code>。<code>tool_choice</code> 只支援 <code>auto</code> 和 <code>none</code>。其他雲端平台可能另有定價。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://www.anthropic.com/claude-fable-and-mythos-5-2">Fable / Mythos 5.2 release</a> · <a href="https://platform.claude.com/docs/en/models/fable-5-2/overview">Fable 5.2</a> · <a href="https://platform.claude.com/docs/en/models/mythos-5-2/overview">Mythos 5.2</a> · <a href="https://platform.claude.com/docs/en/models/fable-5-2/migration-guide">5.2 migration</a> · <a href="https://platform.claude.com/docs/en/models/overview">Claude 模型總覽</a> · <a href="https://platform.claude.com/docs/en/models/opus-5-6/overview">Opus 5.6</a> · <a href="https://platform.claude.com/docs/en/models/sonnet-5-6/overview">Sonnet 5.6</a> · <a href="https://platform.claude.com/docs/en/models/opus-5-6/migration-guide">Opus 5.6 遷移指南</a> · <a href="https://platform.claude.com/docs/en/models/sonnet-5-6/migration-guide">Sonnet 5.6 遷移指南</a> · <a href="https://platform.claude.com/docs/en/models/haiku-5-5/overview">Haiku 5.5</a> · <a href="https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide">Haiku 5.5 migration</a> · <a href="https://platform.claude.com/docs/en/about-claude/pricing">Claude API 價格</a></td></tr>
  </tbody>
</table>

Fable 5.2 與 Mythos 5.2 於 2026-11-09 發布。這是文件更新，不是真實 API 評測；既有練習預設模型不變。遷移前檢查 thinking block 相容性、prefix 驗證、computer-use 工具與 advisor 模型配對。

**Haiku 5.5（2026-10-07 發布）** 適合分類、摘要與範圍明確的子助手；複雜的程式開發仍先評估 Sonnet／Opus。API ID 是固定的 `claude-haiku-5-5`，沒有日期尾碼或另一個 alias。練習 1、3 改用 5.5；練習 2 與跨章範例保留 Haiku 4.5 相容基線。5.5 預設 adaptive thinking，須依區塊 `type` 取文字、保留 thinking 區塊並重新計算 token；不能只換 ID。參考[發布公告](https://www.anthropic.com/claude-haiku-5-5)與 [Haiku 5.5 遷移指南](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide)。

<small>型號與價格查核 · 2027-01-01 UTC</small>

<small>查核日期 · Haiku · 2026-10-08 UTC · Fable / Mythos · 2026-11-09 UTC · Opus / Sonnet 5.6 · 2026-12-22 UTC</small>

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

**需要更快，還是需要更多時間？**

- [Ultrafast](https://developers.openai.com/api/docs/guides/ultrafast-mode) 是加價提速的方案。GPT-6.2 Astra 和 GPT-6.2 Sol 支援，GPT-6.3 Astra 不支援。
- [持續推理（Persistent Reasoning）](https://developers.openai.com/api/docs/guides/persistent-reasoning) 是 Responses API 的測試功能，讓 GPT-6.3 Astra 用更長時間處理同一件事，最長 24 小時。先設定工具權限和預算，約好何時停下來問你。

<small>Ultrafast / Persistent Reasoning · 2026-12-21 UTC</small>

**新聞上看到 GPT-Ada？** 它目前只給 [OpenAI Voyager](https://openai.com/index/voyager/) 計畫的合作公司和研究單位使用。你現在還不用找它，照上面的表選就好。

<small>型號與價格查核 · 2027-01-01 UTC</small>

<small>查核日期 · 2026-12-19 UTC · Astra 6.3 API 與價格 · 其他 GPT 型號 2026-10-26／2026-11-19 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/gemini.svg" alt="" width="18" height="18" /> Gemini</strong></summary>

<a id="model-family-gemini" name="user-content-model-family-gemini"></a>

<table data-model-family="Gemini" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">目前推薦型號</th><td>Gemini Helium<br /><code>gemini-helium</code></td></tr>
    <tr><td>Gemini 4 Hydrogen<br /><code>gemini-4-hydrogen</code></td></tr>
    <tr><td>Gemini 4 Neon<br /><code>gemini-4-neon</code></td></tr>
    <tr><td>Gemini 4 Carbon<br /><code>gemini-4-carbon</code></td></tr>
    <tr><td>Gemini 3.8 Flash · <code>gemini-3.8-flash</code></td></tr>
    <tr><td>Gemini 3.5 Flash-Lite · <code>gemini-3.5-flash-lite</code></td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">狀態</th><td>Helium 自 2026-12-18 正式開放。Google AI Studio 和 Gemini API 都有免費與付費方案。</td></tr>
    <tr><td>Hydrogen 已穩定發布（stable）。免費與付費方案都有，用量上限依專案和方案而定。</td></tr>
    <tr><td>Neon／Carbon：正式可用，無免費層。Carbon 自 2026-11-10 開放付費 API。</td></tr>
    <tr><td>Flash：正式可用。</td></tr>
    <tr><td>Gemini 4 Argon 已棄用。自 2026-12-15 起，舊專案呼叫 <code>gemini-4-argon</code> 會轉到 Gemini 4 Carbon。費用依 Carbon 計算。新專案無法使用舊代號。 <a href="https://aistudio.google.com/docs/changelog#12-15-2026">官方遷移公告</a></td></tr>
    <tr><td>3.5 Flash-Lite 是穩定版，有免費和付費方案。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">Context</th><td>用 Gemini API 呼叫 Helium 時，輸入和輸出共用 1M token。每次回覆預設最多輸出 64K。Antigravity 裡的 Helium 上下文上限為 512K token。</td></tr>
    <tr><td>Flash：1,048,576 context／65,536 最大輸出。</td></tr>
    <tr><td>Carbon：輸入與輸出共用 1,048,576 token。預設同步輸出上限 65,536。</td></tr>
    <tr><td>Neon：輸入與輸出共用 1,048,576 token。預設同步輸出上限 65,536。</td></tr>
    <tr><td>Hydrogen：1,048,576 tokens 為輸入、thinking 與輸出共用的統一視窗。預設同步上限 65,536 含 thinking＋輸出。Long decode 須提高 max_output_tokens。搭配 background execution 或 client-side continuation。仍受共用視窗限制。</td></tr>
    <tr><td>3.5 Flash-Lite 最多輸入 1,048,576 個詞元，最多輸出 65,536 個。</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">價格或授權</th><td>Helium Standard（美元／百萬 token）輸入 $1.50。輸出 $7.50（含思考用量，thinking）。讀取自動快取 $0.075。</td></tr>
    <tr><td>Standard API，每百萬 token（US$）。依各列標示讀取價格。</td></tr>
    <tr><td>Hydrogen Standard：每百萬 tokens 輸入／輸出（含 thinking）$1.50/$7.50。隱式快取輸入 $0.075。工具費另計。</td></tr>
    <tr><td>Neon：輸入／快取／輸出 $3/$0.15/$15。</td></tr>
    <tr><td>Carbon：輸入／快取／輸出 $4/$0.20/$20。上市優惠已在 2026-11-30 結束。</td></tr>
    <tr><td>Gemini 3.8 Flash 每百萬 token 輸入／輸出 $1.50/$7.50。這是 2027-01-01 起的價格，和 Helium、Hydrogen 相同。</td></tr>
    <tr><td>Google 已公告，2027-01-12 起，Gemini 4 寫入快取的詞元按基本輸入價的 1.25 倍計費。每次請求都能選擇關閉寫入。</td></tr>
    <tr><td>3.5 Flash-Lite 每百萬詞元輸入 US$0.30，快取讀取 US$0.03，輸出 US$2.50。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">適合做什麼</th><td>Helium 適合整理多份文件，或讓幾個助手同時處理不同小任務。</td></tr>
    <tr><td>Hydrogen：多模態輸入、文字輸出。支援 function calling 與 structured outputs。作為 Agent 比較選項。官方動態／未實測參考。</td></tr>
    <tr><td>Carbon 適合長時間、多步驟的程式工作。</td></tr>
    <tr><td>Neon 適合較複雜的程式或分析，兼顧完成速度。</td></tr>
    <tr><td>Flash 用於多模態與 Agent 練習。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">限制</th><td>Helium 只支援自動快取。Antigravity 各方案都能用 Helium，配額與 Gemini API 分開算。</td></tr>
    <tr><td>需要長輸出時，先查型號是否支援 long decode 與 1M 共用視窗。</td></tr>
    <tr><td>Carbon／Neon 只支援自動快取。輸出費含推理 token，工具可能另計費。</td></tr>
    <tr><td>本章仍先用本機模型練習。</td></tr>
    <tr><td>Hydrogen 僅支援 implicit caching。不支援 explicit caching、Live API 或圖片／音訊生成。免費層內容可用於產品改善。Standard 付費層不使用，詳見條款。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">官方來源</th><td><a href="https://aistudio.google.com/docs/changelog#12-18-2026">Helium</a> · <a href="https://aistudio.google.com/docs/latest-model">容量</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-helium">API 價格</a> · <a href="https://antigravity.google/docs/models/">Antigravity</a></td></tr>
    <tr><td><a href="https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash">Gemini 3.8 Flash</a> · <a href="https://ai.google.dev/gemini-api/docs/pricing">Gemini API 定價</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-carbon">Carbon 規格</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/">正式開放</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-neon">Neon 規格</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/">發布公告</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-hydrogen">Hydrogen specs</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-4-hydrogen">Hydrogen pricing</a> · <a href="https://aistudio.google.com/docs/whats-new-gemini-4-hydrogen">Hydrogen migration</a> · <a href="https://aistudio.google.com/docs/terms">Terms</a> · <a href="https://aistudio.google.com/docs/rate-limits">Rate limits</a> · <a href="https://aistudio.google.com/docs/long-decode">Long decode</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-helium">Helium 規格</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/caching#gemini-4-caching-pricing-changes">Gemini 4 快取計費</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-3.5-flash-lite">Gemini 3.5 Flash-Lite</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-3.5-flash-lite">價格</a></td></tr>
  </tbody>
</table>

想讓助手聽你說話、直接用語音回答？先看 [Gemini Live 1](https://aistudio.google.com/docs/changelog#12-16-2026) (`gemini-live-1`) · [Live 1 價格](https://aistudio.google.com/docs/pricing#gemini-live-1)。既有程式仍可用 [Gemini 4 Live](https://aistudio.google.com/docs/models/gemini-4-live)。即時翻譯另看 [Gemini 4 Live Translate](https://aistudio.google.com/docs/models/gemini-4-live-translate)。

想在助手還沒說完時接話？[Gemini Live Duplex 1](https://aistudio.google.com/docs/models/gemini-live-duplex-1) (`gemini-live-duplex-1`, `v1beta`) 能邊聽邊回答。連線時會持續收音，別讓它一直開著。付費版[按秒計費](https://aistudio.google.com/docs/pricing#gemini-live-duplex-1)，純語音每分鐘 US$0.09，含影像 US$0.105。背景推理與工具可能另計費。

<small>型號與價格查核 · 2027-01-01 UTC</small>

<small>查核日期 · Gemini 家族 2026-10-29 UTC · Hydrogen 2026-11-15 UTC · Neon／Carbon 2026-11-19 UTC · Gemini 4 Live 2026-12-03 UTC · Helium / Antigravity / Argon / Live 1 2026-12-19 UTC · 3.8 Flash 與 Gemini 4 快取費率 2027-01-01 UTC</small>

<small>3.5 Flash-Lite / Live Duplex 1 · 2026-12-21 UTC</small>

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
    <tr><th scope="row">狀態</th><td>Grok 4.7 正式可用。下一代 Grok 5（<code>grok-5-beta</code>）還在測試，API 只開放給部分企業團隊。一般帳號看不到它，可以先用 Grok 4.7。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>500K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>Grok API：每百萬 token 輸入／cache hit／輸出 US$2/$0.50/$6；提示達 200K 時，整次請求改用 US$4/$1/$12</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>程式、工具呼叫與多步 Agent 任務</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>Grok Bot 是助手，Grok 4.7 是模型。美國區域端點另加 10%。伺服器工具可能另計費。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://docs.grok.com/developers/models/grok-4.7">Grok 4.7 規格</a> · <a href="https://docs.grok.com/developers/models">型號列表</a> · <a href="https://docs.grok.com/developers/pricing">Grok API 價格</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2027-01-01 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/jev-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/jev.svg" alt="" width="18" height="18" /></picture> Jev（TypeSafe AI）</strong></summary>

<a id="model-family-jev" name="user-content-model-family-jev"></a>

<table data-model-family="Jev（TypeSafe AI）" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">目前推薦型號</th><td>TypeSafe direct 穩定版 · Jev 1.14 (<code>jev-1.14.0</code> / <code>jev-latest</code>)</td></tr>
    <tr><td>Preview · Jev 1.16 (<code>jev-1.16.0</code> / <code>jev-preview</code>)</td></tr>
    <tr><td>Cloudflare route · <code>typesafe/jev</code> (Jev 1.13)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>穩定版和 Preview 的代號會變。要重現同一個測試，請指定完整版本。<code>jev-1.16.0</code> 官方保證至少可以用到 2028-12-16。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>TypeSafe direct 每次請求 64K，單題含共用內容 32K。Cloudflare route 為 32K。</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>TypeSafe direct 的 Jev 1.14 和 1.16，每百萬輸入 token 都是 US$0.042，輸出不計費。Cloudflare route 以該平台價格為準。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>例如把來信分成退貨、換貨或其他，再分給對應的人（routing）。也能照評分表（rubric）打分，標出需要人工複查的信（guardrail）。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>輸出選項和機率，不能寫自由文字。分數高也要檢查權限。262K 長上下文與圖片是實驗功能（experimental），須分別開啟。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://docs.typesafe.ai/models">TypeSafe 模型規格</a> · <a href="https://docs.typesafe.ai/introduction">Jev 入門</a> · <a href="https://typesafe.ai/blog/introducing-system-one-models-and-jev">Early access 公告</a> · <a href="https://developers.cloudflare.com/ai/models/typesafe/jev/">Cloudflare route</a> · <a href="https://docs.typesafe.ai/images">圖片限制</a></td></tr>
  </tbody>
</table>

**型別化決策模型（Typed Decision Model）** 適合有固定選項的問題。例如，這封信該交給哪一組？Jev 可以選一個答案（Choice）、打分數（Score），或估計一句話成立的機率（Noul）。沒把握時交給人確認。

<small>查核日期 · 2027-01-01 UTC</small>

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

<p class="model-release-note">2026-12-30 推出語音和圖片型號。錄音轉文字用 <code>qwen-audio-4-asr</code>，把文字唸出來用 <code>qwen-audio-4-tts</code>。想邊聽邊說，可以用 <code>qwen-audio-4-live</code>。要產生或修改圖片，可以用 <code>qwen-image-3.5</code>。<a href="https://www.alibabacloud.com/help/en/model-studio/newly-released-models">官方新型號清單</a></p>

<small>型號與價格查核 · 2027-01-01 UTC</small>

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
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">目前推薦型號</th><td>V4.1 Flash 1214（<code>deepseek-flash</code>）</td></tr>
    <tr><td>V4 Pro 0813（<code>deepseek-v4-pro</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>兩者 API 正式可用；Flash 1214 另有開放權重。舊 V4 Flash 已退役。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M context／384K 最大輸出</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td><p>美元（US$）／每百萬 token；以下依尖峰／離峰列。</p><p>Flash 未命中快取輸入 US$0.30/$0.15、輸出 US$1.20/$0.60、快取命中輸入 US$0.006/$0.003。</p><p>Pro 未命中快取輸入 US$1.32/$0.66、輸出 US$3.96/$1.98、快取命中輸入 US$0.044/$0.022。</p><p>Flash 1214 開放權重為 MIT；自架硬體與執行費另計。</p></td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>推理、程式與大量 token 任務</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td><p>舊 <code>deepseek-v4-flash</code> 仍導向 Flash 1214。舊 <code>deepseek-v4-flash-vision-exp</code> 同樣導向新版。舊名可用，不代表舊模型仍在服務。</p><p>尖峰：週一至五 UTC 01:00–04:00、06:00–10:00。中國公眾假期不算尖峰；其餘時間為離峰。</p><p>Flash 1214 權重是大型模型，不當作一般筆電的起手式。</p></td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://api-docs.deepseek.com/quick_start/pricing/">DeepSeek 模型與價格</a> · <a href="https://api-docs.deepseek.com/updates/">更新紀錄</a> · <a href="https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214">Flash 1214 官方權重</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-20 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/kimi-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/kimi.svg" alt="" width="18" height="18" /></picture> Kimi</strong></summary>

<a id="model-family-kimi" name="user-content-model-family-kimi"></a>

<table data-model-family="Kimi" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">目前推薦型號</th><td>Kimi K3.1 Pro（<code>kimi-k3.1-pro</code>）</td></tr>
    <tr><td>Kimi K3.1 Pro Highspeed（<code>kimi-k3.1-pro-highspeed</code>）</td></tr>
    <tr><td>Kimi K3.2 Flash（<code>kimi-k3.2-flash</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>三款的 API 都正式可用。首次儲值至少 US$1 後解鎖。K3.1 Pro 另有<a href="https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/main">官方權重分片</a>，採自訂 <code>kimi-k3.1-pro</code> 授權。硬體需求高，不適合入門本機練習。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1,048,576 token。</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">價格或授權</th><td>國際 API，每百萬 token，US$ 輸入／cache 讀／cache 寫（5 分鐘）／輸出；未含稅。</td></tr>
    <tr><td>Pro $2/$0.20/$2/$10。</td></tr>
    <tr><td>Highspeed $4/$0.20/$4/$20。</td></tr>
    <tr><td>K3.2 Flash $0.30/$0.006/$0.30/$1.20。</td></tr>
    <tr><td>重複前綴自動快取；1 小時保留另有寫入費率。API 按量計費，不等於 Kimi 會員或 Kimi Code 訂閱。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>比較難的程式和規劃，可以用 K3.1 Pro。整理文件、挑出資料這類常做的小事，可以先試便宜的 K3.2 Flash。K3.1 Pro 和 K3.2 Flash 都能看圖片和影片。先用自己的任務測試，不把供應商分數當成成果保證。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">限制</th><td>固定開啟思考。<code>reasoning_effort</code> 可選 <code>low</code>／<code>high</code>／<code>max</code>，預設 <code>max</code>。K3.2 Flash 另有 <code>medium</code> 和 <code>xhigh</code>，官方建議日常任務先用 <code>high</code>。工具對話須保留完整 assistant 訊息。</td></tr>
    <tr><td>官方提醒，把 K3.2 Flash 當 Agent 用時，它偶爾會去看指定範圍以外的檔案。建議先限制它能開的資料夾。</td></tr>
    <tr><td>K2.5 已經停用。K2.6 和 K2.7 Code（含高速版），官方預計 2026 年 12 月底停用，現在可能已經不能用。新專案建議從 K3.1 Pro 或 K3.2 Flash 開始。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart">K3.1 Pro 指南</a> · <a href="https://platform.kimi.ai/docs/models">型號與遷移</a> · <a href="https://platform.kimi.ai/">國際 API 價格</a> · <a href="https://platform.kimi.ai/docs/pricing/chat">計費說明</a> · <a href="https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart">K3.2 Flash</a> · <a href="https://platform.kimi.ai/docs/guide/context-caching">快取計費</a></td></tr>
  </tbody>
</table>

<p class="model-release-note">阿里雲 Model Studio 另提供低延遲託管選項 <code>kimi-k3.1-pro-prime</code>，不是 Moonshot 直連的 API 型號，也不是另一套權重。 <a href="https://help.aliyun.com/en/model-studio/newly-released-models">Alibaba Cloud Model Studio</a></p>

<small>查核日期 · 2027-01-01 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/minimax.svg" alt="" width="18" height="18" /> MiniMax</strong></summary>

<a id="model-family-minimax" name="user-content-model-family-minimax"></a>

<table data-model-family="MiniMax" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">目前推薦型號</th><td>MiniMax M4 (<code>MiniMax-M4</code>)</td></tr>
    <tr><td>M4 Highspeed (<code>MiniMax-M4-Highspeed</code>)</td></tr>
    <tr><td>MiniMax M3.1 Flash (<code>MiniMax-M3.1-Flash</code>)</td></tr>
    <tr><td>MiniMax M3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">狀態</th><td>M4、M4 Highspeed 和 M3.1 Flash 可透過 API 使用。M3.1 Flash 和 M3 有可下載權重。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>M4 / M4 Highspeed / M3.1 Flash · 1M tokens</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">價格或授權</th><td>每百萬 token，依序是輸入、快取讀取和輸出。</td></tr>
    <tr><td>M4 · US$0.80/$0.05/$3.10</td></tr>
    <tr><td>M4 Highspeed · US$1.60/$0.10/$6.20</td></tr>
    <tr><td>M3.1 Flash · US$0.15/$0.015/$0.60</td></tr>
    <tr><td>M3.1 Flash 和 M3 權重 · MiniMax Community License。M3.1 Flash 的權重非商用可免費使用。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>M4：跨多步的程式或視覺任務。M3.1 Flash：反覆處理簡單的文字、圖片或影片任務。想自架時，拿 M3.1 Flash 和 M3 比較</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>Highspeed 採按量計費。美國合作夥伴代管另有費率。自架前先讀權重授權，商業使用另有條件。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">官方來源</th><td><a href="https://platform.minimax.io/docs/pricing/overview">MiniMax API</a> · <a href="https://www.minimax.io/blog/m4">MiniMax M4</a> · <a href="https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash">M3.1 Flash</a> · <a href="https://huggingface.co/MiniMaxAI/MiniMax-M3">MiniMax M3</a></td></tr>
    <tr><td><a href="https://platform.minimax.io/docs/api-reference/text-openai-api">支援型號與上下文</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-26 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/muse.webp" alt="" width="18" height="18" /> Muse</strong></summary>

<a id="model-family-muse" name="user-content-model-family-muse"></a>

<table data-model-family="Muse" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">目前推薦型號</th><td>Muse Wonder 1.0 · <code>muse-wonder-1.0</code></td></tr>
    <tr><td>Muse Spark 1.3 · <code>muse-spark-1.3</code></td></tr>
    <tr><td>Muse Ember 1.1 · <code>muse-ember-1.1</code></td></tr>
    <tr><td>Muse Glimmer 1.5 (30B) · Muse Spark Open (816B)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">狀態</th><td>Meta Model API 提供 Wonder（Preview）、Spark 和 Ember。</td></tr>
    <tr><td>Glimmer 和 Spark Open 都能下載後自行部署。Spark Open 也能透過第三方提供的 API 使用。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Wonder / Spark 1.3 / Ember / Glimmer 1.5 / Spark Open · 1,048,576 tokens</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">價格或授權</th><td>Standard 每百萬 token，依序是輸入、快取讀取和輸出。</td></tr>
    <tr><td>Wonder · US$4/$0.20/$20</td></tr>
    <tr><td>Spark · US$1.25/$0.15/$4.25</td></tr>
    <tr><td>Ember · US$0.07/$0.002/$0.35</td></tr>
    <tr><td>Glimmer · Apache 2.0<br />Spark Open · Muse Model License</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">適合做什麼</th><td>跨檔案改程式可以試 Wonder，多步驟查資料可以試 Spark。只要從來信擷取欄位，先試 Ember。</td></tr>
    <tr><td>要自己部署又需要讀影片，可以看 Glimmer 1.5。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">限制</th><td>舊版 <code>muse-spark-1.3-contributor</code> 已於 2026-12-16 停用。請改用 <code>muse-spark-1.3</code>，按 Standard 費率計算。</td></tr>
    <tr><td>Meta Muse 是個人助手。表中的 Wonder、Spark 和 Ember 是模型。Wonder Full 只限部分 Muse Code 訂閱使用，調高 API 推理強度也無法啟用。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">官方來源</th><td><a href="https://dev.meta.ai/docs/models">Meta Model API 模型</a> · <a href="https://dev.meta.ai/docs/pricing-rate-limits">價格與資料方案</a> · <a href="https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B">Glimmer 1.5 權重</a></td></tr>
    <tr><td><a href="https://dev.meta.ai/docs/muse-ember">Muse Ember</a></td></tr>
    <tr><td><a href="https://dev.meta.ai/help/policies-and-privacy/contributor-tier">舊方案停用</a> · <a href="https://dev.meta.ai/docs/muse-glimmer">Glimmer 1.5</a> · <a href="https://dev.meta.ai/docs/muse-spark-open">Spark Open</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-21 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/mistral.svg" alt="" width="18" height="18" /> Mistral</strong></summary>

<a id="model-family-mistral" name="user-content-model-family-mistral"></a>

<table data-model-family="Mistral" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">目前推薦型號</th><td>Mistral 5 Nano · <code>mistral-5-nano</code></td></tr>
    <tr><td>Mistral 5 Flash · <code>mistral-5-flash</code></td></tr>
    <tr><td>Mistral Large 4（<code>mistral-large-4-0</code>）</td></tr>
    <tr><td>Small 4（<code>mistral-small-4-0-26-03</code>）</td></tr>
    <tr><td>Ministral 3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">狀態</th><td>5 Nano 和 5 Flash 的 API 是公開預覽版（Preview），權重可下載。</td></tr>
    <tr><td>Large 4 可透過 Mistral API 使用。權重已於 2026-10-29 釋出。Small 4 正式可用。</td></tr>
    <tr><td>Large 3 和 Medium 3.5（<code>mistral-medium-3-5-26-04</code>）已棄用（2026-10-31）。新專案建議用 Large 4。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Context</th><td>5 Nano 和 5 Flash 共用同一規格。上下文 1M，最多輸出 256K。</td></tr>
    <tr><td>Large 4：1M。Medium 3.5／Small 4：256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">價格或授權</th><td>每百萬 token，依序是輸入、快取讀取和輸出。兩款權重都採 Mistral 5 Ecosystem Open-Weight License。</td></tr>
    <tr><td>5 Nano · US$0.105/$0.0125/$0.30</td></tr>
    <tr><td>5 Flash · US$0.21/$0.025/$0.60</td></tr>
    <tr><td>每百萬 token，US$。Large 4 輸入／cache／輸出：US$0.70/$0.07/$2.10；權重採 Mistral Ecosystem Open-Weight License。Medium 3.5 權重採 Modified MIT。Small 4：$0.15/$0.60，Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">適合做什麼</th><td>大量短任務先試 5 Nano，寫程式或連續呼叫工具可試 5 Flash。</td></tr>
    <tr><td>比較推理、視覺、程式與工具使用。想自架時，先選已有權重和授權的型號</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>Large 4 是開放權重，不代表完全開源；經營 Model-as-a-Service 業務的商業使用須另取得授權。自架須先評估記憶體與推論環境，不是一般筆電入門模型。不要把整個家族都當成 Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">官方來源</th><td><a href="https://docs.mistral.ai/models/mistral-large-4">Large 4 規格與價格</a> · <a href="https://mistral.ai/news/mistral-large-4-oss/">權重發布與授權說明</a> · <a href="https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B">官方模型卡</a></td></tr>
    <tr><td><a href="https://docs.mistral.ai/resources/release-notes">發布狀態</a> · <a href="https://docs.mistral.ai/models/mistral-large-3-25-12">Large 3</a> · <a href="https://docs.mistral.ai/models/mistral-medium-3-5-26-04">Medium 3.5</a> · <a href="https://docs.mistral.ai/models/mistral-small-4-0-26-03">Small 4</a></td></tr>
    <tr><td><a href="https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview">Mistral 5 Nano / Flash</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-26 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/hunyuan.svg" alt="" width="18" height="18" /> Hunyuan</strong></summary>

<a id="model-family-hunyuan" name="user-content-model-family-hunyuan"></a>

<table data-model-family="Hunyuan" align="center">
  <thead><tr><th scope="col">欄位</th><th scope="col">內容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">目前推薦型號</th><td>Hy4 · <code>hy4</code></td></tr>
    <tr><td>Hy4.1 Flash · <code>hy4-flash</code></td></tr>
    <tr><td>Hy3 · <code>hy3</code></td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">狀態</th><td>Hy4、Hy4.1 Flash 和 Hy3 可透過騰訊 TokenHub 使用。</td></tr>
    <tr><td>Hy4.1 Flash 可以讀文字和圖片。想在自己的設備上跑，也可以下載 2026-12-22 釋出的權重。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Context</th><td>Hy4 / Hy4.1 Flash · 1M（輸入 960K，輸出 64K）</td></tr>
    <tr><td>Hy3 · 256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">價格或授權</th><td>廣州區牌價，每百萬 token 人民幣（CNY）。依序是輸入、快取命中和輸出。</td></tr>
    <tr><td>Hy4 · 6/0.30/18</td></tr>
    <tr><td>只有 Hy4 享 50% 折扣。官方已延長到 2027-03-31 23:59:59（北京時間），之後恢復牌價。</td></tr>
    <tr><td>Hy4.1 Flash · 0.50/0.02/2</td></tr>
    <tr><td>Hy3 · 1/0.25/4</td></tr>
    <tr><td>Hy4.1 Flash 權重 · Tencent Hy License 1.0</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>從圖片擷取欄位時，用同一張圖比較 Hy4 和 Hy4.1 Flash 的結果。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">限制</th><td>舊版 <code>hy4-preview</code> 已於 2026-12-07 下線，<code>hy3-preview</code> 已於 2026-08-31 下線。</td></tr>
    <tr><td>Hy4.1 Flash 有 220B 參數，一般筆電跑不動。商用前先讀授權。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://cloud.tencent.com/document/product/1823/130051">TokenHub 模型列表</a> · <a href="https://cloud.tencent.com/document/product/1823/130055">TokenHub 定價</a> · <a href="https://cloud.tencent.com/announce/detail/2391">Hy3 遷移公告</a> · <a href="https://huggingface.co/tencent/Hy4.1-flash">Hy4.1 Flash 官方模型卡</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-20 UTC · Hy4.1 Flash 模型卡 2026-12-26 UTC · TokenHub API 2027-01-01 UTC · Hy3 單價 2026-12-28 UTC</small>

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
    <tr><th scope="row">狀態</th><td>Z.ai Model API 可用。權重也能下載。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M token，輸出上限 128K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">價格或授權</th><td>API：輸入／cache hit／輸出各 US$1.40／$0.26／$4.40，每百萬 tokens</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">適合做什麼</th><td>可以讀文字、圖片、影片和檔案，以文字回答。適合看著畫面寫程式，或分幾步使用工具。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>推理一律啟用。權重採 GLM-5.4 License，可以商用，大型的模型代管公司另有條件。權重很大，一般筆電跑不動。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方來源</th><td><a href="https://docs.z.ai/guides/llm/glm-5.4">GLM-5.4</a> · <a href="https://docs.z.ai/guides/overview/pricing">Z.ai API</a> · <a href="https://huggingface.co/zai-org/GLM-5.4">GLM-5.4 權重</a> · <a href="https://huggingface.co/zai-org/GLM-5.3">GLM-5.3 權重</a></td></tr>
  </tbody>
</table>

<p class="model-release-note">也可用 <a href="https://mistral.ai/news/glm-5-4/">Mistral Cloud</a> 的託管 API。Claude Code 的 Coding Plan 可用 <code>glm-5.4[1m]</code>，用量和 Model API 分開。 <a href="https://zcode.z.ai/en/docs/qa">ZCode FAQ</a></p>

<small>查核日期 · 2026-12-26 UTC</small>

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
    <tr><th scope="row">官方來源</th><td><a href="https://mimo.mi.com/models/en-US/mimo-v2.6-pro">MiMo V2.6 Pro 規格與價格</a> · <a href="https://mimo.mi.com/docs/en-US/api/model/list-models">MiMo API 模型列表</a> · <a href="https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL">MiMo-V2.6-Pro-RL（可下載權重）</a></td></tr>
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
    <tr><th scope="row">價格或授權</th><td>Yi 的程式碼和權重採 Apache 2.0 授權。現行 API 價格未能核實。</td></tr>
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

<small>查核日期 · 2026-12-21 UTC</small>

</details>

**選讀 · 讓程式在幾個答案中做選擇**

<!-- decision-electives:start -->
- **Decisions API（判斷介面，正式可用）**：讓 `gpt-6-luna` 從固定答案中分類、評分或估計機率。每次請求最多 400 個問題，不會自己執行工具。一般未命中快取輸入為 US$0.10／百萬 token，不收輸出 token 費。快取、長上下文與區域加價另查[官方指南](https://developers.openai.com/api/docs/guides/decisions)；這不是一般文字生成的價格。
- **Clef（可自架的決策模型）**：把文字、圖片與固定選項交給它，取回各答案的機率，不用它寫文章。Cloudflare 的 27B 權重採 Apache-2.0；它不是 Jev 的型號，也不是聊天模型。[官方模型卡](https://huggingface.co/Cloudflare/clef)的實測環境使用 H200，不能據此保證一般筆電可跑。這裡只提供選讀，未實測本機執行。
- **Gemini Decision 2（也能看圖片、影片和聲音）**：一樣從固定答案裡選，回傳機率，不寫文章。型號是 `gemini-decision-2`，一次最多問 1,000 題。有免費層。付費時每百萬輸入 token US$0.10，沒有輸出費。[官方說明](https://aistudio.google.com/docs/decisions-api)

這些分數都不是行動許可。先用自己的案例檢查錯誤，再由程式檢查權限；不確定或高風險時交給人。
<!-- decision-electives:end -->

<small>Decisions 與 Clef 選讀查核 · 2026-10-23 UTC · Gemini Decision 2 · 2026-12-26 UTC</small>

<small>模型表查核 · 2026-12-20 UTC</small>

</details>

<details markdown="1">
<summary>想自己比較模型？看這幾個評測網站</summary>

[Artificial Analysis](https://artificialanalysis.ai/)、[Arena AI](https://arena.ai/leaderboard/chat/text)、[LLM Leaderboard](https://llmleaderboard.com/)、[Hugging Face Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard) 與 [SuperCLUE](https://www.superclueai.com/) 可作為個人任務的評測工具。它們不是供應商的官方規格，也不能取代你的資料、提示與延遲測試。

</details>

<a id="自我檢查"></a>

## ✅ 自我檢查

- [ ] 為什麼加上「今天會下雨」，下一句就更容易提到傘？
- [ ] 我能用一個例子說明詞元、上下文和上下文視窗的差別。
- [ ] 我知道為什麼溫度調低了，還是得查休館日。
- [ ] 我能說出自己適合用本機還是雲端模型的理由。

**如果也試了程式，再看看這兩項。**

- [ ] 我能從 `usage` 找出輸入和輸出各用了多少詞元。
- [ ] 我能估算一次雲端費用，說出什麼情況下我會選本機。

> ✅ 到 [Stage 2 練習寫提示詞](02-prompt-engineering.md)，試著把「不要太趕」改成可以直接核對的行程要求。
