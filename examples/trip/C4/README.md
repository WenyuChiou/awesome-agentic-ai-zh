# 週末出遊小助手 · C4 經得起考

> **繁體中文** | [简体中文](./README.zh-Hans.md) | [English](./README.en.md)

[回到 C4 教材](../../../stages/07-multi-agent-production.md#stage7-practice)

小助手要給朋友用了。先出六題考考它，再替每一步留下紀錄，最後讓它斷電重跑，也不會多寄一則。

星光館、月河館和三位朋友都是練習用的，現實中沒有。

| 檔案 | 做什麼 |
|:--|:--|
| `cases.json` | 六題考題，可以自己加 |
| `demo.py` | 不用模型，看三次成績差在哪裡 |
| `starter.py` | 本機版考官，用 Ollama。照練習 1 寫完就像這樣，還會跟上次比 |
| `starter_anthropic.py` | 雲端版，用 Anthropic 考同一組題目 |
| `record.py` | 每做一步記一行。照練習 2 寫完就像這樣 |
| `send_once.py` | 斷電再重跑，也只寄一次。照練習 3 寫完就像這樣 |
| `web.py` | 選做的聊天網頁。照[下面](#chat-page)寫完就像這樣，這裡用的是原本的規則 |
| `test.py`、`test_anthropic.py` | 不用模型，檢查程式有沒有寫壞 |

考的是 `../C2` 的助手，紀錄用的是 `../C3` 的小助手，三個資料夾要放在一起。

## 怎麼跑？

打開[已啟用 `.venv`](../../../resources/setup-guide.md#stage-3) 的終端機，從專案根目錄開始。

```powershell
cd examples/trip/C4
python -m pip install -r requirements.txt
python demo.py
```

`python demo.py 2` 拿掉「不要猜」，`python demo.py 3` 加上「時間和地點也要說出來」。比比看是哪一題變了。

### 本機版（Ollama，API 費用 `$0`）

先打開 Ollama。模型跟 C2 一樣，下載過就不用再等。

```powershell
ollama pull qwen2.5:3b
ollama pull qwen3-embedding:0.6b
python starter.py
python record.py
python send_once.py crash
python send_once.py
```

想換一套規則再考，把整段規則放在後面，例如 `python starter.py "你是出遊小助手……"`。

- `last.json`　上次的成績，下次會拿來比。
- `record.jsonl`　每一步一行的紀錄。`python record.py show` 看最後一趟。
- `outbox.txt`、`progress.json`　寄出的訊息和進度。想重來，兩個都刪掉。

### 雲端版（Anthropic，六題先預留 `$0.01`）

用 Claude Haiku 5.5，每百萬 tokens 的輸入和輸出費用是 `$0.10 / $0.50`。這一站前後跑十次，預留 `$0.10` 就夠。先照[金鑰設定範例](../../README.md#cloud-key)設好 `ANTHROPIC_API_KEY`，Ollama 也要打開。

```powershell
python starter_anthropic.py
```

考題和找到的公告會送到 Anthropic，別放不能外流的資料。

<a id="chat-page"></a>
## 選做：做成聊天網頁，把網址傳給朋友

朋友不會開終端機，也沒有你的程式。把翻公告的助手放進一個聊天網頁，他用手機打字就能問。

這一題用 [Gradio](https://github.com/gradio-app/gradio)，免費，寫幾行 Python 就有網頁。用本機模型，API 費用是 `$0`。做起來約 30 分鐘。先做完[練習 1](../../../stages/07-multi-agent-production.md#核心練習-1eval)，資料夾裡要有 `my_search.py` 和 `notices`。

練習 1 的 ④ 多加了一句規則。把那一句搬到 `my_search.py` 的 `RULES` 最後面，`my_exam.py` 最後一行改回 `exam(RULES)`。考官和聊天網頁就會用同一份規則。

想用自己的資料，就把 `my_exam.py`、`cases.json` 和等一下寫的 `my_web.py` 放進你自己那個資料夾，跟 `my_search.py`、`notices` 放一起，再把考題和 `my_web.py` 裡 `examples` 的問題換成你的。後面的指令，先用 `cd` 切到那個資料夾再跑。

### ① 先在自己的電腦打開

```powershell
python -m pip install "gradio>=6,<7"
```

新增 `my_web.py`，貼上這一段。

```python
import gradio as gr
from openai import OpenAI

from my_search import RULES, search

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


def chat(question, history):
    print("有人問：", question)
    found = search(question)
    reply = client.chat.completions.create(
        model="qwen2.5:3b",
        temperature=0,
        messages=[
            {"role": "system", "content": "\n\n".join([RULES, *found])},
            {"role": "user", "content": question},
        ],
    )
    titles = [chunk.split("\n")[0] for chunk in found]
    return reply.choices[0].message.content + "\n\n翻到：" + "、".join(titles)


page = gr.ChatInterface(
    chat,
    title="出遊小助手",
    examples=["星光館週日幾點開門？", "可以帶便當嗎？", "星光館門票多少錢？"],
    analytics_enabled=False,
)
page.launch()
```

打開 Ollama，執行 `python my_web.py`，再用瀏覽器打開終端機印出的網址，通常是 `http://127.0.0.1:7860`。點一題試試看。

- **`chat`**　朋友每問一次，Gradio 就叫它一次。裡面做的事跟練習 1 一樣。
- **`history`**　前面聊過的話。這裡沒用到，所以每題都要問完整，例如「星光館週日幾點開門？」。
- **`翻到：`**　出處也給朋友看，他覺得怪怪的，可以自己去查公告。
- **`analytics_enabled=False`**　不把使用統計傳回給 Gradio。

想停下來，在終端機按 Ctrl+C。

<details markdown="1">
<summary>想比比看雲端版（Anthropic）的回答？</summary>

每問一題先預留 `$0.002`，試二十題就是 `$0.04`。先照[金鑰設定範例](../../README.md#cloud-key)設好 `ANTHROPIC_API_KEY`，Ollama 也要打開。這裡用練習包附的公告和規則，要在原本的 `C4` 資料夾裡跑。

```powershell
python web.py cloud
```

這一版只在自己的電腦開。朋友問的每一題都會算你的錢，所以程式不讓它開對外網址。問題和找到的公告會送到 Anthropic，別放不能外流的資料。

</details>

### ② 給朋友一個網址

這一步會讓別人連進你電腦上的這個網頁。先看過這三件事。

- **它只能翻公告。** 不要接上會寄信、付錢、改檔案的工具。
- **用本機的模型。** 換成付費模型的話，朋友每問一題都算你的錢。
- **`notices` 裡只放公開的資料。** 朋友問得到裡面寫的每一件事。

把最後一行 `page.launch()` 換成這樣。程式每次都會產生新密碼，不用自己想。

```python
import secrets

password = secrets.token_hex(4)
print("帳號 friend，密碼", password)
page.launch(share=True, auth=("friend", password))
```

再跑一次，會多印密碼，還有一個 `gradio.live` 結尾的網址。把網址、帳號 `friend` 和密碼傳給朋友，也請他每題都問完整。

電腦和終端機要開著，網址才打得開。重跑一次，網址和密碼都會換新，要再傳一次。問完就按 Ctrl+C 關掉。照 [Gradio 的說明](https://github.com/gradio-app/gradio/blob/main/guides/04_additional-features/07_sharing-your-app.md)，網址最久一週就會失效，朋友打的字會經過它的伺服器轉送，不會存下來。還是別請朋友輸入個資。

### ③ 他問倒你的那一題，加進考題

終端機會印出「有人問」。答不好的，先看答案後面的「翻到」。

- **翻錯公告**　改找法，或把公告的小標題寫清楚。
- **翻對了，還是答錯**　在 `my_search.py` 的 `RULES` 補一句。

把那一題加進 `cases.json`，跑 `python my_exam.py`。新舊考題都過了，再重開聊天網頁。朋友真的問過的，比自己想的題目更有用。

<small>Gradio 6.34.0 · 查核於 2026-12-31 UTC</small>

## 沒照預期跑？

| 看到什麼 | 先試試看 |
|:--|:--|
| 每次分數差一題 | 小模型會這樣。多考兩次，常常錯的那一題才改 |
| 「翻錯段」 | 改找法，或把公告的小標題寫清楚。跟規則無關 |
| 「答錯」，看起來卻是對的 | 換了說法。打開 `cases.json`，在「要有」多加一種寫法 |
| 改了 `cases.json` 就出錯 | 每題之間要有逗號，最後一題後面不用 |
| `No module named 'search'` 或 `'plan'` | `C2` 或 `C3` 資料夾不見了，或搬到別的地方 |
| `Connection error` | Ollama 還沒打開 |
| `No module named 'gradio'` | 先執行上面安裝 Gradio 的那一行 |
| 登入時打錯密碼 | 帳號和密碼都要重新輸入 |
| 沒有印出 `gradio.live` 的網址 | 公司或學校的網路、防毒軟體可能擋住了。換個網路，或請朋友用你的電腦試 |

想換成自己的考題，看教材的[真的讓一位朋友用一次](../../../stages/07-multi-agent-production.md#-推薦小專案真的讓一位朋友用一次)。
