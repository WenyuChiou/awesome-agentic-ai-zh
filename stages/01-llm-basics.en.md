# Stage 1 — Language Models

<a id="stage-1--llm-basics" name="user-content-stage-1--llm-basics"></a>

> [繁體中文](./01-llm-basics.md) | **English** | [简体中文](./01-llm-basics.zh-Hans.md)

An, Mei, and Wen want to meet. Only two replied. Can you tell when all three are free?

In ChatGPT, Claude, or Gemini, a **large language model (LLM)** reads the text and replies one piece at a time.

<!-- freshness: canonical=stages/01-llm-basics.md; verified_on=2026-12-20; scope=models,pricing,availability,deprecations,model-lifecycle; max_age_days=90 -->

## 📌 Learning Goals

- Explain how a model writes a reply.
- Check the answer against the messages.
- Explain how much text fits at once and why the same question can get different answers.
- Tell when chat is enough and when an **AI agent** (an assistant with tools) should check calendars.
- Pick a model for your task.

<a id="how-does-a-language-model-answer" name="user-content-how-does-a-language-model-answer"></a>

## Try it

Paste this into your AI chat.

```text
An, Mei, and Wen want to meet.

An: I'm free Tuesday afternoon.
Mei: I'm free Tuesday afternoon
or Wednesday morning.

When are all three free?
```

- **If it asks about Wen**, skip to Wen’s reply.
- **If it says all three are free Tuesday afternoon**, ask it to point to the original message.

```text
Which message says
when Wen is free?
```

Add this in the **same chat**.

```text
Wen: Tuesday afternoon
works for me too.

Can we now confirm a time?
```

### What changed?

| Messages | Before Wen replies | After Wen replies |
|---|---|---|
| Who’s free Tuesday afternoon? | An and Mei | An, Mei, and Wen |
| Can we meet then? | Ask Wen first | All three are free |

Wen’s reply confirms the suggested time.

### What can the model use?

A model’s **context** is what it can use to answer. Here that’s all three messages.

## Three Core Terms

### 1. **Token**

Is “Tuesday afternoon” two tokens?

It depends. Each model’s **tokenizer** splits text into pieces called tokens. Models write one token at a time. Exercise 2 shows input and output counts.

### 2. **Context Window**

Will a month of messages fit?

The context window limits total tokens. Paste only relevant messages so your instructions and the reply fit. The reply has its own length limit.

### 3. **Temperature**

Why can wording vary?

Temperature affects the next token. Lower settings favor the likeliest token. Higher ones give others a better chance.

Paste this into two new chats.

```text
An: Tuesday afternoon.
Mei: Tuesday afternoon or
Wednesday morning.
Wen: Tuesday afternoon too.

When are all three free?
Answer in one sentence.
If unsure, draft a question
for the person we still
need to ask.
```

Expect “Tuesday afternoon” both times. Wording can vary at the same temperature.

Until Wen replies, no setting can confirm Wen is free.

How do models learn to predict the next token?

<a id="how-a-model-moves-from-data-to-an-agent" name="user-content-how-a-model-moves-from-data-to-an-agent"></a>

## How does a model learn?

The model answered “Tuesday afternoon.” Did it know everyone’s schedules or just read the messages?

### What comes after “On Tuesday afternoon, I have…”?

Both “free time” and “class” would make sense.

Suppose the original sentence is “On Tuesday afternoon, I have free time.” During training, the model uses the words so far to predict the next token.

The training program checks the prediction against the original text. It adjusts the numbers that shape the predictions, called **weights**.

**Pre-training** gives the model this kind of practice on large amounts of text. The pretrained **Base Model** can now continue a passage.

<!-- model-view:1-3 -->

### Will the model answer your question?

You ask, “When are all three free? Answer in one sentence.” Which reply helps?

| How the model replies | Example |
| :--- | :--- |
| Continues the dialogue | Mei says, “What time should we meet?” |
| Answers your question | All three are free Tuesday afternoon. |

During **Post-training**, developers can give examples and feedback. A model trained to follow instructions is an **Instruct Model**.

**Fine-tuning** adjusts the weights through further training on specific examples. It can be part of post-training.

<!-- model-view:4-5 -->

### Where did the answer “Tuesday afternoon” come from?

Training helps the model follow instructions. **The meeting time comes from the messages you pasted.**

**Inference** is using a trained model to answer you. Its weights usually stay the same.

<!-- model-view:6 -->

### What if Wen changes his answer?

Paste this into a new chat.

```text
An: Tuesday afternoon.
Mei: Tuesday afternoon or
Wednesday morning.
Wen: I have class on
Tuesday afternoon. I’m free
Wednesday morning.

When are all three free?
Answer in one sentence.
If unsure, draft a question
for the person we still
need to ask.
```

**Did the AI pick Wednesday too soon?** Mei and Wen are free Wednesday morning. An only mentioned Tuesday. Ask An.

> An, are you free Wednesday morning too?

Changing one message changed the answer. No retraining was needed.

### How can we teach the model to ask first?

If it keeps picking a time too soon, what can developers do? Look under panel 4.

- **Show an example.** Training on good answers such as “Ask An about Wednesday morning” is **Supervised Fine-Tuning (SFT)**.
- **Compare two replies.** Mark “Ask An first” as better than “Book Wednesday.” Training directly on such preferences is **Direct Preference Optimization (DPO)**.
- **Score the reply.** Learning from rewards is **Reinforcement Learning (RL)**. Using human ratings to guide those rewards is one form of **Reinforcement Learning from Human Feedback (RLHF)**.

Panels 1–5 show how the model learns. In panel 6, it reads your messages and replies.

Data → Pre-training → Base Model → Post-training → Instruct Model

For more, read the optional [Model training guide](../resources/model-training-guide.en.md).

<details markdown="1" class="model-training-options">
<summary>Optional reading | Other ways to adapt a model</summary>

- Having the model try the same question several times and comparing the answers is one use of **Group Relative Policy Optimization (GRPO)**.
- **Parameter-Efficient Fine-Tuning (PEFT)** adjusts only a small number of parameters. **Low-Rank Adaptation (LoRA)** is one example. It trains only the small matrices added to the model.
- A smaller model can learn from another model through **Distillation**. **Quantization** represents numbers with fewer bits.

</details>

## How does an agent do work?

Mei and Wen can meet on Wednesday morning. An only mentioned Tuesday afternoon. What can you do while you wait?

If An shared his calendar with you, look for an open slot. Then ask if it works for him.

An **AI agent** can help. Give it a goal. It decides what to do next and can use tools to help.

**Whose calendar should it check?**

- The **Model** reads the messages and suggests checking An’s calendar for Wednesday morning.
- The **Harness** is the software that runs the check. It verifies the connection and permissions, stopping if either is missing. Otherwise, it returns the open slots to the model.

That’s **Model + Harness** at work. Even without access, the agent can draft a question for An.

**Does a free calendar slot mean we can book it?**

Try this in your usual assistant. The sample includes a calendar result.

```text
Use only this mock data.
No tools or live calendars.

Mei and Wen are free
Wednesday morning.
An hasn’t confirmed yet.
His calendar shows no events
on Wednesday, 10 to 11 a.m.

Draft one sentence asking An
if that time works for him.
Don’t send the message or
schedule a meeting.
```

> An, would Wednesday morning from 10 to 11 work for a meeting?

An open slot doesn’t mean An can make it. Wait for his reply before deciding whether to meet.

**Check permission before acting.** You asked for a draft. The agent needs your separate approval to send an invitation.

**What did you use on the right of the diagram?**

Your **Prompt** describes the task. **Tools** let the agent take actions like checking a calendar.

**Memory** can save information such as your preference for mornings. Ask “How much notice does our company require for meetings?” and the agent can look up the policy before answering. That’s **Retrieval-Augmented Generation (RAG)**.

![From data through pre-training and post-training to inference. The right panel lists the prompt, RAG, memory, tools, and harness used in an agent system.](../resources/diagrams/model-lifecycle-to-agent.en.png)

The left side shows how a model learns and answers. The right side shows tools and features an assistant can use. One calendar lookup usually does not change the model's weights.

Want to see how code connects to a tool? [Try the weather lookup in Stage 3](./03-tool-use-and-hello-agent.en.md).

<a id="what-are-some-common-types-of-ai-agents" name="user-content-what-are-some-common-types-of-ai-agents"></a>

### What can an agent help you do?

Scheduling a meeting is one use of a personal assistant. With a different task, the same kind of assistant can help in other ways.

<div class="reader-route-table" role="region" tabindex="0" aria-label="Four common uses for AI agents" markdown="1">

| Common use | How you might ask for help |
| :--- | :--- |
| **Personal Agent** | Find a time when everyone is free. Show me a draft first, then send it only after I agree. |
| **Coding Agent** | Fix this error, then run the tests again. |
| **Research Agent** | Find several sources, compare their claims, and include the original links. |
| **Business Workflow Agent** | Route each customer question to the responsible team. Leave uncertain cases for a colleague. |

</div>

## How do I start the first exercise?

**Using an assistant?** If you know why An hasn’t confirmed, [try writing prompts in Stage 2](02-prompt-engineering.en.md) or [ask for a study plan](../resources/study-plan.en.md).

