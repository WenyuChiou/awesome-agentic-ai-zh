# Stage 1 — 认识语言模型

<a id="stage-1--llm-基础llm-basics" name="user-content-stage-1--llm-基础llm-basics"></a>

> [繁體中文](./01-llm-basics.md) | [English](./01-llm-basics.en.md) | **简体中文**

小安、小美和小文想开会，群里只有两个人回复。能确定三个人什么时候都有空吗？

你把消息发给 ChatGPT、Claude 或 Gemini 时，背后的**大型语言模型**会读取文字，再一小段一小段写出回答。它的英文全名是 **Large Language Model（LLM）**。

<!-- freshness: canonical=stages/01-llm-basics.md; verified_on=2026-12-20; scope=models,pricing,availability,deprecations,model-lifecycle; max_age_days=90 -->

## 📌 学习目标

- 用自己的话说出语言模型怎么生成回答。
- 对照原文，检查 AI 的回答有没有依据。
- 说明模型一次能读多少文字，以及同一个问题为什么可能有不同的答案。
- 分清何时看消息就够了，何时要请能用工具的助手（**AI Agent**）查日历。
- 按需选择合适的模型。

<a id="语言模型怎样回答" name="user-content-语言模型怎样回答"></a>

## 动手试一试

打开你常用的 AI 助手，粘贴这段话。

```text
小安、小美和小文想开会。

小安：我周二下午有空。
小美：周二下午、周三上午都行。

三个人什么时候都有空？
```

- **如果它说还要问小文**，就直接补上小文的消息。
- **如果它说三个人周二下午都有空**，先追问一句，看看它能不能找到原文。

```text
请对照我刚发的消息。
哪一句提到小文有空？
```

接着，在**同一个对话**里粘贴小文的消息。

```text
小文：我周二下午也有空。

现在能确定开会时间了吗？
```

### 同样是“周二下午”，有什么区别？

| 对照消息 | 小文回复前 | 小文回复后 |
|---|---|---|
| 谁说周二下午有空？ | 小安、小美 | 小安、小美、小文 |
| 能约在周二下午吗？ | 可以先问小文 | 三个人都有空 |

小文回复前，周二下午只是个提议。等他也说有空，才确定三个人都能来。

### 模型回答时，能参考哪些信息？

模型回答时能参考的信息叫作**上下文（Context）**，比如这三条消息。

## 三个核心词

### 1. **Token（词元）**

“周二下午”四个字，算四个词元吗？

不一定。**分词工具（Tokenizer）** 把文字分成小段，每段就是一个词元。分法因模型而异。模型逐个词元作答。练习 2 会教你查提问和回答的词元数。

### 2. **Context Window（上下文窗口）**

一个月的消息放得下吗？

上下文窗口的大小决定模型一次能处理多少词元。指令、消息和回答共用空间。只发相关消息，给回答留点空间。回答另有长度上限。

### 3. **Temperature（温度）**

同一题，为什么说法会变？

温度影响模型怎么选下一个词元。调低时，模型更常选它认为最可能的写法。调高时，其他说法更容易出现。

复制这段话，开两个新对话各粘贴一次。

```text
小安：周二下午有空。
小美：周二下午或周三上午都行。
小文：周二下午也可以。

三个人什么时候都有空？
请用一句话回答。
还不确定的话，请帮我写句话，
问还没确认时间的人。
```

两次都应该答“周二下午”。温度相同，说法也可能不同。

小文回复前，温度再低也不能确定他有空。

模型怎么学会选下一个词元？

<a id="模型如何从数据走到-agent" name="user-content-模型如何从数据走到-agent"></a>

## 模型怎样学会？

刚才模型回答“周二下午”。它早就知道大家的日程，还是看了留言才知道？

### “我周二下午有……”怎么接？

接“空”很自然，接“课”也说得通。

假设原文是“我周二下午有空”。训练时，模型先看前面的文字，试着预测下一个词元。

训练程序把预测和原文比一比，再调整影响预测的数值。这些数值叫 **权重**。

用大量文字反复练习，叫做 **Pre-training（预训练）**。练出来的 **Base Model（基础模型）** 已经能接着写下去。

<!-- model-view:1-3 -->

### 会接话，就能回答你的问题吗？

你贴了三个人的留言，问“三个人什么时候都有空？请用一句话回答。”下面哪种回答有帮助？

| 模型怎样回答 | 例子 |
| :--- | :--- |
| 接着写对话 | 小美说“那要约几点？” |
| 回答你的问题 | 三个人周二下午都有空。 |

开发者可以示范怎样回答，也可以让模型从反馈中学习。这是 **Post-training（后训练）** 的一个例子。专门训练过如何按指令回答的模型，叫做 **Instruct Model（指令模型）**。

拿特定例子继续调整模型的权重，叫做 **Fine-tuning（微调）**。后训练时就可以这样做。

<!-- model-view:4-5 -->

### 那“周二下午”这个答案从哪里来？

模型在训练时学会了怎么读留言、按要求回答。 **这三个人哪天有空，要看你这次贴的留言。**

用训练好的模型读取这次的内容、生成回答，叫做 **Inference（推理）**。这时模型的权重通常不会改变。

<!-- model-view:6 -->

### 如果小文改口了呢？

小文说他周二有课。开个新对话，粘贴这段。

```text
小安：周二下午有空。
小美：周二下午或周三上午都行。
小文：周二下午有课，周三上午有空。

三个人什么时候都有空？
请用一句话回答。
还不确定的话，请帮我写句话，
问还没确认时间的人。
```

**先看 AI 有没有直接约周三。** 小美和小文周三上午都有空。小安只提到周二，还得问问他。

> 小安，你周三上午也有空吗？

你只换了一条留言，答案就变了。模型不用重新训练。

### 怎么教模型先问清楚？

如果模型总是太早敲定时间，开发者可以怎么教？看总图第 4 格下方的三种做法。

- **示范怎么答。** 用“先问小安周三上午有没有空”当例子，让模型照着学。这叫 **监督微调**，英文是 Supervised Fine-Tuning（SFT）。
- **比较两个答案。** 标出“先问小安”比“直接约周三”更好。直接用这种偏好调整模型，叫 **直接偏好优化**，英文是 Direct Preference Optimization（DPO）。
- **让模型试答，再给分。** 模型根据奖励学习，叫 **强化学习**，英文是 Reinforcement Learning（RL）。如果奖励来自人的评价，就用到了 **人类反馈强化学习**，英文是 Reinforcement Learning from Human Feedback（RLHF）。

对照总图，第 1–5 格说明模型怎么学，第 6 格是它读留言作答的时候。

数据 → Pre-training → Base Model → Post-training → Instruct Model

想深入了解，请看[模型训练与调整选修指南](../resources/model-training-guide.zh-Hans.md)。

<details markdown="1" class="model-training-options">
<summary>选读｜还有哪些调整模型的方法？</summary>

- 让模型试答同一题好几次，再比较这些答案，是 **群组相对策略优化** 的做法之一，英文是 Group Relative Policy Optimization（GRPO）。
- **参数高效微调**，英文是 Parameter-Efficient Fine-Tuning（PEFT），只调整少量参数。例如 **低秩适配**，英文是 Low-Rank Adaptation（LoRA），可以只训练额外加上的小矩阵。
- 让小模型跟着另一个模型学习，可以用 **蒸馏（Distillation）**。想用更少的比特表示数值，可以用 **量化（Quantization）**。

</details>

## Agent 怎样帮我做事？

小美和小文周三上午都有空，小安只说周二下午可以。等他回复的时候，你能先做什么？

如果小安和你共享了日历，你可以先找个他没安排的时间段，再问他方不方便。

