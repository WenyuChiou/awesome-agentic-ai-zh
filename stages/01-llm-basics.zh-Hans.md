# Stage 1 — 认识语言模型

<a id="stage-1--llm-基础llm-basics" name="user-content-stage-1--llm-基础llm-basics"></a>

> [繁體中文](./01-llm-basics.md) | [English](./01-llm-basics.en.md) | **简体中文**

小安、小美和小文想开会，群里只有两个人回复。能确定三个人什么时候都有空吗？

你把消息发给 ChatGPT、Claude 或 Gemini 时，背后的**大型语言模型**会读取文字，再一小段一小段写出回答。它的英文全名是 **Large Language Model（LLM）**。

<!-- freshness: canonical=stages/01-llm-basics.md; verified_on=2026-09-22; scope=models,pricing,availability,deprecations,model-lifecycle; max_age_days=90 -->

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
用一句话回答。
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

小文原来说“周二下午也可以”。这次他说周二有课。开一个新对话，把下面这段贴给 AI。

```text
小安：周二下午有空。
小美：周二下午或周三上午都行。
小文：周二下午有课，周三上午有空。

只看这三则留言，
能确定三个人什么时候都有空吗？
如果还不能，请告诉我该问谁，
并帮我写一句话问他。
```

**先看 AI 有没有直接约周三。** 小美和小文周三上午可以，小安只说了周二的事。你还得问他一句。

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

回到最早那两则留言。小安和小美周二下午都有空，还差小文的回复。

## Agent 怎样帮我做事？

如果小文一直没回复，还有别的办法吗？如果有权查看三人的日历，你可以请 **Agent（能使用工具的 AI 助手）** 帮忙查空闲时间。

- **Model（模型）** 看手上的信息，判断下一步。例如，还需要查谁的日历？
- **Harness（执行架构）** 提供工具、管好权限，把查到的结果交回模型，也负责在需要时暂停或停止。

可以用 **Model + Harness** 记住这两个部分。

**执行前先确认权限。** 这次只允许助手查看空闲时间。假设查到三人周二下午都有空，助手就把时间列给你。发邀请是另一步，要先征得你的同意。

你问：“台北现在多少度？”光看这句话，模型不知道现在的气温。如果你的程序接了天气工具，模型可以请它帮忙查。程序先确认这个工具可以用、城市也填好了，才去查，再把气温交给模型回答你。[到 Stage 3 试一次](./03-tool-use-and-hello-agent.zh-Hans.md)。

**Prompt（提示词）** 告诉模型任务和规则。**Tools（工具）** 可以查资料或执行动作。**Memory（记忆）** 保存之后会用到的信息。**RAG**（Retrieval-Augmented Generation，检索增强生成）先找资料，再让模型用找到的资料回答。

![从数据、预训练、后训练到推理。右侧列出 Agent 系统可搭配的提示词、RAG、记忆、工具与执行架构。](../resources/diagrams/model-lifecycle-to-agent.zh-Hans.png)

图的左边先讲模型怎样学习。**推理**是用训练好的模型回答问题。图右边接着说明，Agent 怎样用这个模型和工具做事。用工具做事通常不会改变模型权重。

<a id="常见的-ai-agent-有哪些" name="user-content-常见的-ai-agent-有哪些"></a>

### Agent 可以帮你做哪些事？

同一个 Agent 可以帮你做不只一种事。

<div class="reader-route-table" role="region" tabindex="0" aria-label="四种常见的 Agent 用途" markdown="1">

| 常见用途 | 例如请它做什么？ |
| :--- | :--- |
| **个人 Agent（Personal Agent）** | 查日历找空闲时间，等你点头再发邀请。 |
| **软件开发 Agent（Coding Agent）** | 修一个代码错误，再运行测试确认。 |
| **研究 Agent（Research Agent）** | 找几个资料来源，核对后整理要点，附上链接。 |
| **业务流程 Agent（Business Workflow Agent）** | 把客服问题分给合适的团队，拿不准时交给同事。 |

</div>

## 第一次练习怎样开始？

**用现成的助手**，试完上面的两次对话，就可以去 [Stage 2 练习怎么问](02-prompt-engineering.zh-Hans.md)。想按自己的时间学，可以[请助手制定学习计划](../resources/study-plan.zh-Hans.md)。

**想用程序问模型**，就通过 **API**（Application Programming Interface，应用程序接口）发送问题。下面两种方法选一种。

