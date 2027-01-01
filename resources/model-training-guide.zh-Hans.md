# 模型训练与调整选修指南

> [繁體中文](./model-training-guide.md) | **简体中文** | [English](./model-training-guide.en.md)

> [← 回到 Stage 1](../stages/01-llm-basics.zh-Hans.md)

公司改了请假规定，想让助手答对，得重新训练模型吗？通常不用。先看模型怎么学，再看它回答时能查什么。

<!-- freshness: canonical=resources/model-training-guide.md; verified_on=2026-12-16; scope=model-training,post-training,adaptation,compression,inference; max_age_days=90 -->

## 🧭 先看整条路

1. **Pre-training（预训练）**。模型从大量数据学习语言规律。学到的内容会影响模型里的数值，这些数值叫做**权重**。这时的模型叫做 **Base Model（基础模型）**。
2. **Post-training（后训练）**。再用示范或反馈调整权重，让模型更会照指示做事。这样训练出的模型常叫做 **Instruct Model（指令模型）**。
3. **Inference（推理）**。你问“请假要提早几天申请？”模型根据收到的信息作答。这一步通常不改权重。

图中第 4 格下面列了三种教法。

- **SFT**（Supervised Fine-Tuning）：用好的示范答案教模型模仿。
- **DPO**（Direct Preference Optimization）：从较好、较差的答案配对学习偏好。
- **RLHF**（Reinforcement Learning from Human Feedback）：从人的评价中学习，让模型更常给出符合要求的回答。

**RL**（Reinforcement Learning）：根据奖励学习；奖励也可以来自规则。

**RAG**（Retrieval-Augmented Generation）：先找相关资料，再依资料回答。

回到请假的问题。让助手先查最新规章，再引用条文回答，就能用到新数据。模型加上图左下角的 **Agent 系统**，可以想成 **Model + Harness**。模型判断下一步，**Harness（执行架构）** 提供工具、检查权限并决定何时停下。提示词、查到的文档和记忆都能帮助模型回答，通常不会改变权重。

![上排第 1 到 3 格是数据、预训练和基础模型。第 4 格是后训练，用 SFT、DPO、RLHF 三种方法教。第 5 格是指令模型。右下第 6 格是推理，读这次的问题，写出回答。左下是 Agent 系统，有提示词、先查再答（RAG）、记忆、工具和执行架构，箭头指向推理。](./diagrams/model-lifecycle-to-agent.zh-Hans.png)

<a id="-先认识方法不必先实作"></a>
## 🧩 先认识方法，不必先动手

<table align="center">
<thead><tr><th scope="col">目的</th><th scope="col">方法</th><th scope="col">白话意思</th><th scope="col">会改变权重吗？</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">教模型如何行动</th><td><strong>SFT（Supervised Fine-Tuning）</strong></td><td>把好问题和好答案给模型看，让它模仿。</td><td>会</td></tr>
<tr><td><strong>DPO（Direct Preference Optimization）</strong></td><td>给模型看两个答案，告诉它哪一个更符合偏好。</td><td>会</td></tr>
<tr><td><strong>RLHF（Reinforcement Learning from Human Feedback）/RL（Reinforcement Learning）</strong></td><td>用人类或规则的反馈，让模型学着得到更好的结果。</td><td>会</td></tr>
<tr><td><strong>GRPO（Group Relative Policy Optimization）</strong></td><td>比较同一问题的多个答案，再根据相对结果学习。</td><td>会</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">少改一点来适应</th><td><strong>PEFT（Parameter-Efficient Fine-Tuning）</strong></td><td>只训练一小部分参数，减少需要更新的内容。</td><td>只改选定或新增参数</td></tr>
<tr><td><strong>LoRA（Low-Rank Adaptation，低秩适配）</strong></td><td>保留原来的权重，用两个较小的矩阵学习所选层需要的调整。</td><td>只训练新增的参数</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">让模型更小或更省</th><td><strong>Distillation（蒸馏）</strong></td><td>让较小的 Student Model 学习较大的 Teacher Model。</td><td>会训练 Student Model</td></tr>
<tr><td><strong>Quantization（量化）</strong></td><td>用更少位元保存或运算权重，通常能少用内存。</td><td>通常不重新训练原模型；部分方法会再调整</td></tr>
</tbody>
</table>

<a id="不要把外部系统误认成训练"></a>
## 🔌 不要把外部系统误认成训练

<div align="center" markdown="1">