这件事也可以请 **AI Agent（AI 助手）** 帮忙。你告诉它想做什么，它会根据手头的信息决定下一步。需要查日历时，它可以用工具帮你查。

**助手怎么知道要查谁？**

- **Model（模型）** 读了留言，发现小安只说周二下午有空，于是提出要查他周三上午的日历。
- **Harness（执行架构）** 是让模型使用工具的一套程序。它先确认日历是否已连接、能不能查。有权限才查空闲时间，把结果交回模型。没有权限，就停止查询。

这就是 **Model + Harness** 的分工。就算查不到日历，助手还是能帮你写句话问小安。

**日历上有空，就能直接约吗？**

把下面这段发给你常用的 AI。查询结果已经写在里面，这次练习看完信息后，怎么问小安。

```text
请只用下面的模拟数据，
不要连接日历或其他工具。

小美和小文周三上午都有空。
小安还没说周三有没有空。
小安的日历显示，
周三上午 10 点到 11 点没有安排。

帮我写一句话，
问小安这个时间方不方便。
只要草稿。
不要发消息或创建会议。
```

> 小安，周三上午 10 点到 11 点方便开会吗？

日历上没安排，小安也不一定方便。先等他点头，再决定要不要约。

**执行前先确认权限。** 你只请助手写草稿，它就该停在这里。要发邀请，还得另外问过你。

**看看图的右边，刚才用到了什么？**

你用一句话交代任务，这句话就是 **Prompt（提示词）**。查询空闲时间这样的动作，助手可以通过 **Tools（工具）** 来完成。

有些助手能用 **Memory（记忆）** 保存“你喜欢早上开会”这类信息。要是你问“公司规定要提前几天通知大家？”，助手可以先找出规定，再根据内容回答。这叫 **RAG（Retrieval-Augmented Generation，检索增强生成）**。

![从数据、预训练、后训练到推理。右侧列出 Agent 系统可搭配的提示词、RAG、记忆、工具与执行架构。](../resources/diagrams/model-lifecycle-to-agent.zh-Hans.png)

左边是模型怎么学、怎么回答。右边是助手能搭配的工具和功能。查一次日历，通常不会改变模型的权重。

想看程序怎么接上工具？[到 Stage 3 试试看查天气](./03-tool-use-and-hello-agent.zh-Hans.md)。

<a id="常见的-ai-agent-有哪些" name="user-content-常见的-ai-agent-有哪些"></a>

### Agent 可以帮你做哪些事？

帮你约时间，是个人助理的用法。换个任务，同一个助手也能帮上别的忙。

<div class="reader-route-table" role="region" tabindex="0" aria-label="四种常见的 Agent 用途" markdown="1">

| 常见用途 | 你可以怎么请它帮忙？ |
| :--- | :--- |
| **个人 Agent（Personal Agent）** | 找个大家都有空的时段。先给我看草稿，等我同意再发。 |
| **编程 Agent（Coding Agent）** | 帮我修好这个错误，再跑一次测试。 |
| **研究 Agent（Research Agent）** | 帮我查几份资料，比对说法，附上原文链接。 |
| **业务流程 Agent（Business Workflow Agent）** | 把客服问题分给负责的团队。拿不准的先交给同事看。 |

</div>

## 第一次练习怎样开始？

**只想用现成的助手？** 如果你已经能看出小安还没答应，就可以直接去 [Stage 2 练习怎么问](02-prompt-engineering.zh-Hans.md)。想按自己的节奏学，也可以[请助手制订学习计划](../resources/study-plan.zh-Hans.md)。

**想让自己的程序也能问模型吗？** 程序通过 **API（Application Programming Interface，应用程序编程接口）** 发送问题，再接收模型的回答。选一条路试试看。