- **在自己的电脑运行一次**：[练习 1 · 本地 Ollama](#user-content-practice-1-local)。这条路没有供应商的模型 API 费用。
- **用已有的云端 API 密钥运行一次**：[练习 1 · 云端 Anthropic](#user-content-practice-1-cloud)。先确认费率。

收到回答后，查看响应里的 `usage`，找出这次输入和输出各用了多少个 token。想比较其他型号，再[查模型规格](#user-content-model-reference)。

## 🚪 进入条件

用程序做练习前，先确认要装什么、会不会花钱。用本地 Ollama 就不需要云端密钥。

<details markdown="1">
<summary>🧭 展开时间、先备、环境与预算</summary>

**时间与先备**

程序练习约需 5–8 小时，可以分一周完成。还不会运行 Python，就先做 [Stage 0 的小工具](00-foundations.zh-Hans.md#first-local-exercise)。想了解程序怎么发送请求，可以再看 HTTP 和 REST。

**环境**

Path A 需要 [Ollama](https://ollama.com)、`pip install openai` 和 `ollama pull gemma4:e4b`。低内存机器可以改用 `gemma4:e2b`。Stage 3 之后的工具调用练习使用 `qwen2.5:3b`；不要把这个 tag 混到本章的聊天示例中。Path B 需要 `pip install anthropic` 和 `ANTHROPIC_API_KEY`。

**预算**

本地路径每次调用成本为 $0（仍会消耗电力和时间）。每个练习运行 3–5 次时，云端总额会随提示长度和型号变化；从每次响应的 `usage` 计算，再乘以计划次数。下面每个练习都给出单次预算提醒和阶段预算方法；这只是教学估算，不是账单保证。

</details>

## 📚 必修阅读

先看 1–3，了解模型怎么学、怎么选。需要查型号、token（词元）或本地设置时，再看 4–7。

1. [OpenAI：模型如何开发](https://openai.com/policies/how-chatgpt-and-our-foundation-models-are-developed/) — 数据、训练与模型之间的关系。
2. [Google Machine Learning：LLM 调整](https://developers.google.com/machine-learning/crash-course/llm/tuning) — 分清 Prompt Engineering、Fine-tuning 与 Distillation 的边界。
3. [Anthropic Claude 模型总览](https://platform.claude.com/docs/en/models/overview) — 型号、context 和价格入口。
4. [OpenAI API 模型](https://developers.openai.com/api/docs/models) — 型号与计价字段。
5. [Google Gemini 模型](https://ai.google.dev/gemini-api/docs/models) — GA／Preview 状态与 context。
6. [Hugging Face LLM Course：Tokenizers](https://huggingface.co/learn/llm-course/chapter6/1) — tokenizer 如何切分文本。
7. [Ollama 官方网站](https://ollama.com) — 安装和运行本地模型。

## 🛠 动手练习

### 练习 1：LLM API（hello world）

**成果：** 用程序取得模型的回答，再从 `usage` 读出输出 token。

**单次预算。** Ollama 的模型 API 费用是 $0。使用 Anthropic Haiku 5.5 时，按这次的输入和输出用量计费。提示长度不超过 100K token 时，费率是 `$0.10/$0.50`。超过时是 `$0.50/$2.50`，两组都是每百万 token 的输入／输出美元费率。

**阶段预算。** 本地反复运行仍为 $0。云端累加 3–5 次的实际费用。

示例用 **SDK**（Software Development Kit，开发工具包）帮助程序发送请求。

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

**成果：** 重复发送同一个提示，观察语言、temperature 和输出长度如何改变 token 用量。单次预算：Ollama $0；Anthropic Haiku 按该次 input／output usage 与官方费率计算。阶段预算：本地为 $0；Path B 累加 3–5 组重复测试的实际 `usage`。

<details markdown="1" open>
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
import sys, statistics
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

client = anthropic.Anthropic()
PROMPTS = {"中文": "用一句话描述一只猫在做什么。", "English": "Describe in one sentence what a cat is doing."}

for label, prompt in PROMPTS.items():
    output_tokens = []
    for _ in range(20):
        msg = client.messages.create(model="claude-haiku-4-5", max_tokens=80, temperature=1.0,
                                     messages=[{"role": "user", "content": prompt}])
        output_tokens.append(msg.usage.output_tokens)
    print(f"[{label}] input={msg.usage.input_tokens} output min/max/mean={min(output_tokens)}/{max(output_tokens)}/{sum(output_tokens)/len(output_tokens):.1f}")
```

Anthropic 调用使用 `client.messages.create()`、`usage.input_tokens` 和 content block，这些字段与 Ollama 的 OpenAI-compatible 形状不同。请用返回的 token 数计算本次成本。

</details>

### 练习 3：Pricing / Latency

**成果：** 分别测量同一个小任务的 token 成本与等待时间。单次预算：Ollama $0；Anthropic Haiku 按本次 input／output usage 与官方费率计算。阶段预算：本地为 $0；Path B 先运行 1 次取得实际数量，再乘以计划次数。

<details markdown="1" open>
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

挑 3–5 段你有权使用的文本，写一个小型命令行工具，让本地 Ollama 和一个 Anthropic 模型分别为每一段写摘要。记下每次的输入和输出 token 数、等待时间和估计费用。用同一张检查表核对每份摘要漏了哪些重要事实，再决定哪个模型适合你。这个项目用得到本章的三个核心概念，还不用学 RAG 或 Agent。

<details markdown="1">
<summary>📦 Capstone 验收清单与其他 Project 入口</summary>

完成后应能展示：

- 同一输入的两条路径与模型名称。
- 每次调用的 input／output token、延迟与单次成本。
- 固定的质量检查表，而不是只凭主观印象选模型。
- 何时使用本地、何时接受云端成本，以及 context 不足时如何分批。

下面的表格保留本章原有的 17 个延伸入口。它们是选读资源，不是本章必做项目。推荐度是编辑判断，不是 GitHub 热度：`⭐⭐⭐⭐⭐` 代表跳过会卡住；本表都是补充入口，所以如实使用 `⭐⭐⭐⭐`、`⭐⭐⭐` 或历史参考的 `⭐⭐`，不列会变化的 stars。

<table align="center">
  <thead><tr><th scope="col">分类</th><th scope="col">资源</th><th scope="col">入口</th><th scope="col">推荐度</th><th scope="col">用途／状态</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方 API 入门</th><td>Anthropic Cookbook</td><td><a href="https://github.com/anthropics/claude-cookbooks">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Claude API notebook，可查 tool use、batch 和 prompt cache。</td></tr>
    <tr><td>Anthropic Courses</td><td><a href="https://github.com/anthropics/courses">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>已归档的官方课程；可看旧示例，动手时请对照下方现行 API Quickstart。</td></tr>
    <tr><td>OpenAI Cookbook</td><td><a href="https://github.com/openai/openai-cookbook">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>OpenAI API、structured output 和 function calling 示例。</td></tr>
    <tr><td>Anthropic Claude API Quickstart</td><td><a href="https://platform.claude.com/docs/en/get-started">官方文档</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>快速完成第一次 Claude API 调用。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">中文教材</th><td>datawhalechina/happy-llm</td><td><a href="https://github.com/datawhalechina/happy-llm">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>用中文理解 LLM 原理和训练流程。</td></tr>
    <tr><td>datawhalechina/llm-universe</td><td><a href="https://github.com/datawhalechina/llm-universe">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>从 API 基础延伸到知识库和 RAG。</td></tr>
    <tr><td>datawhalechina/llm-cookbook</td><td><a href="https://github.com/datawhalechina/llm-cookbook">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Andrew Ng 课程的中文改编，更新速度较慢。</td></tr>
    <tr><td>jingyaogong/minimind</td><td><a href="https://github.com/jingyaogong/minimind">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>从零实现小型模型训练，Apache-2.0。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">英文课程</th><td>Hugging Face — LLM Course</td><td><a href="https://huggingface.co/learn/llm-course/chapter1/1">课程</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Transformer、tokenizer 与 Hugging Face 生态。</td></tr>
    <tr><td>LangChain Academy</td><td><a href="https://academy.langchain.com/">课程</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>官方免费课程，包含 RAG 与 agent。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">本地运行</th><td>ollama/ollama</td><td><a href="https://github.com/ollama/ollama">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>本章 Path A 的本地运行入口。</td></tr>
    <tr><td>ggml-org/llama.cpp</td><td><a href="https://github.com/ggml-org/llama.cpp">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>理解量化和本地推理底层。</td></tr>
    <tr><td>mudler/LocalAI</td><td><a href="https://github.com/mudler/LocalAI">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>提供 OpenAI 兼容的 self-host 服务。</td></tr>
    <tr><td>ml-explore/mlx</td><td><a href="https://github.com/ml-explore/mlx">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Apple Silicon 的机器学习框架。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">从零理解</th><td>Karpathy — Let's build GPT from scratch</td><td><a href="https://www.youtube.com/watch?v=kCc8FmEb1nY">视频</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>用 PyTorch 从零构建 GPT。</td></tr>
    <tr><td>rasbt/LLMs-from-scratch</td><td><a href="https://github.com/rasbt/LLMs-from-scratch">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>用代码深入 tokenizer、attention 和训练。</td></tr>
    <tr><td>karpathy/LLM101n</td><td><a href="https://github.com/karpathy/LLM101n">GitHub</a></td><td align="center" valign="middle">⭐⭐</td><td>已归档的课程大纲，属于历史参考，不是现行教学。</td></tr>
  </tbody>
</table>

**其他 Project（按难度）**

- 入门：多语言 token 计数器、单句摘要器、temperature 对照表。
- 中阶：跨供应商 prompt 评测器、错误重试包装器、本地模型延迟仪表板。
- 延伸：小型文档分批摘要流程、可配置模型路由器、隐私数据的本地推理服务。

</details>

### 练习 4：Cross-Provider 比较

**成果：** 用同一个提示比较不同供应商的输出，记录差异，不把单次结果当成排名。单次预算：Path A Ollama $0；Path B 按三家 API 的实际 token 计费。阶段预算：本地为 $0；云端先各运行 1 次，再按 3–5 组评测估算。

<details markdown="1">
<summary>🔬 练习 4 详细路径（选做）</summary>

- **Path A（Ollama，主要练习）：** 使用 [`examples/stage-1/04-cross-provider/`](../examples/stage-1/04-cross-provider/) 的 Ollama 调用，先建立本地基线。
- **Path B（Anthropic，可选）：** 在同一数据集加入 Anthropic SDK；如果也加入 OpenAI／Google，分别记录型号、参数、token 和失败情况。
- 比较回答风格、长度、格式遵守度和事实遗漏；把结果视为你的任务小评测，不是官方规格或普遍排名。

这个 starter 包含三家 SDK 的并行调用，缺少某家 key 时会跳过；它是 illustrative 示例，不是 chapter-length 教程。

</details>

### 练习 5：Error Handling

**成果：** 为错误分类、重试和停止条件写出可测试的处理流程。单次预算：Path A Ollama $0；Path B 只使用 mock 时没有 API 费用。阶段预算：本地与 mock 测试为 $0；若加入云端集成测试，限制为 1–2 次并累加实际 token 成本。

<details markdown="1">
<summary>🧰 练习 5 详细路径（选做）</summary>

- **Path A（Ollama，主要练习）：** 先在 [`examples/stage-1/05-error-handling/`](../examples/stage-1/05-error-handling/) 运行 mock-based test，再用本地端点观察可恢复的网络错误。
- **Path B（Anthropic，可选）：** 用 Anthropic SDK 的异常类型接上同一 retry wrapper；API key 错误和 context 过长不应无限重试。
- 至少覆盖错误 API key、提示过长和网络中断；exponential backoff 要有上限和明确的最大尝试次数。

这个 starter 不需要真的断网就能验证重试逻辑；它是 illustrative 示例，不是 chapter-length 教程。

</details>

### 练习 6：Local LLM

**成果：** 在自己的电脑上启动 Ollama，并通过 OpenAI-compatible API 调用本地模型。单次预算：Ollama $0（另有硬件电力成本）；Path B 按实际 token 计费。阶段预算：本地练习为 $0；若用 Anthropic 做一次质量对照，限制为 1–3 次并记录 usage。

**进阶选读（未实测）：** [Inkling 2 Mini](https://thinkingmachines.ai/model-card/inkling-2-mini/) 以 Apache 2.0 发布权重（许可核查：2026-12-01 UTC），支持文字和图片输入、文字输出。可比较多模态部署成本，不取代 Ollama 入门模型。

<details markdown="1">
<summary>🦙 练习 6 详细路径（选做）</summary>

**Path A（Ollama，主要可运行路径）：**

```bash
# 1. 安装 Ollama：https://ollama.com
ollama pull qwen2.5:3b
ollama serve  # 默认 port 11434
```

```python
# 需要：pip install openai
# 运行前：Ollama 已启动，qwen2.5:3b 已下载
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # Ollama 不检查这个占位值
)

r = client.chat.completions.create(
    model="qwen2.5:3b",
    messages=[{"role": "user", "content": "用 3 句话介绍什么是 ReAct。"}],
)

text = r.choices[0].message.content
print("响应：", text)

# === 自我验证 ===
assert len(text) > 10, "响应太短，Ollama 可能没有启动"
print("✅ 练习 6 通过 — 本地 Ollama 已能通过 OpenAI-compatible API 调用")
print("💡 本次调用为 $0（不含电费）")
```

**Path B（Anthropic，可选）：** 把同一个 ReAct 提示发送到 `claude-haiku-4-5`，保存响应和 `msg.usage`，再与 Path A 的格式遵守度、延迟和成本比较。不要把云端结果当成本地模型的规格保证。

没有 Ollama 时，可以把 `base_url` 换成 [LM Studio](https://lmstudio.ai)（`http://localhost:1234/v1`）或 [vLLM](https://github.com/vllm-project/vllm) endpoint；接口相同，但模型 tag 和硬件需求需要重新确认。

</details>

<a id="场景式模型选择器" name="user-content-场景式模型选择器"></a>
<a id="模型在哪里运行" name="user-content-模型在哪里运行"></a>

### 查模型规格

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
| <a href="#user-content-model-family-deepseek"><strong>DeepSeek V4.1 Flash 1017</strong></a> | DeepSeek 家族的可下载版本。 |

</div>

**云端 API（通过网络使用供应商的模型）**

<div class="reader-model-picker" markdown="1">

| 型号 | 先知道什么 |
| :--- | :--- |
| <a href="#user-content-model-family-claude"><strong>Claude Haiku 5.5</strong></a> · <a href="#user-content-model-family-claude"><strong>Claude Opus 5.5</strong></a> | Haiku 可用来做本章练习。较难的任务再比较 Opus（高阶）。 |
| <a href="#user-content-model-family-gpt"><strong>GPT-6.2 Sol</strong></a> · <a href="#user-content-model-family-gpt"><strong>GPT-6.3 Astra</strong></a> | 一般任务可以先试 Sol。较难的任务再比较 Astra（高阶）。 |
| <a href="#user-content-model-family-gemini"><strong>Gemini 4 Hydrogen</strong></a> · <a href="#user-content-model-family-gemini"><strong>Gemini 4 Neon</strong></a> · <a href="#user-content-model-family-gemini"><strong>Gemini 4 Carbon</strong></a> | 先查模型支持哪些输入。较难的任务再比较 Carbon（高阶）。 |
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
    <tr><th scope="row">价格或授权</th><td>Gemma 4 Terms／license；不是 Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>Edge、本地与受限硬件实验</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>需逐项阅读授权条款；硬件需求按型号变化</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://ai.google.dev/gemma/docs/core">Gemma 核心文档</a> · <a href="https://ai.google.dev/gemma/terms">Gemma Terms</a></td></tr>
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
    <tr><th scope="row">限制</th><td>Scout 需要 H100 级硬件；授权不是 Apache／MIT</td></tr>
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

<small>核查日期 · 2026-12-11 UTC · Astra 6.3 API 与价格 · 其他 GPT 型号 2026-10-26／2026-11-19 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/gemini.svg" alt="" width="18" height="18" /> Gemini</strong></summary>

<a id="model-family-gemini" name="user-content-model-family-gemini"></a>

<table data-model-family="Gemini" align="center">
  <thead><tr><th scope="col">字段</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">目前推荐型号</th><td>Gemini 4 Hydrogen（<code>gemini-4-hydrogen</code>）</td></tr>
    <tr><td>Gemini 4 Neon（<code>gemini-4-neon</code>）</td></tr>
    <tr><td>Gemini 4 Carbon（<code>gemini-4-carbon</code>）</td></tr>
    <tr><td>Gemini 3.8 Flash</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">状态</th><td>Hydrogen：stable。AI Studio／Gemini API 有免费与付费层。配额因 project、model 与 tier 而异。账号可用性须另查。</td></tr>
    <tr><td>Neon／Carbon：正式可用，无免费层。Carbon 自 2026-11-10 开放付费 API。</td></tr>
    <tr><td>Flash：正式可用。</td></tr>
    <tr><td>退场提醒。 Google 已宣布停用 Gemini 4 Argon（<code>gemini-4-argon</code>）。从 2026-12-15 起，AI Studio 不再提供该选项。旧 API 请求会转到 Gemini 4 Carbon，并按 Carbon 计费。<a href="https://aistudio.google.com/docs/changelog#12-01-2026">官方迁移公告</a></td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Context</th><td>Flash：1,048,576 context／65,536 最大输出。</td></tr>
    <tr><td>Carbon：输入与输出共用 1,048,576 token。默认同步输出上限 65,536。</td></tr>
    <tr><td>Neon：输入与输出共用 1,048,576 token。默认同步输出上限 65,536。</td></tr>
    <tr><td>Hydrogen：1,048,576 tokens 为输入、thinking 与输出共用的统一窗口。默认同步上限 65,536 含 thinking＋输出。Long decode 须提高 max_output_tokens。配合 background execution 或 client-side continuation。仍受共用窗口限制。</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">价格或授权</th><td>Standard API，每百万 token（US$）。按各行标示读取价格。</td></tr>
    <tr><td>Hydrogen Standard：每百万 tokens 输入／输出（含 thinking）$1.50/$7.50。隐式缓存输入 $0.075。工具费另计。</td></tr>
    <tr><td>Neon：输入／缓存／输出 $3/$0.15/$15。</td></tr>
    <tr><td>Carbon 至 2026-11-30：输入／缓存／输出 $2/$0.10/$10。</td></tr>
    <tr><td>Carbon 自 2026-12-01：输入／缓存／输出 $4/$0.20/$20。</td></tr>
    <tr><td>每百万 token，US$。Flash：2026-12-31 前输入／输出 $0.75/$3.75。</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">适合做什么</th><td>Hydrogen：多模态输入、文本输出。支持 function calling 与 structured outputs。作为 Agent 比较选项。官方动态／未实测参考。</td></tr>
    <tr><td>Carbon 适合长时间、多步骤的编程工作。</td></tr>
    <tr><td>Neon 适合较复杂的编程或分析，兼顾完成速度。</td></tr>
    <tr><td>Flash 用于多模态与 Agent 练习。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">限制</th><td>需要长输出时，先查型号是否支持 long decode 与 1M 共用窗口。</td></tr>
    <tr><td>Carbon／Neon 只支持自动缓存。输出费含推理 token，工具可能另计费。</td></tr>
    <tr><td>本章仍先用本机模型练习。</td></tr>
    <tr><td>Hydrogen 仅支持 implicit caching。不支持 explicit caching、Live API 或图片／音频生成。免费层内容可用于产品改进。Standard 付费层不使用，详见条款。</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">官方来源</th><td><a href="https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash">Gemini 3.8 Flash</a> · <a href="https://ai.google.dev/gemini-api/docs/pricing">Gemini API 定价</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-carbon">Carbon 规格</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/">正式开放</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-neon">Neon 规格</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/">发布公告</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-hydrogen">Hydrogen specs</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-4-hydrogen">Hydrogen pricing</a> · <a href="https://aistudio.google.com/docs/whats-new-gemini-4-hydrogen">Hydrogen migration</a> · <a href="https://aistudio.google.com/docs/terms">Terms</a> · <a href="https://aistudio.google.com/docs/rate-limits">Rate limits</a> · <a href="https://aistudio.google.com/docs/long-decode">Long decode</a></td></tr>
  </tbody>
</table>

<small>核查日期 · Gemini 家族 2026-10-29 UTC · Hydrogen 2026-11-15 UTC · Neon／Carbon 2026-11-19 UTC · Argon 退役与语音模型 2026-12-03 UTC</small>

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
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">当前推荐型号</th><td>TypeSafe direct：稳定 Jev 1.13（<code>jev-1.13.0</code>／<code>jev-latest</code>）</td></tr>
    <tr><td>Preview Jev 1.14（<code>jev-1.14.0</code>／<code>jev-preview</code>）</td></tr>
    <tr><td>Cloudflare route：<code>typesafe/jev</code></td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>1.13：正式模型；1.14：Preview。服务仍为 Early access</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>TypeSafe direct：64K／request，<code>state</code> 加最长 question 上限 32K。Cloudflare route：32K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>TypeSafe direct：US$0.042／百万 input token，output 不计费。Cloudflare route：以 Cloudflare dashboard 为准</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>固定选项分类、路由、rubric 评分与 guardrail 判断</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>不生成自由文本；概率不等于正确。程序与 Eval 决定门槛、权限与 fallback。262K 长 context 与图片须另启用，属 experimental，不是默认</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://docs.typesafe.ai/models">TypeSafe 模型规格</a> · <a href="https://docs.typesafe.ai/introduction">Jev 入门</a> · <a href="https://typesafe.ai/blog/introducing-system-one-models-and-jev">Early access 公告</a> · <a href="https://developers.cloudflare.com/ai/models/typesafe/jev/">Cloudflare route</a> · <a href="https://docs.typesafe.ai/images">图片限制</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2026-10-15 UTC</small>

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
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">当前推荐型号</th><td>V4.1 Flash 1017（<code>deepseek-flash</code>）</td></tr>
    <tr><td>V4 Pro 0813（<code>deepseek-v4-pro</code>）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>两者 API 正式可用；Flash 1017 另有开放权重。旧 V4 Flash 已退役。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M context／384K 最大输出</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td><p>美元（US$）／每百万 token；以下依尖峰／离峰列。</p><p>Flash 未命中快取输入 US$0.30/$0.15、输出 US$1.20/$0.60、快取命中输入 US$0.006/$0.003。</p><p>Pro 未命中快取输入 US$1.32/$0.66、输出 US$3.96/$1.98、快取命中输入 US$0.044/$0.022。</p><p>Flash 1017 开放权重为 MIT；自架硬件与执行费另计。</p></td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>推理、编程与大量 token 任务</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td><p>旧 <code>deepseek-v4-flash</code> 仍导向 Flash 1017。旧 <code>deepseek-v4-flash-vision-exp</code> 同样导向新版。旧名可用，不代表旧模型仍在服务。</p><p>峰值：周一至五 UTC 01:00–04:00、06:00–10:00。中国公众假期不算峰值；其余时间为离峰。</p><p>Flash 1017 权重是大型模型，不当作一般笔记本的起手式。</p></td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://api-docs.deepseek.com/quick_start/pricing/">DeepSeek 模型与价格</a> · <a href="https://api-docs.deepseek.com/updates/">更新记录</a> · <a href="https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017">Flash 1017 官方权重</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2026-10-23 UTC</small>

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
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">当前推荐型号</th><td>MiniMax M4（<code>MiniMax-M4</code>）</td></tr>
    <tr><td>MiniMax M3.1 Flash（<code>MiniMax-M3.1-Flash</code>）</td></tr>
    <tr><td>MiniMax M3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>M4／M3.1 Flash：MiniMax API 可用<br />M3：旧版 API，也提供开放权重</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>M4／M3：1M token。M3.1 Flash：以端点文档为准</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">价格或授权</th><td>每百万输入／缓存读取／输出 token</td></tr>
    <tr><td>M4：US$0.80/$0.05/$3.10</td></tr>
    <tr><td>M3.1 Flash：US$0.15/$0.015/$0.60</td></tr>
    <tr><td>M3 权重采用 MiniMax Community License</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>M4：多步编程或视觉任务。M3.1 Flash：反复处理简单文本任务。M3：需要自行部署时比较</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>M4 权重仍待发布。自行部署或分发 M3 权重前先读许可</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://platform.minimax.io/docs/pricing/overview">MiniMax API</a> · <a href="https://www.minimax.io/blog/m4">MiniMax M4</a> · <a href="https://huggingface.co/MiniMaxAI/MiniMax-M3">MiniMax M3</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2026-12-11 UTC · 官方文档，未实测 API</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/muse.webp" alt="" width="18" height="18" /> Muse</strong></summary>

<a id="model-family-muse" name="user-content-model-family-muse"></a>

<table data-model-family="Muse" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">当前推荐型号</th><td>Muse Wonder（<code>muse-wonder-1.0</code>）</td></tr>
    <tr><td>Muse Spark 1.3（<code>muse-spark-1.3</code>／<code>muse-spark-1.3-contributor</code>）</td></tr>
    <tr><td>Muse Ember 1.1（<code>muse-ember-1.1</code>）</td></tr>
    <tr><td>Muse Glimmer 30B</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>Wonder／Spark：Preview API；Ember：API 可用（仅 Standard 模式）；Glimmer：开放权重</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Wonder／Spark／Ember：1,048,576；Glimmer：131K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>每百万输入／cache hit／输出 token。Wonder Standard：US$4/$0.20/$20。Spark Standard：US$1.25/$0.15/$4.25。Spark Contributor：US$0.10/$0.002/$0.20，允许 Meta 用内容训练模型。Glimmer：Apache 2.0<br />Ember 1.1 Standard：US$0.07/$0.002/$0.35。长输入不加价</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>Wonder 比较长任务与多文件编程工作。Spark 做较聚焦的云端工作；Glimmer 做本地 Agent。Ember 可用来反复做分类、提取字段或调用工具。</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>产品 Muse、API 模型、开放权重是不同东西。Wonder API 没有 Contributor。Wonder Full 只在特定 Muse Code 订阅提供，不能用 max effort 取得。Spark 1.3 音频支持仍不完整</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://dev.meta.ai/docs/models">Meta Model API 模型</a> · <a href="https://dev.meta.ai/docs/pricing-rate-limits">价格与数据方案</a> · <a href="https://huggingface.co/meta-models/Muse-Glimmer-30B">Muse Glimmer</a> · <a href="https://dev.meta.ai/docs/muse-ember">Muse Ember</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2026-12-11 UTC · 官方文档，未实测 API</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/mistral.svg" alt="" width="18" height="18" /> Mistral</strong></summary>

<a id="model-family-mistral" name="user-content-model-family-mistral"></a>

<table data-model-family="Mistral" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">当前推荐型号</th><td>Mistral Large 4（<code>mistral-large-4-0</code>）</td></tr>
    <tr><td>Medium 3.5（<code>mistral-medium-3-5-26-04</code>）</td></tr>
    <tr><td>Small 4（<code>mistral-small-4-0-26-03</code>）</td></tr>
    <tr><td>Large 3</td></tr>
    <tr><td>Ministral 3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>Large 4 可通过 Mistral API 使用。权重已于 2026-10-29 发布。Small 4 正式可用。Medium 3.5 已弃用，新项目请选择 Large 4。</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Large 4：1M。Medium 3.5／Small 4：256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>每百万 token，US$。Large 4 输入／cache／输出：US$0.70/$0.07/$2.10；权重采用 Mistral Ecosystem Open-Weight License。Medium 3.5 权重采用 Modified MIT。Small 4：$0.15/$0.60，Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>比较推理、视觉、程序与工具使用。想自部署时，先选已有权重和授权的型号</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td>Large 4 是开放权重，不代表完全开源；经营 Model-as-a-Service 业务的商业使用须另取得授权。自部署须先评估内存与推理环境，不是普通笔记本电脑入门模型。不要把整个家族都当成 Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://docs.mistral.ai/models/mistral-large-4">Large 4 规格与价格</a> · <a href="https://mistral.ai/news/mistral-large-4-oss/">权重发布与授权说明</a> · <a href="https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B">官方模型卡</a> · <a href="https://docs.mistral.ai/resources/release-notes">发布状态</a> · <a href="https://docs.mistral.ai/models/mistral-medium-3-5-26-04">Medium 3.5</a> · <a href="https://docs.mistral.ai/models/mistral-small-4-0-26-03">Small 4</a></td></tr>
  </tbody>
</table>

<small>核查日期 · 2026-11-25 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/hunyuan.svg" alt="" width="18" height="18" /> Hunyuan</strong></summary>

<a id="model-family-hunyuan" name="user-content-model-family-hunyuan"></a>

<table data-model-family="Hunyuan" align="center">
  <thead><tr><th scope="col">栏位</th><th scope="col">内容</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">当前推荐型号</th><td><code>Hy3</code>（TokenHub）</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">状态</th><td>正式可用</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">价格或授权</th><td>API：cache hit／输入／输出分别为 CNY 0.25／1／4，每百万 tokens</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">适合做什么</th><td>中文推理与 Tencent Cloud 整合</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">限制</th><td><code>hy3-preview</code> 已于 2026-08-31 下线；Hy4 仍是 Preview</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">官方来源</th><td><a href="https://cloud.tencent.com/document/product/1823/130051">TokenHub 模型列表</a> · <a href="https://cloud.tencent.com/document/product/1823/130055">TokenHub 定价</a> · <a href="https://cloud.tencent.com/announce/detail/2391">Hy3 迁移公告</a> · <a href="https://huggingface.co/tencent/Hunyuan-A13B-Instruct">Hunyuan-A13B-Instruct (可下载权重)</a></td></tr>
  </tbody>
</table>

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
- **长文档、图片或视频**：先查 Gemini 4 Hydrogen 或 Kimi K3.1 Pro 支持哪些输入，再用自己的资料试一次。
- **中文文字任务**：可以用同一道题比较 DeepSeek V4.1 Flash 和 GLM-5.3 的答案，再看价格、输出上限和可用性。
- **在固定选项中分类或评分**：Jev 1.13（服务 Early access）返回 Choice、Score 或 Noul 的概率结果。置信度低时请人或另一个模型复查。执行高风险动作前，先请人批准。
- **离线或自己部署**：先确认 Llama 4、Qwen3-4B 或 Gemma 4 的许可和硬件要求，再测量实际速度。

</details>

想做会听、能实时用声音回答的 Agent，可选读 [Gemini 4 Live](https://aistudio.google.com/docs/models/gemini-4-live)。要做实时语音翻译，另看 [Gemini 4 Live Translate](https://aistudio.google.com/docs/models/gemini-4-live-translate)。两者使用 Live API，运行前先看[官方价格](https://aistudio.google.com/docs/pricing#gemini-4-live)。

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

<small>全表核查 · 2026-09-22 UTC</small>

</details>

<details markdown="1">
<summary>🧪 补充解释、排错与个人评测工具</summary>

**为什么 temperature 会改变输出**

LLM 每一步都会预测下一个 token 的概率分布，再按设置选出候选。低 temperature 让分布更集中；高 temperature 让不常见的候选也有机会。`max_tokens` 是输出上限，不保证输出长度。这只是帮助理解参数的简化模型，实际行为仍取决于供应商实现。

**常见问题**

- `Connection refused`：确认 `ollama serve` 正在运行，且 `base_url` 的端口是 11434。
- 找不到模型：先运行 `ollama list`，再用 `ollama pull gemma4:e4b` 安装，不要猜 tag。
- 响应被截断：先检查 `finish_reason`，再确认模型的 context window。若 `finish_reason="length"` 且答案未完成，可适度提高 `max_tokens` 或缩短回答要求；若提示与对话历史超出 context window，则缩短输入。
- Ollama 返回空白内容或 `finish_reason="length"`：`max_tokens` 限制单次生成；回报者使用 `gemma4:e4b` 搭配 Ollama 0.34.2 时，thinking 可能会耗用这个上限。两个 Path A 示例设为 `reasoning_effort="none"`，并只接受 `finish_reason="stop"` 且非空白的 `content`；此设置仅有该模型／版本的证据，更换版本或模型前请先确认兼容性。这是单次输出上限，不是付费 API 额度。
- API 失败：先保存型号、状态码和 request id；只重试临时网络／服务错误，先修复认证与 context 错误。
- 成本对不上：输入和输出分别相乘；缓存命中、批处理和方案可能改变实际价格。

**第三方 benchmark**

[Artificial Analysis](https://artificialanalysis.ai/)、[Arena AI](https://arena.ai/leaderboard/chat/text)、[LLM Leaderboard](https://llmleaderboard.com/)、[Hugging Face Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard) 和 [SuperCLUE](https://www.superclueai.com/) 可作为个人任务的评测工具。它们不是供应商官方规格，也不能取代用自己的数据、提示和延迟进行测试。

</details>

## 自我检查

- [ ] 少了小文的回复，我能说出哪两人有空、还缺谁的数据。
- [ ] 我能说明为什么可以查空闲时间，却还不能发邀请。
- [ ] 我能用自己的话说出 token、context window 和 temperature 各影响什么。

**如果你写了程序，再检查这两项。**

- [ ] 我用本地或云端 API 跑完练习 1，能从 `usage` 找到输入和输出 token 数。
- [ ] 我能用这两个数字和云端费率估算费用，说出选本地或云端的理由和限制。

> ✅ 到 [Stage 2 — Prompt Engineering](02-prompt-engineering.zh-Hans.md)，试着把“数据不够就先问我”写进要求。
