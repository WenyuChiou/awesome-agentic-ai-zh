# Stage 1 — Language Models

<a id="stage-1--llm-basics" name="user-content-stage-1--llm-basics"></a>

> [繁體中文](./01-llm-basics.md) | **English** | [简体中文](./01-llm-basics.zh-Hans.md)

An, Mei, and Wen want to meet. Only two replied. Can you tell when all three are free?

In ChatGPT, Claude, or Gemini, a **large language model (LLM)** reads the text and replies one piece at a time.

<!-- freshness: canonical=stages/01-llm-basics.md; verified_on=2026-09-22; scope=models,pricing,availability,deprecations,model-lifecycle; max_age_days=90 -->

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

Wen now has class on Tuesday afternoon. Paste this into a new chat.

```text
An: Tuesday afternoon.
Mei: Tuesday afternoon or
Wednesday morning.
Wen: I have class on
Tuesday afternoon. I’m free
Wednesday morning.

From these messages alone,
can we tell when all three
are free? If not, who should
I ask? Draft one sentence
to ask them.
```

**Did the AI pick Wednesday too soon?** Mei and Wen are free Wednesday morning, but An only mentioned Tuesday. One question remains.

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

Think back to the first two messages. An and Mei are free Tuesday afternoon. Wen hasn’t replied yet.

## How does an agent do work?

What if Wen never replies? If you have permission to view all three calendars, you could ask an **agent** (an AI assistant that can use tools) to check availability.

- The **Model** uses what it knows so far to choose a next step. Whose calendar still needs checking?
- The **Harness** provides tools, checks permissions, and gives the results back to the model. It also handles the rules for pausing and stopping.

Think of these two parts as **Model + Harness**.

**Check permission before acting.** For now, only allow the assistant to check availability. If all three are free Tuesday afternoon, the agent shows you the time. Sending invitations needs separate permission.

You ask, “What’s the temperature in Taipei right now?” The question alone can’t tell the model the current temperature. If your program has a weather tool, the model can ask it to look up Taipei. Your program checks that the tool is allowed and a city is named, then calls the tool. The model uses the temperature it gets back to answer you. [Try it in Stage 3](./03-tool-use-and-hello-agent.en.md).

A **Prompt** gives the model a task and instructions. **Tools** can fetch information or take actions. **Memory** keeps information for later. **RAG** (Retrieval-Augmented Generation) finds relevant material so the model can answer with it.

![From data through pre-training and post-training to inference. The right panel lists the prompt, RAG, memory, tools, and harness used in an agent system.](../resources/diagrams/model-lifecycle-to-agent.en.png)

The left side shows how a model learns. **Inference** means using a trained model to answer a question. The right side shows how an agent uses that model with tools to do work. Using tools usually leaves the model's weights unchanged.

<a id="what-are-some-common-types-of-ai-agents" name="user-content-what-are-some-common-types-of-ai-agents"></a>

### What can an agent help you do?

One agent can help with more than one kind of work.

<div class="reader-route-table" role="region" tabindex="0" aria-label="Four common uses for AI agents" markdown="1">

| Common use | What could you ask it to do? |
| :--- | :--- |
| **Personal Agent** | Find a free time on the calendars, then wait for your approval before sending invitations. |
| **Coding Agent** | Fix a bug and run tests to check the result. |
| **Research Agent** | Find a few sources, check them, and summarize the main points with links. |
| **Business Workflow Agent** | Route support requests to the right team and hand uncertain cases to a person. |

</div>

## How do I start the first exercise?

**Using an existing assistant?** After the two chats above, try [writing a request in Stage 2](02-prompt-engineering.en.md). You can also [ask your assistant for a study plan](../resources/study-plan.en.md) that fits your schedule.

**Writing code?** Your program sends the question through an **API** (Application Programming Interface). Pick one of these two options.