- 想在自己的电脑上运行，从[练习 1 · 本地 Ollama](#user-content-practice-1-local) 开始。不用付模型 API 费用。
- 已经有 Anthropic 的 API 密钥，可以试[练习 1 · 云端 Anthropic](#user-content-practice-1-cloud)。先看费率再运行。

第一次先看有没有收到回答。想换模型时，再来[查模型规格](#user-content-model-reference)。

## 🚪 进入条件

用本地 Ollama 不需要云端密钥。第一次运行 Python，可以先试 [Stage 0 的小工具](00-foundations.zh-Hans.md#first-local-exercise)。

<details markdown="1">
<summary>想知道要装什么、要花多少时间和钱？</summary>

程序练习约需 5–8 小时，可以分一周做完。按你选的那条路线准备就好。

- **Path A（本地）** 安装 [Ollama](https://ollama.com)，运行 `pip install openai` 和 `ollama pull gemma4:e4b`。如果电脑内存不够，可以试 `gemma4:e2b`，程序里的型号也要一起换。
- **Path B（云端）** 运行 `pip install anthropic`，把密钥放进环境变量 `ANTHROPIC_API_KEY`。别把密钥粘贴到对话里或写进代码。

本地每次的模型 API 费用是 $0，仍会用到电和时间。云端按用量计费。要估整章的费用，先看每题会发几次请求，再把各题费用加起来。

</details>

## 📚 必修阅读

先读 1–3。第 4–7 项留着，遇到问题再查。

1. [OpenAI：模型怎么学](https://openai.com/policies/how-chatgpt-and-our-foundation-models-are-developed/) — 训练数据怎么影响模型？
2. [Google：调整语言模型](https://developers.google.com/machine-learning/crash-course/llm/tuning) — 改提示词、微调和蒸馏有什么差别？
3. [Anthropic：Claude 模型总览](https://platform.claude.com/docs/en/models/overview) — 一次能读多少？怎么算钱？
4. [OpenAI 模型文档](https://developers.openai.com/api/docs/models) — 查型号和费率。
5. [Google Gemini 模型文档](https://ai.google.dev/gemini-api/docs/models) — 看哪些版本还在预览，以及一次能读多少。
6. [Hugging Face 分词教学](https://huggingface.co/learn/llm-course/chapter6/1) — 看文本怎么切成词元。
7. [Ollama 官网](https://ollama.com) — 安装并启动本地服务。

## 🛠 动手练习

练习 1 先看回答，练习 2 数词元，练习 3 估时间和费用。

### 练习 1：LLM API（hello world）

**成果**　看模型的一句自我介绍，再找用量纪录 `usage`。

各学习路线（Track）都能选本机（Path A）或云端（Path B）。

**SDK（Software Development Kit，软件开发工具包）** 负责送出问题。本机版存成 `practice_1.py`，在同一个文件夹执行 `python practice_1.py`。

- **本机**　输入和输出词元数是 `prompt_tokens`、`completion_tokens`。
- **云端**　对应栏位是 `input_tokens`、`output_tokens`。

**单次预算。** 本机 Ollama 的 API 费用是 $0。云端 Anthropic Haiku 5.5 按用量计费。每百万输入／输出 token 的美元费率，提示不超过 100K token 时为 `$0.10/$0.50`，超过时为 `$0.50/$2.50`。

**阶段预算。** 本地反复运行仍为 $0。云端累加 3–5 次的实际费用。

<details markdown="1" open>
<summary>📋 <b>起手码 — Path A（本地 Ollama <code>gemma4:e4b</code>、默认）</b>（复制到 <code>practice_1.py</code>，运行 <code>python practice_1.py</code>）</summary>

<a id="practice-1-local" name="user-content-practice-1-local"></a>

```python
# 需要：pip install openai      （用 OpenAI-compatible SDK 与 Ollama 通信）
# 运行前：ollama pull gemma4:e4b && ollama serve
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
<summary>📋 <b>起手码 — Path B（Anthropic API，可选）</b>（复制到 <code>practice_1_anthropic.py</code>）</summary>

<a id="practice-1-cloud" name="user-content-practice-1-cloud"></a>

```python
# 需要：pip install anthropic
# 环境变量：export ANTHROPIC_API_KEY=sk-ant-...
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

### 练习 2：Tokens

**成果**　同样请模型用一句话描述一只猫，改用英文问，词元数会一样吗？先看输入，再比较每次回答最短和最长用了多少词元。

**单次与整章预算**　本地每种语言运行 10 次，API 费用 $0。云端各运行 20 次，**共 40 次请求**。想先试 4 次？把 `range(20)` 改成 `range(2)`。程序会算出这道题的费用。

<details markdown="1">
<summary>📋 <b>起手码 — Path A（本地 Ollama <code>gemma4:e4b</code>、默认）</b>（复制到 <code>practice_2.py</code>）</summary>

```python
# 需要：pip install openai     （用 OpenAI-compatible SDK 与 Ollama 通信）
# 运行前：ollama pull gemma4:e4b && ollama serve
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
<summary>📋 <b>起手码 — Path B（Anthropic API，可选）</b>（复制到 <code>practice_2_anthropic.py</code>）</summary>

```python
# 需要：pip install anthropic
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
        msg = client.messages.create(model="claude-haiku-4-5", max_tokens=80, temperature=1.0,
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

按 [Haiku 4.5 标准费率](https://platform.claude.com/docs/en/about-claude/pricing)估算，每百万词元输入 US$1、输出 US$5。最后两行是两种语言合计的用量和费用。

<small>费率核查 · 2026-12-18 UTC</small>

</details>

### 练习 3：Pricing / Latency

**成果**　请模型自我介绍。本地示例跑 5 次，看平均等了几秒。这段等待时间叫 **延迟（Latency）**。云端示例跑 1 次，看这次花了多少钱。

**单次与整章预算**　本地 API 费用 $0。云端用 Haiku 5.5。把输入和输出词元数各乘以每百万词元的单价，相加后除以 1,000,000。用量和费率相近，才能按这次的费用估算 1,000 次。整章要按各题的模型和用量分开算，再加起来。

<details markdown="1">
<summary>📋 <b>起手码 — Path A（本地 Ollama <code>gemma4:e4b</code>、测量 latency）</b>（复制到 <code>practice_3.py</code>）</summary>

```python
# 需要：pip install openai
# 运行前：ollama pull gemma4:e4b && ollama serve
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
print("💡 对照 Path B Anthropic：请按实际 input/output usage 与官方费率估算 1000 次成本，再与本地等待时间比较。")
```

</details>

<details markdown="1">
<summary>📋 <b>起手码 — Path B（Anthropic API，计算成本）</b>（复制到 <code>practice_3_anthropic.py</code>）</summary>

```python
# 需要：pip install anthropic
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

# Anthropic 公开定价（每 1M token、USD）— 运行前查看 https://www.anthropic.com/pricing
PRICING = {
    "claude-haiku-5-5":   {"input": 0.10, "output":  0.50},
    "claude-sonnet-5-5":  {"input": 2.00, "output": 10.00},
    "claude-opus-5-5":    {"input": 4.00, "output": 20.00},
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

## 🎯 精选 Projects

### 推荐 Capstone：个人文档摘要成本／质量比较器

还记得小安吗？这次他回话了。请 AI 帮忙整理留言，看看它有没有漏掉“小安还没答应”。把这段发给你常用的助手。

```text
请用两句话整理下面的留言。
分清楚谁已经确认、谁还没确定。
不要自行补上开会时间。

小美：周三上午可以。
小文：周三上午可以。
小安：我先看看，晚一点再告诉你。
```

**看结果**　小美和小文都能来，小安还没确定。如果摘要写成“三个人都能来”，就漏掉了最重要的事。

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
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方 API 入门</th><td><a href="https://github.com/anthropics/claude-cookbooks">Anthropic Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看 Claude 如何用工具、分批处理请求，或复用提示词。</td></tr>
    <tr><td><a href="https://github.com/anthropics/courses">Anthropic Courses</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>已封存。可以看旧例子，动手时请用下方的 API Quickstart。</td></tr>
    <tr><td><a href="https://github.com/openai/openai-cookbook">OpenAI Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>让模型按指定格式回答，或请程序调用函数。</td></tr>
    <tr><td><a href="https://platform.claude.com/docs/en/get-started">Anthropic Claude API Quickstart</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>试着用程序问 Claude 一个问题。</td></tr>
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
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">本地运行</th><td><a href="https://github.com/ollama/ollama">ollama</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>跟着本章 Path A 在自己的电脑上跑模型。</td></tr>
    <tr><td><a href="https://github.com/ggml-org/llama.cpp">llama.cpp</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看模型如何减少占用的空间，再在本地产生回答。</td></tr>
    <tr><td><a href="https://github.com/mudler/LocalAI">LocalAI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>自己搭建兼容于 OpenAI API 的服务。</td></tr>
    <tr><td><a href="https://github.com/ml-explore/mlx">mlx</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>用 Apple Silicon 电脑做机器学习。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">从零理解</th><td><a href="https://www.youtube.com/watch?v=kCc8FmEb1nY">Karpathy — Let's build GPT from scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>跟着视频用 PyTorch 从头做出 GPT。</td></tr>
    <tr><td><a href="https://github.com/rasbt/LLMs-from-scratch">LLMs-from-scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>对照书和代码，深入学分词、注意力机制和训练。</td></tr>
    <tr><td><a href="https://github.com/karpathy/LLM101n">LLM101n</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐</span></td><td>课程大纲已封存，只供回顾。</td></tr>
  </tbody>
</table>
</div>

**还想多练一点吗？** 下面三题选你用得到的就好。

### 练习 4：Cross-Provider 比较

**成果**　把同一个问题交给不同模型，看谁漏了重点、谁照你要的格式回答。一次的结果只能说明这一道题的表现。

**单次与整章预算**　本地每次和整章都是 $0。云端每家先跑 1 次，按各家的词元用量计费。想比 3–5 组题目，再把各组费用加起来。

<details markdown="1">
<summary>选做 4　怎么拿同一道题目来比？</summary>

复制这句话，两边都问同一道题。

```text
小安说再看看，算答应吗？为什么？
```

- **Path A（本地 Ollama）** 回到[练习 1](#user-content-practice-1-local)，把请模型自我介绍的那句话换成上面这道题，保留代码里的双引号。
- **Path B（云端）** 打开[跨供应商示例](../examples/stage-1/04-cross-provider/)里的 `starter.py`，把 `PROMPT` 双引号里的文字换成同一道题。程序会依次调用已设置密钥的 Anthropic、OpenAI、Google 服务，没设密钥的会跳过。至少要有一家能回复。

把题目、型号、设置、回答和词元数放在一起看。哪一次没拿到回答，也记下原因。

</details>

### 练习 5：Error Handling

**成果**　网络暂时断了，可以等一会儿再试。密钥打错了，一直重试也没用。试着让程序分清楚这两种情况。

**单次与整章预算**　本地和模拟测试都是 $0。要连接云端测试，先试 1–2 次，按实际用量计算总费用。

<details markdown="1">
<summary>选做 5　怎么试出程序会不会停？</summary>

- **Path A（本地）** 打开[错误处理示例](../examples/stage-1/05-error-handling/)，安装所需依赖包后运行 `python test.py`。测试会模拟连接失败，不用真的切断网络。
- **Path B（Anthropic）** 运行 `python test_anthropic.py` 看模拟结果。只有实际调用云端时才需要密钥。

暂时连不上时，每次把等待时间加倍再试，这是 **指数退避（Exponential Backoff）**，例如先等 1 秒，再等 2 秒、4 秒。记得限制重试次数。密钥有误或输入太长，就先停下来修正。

</details>

### 练习 6：Local LLM

**成果**　请本地模型用三句话解释一个新名词，再数数看它写了几句。

**单次与整章预算**　本地 API 费用 $0，电费另计。想比较云端回答，再用 Haiku 4.5 运行 1 次，按练习 2 的费率计算。

**进阶选读（未实测）：** [Inkling 2 Mini](https://thinkingmachines.ai/model-card/inkling-2-mini/) 以 Apache 2.0 发布权重（许可核查：2026-12-01 UTC），支持文字和图片输入、文字输出。可比较多模态部署成本，不取代 Ollama 入门模型。

<details markdown="1">
<summary>选做 6　用三句话解释新名词 · <code>practice_6.py</code></summary>

这次要问的是 **ReAct（Reasoning and Acting，推理与行动）**。举例来说，先想好要查什么、动手查，再看结果决定下一步。

**Path A（本地 Ollama）**

沿用练习 1 的 `gemma4:e4b`。到 Stage 3 练习调用工具时，再换 `qwen2.5:3b`。

已经装好 Gemma，也启动了 [Ollama](https://ollama.com)？直接看 Python 程序就好。

```bash
# 只在 Ollama 还没启动时执行第一行，另开一个终端下载模型。
ollama serve
ollama pull gemma4:e4b
```

把下面这段保存为 `practice_6.py`。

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

**Path B（云端 Anthropic）** 把同一句话交给云端模型。两边都只写了三句吗？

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

### 查模型规格

想知道自己的电脑跑不跑得动，或换一个云端模型要花多少钱？展开下表，点击型号就能看详细信息。

<details markdown="1">
<summary>🌐 完整 18 个家族表（官方规格入口）</summary>

<a id="model-reference" name="user-content-model-reference"></a>

先看你想在哪里运行模型，再点型号查价格、限制或许可。同一家族有两种版本时，两边都能找到，完整规格放在同一份详表。

**开放权重** 是可以下载的模型文件。自行运行前先确认许可和硬件要求。**Frontier Model（前沿模型）** 指供应商能力较高的型号，适合在较难的任务中比较。

**Typed Decision Model（类型化决策模型）** 从预设答案中选择、评分或返回概率。TypeSafe AI 的 **Jev** 属于这类。聊天、摘要和写代码请选择文本生成模型。程序仍须检查权限，发邮件、付款或删除文件前先请人确认。

**本地／自建部署（下载后在自己的电脑或服务器运行）**

<div class="reader-model-picker" markdown="1">

| 型号 | 先知道什么 |
| :--- | :--- |
| <a href="#user-content-model-family-gemma"><strong>Gemma 4 E4B</strong></a> | 本章本地练习用这个版本。 |
| <a href="#user-content-model-family-llama"><strong>Llama 4</strong></a> | 自己部署前先查硬件和许可。 |
| <a href="#user-content-model-family-phi"><strong>Phi-4</strong></a> | 自己部署前先查硬件和许可。 |
| <a href="#user-content-model-family-qwen"><strong>Qwen3-4B</strong></a> | Qwen 家族的可下载版本。 |
| <a href="#user-content-model-family-deepseek"><strong>DeepSeek V4.1 Flash 1214</strong></a> | DeepSeek 家族的可下载版本。 |

</div>

**云端 API（通过网络使用供应商的模型）**

<div class="reader-model-picker" markdown="1">

| 型号 | 先知道什么 |
| :--- | :--- |
| <a href="#user-content-model-family-claude"><strong>Claude Haiku 5.5</strong></a> · <a href="#user-content-model-family-claude"><strong>Claude Opus 5.5</strong></a> | Haiku 可用来做本章练习。较难的任务再比较 Opus（高阶）。 |
| <a href="#user-content-model-family-gpt"><strong>GPT-6.2 Sol</strong></a> · <a href="#user-content-model-family-gpt"><strong>GPT-6.3 Astra</strong></a> | 一般任务可以先试 Sol。较难的任务再比较 Astra（高阶）。 |
| <a href="#user-content-model-family-gemini"><strong>Gemini Helium</strong></a> · <a href="#user-content-model-family-gemini"><strong>Gemini 4 Neon</strong></a> · <a href="#user-content-model-family-gemini"><strong>Gemini 4 Carbon</strong></a> | 整理文档或运行小任务，先试 Helium。复杂的程序再比较 Neon 和 Carbon。 |
| <a href="#user-content-model-family-kimi"><strong>Kimi K3.1 Pro</strong></a> | 需要读长文档时，先查输入上限。 |
| <a href="#user-content-model-family-qwen"><strong>Qwen4-Max</strong></a> | Qwen 家族的云端版本。 |
| <a href="#user-content-model-family-deepseek"><strong>DeepSeek V4.1 Flash</strong></a> | DeepSeek 家族的云端版本。 |

</div>

**Gemini 4 Carbon** 和 **Gemini 4 Neon** 可通过付费 API 使用。复杂编程先试 Neon，长时间难题再试 Carbon。要读长文档，也可试 **Kimi K3.1 Pro**。

没有可靠公开数字就写“官方未公布”。价格通常是 USD／每 1M token；供应商若用别的单位，就按官方单位记录。
**缓存（cache）** 就像重复使用读过的便条：读取旧内容和写入新内容可能有不同价格。

这里按本章介绍的版本分组。大模型可能要用专门的服务器。

<h3 id="model-access-local">本机或自建部署</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/gemma.svg" alt="" width="18" height="18" /> Gemma</strong></summary>

<a id="model-family-gemma" name="user-content-model-family-gemma"></a>

<table data-model-family="Gemma" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">当前推荐型号</th><td>Gemma 4：E2B、E4B、12B、26B A4B、31B</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>开放权重</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>小型型号 128K；中型型号 256K</td></tr>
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

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/llama.svg" alt="" width="18" height="18" /> Llama</strong></summary>

<a id="model-family-llama" name="user-content-model-family-llama"></a>

<table data-model-family="Llama" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">当前推荐型号</th><td>Llama 4 Scout／Maverick</td></tr>
    <tr><td>Llama 3.3 70B（较实用旧基线）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>开放权重</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Scout 10M</td></tr>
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
    <tr><th scope="row">官方来源</th><td><a href="https://dev.meta.ai/llama">Meta Llama 文档</a></td></tr>
  </tbody>
</table>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/phi.svg" alt="" width="18" height="18" /> Phi</strong></summary>

<a id="model-family-phi" name="user-content-model-family-phi"></a>

<table data-model-family="Phi" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">当前推荐型号</th><td>Phi-4 14B</td></tr>
    <tr><td>Phi-4 mini／multimodal</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>开放权重</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Phi-4 multimodal 128K</td></tr>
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
    <tr><th scope="row">官方来源</th><td><a href="https://azure.microsoft.com/en-us/products/phi">Microsoft Phi</a> · <a href="https://huggingface.co/microsoft/Phi-4-multimodal-instruct">Phi-4 multimodal</a></td></tr>
  </tbody>
</table>

</details>

<h3 id="model-access-cloud">云端 API</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/claude.svg" alt="" width="18" height="18" /> Claude</strong></summary>

<a id="model-family-claude" name="user-content-model-family-claude"></a>

<table data-model-family="Claude" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">当前推荐型号</th><td>Fable 5.2（<code>claude-fable-5-2</code>）</td></tr>
    <tr><td>Mythos 5.2（<code>claude-mythos-5-2</code>）</td></tr>
    <tr><td>Opus 5.5（<code>claude-opus-5-5</code>）</td></tr>
    <tr><td>Sonnet 5.5（<code>claude-sonnet-5-5</code>）</td></tr>
    <tr><td>Haiku 5.5 (<code>claude-haiku-5-5</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>Fable／Opus／Sonnet／Haiku：正式可用；Mythos：限核准用户</td></tr>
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
    <tr><th scope="row">限制</th><td>Fable 5.2 要求 30 天数据保留；零数据保留（ZDR）须经 Anthropic 明确授权。不要为了练习自行更改工作区隐私设置。Mythos 5.2 限网络安全与生命科学核准用户；Sonnet 5.5 的工具指定与 temperature 设置不同于旧版，升级现有程序前先看迁移指南；云端合作平台价格另查</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://www.anthropic.com/claude-fable-and-mythos-5-2">Fable / Mythos 5.2 release</a> · <a href="https://platform.claude.com/docs/en/models/fable-5-2/overview">Fable 5.2</a> · <a href="https://platform.claude.com/docs/en/models/mythos-5-2/overview">Mythos 5.2</a> · <a href="https://platform.claude.com/docs/en/models/fable-5-2/migration-guide">5.2 migration</a> · <a href="https://platform.claude.com/docs/en/models/overview">Claude 模型总览</a> · <a href="https://platform.claude.com/docs/en/models/opus-5-5/overview">Opus 5.5</a> · <a href="https://platform.claude.com/docs/en/models/sonnet-5-5/overview">Sonnet 5.5</a> · <a href="https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide">迁移指南</a> · <a href="https://platform.claude.com/docs/en/models/haiku-5-5/overview">Haiku 5.5</a> · <a href="https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide">Haiku 5.5 migration</a> · <a href="https://platform.claude.com/docs/en/about-claude/pricing">Claude API 价格</a></td></tr>
  </tbody>
</table>

Fable 5.2 与 Mythos 5.2 于 2026-11-09 发布。这是文档更新，不是实时 API 评测；现有练习默认模型不变。迁移前检查 thinking block 兼容性、prefix 验证、computer-use 工具与 advisor 模型配对。

**Haiku 5.5（2026-10-07 发布）** 适合分类、摘要和范围明确的子代理；复杂编程 Agent 仍先评估 Sonnet／Opus。API ID 是固定的 `claude-haiku-5-5`，没有日期后缀或另一个 alias。练习 1、3 改用 5.5；temperature 练习和跨章示例保留 Haiku 4.5 兼容基线。5.5 默认 adaptive thinking，须按区块 `type` 取文本、保留 thinking 区块并重新计算 token；不能只换 ID。参考 [发布公告](https://www.anthropic.com/claude-haiku-5-5) 和 [Haiku 5.5 迁移指南](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide)。

<small>核查日期 · 2026-10-08 UTC · 2026-11-09 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/openai.svg" alt="" width="18" height="18" /></picture> GPT</strong></summary>

<a id="model-family-gpt" name="user-content-model-family-gpt"></a>

<table data-model-family="GPT" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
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

<small>核查日期 · 2026-12-19 UTC · Astra 6.3 API 与价格 · 其他 GPT 型号 2026-10-26／2026-11-19 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/gemini.svg" alt="" width="18" height="18" /> Gemini</strong></summary>

<a id="model-family-gemini" name="user-content-model-family-gemini"></a>

<table data-model-family="Gemini" align="center">
  <thead><tr><th scope="col">字段</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">目前推荐型号</th><td>Gemini Helium<br /><code>gemini-helium</code></td></tr>
    <tr><td>Gemini 4 Hydrogen<br /><code>gemini-4-hydrogen</code></td></tr>
    <tr><td>Gemini 4 Neon<br /><code>gemini-4-neon</code></td></tr>
    <tr><td>Gemini 4 Carbon<br /><code>gemini-4-carbon</code></td></tr>
    <tr><td>Gemini 3.8 Flash</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">状态</th><td>Helium 自 2026-12-18 正式开放。Google AI Studio 和 Gemini API 都有免费和付费方案。</td></tr>
    <tr><td>Hydrogen 已稳定发布（stable）。免费与付费方案都有，用量上限依项目和方案而定。</td></tr>
    <tr><td>Neon／Carbon：正式可用，无免费层。Carbon 自 2026-11-10 开放付费 API。</td></tr>
    <tr><td>Flash：正式可用。</td></tr>
    <tr><td>Gemini 4 Argon 已弃用。自 2026-12-15 起，旧项目调用 <code>gemini-4-argon</code> 会转到 Gemini 4 Carbon。费用按 Carbon 计算。新项目无法使用旧代号。 <a href="https://aistudio.google.com/docs/changelog#12-15-2026">官方迁移公告</a></td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Context</th><td>用 Gemini API 调用 Helium 时，输入和输出共用 1M token。每次回复默认最多输出 64K。Antigravity 里的 Helium 上下文上限为 512K token。</td></tr>
    <tr><td>Flash：1,048,576 context／65,536 最大输出。</td></tr>
    <tr><td>Carbon：输入与输出共用 1,048,576 token。默认同步输出上限 65,536。</td></tr>
    <tr><td>Neon：输入与输出共用 1,048,576 token。默认同步输出上限 65,536。</td></tr>
    <tr><td>Hydrogen：1,048,576 tokens 为输入、thinking 与输出共用的统一窗口。默认同步上限 65,536 含 thinking＋输出。Long decode 须提高 max_output_tokens。配合 background execution 或 client-side continuation。仍受共用窗口限制。</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">价格或授权</th><td>Helium Standard（美元／百万 token）输入 $1.50。输出 $7.50（含思考用量，thinking）。读取自动缓存 $0.075。</td></tr>
    <tr><td>Standard API，每百万 token（US$）。按各行标示读取价格。</td></tr>
    <tr><td>Hydrogen Standard：每百万 tokens 输入／输出（含 thinking）$1.50/$7.50。隐式缓存输入 $0.075。工具费另计。</td></tr>
    <tr><td>Neon：输入／缓存／输出 $3/$0.15/$15。</td></tr>
    <tr><td>Carbon 至 2026-11-30：输入／缓存／输出 $2/$0.10/$10。</td></tr>
    <tr><td>Carbon 自 2026-12-01：输入／缓存／输出 $4/$0.20/$20。</td></tr>
    <tr><td>Gemini 3.8 Flash 每百万 token 的输入／输出价。至 2026-12-31 为 $0.75/$3.75。自 2027-01-01 起为 $1.50/$7.50。</td></tr>
    <tr><td>Google 已公告，2027-01-12 起，Gemini 4 写入缓存的词元按基本输入价的 1.25 倍计费。每次请求都能选择关闭写入。</td></tr>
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
    <tr><td>本章仍先用本机模型练习。</td></tr>
    <tr><td>Hydrogen 仅支持 implicit caching。不支持 explicit caching、Live API 或图片／音频生成。免费层内容可用于产品改进。Standard 付费层不使用，详见条款。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">官方来源</th><td><a href="https://aistudio.google.com/docs/changelog#12-18-2026">Helium</a> · <a href="https://aistudio.google.com/docs/latest-model">容量</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-helium">API 价格</a> · <a href="https://antigravity.google/docs/models/">Antigravity</a></td></tr>
    <tr><td><a href="https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash">Gemini 3.8 Flash</a> · <a href="https://ai.google.dev/gemini-api/docs/pricing">Gemini API 定价</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-carbon">Carbon 规格</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/">正式开放</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-neon">Neon 规格</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/">发布公告</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-hydrogen">Hydrogen specs</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-4-hydrogen">Hydrogen pricing</a> · <a href="https://aistudio.google.com/docs/whats-new-gemini-4-hydrogen">Hydrogen migration</a> · <a href="https://aistudio.google.com/docs/terms">Terms</a> · <a href="https://aistudio.google.com/docs/rate-limits">Rate limits</a> · <a href="https://aistudio.google.com/docs/long-decode">Long decode</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-helium">Helium 规格</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/caching#gemini-4-caching-pricing-changes">Gemini 4 缓存计费</a></td></tr>
  </tbody>
</table>

<small>核查日期 · Gemini 家族 2026-10-29 UTC · Hydrogen 2026-11-15 UTC · Neon／Carbon 2026-11-19 UTC · Gemini 4 Live 2026-12-03 UTC · Helium / Antigravity / Argon / Live 1 2026-12-19 UTC · 3.8 Flash 与 Gemini 4 缓存费率 2026-12-20 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/grok.png" alt="" width="18" height="18" /> Grok</strong></summary>

<a id="model-family-grok" name="user-content-model-family-grok"></a>

<table data-model-family="Grok" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">当前推荐型号</th><td>Grok 4.7（<code>grok-4.7</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>正式可用</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>500K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>xAI API：每百万 token 输入／cache hit／输出 US$2/$0.50/$6；提示达到 200K 后，整次请求改用 US$4/$1/$12</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>编程、工具调用与多步 Agent 任务</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>美国区域端点另加 10%；服务器工具调用可能另计费</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://docs.x.ai/developers/models/grok-4.7">Grok 4.7 规格</a> · <a href="https://docs.x.ai/developers/pricing">xAI 价格</a></td></tr>
  </tbody>
</table>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/jev-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/jev.svg" alt="" width="18" height="18" /></picture> Jev（TypeSafe AI）</strong></summary>

<a id="model-family-jev" name="user-content-model-family-jev"></a>

<table data-model-family="Jev（TypeSafe AI）" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">当前推荐型号</th><td>TypeSafe direct 稳定版 · Jev 1.14 (<code>jev-1.14.0</code> / <code>jev-latest</code>)</td></tr>
    <tr><td>Preview · Jev 1.16 (<code>jev-1.16.0</code> / <code>jev-preview</code>)</td></tr>
    <tr><td>Cloudflare route · <code>typesafe/jev</code> (Jev 1.13)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>稳定版和 Preview 的代号会变。要重现同一个测试，请指定完整版本。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>TypeSafe direct 每次请求 64K，单题含共用内容 32K。Cloudflare route 为 32K。</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">价格或授权</th><td>TypeSafe direct 每百万输入 token US$0.042，输出不计费。Cloudflare route 以该平台价格为准。</td></tr>
    <tr><td>只有 Jev 1.16 享限时优惠。至 2026-12-31 UTC 为 US$0.021，2027-01-01 UTC 起为 US$0.042。</td></tr>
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

<small>查核日期 · 2026-12-20 UTC</small>

</details>

<h3 id="model-access-both">同一家族两种都有</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/qwen.svg" alt="" width="18" height="18" /> Qwen</strong></summary>

<a id="model-family-qwen" name="user-content-model-family-qwen"></a>

<table data-model-family="Qwen" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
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

<small>核查日期 · 2026-11-30 UTC · 官方文档，未实测 API</small>

<p class="model-release-note">要自行部署可另看 <a href="https://huggingface.co/Qwen/Qwen4-35B-A3B">Qwen4-35B-A3B</a>。权重采用 Apache 2.0。<a href="https://ollama.com/library/qwen4">Ollama</a> 常用版本约 36–37 GB，这是下载大小，实际需要多少内存还要看设置。</p>

<small>Qwen4-35B-A3B 权重与下载大小 · 2026-12-11 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/deepseek.svg" alt="" width="18" height="18" /> DeepSeek</strong></summary>

<a id="model-family-deepseek" name="user-content-model-family-deepseek"></a>

<table data-model-family="DeepSeek" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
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
    <tr><th scope="row">限制</th><td><p>旧 <code>deepseek-v4-flash</code> 仍导向 Flash 1214。旧 <code>deepseek-v4-flash-vision-exp</code> 同样导向新版。旧名可用，不代表旧模型仍在服务。</p><p>峰值：周一至五 UTC 01:00–04:00、06:00–10:00。中国公众假期不算峰值；其余时间为离峰。</p><p>Flash 1214 权重是大型模型，不当作一般笔记本的起手式。</p></td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://api-docs.deepseek.com/quick_start/pricing/">DeepSeek 模型与价格</a> · <a href="https://api-docs.deepseek.com/updates/">更新记录</a> · <a href="https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214">Flash 1214 官方权重</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-20 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/kimi-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/kimi.svg" alt="" width="18" height="18" /></picture> Kimi</strong></summary>

<a id="model-family-kimi" name="user-content-model-family-kimi"></a>

<table data-model-family="Kimi" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">当前推荐型号</th><td>Kimi K3.1 Pro（<code>kimi-k3.1-pro</code>）</td></tr>
    <tr><td>Kimi K3.1 Pro Highspeed（<code>kimi-k3.1-pro-highspeed</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>API 正式可用。首次充值至少 US$1 后解锁。Moonshot 已提供<a href="https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/main">官方权重分片</a>。采用自定义 <code>kimi-k3.1-pro</code> 许可证。硬件需求高，不适合入门本地练习。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1,048,576 token。</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">价格或授权</th><td>国际 API，每百万 token，US$ 输入／cache 读／cache 写（5 分钟）／输出；未含税。</td></tr>
    <tr><td>Pro $2/$0.20/$2/$10。</td></tr>
    <tr><td>Highspeed $4/$0.20/$4/$20。</td></tr>
    <tr><td>重复前缀自动缓存；1 小时保留另有写入费率。API 按量计费，不等于 Kimi 会员或 Kimi Code 订阅。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>长编程任务、看图与视频、整理长文档。先用自己的任务测试，不把供应商分数当成成果保证。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">限制</th><td>固定开启思考。<code>reasoning_effort</code> 可选 <code>low</code>／<code>high</code>／<code>max</code>，默认 <code>max</code>。工具对话须保留完整 assistant 消息。</td></tr>
    <tr><td>K3 是前一代。K2 系列自 2026-10-31 不再开放新账号，官方计划于 2026 年底退役；不是已全部停用。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart">K3.1 Pro 指南</a> · <a href="https://platform.kimi.ai/docs/models">型号与迁移</a> · <a href="https://platform.kimi.ai/">国际 API 价格</a> · <a href="https://platform.kimi.ai/docs/pricing/chat">计费说明</a> · <a href="https://platform.kimi.ai/docs/guide/context-caching">缓存计费</a></td></tr>
  </tbody>
</table>

<p class="model-release-note">阿里云 Model Studio 另提供低延迟托管选项 <code>kimi-k3.1-pro-prime</code>，不是 Moonshot 直连的 API 型号，也不是另一套权重。 <a href="https://help.aliyun.com/en/model-studio/newly-released-models">Alibaba Cloud Model Studio</a></p>

<small>核查日期 · 2026-10-26 UTC · 2026-11-30 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/minimax.svg" alt="" width="18" height="18" /> MiniMax</strong></summary>

<a id="model-family-minimax" name="user-content-model-family-minimax"></a>

<table data-model-family="MiniMax" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">当前推荐型号</th><td>MiniMax M4 (<code>MiniMax-M4</code>)</td></tr>
    <tr><td>M4 Highspeed (<code>MiniMax-M4-Highspeed</code>)</td></tr>
    <tr><td>MiniMax M3.1 Flash (<code>MiniMax-M3.1-Flash</code>)</td></tr>
    <tr><td>MiniMax M3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>M4、M4 Highspeed 和 M3.1 Flash 可通过 API 使用。M3 有可下载权重。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>M4 / M4 Highspeed / M3.1 Flash · 1M tokens</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">价格或授权</th><td>每百万 token，依序是输入、缓存读取和输出。</td></tr>
    <tr><td>M4 · US$0.80/$0.05/$3.10</td></tr>
    <tr><td>M4 Highspeed · US$1.60/$0.10/$6.20</td></tr>
    <tr><td>M3.1 Flash · US$0.15/$0.015/$0.60</td></tr>
    <tr><td>M3 · MiniMax Community License</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>M4：多步编程或视觉任务。M3.1 Flash：反复处理简单文本任务。M3：需要自行部署时比较</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>Highspeed 采按量计费。美国合作伙伴代管另有费率。自架 M3 前先读权重授权。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">官方来源</th><td><a href="https://platform.minimax.io/docs/pricing/overview">MiniMax API</a> · <a href="https://www.minimax.io/blog/m4">MiniMax M4</a> · <a href="https://huggingface.co/MiniMaxAI/MiniMax-M3">MiniMax M3</a></td></tr>
    <tr><td><a href="https://platform.minimax.io/docs/api-reference/text-openai-api">支持型号与上下文</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-20 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/muse.webp" alt="" width="18" height="18" /> Muse</strong></summary>

<a id="model-family-muse" name="user-content-model-family-muse"></a>

<table data-model-family="Muse" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">当前推荐型号</th><td>Muse Wonder 1.0 · <code>muse-wonder-1.0</code></td></tr>
    <tr><td>Muse Spark 1.3 · <code>muse-spark-1.3</code></td></tr>
    <tr><td>Muse Ember 1.1 · <code>muse-ember-1.1</code></td></tr>
    <tr><td>Muse Glimmer 1.5 (30B) · Muse Spark Open (816B)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">状态</th><td>Meta Model API 提供 Wonder（Preview）、Spark 和 Ember。</td></tr>
    <tr><td>Glimmer 和 Spark Open 要另外下载权重，自己部署。</td></tr>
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
    <tr><td>Muse 是个人助手。Wonder Full 只在特定 Muse Code 订阅提供，调高 API 的推理强度也无法启用。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">官方来源</th><td><a href="https://dev.meta.ai/docs/models">Meta Model API 模型</a> · <a href="https://dev.meta.ai/docs/pricing-rate-limits">价格与数据方案</a> · <a href="https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B">Glimmer 1.5 权重</a></td></tr>
    <tr><td><a href="https://dev.meta.ai/docs/muse-ember">Muse Ember</a></td></tr>
    <tr><td><a href="https://dev.meta.ai/help/policies-and-privacy/contributor-tier">旧方案停用</a> · <a href="https://dev.meta.ai/docs/muse-glimmer">Glimmer 1.5</a> · <a href="https://dev.meta.ai/docs/muse-spark-open">Spark Open</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-20 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/mistral.svg" alt="" width="18" height="18" /> Mistral</strong></summary>

<a id="model-family-mistral" name="user-content-model-family-mistral"></a>

<table data-model-family="Mistral" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">当前推荐型号</th><td>Mistral 5 Nano · <code>mistral-5-nano</code></td></tr>
    <tr><td>Mistral 5 Flash · <code>mistral-5-flash</code></td></tr>
    <tr><td>Mistral Large 4（<code>mistral-large-4-0</code>）</td></tr>
    <tr><td>Medium 3.5（<code>mistral-medium-3-5-26-04</code>）</td></tr>
    <tr><td>Small 4（<code>mistral-small-4-0-26-03</code>）</td></tr>
    <tr><td>Large 3</td></tr>
    <tr><td>Ministral 3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">状态</th><td>5 Nano 和 5 Flash 的 API 是公开预览版（Preview），权重可下载。</td></tr>
    <tr><td>Large 4 可通过 Mistral API 使用。权重已于 2026-10-29 发布。Small 4 正式可用。Medium 3.5 已弃用，新项目请选择 Large 4。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Context</th><td>5 Nano 和 5 Flash 共用同一规格。上下文 1M，最多输出 256K。</td></tr>
    <tr><td>Large 4：1M。Medium 3.5／Small 4：256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">价格或授权</th><td>每百万 token，依序是输入、缓存读取和输出。两款权重均采 Mistral Ecosystem Open Weight License。</td></tr>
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
    <tr><td><a href="https://docs.mistral.ai/resources/release-notes">发布状态</a> · <a href="https://docs.mistral.ai/models/mistral-medium-3-5-26-04">Medium 3.5</a> · <a href="https://docs.mistral.ai/models/mistral-small-4-0-26-03">Small 4</a></td></tr>
    <tr><td><a href="https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview">Mistral 5 Nano / Flash</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-20 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/hunyuan.svg" alt="" width="18" height="18" /> Hunyuan</strong></summary>

<a id="model-family-hunyuan" name="user-content-model-family-hunyuan"></a>

<table data-model-family="Hunyuan" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">当前推荐型号</th><td>Hy4 · <code>hy4</code></td></tr>
    <tr><td>Hy4 Flash · <code>hy4-flash</code></td></tr>
    <tr><td>Hy3 · <code>hy3</code></td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>三款都可通过腾讯 TokenHub 使用。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Context</th><td>Hy4 / Hy4 Flash · 1M（输入 960K，输出 64K）</td></tr>
    <tr><td>Hy3 · 256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">价格或授权</th><td>广州区目录价，每百万 token 人民币（CNY）。依序是输入、缓存命中和输出。</td></tr>
    <tr><td>Hy4 · 6/0.30/18</td></tr>
    <tr><td>只有 Hy4 享 50% 折扣。至 2026-12-31 23:59:59（北京时间）止，之后恢复目录价。</td></tr>
    <tr><td>Hy4 Flash · 0.50/0.02/2</td></tr>
    <tr><td>Hy3 · 1/0.25/4</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>从图片提取字段时，用同一张图比较 Hy4 和 Hy4 Flash 的结果。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>旧版 <code>hy4-preview</code> 已于 2026-12-07 下线，<code>hy3-preview</code> 已于 2026-08-31 下线。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://cloud.tencent.com/document/product/1823/130051">TokenHub 模型列表</a> · <a href="https://cloud.tencent.com/document/product/1823/130055">TokenHub 定价</a> · <a href="https://cloud.tencent.com/announce/detail/2391">Hy3 迁移公告</a> · <a href="https://huggingface.co/tencent/Hunyuan-A13B-Instruct">Hunyuan-A13B-Instruct (可下载权重)</a></td></tr>
  </tbody>
</table>

<small>查核日期 · 2026-12-20 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/glm.svg" alt="" width="18" height="18" /> GLM</strong></summary>

<a id="model-family-glm" name="user-content-model-family-glm"></a>

<table data-model-family="GLM" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">当前推荐型号</th><td>GLM-5.4 (<code>glm-5.4</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>Z.ai Model API 可用</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M token，输出上限 128K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>API：输入／cache hit／输出分别为 US$1.40／$0.26／$4.40，每百万 tokens</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>可读文本、图片或文件，返回文本。适合多步工具任务或看着界面编程</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>推理始终开启。可下载的 GLM-5.3 权重另见官方模型卡</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://docs.z.ai/guides/llm/glm-5.4">GLM-5.4</a> · <a href="https://docs.z.ai/guides/overview/pricing">Z.ai API</a> · <a href="https://huggingface.co/zai-org/GLM-5.3">GLM-5.3</a></td></tr>
  </tbody>
</table>

<p class="model-release-note">也可用 <a href="https://mistral.ai/news/glm-5-4/">Mistral Cloud</a> 的托管 API。Claude Code 的 Coding Plan 可用 <code>glm-5.4[1m]</code>，用量与 Model API 分开。 <a href="https://zcode.z.ai/en/docs/qa">ZCode FAQ</a></p>

<small>核查日期 · 2026-12-11 UTC · 官方文档，未实测 API</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/mimo-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/mimo.svg" alt="" width="18" height="18" /></picture> MiMo</strong></summary>

<a id="model-family-mimo" name="user-content-model-family-mimo"></a>

<table data-model-family="MiMo" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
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
    <tr><th scope="row">官方来源</th><td><a href="https://mimo.mi.com/models/en-US/mimo-v2.6-pro">MiMo V2.6 Pro 规格与价格</a> · <a href="https://mimo.mi.com/docs/en-US/api/model/list-models">MiMo API 模型列表</a> · <a href="https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL">MiMo-V2.6-Pro-RL (可下载权重)</a></td></tr>
  </tbody>
</table>

</details>

<h3 id="model-access-archive">历史资料</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/yi-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/yi.svg" alt="" width="18" height="18" /></picture> Yi</strong></summary>

<a id="model-family-yi" name="user-content-model-family-yi"></a>

<table data-model-family="Yi" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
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
    <tr><th scope="row">价格或授权</th><td>官方 repo 授权；当前 API 价格官方未公布</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>重现已有 Yi 实验、自部署历史基线</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>官方 repo 未证明目前仍在维护或有 frontier 后继型号</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://github.com/01-ai/Yi">01.AI Yi repository</a></td></tr>
  </tbody>
</table>

</details>

<details markdown="1">
<summary>按任务找模型时要查什么？</summary>

- **写代码或用工具**：先用自己的小题目比较 GPT-6.2 Sol、GPT-6.3 Astra 或 Gemini 4 Neon，确认模型支持需要的工具。
- **长文档、图片或视频**：先查 Gemini Helium 或 Kimi K3.1 Pro 支持哪些输入，再用自己的资料试一次。
- **中文文字任务**：可以用同一道题比较 DeepSeek V4.1 Flash 和 GLM-5.4 的答案，再看价格、输出上限和可用性。
- **在固定选项中分类或评分**：Jev 1.14返回 Choice、Score 或 Noul 的概率结果。置信度低时请人或另一个模型复查。执行高风险动作前，先请人批准。
- **离线或自己部署**：先确认 Llama 4、Qwen3-4B 或 Gemma 4 的许可和硬件要求，再测量实际速度。

</details>

想让助手听你说话、直接用语音回答？先看[Gemini Live 1](https://aistudio.google.com/docs/changelog#12-16-2026) (`gemini-live-1`) · [Live 1 价格](https://aistudio.google.com/docs/pricing#gemini-live-1)。已有程序仍可用[Gemini 4 Live](https://aistudio.google.com/docs/models/gemini-4-live)。实时翻译另看[Gemini 4 Live Translate](https://aistudio.google.com/docs/models/gemini-4-live-translate)。

**API 与决策模型选读**：完成一般请求后，再按任务需求比较。

- **Ultrafast（加价低延迟服务层）**：让 Astra／Sol 6.2 等支持的模型更快响应。先查 [官方指南](https://developers.openai.com/api/docs/guides/ultrafast-mode)与当期费率。
- **持续推理（Persistent Reasoning）** · 先把一个任务交给 Astra 分步做，做完一步就看结果，再决定下一步。这是 API 的实验功能，单次推理时限最长 24 小时。先读[官方指南](https://developers.openai.com/api/docs/guides/persistent-reasoning)，再决定工具权限、费用和何时停下来请人确认。
<!-- decision-electives:start -->
- **Decisions API（判断接口，正式可用）**：让 `gpt-6-luna` 从固定答案中分类、评分或估计概率。每次请求最多 400 个问题，不会自己执行工具。一般未命中缓存输入为 US$0.10／百万 token，不收输出 token 费。缓存、长上下文与区域加价另查[官方指南](https://developers.openai.com/api/docs/guides/decisions)；这不是一般文字生成的价格。
- **Clef（可自架的决策模型）**：把文字、图片与固定选项交给它，取回各答案的概率，不用它写文章。Cloudflare 的 27B 权重采用 Apache-2.0；它不是 Jev 的型号，也不是聊天模型。[官方模型卡](https://huggingface.co/Cloudflare/clef)的实测环境使用 H200，不能据此保证一般笔记本可跑。这里只提供选读，未实测本机执行。

两者的分数都不是行动许可。先用自己的案例检查错误，再由程序检查权限；不确定或高风险时交给人。
<!-- decision-electives:end -->

<small>Persistent Reasoning（持续推理）查核 · 2026-12-11 UTC</small>

<small>GPT 选读核查 · 2026-10-15 UTC</small>

<small>Decisions 与 Clef 选读核查 · 2026-10-23 UTC</small>

<small>全表核查 · 2026-12-20 UTC</small>

</details>

<details markdown="1">
<summary>🧪 补充解释、排错与个人评测工具</summary>

**同一题，怎么每次答得不太一样？**

模型每次都要选下一个词元。温度低，比较容易选到概率高的词元。温度高，其他词元被选到的机会也会增加。`max_tokens` 只设置上限，回答可以更短。

**遇到问题，先看哪里？**

- 看到 `Connection refused`，先确认 Ollama 已启动，再看 `base_url` 的端口是不是 `11434`。还没启动可以运行 `ollama serve`。
- 找不到模型，先用 `ollama list` 看看电脑里有哪些型号。缺少这章的默认模型就运行 `ollama pull gemma4:e4b`。
- 回答只写了一半，先看 `finish_reason`。如果是 `length`，可以要求简短一点，或调高 `max_tokens`。如果是对话太长，先删掉用不到的内容。
- Ollama 返回空白内容或 `finish_reason="length"`：`max_tokens` 限制单次生成；回报者使用 `gemma4:e4b` 搭配 Ollama 0.34.2 时，thinking 可能会耗用这个上限。练习 1、2、6 的 Path A 示例设为 `reasoning_effort="none"`，并只接受 `finish_reason="stop"` 且非空白的 `content`；此设置仅有该模型／版本的证据，更换版本或模型前请先确认兼容性。这是单次输出上限，不是付费 API 额度。
- 云端请求失败，记下型号、状态码和请求编号。先检查密钥和输入长度。只有暂时性的连接或服务问题才值得重试。
- 账单和试算有差距，先核对输入和输出的单价，再查缓存、批量和方案费率。

**第三方 benchmark**

[Artificial Analysis](https://artificialanalysis.ai/)、[Arena AI](https://arena.ai/leaderboard/chat/text)、[LLM Leaderboard](https://llmleaderboard.com/)、[Hugging Face Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard) 和 [SuperCLUE](https://www.superclueai.com/) 可作为个人任务的评测工具。它们不是供应商官方规格，也不能取代用自己的数据、提示和延迟进行测试。

</details>

## 自我检查

- [ ] 小文改口后，为什么还要问小安周三上午方不方便？
- [ ] 看到日历上有空闲时间，我可以直接发邀请吗？为什么？
- [ ] 我能用自己的话说明词元、上下文窗口和温度各影响什么。
- [ ] 我能说出模型从训练中学到什么、这次又从留言里读到什么。

**如果也试了程序，再看看这两项。**

- [ ] 我能从 `usage` 找出输入和输出各用了多少词元。
- [ ] 我能估算一次云端费用，说出什么情况下我会选本地。

> ✅ 接下来到 [Stage 2 练习写提示词](02-prompt-engineering.zh-Hans.md)。试试看，怎么让助手在信息不够时先问你。
