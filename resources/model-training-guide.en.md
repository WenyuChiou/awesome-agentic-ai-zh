# Optional Guide: Model Training and Adaptation

> [繁體中文](./model-training-guide.md) | [简体中文](./model-training-guide.zh-Hans.md) | **English**

> [← Back to Stage 1](../stages/01-llm-basics.en.md)

Your company changes its leave policy. Do you need to retrain the model to get the new rules right? Usually not. First, see how the model learns. Then see what it can look up when you ask.

<!-- freshness: canonical=resources/model-training-guide.md; verified_on=2026-12-16; scope=model-training,post-training,adaptation,compression,inference; max_age_days=90 -->

## 🧭 See the whole path first

1. **Pre-training** builds a **Base Model**. The model learns patterns from large amounts of data by adjusting numbers called **weights**.
2. **Post-training** uses examples or feedback to adjust those weights. A model trained to follow instructions is often called an **Instruct Model**.
3. **Inference** happens when you ask “How far in advance should I request leave?” The model uses the information it receives to answer. Its weights usually stay the same.

Look under step 4 in the diagram for three ways to teach the model.

- **SFT** (Supervised Fine-Tuning): learn by imitating good example answers.
- **DPO** (Direct Preference Optimization): learn from preferred and rejected answer pairs.
- **RLHF** (Reinforcement Learning from Human Feedback): use human feedback to reward better answers.

**RL** (Reinforcement Learning): learn from rewards, which can also come from rules.

**RAG** (Retrieval-Augmented Generation): retrieve relevant material, then answer using it.

For the leave question, the assistant can look up the current policy and cite the relevant rule. Read the model plus the **Agent system** at the bottom left as **Model + Harness**. The model proposes the next step. The **harness** provides tools, checks permissions and enforces stopping rules. Prompts, retrieved documents and memory usually leave the weights unchanged.

![Steps 1 to 3 along the top are data, pre-training and the base model. Step 4 is post-training, taught in three ways, SFT, DPO and RLHF. Step 5 is the instruct model. Step 6 at the bottom right is inference, which reads this question and writes an answer. At the bottom left, the agent system has a prompt, RAG, memory, tools and a harness, with an arrow to inference.](./diagrams/model-lifecycle-to-agent.en.png)

## 🧩 Learn the methods without implementing them first

<table align="center">
<thead><tr><th scope="col">Goal</th><th scope="col">Method</th><th scope="col">Plain meaning</th><th scope="col">Does it change weights?</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Teach the model how to act</th><td><strong>SFT (Supervised Fine-Tuning)</strong></td><td>Show the model good questions and answers so it can imitate them.</td><td>Yes</td></tr>
<tr><td><strong>DPO (Direct Preference Optimization)</strong></td><td>Show two answers and indicate which one is preferred.</td><td>Yes</td></tr>
<tr><td><strong>RLHF (Reinforcement Learning from Human Feedback) / RL (Reinforcement Learning)</strong></td><td>Use human or rule-based feedback to help the model get better results.</td><td>Yes</td></tr>
<tr><td><strong>GRPO (Group Relative Policy Optimization)</strong></td><td>Compare several answers to one question, then learn from their relative results.</td><td>Yes</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Adapt with fewer changes</th><td><strong>PEFT (Parameter-Efficient Fine-Tuning)</strong></td><td>Train only a small part of the parameters.</td><td>Only selected or added parameters</td></tr>
<tr><td><strong>Low-Rank Adaptation (LoRA)</strong></td><td>Keep the original weights fixed. Train two smaller matrices to learn the adjustment for each selected layer.</td><td>Only the added parameters are trained.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Make serving smaller or cheaper</th><td><strong>Distillation</strong></td><td>Teach a smaller Student Model from a larger Teacher Model.</td><td>Trains the Student Model</td></tr>
<tr><td><strong>Quantization</strong></td><td>Store or compute weights with fewer bits, usually using less memory.</td><td>Usually no retraining of the original model; some methods add adjustment</td></tr>
</tbody>
</table>

<a id="do-not-mistake-external-systems-for-training"></a>
## 🔌 Do not mistake external systems for training

<div align="center" markdown="1">

