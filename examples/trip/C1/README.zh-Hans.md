# 周末出游小助手 · C1 会自己查天气

> [繁體中文](./README.md) | **简体中文** | [English](./README.en.md)

[回到 C1 教材](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md#trip-run)

“周六和周日，哪天比较适合出门走走？”模型自己不知道天气，所以先让程序去查，再回答。

天气是练习用的固定数字，跟真的天气无关。

| 文件 | 做什么 |
|:--|:--|
| `demo.py` | 不用模型，先看每一步长什么样子 |
| `starter.py` | 本地版，用 Ollama |
| `starter_anthropic.py` | 云端版，用 Anthropic。工具和检查跟本地版共用 |
| `by_hand.py` | 照练习 2、3 写完的样子，卡住时对照 |
| `test.py`、`test_anthropic.py` | 不用模型，检查程序有没有写坏 |

## 怎么跑？

打开[已激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3) 的终端，从项目根目录开始。

```powershell
cd examples/trip/zh-Hans/C1
python -m pip install -r requirements.txt
python demo.py
```

`demo.py` 后面可以加数字。`python demo.py 2` 会问没有数据的周五，`python demo.py 3` 会一直查，问到第 5 次就停。

### 本地版（Ollama，API 费用 `$0`）

先打开 Ollama。模型约 1.9 GB，第一次要等它下载。

```powershell
ollama pull qwen2.5:3b
python starter.py
python starter.py "台北周六几度？"
```

每次的句子会不一样。先看它有没有查两天，再看它是不是建议周日。

### 云端版（Anthropic，跑一次先预留 `$0.01`）

用 Claude Haiku 5.5，每百万 tokens 的输入和输出费用是 `$0.10 / $0.50`。这一站前后跑十次，预留 `$0.10` 就够。先照[密钥设置示例](../../README.zh-Hans.md#cloud-key)设好 `ANTHROPIC_API_KEY`。

```powershell
python starter_anthropic.py
```

## 没照预期跑？

| 看到什么 | 先试试看 |
|:--|:--|
| 只查了一天，或没查就回答 | 小模型有时会这样。再跑一次 |
| `Connection error` | Ollama 还没打开 |
| `model 'qwen2.5:3b' not found` | 先运行 `ollama pull qwen2.5:3b` |
| 停：问了 5 次还没有答案 | 上限发挥作用了。看看它一直重复查什么 |

想改成自己的数据，看教材的[换成你自己的工具](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md#-推荐小项目换成你自己的工具)。
