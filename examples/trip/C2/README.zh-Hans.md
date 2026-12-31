# 周末出游小助手 · C2 会翻公告、记偏好

> [繁體中文](./README.md) | **简体中文** | [English](./README.en.md)

[回到 C2 教材](../../../stages/06-memory-rag.zh-Hans.md#stage6-practice)

“星光馆周日几点开门？”答案在公告里，所以先翻到那一小段，再让模型看着回答。你说过的偏好，经你同意才会记下来。

星光馆、月河馆和公告都是练习用的，现实中没有。

| 文件 | 做什么 |
|:--|:--|
| `notices/` | 三份公告，可以打开来改 |
| `demo.py` | 不用模型，先看每一步长什么样子 |
| `starter.py` | 本地版，用 Ollama |
| `starter_anthropic.py` | 云端版，用 Anthropic。翻公告还是用 Ollama |
| `search.py` | 翻公告。照练习 2 写完就像这样 |
| `memory.py` | 记偏好、看偏好、删偏好 |
| `by_hand.py` | 照练习 3 写完的样子，卡住时对照 |
| `test.py`、`test_anthropic.py` | 不用模型，检查程序有没有写坏 |

## 怎么跑？

打开[已激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3) 的终端，从项目根目录开始。

```powershell
cd examples/trip/zh-Hans/C2
python -m pip install -r requirements.txt
python demo.py
```

`demo.py` 后面可以加数字。`python demo.py 2` 会问公告没写的门票，`python demo.py 3` 会记一项偏好。

### 本地版（Ollama，API 费用 `$0`）

先打开 Ollama。两个模型约 1.9 GB 和 639 MB，第一次要等它下载。

```powershell
ollama pull qwen2.5:3b
ollama pull qwen3-embedding:0.6b
python starter.py
python starter.py "请记住，我都坐地铁。"
python starter.py "怎么去星光馆？"
```

偏好存在 `my_memory.json`。`python memory.py` 看看记了什么，`python memory.py forget 1` 删掉第 1 条。

### 云端版（Anthropic，跑一次先预留 `$0.01`）

用 Claude Haiku 5.5，每百万 tokens 的输入和输出费用是 `$0.10 / $0.50`。这一站前后跑十次，预留 `$0.10` 就够。先照[密钥设置示例](../../README.zh-Hans.md#cloud-key)设好 `ANTHROPIC_API_KEY`，Ollama 也要打开。

```powershell
python starter_anthropic.py
```

找到的公告和你的偏好会送到 Anthropic，别放不能外流的数据。

## 没照预期跑？

| 看到什么 | 先试试看 |
|:--|:--|
| 翻到别的段落 | 问题多写一点，例如加上馆名 |
| 换成自己的数据后，要你写公告名称 | 每个文件的第一行写 `# 名称`，每件事前面加 `##` 小标题 |
| 翻对了，答案却不对 | 小模型有时会看错。打开公告对照原文 |
| 说“记好了”，却没问你 `(y/n)` | 它没有真的记。换个说法，例如“请记住，我不吃辣。” |
| `Connection error` | Ollama 还没打开 |
| `model 'qwen3-embedding:0.6b' not found` | 先运行 `ollama pull qwen3-embedding:0.6b` |

想改成自己的数据，看教材的[换成你自己的数据](../../../stages/06-memory-rag.zh-Hans.md#-推荐小项目换成你自己的数据)。
