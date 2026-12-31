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
| `web.py` | 选做的聊天网页。照[下面](#chat-page)写完就像这样，这里用的是原本的规则 |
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

<a id="chat-page"></a>
## 选做：做成聊天网页，把网址发给朋友

朋友不会开终端，也没有你的程序。把翻公告的助手放进一个聊天网页，他用手机打字就能问。

这一题用 [Gradio](https://github.com/gradio-app/gradio)，免费，写几行 Python 就有网页。用本地模型，API 费用是 `$0`。做起来约 30 分钟。先做完[练习 1](../../../stages/07-multi-agent-production.zh-Hans.md#核心练习-1eval)，文件夹里要有 `my_search.py` 和 `notices`。

练习 1 的 ④ 多加了一句规则。把那一句搬到 `my_search.py` 的 `RULES` 最后面，`my_exam.py` 最后一行改回 `exam(RULES)`。考官和聊天网页就会用同一份规则。

想用自己的数据，就把 `my_exam.py`、`cases.json` 和等一下写的 `my_web.py` 放进你自己那个文件夹，跟 `my_search.py`、`notices` 放一起，再把考题和 `my_web.py` 里 `examples` 的问题换成你的。后面的指令，先用 `cd` 切到那个文件夹再跑。

### ① 先在自己的电脑打开

```powershell
python -m pip install "gradio>=6,<7"
```

新建 `my_web.py`，粘贴这一段。

```python
import gradio as gr
from openai import OpenAI

from my_search import RULES, search

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


def chat(question, history):
    print("有人问：", question)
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
    title="出游小助手",
    examples=["星光馆周日几点开门？", "可以带盒饭吗？", "星光馆门票多少钱？"],
    analytics_enabled=False,
)
page.launch()
```

打开 Ollama，运行 `python my_web.py`，再用浏览器打开终端打印的网址，通常是 `http://127.0.0.1:7860`。点一题试试看。

- **`chat`**　朋友每问一次，Gradio 就调用它一次。里面做的事跟练习 1 一样。
- **`history`**　前面聊过的话。这里没用到，所以每题都要问完整，例如“星光馆周日几点开门？”。
- **`翻到：`**　出处也给朋友看，他觉得不对劲，可以自己去查公告。
- **`analytics_enabled=False`**　不把使用统计传回给 Gradio。

想停下来，在终端按 Ctrl+C。

<details markdown="1">
<summary>想比比看云端版（Anthropic）的回答？</summary>

每问一题先预留 `$0.002`，试二十题就是 `$0.04`。先照[密钥设置示例](../../README.zh-Hans.md#cloud-key)设好 `ANTHROPIC_API_KEY`，Ollama 也要打开。这里用练习包附的公告和规则，要在原本的 `C4` 文件夹里跑。

```powershell
python web.py cloud
```

这一版只在自己的电脑开。朋友问的每一题都会算你的钱，所以程序不让它开对外网址。问题和找到的公告会送到 Anthropic，别放不能外流的数据。

</details>

### ② 给朋友一个网址

这一步会让别人连进你电脑上的这个网页。先看过这三件事。

- **它只能翻公告。** 不要接上会发邮件、付钱、改文件的工具。
- **用本地的模型。** 换成付费模型的话，朋友每问一题都算你的钱。
- **`notices` 里只放公开的数据。** 朋友问得到里面写的每一件事。

把最后一行 `page.launch()` 换成这样。程序每次都会生成新密码，不用自己想。

```python
import secrets

password = secrets.token_hex(4)
print("账号 friend，密码", password)
page.launch(share=True, auth=("friend", password))
```

再跑一次，会多打印密码，还有一个 `gradio.live` 结尾的网址。把网址、账号 `friend` 和密码发给朋友，也请他每题都问完整。

电脑和终端要开着，网址才打得开。重跑一次，网址和密码都会换新，要再发一次。问完就按 Ctrl+C 关掉。照 [Gradio 的说明](https://github.com/gradio-app/gradio/blob/main/guides/04_additional-features/07_sharing-your-app.md)，网址最多一周就会失效，朋友打的字会经过它的服务器转发，不会存下来。还是别请朋友输入个人信息。

### ③ 他问倒你的那一题，加进考题

终端会打印“有人问”。答不好的，先看答案后面的“翻到”。

- **翻错公告**　改找法，或把公告的小标题写清楚。
- **翻对了，还是答错**　在 `my_search.py` 的 `RULES` 补一句。

把那一题加进 `cases.json`，跑 `python my_exam.py`。新旧考题都过了，再重开聊天网页。朋友真的问过的，比自己想的题目更有用。

<small>Gradio 6.34.0 · 核查于 2026-12-31 UTC</small>

## 没照预期跑？

| 看到什么 | 先试试看 |
|:--|:--|
| 每次分数差一题 | 小模型会这样。多考两次，常常错的那一题才改 |
| “翻错段” | 改找法，或把公告的小标题写清楚。跟规则无关 |
| “答错”，看起来却是对的 | 换了说法。打开 `cases.json`，在“要有”多加一种写法 |
| 改了 `cases.json` 就出错 | 每题之间要有逗号，最后一题后面不用 |
| `No module named 'search'` 或 `'plan'` | `C2` 或 `C3` 文件夹不见了，或搬到别的地方 |
| `Connection error` | Ollama 还没打开 |
| `No module named 'gradio'` | 先运行上面安装 Gradio 的那一行 |
| 登录时打错密码 | 账号和密码都要重新输入 |
| 没有打印 `gradio.live` 的网址 | 公司或学校的网络、杀毒软件可能挡住了。换个网络，或请朋友用你的电脑试 |

想换成自己的考题，看教材的[真的让一位朋友用一次](../../../stages/07-multi-agent-production.zh-Hans.md#-推荐小项目真的让一位朋友用一次)。