- **Run it on your own computer** with [Exercise 1 · Local Ollama](#user-content-practice-1-local). This path has no model API fee from a provider.
- **Run it with a cloud API key you already have** with [Exercise 1 · Cloud Anthropic](#user-content-practice-1-cloud). Check the rates first.

After you get a reply, check `usage` in the response for the input and output token counts. To compare models, [look up model specifications](#user-content-model-reference).

## 🚪 Entry Conditions

Before you run the code, check the setup and cost. Local Ollama works without a cloud key.

<details markdown="1">
<summary>🧭 Expand time, prerequisites, environment, and budget</summary>

**Time and prerequisites**

Allow 5–8 hours for the coding exercises, spread over a week. If you're new to running Python, try the [small program in Stage 0](00-foundations.en.md#first-local-exercise). You can read about HTTP and REST later to see how programs send requests.

**Environment**

Path A needs [Ollama](https://ollama.com), `pip install openai`, and `ollama pull gemma4:e4b`. On a low-memory machine, use `gemma4:e2b`. Tool-use exercises from Stage 3 onward use `qwen2.5:3b`; do not mix that tag into the chat examples here. Path B needs `pip install anthropic` and `ANTHROPIC_API_KEY`.

**Budget**

The local path costs $0 per call (though it uses electricity and time). For 3–5 runs per exercise, cloud totals vary with prompt length and model; calculate each call from its `usage`, then multiply by the planned count. Each exercise below gives both a per-call reminder and a stage-budget method; these are teaching estimates, not billing guarantees.

</details>

## 📚 Required Reading

Read 1–3 to see how models learn and how to choose one. Use 4–7 to look up model details, tokens, or local setup.

1. [OpenAI: how models are developed](https://openai.com/policies/how-chatgpt-and-our-foundation-models-are-developed/) — the relationship between data, training, and models.
2. [Google Machine Learning: LLM tuning](https://developers.google.com/machine-learning/crash-course/llm/tuning) — the boundary between Prompt Engineering, Fine-tuning, and Distillation.
3. [Anthropic Claude model overview](https://platform.claude.com/docs/en/models/overview) — model names, context, and pricing entry point.
4. [OpenAI API models](https://developers.openai.com/api/docs/models) — model and pricing fields.
5. [Google Gemini models](https://ai.google.dev/gemini-api/docs/models) — GA/Preview status and context.
6. [Hugging Face LLM Course: Tokenizers](https://huggingface.co/learn/llm-course/chapter6/1) — how tokenizers split text.
7. [Ollama](https://ollama.com) — installing and serving local models.

## 🛠 Hands-On Exercises

### Exercise 1: LLM API (hello world)

**Outcome:** Get a reply from the model and read the output token count in `usage`.

**Per-call budget.** Ollama has a $0 model API charge. For Anthropic Haiku 5.5, use the input and output counts from your call. The rate is $0.10/$0.50 for prompts up to 100K tokens and $0.50/$2.50 for longer prompts. Both are USD per million input/output tokens.

**Stage budget.** Local runs still cost $0 in model API fees. Add up the actual charges from 3–5 cloud runs.

The examples use an **SDK** (Software Development Kit) to send requests from your program.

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

**Outcome:** Repeat one prompt and observe how language, temperature, and output length affect token use. Per-call budget: Ollama $0; Anthropic Haiku: calculate from that call's input/output usage and official rates. Stage budget: local is $0; add the actual `usage` from 3–5 repeated Path B tests.

<details markdown="1" open>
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
import sys, statistics
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

client = anthropic.Anthropic()
PROMPTS = {"Chinese": "用一句話描述一隻貓在做什麼。", "English": "Describe in one sentence what a cat is doing."}

for label, prompt in PROMPTS.items():
    output_tokens = []
    for _ in range(20):
        msg = client.messages.create(model="claude-haiku-4-5", max_tokens=80, temperature=1.0,
                                     messages=[{"role": "user", "content": prompt}])
        output_tokens.append(msg.usage.output_tokens)
    print(f"[{label}] input={msg.usage.input_tokens} output min/max/mean={min(output_tokens)}/{max(output_tokens)}/{sum(output_tokens)/len(output_tokens):.1f}")
```

The Anthropic call uses `client.messages.create()`, `usage.input_tokens`, and content blocks, which differ from the OpenAI-compatible fields in Ollama. Calculate the call's cost from its returned token counts.

</details>

### Exercise 3: Pricing / Latency

**Outcome:** Measure token cost and waiting time separately for the same small task. Per-call budget: Ollama $0; Anthropic Haiku: calculate from this call's input/output usage and official rates. Stage budget: local is $0; for Path B, run once to get actual counts, then multiply by your planned count.

<details markdown="1" open>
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

Choose 3–5 passages you have permission to use. Build a command-line tool that summarizes each with both Ollama and an Anthropic model. Log input and output token counts, wait time, and estimated cost. Check each summary for missing facts with the same checklist, then choose a model. This project uses all three core terms. You can try it before learning about RAG or agents.

<details markdown="1">
<summary>📦 Capstone acceptance checklist and other project entries</summary>

The finished project should show:

- Both paths and model names for the same input.
- Input/output tokens, latency, and per-call cost for each call.
- A fixed quality checklist rather than a purely subjective choice.
- When to use local versus cloud, and how to batch when context is insufficient.

The table below keeps the 17 original extension entries. They are optional, not required work. A recommendation is an editorial judgment, not GitHub popularity: `⭐⭐⭐⭐⭐` means skipping it would block the stage. Because every entry here is supplementary, the table honestly uses `⭐⭐⭐⭐`, `⭐⭐⭐`, or `⭐⭐` for historical reference and omits volatile star counts.

<table align="center">
  <thead><tr><th scope="col">Category</th><th scope="col">Resource</th><th scope="col">Link</th><th scope="col">Recommendation</th><th scope="col">Use / status</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Official API intro</th><td>Anthropic Cookbook</td><td><a href="https://github.com/anthropics/claude-cookbooks">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Claude API notebooks for tool use, batch, and prompt cache.</td></tr>
    <tr><td>Anthropic Courses</td><td><a href="https://github.com/anthropics/courses">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Archived official courses: read older examples, then check the current API Quickstart below before building.</td></tr>
    <tr><td>OpenAI Cookbook</td><td><a href="https://github.com/openai/openai-cookbook">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>OpenAI API, structured output, and function-calling examples.</td></tr>
    <tr><td>Anthropic Claude API Quickstart</td><td><a href="https://platform.claude.com/docs/en/get-started">Docs</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Quick path to a first Claude API call.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Chinese learning</th><td>datawhalechina/happy-llm</td><td><a href="https://github.com/datawhalechina/happy-llm">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Understand LLM principles and training in Chinese.</td></tr>
    <tr><td>datawhalechina/llm-universe</td><td><a href="https://github.com/datawhalechina/llm-universe">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Extends from API basics to knowledge bases and RAG.</td></tr>
    <tr><td>datawhalechina/llm-cookbook</td><td><a href="https://github.com/datawhalechina/llm-cookbook">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Chinese adaptation of an Andrew Ng course; updates are slower.</td></tr>
    <tr><td>jingyaogong/minimind</td><td><a href="https://github.com/jingyaogong/minimind">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Implement a small model from scratch; Apache-2.0.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">English course</th><td>Hugging Face — LLM Course</td><td><a href="https://huggingface.co/learn/llm-course/chapter1/1">Course</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Transformers, tokenizers, and the Hugging Face ecosystem.</td></tr>
    <tr><td>LangChain Academy</td><td><a href="https://academy.langchain.com/">Course</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Official free course including RAG and agents.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Local runtime</th><td>ollama/ollama</td><td><a href="https://github.com/ollama/ollama">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Local runtime used by this stage's Path A.</td></tr>
    <tr><td>ggml-org/llama.cpp</td><td><a href="https://github.com/ggml-org/llama.cpp">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Understand quantization and the local inference layer.</td></tr>
    <tr><td>mudler/LocalAI</td><td><a href="https://github.com/mudler/LocalAI">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>OpenAI-compatible self-hosted service.</td></tr>
    <tr><td>ml-explore/mlx</td><td><a href="https://github.com/ml-explore/mlx">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>Machine-learning framework for Apple Silicon.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">From-scratch</th><td>Karpathy — Let's build GPT from scratch</td><td><a href="https://www.youtube.com/watch?v=kCc8FmEb1nY">Video</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Build a GPT from scratch with PyTorch.</td></tr>
    <tr><td>rasbt/LLMs-from-scratch</td><td><a href="https://github.com/rasbt/LLMs-from-scratch">GitHub</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Work through tokenizers, attention, and training with code.</td></tr>
    <tr><td>karpathy/LLM101n</td><td><a href="https://github.com/karpathy/LLM101n">GitHub</a></td><td align="center" valign="middle">⭐⭐</td><td>Archived course outline; historical reference, not current teaching.</td></tr>
  </tbody>
</table>

**Other projects (by difficulty)**

- Beginner: multilingual token counter, one-sentence summarizer, temperature comparison sheet.
- Intermediate: cross-provider prompt evaluator, retry wrapper, local-model latency dashboard.
- Extension: batched document summarizer, configurable model router, privacy-focused local inference service.

</details>

### Exercise 4: Cross-Provider Comparison

**Outcome:** Compare providers on one prompt and record differences without treating one run as a ranking. Per-call budget: Path A Ollama $0; Path B uses each provider's actual token pricing. Stage budget: local is $0; run one cloud call per provider first, then estimate 3–5 evaluation sets.

<details markdown="1">
<summary>🔬 Exercise 4 details (optional)</summary>

- **Path A (Ollama, main practice):** Use the Ollama call in [`examples/stage-1/04-cross-provider/`](../examples/stage-1/04-cross-provider/) as the local baseline.
- **Path B (Anthropic, optional):** Add the Anthropic SDK to the same dataset; if you add OpenAI or Google too, record model, parameters, tokens, and failures for each.
- Compare style, length, format adherence, and omitted facts. Treat this as a small task evaluation, not an official specification or universal ranking.

The starter runs three SDKs in parallel and skips providers without keys. It is illustrative, not a chapter-length tutorial.

</details>

### Exercise 5: Error Handling

**Outcome:** Write a testable flow for classifying errors, retrying, and stopping. Per-call budget: Path A Ollama $0; Path B costs nothing when it uses mocks. Stage budget: local and mock tests are $0; if you add a cloud integration test, limit it to 1–2 calls and add actual token costs.

<details markdown="1">
<summary>🧰 Exercise 5 details (optional)</summary>

- **Path A (Ollama, main practice):** Run the mock-based tests in [`examples/stage-1/05-error-handling/`](../examples/stage-1/05-error-handling/) first, then observe recoverable network errors against the local endpoint.
- **Path B (Anthropic, optional):** Attach Anthropic exception types to the same retry wrapper; invalid keys and overlong contexts must not retry forever.
- Cover an invalid key, an overlong prompt, and a network interruption. Give exponential backoff a cap and a clear maximum attempt count.

The starter verifies retry logic without actually disconnecting the network. It is illustrative, not a chapter-length tutorial.

</details>

### Exercise 6: Local LLM

**Outcome:** Start Ollama locally and call a local model through an OpenAI-compatible API. Per-call budget: Ollama $0 (plus hardware electricity); Path B uses actual cloud token pricing. Stage budget: local is $0; if you make one Anthropic quality comparison, limit it to 1–3 calls and record `usage`.

**Optional advanced reading (not tested):** [Inkling 2 Mini](https://thinkingmachines.ai/model-card/inkling-2-mini/) publishes Apache 2.0 weights (license checked 2026-12-01 UTC) and takes text and images as input, with text output. Compare multimodal deployment costs; keep the Ollama starter.

<details markdown="1">
<summary>🦙 Exercise 6 details (optional)</summary>

**Path A (Ollama, main runnable path):**

```bash
# 1. Install Ollama: https://ollama.com
ollama pull qwen2.5:3b
ollama serve  # default port: 11434
```

```python
# Requires: pip install openai
# Before running: Ollama is serving and qwen2.5:3b is installed
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # Ollama does not validate this placeholder
)

r = client.chat.completions.create(
    model="qwen2.5:3b",
    messages=[{"role": "user", "content": "Explain ReAct in three sentences."}],
)

text = r.choices[0].message.content
print("Response:", text)

# === Self-check ===
assert len(text) > 10, "The response is too short; Ollama may not be running"
print("✅ Exercise 6 passed — local Ollama responded through an OpenAI-compatible API")
print("💡 This call cost $0, apart from your electricity")
```

**Path B (Anthropic, optional):** Send the same ReAct prompt to `claude-haiku-4-5`, save the response and `msg.usage`, then compare format adherence, latency, and cost with Path A. Do not treat the cloud result as a specification guarantee for the local model.

Without Ollama, replace `base_url` with [LM Studio](https://lmstudio.ai) (`http://localhost:1234/v1`) or a [vLLM](https://github.com/vllm-project/vllm) endpoint. The interface is similar, but model tags and hardware requirements must be checked again.

</details>

<a id="scene-based-model-picker" name="user-content-scene-based-model-picker"></a>
<a id="where-does-the-model-run" name="user-content-where-does-the-model-run"></a>

### Look up model specifications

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
| <a href="#user-content-model-family-deepseek"><strong>DeepSeek V4.1 Flash 1017</strong></a> | A downloadable model from the DeepSeek family. |

</div>

**Cloud API. Use the provider's model over the internet.**

<div class="reader-model-picker" markdown="1">

| Model | What to know first |
| :--- | :--- |
| <a href="#user-content-model-family-claude"><strong>Claude Haiku 5.5</strong></a> · <a href="#user-content-model-family-claude"><strong>Claude Opus 5.5</strong></a> | Try Haiku for the exercise. Compare Opus (frontier) for harder work. |
| <a href="#user-content-model-family-gpt"><strong>GPT-6.2 Sol</strong></a> · <a href="#user-content-model-family-gpt"><strong>GPT-6.3 Astra</strong></a> | Start with Sol for general work. Compare Astra (frontier) for harder work. |
| <a href="#user-content-model-family-gemini"><strong>Gemini 4 Hydrogen</strong></a> · <a href="#user-content-model-family-gemini"><strong>Gemini 4 Neon</strong></a> · <a href="#user-content-model-family-gemini"><strong>Gemini 4 Carbon</strong></a> | Check the supported input formats. Compare Carbon (frontier) for harder work. |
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
    <tr><th scope="row">Price or license</th><td>Gemma 4 Terms/license; not Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Edge, local use, constrained-hardware experiments</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Read the license terms; hardware needs vary by model</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://ai.google.dev/gemma/docs/core">Gemma core docs</a> · <a href="https://ai.google.dev/gemma/terms">Gemma Terms</a></td></tr>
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
    <tr><th scope="row">Limits</th><td>Scout needs H100-class hardware; license is not Apache/MIT</td></tr>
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

<small>Checked · 2026-12-11 UTC · Astra 6.3 API and pricing · Other GPT models checked 2026-10-26 and 2026-11-19 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/gemini.svg" alt="" width="18" height="18" /> Gemini</strong></summary>

<a id="model-family-gemini" name="user-content-model-family-gemini"></a>

<table data-model-family="Gemini" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Models</th><td>Gemini 4 Hydrogen (<code>gemini-4-hydrogen</code>)</td></tr>
    <tr><td>Gemini 4 Neon (<code>gemini-4-neon</code>)</td></tr>
    <tr><td>Gemini 4 Carbon (<code>gemini-4-carbon</code>)</td></tr>
    <tr><td>Gemini 3.8 Flash</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Status</th><td>Hydrogen: stable; free and paid tiers in AI Studio / Gemini API. Quotas vary by project, model and tier; check account availability separately.</td></tr>
    <tr><td>Neon and Carbon: generally available on paid API tiers, with no free tier. Paid Carbon API access began on 2026-11-10.</td></tr>
    <tr><td>Flash: generally available.</td></tr>
    <tr><td>Deprecation. Google has deprecated Gemini 4 Argon (<code>gemini-4-argon</code>). Starting 2026-12-15, AI Studio will remove it from its selector. API calls to the old ID will route to Gemini 4 Carbon and use Carbon pricing. <a href="https://aistudio.google.com/docs/changelog#12-01-2026">Official migration notice</a></td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Context</th><td>Flash: 1,048,576 context / 65,536 max output.</td></tr>
    <tr><td>Carbon: Input and output share 1,048,576 tokens. Default synchronous output cap is 65,536.</td></tr>
    <tr><td>Neon: Input and output share 1,048,576 tokens. Default synchronous output cap is 65,536.</td></tr>
    <tr><td>Hydrogen: a unified 1,048,576-token window shared by input, thinking and output; the default synchronous cap of 65,536 includes thinking plus output. Long decode needs a higher max_output_tokens with background execution or client-side continuation, within the shared window.</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">Price or license</th><td>Standard API, US$ per million tokens. Each row labels its price order.</td></tr>
    <tr><td>Hydrogen Standard: per million tokens, input/output (including thinking) $1.50/$7.50; implicit cached input $0.075. Tool charges are separate.</td></tr>
    <tr><td>Neon: input/cache/output $3/$0.15/$15.</td></tr>
    <tr><td>Carbon through 2026-11-30: input/cache/output $2/$0.10/$10.</td></tr>
    <tr><td>Carbon from 2026-12-01: input/cache/output $4/$0.20/$20.</td></tr>
    <tr><td>Flash through 2026-12-31: $0.75/$3.75 input/output.</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Good for</th><td>Hydrogen: multimodal input, text output, function calling and structured outputs; an Agent comparison option, official update / not hands-on verified.</td></tr>
    <tr><td>Carbon for long, multi-step coding work.</td></tr>
    <tr><td>Neon for complex coding or analysis where speed matters.</td></tr>
    <tr><td>Flash for multimodal and Agent practice.</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Limits</th><td>For long outputs, check the model's long decode support and shared 1M window.</td></tr>
    <tr><td>Carbon and Neon support automatic caching only. Output prices include thinking tokens. Tools may cost extra.</td></tr>
    <tr><td>This chapter still starts with local models.</td></tr>
    <tr><td>Hydrogen supports implicit caching only, not explicit caching, Live API or image/audio generation. Free-tier content may improve products; Standard paid-tier content does not, subject to terms.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Official source</th><td><a href="https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash">Gemini 3.8 Flash</a> · <a href="https://ai.google.dev/gemini-api/docs/pricing">Gemini API pricing</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-carbon">Carbon specs</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/">API availability</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-neon">Neon specs</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/">Launch announcement</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-hydrogen">Hydrogen specs</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-4-hydrogen">Hydrogen pricing</a> · <a href="https://aistudio.google.com/docs/whats-new-gemini-4-hydrogen">Hydrogen migration</a> · <a href="https://aistudio.google.com/docs/terms">Terms</a> · <a href="https://aistudio.google.com/docs/rate-limits">Rate limits</a> · <a href="https://aistudio.google.com/docs/long-decode">Long decode</a></td></tr>
  </tbody>
</table>

<small>Checked · Gemini family 2026-10-29 UTC · Hydrogen 2026-11-15 UTC · Neon/Carbon 2026-11-19 UTC · Argon retirement and voice models 2026-12-03 UTC</small>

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
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Models</th><td>TypeSafe direct: stable Jev 1.13 (<code>jev-1.13.0</code> / <code>jev-latest</code>)</td></tr>
    <tr><td>Preview Jev 1.14 (<code>jev-1.14.0</code> / <code>jev-preview</code>)</td></tr>
    <tr><td>Cloudflare route: <code>typesafe/jev</code></td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>1.13: official model; 1.14: Preview. Service remains in early access</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>TypeSafe direct: 64K per request, 32K for <code>state</code> plus the longest question. Cloudflare route: 32K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>TypeSafe direct: US$0.042 per million input tokens, output is unmetered. Cloudflare route: see the Cloudflare dashboard</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Fixed-choice classification, routing, rubric scoring, and guardrail judgments</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Does not generate free-form text; probability is not correctness. Your code and Eval set thresholds, permissions, and fallbacks. 262K long context and images require separate opt-in; experimental, not defaults</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://docs.typesafe.ai/models">TypeSafe model specs</a> · <a href="https://docs.typesafe.ai/introduction">Jev introduction</a> · <a href="https://typesafe.ai/blog/introducing-system-one-models-and-jev">Early-access announcement</a> · <a href="https://developers.cloudflare.com/ai/models/typesafe/jev/">Cloudflare route</a> · <a href="https://docs.typesafe.ai/images">Image limits</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-10-15 UTC</small>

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
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Models</th><td>V4.1 Flash 1017 (<code>deepseek-flash</code>)</td></tr>
    <tr><td>V4 Pro 0813 (<code>deepseek-v4-pro</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Both APIs are officially available; Flash 1017 also has released weights. Old V4 Flash is retired.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M context / 384K max output</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td><p>USD (US$) per million tokens; values below are peak/off-peak.</p><p>Flash cache-miss input US$0.30/$0.15, output US$1.20/$0.60, and cache-hit input US$0.006/$0.003.</p><p>Pro cache-miss input US$1.32/$0.66, output US$3.96/$1.98, and cache-hit input US$0.044/$0.022.</p><p>Flash 1017 released weights are MIT; self-hosted hardware and runtime costs are separate.</p></td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Reasoning, coding, high-token workloads</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td><p>The legacy <code>deepseek-v4-flash</code> name still routes to Flash 1017. The legacy <code>deepseek-v4-flash-vision-exp</code> name also routes to the new version. A legacy name working does not mean the old model is still served.</p><p>Peak: Mon–Fri UTC 01:00–04:00 and 06:00–10:00. Chinese public holidays are not peak; other times are off-peak.</p><p>Flash 1017 weights are a large model; do not treat them as a typical laptop starting point.</p></td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://api-docs.deepseek.com/quick_start/pricing/">DeepSeek models and pricing</a> · <a href="https://api-docs.deepseek.com/updates/">Changelog</a> · <a href="https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017">Flash 1017 official weights</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-10-23 UTC</small>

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
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Models</th><td>MiniMax M4 (<code>MiniMax-M4</code>)</td></tr>
    <tr><td>MiniMax M3.1 Flash (<code>MiniMax-M3.1-Flash</code>)</td></tr>
    <tr><td>MiniMax M3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>M4 and M3.1 Flash: available via MiniMax API<br />M3: legacy API and open weights</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>M4 and M3: 1M tokens. For M3.1 Flash, check the endpoint documentation</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Price or license</th><td>Per million input / cached input / output tokens</td></tr>
    <tr><td>M4: US$0.80/$0.05/$3.10</td></tr>
    <tr><td>M3.1 Flash: US$0.15/$0.015/$0.60</td></tr>
    <tr><td>M3 weights use the MiniMax Community License</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>M4: multi-step coding or visual tasks. M3.1 Flash: repeated text tasks. M3: compare for self-hosting</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>M4 weights are planned. Read the M3 license before self-hosting or distributing the weights</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://platform.minimax.io/docs/pricing/overview">MiniMax API</a> · <a href="https://www.minimax.io/blog/m4">MiniMax M4</a> · <a href="https://huggingface.co/MiniMaxAI/MiniMax-M3">MiniMax M3</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-11 UTC · Official docs, API not tested</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/muse.webp" alt="" width="18" height="18" /> Muse</strong></summary>

<a id="model-family-muse" name="user-content-model-family-muse"></a>

<table data-model-family="Muse" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Models</th><td>Muse Wonder (<code>muse-wonder-1.0</code>)</td></tr>
    <tr><td>Muse Spark 1.3 (<code>muse-spark-1.3</code> / <code>muse-spark-1.3-contributor</code>)</td></tr>
    <tr><td>Muse Ember 1.1 (<code>muse-ember-1.1</code>)</td></tr>
    <tr><td>Muse Glimmer 30B</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Wonder and Spark: preview API. Ember: API access in Standard mode. Glimmer: open weights</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Wonder, Spark and Ember: 1,048,576. Glimmer: 131K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>Per million input/cache-hit/output tokens. Wonder Standard: US$4/$0.20/$20. Spark Standard: US$1.25/$0.15/$4.25. Spark Contributor: US$0.10/$0.002/$0.20, allowing Meta to train on content. Glimmer: Apache 2.0<br />Ember 1.1 Standard: US$0.07/$0.002/$0.35. No long-context surcharge</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Wonder for comparing long tasks and multi-file coding. Spark for focused cloud tasks; Glimmer for local agents. Ember can handle repeated classification, field extraction, or tool calls.</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Product Muse, API models, and open weights differ. Wonder API has no Contributor mode. Wonder Full requires specific Muse Code subscriptions, not max effort. Spark 1.3 audio support remains incomplete</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://dev.meta.ai/docs/models">Meta Model API models</a> · <a href="https://dev.meta.ai/docs/pricing-rate-limits">Pricing and data plans</a> · <a href="https://huggingface.co/meta-models/Muse-Glimmer-30B">Muse Glimmer</a> · <a href="https://dev.meta.ai/docs/muse-ember">Muse Ember</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-11 UTC · Official docs, API not tested</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/mistral.svg" alt="" width="18" height="18" /> Mistral</strong></summary>

<a id="model-family-mistral" name="user-content-model-family-mistral"></a>

<table data-model-family="Mistral" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Models</th><td>Mistral Large 4 (<code>mistral-large-4-0</code>)</td></tr>
    <tr><td>Medium 3.5 (<code>mistral-medium-3-5-26-04</code>)</td></tr>
    <tr><td>Small 4 (<code>mistral-small-4-0-26-03</code>)</td></tr>
    <tr><td>Large 3</td></tr>
    <tr><td>Ministral 3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Large 4 is available through the Mistral API. Its weights were released on 2026-10-29. Small 4 is generally available. Medium 3.5 is deprecated. Use Large 4 for new integrations.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>Large 4: 1M. Medium 3.5/Small 4: 256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>US$ per million tokens. Large 4 input/cache/output: US$0.70/$0.07/$2.10; weights use the Mistral Ecosystem Open-Weight License. Medium 3.5 weights use Modified MIT. Small 4: $0.15/$0.60, Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Compare reasoning, vision, coding, and tool use. For self-hosting, choose a model with released weights and license terms</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Large 4 is open-weight, not necessarily fully open source; commercial use by a Model-as-a-Service business requires a separate license. Assess memory and inference requirements before self-hosting; it is not a beginner model for an ordinary laptop. Do not treat the whole family as Apache 2.0</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://docs.mistral.ai/models/mistral-large-4">Large 4 specs and pricing</a> · <a href="https://mistral.ai/news/mistral-large-4-oss/">Weight release and licensing</a> · <a href="https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B">Official model card</a> · <a href="https://docs.mistral.ai/resources/release-notes">Release status</a> · <a href="https://docs.mistral.ai/models/mistral-medium-3-5-26-04">Medium 3.5</a> · <a href="https://docs.mistral.ai/models/mistral-small-4-0-26-03">Small 4</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-11-25 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/hunyuan.svg" alt="" width="18" height="18" /> Hunyuan</strong></summary>

<a id="model-family-hunyuan" name="user-content-model-family-hunyuan"></a>

<table data-model-family="Hunyuan" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="row">Models</th><td><code>Hy3</code> (TokenHub)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>Generally available</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>API: CNY 0.25/1/4 per million tokens for cache hit/input/output</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Chinese reasoning and Tencent Cloud integration</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td><code>hy3-preview</code> shut down on 2026-08-31; Hy4 remains Preview</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://cloud.tencent.com/document/product/1823/130051">TokenHub model list</a> · <a href="https://cloud.tencent.com/document/product/1823/130055">TokenHub pricing</a> · <a href="https://cloud.tencent.com/announce/detail/2391">Hy3 migration notice</a> · <a href="https://huggingface.co/tencent/Hunyuan-A13B-Instruct">Hunyuan-A13B-Instruct (downloadable weights)</a></td></tr>
  </tbody>
</table>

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
- **Long documents, images, or video.** Check what Gemini 4 Hydrogen or Kimi K3.1 Pro accepts, then try your own material.
- **Chinese text.** Compare DeepSeek V4.1 Flash and GLM-5.3 on the same task. Check prices, output limits, and availability.
- **Classifying or scoring fixed choices.** Jev 1.13 (service in early access) returns probabilities for Choice, Score, or Noul. Have a person or another model review low-confidence results. Ask for human approval before a high-risk action.
- **Offline or self-hosted use.** Check the license and hardware requirements for Llama 4, Qwen3-4B, or Gemma 4, then measure actual speed.

</details>

For an agent that listens and answers by voice in real time, start with [Gemini 4 Live](https://aistudio.google.com/docs/models/gemini-4-live). For live speech translation, see [Gemini 4 Live Translate](https://aistudio.google.com/docs/models/gemini-4-live-translate). Both use the Live API. Check [official pricing](https://aistudio.google.com/docs/pricing#gemini-4-live) before running them.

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

<small>Full table checked · 2026-09-22 UTC</small>

</details>

<details markdown="1">
<summary>🧪 Supplementary explanation, troubleshooting, and personal evaluation tools</summary>

**Why temperature changes output**

At each step an LLM predicts a probability distribution for the next token, then chooses a candidate using its settings. Low temperature concentrates the distribution; high temperature gives less common candidates more chance. `max_tokens` is an output ceiling, not a promised length. This is a simplified mental model; behavior still depends on the provider's implementation.

**Common problems**

- `Connection refused`: make sure `ollama serve` is running and the `base_url` port is 11434.
- Model not found: run `ollama list`, then install with `ollama pull gemma4:e4b`; do not guess a tag.
- Truncated response: check `finish_reason` and the model's context window first. If `finish_reason="length"` and the answer is incomplete, modestly raise `max_tokens` or shorten the requested answer; if the prompt and conversation history exceed the context window, shorten the input.
- Ollama returns empty content or `finish_reason="length"`: `max_tokens` caps one generation. In the reported setup (`gemma4:e4b` with Ollama 0.34.2), thinking may consume this budget; both Path A examples set `reasoning_effort="none"` and accept only `finish_reason="stop"` with nonblank `content`. This is evidenced only for that model/version; verify compatibility before changing either. This is a per-call output limit, not a paid API quota.
- API failure: save the model, status code, and request id. Retry only temporary network/service errors; fix authentication and context errors first.
- Cost mismatch: multiply input and output separately; cache hits, batches, and plans can change the actual price.

**Third-party benchmarks**

[Artificial Analysis](https://artificialanalysis.ai/), [Arena AI](https://arena.ai/leaderboard/chat/text), [LLM Leaderboard](https://llmleaderboard.com/), [Hugging Face Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard), and [SuperCLUE](https://www.superclueai.com/) are tools for evaluating your task. They are not official provider specifications and cannot replace tests with your own data, prompts, and latency.

</details>

## Self-Check

- [ ] Without Wen's reply, I can name the two people who are free and say whose availability is missing.
- [ ] I can explain why permission to check a calendar doesn't cover sending an invitation.
- [ ] I can explain how tokens, the context window, and temperature affect a reply.

**If you tried the code, check two more things.**

- [ ] I ran Exercise 1 with a local or cloud API and found the input and output token counts in `usage`.
- [ ] I can use both counts and cloud rates to estimate a cost, explain my choice of local or cloud, and name a limitation.

> ✅ In [Stage 2 — Prompt Engineering](02-prompt-engineering.en.md), try adding “Ask me first if anything is missing” to your request.
