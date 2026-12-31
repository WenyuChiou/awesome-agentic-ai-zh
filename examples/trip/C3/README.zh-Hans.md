# 周末出游小助手 · C3 照计划做

> [繁體中文](./README.md) | **简体中文** | [English](./README.en.md)

[回到 C3 教材](../../../stages/04-agent-frameworks.zh-Hans.md#stage4-practice)

“想去星光馆看星星，周六还是周日好？”要翻公告，也要查两天的天气。小助手先把步骤列出来，程序再一步一步做，最后写好草稿，等你同意才发出。

星光馆、公告和降雨概率都是练习用的，现实中没有。

| 文件 | 做什么 |
|:--|:--|
| `demo.py` | 不用模型，先看每一步长什么样子 |
| `plan.py` | 自己手写的版本。照练习 2 写完就像这样 |
| `starter.py` | 本地版，用 Ollama 和 LangGraph。照练习 3 写完就像这样 |
| `starter_anthropic.py` | 云端版，用 Anthropic。翻公告还是用 Ollama |
| `loop.py` | 写完自己检查，最多试三次。[B、C 共用](../../../stages/harness-and-loop.zh-Hans.md#for-track-c)会用到 |
| `test.py`、`test_anthropic.py` | 不用模型，检查程序有没有写坏 |

翻公告用的是 `../C2` 的 `search.py` 和公告，两个文件夹要放在一起。

## 怎么跑？

打开[已激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3) 的终端，从项目根目录开始。

```powershell
cd examples/trip/zh-Hans/C3
python -m pip install -r requirements.txt
python demo.py
```

`python demo.py 2` 里，模型多列了一步“订车票”。程序不认得，就不做。

### 本地版（Ollama，API 费用 `$0`）

先打开 Ollama。模型跟 C2 一样，下载过就不用再等。

```powershell
ollama pull qwen2.5:3b
ollama pull qwen3-embedding:0.6b
python starter.py
python starter.py y
```

第一次会停在草稿。加上 `y` 才发出，加上 `n` 就不发。消息存在 `outbox.txt`，不会真的发。刚发出就断电的话，重跑可能再发一次，C4 会给消息编号来拦。

进度存在 `progress.db`，关掉窗口也接得回来。想从头来过，两个文件删掉就好。

### 云端版（Anthropic，跑一次先预留 `$0.01`）

用 Claude Haiku 5.5，每百万 tokens 的输入和输出费用是 `$0.10 / $0.50`。这一站前后跑十次，预留 `$0.10` 就够。先照[密钥设置示例](../../README.zh-Hans.md#cloud-key)设好 `ANTHROPIC_API_KEY`，Ollama 也要打开。

```powershell
python starter_anthropic.py
python starter_anthropic.py y
```

问题和找到的公告会送到 Anthropic，别放不能外流的数据。

## 没照预期跑？

| 看到什么 | 先试试看 |
|:--|:--|
| 计划是空的，或有步骤没做完 | 再跑一次。还是一样，就把问题写清楚一点 |
| 计划多了奇怪的一步 | 模型有时会照抄例子。改 `plan.py` 的 `PLANNER` |
| 说“没有草稿在等你” | 先运行 `python starter.py` |
| 草稿没写几点 | 小模型常漏掉。跑 `python loop.py` 看它怎么补上 |
| `No module named 'search'` | `C2` 文件夹不见了，或搬到别的地方 |
| `Connection error` | Ollama 还没打开 |

想改成自己的事，看教材的[换成你自己的三步](../../../stages/04-agent-frameworks.zh-Hans.md#-推荐小项目换成你自己的三步)。
