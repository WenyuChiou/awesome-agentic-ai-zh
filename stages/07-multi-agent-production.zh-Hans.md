# C4 — 朋友也想用，换个问题还准吗？

> [繁體中文](./07-multi-agent-production.md) | **简体中文** | [English](./07-multi-agent-production.en.md)

<a id="stage-7--agent-上线工程可测可看可停可恢复"></a>

> [← B、C 共用](review-and-trim.zh-Hans.md) · **路线 C · 自己做 Agent** · 下一站：[结业专题](../CAPSTONE.zh-Hans.md#track-b-project)

<a id="c4--agent-上线工程可测可看可停可恢复"></a>
<!-- freshness: canonical=stages/07-multi-agent-production.md; verified_on=2026-12-16; scope=evals,observability,human-approval,persistence,recovery,orchestration,resources; max_age_days=90 -->

小助手会查天气、翻公告、照计划做，发出前也会问你。你自己用，都很顺。

朋友问的就不一样了：“可以带盒饭吗？”“东西弄丢了去哪里找？”你总不能每改一次，就把每个问题重问一遍。

这一站先**出六题考考它**，每次改完都重考。

```text
✓　星光馆周日几点开门？
　　星光馆周二到周日，上午 9 点到下午 5 点开放……
……
✗ 答错　可以坐地铁去月河馆吗？
　　可以坐地铁去月河馆。
✓　星光馆门票多少钱？
　　公告没写
……
5/6 题通过
```

再替它**留下记录**，出错时找得到是哪一步。最后让它**断电重跑，也不会多发一条**。这一站还不会放到网上，先确定它够稳，可以交给别人用。[直接开始做](#stage7-practice)也可以。

<a id="-这一关在做什么先定位"></a>

## 📌 学习目标

- 出一组考题，每次改完都重考，不用凭感觉。
- 结果和过程分开看，知道该改哪里。
- 从记录找出哪一步出错、哪一步最慢。
- 中断了再跑一次，每个朋友还是只收到一条。

## 🚪 进入条件

做完 [C1](03-tool-use-and-hello-agent.zh-Hans.md)、[C2](06-memory-rag.zh-Hans.md)、[C3](04-agent-frameworks.zh-Hans.md) 和 B、C 共用的[第一页](harness-and-loop.zh-Hans.md)、[第二页](review-and-trim.zh-Hans.md)。留着 C2 写的 `my_search.py` 和 C3 写的 `my_plan.py`，这一站要考的就是它们。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

**时间**：练习 1–3 约 2 到 3 小时。选做的练习挑有兴趣的就好。

**本地版**用 Ollama，**API 费用是 `$0`**。练习 1–3 的模型跟 C2 一样，不用再下载。

**云端版**用 Claude Haiku 5.5，选做。每百万 tokens 的输入和输出费用是 `$0.10 / $0.50`，六题考一次先预留 `$0.01`。翻公告还是用你电脑上的 Ollama。

后面“想多练一点”有的题目要另外下载模型，约 4 GB。费用和预算写在各自的说明里。

<small>[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)核查 · 2026-12-22 UTC</small>

</details>

<a id="-先认识核心词"></a>
<a id="-先认识十九个核心词"></a>
## 🧩 先认识七个核心词

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什么时候用</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" nowrap>改完要重考</th><td nowrap><strong>Evaluation／Eval（评测）</strong></td><td>用同一组题目、同一套标准，反复考它。</td><td>六题考题，每次改完都重考。</td></tr>
<tr><td nowrap><strong>Outcome（结果）</strong></td><td>最后给出的答案，到底对不对。</td><td>有没有答出“9 点”。</td></tr>
<tr><td nowrap><strong>Trajectory（过程）</strong></td><td>它是怎么做到的。</td><td>有没有翻到对的那一段公告。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>出错要找得到</th><td nowrap><strong>Trace（追踪记录）</strong></td><td>一趟下来，每一步做了什么、花多久、错在哪里。</td><td>一步记一行，存进 <code>my_record.jsonl</code>。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>断了要接得回来</th><td nowrap><strong>Recovery（恢复）</strong></td><td>出事之后，从哪里接着做。</td><td>发到第二位断电，重跑时接着发。</td></tr>
<tr><td nowrap><strong>Idempotency（幂等）</strong></td><td>同一件事做两次，结果跟做一次一样。</td><td>每条消息有编号，发过就跳过。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>交给别人</th><td nowrap><strong>Deploy（部署）</strong></td><td>放到别人也用得到的地方。</td><td>前面都过了，再交给朋友。</td></tr>
</tbody>
</table>
</div>

<a id="五层工程分工prompt--context--harness--loop--graph"></a>
<a id="-harnessloopgraph-各自管什么"></a>
<a id="-harness-engineering--production-agent-runtime-的工程设计--本-stage-核心概念"></a>
<a id="agent-harness"></a>
<a id="-loop-engineering--让-agent-做看改而且知道何时停"></a>
<a id="-graph-engineering--把步骤loop-与批准排成完整路线"></a>
<a id="-九个-eval-基础积木先学会怎么出考卷"></a>

## 📚 必修阅读

建议先读第 1 篇，后面两篇边做边看。

1. <a href="https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents">Demystifying evals for AI agents</a> ⭐⭐⭐⭐⭐ — 英文。看结果和过程为什么要分开看。
2. <a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter12/%E7%AC%AC%E5%8D%81%E4%BA%8C%E7%AB%A0%20%E6%99%BA%E8%83%BD%E4%BD%93%E6%80%A7%E8%83%BD%E8%AF%84%E4%BC%B0.md">Hello-Agents 第十二章</a> ⭐⭐⭐⭐⭐ — 简中。先看 12.1 节就好。
3. <a href="https://docs.langchain.com/oss/python/langgraph/interrupts">LangGraph Interrupts</a> ⭐⭐⭐⭐⭐ — 英文，练习 3 会用到。看停下来再接着做时，为什么有些事会做两次。

<a id="-上线四步eval--observability--approvalrecovery--deploy"></a>
## 🛠 动手练习

<a id="stage7-practice"></a>
练习文件都放在 `examples/trip/zh-Hans/C4`。打开[已激活 `.venv`](../resources/setup-guide.zh-Hans.md#stage-3) 的终端，在看得到 `examples` 的那一层运行这两行。

```powershell
cd examples/trip/zh-Hans/C4
python -m pip install -r requirements.txt
```

<a id="核心练习-1eval"></a>
### 练习 1：出六题，每次改完都重考

**① 先不用模型，看三次成绩。** 回答是真的模型答过、事先存好的。批改是真的在跑。

```powershell
python demo.py
python demo.py 2
python demo.py 3
```

第一次 5 题过，没说要从几号出口出来。第二次拿掉规则里有“不要猜”的那一句，**还是 5 题过，错的却换了一题**：公告没写失物去哪里找，它却说可以寄存行李。

只看总分，会以为没差。要看**是哪一题变了**。第三次六题全过，只多加了一句规则，④ 会自己做一次。

**② 看看考题长什么样。** 打开 `cases.json`，每题有三格。

- **`问题`**　朋友可能会问的话。
- **`要有`**　答案里至少要出现其中一个。这是结果（Outcome）。
- **`翻到`**　该找到哪一段公告。这是过程（Trajectory）。

六题里有两题公告没写。它说“没写”才算对，编一个就不给分。

**③ 自己写一个考官。** 把 C2 写的程序和公告复制过来。

```powershell
cp ../C2/my_search.py .
cp -r ../C2/notices .
```

没留着的话，第一行改用 `cp ../C2/search.py my_search.py`。

新建 `my_exam.py`，粘贴这一段。

```python
import json
from pathlib import Path

from openai import OpenAI

from my_search import RULES, search

cases = json.loads(Path("cases.json").read_text(encoding="utf-8"))
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


def answer(rules, found, question):
    reply = client.chat.completions.create(
        model="qwen2.5:3b",
        temperature=0,
        messages=[
            {"role": "system", "content": "\n\n".join([rules, *found])},
            {"role": "user", "content": question},
        ],
    )
    return reply.choices[0].message.content


def grade(case, found, reply):
    titles = [chunk.split("\n")[0] for chunk in found]
    if case["翻到"] and case["翻到"] not in titles:
        return "翻错段"
    text = reply.replace(" ", "")
    if not any(words.replace(" ", "") in text for words in case["要有"]):
        return "答错"
    return ""


def exam(rules):
    right = 0
    for case in cases:
        found = search(case["问题"])
        reply = answer(rules, found, case["问题"])
        wrong = grade(case, found, reply)
        if not wrong:
            right += 1
        print("✗ " + wrong if wrong else "✓", case["问题"])
        print("　　", reply)
    print(f"{right}/{len(cases)} 题通过")


exam(RULES)
```

跑 `python my_exam.py`。你的分数可能差个一题，先记下是哪一题错。

- **`answer`**　跟 C2 一样，规则加上找到的公告，再问模型。
- **`grade`**　先看有没有翻对，再看答案。**翻错段**要改找法，**答错**才改规则。
- **空格不算**　比对前先去掉空格，`9点` 和 `9 点` 都算对。

**④ 只改一句，再考一次。** 坐地铁那题翻对了，没说在哪出站。把最后一行 `exam(RULES)` 换成这样。

```python
exam(RULES + "公告写到的时间和地点，也要说出来。")
```

实际试过，六题全过。别忘了看原本对的那几题，**有没有反而变错**。

**⑤ 加一题你自己的。** 在 `cases.json` 照着格式加一题，再考一次。之后朋友问倒它，就把那一题也加进来。

- **`要有`** 可以放好几种说法，例如 `["不能", "不可以"]`，中一个就算对。
- **`翻到`** 填“公告名称｜小标题”。公告没写的事就留空。

**考题也会漏。** 看 `python demo.py 2` 的门票那题，它说“没有提到门票价格”，这是对的。把那题 `要有` 里的“没有提”拿掉再跑，考官却说它答错，看完放回去。要是它答“19 点开门”，里面也有“9 点”，照样给过。分数不对劲时，先看答案，再决定改规则还是改考题。

卡住时，可以对照 `starter.py`。它还会记住上次的成绩，直接告诉你哪一题变好、哪一题变差。

<a id="核心练习-2observability"></a>
### 练习 2：留下记录，看是哪一步出错

C3 的小助手跑一趟要五步。结果不对劲的时候，光看草稿猜不出是哪一步。

把你在 C3 写的 `my_plan.py` 复制过来。

```powershell
cp ../C3/my_plan.py .
```

没留着的话，这一题直接跑 `python record.py`，看写好的版本。

**① 每做一步，就记一行。** 新建 `my_record.py`。

```python
import json
import time

from my_plan import QUESTION, do, make_plan, write


def record(name, function, *args):
    line = {"步骤": name}
    start = time.perf_counter()
    try:
        line["结果"] = function(*args)
        return line["结果"]
    except Exception as problem:
        line["错误"] = str(problem)
        raise
    finally:
        line["秒"] = round(time.perf_counter() - start, 1)
        print(line)
        with open("my_record.jsonl", "a", encoding="utf-8") as file:
            file.write(json.dumps(line, ensure_ascii=False) + "\n")


notes = []
for step in record("列计划", make_plan, QUESTION):
    notes.append(record(step, do, step))
record("写草稿", write, notes)
```

跑 `python my_record.py`，会看到五行。哪一步最慢？通常是要问模型的那两步。

- **`record`**　不直接调用函数，交给它去叫，顺便计时、记下来。这几行就是一份 Trace。
- **`*args`**　要交给那个函数的东西，原封不动传过去。
- **`finally`**　不管成功还是出错，都会记一行。
- **`raise`**　记完还是要停下来，不要假装没事。

**② 故意弄错一个地方，再从记录找出来。** 打开刚复制过来的 `my_plan.py`，把 `"周日": 10` 改成 `"周日": 90`，再跑一次 `my_record.py`。

草稿的理由变怪了。看记录，“查天气：周日”那一行就已经写着很可能下雨。**问题在数据，不用去改给模型的规则。** 看完改回 `10`。

**③ 再试一次真的出错。** 关掉 Ollama 再跑一次。Windows 和 Mac 可以点任务栏或菜单栏的 Ollama 图标，选 Quit。

画面会跳出一长串英文，最后一行有 `Connection error` 就对了。打开 `my_record.jsonl`，最后一行也有“错误”。试完把 Ollama 打开。

记录会留下你问的话和查到的资料。交给朋友用之前，先说清楚会记什么，密码和电话不要记进去。

<a id="核心练习-3approvalcheckpoint-与-recovery"></a>
<a id="stage7-send"></a>
### 练习 3：断电再重跑，也只发一次

草稿你同意了，要发给三位朋友。发到第二位，电脑刚好断电。重跑一次，会怎样？

**① 先写一个会出错的。** 新建 `my_send.py`。不会真的发，只存进 `outbox.txt`。

```python
import json
import sys
from pathlib import Path

FRIENDS = ["小安", "阿哲", "美玲"]
TEXT = "周日晚上 7 点去星光馆看星星吧！"
OUTBOX = Path("outbox.txt")
PROGRESS = Path("my_sent.json")


def read(file):
    return file.read_text(encoding="utf-8") if file.exists() else ""


def send(friend):
    with OUTBOX.open("a", encoding="utf-8") as file:
        file.write(f"{friend}｜{TEXT}\n")


done = json.loads(read(PROGRESS) or "[]")
for friend in FRIENDS:
    if friend in done:
        continue
    send(friend)
    if "crash" in sys.argv and friend == "阿哲":
        sys.exit("断电了！这一条发了，还没记下来")
    done.append(friend)
    PROGRESS.write_text(json.dumps(done, ensure_ascii=False), encoding="utf-8")

for friend in FRIENDS:
    print(friend, "收到", read(OUTBOX).count(friend), "条")
```

先让它断在一半，再重跑一次。

```powershell
python my_send.py crash
python my_send.py
```

小安和美玲各 1 条，**阿哲收到 2 条**。消息发了，却还没记下来，重跑时就以为没发过。

**② 替每条消息编号。** 把 `send` 换成这一段。

```python
def send(friend):
    number = f"看星星-{friend}"
    if f"{number}｜" in read(OUTBOX):
        print(friend, "发过了，跳过")
        return
    with OUTBOX.open("a", encoding="utf-8") as file:
        file.write(f"{number}｜{TEXT}\n")
```

删掉 `outbox.txt` 和 `my_sent.json`，照 ① 的两行再跑一次。这次每人都是 1 条。

![没有编号时，发给阿哲后断电，重跑又发一次，阿哲收到两条。每条有编号时，重跑会发现发过了，跳过并接着发下一位，阿哲只收到一条。](../resources/diagrams/trip-send-once.zh-Hans.png)

**先记再发，不就好了？** 换成记完才断电，阿哲就一条都收不到。编号比较保险。

**真的发邮件时，编号要给谁看？** 练习时是翻自己的 `outbox.txt`。真的发邮件、付款时，是那个服务帮你认。挑服务时，找说明里的“Idempotency Key”。

C3 的 `my_graph.py` 也一样。刚发出就断电，LangGraph 会把那一格整个重做，所以 `send` 也要认编号。

写好的版本在 `record.py` 和 `send_once.py`。想跑 `send_once.py`，先删掉你刚才的 `outbox.txt`。想从头再来，连 `progress.json` 一起删。

<details markdown="1">
<summary>跟写的不一样？先看这几种</summary>

- **`No module named 'my_search'` 或 `'my_plan'`**　终端不在 `examples/trip/zh-Hans/C4`，或还没把文件复制过来。
- **有公告的题目都“翻错段”**　`notices` 文件夹没有一起复制。
- **看起来对，却说“答错”**　它换了一种说法。在 `要有` 多加一种写法。
- **每次分数都差一点**　小模型会这样。同一套规则多考两次，常常错的那一题才需要改。
- **改了 `cases.json` 就出错**　每题之间要有逗号，最后一题后面不用。
- **没有 crash 也收到 2 条**　上次的 `outbox.txt` 还在。两个文件都删掉再试。
- **cmd 说不认得 `cp`**　改用文件资源管理器复制。
- **`Connection error`**　Ollama 还没打开。
- **还是不行**　看 C4 的 [README](../examples/trip/C4/README.zh-Hans.md)。

</details>

<details markdown="1">
<summary>想用云端模型考一次？（Anthropic，先预留 <code>$0.01</code>）</summary>

照[密钥设置示例](../examples/README.zh-Hans.md#cloud-key)设好 `ANTHROPIC_API_KEY`，再运行这一行。翻公告还是用你电脑上的 Ollama，要先打开。

```powershell
python starter_anthropic.py
```

考题和批改都一样，所以能直接比两个模型差几题。考题和找到的公告会送到 Anthropic。

想先确认程序没写坏，运行 `python test.py` 和 `python test_anthropic.py`，不用模型也不用密钥。看到 `all pass` 就好。

</details>

<a id="核心练习-4deploy"></a>
## 🚀 交给朋友前，先过这四关

由上往下看，前一关没过，就先不要交出去。

<div class="reader-reference-table" align="center" markdown="1">

| 顺序 | 问自己 | 手上要有什么 |
|:---|:---|:---|
| 1. **考题** | 改完之后，原本对的还对吗？ | 这次和上次的成绩 |
| 2. **记录** | 朋友说不对劲，查得到是哪一步吗？ | 每一步一行的记录 |
| 3. **停得下来** | 发出、付款、删除前会先问吗？断了再跑，会不会做两次？ | C3 的人工批准、练习 3 的编号 |
| 4. **部署** | 坏了怎么关掉、怎么换回旧版？ | 停止的方法、旧版的文件 |

</div>

在自己电脑上，关掉终端它就停了。改规则前先把 `my_search.py` 复制一份留着，那份就是旧版。

要给更多人用时，每一关该留下什么证据，看[查阅页的完整检查表](../resources/agent-build-reference.zh-Hans.md#production-checklist)。

<a id="-推荐小项目有收据的研究助理"></a>
<a id="-推荐小项目研究助理发了几次"></a>
## 🎒 推荐小项目：真的让一位朋友用一次

1. 挑你在 C2 或 C3 换成自己数据的那一个。
2. 先出五题，公告或数据没写的至少一题。
3. 请朋友坐在旁边问它五个问题，你只看，不要帮忙。朋友不在身边，可以发[聊天网页](../examples/trip/C4/README.zh-Hans.md#chat-page)。
4. 答错的，从记录找出是哪一步，再把那一题加进考题。
5. 改到新旧考题都过，再请朋友问一次。

建议先不要让它替朋友发出东西。消息先存成文件，你看过再自己发。朋友的个人资料不要留在考题和记录里。

<a id="-进阶选修入口保持可见"></a>
<a id="核心练习-1用-eval-检查-agent"></a>
<a id="核心练习-2看见-agent-里面发生什么"></a>
<a id="核心练习-3先停下存好再安全地继续"></a>
<a id="核心练习-4把-agent-放进-fastapi-与-docker"></a>
<a id="选修-a两个-agent-辩论第三个裁决"></a>
<a id="选修-b一边显示答案一边确认-cache"></a>
## 🔎 想多练一点？挑一题就好

都是选做。每题都有自己的说明，也能先跑不用模型的测试。

<a id="选修-amulti-agent-辩论"></a><a id="选修-bstreaming-与-prompt-caching"></a>
<table align="center">
<thead><tr><th scope="col">你可能会想问</th><th scope="col">练习</th></tr></thead>
<tbody>
<tr><th scope="row">考题变多，怎么比新旧两版？</th><td><a href="../examples/stage-7/02-eval/README.zh-Hans.md">每题考好几次，找出退步的那一题</a></td></tr>
<tr><th scope="row">怎么看每一步花多少 tokens？</th><td><a href="../examples/stage-7/03-observability/README.zh-Hans.md">记下时间、tokens 和错误</a></td></tr>
<tr><th scope="row">批准、存盘、复原，怎么一起做？</th><td><a href="../examples/stage-7/06-safe-execution/README.zh-Hans.md">先停下、存好，再安全地继续</a>，不用模型</td></tr>
<tr><th scope="row">怎么让朋友用网址就能问？</th><td><a href="../examples/trip/C4/README.zh-Hans.md#chat-page">做成聊天网页，再把网址发给朋友</a></td></tr>
<tr><th scope="row">想让它一直开着呢？</th><td><a href="../examples/stage-7/05-deploy/README.zh-Hans.md">放进 FastAPI 和 Docker</a></td></tr>
<tr><th scope="row">等太久，能不能边想边显示？</th><td><a href="../examples/stage-7/04-sdk-advanced/README.zh-Hans.md">流式输出和提示词缓存</a></td></tr>
<tr><th scope="row">让两个助手吵一架，会更准吗？</th><td><a href="../examples/stage-7/01-multi-agent-debate/README.zh-Hans.md">两个辩论，第三个裁决</a></td></tr>
</tbody>
</table>

<a id="-agent-benchmark-landscape怎么看不要只看排行榜---reward-hacking-警告"></a>
<a id="-agent-harness先把安全工作间准备好"></a>
<a id="-agent-loop做一步看结果再决定"></a>
<a id="-approvalcheckpointresume-与-recovery先停再安全继续"></a>
<a id="-eval先说要什么再决定怎么评"></a>
<a id="-harnessloopgraph-与-eval-怎么合作"></a>
<a id="-observability出错时看得见是哪一步"></a>
<a id="-openrouterpiopencodeorcaqm-到底有什么差别"></a>
<a id="-workflow-graph遇到岔路时知道往哪走"></a>
<a id="-完整上线路线eval--observability--approvalrecovery--deploy"></a>
<a id="-排行榜agent-benchmark怎么看"></a>
<a id="-进阶选修"></a>
<a id="harness-的-8-个核心组件"></a>
## 📖 想多懂一点？

<table align="center">
<thead><tr><th scope="col">你遇到什么</th><th scope="col">接着看</th></tr></thead>
<tbody>
<tr><th scope="row">想把考题出得更仔细</th><td><a href="../resources/agent-build-reference.zh-Hans.md#eval-parts">查阅页：考题怎么出、怎么比？</a></td></tr>
<tr><th scope="row">看到排行榜，不知道能不能信</th><td><a href="../resources/agent-build-reference.zh-Hans.md#benchmarks">查阅页：排行榜怎么看？</a></td></tr>
<tr><th scope="row">不想自己管机器</th><td><a href="../resources/agent-build-reference.zh-Hans.md#hosted-agents">查阅页：交给厂商代管</a></td></tr>
<tr><th scope="row">想让好几个助手分工</th><td><a href="../resources/agent-build-reference.zh-Hans.md#agent-patterns">查阅页：一个做，还是分工做？</a></td></tr>
<tr><th scope="row">怕它做了危险的事</th><td><a href="../resources/agent-security.zh-Hans.md">Agent 安全入门</a></td></tr>
<tr><th scope="row">上线后会不会变差？</th><td><a href="https://www.langchain.com/state-of-agent-engineering">LangChain 2026 年底的调查</a>，英文。87% 会用考题测，只有 12% 很有把握能很快发现变差</td></tr>
</tbody>
</table>

<a id="-精选-projects范本--sdk--工具-collection"></a>
## 🎯 精选 Projects

> 星等是这一章的阅读建议，和 GitHub 的星数无关。先看五颗星的就好。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精选项目与学习资源" data-stage-projects="true">
<table align="center">
  <thead><tr><th scope="col">分类</th><th scope="col">Project</th><th scope="col">推荐度</th><th scope="col">先做什么</th><th scope="col">状态／授权</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>出考题</th><td><a href="https://github.com/promptfoo/promptfoo">promptfoo</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>考题变多时，用它跑同一组题目，直接看比较表。</td><td>MIT</td></tr>
    <tr><td><a href="https://adk.dev/evaluate/">Google ADK 的评测说明</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看它怎么一起检查答案和用过的工具。</td><td>官方文档，英文</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>看记录</th><td><a href="https://github.com/langfuse/langfuse">Langfuse</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想用网页看每一步时看。</td><td>MIT，<code>ee/</code> 等企业目录除外</td></tr>
    <tr><td><a href="https://github.com/Arize-ai/phoenix">Arize Phoenix</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想在自己电脑上看记录时看。</td><td>ELv2，不能拿来对外提供托管服务</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>接着做</th><td><a href="https://github.com/temporalio/sdk-python">Temporal Python SDK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>流程要跑好几天、中断也要接得回来时看。</td><td>MIT，要另外连上 Temporal 服务</td></tr>
  </tbody>
</table>
</div>

更多项目和文档，收在[查阅页](../resources/agent-build-reference.zh-Hans.md#projects)。

<small>项目状态与授权核查于 2026-12-16 UTC。</small>

<a id="-stage-7-之后的自我检查"></a>
## ✅ C4 之后的自我检查

- [ ] 我改了一句规则，说得出哪一题变好、哪一题变差。
- [ ] 公告没写的事，它会说没写，不会编一个。
- [ ] 我能从记录看出是数据错，还是模型写错。
- [ ] 断电再重跑，三位朋友都只收到一条。
- [ ] 发出前会先问我。我知道怎么关掉它，旧版也留着。

出游小助手做完了，你手上有两个程序。想到什么问什么，用 C2 的 `my_agent.py`，它记得你的偏好。照步骤写好消息、问过你才发出，用 C3 的 `my_graph.py`。

<a id="stage7-show"></a>
**想拿给别人看？留这三样就很够。**

1. **改之前和之后的成绩**　同一组考题，哪一题从错变对。
2. **一次出错怎么找到的**　贴上那一行记录，写下你改了哪里。
3. **发出前怎么停下来**　截两张画面：停下来等你，还有重跑后每人还是 1 条。

放在作品 README 的最前面。密钥和朋友的个人信息先拿掉。

接下来可以这样走。

- **做一个自己的**　到[结业专题](../CAPSTONE.zh-Hans.md#track-b-project)做一个比价工具，这一站的考题和“重跑不会多做一次”都用得到。
- **看完整的旅行助手**　读 <a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter13/%E7%AC%AC%E5%8D%81%E4%B8%89%E7%AB%A0%20%E6%99%BA%E8%83%BD%E6%97%85%E8%A1%8C%E5%8A%A9%E6%89%8B.md">Hello-Agents 第十三章</a>，有地图、有网页，还有好几个助手分工。
- **再往深处走**　选修[进阶设计](07.5-advanced-agentic-concepts.zh-Hans.md)和[操作网页](08-agent-interfaces.zh-Hans.md)。想换个题目再做一次，可以跟着[七步做一个读论文的助手](../walkthroughs/build-first-agent-in-7-steps.zh-Hans.md)，会用到付费 API。
