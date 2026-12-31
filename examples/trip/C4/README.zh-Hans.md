# 周末出游小助手 · C4 经得起考

> [繁體中文](./README.md) | **简体中文** | [English](./README.en.md)

[回到 C4 教材](../../../stages/07-multi-agent-production.zh-Hans.md#stage7-practice)

小助手要给朋友用了。先出六题考考它，再替每一步留下记录，最后让它断电重跑，也不会多发一条。

星光馆、月河馆和三位朋友都是练习用的，现实中没有。

| 文件 | 做什么 |
|:--|:--|
| `cases.json` | 六题考题，可以自己加 |
| `demo.py` | 不用模型，看三次成绩差在哪里 |
| `starter.py` | 本地版考官，用 Ollama。照练习 1 写完就像这样，还会跟上次比 |
| `starter_anthropic.py` | 云端版，用 Anthropic 考同一组题目 |
| `record.py` | 每做一步记一行。照练习 2 写完就像这样 |
| `send_once.py` | 断电再重跑，也只发一次。照练习 3 写完就像这样 |
| `test.py`、`test_anthropic.py` | 不用模型，检查程序有没有写坏 |

考的是 `../C2` 的助手，记录用的是 `../C3` 的小助手，三个文件夹要放在一起。

## 怎么跑？

打开[已激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3) 的终端，从项目根目录开始。

```powershell
cd examples/trip/zh-Hans/C4
python -m pip install -r requirements.txt
python demo.py
```

`python demo.py 2` 拿掉“不要猜”，`python demo.py 3` 加上“时间和地点也要说出来”。比比看是哪一题变了。

### 本地版（Ollama，API 费用 `$0`）

先打开 Ollama。模型跟 C2 一样，下载过就不用再等。

```powershell
ollama pull qwen2.5:3b
ollama pull qwen3-embedding:0.6b
python starter.py
python record.py
python send_once.py crash
python send_once.py
```

想换一套规则再考，把整段规则放在后面，例如 `python starter.py "你是出游小助手……"`。

- `last.json`　上次的成绩，下次会拿来比。
- `record.jsonl`　每一步一行的记录。`python record.py show` 看最后一趟。
- `outbox.txt`、`progress.json`　发出的消息和进度。想重来，两个都删掉。

### 云端版（Anthropic，六题先预留 `$0.01`）

用 Claude Haiku 5.5，每百万 tokens 的输入和输出费用是 `$0.10 / $0.50`。这一站前后跑十次，预留 `$0.10` 就够。先照[密钥设置示例](../../README.zh-Hans.md#cloud-key)设好 `ANTHROPIC_API_KEY`，Ollama 也要打开。

```powershell
python starter_anthropic.py
```

考题和找到的公告会送到 Anthropic，别放不能外流的数据。

## 没照预期跑？

| 看到什么 | 先试试看 |
|:--|:--|
| 每次分数差一题 | 小模型会这样。多考两次，常常错的那一题才改 |
| “翻错段” | 改找法，或把公告的小标题写清楚。跟规则无关 |
| “答错”，看起来却是对的 | 换了说法。打开 `cases.json`，在“要有”多加一种写法 |
| 改了 `cases.json` 就出错 | 每题之间要有逗号，最后一题后面不用 |
| `No module named 'search'` 或 `'plan'` | `C2` 或 `C3` 文件夹不见了，或搬到别的地方 |
| `Connection error` | Ollama 还没打开 |

想换成自己的考题，看教材的[真的让一位朋友用一次](../../../stages/07-multi-agent-production.zh-Hans.md#-推荐小项目真的让一位朋友用一次)。