**Writing your own program?** An **Application Programming Interface (API)** lets it ask the model a question and get an answer. Pick one path.

- [Exercise 1 · Local Ollama](#user-content-practice-1-local) runs on your computer with no model API fees.
- [Exercise 1 · Anthropic cloud](#user-content-practice-1-cloud) needs an API key. Check prices first.

Get one answer first. [Look up specs](#user-content-model-reference) when you want to switch models.

## 🚪 Entry Conditions

Local Ollama does not need a cloud key. For your first Python run, you can try [the small tool in Stage 0](00-foundations.en.md#first-local-exercise).

<details markdown="1">
<summary>What do I need to install, and how much time and money will it take?</summary>

The programming exercises take about 5–8 hours and can be spread across a week. Prepare only the path you choose.

- **Path A (local)** Install [Ollama](https://ollama.com), then run `pip install openai` and `ollama pull gemma4:e4b`. If your computer lacks memory, try `gemma4:e2b` and change the model name in the code too.
- **Path B (cloud)** Run `pip install anthropic` and put the key in the `ANTHROPIC_API_KEY` environment variable. Never paste the key into a conversation or code.

Each local model API call costs $0, though it still uses electricity and time. Cloud use is billed by usage. To estimate the cost of the whole chapter, count the requests each exercise sends, then add the exercise costs.

</details>

## 📚 Required Reading

Read 1–3 first. Keep 4–7 for questions that come up later.

1. [OpenAI: How models learn](https://openai.com/policies/how-chatgpt-and-our-foundation-models-are-developed/) — How does training data affect a model?
2. [Google: Adjusting language models](https://developers.google.com/machine-learning/crash-course/llm/tuning) — What is the difference between prompting, fine-tuning, and distillation?
3. [Anthropic: Claude model overview](https://platform.claude.com/docs/en/models/overview) — How much can a model read, and how is it priced?
4. [OpenAI model documentation](https://developers.openai.com/api/docs/models) — Check model names and rates.
5. [Google Gemini model documentation](https://ai.google.dev/gemini-api/docs/models) — See which versions are still in preview and how much they can read.
6. [Hugging Face tokenization tutorial](https://huggingface.co/learn/llm-course/chapter6/1) — See how text is split into tokens.
7. [Ollama website](https://ollama.com) — Install and start the local service.

## 🛠 Hands-On Exercises

1. Get a reply. 2. Count tokens. 3. Estimate time and cost.

### Exercise 1: LLM API (hello world)

**Outcome** Find the one-line introduction and its `usage` record.

On either track, run locally (Path A) or in the cloud (Path B).

A **Software Development Kit (SDK)** sends the question. Save the local example as `practice_1.py`. Run `python practice_1.py` in that folder.

- **Local input and output** · `prompt_tokens`, `completion_tokens`.
- **Cloud input and output** · `input_tokens`, `output_tokens`.

**Per-call budget.** Ollama has a $0 model API charge. For Anthropic Haiku 5.5, use the input and output counts from your call. The rate is $0.10/$0.50 for prompts up to 100K tokens and $0.50/$2.50 for longer prompts. Both are USD per million input/output tokens.

**Stage budget.** Local runs still cost $0 in model API fees. Add up the actual charges from 3–5 cloud runs.

<details markdown="1" open>
<summary>📋 <b>Starter — Path A (local Ollama <code>gemma4:e4b</code>, default)</b> (copy to <code>practice_1.py</code> and run <code>python practice_1.py</code>)</summary>

<a id="practice-1-local" name="user-content-practice-1-local"></a>

```python
# Requires: pip install openai      (use the OpenAI-compatible SDK with Ollama)
# Before running: ollama pull gemma4:e4b && ollama serve
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # Ollama does not validate this placeholder
)

r = client.chat.completions.create(
    model="gemma4:e4b",
    max_tokens=100,
    reasoning_effort="none",
    messages=[{"role": "user", "content": "Introduce yourself in one sentence."}],
)

# === Self-check ===
choice = r.choices[0]
text = choice.message.content or ""
print("Response:", text)
print("usage:", r.usage)

assert choice.finish_reason == "stop" and text.strip(), f"Expected complete non-empty response; got finish_reason={choice.finish_reason!r}"
assert r.usage.completion_tokens > 0, "Output tokens must be greater than zero"
print("✅ Exercise 1 passed — Ollama gemma4:e4b answered locally at $0 per call")
```

</details>

<details markdown="1">
<summary>📋 <b>Starter — Path B (Anthropic API, optional)</b> (copy to <code>practice_1_anthropic.py</code>)</summary>

<a id="practice-1-cloud" name="user-content-practice-1-cloud"></a>

```python
# Requires: pip install anthropic
# Environment variable: export ANTHROPIC_API_KEY=sk-ant-...
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

client = anthropic.Anthropic()
msg = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=4096,
    output_config={"effort": "low"},
    messages=[{"role": "user", "content": "Introduce yourself in one sentence."}],
)

# === Self-check ===
text = "".join(block.text for block in msg.content if block.type == "text")
print("Response:", text)
print("usage:", msg.usage)

assert msg.stop_reason in ("end_turn", "max_tokens"), f"Unexpected stop_reason: {msg.stop_reason}"
assert len(text) > 0, "The response must not be empty"
assert msg.usage.input_tokens > 0 and msg.usage.output_tokens > 0, "Token counts must be greater than zero"
print("✅ Exercise 1 passed — the Anthropic API call succeeded")
```

</details>

### Exercise 2: Tokens

**Outcome** Ask for a one-sentence description of a cat in Chinese and English. Compare input tokens, then the shortest and longest replies.

**Budget** Local runs cost $0 in API fees (10 per language). Cloud runs make **40 requests**, 20 per language. To try just 4, change `range(20)` to `range(2)`. The code estimates the cost of this exercise.

<details markdown="1">
<summary>📋 <b>Starter — Path A (local Ollama <code>gemma4:e4b</code>, default)</b> (copy to <code>practice_2.py</code>)</summary>

```python
# Requires: pip install openai     (use the OpenAI-compatible SDK with Ollama)
# Before running: ollama pull gemma4:e4b && ollama serve
import sys, statistics
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

PROMPTS = {
    "Chinese": "用一句話描述一隻貓在做什麼。",
    "English": "Describe in one sentence what a cat is doing.",
}

N = 10  # Keep N small on a slow computer; increase it after this works
for label, prompt in PROMPTS.items():
    output_tokens = []
    for _ in range(N):
        r = client.chat.completions.create(
            model="gemma4:e4b",
            max_tokens=80,
            reasoning_effort="none",
            temperature=1.0,  # Raise temperature to observe variation
            messages=[{"role": "user", "content": prompt}],
        )
        choice = r.choices[0]
        text = choice.message.content or ""
        assert choice.finish_reason == "stop" and text.strip(), f"Discard incomplete/empty output (finish_reason={choice.finish_reason!r})"
        output_tokens.append(r.usage.completion_tokens)
    print(f"\n[{label}] prompt: {prompt}")
    print(f"  input tokens: {r.usage.prompt_tokens}")
    print(f"  output tokens — min={min(output_tokens)} max={max(output_tokens)} mean={statistics.mean(output_tokens):.1f} stdev={statistics.stdev(output_tokens):.1f}")

# === Self-check ===
assert len(output_tokens) == N and all(n > 0 for n in output_tokens), "Every output token count must be nonzero"
print("\n✅ Exercise 2 passed — output tokens were observed for two languages at $0 locally")
print("💡 Token counts depend on the tokenizer and actual content. Do not estimate them only from character counts or assume one language always uses more.")
```

</details>

<details markdown="1">
<summary>📋 <b>Starter — Path B (Anthropic API, optional)</b> (copy to <code>practice_2_anthropic.py</code>)</summary>

```python
# Requires: pip install anthropic
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

client = anthropic.Anthropic()
PROMPTS = {"Chinese": "用一句話描述一隻貓在做什麼。", "English": "Describe in one sentence what a cat is doing."}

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

At [standard Haiku 4.5 rates](https://platform.claude.com/docs/en/about-claude/pricing), a million tokens cost US$1 for input or US$5 for output. The last two lines show usage and estimated cost for both languages combined.

<small>Rates checked · 2026-12-18 UTC</small>

</details>

### Exercise 3: Pricing / Latency

**Outcome** Ask the model to introduce itself. Time 5 local runs and average the wait (**latency**). Check the cost of 1 cloud call.

**Budget** Local API fees are $0. For Haiku 5.5, multiply each token count by its price per million, add, then divide by 1,000,000. The 1,000-call estimate assumes similar usage and rates. For a chapter total, price each exercise by model and usage, then add.

<details markdown="1">
<summary>📋 <b>Starter — Path A (local Ollama <code>gemma4:e4b</code>, measure latency)</b> (copy to <code>practice_3.py</code>)</summary>

```python
# Requires: pip install openai
# Before running: ollama pull gemma4:e4b && ollama serve
import sys, time
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

# Measure latency and output tokens five times
latencies = []
output_tokens = []
for _ in range(5):
    t0 = time.time()
    r = client.chat.completions.create(
        model="gemma4:e4b",
        max_tokens=200,
        messages=[{"role": "user", "content": "Hello! Please introduce yourself."}],
    )
    latencies.append(time.time() - t0)
    output_tokens.append(r.usage.completion_tokens)

# Summary statistics
avg_latency = sum(latencies) / len(latencies)
out_tok_avg = sum(output_tokens) / len(output_tokens)  # five-run average
tps = out_tok_avg / avg_latency if avg_latency > 0 else 0

print(f"model: gemma4:e4b (local)")
print(f"5-run latency (sec): min={min(latencies):.2f} max={max(latencies):.2f} mean={avg_latency:.2f}")
print(f"avg output: {out_tok_avg} tokens, about {tps:.1f} tokens/sec")
print(f"\n1000-call cost: $0 (local); estimated time: {avg_latency * 1000 / 60:.1f} minutes")

# === Self-check ===
assert avg_latency > 0, "Latency must be greater than zero"
assert out_tok_avg > 0, "Output tokens must be greater than zero"
print(f"\n✅ Exercise 3 passed — the local model costs $0 per call but needs about {avg_latency * 1000 / 60:.0f} minutes for 1000 calls")
print("💡 For Anthropic Path B, estimate 1000-call cost from actual input/output usage and official rates, then compare it with local waiting time.")
```

</details>

<details markdown="1">
<summary>📋 <b>Starter — Path B (Anthropic API, calculate cost)</b> (copy to <code>practice_3_anthropic.py</code>)</summary>

```python
# Requires: pip install anthropic
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

# Anthropic public pricing (USD per 1M tokens) — recheck before running: https://www.anthropic.com/pricing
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
                             messages=[{"role": "user", "content": "Hello! Please introduce yourself."}])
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

# === Self-check ===
assert cost_one > 0, "A cloud LLM call must have a positive cost"
print(f"\n✅ Exercise 3 passed (Anthropic) — this call is costed; cross-model figures compare rates only and require fresh token measurements")
```

</details>

## 🎯 Curated Projects

### Recommended Capstone: Personal document-summary cost/quality comparer

An replied. Paste these messages into your assistant. Does the summary catch that he hasn’t agreed yet?

```text
Summarize the messages below
in two sentences.
Separate who has confirmed
from who is still uncertain.
Do not add a meeting time.

Mei: Wednesday morning works.
Wen: Wednesday morning works.
An: Let me check. I’ll reply
later.
```

**Check the result** Mei and Wen can meet. An hasn’t confirmed. A summary saying all three can meet misses the point.

To build a summarizer, pick 3–5 texts you can use. List the facts each summary needs.

1. Use the same prompt with Ollama and Anthropic. Split long texts. Check permission before sharing anything in the cloud.
2. Record each model, input and output token counts, wait time and cost.
3. Check for missing facts. Which model would you use next time? Why?

<details markdown="1">
<summary>More small projects you can do yourself</summary>

**Other projects (by difficulty)**

- Beginner: multilingual token counter, one-sentence summarizer, temperature comparison sheet.
- Intermediate: cross-provider prompt evaluator, retry wrapper, local-model latency dashboard.
- Extension: batched document summarizer, configurable model router, privacy-focused local inference service.

</details>

**Learning resources**

Start with the official examples if you want to write code. For a closer look at training, pick a Chinese tutorial or an English course. Stars show how strongly this map recommends each resource.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Learning resources" data-stage-projects="true">
<table align="center">
  <thead><tr><th scope="col">Category</th><th scope="col">Resource</th><th scope="col">Rating</th><th scope="col">Use / status</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Official API intro</th><td><a href="https://github.com/anthropics/claude-cookbooks">Anthropic Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Try tools, batch requests and prompt caching with Claude.</td></tr>
    <tr><td><a href="https://github.com/anthropics/courses">Anthropic Courses</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Archived. For working code, see the API Quickstart below.</td></tr>
    <tr><td><a href="https://github.com/openai/openai-cookbook">OpenAI Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Request structured answers or call functions.</td></tr>
    <tr><td><a href="https://platform.claude.com/docs/en/get-started">Anthropic Claude API Quickstart</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Make your first Claude API call.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Chinese learning</th><td><a href="https://github.com/datawhalechina/happy-llm">happy-llm</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Learn how models train, in Chinese.</td></tr>
    <tr><td><a href="https://github.com/datawhalechina/llm-universe">llm-universe</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Connect a knowledge base and use RAG.</td></tr>
    <tr><td><a href="https://github.com/datawhalechina/llm-cookbook">llm-cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Chinese adaptation of Andrew Ng’s courses. Updates are infrequent.</td></tr>
    <tr><td><a href="https://github.com/jingyaogong/minimind">minimind</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Train a small model from scratch. Apache-2.0.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">English course</th><td><a href="https://huggingface.co/learn/llm-course/chapter1/1">Hugging Face — LLM Course</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Explore tokenizers and Transformers.</td></tr>
    <tr><td><a href="https://academy.langchain.com/">LangChain Academy</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Free official lessons on RAG and agents.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Local runtime</th><td><a href="https://github.com/ollama/ollama">ollama</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Run the local model for Path A.</td></tr>
    <tr><td><a href="https://github.com/ggml-org/llama.cpp">llama.cpp</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Explore quantization and local inference.</td></tr>
    <tr><td><a href="https://github.com/mudler/LocalAI">LocalAI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Host an OpenAI-compatible API yourself.</td></tr>
    <tr><td><a href="https://github.com/ml-explore/mlx">mlx</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Try machine learning on Apple silicon.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">From-scratch</th><td><a href="https://www.youtube.com/watch?v=kCc8FmEb1nY">Karpathy — Let's build GPT from scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Build GPT from scratch with PyTorch.</td></tr>
    <tr><td><a href="https://github.com/rasbt/LLMs-from-scratch">LLMs-from-scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Learn tokenization, attention and training with a book and code.</td></tr>
    <tr><td><a href="https://github.com/karpathy/LLM101n">LLM101n</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐</span></td><td>Archived syllabus. Historical reference only.</td></tr>
  </tbody>
</table>
</div>

**Want a little more practice?** Pick any of the next three.

### Exercise 4: Cross-Provider Comparison

**Outcome** Give the same question to different models and see who misses the point and who follows your requested format. One question can’t rank models.

**Budget** Local cost is $0 per run and for the chapter. Run each cloud provider once and pay according to its token usage. To compare 3–5 sets of questions, add the cost of each set.

<details markdown="1">
<summary>Optional 4 How can I compare the same question?</summary>

Copy this question and use it in both places.

```text
An: Maybe. Did he agree? Why?
```

- **Path A (local Ollama)** In [Exercise 1](#user-content-practice-1-local), replace the request for an introduction with the question above. Keep the double quotes in the code.
- **Path B (cloud)** Open `starter.py` in the [cross-provider example](../examples/stage-1/04-cross-provider/). Replace the text inside the double quotes in `PROMPT` with the same question. The program calls Anthropic, OpenAI and Google in order, skipping providers without keys. At least one must reply.

Look at the prompt, model, settings, answer, and token counts together. Record why any run did not return an answer.

</details>

### Exercise 5: Error Handling

**Outcome** A retry can help after a network hiccup. It can’t fix a wrong key. Teach your program the difference.

**Budget** Local and simulated tests cost $0. For a cloud test, start with 1–2 runs and add the actual cost of each.

<details markdown="1">
<summary>Optional 5 How can I test whether the program stops?</summary>

- **Path A (local)** Open the [error-handling example](../examples/stage-1/05-error-handling/), install its packages, and run `python test.py`. The test simulates a connection failure, so you do not need to disconnect the network.
- **Path B (Anthropic)** Run `python test_anthropic.py` to see the simulated result. A key is needed only for a real cloud call.

When a connection is temporarily unavailable, double the wait after each try. This is **Exponential Backoff**, for example 1 second, then 2 and 4 seconds. Limit the retry count. If the key is wrong or the input is too long, stop and fix it.

</details>

### Exercise 6: Local LLM

**Outcome** Ask the local model to explain a new term in three sentences. Count how many it writes.

**Budget** Local API fees are $0, plus electricity. For an optional cloud comparison, budget one Haiku 4.5 call at the rates in Exercise 2.

**Optional advanced reading (not tested):** [Inkling 2 Mini](https://thinkingmachines.ai/model-card/inkling-2-mini/) publishes Apache 2.0 weights (license checked 2026-12-01 UTC) and takes text and images as input, with text output. Compare multimodal deployment costs; keep the Ollama starter.

<details markdown="1">
<summary>Optional 6 Explain a term in three sentences · <code>practice_6.py</code></summary>

The term is **ReAct (Reasoning and Acting)**. For example, decide what to look up, look it up, then use the result to choose the next step.

**Path A (local Ollama)**

Keep `gemma4:e4b` from Exercise 1. Switch to `qwen2.5:3b` for tool calls in Stage 3.

If [Ollama](https://ollama.com) is running and Gemma is installed, skip to the Python code.

```bash
# Run the first command only if Ollama is stopped. Download Gemma in another terminal.
ollama serve
ollama pull gemma4:e4b
```

Save this as `practice_6.py`.

```python
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
r = client.chat.completions.create(
    model="gemma4:e4b", max_tokens=200, reasoning_effort="none",
    messages=[{"role": "user", "content": "Explain ReAct in three sentences."}],
)
choice = r.choices[0]
text = choice.message.content or ""
assert choice.finish_reason == "stop" and text.strip(), f"finish_reason={choice.finish_reason}"
print(text)
print(r.usage)
```

**Path B (Anthropic cloud)** Ask the cloud model the same question. Did both models stick to three sentences?

```python
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

client = anthropic.Anthropic()
msg = client.messages.create(
    model="claude-haiku-4-5", max_tokens=200,
    messages=[{"role": "user", "content": "Explain ReAct in three sentences."}],
)
text = "".join(block.text for block in msg.content if block.type == "text")
assert msg.stop_reason == "end_turn" and text.strip(), f"stop_reason={msg.stop_reason}"
print(text)
print(msg.usage)
```

You can also try [LM Studio](https://lmstudio.ai) or [vLLM](https://github.com/vllm-project/vllm). Check the service address, model name, and hardware needs before changing `base_url`.

</details>

<a id="scene-based-model-picker" name="user-content-scene-based-model-picker"></a>
<a id="where-does-the-model-run" name="user-content-where-does-the-model-run"></a>

### Look up model specifications

Want to know whether your computer can run a model, or how much another cloud model will cost? Expand the table below and select a model for details.

<details markdown="1">
<summary>🌐 Complete 18-family table (official specification entries)</summary>

<a id="model-reference" name="user-content-model-reference"></a>

Start with where you want to run the model. Select a model to see its price, limits, or license. A family with both kinds of versions appears in both lists and has one shared reference table.

**Open weights** are model files you can download. Check the license and hardware requirements before running them yourself. A **frontier model** is one of a provider's more capable models, worth comparing on harder tasks.

A **Typed Decision Model** picks among preset answers, scores them, or returns probabilities. TypeSafe AI's **Jev** is one example. For chat, summaries, or code, use a text generation model. Your program must still check permissions and ask for approval before sending mail, making a payment, or deleting files.

**Local or self-hosted. Download it and run it on your own computer or server.**

<div class="reader-model-picker" markdown="1">

| Model | What to know first |
| :--- | :--- |
| <a href="#user-content-model-family-gemma"><strong>Gemma 4 E4B</strong></a> | This is the version used in the local exercise. |
| <a href="#user-content-model-family-llama"><strong>Llama 4</strong></a> | Check hardware and licensing before hosting it yourself. |
| <a href="#user-content-model-family-phi"><strong>Phi-4</strong></a> | Check hardware and licensing before hosting it yourself. |
| <a href="#user-content-model-family-qwen"><strong>Qwen3-4B</strong></a> | A downloadable model from the Qwen family. |
| <a href="#user-content-model-family-deepseek"><strong>DeepSeek V4.1 Flash 1214</strong></a> | A downloadable model from the DeepSeek family. |

</div>

**Cloud API. Use the provider's model over the internet.**

<div class="reader-model-picker" markdown="1">

| Model | What to know first |
| :--- | :--- |
| <a href="#user-content-model-family-claude"><strong>Claude Haiku 5.5</strong></a> · <a href="#user-content-model-family-claude"><strong>Claude Opus 5.5</strong></a> | Try Haiku for the exercise. Compare Opus (frontier) for harder work. |
| <a href="#user-content-model-family-gpt"><strong>GPT-6.2 Sol</strong></a> · <a href="#user-content-model-family-gpt"><strong>GPT-6.3 Astra</strong></a> | Start with Sol for general work. Compare Astra (frontier) for harder work. |
| <a href="#user-content-model-family-gemini"><strong>Gemini Helium</strong></a> · <a href="#user-content-model-family-gemini"><strong>Gemini 4 Neon</strong></a> · <a href="#user-content-model-family-gemini"><strong>Gemini 4 Carbon</strong></a> | Try Helium for documents and short tasks. Compare Neon and Carbon for harder coding work. |
| <a href="#user-content-model-family-kimi"><strong>Kimi K3.1 Pro</strong></a> | Check input limits when working with long documents. |
| <a href="#user-content-model-family-qwen"><strong>Qwen4-Max</strong></a> | A cloud model from the Qwen family. |
| <a href="#user-content-model-family-deepseek"><strong>DeepSeek V4.1 Flash</strong></a> | A cloud model from the DeepSeek family. |

</div>

**Gemini 4 Carbon** and **Gemini 4 Neon** are available through a paid API. Try Neon first for complex coding and compare Carbon on long-running, difficult work. For long documents, you can also try **Kimi K3.1 Pro**.

If an official source gives no reliable public number, the table says “Not published by the official source.” Prices use USD per 1M tokens unless the provider uses another unit.
**Cache** is like reusing a note you already read: reading old content and writing new content may have different prices.

These groups cover the versions described here. Large models may need a dedicated server.

<h3 id="model-access-local">Local or self-hosted</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/gemma.svg" alt="" width="18" height="18" /> Gemma</strong></summary>

<a id="model-family-gemma" name="user-content-model-family-gemma"></a>

<table data-model-family="Gemma" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">Models</th><td>Gemma 4: E2B, E4B, 12B, 26B A4B, 31B</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Open weights</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>128K for small models; 256K for medium models</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>Gemma 4 uses Apache 2.0. Check the license for each earlier release separately.</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Edge, local use, constrained-hardware experiments</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Read the license terms; hardware needs vary by model</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Official source</th><td><a href="https://ai.google.dev/gemma/docs/core">Gemma core docs</a> · <a href="https://ai.google.dev/gemma/terms">Gemma Terms</a></td></tr>
    <tr><td><a href="https://gemma.ai/models/gemma-4/model-card/">Gemma 4 model card</a></td></tr>
  </tbody>
</table>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/llama.svg" alt="" width="18" height="18" /> Llama</strong></summary>

<a id="model-family-llama" name="user-content-model-family-llama"></a>

<table data-model-family="Llama" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Models</th><td>Llama 4 Scout / Maverick</td></tr>
    <tr><td>Llama 3.3 70B (more practical older baseline)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Open weights</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Scout 10M</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>Llama Community License</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Self-hosting, fine-tuning, ecosystem integration</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Scout has 109B parameters. Check memory requirements and quantization options before choosing hardware.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://dev.meta.ai/llama">Meta Llama docs</a></td></tr>
  </tbody>
</table>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/phi.svg" alt="" width="18" height="18" /> Phi</strong></summary>

<a id="model-family-phi" name="user-content-model-family-phi"></a>

<table data-model-family="Phi" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Models</th><td>Phi-4 14B</td></tr>
    <tr><td>Phi-4 mini / multimodal</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Open weights</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Phi-4 multimodal 128K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>Phi-4 multimodal MIT; check each model's license</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Small-model reasoning, multimodal work, edge use</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Do not assume fixed RAM; quantization changes hardware needs</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://azure.microsoft.com/en-us/products/phi">Microsoft Phi</a> · <a href="https://huggingface.co/microsoft/Phi-4-multimodal-instruct">Phi-4 multimodal</a></td></tr>
  </tbody>
</table>

</details>

<h3 id="model-access-cloud">Cloud API</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/claude.svg" alt="" width="18" height="18" /> Claude</strong></summary>

<a id="model-family-claude" name="user-content-model-family-claude"></a>

<table data-model-family="Claude" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Models</th><td>Fable 5.2 (<code>claude-fable-5-2</code>)</td></tr>
    <tr><td>Mythos 5.2 (<code>claude-mythos-5-2</code>)</td></tr>
    <tr><td>Opus 5.5 (<code>claude-opus-5-5</code>)</td></tr>
    <tr><td>Sonnet 5.5 (<code>claude-sonnet-5-5</code>)</td></tr>
    <tr><td>Haiku 5.5 (<code>claude-haiku-5-5</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Fable/Opus/Sonnet/Haiku: generally available; Mythos: vetted access only</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M context / 128K max output</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>Claude API: Fable/Mythos US$8/$40, Opus US$4/$20, Sonnet US$2/$10, Haiku US$0.10/$0.50 (prompt ≤100K), US$0.50/$2.50 (prompt &gt;100K) per million input/output tokens; Sonnet cache read US$0.10, Opus US$0.20, Fable/Mythos US$0.20; Fable/Mythos fast mode US$16/$80</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Long-form, coding, long-running agent workflows</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Fable 5.2 requires 30-day data retention; zero data retention (ZDR) requires explicit Anthropic authorization. Do not change workspace privacy settings just to run an exercise. Mythos 5.2 is limited to vetted cybersecurity and life-science users; Sonnet 5.5 changes forced tool choice and temperature settings, so read the migration guide before upgrading existing code; cloud-partner prices differ</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://www.anthropic.com/claude-fable-and-mythos-5-2">Fable / Mythos 5.2 release</a> · <a href="https://platform.claude.com/docs/en/models/fable-5-2/overview">Fable 5.2</a> · <a href="https://platform.claude.com/docs/en/models/mythos-5-2/overview">Mythos 5.2</a> · <a href="https://platform.claude.com/docs/en/models/fable-5-2/migration-guide">5.2 migration</a> · <a href="https://platform.claude.com/docs/en/models/overview">Claude model overview</a> · <a href="https://platform.claude.com/docs/en/models/opus-5-5/overview">Opus 5.5</a> · <a href="https://platform.claude.com/docs/en/models/sonnet-5-5/overview">Sonnet 5.5</a> · <a href="https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide">Migration guide</a> · <a href="https://platform.claude.com/docs/en/models/haiku-5-5/overview">Haiku 5.5</a> · <a href="https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide">Haiku 5.5 migration</a> · <a href="https://platform.claude.com/docs/en/about-claude/pricing">Claude API pricing</a></td></tr>
  </tbody>
</table>

Fable 5.2 and Mythos 5.2 were released on 2026-11-09. This is a documentation update, not a live API evaluation. Existing exercise defaults are unchanged. Before migrating, check thinking-block compatibility, prefix validation, computer-use tools, and advisor model pairing.

**Haiku 5.5 (released 2026-10-07)** suits classification, summarization, and narrowly scoped subagents; evaluate Sonnet/Opus for complex coding agents. Its fixed API ID is `claude-haiku-5-5`, without a date suffix or separate alias. Exercises 1 and 3 use 5.5; the temperature exercise and cross-stage examples retain a Haiku 4.5 compatibility baseline. With adaptive thinking enabled by default, select text by block `type`, preserve thinking blocks, and recount tokens; an ID-only swap is insufficient. See the [announcement](https://www.anthropic.com/claude-haiku-5-5) and [Haiku 5.5 migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide).

<small>Checked · 2026-10-08 UTC · 2026-11-09 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/openai.svg" alt="" width="18" height="18" /></picture> GPT</strong></summary>

<a id="model-family-gpt" name="user-content-model-family-gpt"></a>

<table data-model-family="GPT" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Models</th><td>GPT-6.3 Astra (<code>gpt-6.3-astra</code>)</td></tr>
    <tr><td>GPT-6.2 Sol (<code>gpt-6.2-sol</code>)</td></tr>
    <tr><td>GPT-6.1 Terra (<code>gpt-6.1-terra</code>)</td></tr>
    <tr><td>GPT-6 Luna (<code>gpt-6-luna</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Status</th><td>Generally available API models on paid tiers.</td></tr>
    <tr><td>Astra 6.3 began rolling out on 2026-12-11 in ChatGPT Work and Codex for Plus, Pro, Business, Edu, and Enterprise. API usage is billed separately.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1.05M context, with up to 128K output. Astra 6.3 and Sol 6.2 take up to 922K input tokens.</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Price or license</th><td>Standard API, short context, US$ per million text tokens. Read as input / cache read / cache write (30 minutes) / output.</td></tr>
    <tr><td>Astra 6.3 · $8/$0.40/$10/$40</td></tr>
    <tr><td>Astra 6.3 Standard long context (over 272K input) · $16/$0.80/$20/$60</td></tr>
    <tr><td>Sol 6.2 · $2/$0.10/$2.50/$10</td></tr>
    <tr><td>Terra 6.1 · $1/$0.05/$1.25/$5</td></tr>
    <tr><td>Luna · $0.10/$0.01/$0.125/$0.50</td></tr>
    <tr><td>12-hour cache writes · Astra 6.3 costs $20 for short context and $40 for long context. Short context: Sol 6.2 costs $5, Terra 6.1 costs $2.50, and Luna costs $0.25.</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Good for</th><td>Astra 6.3 for complex coding or research. Sol 6.2 for everyday coding and Agent work.</td></tr>
    <tr><td>Astra 6.3 accepts audio directly. To analyze video, use the video understanding tool in the Responses API. The model returns text. Check tool pricing separately. Short-context Standard audio is billed at 1,200 input tokens per minute.</td></tr>
    <tr><td>Terra 6.1 for images and on-screen actions. Luna for simple, repeated tasks.</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Limits</th><td>Use the Responses API for Agent tool calls. Terra 6.1 cannot call tools through Chat Completions. Fixed reasoning effort starts at <code>low</code> for Astra 6.3 and Sol 6.2.</td></tr>
    <tr><td>For these four models, requests above 272K input tokens use long-context rates for the entire request. Input and cache cost 2 times as much. Output costs 1.5 times as much.</td></tr>
    <tr><td>Batch costs half of Standard and Fast costs 2 times as much at the same context length. Astra 6.3 supports neither Flex nor Ultrafast. Terra 6.1 and Luna also have half-price Flex.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Official source</th><td><a href="https://developers.openai.com/api/docs/models/gpt-6.3-astra">GPT-6.3 Astra</a> · <a href="https://developers.openai.com/api/docs/models/gpt-6.2-sol">GPT-6.2 Sol</a></td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/models/gpt-6.1-terra">GPT-6.1 Terra</a> · <a href="https://developers.openai.com/api/docs/models/gpt-6-luna">GPT-6 Luna</a></td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/pricing">OpenAI API pricing</a> · <a href="https://openai.com/index/introducing-gpt-6-3-astra/">GPT-6.3 Astra launch announcement</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-19 UTC · Astra 6.3 API and pricing · Other GPT models checked 2026-10-26 and 2026-11-19 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/gemini.svg" alt="" width="18" height="18" /> Gemini</strong></summary>

<a id="model-family-gemini" name="user-content-model-family-gemini"></a>

<table data-model-family="Gemini" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Models</th><td>Gemini Helium<br /><code>gemini-helium</code></td></tr>
    <tr><td>Gemini 4 Hydrogen<br /><code>gemini-4-hydrogen</code></td></tr>
    <tr><td>Gemini 4 Neon<br /><code>gemini-4-neon</code></td></tr>
    <tr><td>Gemini 4 Carbon<br /><code>gemini-4-carbon</code></td></tr>
    <tr><td>Gemini 3.8 Flash</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Status</th><td>Helium has been generally available on free and paid tiers in Google AI Studio and the Gemini API since 2026-12-18.</td></tr>
    <tr><td>Hydrogen is stable and available on free and paid tiers. Quotas vary by project and tier.</td></tr>
    <tr><td>Neon and Carbon: generally available on paid API tiers, with no free tier. Paid Carbon API access began on 2026-11-10.</td></tr>
    <tr><td>Flash: generally available.</td></tr>
    <tr><td>Gemini 4 Argon is deprecated. Since 2026-12-15, existing projects calling <code>gemini-4-argon</code> have been routed to Gemini 4 Carbon at Carbon rates. New projects cannot use that ID. <a href="https://aistudio.google.com/docs/changelog#12-15-2026">Official migration notice</a></td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Context</th><td>Helium shares 1M tokens between input and output in the Gemini API. Output defaults to a maximum of 64K tokens per reply. In Antigravity, Helium has up to 512K tokens of context.</td></tr>
    <tr><td>Flash: 1,048,576 context / 65,536 max output.</td></tr>
    <tr><td>Carbon: Input and output share 1,048,576 tokens. Default synchronous output cap is 65,536.</td></tr>
    <tr><td>Neon: Input and output share 1,048,576 tokens. Default synchronous output cap is 65,536.</td></tr>
    <tr><td>Hydrogen: a unified 1,048,576-token window shared by input, thinking and output; the default synchronous cap of 65,536 includes thinking plus output. Long decode needs a higher max_output_tokens with background execution or client-side continuation, within the shared window.</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">Price or license</th><td>Helium Standard per million tokens in USD · $1.50 input, $7.50 output including thinking, $0.075 implicitly cached input.</td></tr>
    <tr><td>Standard API, US$ per million tokens. Each row labels its price order.</td></tr>
    <tr><td>Hydrogen Standard: per million tokens, input/output (including thinking) $1.50/$7.50; implicit cached input $0.075. Tool charges are separate.</td></tr>
    <tr><td>Neon: input/cache/output $3/$0.15/$15.</td></tr>
    <tr><td>Carbon through 2026-11-30: input/cache/output $2/$0.10/$10.</td></tr>
    <tr><td>Carbon from 2026-12-01: input/cache/output $4/$0.20/$20.</td></tr>
    <tr><td>Gemini 3.8 Flash input/output per million tokens. Through 2026-12-31, $0.75/$3.75. From 2027-01-01, $1.50/$7.50.</td></tr>
    <tr><td>Google has announced that from 2027-01-12, Gemini 4 tokens written to the cache will cost 1.25 times the base input rate. You can disable writes per request.</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Good for</th><td>Helium can sort documents or handle several smaller tasks in parallel.</td></tr>
    <tr><td>Hydrogen: multimodal input, text output, function calling and structured outputs; an Agent comparison option, official update / not hands-on verified.</td></tr>
    <tr><td>Carbon for long, multi-step coding work.</td></tr>
    <tr><td>Neon for complex coding or analysis where speed matters.</td></tr>
    <tr><td>Flash for multimodal and Agent practice.</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Limits</th><td>Helium supports automatic caching only. All Antigravity plans include Helium. Antigravity usage is separate from Gemini API billing.</td></tr>
    <tr><td>For long outputs, check the model's long decode support and shared 1M window.</td></tr>
    <tr><td>Carbon and Neon support automatic caching only. Output prices include thinking tokens. Tools may cost extra.</td></tr>
    <tr><td>This chapter still starts with local models.</td></tr>
    <tr><td>Hydrogen supports implicit caching only, not explicit caching, Live API or image/audio generation. Free-tier content may improve products; Standard paid-tier content does not, subject to terms.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Official source</th><td><a href="https://aistudio.google.com/docs/changelog#12-18-2026">Helium</a> · <a href="https://aistudio.google.com/docs/latest-model">Limits</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-helium">API pricing</a> · <a href="https://antigravity.google/docs/models/">Antigravity</a></td></tr>
    <tr><td><a href="https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash">Gemini 3.8 Flash</a> · <a href="https://ai.google.dev/gemini-api/docs/pricing">Gemini API pricing</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-carbon">Carbon specs</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/">API availability</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-neon">Neon specs</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/">Launch announcement</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-hydrogen">Hydrogen specs</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-4-hydrogen">Hydrogen pricing</a> · <a href="https://aistudio.google.com/docs/whats-new-gemini-4-hydrogen">Hydrogen migration</a> · <a href="https://aistudio.google.com/docs/terms">Terms</a> · <a href="https://aistudio.google.com/docs/rate-limits">Rate limits</a> · <a href="https://aistudio.google.com/docs/long-decode">Long decode</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-helium">Helium specifications</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/caching#gemini-4-caching-pricing-changes">Gemini 4 cache pricing</a></td></tr>
  </tbody>
</table>

<small>Checked · Gemini family 2026-10-29 UTC · Hydrogen 2026-11-15 UTC · Neon/Carbon 2026-11-19 UTC · Gemini 4 Live 2026-12-03 UTC · Helium / Antigravity / Argon / Live 1 2026-12-19 UTC · 3.8 Flash and Gemini 4 cache pricing 2026-12-20 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/grok.png" alt="" width="18" height="18" /> Grok</strong></summary>

<a id="model-family-grok" name="user-content-model-family-grok"></a>

<table data-model-family="Grok" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">Models</th><td>Grok 4.7 (<code>grok-4.7</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Generally available</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>500K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>xAI API: US$2/$0.50/$6 per million input/cache-hit/output tokens; when the prompt reaches 200K, the entire request uses US$4/$1/$12</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Coding, tool calls, and multi-step agents</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>US regional endpoints add 10%; server-side tool calls may cost extra</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://docs.x.ai/developers/models/grok-4.7">Grok 4.7 specs</a> · <a href="https://docs.x.ai/developers/pricing">xAI pricing</a></td></tr>
  </tbody>
</table>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/jev-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/jev.svg" alt="" width="18" height="18" /></picture> Jev (TypeSafe AI)</strong></summary>

<a id="model-family-jev" name="user-content-model-family-jev"></a>

<table data-model-family="Jev (TypeSafe AI)" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Models</th><td>TypeSafe direct stable · Jev 1.14 (<code>jev-1.14.0</code> / <code>jev-latest</code>)</td></tr>
    <tr><td>Preview · Jev 1.16 (<code>jev-1.16.0</code> / <code>jev-preview</code>)</td></tr>
    <tr><td>Cloudflare route · <code>typesafe/jev</code> (Jev 1.13)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>The stable and Preview aliases can change. Pin the version ID when repeating a test.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>TypeSafe direct allows 64K per request and 32K per question including shared context. The Cloudflare route allows 32K.</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Price or license</th><td>TypeSafe direct costs US$0.042 per million input tokens. Output is unmetered. Check the Cloudflare route separately.</td></tr>
    <tr><td>Only Jev 1.16 has an introductory rate of US$0.021 through 2026-12-31 UTC. It returns to US$0.042 on 2027-01-01 UTC.</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Sort mail into returns, exchanges and other requests for the right team (routing). Score messages against a rubric to flag those needing human review (a guardrail).</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>It returns choices and probabilities, not free-form text. Check permissions even when confidence is high. The 262K context and image inputs are separate experimental options.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://docs.typesafe.ai/models">TypeSafe model specs</a> · <a href="https://docs.typesafe.ai/introduction">Jev introduction</a> · <a href="https://typesafe.ai/blog/introducing-system-one-models-and-jev">Early-access announcement</a> · <a href="https://developers.cloudflare.com/ai/models/typesafe/jev/">Cloudflare route</a> · <a href="https://docs.typesafe.ai/images">Image limits</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-20 UTC</small>

</details>

<h3 id="model-access-both">Both options in one family</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/qwen.svg" alt="" width="18" height="18" /> Qwen</strong></summary>

<a id="model-family-qwen" name="user-content-model-family-qwen"></a>

<table data-model-family="Qwen" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">Models</th><td>Qwen4-Max (<code>qwen4-max</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Generally available as a hosted API on Alibaba Cloud Model Studio</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M tokens</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>API pricing varies by region and deployment scope. For example, in the US (Virginia) region with Virginia deployment scope, standard calls cost USD 1.50 for input and USD 4.50 for output per million tokens.</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Accepts text, images or video and returns text. Try it for workflows that need tool calls or structured outputs.</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>This entry covers the hosted API, not open weights or a replacement for the local exercise models. For self-hosting, check a separate open-weight model’s license and hardware needs. For hosted use, check region, endpoint and price.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://www.alibabacloud.com/help/en/model-studio/qwen4-max">Qwen4-Max · Alibaba Cloud Model Studio</a> · <a href="https://huggingface.co/Qwen/Qwen3-4B">Official Qwen3-4B model card</a></td></tr>
  </tbody>
</table>

<p class="model-release-note"><code>qwen4-max-preview</code> retired on 2026-11-25. Its old ID routes to <code>qwen4-max</code> and is billed at the standard rate. <a href="https://help.aliyun.com/en/model-studio/newly-released-models">Alibaba Cloud Model Studio</a></p>

<small>Checked · 2026-11-30 UTC · official docs, no live API test</small>

<p class="model-release-note">For self-hosting, see <a href="https://huggingface.co/Qwen/Qwen4-35B-A3B">Qwen4-35B-A3B</a>. Its weights use Apache 2.0. The usual <a href="https://ollama.com/library/qwen4">Ollama</a> builds download about 36–37 GB. Actual memory use depends on your settings.</p>

<small>Qwen4-35B-A3B weights and download size checked · 2026-12-11 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/deepseek.svg" alt="" width="18" height="18" /> DeepSeek</strong></summary>

<a id="model-family-deepseek" name="user-content-model-family-deepseek"></a>

<table data-model-family="DeepSeek" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Models</th><td>V4.1 Flash 1214 (<code>deepseek-flash</code>)</td></tr>
    <tr><td>V4 Pro 0813 (<code>deepseek-v4-pro</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Both APIs are officially available; Flash 1214 also has released weights. Old V4 Flash is retired.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M context / 384K max output</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td><p>USD (US$) per million tokens; values below are peak/off-peak.</p><p>Flash cache-miss input US$0.30/$0.15, output US$1.20/$0.60, and cache-hit input US$0.006/$0.003.</p><p>Pro cache-miss input US$1.32/$0.66, output US$3.96/$1.98, and cache-hit input US$0.044/$0.022.</p><p>Flash 1214 released weights are MIT; self-hosted hardware and runtime costs are separate.</p></td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Reasoning, coding, high-token workloads</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td><p>The legacy <code>deepseek-v4-flash</code> name still routes to Flash 1214. The legacy <code>deepseek-v4-flash-vision-exp</code> name also routes to the new version. A legacy name working does not mean the old model is still served.</p><p>Peak: Mon–Fri UTC 01:00–04:00 and 06:00–10:00. Chinese public holidays are not peak; other times are off-peak.</p><p>Flash 1214 is a large open-weight model. Start with a smaller model on a typical laptop.</p></td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://api-docs.deepseek.com/quick_start/pricing/">DeepSeek models and pricing</a> · <a href="https://api-docs.deepseek.com/updates/">Changelog</a> · <a href="https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214">Flash 1214 official weights</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-20 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/kimi-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/kimi.svg" alt="" width="18" height="18" /></picture> Kimi</strong></summary>

<a id="model-family-kimi" name="user-content-model-family-kimi"></a>

<table data-model-family="Kimi" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Models</th><td>Kimi K3.1 Pro (<code>kimi-k3.1-pro</code>)</td></tr>
    <tr><td>Kimi K3.1 Pro Highspeed (<code>kimi-k3.1-pro-highspeed</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Generally available API after a minimum US$1 top-up. Moonshot publishes the <a href="https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/main">official weight shards</a> under the custom <code>kimi-k3.1-pro</code> license. The hardware requirements make this a poor fit for the beginner local exercise.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1,048,576 tokens.</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Price or license</th><td>International API, US$ per 1M tokens, input/cache read/cache write (5 minutes)/output; excluding taxes.</td></tr>
    <tr><td>Pro $2/$0.20/$2/$10.</td></tr>
    <tr><td>Highspeed $4/$0.20/$4/$20.</td></tr>
    <tr><td>Repeated prefixes are cached automatically; 1-hour retention has separate write rates. API usage billing is separate from Kimi membership or Kimi Code subscriptions.</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Long coding tasks, images and video, and long-document work. Test your own tasks; vendor scores do not guarantee outcomes.</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Limits</th><td>Thinking is always on. <code>reasoning_effort</code> supports <code>low</code>/<code>high</code>/<code>max</code>, default <code>max</code>. Preserve complete assistant messages in tool conversations.</td></tr>
    <tr><td>K3 is the previous generation. K2-series access closes to new accounts on 2026-10-31; retirement is planned by the end of 2026, not already complete.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart">K3.1 Pro guide</a> · <a href="https://platform.kimi.ai/docs/models">Models and migration</a> · <a href="https://platform.kimi.ai/">International API pricing</a> · <a href="https://platform.kimi.ai/docs/pricing/chat">Billing guide</a> · <a href="https://platform.kimi.ai/docs/guide/context-caching">Cache billing</a></td></tr>
  </tbody>
</table>

<p class="model-release-note">Alibaba Cloud Model Studio also offers <code>kimi-k3.1-pro-prime</code> as a low-latency hosted option. It is not a direct Moonshot API model ID or a separate set of weights. <a href="https://help.aliyun.com/en/model-studio/newly-released-models">Alibaba Cloud Model Studio</a></p>

<small>Checked · 2026-10-26 UTC · 2026-11-30 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/minimax.svg" alt="" width="18" height="18" /> MiniMax</strong></summary>

<a id="model-family-minimax" name="user-content-model-family-minimax"></a>

<table data-model-family="MiniMax" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Models</th><td>MiniMax M4 (<code>MiniMax-M4</code>)</td></tr>
    <tr><td>M4 Highspeed (<code>MiniMax-M4-Highspeed</code>)</td></tr>
    <tr><td>MiniMax M3.1 Flash (<code>MiniMax-M3.1-Flash</code>)</td></tr>
    <tr><td>MiniMax M3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>M4, M4 Highspeed and M3.1 Flash are available by API. M3 weights are downloadable.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>M4 / M4 Highspeed / M3.1 Flash · 1M tokens</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Price or license</th><td>Per million tokens, in input / cache read / output order.</td></tr>
    <tr><td>M4 · US$0.80/$0.05/$3.10</td></tr>
    <tr><td>M4 Highspeed · US$1.60/$0.10/$6.20</td></tr>
    <tr><td>M3.1 Flash · US$0.15/$0.015/$0.60</td></tr>
    <tr><td>M3 · MiniMax Community License</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>M4: multi-step coding or visual tasks. M3.1 Flash: repeated text tasks. M3: compare for self-hosting</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Highspeed is pay-as-you-go. US partner hosting has separate rates. Read the license before hosting M3.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Official source</th><td><a href="https://platform.minimax.io/docs/pricing/overview">MiniMax API</a> · <a href="https://www.minimax.io/blog/m4">MiniMax M4</a> · <a href="https://huggingface.co/MiniMaxAI/MiniMax-M3">MiniMax M3</a></td></tr>
    <tr><td><a href="https://platform.minimax.io/docs/api-reference/text-openai-api">Models and context</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-20 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/muse.webp" alt="" width="18" height="18" /> Muse</strong></summary>

<a id="model-family-muse" name="user-content-model-family-muse"></a>

<table data-model-family="Muse" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Models</th><td>Muse Wonder 1.0 · <code>muse-wonder-1.0</code></td></tr>
    <tr><td>Muse Spark 1.3 · <code>muse-spark-1.3</code></td></tr>
    <tr><td>Muse Ember 1.1 · <code>muse-ember-1.1</code></td></tr>
    <tr><td>Muse Glimmer 1.5 (30B) · Muse Spark Open (816B)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Status</th><td>Meta Model API offers Wonder (Preview), Spark and Ember.</td></tr>
    <tr><td>Glimmer and Spark Open are separate downloads for self-hosting.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Wonder / Spark 1.3 / Ember / Glimmer 1.5 / Spark Open · 1,048,576 tokens</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Price or license</th><td>Standard per million tokens, in input / cache read / output order.</td></tr>
    <tr><td>Wonder · US$4/$0.20/$20</td></tr>
    <tr><td>Spark · US$1.25/$0.15/$4.25</td></tr>
    <tr><td>Ember · US$0.07/$0.002/$0.35</td></tr>
    <tr><td>Glimmer · Apache 2.0<br />Spark Open · Muse Model License</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Good for</th><td>Try Wonder for code changes across files or Spark for multi-step research. Start with Ember to extract fields from email.</td></tr>
    <tr><td>For self-hosted video input, consider Glimmer 1.5.</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Limits</th><td>The legacy <code>muse-spark-1.3-contributor</code> endpoint shut down on 2026-12-16. Switch to <code>muse-spark-1.3</code> at Standard rates.</td></tr>
    <tr><td>Muse is the personal assistant. Wonder Full requires an eligible Muse Code subscription. Raising API reasoning effort does not unlock it.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Official source</th><td><a href="https://dev.meta.ai/docs/models">Meta Model API models</a> · <a href="https://dev.meta.ai/docs/pricing-rate-limits">Pricing and data plans</a> · <a href="https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B">Glimmer 1.5 weights</a></td></tr>
    <tr><td><a href="https://dev.meta.ai/docs/muse-ember">Muse Ember</a></td></tr>
    <tr><td><a href="https://dev.meta.ai/help/policies-and-privacy/contributor-tier">Contributor retirement</a> · <a href="https://dev.meta.ai/docs/muse-glimmer">Glimmer 1.5</a> · <a href="https://dev.meta.ai/docs/muse-spark-open">Spark Open</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-20 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/mistral.svg" alt="" width="18" height="18" /> Mistral</strong></summary>

<a id="model-family-mistral" name="user-content-model-family-mistral"></a>

<table data-model-family="Mistral" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Models</th><td>Mistral 5 Nano · <code>mistral-5-nano</code></td></tr>
    <tr><td>Mistral 5 Flash · <code>mistral-5-flash</code></td></tr>
    <tr><td>Mistral Large 4 (<code>mistral-large-4-0</code>)</td></tr>
    <tr><td>Medium 3.5 (<code>mistral-medium-3-5-26-04</code>)</td></tr>
    <tr><td>Small 4 (<code>mistral-small-4-0-26-03</code>)</td></tr>
    <tr><td>Large 3</td></tr>
    <tr><td>Ministral 3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Status</th><td>5 Nano and 5 Flash are in public API Preview with downloadable weights.</td></tr>
    <tr><td>Large 4 is available through the Mistral API. Its weights were released on 2026-10-29. Small 4 is generally available. Medium 3.5 is deprecated. Use Large 4 for new integrations.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Context</th><td>5 Nano and 5 Flash each support a 1M context window with up to 256K output tokens.</td></tr>
    <tr><td>Large 4: 1M. Medium 3.5/Small 4: 256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Price or license</th><td>Per million tokens, in input / cache read / output order. Both use the Mistral Ecosystem Open Weight License.</td></tr>
    <tr><td>5 Nano · US$0.105/$0.0125/$0.30</td></tr>
    <tr><td>5 Flash · US$0.21/$0.025/$0.60</td></tr>
    <tr><td>US$ per million tokens. Large 4 input/cache/output: US$0.70/$0.07/$2.10; weights use the Mistral Ecosystem Open-Weight License. Medium 3.5 weights use Modified MIT. Small 4: $0.15/$0.60, Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Good for</th><td>Try 5 Nano for many short tasks and 5 Flash for coding or repeated tool calls.</td></tr>
    <tr><td>Compare reasoning, vision, coding, and tool use. For self-hosting, choose a model with released weights and license terms</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Large 4 is open-weight, not necessarily fully open source; commercial use by a Model-as-a-Service business requires a separate license. Assess memory and inference requirements before self-hosting; it is not a beginner model for an ordinary laptop. Do not treat the whole family as Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Official source</th><td><a href="https://docs.mistral.ai/models/mistral-large-4">Large 4 specs and pricing</a> · <a href="https://mistral.ai/news/mistral-large-4-oss/">Weight release and licensing</a> · <a href="https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B">Official model card</a></td></tr>
    <tr><td><a href="https://docs.mistral.ai/resources/release-notes">Release status</a> · <a href="https://docs.mistral.ai/models/mistral-medium-3-5-26-04">Medium 3.5</a> · <a href="https://docs.mistral.ai/models/mistral-small-4-0-26-03">Small 4</a></td></tr>
    <tr><td><a href="https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview">Mistral 5 Nano / Flash</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-20 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/hunyuan.svg" alt="" width="18" height="18" /> Hunyuan</strong></summary>

<a id="model-family-hunyuan" name="user-content-model-family-hunyuan"></a>

<table data-model-family="Hunyuan" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Models</th><td>Hy4 · <code>hy4</code></td></tr>
    <tr><td>Hy4 Flash · <code>hy4-flash</code></td></tr>
    <tr><td>Hy3 · <code>hy3</code></td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>All three are available through Tencent TokenHub.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Context</th><td>Hy4 / Hy4 Flash · 1M (960K input, 64K output)</td></tr>
    <tr><td>Hy3 · 256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Price or license</th><td>Guangzhou list prices in CNY per million tokens, in input / cache hit / output order.</td></tr>
    <tr><td>Hy4 · 6/0.30/18</td></tr>
    <tr><td>Hy4 alone receives a 50% discount through 2026-12-31 23:59:59 Beijing time. List prices apply afterwards.</td></tr>
    <tr><td>Hy4 Flash · 0.50/0.02/2</td></tr>
    <tr><td>Hy3 · 1/0.25/4</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Try the same image with Hy4 and Hy4 Flash to compare the fields they extract.</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Legacy versions <code>hy4-preview</code> and <code>hy3-preview</code> shut down on 2026-12-07 and 2026-08-31 respectively.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://cloud.tencent.com/document/product/1823/130051">TokenHub model list</a> · <a href="https://cloud.tencent.com/document/product/1823/130055">TokenHub pricing</a> · <a href="https://cloud.tencent.com/announce/detail/2391">Hy3 migration notice</a> · <a href="https://huggingface.co/tencent/Hunyuan-A13B-Instruct">Hunyuan-A13B-Instruct (downloadable weights)</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-20 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/glm.svg" alt="" width="18" height="18" /> GLM</strong></summary>

<a id="model-family-glm" name="user-content-model-family-glm"></a>

<table data-model-family="GLM" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">Models</th><td>GLM-5.4 (<code>glm-5.4</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Available via the Z.ai Model API</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M tokens, up to 128K output</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>API: US$1.40/$0.26/$4.40 per million tokens for input/cache hit/output</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Takes text, images, or files and returns text. Useful for multi-step tool work or coding from screenshots</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Reasoning is always enabled. See the model card for downloadable GLM-5.3 weights</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://docs.z.ai/guides/llm/glm-5.4">GLM-5.4</a> · <a href="https://docs.z.ai/guides/overview/pricing">Z.ai API</a> · <a href="https://huggingface.co/zai-org/GLM-5.3">GLM-5.3</a></td></tr>
  </tbody>
</table>

<p class="model-release-note">The model is also available through <a href="https://mistral.ai/news/glm-5-4/">Mistral Cloud</a>. The Coding Plan can use <code>glm-5.4[1m]</code> in Claude Code. Its usage is separate from the Model API. <a href="https://zcode.z.ai/en/docs/qa">ZCode FAQ</a></p>

<small>Checked · 2026-12-11 UTC · Official docs, API not tested</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/mimo-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/mimo.svg" alt="" width="18" height="18" /></picture> MiMo</strong></summary>

<a id="model-family-mimo" name="user-content-model-family-mimo"></a>

<table data-model-family="MiMo" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">Models</th><td>MiMo V2.6 Pro (<code>mimo-v2.6-pro</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Generally available API</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M context / 128K max output</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>Xiaomi API: US$0.435/$0.0036/$0.87 per million input/cache-hit/output; also listed as CNY 3/0.025/6</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Long tasks, tool calls, and multimodal agent input</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Confirm account region, quota, and billing; vendor benchmarks are not cross-model rankings</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://mimo.mi.com/models/en-US/mimo-v2.6-pro">MiMo V2.6 Pro specs and pricing</a> · <a href="https://mimo.mi.com/docs/en-US/api/model/list-models">MiMo API models</a> · <a href="https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL">MiMo-V2.6-Pro-RL (downloadable weights)</a></td></tr>
  </tbody>
</table>

</details>

<h3 id="model-access-archive">Historical reference</h3>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><picture><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/yi-dark.svg" /><img class="aaz-model-brand" src="../resources/ui/brands/yi.svg" alt="" width="18" height="18" /></picture> Yi</strong></summary>

<a id="model-family-yi" name="user-content-model-family-yi"></a>

<table data-model-family="Yi" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">Models</th><td>Yi-34B / Yi-9B and 200K variants</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Frozen / historical</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>200K (some older models)</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>Repository license; current API price not published</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Reproducing existing Yi experiments and historical self-hosted baselines</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Repository does not establish current maintenance or a frontier successor</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://github.com/01-ai/Yi">01.AI Yi repository</a></td></tr>
  </tbody>
</table>

</details>

<details markdown="1">
<summary>What to check for different tasks</summary>

- **Coding or tool use.** Compare GPT-6.2 Sol, GPT-6.3 Astra, or Gemini 4 Neon on a small task of your own. Check that the model supports the tools you need.
- **Long documents, images, or video.** Check what Gemini Helium or Kimi K3.1 Pro accepts, then try your own material.
- **Chinese text.** Compare DeepSeek V4.1 Flash and GLM-5.4 on the same task. Check prices, output limits, and availability.
- **Classifying or scoring fixed choices.** Jev 1.14 returns probabilities for Choice, Score, or Noul. Have a person or another model review low-confidence results. Ask for human approval before a high-risk action.
- **Offline or self-hosted use.** Check the license and hardware requirements for Llama 4, Qwen3-4B, or Gemma 4, then measure actual speed.

</details>

Want to speak to an assistant and hear its answer? Start with [Gemini Live 1](https://aistudio.google.com/docs/changelog#12-16-2026) (`gemini-live-1`) · [Live 1 pricing](https://aistudio.google.com/docs/pricing#gemini-live-1). Existing integrations can still use [Gemini 4 Live](https://aistudio.google.com/docs/models/gemini-4-live). For live translation, see [Gemini 4 Live Translate](https://aistudio.google.com/docs/models/gemini-4-live-translate).

**API and decision-model electives**: finish a standard request first, then compare what your task needs.

- **Ultrafast (paid lower-latency tier)** speeds up Astra and Sol 6.2 and other supported models. Check the [official guide](https://developers.openai.com/api/docs/guides/ultrafast-mode) for current rates.
- **Persistent reasoning** · Give Astra a task it can work through step by step, checking its results along the way. This experimental API feature gives one reasoning window up to 24 hours. See the [official guide](https://developers.openai.com/api/docs/guides/persistent-reasoning) before setting tool permissions, spending limits, and where a person should confirm.
<!-- decision-electives:start -->
- **Decisions API (a judgment interface, generally available)**: asks `gpt-6-luna` to classify, score, or estimate a probability from fixed answers. Each request allows up to 400 questions and does not execute tools. Standard cache-miss input is US$0.10 per million tokens, with no output-token charge. Check the [official guide](https://developers.openai.com/api/docs/guides/decisions) for caching, long-context, and regional surcharges; this is not the price of ordinary text generation.
- **Clef (a self-hostable decision model)**: gives text, images, and fixed choices a probability per answer; it does not write prose. Cloudflare's 27B weights use Apache-2.0. It is not a Jev model or a chat model. The [official model card](https://huggingface.co/Cloudflare/clef) uses H200 hardware in its test environment, which does not guarantee an ordinary laptop can run it. This is optional reading, not a local-run test.

Neither score is permission to act. Test errors with your own cases, then have code check permissions; hand uncertain or high-risk cases to a person.
<!-- decision-electives:end -->

<small>Persistent reasoning checked · 2026-12-11 UTC</small>

<small>GPT electives checked · 2026-10-15 UTC</small>

<small>Decisions and Clef references checked · 2026-10-23 UTC</small>

<small>Full table checked · 2026-12-20 UTC</small>

</details>

<details markdown="1">
<summary>🧪 Supplementary explanation, troubleshooting, and personal evaluation tools</summary>

**Why does the same question get slightly different answers?**

The model chooses the next token each time. With a low temperature, it is more likely to choose a high-probability token. With a high temperature, other tokens are more likely too. `max_tokens` sets only a limit, so an answer can be shorter.

**Where should I look when something goes wrong?**

- For `Connection refused`, make sure Ollama is running, then check that `base_url` uses port `11434`. If it is not running, execute `ollama serve`.
- If a model is missing, run `ollama list` to see what is installed. For this chapter's default model, run `ollama pull gemma4:e4b`.
- If the answer stops halfway, check `finish_reason`. If it is `length`, ask for a shorter answer or raise `max_tokens`. If the conversation is too long, remove unused content.
- Ollama returns empty content or `finish_reason="length"`: `max_tokens` caps one generation. In the reported setup (`gemma4:e4b` with Ollama 0.34.2), thinking may consume this budget; the Path A examples in Exercises 1, 2 and 6 set `reasoning_effort="none"` and accept only `finish_reason="stop"` with nonblank `content`. This is evidenced only for that model/version; verify compatibility before changing either. This is a per-call output limit, not a paid API quota.
- For a failed cloud request, record the model, status code, and request ID. Check the key and input length first. Retry only temporary connection or service problems.
- If the bill differs from your estimate, check input and output prices, then look for caching, batch, and plan rates.

**Third-party benchmarks**

[Artificial Analysis](https://artificialanalysis.ai/), [Arena AI](https://arena.ai/leaderboard/chat/text), [LLM Leaderboard](https://llmleaderboard.com/), [Hugging Face Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard), and [SuperCLUE](https://www.superclueai.com/) are tools for evaluating your task. They are not official provider specifications and cannot replace tests with your own data, prompts, and latency.

</details>

## Self-Check

- [ ] After Wen changed his answer, why should I still ask whether Wednesday morning works for An?
- [ ] If the calendar shows an open slot, can I send an invitation directly? Why?
- [ ] I can explain in my own words what tokens, context windows, and temperature each affect.
- [ ] I can say what a model learned during training and what it read from this message.

**If you also tried the code, check these two.**

- [ ] I can use `usage` to find the input and output token counts.
- [ ] I can estimate one cloud call and explain when I would choose local use.

> ✅ Continue to [Stage 2: Practice writing prompts](02-prompt-engineering.en.md). Try asking the assistant to check with you when something’s missing.
