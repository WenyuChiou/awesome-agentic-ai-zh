# Stage 1 — 认识语言模型

> [繁體中文](./01-llm-basics.md) | **简体中文** | [English](./01-llm-basics.en.md)

<a id="stage-1--llm-基础llm-basics" name="user-content-stage-1--llm-基础llm-basics"></a>

“午餐我记错了，是 130 元。”助手怎么知道要把午餐的 120 元换掉？它回答时，能参考你前面列的三笔餐费。

换个例子。如果你问 <a class="agent-product" href="https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/"><img class="aaz-brand-icon" src="../resources/ui/brands/muse.webp" alt="" width="24" height="24" align="absmiddle" /> <strong>Meta Muse</strong></a>“东京今天会下雨，出门要带什么？”它可能会提醒你带伞。

助手回答问题时，靠的是**大型语言模型（Large Language Model，LLM）**。你可以把它想成助手的“大脑”。可是，它怎么会从“下雨”想到“伞”？

<!-- freshness: canonical=stages/01-llm-basics.md; verified_on=2026-12-20; scope=models,pricing,availability,deprecations,model-lifecycle; max_age_days=90 -->

## 📌 学习目标

- 用自己的话说明，模型怎么接着写出一句话。
- 分清楚模型能参考哪些数据，一次能处理多少内容。
- 看出哪些信息还要另外查证。
- 知道什么时候用云端模型，什么时候考虑在自己的电脑上运行。

<a id="语言模型怎样回答" name="user-content-语言模型怎样回答"></a>
<a id="动手试一试" name="user-content-动手试一试"></a>
<a id="同样是周二下午有什么区别" name="user-content-同样是周二下午有什么区别"></a>
<a id="模型回答时能参考哪些信息" name="user-content-模型回答时能参考哪些信息"></a>

### “今天出门记得带……”

光看这半句话，你可能想到钥匙、手机或钱包。前面多了一句“东京今天会下雨”，你是不是更容易想到雨伞？

模型生成文字也有点像接话。文本会先分成一小段一小段，每一段叫作**词元（Token）**。模型根据前面的内容，估计下一个词元有哪些可能、各有多大概率。系统选出一个，接到原来的文本后面，再继续选下一个。

