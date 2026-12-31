# 週末出遊小助手 · C2 會翻公告、記偏好

> **繁體中文** | [简体中文](./README.zh-Hans.md) | [English](./README.en.md)

[回到 C2 教材](../../../stages/06-memory-rag.md#stage6-practice)

「星光館週日幾點開門？」答案在公告裡，所以先翻到那一小段，再讓模型看著回答。你說過的偏好，經你同意才會記下來。

星光館、月河館和公告都是練習用的，現實中沒有。

| 檔案 | 做什麼 |
|:--|:--|
| `notices/` | 三份公告，可以打開來改 |
| `demo.py` | 不用模型，先看每一步長什麼樣子 |
| `starter.py` | 本機版，用 Ollama |
| `starter_anthropic.py` | 雲端版，用 Anthropic。翻公告還是用 Ollama |
| `search.py` | 翻公告。照練習 2 寫完就像這樣 |
| `memory.py` | 記偏好、看偏好、刪偏好 |
| `by_hand.py` | 照練習 3 寫完的樣子，卡住時對照 |
| `test.py`、`test_anthropic.py` | 不用模型，檢查程式有沒有寫壞 |

## 怎麼跑？

打開[已啟用 `.venv`](../../../resources/setup-guide.md#stage-3) 的終端機，從專案根目錄開始。

```powershell
cd examples/trip/C2
python -m pip install -r requirements.txt
python demo.py
```

`demo.py` 後面可以加數字。`python demo.py 2` 會問公告沒寫的門票，`python demo.py 3` 會記一項偏好。

### 本機版（Ollama，API 費用 `$0`）

先打開 Ollama。兩個模型約 1.9 GB 和 639 MB，第一次要等它下載。

```powershell
ollama pull qwen2.5:3b
ollama pull qwen3-embedding:0.6b
python starter.py
python starter.py "請記住，我都搭捷運。"
python starter.py "怎麼去星光館？"
```

偏好存在 `my_memory.json`。`python memory.py` 看看記了什麼，`python memory.py forget 1` 刪掉第 1 筆。

### 雲端版（Anthropic，跑一次先預留 `$0.01`）

用 Claude Haiku 5.5，每百萬 tokens 的輸入和輸出費用是 `$0.10 / $0.50`。這一站前後跑十次，預留 `$0.10` 就夠。先照[金鑰設定範例](../../README.md#cloud-key)設好 `ANTHROPIC_API_KEY`，Ollama 也要打開。

```powershell
python starter_anthropic.py
```

找到的公告和你的偏好會送到 Anthropic，別放不能外流的資料。

## 沒照預期跑？

| 看到什麼 | 先試試看 |
|:--|:--|
| 翻到別的段落 | 問題多寫一點，例如加上館名 |
| 換成自己的資料後，要你寫公告名稱 | 每個檔案的第一行寫 `# 名稱`，每件事前面加 `##` 小標題 |
| 翻對了，答案卻不對 | 小模型有時會看錯。打開公告對照原文 |
| 說「記好了」，卻沒問你 `(y/n)` | 它沒有真的記。換個說法，例如「請記住，我不吃辣。」 |
| `Connection error` | Ollama 還沒打開 |
| `model 'qwen3-embedding:0.6b' not found` | 先執行 `ollama pull qwen3-embedding:0.6b` |

想改成自己的資料，看教材的[換成你自己的資料](../../../stages/06-memory-rag.md#-推薦小專案換成你自己的資料)。
