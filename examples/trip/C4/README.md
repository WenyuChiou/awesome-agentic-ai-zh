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

## 沒照預期跑？

| 看到什麼 | 先試試看 |
|:--|:--|
| 每次分數差一題 | 小模型會這樣。多考兩次，常常錯的那一題才改 |
| 「翻錯段」 | 改找法，或把公告的小標題寫清楚。跟規則無關 |
| 「答錯」，看起來卻是對的 | 換了說法。打開 `cases.json`，在「要有」多加一種寫法 |
| 改了 `cases.json` 就出錯 | 每題之間要有逗號，最後一題後面不用 |
| `No module named 'search'` 或 `'plan'` | `C2` 或 `C3` 資料夾不見了，或搬到別的地方 |
| `Connection error` | Ollama 還沒打開 |

想換成自己的考題，看教材的[真的讓一位朋友用一次](../../../stages/07-multi-agent-production.md#-推薦小專案真的讓一位朋友用一次)。