**用现成的助手（A）**，读到“必修阅读”前，试答[自我检查](#自我检查)前四题，就能接着读 Stage 2。**请助手改程序（B）**，再看必修阅读前两份。**自己写程序（C）**，先做[第一个练习](#第一次练习怎样开始)，C1 会用到。

<a id="三个核心词" name="user-content-三个核心词"></a>
<a id="1-token词元" name="user-content-1-token词元"></a>
<a id="2-context-window上下文窗口" name="user-content-2-context-window上下文窗口"></a>
<a id="3-temperature温度" name="user-content-3-temperature温度"></a>

<a id="先认识六个核心词"></a>
## 🧩 先认识六个核心词

试着新建一个对话，只说“改成 130 元”。少了前面的餐费明细，助手还知道你指的是午餐吗？

建议先看懂前三个词。第四个知道意思就好，最后两个等写程序时再回来看。

<div class="reader-core-terms" role="region" tabindex="0" aria-label="语言模型的六个核心词">
<table align="center">
  <thead><tr><th scope="col">先看什么？</th><th scope="col">正式核心词</th><th scope="col">白话说法</th><th scope="col">这次有什么用？</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">能参考哪些内容？</th><td><strong>Token（词元）</strong></td><td>模型处理文本的小单位。</td><td>一个字可能拆成几个词元，几个字也可能合成一个词元。</td></tr>
    <tr><td><strong>Context（上下文）</strong></td><td>这次回答时，模型能参考的内容。</td><td>从“午餐记错了”看出要改哪一笔。</td></tr>
    <tr><td><strong>Context Window（上下文窗口）</strong></td><td>一次容得下多少词元，就像桌面能摊开多少份材料。</td><td>提问、数据和回答都要占空间。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">下一段文本怎么选？</th><td><strong>Temperature（温度）</strong></td><td>调低时，概率高的词元更容易被选中。</td><td>调高时，其他说法也比较容易出现。</td></tr>
    <tr><td><strong>Top-K</strong></td><td>只留下概率最高的 K 个候选词元。</td><td>如果 K 是 3，这一步就从前三个里选一个。</td></tr>
    <tr><td><strong>Top-P</strong></td><td>从概率最高的词元开始，累加到指定的比例。</td><td>假设只有三个选项，概率是 60%、30%、10%。P 设为 0.9，前两个加起来正好是 90%，就留下这两个。</td></tr>
  </tbody>
</table>
</div>

用一般的聊天助手，通常不用自己调这些设置。就算把温度调得很低，模型也不会因此知道美术馆今天开不开。

### 说得像真的一样，就能放心照做吗？

“这家美术馆每天早上九点开门”听起来很合理。要是官网明明写着今天休馆，照着这个答案走，就会白跑一趟。

模型有时会编出听起来很可信的内容。这种现象叫**幻觉（Hallucination）**。碰到票价、营业时间，先看信息来自哪里，再对照你要去的日期。

**执行前先确认权限**。模型可以建议你改去博物馆。要替你买票，助手还得有购票权限，也要先问过你。

### 云端和本地怎么选？

- **云端模型**在服务商的电脑上运行。只想安排一次旅行，用平常的助手就能开始。
- **本地模型**在自己的设备上运行。想离线使用，可以先确认电脑跑不跑得动。查最新的开馆公告仍然要联网。

想比较型号、用量或费率时，再[查模型规格](#user-content-model-reference)。

## 📚 必修阅读

先看前两份，了解模型怎么学、文本怎么切成词元。这些页面多半是英文，第 2 份还有代码，先看文字说明就好。走路线 A 可以先跳过，不影响后面的练习。其余资料等到选模型或做练习时再查。

1. [OpenAI：模型怎么学](https://openai.com/policies/how-chatgpt-and-our-foundation-models-are-developed/) — 训练数据怎么影响模型？
2. [Hugging Face 分词示例](https://huggingface.co/learn/llm-course/chapter2/4) — 同一句话，按字、按词和按词的一部分来切，结果差在哪里？
3. [Google：调整语言模型](https://developers.google.com/machine-learning/crash-course/llm/tuning) — 改提示词、微调和蒸馏有什么差别？
4. [Anthropic：Claude 模型总览](https://platform.claude.com/docs/en/models/overview) — 一次能读多少？怎么算钱？
5. [OpenAI 模型文档](https://developers.openai.com/api/docs/models) — 查型号和费率。
6. [Google Gemini 模型文档](https://ai.google.dev/gemini-api/docs/models) — 看哪些版本还在预览，以及一次能读多少。
7. [Ollama 官网](https://ollama.com) — 安装并启动本地服务。

助手查对了开馆时间，却一天排了四个景点。明明说好“不要太赶”，怎么还是这么赶？到 [Stage 2 练习写提示词](02-prompt-engineering.zh-Hans.md)，把想法说得更具体。

<a id="模型如何从数据走到-agent" name="user-content-模型如何从数据走到-agent"></a>
<a id="我周二下午有怎么接" name="user-content-我周二下午有怎么接"></a>
<a id="会接话就能回答你的问题吗" name="user-content-会接话就能回答你的问题吗"></a>
<a id="那周二下午这个答案从哪里来" name="user-content-那周二下午这个答案从哪里来"></a>
<a id="如果小文改口了呢" name="user-content-如果小文改口了呢"></a>
<a id="怎么教模型先问清楚" name="user-content-怎么教模型先问清楚"></a>
<a id="agent-怎样帮我做事" name="user-content-agent-怎样帮我做事"></a>

<a id="模型怎样学会"></a>
## 🎓 模型怎样学会？

**训练**时，模型从例子中学习。用学到的东西回答你这次的问题，叫作**推理（Inference）**。

<details markdown="1" class="model-training-options">
<summary>选读｜从模型训练到 AI 智能体</summary>

**先学会接话。** 模型用大量数据练习预测下一个词元，再根据预测和原文的差距，调整影响预测的数值，也就是**权重**。这叫**预训练（Pre-training）**。练出来的**基础模型（Base Model）** 已经能接着往下写。

<!-- model-view:1-3 -->

**再学怎么照要求回答。** 你问“下雨去哪里玩？”希望得到的是室内景点建议。开发者可以用示范和反馈做**后训练（Post-training）**。学过怎么遵循指令的模型，叫作**指令模型（Instruct Model）**。用特定数据继续调整权重，叫作**微调（Fine-tuning）**。

- **监督式微调**　给模型看好答案，让它照着学。这叫 Supervised Fine-Tuning（SFT）。
- **直接偏好优化**　用一对回答教模型选出人们比较喜欢的那种写法。这叫 Direct Preference Optimization（DPO）。
- **强化学习**　让模型从奖励中学习，称为 Reinforcement Learning（RL）。用人的评价来引导它，就是**人类反馈强化学习** Reinforcement Learning from Human Feedback（RLHF）。

<!-- model-view:4-5 -->

**这次你提供了什么？** 模型在训练时学到下雨和带伞的关系。“东京今天会下雨”是你这次告诉它的。**推理（Inference）** 时通常不会改动权重。

<!-- model-view:6 -->

**智能体怎么查休馆日？** 你交代任务的话叫**提示词（Prompt）**。模型可以建议去查官网。**执行架构（Harness）** 负责检查权限。没权限就停止，有权限才能用浏览器这类**工具（Tools）** 执行查询动作。这就是 **Model + Harness** 的分工。

有些智能体能用**记忆（Memory）** 保留你偏好室内景点这类信息。先找出场馆公告，再用查到的数据回答，叫作**检索增强生成** Retrieval-Augmented Generation（RAG）。

看图时，先看上排第 1–5 格，了解模型怎么学。再看右下角第 6 格，看它怎么回答。左下角的“Agent 系统”，是配在模型外面的功能。

![上排第 1 到 3 格是数据、预训练和基础模型。第 4 格是后训练，用 SFT、DPO、RLHF 三种方法教。第 5 格是指令模型。右下第 6 格是推理，读这次的问题，写出回答。左下是 Agent 系统，有提示词、先查再答（RAG）、记忆、工具和执行架构，箭头指向推理。](../resources/diagrams/model-lifecycle-to-agent.zh-Hans.png)

还有其他做法。**群组相对策略优化** Group Relative Policy Optimization（GRPO）会比较同一题的多个回答。**参数高效微调** Parameter-Efficient Fine-Tuning（PEFT）只调整少量参数，例如**低秩适配** Low-Rank Adaptation（LoRA）只训练额外加上的小矩阵。

让小模型跟着另一个模型学叫**蒸馏（Distillation）**。用较少比特表示数值叫**量化（Quantization）**。详见[模型训练与调整选修指南](../resources/model-training-guide.zh-Hans.md)。

</details>

<a id="常见的-ai-agent-有哪些" name="user-content-常见的-ai-agent-有哪些"></a>
<a id="agent-可以帮你做哪些事" name="user-content-agent-可以帮你做哪些事"></a>

想看看还有哪些助手？回到 <a href="00-foundations.zh-Hans.md#agent-types" target="_self">Stage 0 的使用示例</a>。也可以[请 AI 陪你练](../resources/study-plan.zh-Hans.md)，或[看看程序怎么查天气](./03-tool-use-and-hello-agent.zh-Hans.md)。

<a id="第一次练习怎样开始" name="user-content-第一次练习怎样开始"></a>

<a id="想用程序问模型吗选读" name="user-content-想用程序问模型吗选读"></a>

## 💻 想用程序问模型吗？（路线 C 建议先做）

程序通过**应用程序接口（Application Programming Interface，API）** 向模型提问、接收回答。想试着写程序时，选一条路就好。

**只用 App 聊天，也要付 API 费用吗？** App 自带的聊天功能通常已经包含在你的套餐里。用程序调用模型时，才需要看下面的 API 价格。

- 想在自己的电脑上跑，选**本地 Ollama**。不用付模型 API 费用。
- 已经有 Anthropic 的 API 密钥，可以选**云端 Anthropic**。先看费率再运行。

选好了，先装好下面的工具，再做[练习 1](#练习-1用程序问模型一句话)。

## 🚪 进入条件

两种跑法都要先装 [`uv`](../resources/setup-guide.zh-Hans.md#install-python)，它会帮你准备 Python。选本地版的话，再装 [Ollama](https://ollama.com)，并在终端运行 `ollama pull gemma4:e4b` 下载模型，不需要云端密钥。

第一次开终端？Windows 在开始菜单搜索“PowerShell”，macOS 用聚焦搜索找“终端”。

第一次跑 Python，可以先试[用 Python 查数据的示例](../resources/first-python.zh-Hans.md#first-local-exercise)。

<details markdown="1">
<summary>想知道要装什么、要花多少时间和钱？</summary>

程序练习约需 5–8 小时，可以分一周做完。只要准备你选的那一种。

- **本地版** 装好 Ollama 并打开它，再到终端运行 `ollama pull gemma4:e4b` 下载模型。文件有好几 GB，先看看硬盘空间够不够。如果电脑内存不够，可以试 `gemma4:e2b`，程序里的型号也要一起换。
- **云端版** 可以先按[密钥设置示例](../examples/README.zh-Hans.md#cloud-key)设置 `ANTHROPIC_API_KEY`。在同一个终端窗口运行程序。关闭窗口后要重新设置。
- **照设置指南建过 `.env`？** 把练习的程序存在同一个文件夹，命令开头改成 `uv run --env-file .env` 就好。

别把密钥贴进对话或写进代码。Python 和依赖包不用另外装，`uv` 运行时会准备好。

本地每次的模型 API 费用是 $0，仍会用到电和时间。云端按用量计费。要估整章的费用，先看每题会发几次请求，再把各题费用加起来。

</details>

## 🛠 动手练习

**这三题要在电脑上运行程序，主要给路线 C。** 走路线 A，可以直接做[自我检查](#自我检查)的前四题。走路线 B，先看[必修阅读](#-必修阅读)的前两份，再做那四题。

还没装工具，建议先看[进入条件](#-进入条件)。练习 1 先看回答，练习 2 数词元，练习 3 估时间和费用。

<a id="练习-1llm-apihello-world"></a>
### 练习 1：用程序问模型一句话

**成果**　看模型的一句自我介绍，再找用量记录 `usage`。

不管走哪条学习路线，都可以选**本地版**或**云端版**。本地版用自己电脑上的模型，云端版调用 Anthropic 这类云端服务。

**SDK（Software Development Kit，软件开发工具包）** 负责发送问题。把下面的示例代码保存为 `practice_1.py`，在同一个文件夹打开终端，运行这一行。[`uv`](../resources/setup-guide.zh-Hans.md#install-python) 会帮你准备好这个 SDK。

```bash
uv run --python 3.12 --with openai python practice_1.py
```

- 已经有自己的 Python 环境？先运行一次 `python -m pip install openai`，之后运行 `python practice_1.py` 就好。
- 选云端版的话，把 `openai` 换成 `anthropic`，文件名换成 `practice_1_anthropic.py`。
- 练习 2、3、6 的运行方式一样，换掉文件名就好。
- 如果报错，可以先对照练习 3 后面的[常见错误信息](#-卡住了先看是哪一种)。

**看用量。** 本地的输入和输出词元数写在 `prompt_tokens`、`completion_tokens`。云端写在 `input_tokens`、`output_tokens`。

**单次预算。** 本地 Ollama 的 API 费用是 $0。云端 Anthropic Haiku 5.5 按用量计费。每百万输入／输出 token 的美元费率，提示不超过 100K token 时为 `$0.10/$0.50`，超过时为 `$0.50/$2.50`。

<small>费率核查 · 2026-12-22 UTC</small>

**阶段预算。** 本地反复运行仍为 $0。云端累加 3–5 次的实际费用。

<details markdown="1" open>
<summary>📋 <b>示例代码 — 本地版（Ollama <code>gemma4:e4b</code>、默认）</b>（复制到 <code>practice_1.py</code>）</summary>

<a id="practice-1-local" name="user-content-practice-1-local"></a>

```python
# 依赖包：openai（Ollama 也能用它连接）
# 先打开 Ollama，再运行一次 ollama pull gemma4:e4b
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # Ollama 不检查这个占位值
)

r = client.chat.completions.create(
    model="gemma4:e4b",
    max_tokens=100,
    reasoning_effort="none",
    messages=[{"role": "user", "content": "用一句话自我介绍。"}],
)

# === 自我验证 ===
choice = r.choices[0]
text = choice.message.content or ""
print("响应：", text)
print("usage:", r.usage)

assert choice.finish_reason == "stop" and text.strip(), f"Expected complete non-empty response; got finish_reason={choice.finish_reason!r}"
assert r.usage.completion_tokens > 0, "output token 应大于 0"
print("✅ 练习 1 通过 — Ollama gemma4:e4b 已能在本地响应，每次 $0")
```

</details>

<details markdown="1">
<summary>📋 <b>示例代码 — 云端版（Anthropic API，可选）</b>（复制到 <code>practice_1_anthropic.py</code>）</summary>

<a id="practice-1-cloud" name="user-content-practice-1-cloud"></a>

```python
# 依赖包：anthropic
# 密钥放在环境变量 ANTHROPIC_API_KEY，别写进这个文件
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

client = anthropic.Anthropic()
msg = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=4096,
    output_config={"effort": "low"},
    messages=[{"role": "user", "content": "用一句话自我介绍。"}],
)

# === 自我验证 ===
text = "".join(block.text for block in msg.content if block.type == "text")
print("响应：", text)
print("usage:", msg.usage)

assert msg.stop_reason in ("end_turn", "max_tokens"), f"非预期 stop_reason: {msg.stop_reason}"
assert len(text) > 0, "响应不应为空"
assert msg.usage.input_tokens > 0 and msg.usage.output_tokens > 0, "token 数应大于 0"
print("✅ 练习 1 通过 — 已成功调用 Anthropic API")
```

</details>

<a id="练习-2tokens"></a>
### 练习 2：换成英文问，词元数会一样吗？

**成果**　同样请模型用一句话描述一只猫，改用英文问，词元数会一样吗？先看输入，再比较每次回答最短和最长用了多少词元。

**单次与整章预算**　本地每种语言运行 10 次，API 费用 $0。云端各运行 20 次，**共 40 次请求**。想先试 4 次？把 `range(20)` 改成 `range(2)`。程序会算出这道题的费用。

<details markdown="1">
<summary>📋 <b>示例代码 — 本地版（Ollama <code>gemma4:e4b</code>、默认）</b>（复制到 <code>practice_2.py</code>）</summary>

```python
# 依赖包：openai（Ollama 也能用它连接）
# 先打开 Ollama，再运行一次 ollama pull gemma4:e4b
import sys, statistics
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

PROMPTS = {
    "中文": "用一句话描述一只猫在做什么。",
    "English": "Describe in one sentence what a cat is doing.",
}

N = 10  # 本地运行较慢时先用小一点的 N，确认成功后再加大
for label, prompt in PROMPTS.items():
    output_tokens = []
    for _ in range(N):
        r = client.chat.completions.create(
            model="gemma4:e4b",
            max_tokens=80,
            reasoning_effort="none",
            temperature=1.0,  # 调高 temperature 以观察变化
            messages=[{"role": "user", "content": prompt}],
        )
        choice = r.choices[0]
        text = choice.message.content or ""
        assert choice.finish_reason == "stop" and text.strip(), f"Discard incomplete/empty output (finish_reason={choice.finish_reason!r})"
        output_tokens.append(r.usage.completion_tokens)
    print(f"\n[{label}] prompt: {prompt}")
    print(f"  input tokens: {r.usage.prompt_tokens}")
    print(f"  output tokens — min={min(output_tokens)} max={max(output_tokens)} mean={statistics.mean(output_tokens):.1f} stdev={statistics.stdev(output_tokens):.1f}")

# === 自我验证 ===
assert len(output_tokens) == N and all(n > 0 for n in output_tokens), "每个 output token 数都应大于 0"
print("\n✅ 练习 2 通过 — 已观察到两种语言的 output token，本地运行 $0")
print("💡 token 数会受 tokenizer 和实际内容影响；不要只按字数推算，也不要预设某种语言一定较多。")
```

</details>

<details markdown="1">
<summary>📋 <b>示例代码 — 云端版（Anthropic API，可选）</b>（复制到 <code>practice_2_anthropic.py</code>）</summary>

```python
# 依赖包：anthropic
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

client = anthropic.Anthropic()
PROMPTS = {"中文": "用一句话描述一只猫在做什么。", "English": "Describe in one sentence what a cat is doing."}

total_in = total_out = 0
for label, prompt in PROMPTS.items():
    input_count = 0
    output_tokens = []
    for _ in range(20):
        # 新版 Anthropic 包不接受 temperature，这里用默认值
        msg = client.messages.create(model="claude-haiku-4-5", max_tokens=80,
                                     messages=[{"role": "user", "content": prompt}])
        input_count += msg.usage.input_tokens
        total_out += msg.usage.output_tokens
        output_tokens.append(msg.usage.output_tokens)
    total_in += input_count
    n = len(output_tokens)
    mean = sum(output_tokens) / n
    print(f"[{label}] input_total={input_count} input_mean={input_count / n:.1f}")
    print(f"output min/max/mean={min(output_tokens)}/{max(output_tokens)}/{mean:.1f}")

print(f"input_total={total_in} output_total={total_out}")
print(f"Estimated USD: {(total_in + 5 * total_out) / 1_000_000:.6f}")
```

这一题用 Haiku 4.5，和练习 1 的 5.5 不同。换模型时，记得同时调整费用公式里的单价。按 [Haiku 4.5 标准费率](https://platform.claude.com/docs/en/about-claude/pricing)估算，每百万词元输入 US$1、输出 US$5。最后两行是两种语言合计的用量和费用。

<small>费率核查 · 2026-12-18 UTC</small>

</details>

<a id="练习-3pricing--latency"></a>
### 练习 3：要等多久、花多少钱？

**成果**　请模型自我介绍。本地示例跑 5 次，看平均等了几秒。这段等待时间叫 **延迟（Latency）**。云端示例跑 1 次，看这次花了多少钱。

**单次与整章预算**　本地 API 费用 $0。云端用 Haiku 5.5。把输入和输出词元数各乘以每百万词元的单价，相加后除以 1,000,000。用量和费率相近，才能按这次的费用估算 1,000 次。整章要按各题的模型和用量分开算，再加起来。

<details markdown="1">
<summary>📋 <b>示例代码 — 本地版（Ollama <code>gemma4:e4b</code>、测量 latency）</b>（复制到 <code>practice_3.py</code>）</summary>

```python
# 依赖包：openai
# 先打开 Ollama，再运行一次 ollama pull gemma4:e4b
import sys, time
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

# 测量 5 次 latency 与 output token
latencies = []
output_tokens = []
for _ in range(5):
    t0 = time.time()
    r = client.chat.completions.create(
        model="gemma4:e4b",
        max_tokens=200,
        messages=[{"role": "user", "content": "你好！请自我介绍一下。"}],
    )
    latencies.append(time.time() - t0)
    output_tokens.append(r.usage.completion_tokens)

# 统计
avg_latency = sum(latencies) / len(latencies)
out_tok_avg = sum(output_tokens) / len(output_tokens)  # 五次平均值
tps = out_tok_avg / avg_latency if avg_latency > 0 else 0

print(f"model: gemma4:e4b（本地）")
print(f"5 次 latency（秒）: min={min(latencies):.2f} max={max(latencies):.2f} mean={avg_latency:.2f}")
print(f"avg output: {out_tok_avg} tokens，约 {tps:.1f} tokens/sec")
print(f"\n1000 次成本：$0（本地），预计时长：{avg_latency * 1000 / 60:.1f} 分钟")

# === 自我验证 ===
assert avg_latency > 0, "latency 应大于 0"
assert out_tok_avg > 0, "output token 应大于 0"
print(f"\n✅ 练习 3 通过 — 本地 model 每次 $0，但运行 1000 次约需 {avg_latency * 1000 / 60:.0f} 分钟")
print("💡 对照云端版：请按实际 input/output usage 与官方费率估算 1000 次成本，再与本地等待时间比较。")
```

</details>

<details markdown="1">
<summary>📋 <b>示例代码 — 云端版（Anthropic API，计算成本）</b>（复制到 <code>practice_3_anthropic.py</code>）</summary>

```python
# 依赖包：anthropic
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

# Anthropic 公开定价（每 1M token、USD）— 运行前查看 https://www.anthropic.com/pricing
PRICING = {
    "claude-haiku-5-5":   {"input": 0.10, "output":  0.50},
    "claude-sonnet-5-6":  {"input": 2.00, "output": 10.00},
    "claude-opus-5-6":    {"input": 4.00, "output": 20.00},
    "claude-fable-5-2":   {"input": 8.00, "output": 40.00},
}

def rates_for(model, input_tokens):
    if model == "claude-haiku-5-5" and input_tokens > 100_000:
        return {"input": 0.50, "output": 2.50}
    return PRICING[model]

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

msg = client.messages.create(model=MODEL, max_tokens=4096,
                             output_config={"effort": "low"},
                             messages=[{"role": "user", "content": "你好！请自我介绍一下。"}])
in_tok, out_tok = msg.usage.input_tokens, msg.usage.output_tokens
rates = rates_for(MODEL, in_tok)
cost_one = (in_tok * rates["input"] + out_tok * rates["output"]) / 1_000_000

print(f"model: {MODEL}")
print(f"single: input={in_tok} output={out_tok} → ${cost_one:.6f}")
print("1000-call rate-only illustration (not measured cross-model costs):")
for name in PRICING:
    r = rates_for(name, in_tok)
    c = (in_tok * r["input"] + out_tok * r["output"]) / 1_000_000 * 1000
    print(f"  {name:<22} ${c:.4f}")

# === 自我验证 ===
assert cost_one > 0, "Cloud LLM 调用应有正成本"
print("\n✅ 练习 3 通过（Anthropic）— 已计算本次成本；跨模型数字只比较单价，须各自重新测量 token")
```

</details>

<a id="-卡住了先看是哪一种"></a>

## 🙋 连接、回答或费用有问题？

- **连不上（`Connection error`、`Connection refused`）**　先确认 Ollama 已启动，再看 `base_url` 的端口是不是 `11434`。还没启动可以运行 `ollama serve`。
- **找不到模型**　运行 `ollama list`，看看电脑里有哪些型号。少了这章的默认模型，就运行 `ollama pull gemma4:e4b`。
- **回答只写了一半**　先看停下来的原因，本地版写在 `finish_reason`，云端版写在 `stop_reason`。看到 `length` 或 `max_tokens`，就是碰到一次回答的词元上限。可以要求简短一点，或调高 `max_tokens`。如果是对话太长，先删掉用不到的内容。
- **云端请求失败**　记下型号、状态码和请求编号。先检查密钥和输入长度。只有暂时性的连接或服务问题才值得重试。
- **账单和试算有差距**　先核对输入和输出的单价，再查缓存、批量和方案费率。
- **同一题，每次答得不太一样**　这很正常。温度低，比较容易选到概率高的词元。温度高，其他词元被选到的机会也会增加。

<details markdown="1">
<summary>Ollama 的回答是空的？</summary>

模型可能把词元花在思考上，还没回答就碰到 `max_tokens`，这时会看到 `finish_reason="length"`。这是单次输出上限，不是付费 API 额度。

所以练习 1、2、6 的本地示例用 `reasoning_effort="none"` 关掉思考，也只接受 `finish_reason="stop"` 的完整回答。有人在 `gemma4:e4b` 搭配 Ollama 0.34.2 时遇到过这个问题。换模型或用旧版时，再确认一次兼容性。

</details>

## 🎯 精选 Projects

<a id="推荐-capstone个人文档摘要成本质量比较器"></a>
### 推荐小项目：比较两个模型的摘要

挑三则旅行笔记，看看助手能不能分清楚哪些事已经确定。

```text
请用两句话整理行程。
还没查到的事标成“待确认”。

第三天要去室内景点。
美术馆那天休馆。
历史博物馆的开馆时间还没查。
```

**看结果**　美术馆休馆，历史博物馆的开馆时间仍是“待确认”。如果摘要直接说历史博物馆开着，就多加了原文没有的信息。

想把它做成自己的摘要工具？挑 3–5 段你有权使用的文本，先列出每段不能漏的事。

1. 用同一个提示词，请本地 Ollama 和云端 Anthropic 各写一份摘要。文本太长就分段。传到云端前，先确认你有权分享这些内容。
2. 记下型号、输入和输出的词元数、等了多久、花了多少钱。
3. 对照清单，看看各漏了什么。下次你会选哪个模型？为什么？

<details markdown="1">
<summary>另外几个可以自己做的小项目</summary>

**其他 Project（按难度）**

- 入门：多语言 token 计数器、单句摘要器、temperature 对照表。
- 中阶：跨供应商 prompt 评测器、错误重试包装器、本地模型延迟仪表板。
- 延伸：小型文档分批摘要流程、可配置模型路由器、隐私数据的本地推理服务。

</details>

**学习资源**

想看程序怎么写，先翻官方示例。想知道模型怎么学，可以从中文教材或英文课程挑一份。星星代表这份地图的推荐程度。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="学习资源" data-stage-projects="true">
<table align="center">
  <thead><tr><th scope="col">分类</th><th scope="col">资源</th><th scope="col">推荐度</th><th scope="col">用途／状态</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方 API 入门</th><td><a href="https://github.com/anthropics/claude-cookbooks">Anthropic Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>看 Claude 如何用工具、分批处理请求，或复用提示词。</td></tr>
    <tr><td><a href="https://github.com/anthropics/courses">Anthropic Courses</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>已归档。可以看旧例子，动手时请用下方的 API Quickstart。</td></tr>
    <tr><td><a href="https://github.com/openai/openai-cookbook">OpenAI Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>让模型按指定格式回答，或请程序调用函数。</td></tr>
    <tr><td><a href="https://platform.claude.com/docs/en/get-started">Anthropic Claude API Quickstart</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>试着用程序问 Claude 一个问题。做云端版才需要。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">中文教材</th><td><a href="https://github.com/datawhalechina/happy-llm">happy-llm</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>用中文认识语言模型和训练方法。</td></tr>
    <tr><td><a href="https://github.com/datawhalechina/llm-universe">llm-universe</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>练习接上知识库，让模型查过资料再回答。</td></tr>
    <tr><td><a href="https://github.com/datawhalechina/llm-cookbook">llm-cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Andrew Ng 课程的中文改编。更新较慢。</td></tr>
    <tr><td><a href="https://github.com/jingyaogong/minimind">minimind</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>从头训练小模型。授权为 Apache-2.0。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">英文课程</th><td><a href="https://huggingface.co/learn/llm-course/chapter1/1">Hugging Face — LLM Course</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看文本怎么切成词元，再学 Transformer 如何处理这些词元。</td></tr>
    <tr><td><a href="https://academy.langchain.com/">LangChain Academy</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>免费官方课程，从查资料回答问题（RAG）学到使用 Agent。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">本地运行</th><td><a href="https://github.com/ollama/ollama">ollama</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>跟着本章的本地版，在自己的电脑上跑模型。</td></tr>
    <tr><td><a href="https://github.com/ggml-org/llama.cpp">llama.cpp</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看模型如何减少占用的空间，再在本地产生回答。</td></tr>
    <tr><td><a href="https://github.com/mudler/LocalAI">LocalAI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>自己搭建兼容于 OpenAI API 的服务。</td></tr>
    <tr><td><a href="https://github.com/ml-explore/mlx">mlx</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>用 Apple Silicon 电脑做机器学习。</td></tr>
    <tr><td><a href="https://github.com/raullenchai/Rapid-MLX">Rapid-MLX</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>在 Apple Silicon Mac 上跑本地模型，OpenAI 和 Anthropic 的 SDK 都能连。还没实测。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">从零理解</th><td><a href="https://www.youtube.com/watch?v=kCc8FmEb1nY">Karpathy — Let's build GPT from scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>跟着视频用 PyTorch 从头做出 GPT。</td></tr>
    <tr><td><a href="https://github.com/rasbt/LLMs-from-scratch">LLMs-from-scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>对照书和代码，深入学分词、注意力机制和训练。</td></tr>
    <tr><td><a href="https://github.com/karpathy/LLM101n">LLM101n</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐</span></td><td>课程大纲已归档，只供回顾。</td></tr>
  </tbody>
</table>
</div>

<small>资料核查 · 2026-12-22 UTC</small>

## 🧪 选做练习 4–6

想多练一点？可以从下面三道题里挑一道。如果程序运行不了，也可以查[常见错误信息](#-卡住了先看是哪一种)。

练习 4、5 会用到项目里的文件。还没有的话，到 [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 选择 **Code → Download ZIP** 并解压。

<a id="练习-4cross-provider-比较"></a>
### 练习 4：同一题，问不同的模型

**成果**　把同一个问题交给不同模型，看谁漏了重点、谁照你要的格式回答。一次的结果只能说明这一道题的表现。

**单次与整章预算**　本地每次和整章都是 $0。云端每家先跑 1 次，按各家的词元用量计费。想比 3–5 组题目，再把各组费用加起来。

<details markdown="1">
<summary>选做 4　怎么拿同一道题目来比？</summary>

复制这句话，两边都问同一道题。

```text
还没查开馆时间，就能说历史博物馆开着吗？为什么？
```

- **本地版** 回到[练习 1](#user-content-practice-1-local)，把请模型自我介绍的那句话换成上面这一题，保留代码里的双引号。这一题要说理由，再把 `max_tokens=100` 改成 `300`。
- **云端版** 打开[跨供应商示例](../examples/stage-1/04-cross-provider/)里的 `starter.py`，把 `PROMPT` 双引号里的文字换成同一道题。程序会依次调用已设置密钥的 Anthropic、OpenAI、Google 服务，没设密钥的会跳过。至少要有一家能回复。

把题目、型号、设置、回答和词元数放在一起看。哪一次没拿到回答，也记下原因。

</details>

<a id="练习-5error-handling"></a>
### 练习 5：错误处理与自动重试

**成果**　网络暂时断了，可以等一会儿再试。密钥打错了，一直重试也没用。试着让程序分清楚这两种情况。

**单次与整章预算**　本地和模拟测试都是 $0。要连接云端测试，先试 1–2 次，按实际用量计算总费用。

<details markdown="1">
<summary>选做 5　怎么试出程序会不会停？</summary>

- **本地版** 打开[错误处理示例](../examples/stage-1/05-error-handling/)，在这个文件夹打开终端，运行 `uv run --python 3.12 --with-requirements requirements.txt python test.py`。测试会模拟连接失败，不用真的切断网络。
- **云端版** 把最后的 `test.py` 换成 `test_anthropic.py`，看模拟结果。只有实际调用云端时才需要密钥。

暂时连不上时，每次把等待时间加倍再试，这是 **指数退避（Exponential Backoff）**，例如先等 1 秒，再等 2 秒、4 秒。记得限制重试次数。密钥有误或输入太长，就先停下来修正。

</details>

<a id="练习-6local-llm"></a>
### 练习 6：请本地模型解释一个新名词

**成果**　请本地模型用三句话解释一个新名词，再数数看它写了几句。

**单次与整章预算**　本地 API 费用 $0，电费另计。想比较云端回答，再用 Haiku 4.5 运行 1 次，按练习 2 的费率计算。

**想再试一个可以下载的模型？** [Inkling 2 Mini](https://thinkingmachines.ai/model-card/inkling-2-mini/) 能读文字和图片，用文字回答。它采用 Apache 2.0 许可（核查：2026-12-01 UTC）。这份教材还没实测，第一次练习建议先用 `gemma4:e4b`。

<details markdown="1">
<summary>选做 6　用三句话解释新名词 · <code>practice_6.py</code></summary>

这次要问的是 **ReAct（Reasoning and Acting，推理与行动）**。举例来说，先想好要查什么、动手查，再看结果决定下一步。

**本地版（Ollama）**

沿用练习 1 的 `gemma4:e4b`。到 C1 练习调用工具时，再换 `qwen2.5:3b`。

已经装好 Gemma，也打开了 [Ollama](https://ollama.com)？直接看 Python 程序就好。还没有的话，先打开 Ollama，再运行这一行下载模型。

```bash
ollama pull gemma4:e4b
```

连不上 Ollama？另开一个终端运行 `ollama serve`，让那个窗口开着。

把下面这段保存为 `practice_6.py`，用[练习 1](#练习-1用程序问模型一句话) 的方式运行。

```python
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
r = client.chat.completions.create(
    model="gemma4:e4b", max_tokens=200, reasoning_effort="none",
    messages=[{"role": "user", "content": "用 3 句话介绍什么是 ReAct。"}],
)
choice = r.choices[0]
text = choice.message.content or ""
assert choice.finish_reason == "stop" and text.strip(), f"finish_reason={choice.finish_reason}"
print(text)
print(r.usage)
```

**云端版（Anthropic）** 把同一句话交给云端模型。两边都只写了三句吗？

```python
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

client = anthropic.Anthropic()
msg = client.messages.create(
    model="claude-haiku-4-5", max_tokens=200,
    messages=[{"role": "user", "content": "用 3 句话介绍什么是 ReAct。"}],
)
text = "".join(block.text for block in msg.content if block.type == "text")
assert msg.stop_reason == "end_turn" and text.strip(), f"stop_reason={msg.stop_reason}"
print(text)
print(msg.usage)
```

也可以试 [LM Studio](https://lmstudio.ai) 或 [vLLM](https://github.com/vllm-project/vllm)。先确认服务地址、模型名称和硬件需求，再改 `base_url`。

</details>

<a id="场景式模型选择器" name="user-content-场景式模型选择器"></a>
<a id="模型在哪里运行" name="user-content-模型在哪里运行"></a>
<a id="查模型规格"></a>
## 📖 查模型规格与费用

用 <a class="agent-product" href="https://openai.com/codex/"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Codex</strong></a> 写代码时，**GPT** 是它能用的模型系列。如果你用的是 <a class="agent-product" href="https://antigravity.google/"><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Google Antigravity</strong></a>，也可以选 **Gemini** 模型。

<details markdown="1">
<summary>查 18 个模型家族的规格、费用和许可</summary>

<a id="model-reference" name="user-content-model-reference"></a>

点家族名称就能看型号。想在自己的电脑上运行，先查内存要求和许可。用云端服务，先查输入和输出各要多少钱。

<div class="reader-model-picker" markdown="1">

| 用法 | 模型家族 |
| :--- | :--- |
| 本地或自行部署 | <a href="#user-content-model-family-gemma"><strong>Gemma</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-llama"><strong>Llama</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-phi"><strong>Phi</strong></a> |
| 云端 API | <a href="#user-content-model-family-claude"><strong>Claude</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-gpt"><strong>GPT</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-gemini"><strong>Gemini</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-grok"><strong>Grok</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-jev"><strong>Jev</strong></a> |
| 两种都有 | <a href="#user-content-model-family-qwen"><strong>Qwen</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-deepseek"><strong>DeepSeek</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-kimi"><strong>Kimi</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-minimax"><strong>MiniMax</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-muse"><strong>Muse</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-mistral"><strong>Mistral</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-hunyuan"><strong>Hunyuan</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-glm"><strong>GLM</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-mimo"><strong>MiMo</strong></a> |
| 历史资料 | <a href="#user-content-model-family-yi"><strong>Yi</strong></a> |

</div>

这里按收录的型号分组。能下载模型文件，称为**开放权重**。有些模型很大，需要服务器才能运行。标为“两种都有”的家族，云端和下载版可能是不同型号。

**怎么看规格？**

- **前沿模型（Frontier Model）** 通常指当时能力领先的模型。拿一个自己常做的任务试试，看它能否使用你需要的工具、读完资料并答对问题。
- **缓存（Cache）** 让服务重复利用读过的内容。读取和写入可能分开计费。

没有可靠公开数字就写“官方未公布”。价格通常是 USD／每 1M token；供应商若用别的单位，就按官方单位记录。

<h3 id="model-access-local">本地或自建部署</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/gemma.svg" alt="" width="18" height="18" /> Gemma</strong></summary>

<a id="model-family-gemma" name="user-content-model-family-gemma"></a>

<table data-model-family="Gemma" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">当前推荐型号</th><td>Gemma 4：E2B、E4B、12B、26B A4B、31B</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>开放权重</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>E2B / E4B · 128K<br />12B / 26B A4B / 31B · 256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>Gemma 4 采 Apache 2.0。其他版本请查各自的授权。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>Edge、本地与受限硬件实验</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>需逐项阅读授权条款；硬件需求按型号变化</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">官方来源</th><td><a href="https://ai.google.dev/gemma/docs/core">Gemma 核心文档</a> · <a href="https://ai.google.dev/gemma/terms">Gemma Terms</a></td></tr>
    <tr><td><a href="https://gemma.ai/models/gemma-4/model-card/">Gemma 4 官方模型卡</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2026-12-21 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/llama.svg" alt="" width="18" height="18" /> Llama</strong></summary>

<a id="model-family-llama" name="user-content-model-family-llama"></a>

<table data-model-family="Llama" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">当前推荐型号</th><td>Llama 4 Scout／Maverick</td></tr>
    <tr><td>Llama 3.3 70B（较实用旧基线）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>开放权重</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Llama 4 Scout Instruct · 10M<br />Llama 4 Maverick Instruct · 1M<br />Llama 3.3 70B Instruct · 128K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>Llama Community License</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>自部署、微调、生态整合</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>Scout 有 109B 个参数。先确认内存和量化方式，再决定在哪里跑。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://dev.meta.ai/llama">Meta Llama</a> · <a href="https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct">Llama 4</a> · <a href="https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct">Llama 3.3</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2026-12-21 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/phi.svg" alt="" width="18" height="18" /> Phi</strong></summary>

<a id="model-family-phi" name="user-content-model-family-phi"></a>

<table data-model-family="Phi" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">当前推荐型号</th><td>Phi-4 14B</td></tr>
    <tr><td>Phi-4 mini／multimodal</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>开放权重</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Phi-4 14B · 16K<br />Phi-4 mini / multimodal · 128K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>Phi-4 multimodal MIT；按型号查授权</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>小型推理、多模态、edge</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>不宣称固定 RAM；量化方式会改变硬件需求</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://azure.microsoft.com/en-us/products/phi">Microsoft Phi</a> · <a href="https://huggingface.co/microsoft/phi-4">Phi-4 14B</a> · <a href="https://huggingface.co/microsoft/Phi-4-mini-instruct">Phi-4 mini</a> · <a href="https://huggingface.co/microsoft/Phi-4-multimodal-instruct">Phi-4 multimodal</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2026-12-21 UTC</small>

</details>

<h3 id="model-access-cloud">云端 API</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/claude.svg" alt="" width="18" height="18" /> Claude</strong></summary>

<a id="model-family-claude" name="user-content-model-family-claude"></a>

<table data-model-family="Claude" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">当前推荐型号</th><td>Fable 5.2（<code>claude-fable-5-2</code>）</td></tr>
    <tr><td>Mythos 5.2（<code>claude-mythos-5-2</code>）</td></tr>
    <tr><td>Opus 5.6（<code>claude-opus-5-6</code>）</td></tr>
    <tr><td>Sonnet 5.6（<code>claude-sonnet-5-6</code>）</td></tr>
    <tr><td>Haiku 5.5 (<code>claude-haiku-5-5</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>Fable／Opus／Sonnet／Haiku：正式可用；Mythos：限批准用户</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M context／128K 最大输出</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>Claude API：Fable／Mythos US$8/$40、Opus US$4/$20、Sonnet US$2/$10、Haiku US$0.10/$0.50 (prompt ≤100K), US$0.50/$2.50 (prompt &gt;100K)（每百万输入／输出 token）；Sonnet cache read US$0.10，Opus US$0.20，Fable／Mythos US$0.20；Fable／Mythos fast mode US$16/$80</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>长文、编程、长时间 Agent 工作流</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>Opus 5.6 和 Fable 5.2 要求保留数据 30 天。只有符合 Anthropic 资格的组织才能使用零数据保留（ZDR）。请勿为了练习更改工作区的隐私设置。<br />Mythos 5.2 仅向通过审核的网络安全和生命科学用户开放。<br />升级到 Opus 或 Sonnet 5.6 时，请移除 <code>temperature</code>、<code>top_p</code> 和 <code>top_k</code>。<code>tool_choice</code> 仅支持 <code>auto</code> 和 <code>none</code>。其他云平台可能另有定价。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://www.anthropic.com/claude-fable-and-mythos-5-2">Fable / Mythos 5.2 release</a> · <a href="https://platform.claude.com/docs/en/models/fable-5-2/overview">Fable 5.2</a> · <a href="https://platform.claude.com/docs/en/models/mythos-5-2/overview">Mythos 5.2</a> · <a href="https://platform.claude.com/docs/en/models/fable-5-2/migration-guide">5.2 migration</a> · <a href="https://platform.claude.com/docs/en/models/overview">Claude 模型总览</a> · <a href="https://platform.claude.com/docs/en/models/opus-5-6/overview">Opus 5.6</a> · <a href="https://platform.claude.com/docs/en/models/sonnet-5-6/overview">Sonnet 5.6</a> · <a href="https://platform.claude.com/docs/en/models/opus-5-6/migration-guide">Opus 5.6 迁移指南</a> · <a href="https://platform.claude.com/docs/en/models/sonnet-5-6/migration-guide">Sonnet 5.6 迁移指南</a> · <a href="https://platform.claude.com/docs/en/models/haiku-5-5/overview">Haiku 5.5</a> · <a href="https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide">Haiku 5.5 migration</a> · <a href="https://platform.claude.com/docs/en/about-claude/pricing">Claude API 价格</a></td></tr>
  </tbody>
</table>

Fable 5.2 与 Mythos 5.2 于 2026-11-09 发布。这是文档更新，不是实时 API 评测；现有练习默认模型不变。迁移前检查 thinking block 兼容性、prefix 验证、computer-use 工具与 advisor 模型配对。

**Haiku 5.5（2026-10-07 发布）** 适合分类、摘要和范围明确的子助手；复杂的程序开发仍先评估 Sonnet／Opus。API ID 是固定的 `claude-haiku-5-5`，没有日期后缀或另一个 alias。练习 1、3 改用 5.5；练习 2 和跨章示例保留 Haiku 4.5 兼容基线。5.5 默认 adaptive thinking，须按区块 `type` 取文本、保留 thinking 区块并重新计算 token；不能只换 ID。参考[发布公告](https://www.anthropic.com/claude-haiku-5-5)和 [Haiku 5.5 迁移指南](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide)。

<small>型号与价格核查 · 2027-01-01 UTC</small>

<small>核查日期 · Haiku · 2026-10-08 UTC · Fable / Mythos · 2026-11-09 UTC · Opus / Sonnet 5.6 · 2026-12-22 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/openai.svg" alt="" width="18" height="18" /></picture> GPT</strong></summary>

<a id="model-family-gpt" name="user-content-model-family-gpt"></a>

<table data-model-family="GPT" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">当前推荐型号</th><td>GPT-6.3 Astra（<code>gpt-6.3-astra</code>）</td></tr>
    <tr><td>GPT-6.2 Sol（<code>gpt-6.2-sol</code>）</td></tr>
    <tr><td>GPT-6.1 Terra（<code>gpt-6.1-terra</code>）</td></tr>
    <tr><td>GPT-6 Luna（<code>gpt-6-luna</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">状态</th><td>正式 API 模型，无免费层。</td></tr>
    <tr><td>Astra 6.3 自 2026-12-11 起在 ChatGPT Work 与 Codex 分批开放。适用 Plus、Pro、Business、Edu、Enterprise。API 按用量计费。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1.05M context。最大输出 128K。Astra 6.3 与 Sol 6.2 最大输入 922K。</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">价格或授权</th><td>Standard API 短上下文，每百万文本 token（US$）。顺序为输入／缓存读取／缓存写入（30 分钟）／输出。</td></tr>
    <tr><td>Astra 6.3 · $8/$0.40/$10/$40。</td></tr>
    <tr><td>Astra 6.3 Standard 长上下文（超过 272K 输入）· $16/$0.80/$20/$60。</td></tr>
    <tr><td>Sol 6.2 · $2/$0.10/$2.50/$10。</td></tr>
    <tr><td>Terra 6.1 · $1/$0.05/$1.25/$5。</td></tr>
    <tr><td>Luna · $0.10/$0.01/$0.125/$0.50。</td></tr>
    <tr><td>12 小时缓存写入 · Astra 6.3 短上下文 $20、长上下文 $40。Sol 6.2 $5、Terra 6.1 $2.50、Luna $0.25 为短上下文费率。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">适合做什么</th><td>Astra 6.3 适合复杂编程或研究。Sol 6.2 适合日常编程和 Agent 工作。</td></tr>
    <tr><td>Astra 6.3 可直接接收音频。要分析视频，通过 Responses API 调用视频理解工具。模型返回文本，工具费用另查。Standard 短上下文的音频每分钟按 1,200 个输入 token 计费。</td></tr>
    <tr><td>Terra 6.1 适合看图与操作界面。Luna 适合简单、重复任务。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">限制</th><td>Agent 要调用工具，先用 Responses API。Terra 6.1 的 Chat Completions 无法调用工具。Astra 6.3 与 Sol 6.2 的固定推理强度从 <code>low</code> 起。</td></tr>
    <tr><td>这四款模型超过 272K 输入时，整个请求改用长上下文费率。输入和缓存为 2 倍，输出为 1.5 倍。</td></tr>
    <tr><td>Batch 为 Standard 半价，Fast 为 2 倍，均按相同上下文长度计算。Astra 6.3 不支持 Flex 或 Ultrafast。Terra 6.1／Luna 有半价 Flex。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">官方来源</th><td><a href="https://developers.openai.com/api/docs/models/gpt-6.3-astra">GPT-6.3 Astra</a> · <a href="https://developers.openai.com/api/docs/models/gpt-6.2-sol">GPT-6.2 Sol</a></td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/models/gpt-6.1-terra">GPT-6.1 Terra</a> · <a href="https://developers.openai.com/api/docs/models/gpt-6-luna">GPT-6 Luna</a></td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/pricing">OpenAI API 价格</a> · <a href="https://openai.com/index/introducing-gpt-6-3-astra/">GPT-6.3 Astra 官方发布</a></td></tr>
  </tbody>
</table>

**需要更快，还是需要更多时间？**

- [Ultrafast](https://developers.openai.com/api/docs/guides/ultrafast-mode) 是加价提速的方案。GPT-6.2 Astra 和 GPT-6.2 Sol 支持，GPT-6.3 Astra 不支持。
- [持续推理（Persistent Reasoning）](https://developers.openai.com/api/docs/guides/persistent-reasoning) 是 Responses API 的测试功能，让 GPT-6.3 Astra 用更长时间处理同一件事，最长 24 小时。先设置工具权限和预算，约好什么时候停下来问你。

<small>Ultrafast / Persistent Reasoning · 2026-12-21 UTC</small>

**新闻上看到 GPT-Ada？** 它目前只给 [OpenAI Voyager](https://openai.com/index/voyager/) 计划的合作公司和研究单位使用。你现在还不用找它，照上面的表选就好。

<small>型号与价格核查 · 2027-01-01 UTC</small>

<small>核查日期 · 2026-12-19 UTC · Astra 6.3 API 与价格 · 其他 GPT 型号 2026-10-26／2026-11-19 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/gemini.svg" alt="" width="18" height="18" /> Gemini</strong></summary>

<a id="model-family-gemini" name="user-content-model-family-gemini"></a>

<table data-model-family="Gemini" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">当前推荐型号</th><td>Gemini Helium<br /><code>gemini-helium</code></td></tr>
    <tr><td>Gemini 4 Hydrogen<br /><code>gemini-4-hydrogen</code></td></tr>
    <tr><td>Gemini 4 Neon<br /><code>gemini-4-neon</code></td></tr>
    <tr><td>Gemini 4 Carbon<br /><code>gemini-4-carbon</code></td></tr>
    <tr><td>Gemini 3.8 Flash · <code>gemini-3.8-flash</code></td></tr>
    <tr><td>Gemini 3.5 Flash-Lite · <code>gemini-3.5-flash-lite</code></td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">状态</th><td>Helium 自 2026-12-18 正式开放。Google AI Studio 和 Gemini API 都有免费和付费方案。</td></tr>
    <tr><td>Hydrogen 已稳定发布（stable）。免费与付费方案都有，用量上限依项目和方案而定。</td></tr>
    <tr><td>Neon／Carbon：正式可用，无免费层。Carbon 自 2026-11-10 开放付费 API。</td></tr>
    <tr><td>Flash：正式可用。</td></tr>
    <tr><td>Gemini 4 Argon 已弃用。自 2026-12-15 起，旧项目调用 <code>gemini-4-argon</code> 会转到 Gemini 4 Carbon。费用按 Carbon 计算。新项目无法使用旧代号。 <a href="https://aistudio.google.com/docs/changelog#12-15-2026">官方迁移公告</a></td></tr>
    <tr><td>3.5 Flash-Lite 是稳定版，有免费和付费方案。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">Context</th><td>用 Gemini API 调用 Helium 时，输入和输出共用 1M token。每次回复默认最多输出 64K。Antigravity 里的 Helium 上下文上限为 512K token。</td></tr>
    <tr><td>Flash：1,048,576 context／65,536 最大输出。</td></tr>
    <tr><td>Carbon：输入与输出共用 1,048,576 token。默认同步输出上限 65,536。</td></tr>
    <tr><td>Neon：输入与输出共用 1,048,576 token。默认同步输出上限 65,536。</td></tr>
    <tr><td>Hydrogen：1,048,576 tokens 为输入、thinking 与输出共用的统一窗口。默认同步上限 65,536 含 thinking＋输出。Long decode 须提高 max_output_tokens。配合 background execution 或 client-side continuation。仍受共用窗口限制。</td></tr>
    <tr><td>3.5 Flash-Lite 最多输入 1,048,576 个词元，最多输出 65,536 个。</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">价格或授权</th><td>Helium Standard（美元／百万 token）输入 $1.50。输出 $7.50（含思考用量，thinking）。读取自动缓存 $0.075。</td></tr>
    <tr><td>Standard API，每百万 token（US$）。按各行标示读取价格。</td></tr>
    <tr><td>Hydrogen Standard：每百万 tokens 输入／输出（含 thinking）$1.50/$7.50。隐式缓存输入 $0.075。工具费另计。</td></tr>
    <tr><td>Neon：输入／缓存／输出 $3/$0.15/$15。</td></tr>
    <tr><td>Carbon：输入／缓存／输出 $4/$0.20/$20。上市优惠已在 2026-11-30 结束。</td></tr>
    <tr><td>Gemini 3.8 Flash 每百万 token 输入／输出 $1.50/$7.50。这是 2027-01-01 起的价格，和 Helium、Hydrogen 相同。</td></tr>
    <tr><td>Google 已公告，2027-01-12 起，Gemini 4 写入缓存的词元按基本输入价的 1.25 倍计费。每次请求都能选择关闭写入。</td></tr>
    <tr><td>3.5 Flash-Lite 每百万词元输入 US$0.30，缓存读取 US$0.03，输出 US$2.50。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">适合做什么</th><td>Helium 适合整理多份文档，或让几个助手同时处理不同的小任务。</td></tr>
    <tr><td>Hydrogen：多模态输入、文本输出。支持 function calling 与 structured outputs。作为 Agent 比较选项。官方动态／未实测参考。</td></tr>
    <tr><td>Carbon 适合长时间、多步骤的编程工作。</td></tr>
    <tr><td>Neon 适合较复杂的编程或分析，兼顾完成速度。</td></tr>
    <tr><td>Flash 用于多模态与 Agent 练习。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">限制</th><td>Helium 只支持自动缓存。Antigravity 各方案都能用 Helium，配额与 Gemini API 分开算。</td></tr>
    <tr><td>需要长输出时，先查型号是否支持 long decode 与 1M 共用窗口。</td></tr>
    <tr><td>Carbon／Neon 只支持自动缓存。输出费含推理 token，工具可能另计费。</td></tr>
    <tr><td>本章仍先用本地模型练习。</td></tr>
    <tr><td>Hydrogen 仅支持 implicit caching。不支持 explicit caching、Live API 或图片／音频生成。免费层内容可用于产品改进。Standard 付费层不使用，详见条款。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">官方来源</th><td><a href="https://aistudio.google.com/docs/changelog#12-18-2026">Helium</a> · <a href="https://aistudio.google.com/docs/latest-model">容量</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-helium">API 价格</a> · <a href="https://antigravity.google/docs/models/">Antigravity</a></td></tr>
    <tr><td><a href="https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash">Gemini 3.8 Flash</a> · <a href="https://ai.google.dev/gemini-api/docs/pricing">Gemini API 定价</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-carbon">Carbon 规格</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/">正式开放</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-neon">Neon 规格</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/">发布公告</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-hydrogen">Hydrogen specs</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-4-hydrogen">Hydrogen pricing</a> · <a href="https://aistudio.google.com/docs/whats-new-gemini-4-hydrogen">Hydrogen migration</a> · <a href="https://aistudio.google.com/docs/terms">Terms</a> · <a href="https://aistudio.google.com/docs/rate-limits">Rate limits</a> · <a href="https://aistudio.google.com/docs/long-decode">Long decode</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-helium">Helium 规格</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/caching#gemini-4-caching-pricing-changes">Gemini 4 缓存计费</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-3.5-flash-lite">Gemini 3.5 Flash-Lite</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-3.5-flash-lite">价格</a></td></tr>
  </tbody>
</table>

想让助手听你说话、直接用语音回答？先看 [Gemini Live 1](https://aistudio.google.com/docs/changelog#12-16-2026) (`gemini-live-1`) · [Live 1 价格](https://aistudio.google.com/docs/pricing#gemini-live-1)。已有程序仍可用 [Gemini 4 Live](https://aistudio.google.com/docs/models/gemini-4-live)。实时翻译另看 [Gemini 4 Live Translate](https://aistudio.google.com/docs/models/gemini-4-live-translate)。

想在助手还没说完时接话？[Gemini Live Duplex 1](https://aistudio.google.com/docs/models/gemini-live-duplex-1) (`gemini-live-duplex-1`, `v1beta`) 能边听边回答。连接期间会持续收音，别让它一直开着。付费版[按秒计费](https://aistudio.google.com/docs/pricing#gemini-live-duplex-1)，纯语音每分钟 US$0.09，含视频 US$0.105。后台推理和工具可能另收费。

<small>型号与价格核查 · 2027-01-01 UTC</small>

<small>核查日期 · Gemini 家族 2026-10-29 UTC · Hydrogen 2026-11-15 UTC · Neon／Carbon 2026-11-19 UTC · Gemini 4 Live 2026-12-03 UTC · Helium / Antigravity / Argon / Live 1 2026-12-19 UTC · 3.8 Flash 与 Gemini 4 缓存费率 2027-01-01 UTC</small>

<small>3.5 Flash-Lite / Live Duplex 1 · 2026-12-21 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/grok.png" alt="" width="18" height="18" /> Grok</strong></summary>

<a id="model-family-grok" name="user-content-model-family-grok"></a>

<table data-model-family="Grok" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">当前推荐型号</th><td>Grok 4.7（<code>grok-4.7</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>Grok 4.7 正式可用。下一代 Grok 5（<code>grok-5-beta</code>）还在测试，API 只开放给部分企业团队。一般账号看不到它，可以先用 Grok 4.7。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>500K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>Grok API：每百万 token 输入／cache hit／输出 US$2/$0.50/$6；提示达到 200K 后，整次请求改用 US$4/$1/$12</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>编程、工具调用与多步 Agent 任务</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>Grok Bot 是助手，Grok 4.7 是模型。美国区域端点另加 10%。服务器工具可能另计费。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://docs.grok.com/developers/models/grok-4.7">Grok 4.7 规格</a> · <a href="https://docs.grok.com/developers/models">型号列表</a> · <a href="https://docs.grok.com/developers/pricing">Grok API 价格</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2027-01-01 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/jev-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/jev.svg" alt="" width="18" height="18" /></picture> Jev（TypeSafe AI）</strong></summary>

<a id="model-family-jev" name="user-content-model-family-jev"></a>

<table data-model-family="Jev（TypeSafe AI）" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">当前推荐型号</th><td>TypeSafe direct 稳定版 · Jev 1.14 (<code>jev-1.14.0</code> / <code>jev-latest</code>)</td></tr>
    <tr><td>Preview · Jev 1.16 (<code>jev-1.16.0</code> / <code>jev-preview</code>)</td></tr>
    <tr><td>Cloudflare route · <code>typesafe/jev</code> (Jev 1.13)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>稳定版和 Preview 的代号会变。要重现同一个测试，请指定完整版本。<code>jev-1.16.0</code> 官方保证至少可以用到 2028-12-16。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>TypeSafe direct 每次请求 64K，单题含共用内容 32K。Cloudflare route 为 32K。</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>TypeSafe direct 的 Jev 1.14 和 1.16，每百万输入 token 都是 US$0.042，输出不计费。Cloudflare route 以该平台价格为准。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>例如把来信分成退货、换货或其他，再分给对应的人（routing）。也能照评分表（rubric）打分，标出需要人工复查的信（guardrail）。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>输出选项和概率，不能写自由文本。分数高也要检查权限。262K 长上下文与图片是实验功能（experimental），需要分别开启。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://docs.typesafe.ai/models">TypeSafe 模型规格</a> · <a href="https://docs.typesafe.ai/introduction">Jev 入门</a> · <a href="https://typesafe.ai/blog/introducing-system-one-models-and-jev">Early access 公告</a> · <a href="https://developers.cloudflare.com/ai/models/typesafe/jev/">Cloudflare route</a> · <a href="https://docs.typesafe.ai/images">图片限制</a></td></tr>
  </tbody>
</table>

**类型化决策模型（Typed Decision Model）** 适合有固定选项的问题。例如，这封信该交给哪个组？Jev 可以选一个答案（Choice）、打分（Score），或估计一句话成立的概率（Noul）。没把握时交给人确认。

<small>核查日期 · 2027-01-01 UTC</small>

</details>

<h3 id="model-access-both">同一家族两种都有</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/qwen.svg" alt="" width="18" height="18" /> Qwen</strong></summary>

<a id="model-family-qwen" name="user-content-model-family-qwen"></a>

<table data-model-family="Qwen" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">当前推荐型号</th><td>Qwen4-Max（<code>qwen4-max</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>Alibaba Cloud Model Studio 正式提供的托管 API</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M tokens</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>API 按地区和部署范围定价。以美国弗吉尼亚区的 Virginia 部署为例。标准调用每百万 token 的输入价为 USD 1.50，输出价为 USD 4.50。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>支持文本、图片或视频输入，返回文本；适合试做需要工具调用或结构化输出的工作流。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>这里介绍的是托管 API，不是开放权重，也不替换本地练习的型号。自部署时另查开放权重版本的授权和硬件要求；使用云端服务前确认区域、端点和价格。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://www.alibabacloud.com/help/en/model-studio/qwen4-max">Qwen4-Max · Alibaba Cloud Model Studio</a> · <a href="https://huggingface.co/Qwen/Qwen3-4B">Qwen3-4B 官方模型卡</a></td></tr>
  </tbody>
</table>

<p class="model-release-note"><code>qwen4-max-preview</code> 已于 2026-11-25 退役。旧 ID 转到 <code>qwen4-max</code>。按正式价格计费。 <a href="https://help.aliyun.com/en/model-studio/newly-released-models">Alibaba Cloud Model Studio</a></p>

<p class="model-release-note">2026-12-30 推出语音和图片型号。录音转文字用 <code>qwen-audio-4-asr</code>，把文字念出来用 <code>qwen-audio-4-tts</code>。想边听边说，可以用 <code>qwen-audio-4-live</code>。要生成或修改图片，可以用 <code>qwen-image-3.5</code>。<a href="https://www.alibabacloud.com/help/en/model-studio/newly-released-models">官方新型号清单</a></p>

<small>型号与价格核查 · 2027-01-01 UTC</small>

<small>核查日期 · 2026-11-30 UTC · 官方文档，未实测 API</small>

<p class="model-release-note">要自行部署可另看 <a href="https://huggingface.co/Qwen/Qwen4-35B-A3B">Qwen4-35B-A3B</a>。权重采用 Apache 2.0。<a href="https://ollama.com/library/qwen4">Ollama</a> 常用版本约 36–37 GB，这是下载大小，实际需要多少内存还要看设置。</p>

<small>Qwen4-35B-A3B 权重与下载大小 · 2026-12-11 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/deepseek.svg" alt="" width="18" height="18" /> DeepSeek</strong></summary>

<a id="model-family-deepseek" name="user-content-model-family-deepseek"></a>

<table data-model-family="DeepSeek" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">当前推荐型号</th><td>V4.1 Flash 1214（<code>deepseek-flash</code>）</td></tr>
    <tr><td>V4 Pro 0813（<code>deepseek-v4-pro</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>两者 API 正式可用；Flash 1214 另有开放权重。旧 V4 Flash 已退役。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M context／384K 最大输出</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td><p>每百万 token 的美元价格（US$），按高峰／非高峰列出。</p><p>Flash 未命中缓存输入 US$0.30/$0.15、输出 US$1.20/$0.60、缓存命中输入 US$0.006/$0.003。</p><p>Pro 未命中缓存输入 US$1.32/$0.66、输出 US$3.96/$1.98、缓存命中输入 US$0.044/$0.022。</p><p>Flash 1214 开放权重为 MIT；自托管硬件与执行费另计。</p></td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>推理、编程与大量 token 任务</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td><p>旧 <code>deepseek-v4-flash</code> 仍导向 Flash 1214。旧 <code>deepseek-v4-flash-vision-exp</code> 同样导向新版。旧名可用，不代表旧模型仍在服务。</p><p>高峰：周一至五 UTC 01:00–04:00、06:00–10:00。中国公众假期不算高峰；其余时间为非高峰。</p><p>Flash 1214 权重是大型模型，一般笔记本不建议先试它。</p></td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://api-docs.deepseek.com/quick_start/pricing/">DeepSeek 模型与价格</a> · <a href="https://api-docs.deepseek.com/updates/">更新记录</a> · <a href="https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214">Flash 1214 官方权重</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2026-12-20 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/kimi-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/kimi.svg" alt="" width="18" height="18" /></picture> Kimi</strong></summary>

<a id="model-family-kimi" name="user-content-model-family-kimi"></a>

<table data-model-family="Kimi" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">当前推荐型号</th><td>Kimi K3.1 Pro（<code>kimi-k3.1-pro</code>）</td></tr>
    <tr><td>Kimi K3.1 Pro Highspeed（<code>kimi-k3.1-pro-highspeed</code>）</td></tr>
    <tr><td>Kimi K3.2 Flash（<code>kimi-k3.2-flash</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>三款的 API 都正式可用。首次充值至少 US$1 后解锁。K3.1 Pro 另有<a href="https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/main">官方权重分片</a>，采用自定义 <code>kimi-k3.1-pro</code> 许可证。硬件需求高，不适合入门本地练习。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1,048,576 token。</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">价格或授权</th><td>国际 API，每百万 token，US$ 输入／cache 读／cache 写（5 分钟）／输出；未含税。</td></tr>
    <tr><td>Pro $2/$0.20/$2/$10。</td></tr>
    <tr><td>Highspeed $4/$0.20/$4/$20。</td></tr>
    <tr><td>K3.2 Flash $0.30/$0.006/$0.30/$1.20。</td></tr>
    <tr><td>重复前缀自动缓存；1 小时保留另有写入费率。API 按量计费，不等于 Kimi 会员或 Kimi Code 订阅。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>比较难的编程和规划，可以用 K3.1 Pro。整理文档、挑出数据这类常做的小事，可以先试便宜的 K3.2 Flash。K3.1 Pro 和 K3.2 Flash 都能看图片和视频。先用自己的任务测试，不把供应商分数当成成果保证。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">限制</th><td>固定开启思考。<code>reasoning_effort</code> 可选 <code>low</code>／<code>high</code>／<code>max</code>，默认 <code>max</code>。K3.2 Flash 另有 <code>medium</code> 和 <code>xhigh</code>，官方建议日常任务先用 <code>high</code>。工具对话须保留完整 assistant 消息。</td></tr>
    <tr><td>官方提醒，把 K3.2 Flash 当 Agent 用时，它偶尔会去看指定范围以外的文件。建议先限制它能打开的文件夹。</td></tr>
    <tr><td>K2.5 已经停用。K2.6 和 K2.7 Code（含高速版），官方预计 2026 年 12 月底停用，现在可能已经不能用。新项目建议从 K3.1 Pro 或 K3.2 Flash 开始。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart">K3.1 Pro 指南</a> · <a href="https://platform.kimi.ai/docs/models">型号与迁移</a> · <a href="https://platform.kimi.ai/">国际 API 价格</a> · <a href="https://platform.kimi.ai/docs/pricing/chat">计费说明</a> · <a href="https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart">K3.2 Flash</a> · <a href="https://platform.kimi.ai/docs/guide/context-caching">缓存计费</a></td></tr>
  </tbody>
</table>

<p class="model-release-note">阿里云 Model Studio 另提供低延迟托管选项 <code>kimi-k3.1-pro-prime</code>，不是 Moonshot 直连的 API 型号，也不是另一套权重。 <a href="https://help.aliyun.com/en/model-studio/newly-released-models">Alibaba Cloud Model Studio</a></p>

<small>核查日期 · 2027-01-01 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/minimax.svg" alt="" width="18" height="18" /> MiniMax</strong></summary>

<a id="model-family-minimax" name="user-content-model-family-minimax"></a>

<table data-model-family="MiniMax" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">当前推荐型号</th><td>MiniMax M4 (<code>MiniMax-M4</code>)</td></tr>
    <tr><td>M4 Highspeed (<code>MiniMax-M4-Highspeed</code>)</td></tr>
    <tr><td>MiniMax M3.1 Flash (<code>MiniMax-M3.1-Flash</code>)</td></tr>
    <tr><td>MiniMax M3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>M4、M4 Highspeed 和 M3.1 Flash 可通过 API 使用。M3.1 Flash 和 M3 有可下载权重。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>M4 / M4 Highspeed / M3.1 Flash · 1M tokens</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">价格或授权</th><td>每百万 token，依序是输入、缓存读取和输出。</td></tr>
    <tr><td>M4 · US$0.80/$0.05/$3.10</td></tr>
    <tr><td>M4 Highspeed · US$1.60/$0.10/$6.20</td></tr>
    <tr><td>M3.1 Flash · US$0.15/$0.015/$0.60</td></tr>
    <tr><td>M3.1 Flash 和 M3 权重 · MiniMax Community License。M3.1 Flash 的权重非商用可免费使用。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>M4：多步编程或视觉任务。M3.1 Flash：反复处理简单的文本、图片或视频任务。想自行部署时，拿 M3.1 Flash 和 M3 比较</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>Highspeed 采按量计费。美国合作伙伴代管另有费率。自行部署前先读权重授权，商业使用另有条件。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">官方来源</th><td><a href="https://platform.minimax.io/docs/pricing/overview">MiniMax API</a> · <a href="https://www.minimax.io/blog/m4">MiniMax M4</a> · <a href="https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash">M3.1 Flash</a> · <a href="https://huggingface.co/MiniMaxAI/MiniMax-M3">MiniMax M3</a></td></tr>
    <tr><td><a href="https://platform.minimax.io/docs/api-reference/text-openai-api">支持型号与上下文</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2026-12-26 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/muse.webp" alt="" width="18" height="18" /> Muse</strong></summary>

<a id="model-family-muse" name="user-content-model-family-muse"></a>

<table data-model-family="Muse" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">当前推荐型号</th><td>Muse Wonder 1.0 · <code>muse-wonder-1.0</code></td></tr>
    <tr><td>Muse Spark 1.3 · <code>muse-spark-1.3</code></td></tr>
    <tr><td>Muse Ember 1.1 · <code>muse-ember-1.1</code></td></tr>
    <tr><td>Muse Glimmer 1.5 (30B) · Muse Spark Open (816B)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">状态</th><td>Meta Model API 提供 Wonder（Preview）、Spark 和 Ember。</td></tr>
    <tr><td>Glimmer 和 Spark Open 都能下载后自行部署。Spark Open 也能通过第三方提供的 API 使用。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Wonder / Spark 1.3 / Ember / Glimmer 1.5 / Spark Open · 1,048,576 tokens</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">价格或授权</th><td>Standard 每百万 token，依序是输入、缓存读取和输出。</td></tr>
    <tr><td>Wonder · US$4/$0.20/$20</td></tr>
    <tr><td>Spark · US$1.25/$0.15/$4.25</td></tr>
    <tr><td>Ember · US$0.07/$0.002/$0.35</td></tr>
    <tr><td>Glimmer · Apache 2.0<br />Spark Open · Muse Model License</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">适合做什么</th><td>跨文件修改代码可以试 Wonder，多步骤查资料可以试 Spark。只想从邮件里提取字段，先试 Ember。</td></tr>
    <tr><td>要自己部署又需要读视频，可以看 Glimmer 1.5。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">限制</th><td>旧版 <code>muse-spark-1.3-contributor</code> 已于 2026-12-16 停用。请改用 <code>muse-spark-1.3</code>，按 Standard 费率计算。</td></tr>
    <tr><td>Meta Muse 是个人助手。表中的 Wonder、Spark 和 Ember 是模型。Wonder Full 仅限部分 Muse Code 订阅使用，调高 API 推理强度也无法启用。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">官方来源</th><td><a href="https://dev.meta.ai/docs/models">Meta Model API 模型</a> · <a href="https://dev.meta.ai/docs/pricing-rate-limits">价格与数据方案</a> · <a href="https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B">Glimmer 1.5 权重</a></td></tr>
    <tr><td><a href="https://dev.meta.ai/docs/muse-ember">Muse Ember</a></td></tr>
    <tr><td><a href="https://dev.meta.ai/help/policies-and-privacy/contributor-tier">旧方案停用</a> · <a href="https://dev.meta.ai/docs/muse-glimmer">Glimmer 1.5</a> · <a href="https://dev.meta.ai/docs/muse-spark-open">Spark Open</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2026-12-21 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/mistral.svg" alt="" width="18" height="18" /> Mistral</strong></summary>

<a id="model-family-mistral" name="user-content-model-family-mistral"></a>

<table data-model-family="Mistral" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">当前推荐型号</th><td>Mistral 5 Nano · <code>mistral-5-nano</code></td></tr>
    <tr><td>Mistral 5 Flash · <code>mistral-5-flash</code></td></tr>
    <tr><td>Mistral Large 4（<code>mistral-large-4-0</code>）</td></tr>
    <tr><td>Small 4（<code>mistral-small-4-0-26-03</code>）</td></tr>
    <tr><td>Ministral 3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">状态</th><td>5 Nano 和 5 Flash 的 API 是公开预览版（Preview），权重可下载。</td></tr>
    <tr><td>Large 4 可通过 Mistral API 使用。权重已于 2026-10-29 发布。Small 4 正式可用。</td></tr>
    <tr><td>Large 3 和 Medium 3.5（<code>mistral-medium-3-5-26-04</code>）已弃用（2026-10-31）。新项目建议用 Large 4。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Context</th><td>5 Nano 和 5 Flash 共用同一规格。上下文 1M，最多输出 256K。</td></tr>
    <tr><td>Large 4：1M。Medium 3.5／Small 4：256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">价格或授权</th><td>每百万 token，依序是输入、缓存读取和输出。两款权重都采用 Mistral 5 Ecosystem Open-Weight License。</td></tr>
    <tr><td>5 Nano · US$0.105/$0.0125/$0.30</td></tr>
    <tr><td>5 Flash · US$0.21/$0.025/$0.60</td></tr>
    <tr><td>每百万 token，US$。Large 4 输入／cache／输出：US$0.70/$0.07/$2.10；权重采用 Mistral Ecosystem Open-Weight License。Medium 3.5 权重采用 Modified MIT。Small 4：$0.15/$0.60，Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">适合做什么</th><td>大量短任务先试 5 Nano，写程序或连续调用工具可试 5 Flash。</td></tr>
    <tr><td>比较推理、视觉、程序与工具使用。想自部署时，先选已有权重和授权的型号</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>Large 4 是开放权重，不代表完全开源；经营 Model-as-a-Service 业务的商业使用须另取得授权。自部署须先评估内存与推理环境，不是普通笔记本电脑入门模型。不要把整个家族都当成 Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">官方来源</th><td><a href="https://docs.mistral.ai/models/mistral-large-4">Large 4 规格与价格</a> · <a href="https://mistral.ai/news/mistral-large-4-oss/">权重发布与授权说明</a> · <a href="https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B">官方模型卡</a></td></tr>
    <tr><td><a href="https://docs.mistral.ai/resources/release-notes">发布状态</a> · <a href="https://docs.mistral.ai/models/mistral-large-3-25-12">Large 3</a> · <a href="https://docs.mistral.ai/models/mistral-medium-3-5-26-04">Medium 3.5</a> · <a href="https://docs.mistral.ai/models/mistral-small-4-0-26-03">Small 4</a></td></tr>
    <tr><td><a href="https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview">Mistral 5 Nano / Flash</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2026-12-26 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/hunyuan.svg" alt="" width="18" height="18" /> Hunyuan</strong></summary>

<a id="model-family-hunyuan" name="user-content-model-family-hunyuan"></a>

<table data-model-family="Hunyuan" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">当前推荐型号</th><td>Hy4 · <code>hy4</code></td></tr>
    <tr><td>Hy4.1 Flash · <code>hy4-flash</code></td></tr>
    <tr><td>Hy3 · <code>hy3</code></td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">状态</th><td>Hy4、Hy4.1 Flash 和 Hy3 可通过腾讯 TokenHub 使用。</td></tr>
    <tr><td>Hy4.1 Flash 可以读文字和图片。想在自己的设备上运行，也可以下载 2026-12-22 发布的权重。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Context</th><td>Hy4 / Hy4.1 Flash · 1M（输入 960K，输出 64K）</td></tr>
    <tr><td>Hy3 · 256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">价格或授权</th><td>广州区目录价，每百万 token 人民币（CNY）。依序是输入、缓存命中和输出。</td></tr>
    <tr><td>Hy4 · 6/0.30/18</td></tr>
    <tr><td>只有 Hy4 享 50% 折扣。官方已延长到 2027-03-31 23:59:59（北京时间），之后恢复目录价。</td></tr>
    <tr><td>Hy4.1 Flash · 0.50/0.02/2</td></tr>
    <tr><td>Hy3 · 1/0.25/4</td></tr>
    <tr><td>Hy4.1 Flash 权重 · Tencent Hy License 1.0</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>从图片提取字段时，用同一张图比较 Hy4 和 Hy4.1 Flash 的结果。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">限制</th><td>旧版 <code>hy4-preview</code> 已于 2026-12-07 下线，<code>hy3-preview</code> 已于 2026-08-31 下线。</td></tr>
    <tr><td>Hy4.1 Flash 有 220B 参数，一般笔记本跑不动。商用前先读授权。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://cloud.tencent.com/document/product/1823/130051">TokenHub 模型列表</a> · <a href="https://cloud.tencent.com/document/product/1823/130055">TokenHub 定价</a> · <a href="https://cloud.tencent.com/announce/detail/2391">Hy3 迁移公告</a> · <a href="https://huggingface.co/tencent/Hy4.1-flash">Hy4.1 Flash 官方模型卡</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2026-12-20 UTC · Hy4.1 Flash 模型卡 2026-12-26 UTC · TokenHub API 2027-01-01 UTC · Hy3 单价 2026-12-28 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/glm.svg" alt="" width="18" height="18" /> GLM</strong></summary>

<a id="model-family-glm" name="user-content-model-family-glm"></a>

<table data-model-family="GLM" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">当前推荐型号</th><td>GLM-5.4 (<code>glm-5.4</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>Z.ai Model API 可用。权重也能下载。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M token，输出上限 128K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>API：输入／cache hit／输出分别为 US$1.40／$0.26／$4.40，每百万 tokens</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>可以读取文本、图片、视频和文件，用文字回答。适合看着界面写代码，或分几步使用工具。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>推理始终开启。权重采用 GLM-5.4 License，可以商用，大型的模型托管公司另有条件。权重很大，一般笔记本跑不动。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://docs.z.ai/guides/llm/glm-5.4">GLM-5.4</a> · <a href="https://docs.z.ai/guides/overview/pricing">Z.ai API</a> · <a href="https://huggingface.co/zai-org/GLM-5.4">GLM-5.4 权重</a> · <a href="https://huggingface.co/zai-org/GLM-5.3">GLM-5.3 权重</a></td></tr>
  </tbody>
</table>

<p class="model-release-note">也可用 <a href="https://mistral.ai/news/glm-5-4/">Mistral Cloud</a> 的托管 API。Claude Code 的 Coding Plan 可用 <code>glm-5.4[1m]</code>，用量与 Model API 分开。 <a href="https://zcode.z.ai/en/docs/qa">ZCode FAQ</a></p>

<small>核查日期 · 2026-12-26 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/mimo-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/mimo.svg" alt="" width="18" height="18" /></picture> MiMo</strong></summary>

<a id="model-family-mimo" name="user-content-model-family-mimo"></a>

<table data-model-family="MiMo" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">当前推荐型号</th><td>MiMo V2.6 Pro（<code>mimo-v2.6-pro</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>正式可用 API</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M context／128K 最大输出</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>Xiaomi API：每百万 token 输入／cache hit／输出 US$0.435/$0.0036/$0.87；官方另列 CNY 3/0.025/6</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>长任务、工具调用与多模态输入的 Agent</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>要确认账号可用地区、配额与实际账单；不要把供应商自述 benchmark 当跨模型排名</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://mimo.mi.com/models/en-US/mimo-v2.6-pro">MiMo V2.6 Pro 规格与价格</a> · <a href="https://mimo.mi.com/docs/en-US/api/model/list-models">MiMo API 模型列表</a> · <a href="https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL">MiMo-V2.6-Pro-RL（可下载权重）</a></td></tr>
  </tbody>
</table>

</details>

<h3 id="model-access-archive">历史资料</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/yi-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/yi.svg" alt="" width="18" height="18" /></picture> Yi</strong></summary>

<a id="model-family-yi" name="user-content-model-family-yi"></a>

<table data-model-family="Yi" align="center">
  <thead><tr><th scope="col">项目</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">当前推荐型号</th><td>Yi-34B／Yi-9B 及 200K 变体</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>冻结／历史</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>200K（部分旧型号）</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>Yi 的代码和权重采用 Apache 2.0 许可。现行 API 价格未能核实。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>重现已有 Yi 实验、自部署历史基线</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>官方 repo 未证明目前仍在维护或有 frontier 后继型号；新项目先选现行型号</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://github.com/01-ai/Yi">01.AI Yi repository</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2026-12-21 UTC</small>

</details>

**选读 · 让程序在几个答案中做选择**

<!-- decision-electives:start -->
- **Decisions API（判断接口，正式可用）**：让 `gpt-6-luna` 从固定答案中分类、评分或估计概率。每次请求最多 400 个问题，不会自己执行工具。一般未命中缓存输入为 US$0.10／百万 token，不收输出 token 费。缓存、长上下文与区域加价另查[官方指南](https://developers.openai.com/api/docs/guides/decisions)；这不是一般文字生成的价格。
- **Clef（可自架的决策模型）**：把文字、图片与固定选项交给它，取回各答案的概率，不用它写文章。Cloudflare 的 27B 权重采用 Apache-2.0；它不是 Jev 的型号，也不是聊天模型。[官方模型卡](https://huggingface.co/Cloudflare/clef)的实测环境使用 H200，不能据此保证一般笔记本可跑。这里只提供选读，没有在本地实测。
- **Gemini Decision 2（也能看图片、视频和声音）**：一样从固定答案里选，返回概率，不写文章。型号是 `gemini-decision-2`，一次最多问 1,000 题。有免费层。付费时每百万输入 token US$0.10，没有输出费。[官方说明](https://aistudio.google.com/docs/decisions-api)

这些分数都不是行动许可。先用自己的案例检查错误，再由程序检查权限；不确定或高风险时交给人。
<!-- decision-electives:end -->

<small>Decisions 与 Clef 选读核查 · 2026-10-23 UTC · Gemini Decision 2 · 2026-12-26 UTC</small>

<small>模型表核查 · 2026-12-20 UTC</small>

</details>

<details markdown="1">
<summary>想自己比较模型？看这几个评测网站</summary>

[Artificial Analysis](https://artificialanalysis.ai/)、[Arena AI](https://arena.ai/leaderboard/chat/text)、[LLM Leaderboard](https://llmleaderboard.com/)、[Hugging Face Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard) 和 [SuperCLUE](https://www.superclueai.com/) 可作为个人任务的评测工具。它们不是供应商官方规格，也不能取代用自己的数据、提示和延迟进行测试。

</details>

<a id="自我检查"></a>

## ✅ 自我检查

- [ ] 为什么加上“今天会下雨”，下一句就更容易提到伞？
- [ ] 我能用一个例子说明词元、上下文和上下文窗口的差别。
- [ ] 我知道为什么温度调低了，还是得查休馆日。
- [ ] 我能说出自己适合用本地还是云端模型的理由。

**如果也试了程序，再看看这两项。**

- [ ] 我能从 `usage` 找出输入和输出各用了多少词元。
- [ ] 我能估算一次云端费用，说出什么情况下我会选本地。

> ✅ 到 [Stage 2 练习写提示词](02-prompt-engineering.zh-Hans.md)，试着把“不要太赶”改成可以直接核对的行程要求。
