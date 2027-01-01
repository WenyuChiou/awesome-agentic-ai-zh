# 週末出遊小助手 · C3 照計畫做

> **繁體中文** | [简体中文](./README.zh-Hans.md) | [English](./README.en.md)

[回到 C3 教材](../../../stages/04-agent-frameworks.md#stage4-practice)

「想去星光館看星星，週六還是週日好？」要翻公告，也要查兩天的天氣。小助手先把步驟列出來，程式再一步一步做，最後寫好草稿，等你同意才送出。

星光館、公告和降雨機率都是練習用的，現實中沒有。

| 檔案 | 做什麼 |
|:--|:--|
| `demo.py` | 不用模型，先看每一步長什麼樣子 |
| `plan.py` | 自己手寫的版本。照練習 2 寫完就像這樣 |
| `starter.py` | 本機版，用 Ollama 和 LangGraph。照練習 3 寫完就像這樣 |
| `starter_anthropic.py` | 雲端版，用 Anthropic。翻公告還是用 Ollama |
| `loop.py` | 寫完自己檢查，最多試三次。[B、C 共用](../../../stages/harness-and-loop.md#for-track-c)會用到 |
| `test.py`、`test_anthropic.py` | 不用模型，檢查程式有沒有寫壞 |

翻公告用的是 `../C2` 的 `search.py` 和公告，兩個資料夾要放在一起。

## 怎麼跑？

打開[已啟用 `.venv`](../../../resources/setup-guide.md#stage-3) 的終端機，從專案根目錄開始。

```powershell
cd examples/trip/C3
python -m pip install -r requirements.txt
python demo.py
```

`python demo.py 2` 裡，模型多列了一步「訂車票」。程式不認得，就不做。

### 本機版（Ollama，API 費用 `$0`）

先打開 Ollama。模型跟 C2 一樣，下載過就不用再等。

```powershell
ollama pull qwen2.5:3b
ollama pull qwen3-embedding:0.6b
python starter.py
python starter.py y
```

第一次會停在草稿。加上 `y` 才送出，加上 `n` 就不送。訊息存在 `outbox.txt`，不會真的寄。剛送出就斷電的話，重跑可能再送一次，C4 會替訊息編號來擋。

進度存在 `progress.db`，關掉視窗也接得回來。想從頭來過，兩個檔案刪掉就好。

### 雲端版（Anthropic，跑一次先預留 `$0.01`）

用 Claude Haiku 5.5，每百萬 tokens 的輸入和輸出費用是 `$0.10 / $0.50`。這一站前後跑十次，預留 `$0.10` 就夠。先照[金鑰設定範例](../../README.md#cloud-key)設好 `ANTHROPIC_API_KEY`，Ollama 也要打開。

```powershell
python starter_anthropic.py
python starter_anthropic.py y
```

問題和找到的公告會送到 Anthropic，別放不能外流的資料。

## 沒照預期跑？

| 看到什麼 | 先試試看 |
|:--|:--|
| 計畫是空的，或有步驟沒做完 | 再跑一次。還是一樣，就把問題寫清楚一點 |
| 計畫多了奇怪的一步 | 模型有時會照抄例子。改 `plan.py` 的 `PLANNER` |
| 說「沒有草稿在等你」 | 先執行 `python starter.py` |
| 草稿沒寫幾點 | 小模型常漏掉。跑 `python loop.py` 看它怎麼補上 |
| `No module named 'search'` | `C2` 資料夾不見了，或搬到別的地方 |
| `Connection error` | Ollama 還沒打開 |

想改成自己的事，看教材的[換成你自己的三步](../../../stages/04-agent-frameworks.md#-推薦小專案換成你自己的三步)。
