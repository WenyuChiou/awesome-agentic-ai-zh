# 週末出遊小助手 · C1 會自己查天氣

> **繁體中文** | [简体中文](./README.zh-Hans.md) | [English](./README.en.md)

[回到 C1 教材](../../../stages/03-tool-use-and-hello-agent.md#trip-run)

「週六和週日，哪天比較適合出門走走？」模型自己不知道天氣，所以先讓程式去查，再回答。

天氣是練習用的固定數字，跟真的天氣無關。

| 檔案 | 做什麼 |
|:--|:--|
| `demo.py` | 不用模型，先看每一步長什麼樣子 |
| `starter.py` | 本機版，用 Ollama |
| `starter_anthropic.py` | 雲端版，用 Anthropic。工具和檢查跟本機版共用 |
| `by_hand.py` | 照練習 2、3 寫完的樣子，卡住時對照 |
| `test.py`、`test_anthropic.py` | 不用模型，檢查程式有沒有寫壞 |

## 怎麼跑？

打開[已啟用 `.venv`](../../../resources/setup-guide.md#stage-3) 的終端機，從專案根目錄開始。

```powershell
cd examples/trip/C1
python -m pip install -r requirements.txt
python demo.py
```

`demo.py` 後面可以加數字。`python demo.py 2` 會問沒有資料的週五，`python demo.py 3` 會一直查，問到第 5 次就停。

### 本機版（Ollama，API 費用 `$0`）

先打開 Ollama。模型約 1.9 GB，第一次要等它下載。

```powershell
ollama pull qwen2.5:3b
python starter.py
python starter.py "台北週六幾度？"
```

每次的句子會不一樣。先看它有沒有查兩天，再看它是不是建議週日。

### 雲端版（Anthropic，跑一次先預留 `$0.01`）

用 Claude Haiku 5.5，每百萬 tokens 的輸入和輸出費用是 `$0.10 / $0.50`。這一站前後跑十次，預留 `$0.10` 就夠。先照[金鑰設定範例](../../README.md#cloud-key)設好 `ANTHROPIC_API_KEY`。

```powershell
python starter_anthropic.py
```

## 沒照預期跑？

| 看到什麼 | 先試試看 |
|:--|:--|
| 只查了一天，或沒查就回答 | 小模型有時會這樣。再跑一次 |
| `Connection error` | Ollama 還沒打開 |
| `model 'qwen2.5:3b' not found` | 先執行 `ollama pull qwen2.5:3b` |
| 停：問了 5 次還沒有答案 | 上限發揮作用了。看看它一直重複查什麼 |

想改成自己的資料，看教材的[換成你自己的工具](../../../stages/03-tool-use-and-hello-agent.md#-推薦小專案換成你自己的工具)。