| Method | What it really does | Usually changes model weights? |
|:---|:---|:---|
| **Prompt** | Tells the model what to do this time. | No |
| **RAG** | Finds outside information and puts evidence into this input. | No |
| **Memory** | Saves state for later and reads it back when needed. | No |
| **Tools** | Lets a program search, calculate, or take another action after checks. | No |
| **Harness** | Manages tools, permissions, state, logs, retries, and stop rules. | No |

</div>

“Usually no” matters. A product may start a separate training job behind the scenes. Check official documentation for training jobs, trainable parameters, or model weights.

## 📚 Required reading and selected resources

Read the first two to understand the main path. Use the others when you truly need to train or compress a model. Ratings are editorial guidance, not GitHub stars.

<table align="center">
<thead><tr><th scope="col">Group</th><th scope="col">Resource</th><th scope="col">Rating</th><th scope="col">What you learn</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Understand the main path</th><td><a href="https://openai.com/policies/how-chatgpt-and-our-foundation-models-are-developed/">OpenAI: how models are developed</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>How data, training, and models relate.</td></tr>
<tr><td><a href="https://developers.google.com/machine-learning/crash-course/llm/tuning">Google: How language models are tuned</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>The boundary between Prompt Engineering, Fine-tuning, and Distillation.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Learn Post-training</th><td><a href="https://openai.com/index/introducing-gpt-oss/">OpenAI: gpt-oss</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>How one model family describes Pre-training, SFT, and RL.</td></tr>
<tr><td><a href="https://huggingface.co/docs/trl/quickstart">Hugging Face TRL</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>An entry point for SFT, DPO, GRPO, and other Post-training methods.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Adapt or compress</th><td><a href="https://huggingface.co/docs/peft/main/methods/overview">Hugging Face PEFT</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Approaches that train fewer parameters and their limits.</td></tr>
<tr><td><a href="https://huggingface.co/docs/peft/main/conceptual_guides/lora">Hugging Face LoRA</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Freeze original weights and train a low-rank matrix.</td></tr>
<tr><td><a href="https://huggingface.co/docs/transformers/main_classes/quantization">Hugging Face Quantization</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Use lower precision to reduce memory and compute needs.</td></tr>
</tbody>
</table>

## 🛠 A decision exercise with no GPU

**GPU** (Graphics Processing Unit): a processor suited to parallel computation.

Your company’s expense policy changes next week. Would you give the assistant the new policy to read or retrain the model?

What if replies sound unlike your team, the model won’t fit on your device, or you want it to learn a fixed format while adjusting few parameters? Think of one thing to try in each case.

**Where you could start**

1. **Changing policy.** Update the document and let the assistant retrieve the new version before it answers (**RAG**).
2. **Tone.** Include a sample reply in your prompt and evaluate the results on other emails. Consider **Fine-tuning** only if the tone is still inconsistent.
3. **Limited space.** Try a smaller model or **Quantization**.
4. **Few trainable parameters.** Look into **LoRA/PEFT**.

Then evaluate the approach on your own data. Does it work on your hardware and fit your budget?

<details markdown="1">
<summary>Advanced: what to check before doing real training</summary>

- Do you have permission to use the training data, and have you removed sensitive data?
- Does the Base Model license allow your use and distribution method?
- Are training, validation, and test sets separate?
- Did you keep the unadapted model as a baseline?
- After training, did you rerun safety, bias, quality, cost, and latency Evals?
- Can you stop a failed job, keep a checkpoint, and return to the last usable version?

</details>

## ✅ Completion check

- [ ] I can say the order of Pre-training, Post-training, and Inference.
- [ ] I know Fine-tuning changes model weights, while RAG usually does not.
- [ ] I can explain SFT, DPO, RLHF/RL, and GRPO in one sentence each.
- [ ] I know LoRA/PEFT, Distillation, and Quantization solve different problems.
- [ ] I will not start an expensive training job just because I saw a new term.

> [← Back to Stage 1](../stages/01-llm-basics.en.md) · Next, try [Stage 2 · Prompts](../stages/02-prompt-engineering.en.md).

<small>Training, adaptation and serving methods checked on 2026-12-16 UTC.</small>