| 方法 | 它真正做的事 | 通常会改变模型权重吗？ |
|:---|:---|:---|
| **Prompt** | 告诉模型这一次要做什么。 | 不会 |
| **RAG** | 先找外部资料，再把证据放进这次输入。 | 不会 |
| **Memory** | 保存之后还要用的状态，需要时再读回来。 | 不会 |
| **Tools** | 让程序在检查后执行搜索、计算或其他动作。 | 不会 |
| **Harness** | 管理工具、权限、状态、记录、重试和停止规则。 | 不会 |

</div>

“通常不会”很重要。有些产品可能在背后另外启动训练工作。要确认时，查看官方文档是否写到 training job、trainable parameters 或 model weights。

## 📚 必修阅读与精选资源

先读前两项就能分清主线。其余在你真的要训练或压缩模型时再看。推荐度是编辑判断，不是 GitHub stars。

<table align="center">
<thead><tr><th scope="col">分类</th><th scope="col">资源</th><th scope="col">推荐度</th><th scope="col">你会学到什么</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">先分清主线</th><td><a href="https://openai.com/policies/how-chatgpt-and-our-foundation-models-are-developed/">OpenAI：模型如何开发</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>数据、训练与模型之间的关系。</td></tr>
<tr><td><a href="https://developers.google.com/machine-learning/crash-course/llm/tuning">Google：怎么调整语言模型</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>Prompt Engineering、Fine-tuning 与 Distillation 的边界。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">学习 Post-training</th><td><a href="https://openai.com/index/introducing-gpt-oss/">OpenAI：gpt-oss</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>一个模型家族如何描述 Pre-training、SFT 与 RL。</td></tr>
<tr><td><a href="https://huggingface.co/docs/trl/quickstart">Hugging Face TRL</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>SFT、DPO、GRPO 等 Post-training 方法入口。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">少改或压缩</th><td><a href="https://huggingface.co/docs/peft/main/methods/overview">Hugging Face PEFT</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>只训练较少参数的做法与限制。</td></tr>
<tr><td><a href="https://huggingface.co/docs/peft/main/conceptual_guides/lora">Hugging Face LoRA</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>冻结原权重，再训练低秩矩阵。</td></tr>
<tr><td><a href="https://huggingface.co/docs/transformers/main_classes/quantization">Hugging Face Quantization</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>用更低精度减少内存与运算需求。</td></tr>
</tbody>
</table>

## 🛠 一个不花 GPU 的判断练习

**GPU**（Graphics Processing Unit）：能并行处理许多运算的处理器。

公司下周要改报销规定。你会让助手读最新公告，还是重新训练模型？

另外三种情况也可以先想一想。回信的语气不像公司平常的写法，该从哪里改？电脑装不下模型怎么办？如果想让模型学会固定格式，却只能调整少量参数呢？

**可以先这样试**

1. **规定常改**　先更新公告，让助手回答前查到新版（**RAG**）。
2. **语气不对**　先在提示词（Prompt）里放一封示例邮件，换几封邮件评测（Eval）。如果仍不稳定，再考虑微调（**Fine-tuning**）。
3. **模型装不下**　可以选小一点的模型，或试试量化（**Quantization**）。
4. **只想调整少量参数**　可以先研究 **LoRA／PEFT**。

选好方法后，还要用自己的数据评测，看看手头的设备能不能运行、费用能不能接受。

<details markdown="1">
<summary>进阶：真正动手前还要确认什么？</summary>

- 你是否有权使用训练数据，并移除了不该出现的敏感资料？
- Base Model 的 license 是否允许你的用途与分发方式？
- 训练集、验证集与测试集是否分开？
- 是否保留未调整模型作为 baseline？
- 训练后是否重新运行安全、偏差、质量、成本和延迟 Eval？
- 能否停止失败的任务、保留 checkpoint，并回到上一个可用版本？

</details>

## ✅ 完成检查

- [ ] 我能说出 Pre-training、Post-training 与 Inference 的顺序。
- [ ] 我知道 Fine-tuning 会改变模型权重，而 RAG 通常不会。
- [ ] 我能用一句话分清 SFT、DPO、RLHF/RL 与 GRPO。
- [ ] 我知道 LoRA/PEFT、Distillation 与 Quantization 解决的问题不同。
- [ ] 我不会因为看到一个新名词，就立刻开始昂贵的训练工作。

> [← 回到 Stage 1](../stages/01-llm-basics.zh-Hans.md)　读完可以接 [Stage 2 · 提示词](../stages/02-prompt-engineering.zh-Hans.md)。

<small>模型训练、调整与部署方法查核于 2026-12-16 UTC。</small>
