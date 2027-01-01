# Stage 1 — Language Models

> [繁體中文](./01-llm-basics.md) | [简体中文](./01-llm-basics.zh-Hans.md) | **English**

<a id="stage-1--llm-basics" name="user-content-stage-1--llm-basics"></a>

“I got lunch wrong. It was TWD 130.” How does the assistant know to replace the 120 you listed for lunch? It can refer back to the three meals in the conversation.

The same idea helps with travel plans. If you ask <a class="agent-product" href="https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/"><img class="aaz-brand-icon" src="../resources/ui/brands/muse.webp" alt="" width="24" height="24" align="absmiddle" /> <strong>Meta Muse</strong></a> “It’s going to rain in Tokyo. What should I pack?” it might suggest an umbrella.

A **Large Language Model (LLM)** helps the assistant answer. Think of it as the assistant’s brain. How does it get from “rain” to “umbrella”?

<!-- freshness: canonical=stages/01-llm-basics.md; verified_on=2026-12-20; scope=models,pricing,availability,deprecations,model-lifecycle; max_age_days=90 -->

## 📌 Learning goals

- Explain how a model builds a sentence.
- Tell what information a model can use and how much fits at once.
- Spot facts that need checking.
- Decide when to use a cloud model or run one on your device.

<a id="how-does-a-language-model-answer" name="user-content-how-does-a-language-model-answer"></a>
<a id="try-it" name="user-content-try-it"></a>
<a id="what-changed" name="user-content-what-changed"></a>
<a id="what-can-the-model-use" name="user-content-what-can-the-model-use"></a>

### “On your way out, remember to take…”

You might finish that sentence with “your keys,” “your phone” or “your wallet.” Add “It’s going to rain in Tokyo today.” Does “an umbrella” come to mind now?

A model generates text a bit like finishing that sentence. Each piece of text the model handles is called a **token**. Given the text so far, the model estimates the probability of each possible next token. The system picks one, adds it to the text and repeats the process.

**Using an assistant (A)?** Read up to “Required reading”, try the first four [self-check](#self-check) questions, then go to Stage 2. **Having an assistant edit code (B)?** Read the first two required items too. **Writing code yourself (C)?** Do [the first exercise](#how-do-i-start-the-first-exercise). You’ll need it for C1.

<a id="three-core-terms" name="user-content-three-core-terms"></a>
<a id="1-token" name="user-content-1-token"></a>
<a id="2-context-window" name="user-content-2-context-window"></a>
<a id="3-temperature" name="user-content-3-temperature"></a>

<a id="six-core-terms"></a>
## 🧩 Six core terms

Start a fresh chat and say only “Change it to 130.” Without the list of meals, can the assistant tell you mean lunch?

Start with the first three terms. Get the idea of the fourth. Save the last two for when you write code.

<div class="reader-core-terms" role="region" tabindex="0" aria-label="Six language model terms">
<table align="center">
  <thead><tr><th scope="col">Question</th><th scope="col">Term</th><th scope="col">What it means</th><th scope="col">Why it matters</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">What information can the model use?</th><td><strong>Token</strong></td><td>A small unit of text.</td><td>One word can take several tokens. Counting words alone won’t tell you the total.</td></tr>
    <tr><td><strong>Context</strong></td><td>The information available for this reply.</td><td>The line about lunch tells you which expense to change.</td></tr>
    <tr><td><strong>Context Window</strong></td><td>How many tokens fit at once. Think of the space on a desk.</td><td>Your question, the material you supply and the answer all take up space.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">How is the next token chosen?</th><td><strong>Temperature</strong></td><td>Lower values favor the likeliest tokens.</td><td>At higher values, less common wording has a better chance.</td></tr>
    <tr><td><strong>Top-K</strong></td><td>Keep only the K most likely tokens.</td><td>With K set to 3, the system chooses from the top three at this step.</td></tr>
    <tr><td><strong>Top-P</strong></td><td>Keep the likeliest tokens until their probabilities add up to at least P.</td><td>With chances of 60%, 30% and 10%, the first two add up to 90%. Setting P to 0.9 keeps those two.</td></tr>
  </tbody>
</table>
</div>

You can use a chat assistant without changing these settings. Even a low temperature won't tell the model whether a museum is open today.

### Can I rely on an answer that sounds right?

“The museum opens every day at 9 a.m.” sounds plausible. If the museum’s website says it’s closed today, you could end up at a locked door.

A model can invent something that sounds true. This is called a **hallucination**. For ticket prices and opening hours, check the source and the date you plan to visit.

**Check permission before acting**. The model can suggest a museum. To buy tickets, the assistant needs access to a booking tool and your go-ahead.

### Cloud or local?

- A **cloud model** runs on the provider’s computers. To try planning a trip, start with the assistant you already use.
- A **local model** runs on your device. If you want to work offline, check that your computer can run it. You’ll still need a connection for the latest closure notices.

[Check model specifications](#user-content-model-reference) when you need to compare versions, usage limits or prices.

## 📚 Required reading

Start with the first two readings on learning and tokenization. The second includes code, but the explanations are enough for now. On Track A, you can skip this list and still do every exercise. Use the rest as references when choosing a model or trying the exercises.

1. [OpenAI: How models learn](https://openai.com/policies/how-chatgpt-and-our-foundation-models-are-developed/) — How does training data affect a model?
2. [Hugging Face tokenization examples](https://huggingface.co/learn/llm-course/chapter2/4) — How do the pieces change when you split a sentence into characters, words or parts of words?
3. [Google: Adjusting language models](https://developers.google.com/machine-learning/crash-course/llm/tuning) — What is the difference between prompting, fine-tuning, and distillation?
4. [Anthropic: Claude model overview](https://platform.claude.com/docs/en/models/overview) — How much can a model read, and how is it priced?
5. [OpenAI model documentation](https://developers.openai.com/api/docs/models) — Check model names and rates.
6. [Google Gemini model documentation](https://ai.google.dev/gemini-api/docs/models) — See which versions are still in preview and how much they can read.
7. [Ollama website](https://ollama.com) — Install and start the local service.

The assistant got the opening hours right but packed four stops into one day. You asked for a relaxed trip. What would make that clearer? [Try writing a prompt in Stage 2](02-prompt-engineering.en.md).

<a id="how-a-model-moves-from-data-to-an-agent" name="user-content-how-a-model-moves-from-data-to-an-agent"></a>
<a id="what-comes-after-on-tuesday-afternoon-i-have" name="user-content-what-comes-after-on-tuesday-afternoon-i-have"></a>
<a id="will-the-model-answer-your-question" name="user-content-will-the-model-answer-your-question"></a>
<a id="where-did-the-answer-tuesday-afternoon-come-from" name="user-content-where-did-the-answer-tuesday-afternoon-come-from"></a>
<a id="what-if-wen-changes-his-answer" name="user-content-what-if-wen-changes-his-answer"></a>
<a id="how-can-we-teach-the-model-to-ask-first" name="user-content-how-can-we-teach-the-model-to-ask-first"></a>
<a id="how-does-an-agent-do-work" name="user-content-how-does-an-agent-do-work"></a>

<a id="how-does-a-model-learn"></a>
## 🎓 How does a model learn?

During **training**, a model learns from examples. Using what it has learned to answer your question is called **inference**.

<details markdown="1" class="model-training-options">
<summary>Optional · From training a model to building an agent</summary>

**Learning to continue text.** A model practices predicting the next token on large amounts of data. Training adjusts the values that shape its predictions, called **weights**, based on how far its predictions were from the original text. This is **Pre-training**. A pretrained **Base Model** can already continue a sentence.

<!-- model-view:1-3 -->

**Following instructions.** When you ask where to go on a rainy day, you want ideas for indoor activities. Developers use examples and feedback during **Post-training**. An **Instruct Model** has learned to follow instructions. Adjusting weights with a specific set of examples is called **Fine-tuning**.

- **Supervised Fine-Tuning (SFT)** shows the model good answers to learn from.
- **Direct Preference Optimization (DPO)** uses pairs of answers to teach the model to favor the preferred response.
- **Reinforcement Learning (RL)** uses rewards. When human judgments guide that learning, it’s called **Reinforcement Learning from Human Feedback (RLHF)**.

<!-- model-view:4-5 -->

**What did you supply this time?** Training taught the model the link between rain and umbrellas. You supplied the information about rain in Tokyo today. **Inference** usually leaves the weights unchanged.

<!-- model-view:6 -->

**How can an agent check for closures?** Your **Prompt** describes the task. The model might suggest checking the museum website. The **Agent Harness** handles permissions, stopping if access is denied. It can use **Tools** such as a browser to carry out authorized actions. That’s how **Model + Harness** work together.

Some agents use **Memory** to retain information about your preferences. Finding the museum’s notice and then answering from it is an example of **Retrieval-Augmented Generation (RAG)**.

Read steps 1–5 along the top to see how the model learns. Step 6 at the bottom right shows how it answers. At the bottom left, the agent system sits around the model.

![Steps 1 to 3 along the top are data, pre-training and the base model. Step 4 is post-training, taught in three ways, SFT, DPO and RLHF. Step 5 is the instruct model. Step 6 at the bottom right is inference, which reads this question and writes an answer. At the bottom left, the agent system has a prompt, RAG, memory, tools and a harness, with an arrow to inference.](../resources/diagrams/model-lifecycle-to-agent.en.png)

**Group Relative Policy Optimization (GRPO)** compares several answers to the same question. **Parameter-Efficient Fine-Tuning (PEFT)** updates only a small number of parameters. For example, **Low-Rank Adaptation (LoRA)** trains small additional matrices.

**Distillation** lets a smaller model learn from another model. **Quantization** represents numbers with fewer bits. Explore the [model training guide](../resources/model-training-guide.en.md).

</details>

<a id="what-are-some-common-types-of-ai-agents" name="user-content-what-are-some-common-types-of-ai-agents"></a>
<a id="what-can-an-agent-help-you-do" name="user-content-what-can-an-agent-help-you-do"></a>

See <a href="00-foundations.en.md#agent-types" target="_self">what other assistants can do</a>, [practice with AI](../resources/study-plan.en.md), or [see how a program checks the weather](./03-tool-use-and-hello-agent.en.md).

<a id="how-do-i-start-the-first-exercise" name="user-content-how-do-i-start-the-first-exercise"></a>

<a id="want-to-ask-a-model-from-your-code-optional" name="user-content-want-to-ask-a-model-from-your-code-optional"></a>

## 💻 Want to ask a model from your code? (Suggested first for Track C)

Your program sends a question and receives the answer through an **Application Programming Interface (API)**. Pick one path.

**Do I pay API fees to chat in the app?** Your plan usually covers the app’s built-in chat. The API prices below apply when a program calls the model.

- **Local Ollama** runs on your computer with no model API fees.
- **Anthropic cloud** needs an API key. Check prices first.

Install the tools below, then try [Exercise 1](#exercise-1-ask-a-model-from-code).

<a id="-entry-conditions"></a>
## 🚪 Entry requirements

Both versions need [`uv`](../resources/setup-guide.en.md#install-python), which gets Python ready for you. For the local version, also install [Ollama](https://ollama.com) and run `ollama pull gemma4:e4b` in a terminal to download the model. You need no cloud key.

First time opening a terminal? Search for “PowerShell” in the Windows Start menu, or “Terminal” in macOS Spotlight.

New to Python? [Try the first Python example](../resources/first-python.en.md#first-local-exercise).

<details markdown="1">
<summary>What do I need to install, and how much time and money will it take?</summary>

The programming exercises take about 5–8 hours and can be spread across a week. Prepare only the version you choose.

- **Local version** Install Ollama and open it. Then run `ollama pull gemma4:e4b` in a terminal to download the model. It takes several GB of disk space. If your computer lacks memory, try `gemma4:e2b` and change the model name in the code too.
- **Cloud version** Follow the [key setup example](../examples/README.en.md#cloud-key) to set `ANTHROPIC_API_KEY`. Run the code in that terminal. Set the key again if you close the window.
- **Made a `.env` file with the setup guide?** Save the exercise in the same folder and start the command with `uv run --env-file .env`.

Never paste the key into a conversation or code. You don’t need to install Python or packages yourself. `uv` gets them ready when it runs.

Each local model API call costs $0, though it still uses electricity and time. Cloud use is billed by usage. To estimate the cost of the whole chapter, count the requests each exercise sends, then add the exercise costs.

</details>

## 🛠 Hands-on exercises

**These three exercises run code on a computer and are mainly for Track C.** On Track A, go straight to the first four questions in the [self-check](#self-check). On Track B, read the first two items under [required reading](#-required-reading) before those questions.

If you haven’t installed the tools, start with the [entry requirements](#-entry-requirements). Exercise 1 gets a reply, Exercise 2 counts tokens, and Exercise 3 estimates time and cost.

<a id="exercise-1-llm-api-hello-world"></a>
### Exercise 1: Ask a model from code

**Outcome** Find the one-line introduction and its `usage` record.

On any track, you can choose the **local version** or the **cloud version**. The local one uses a model on your computer. The cloud one calls a service such as Anthropic.

A **Software Development Kit (SDK)** sends the question. Save the starter code below as `practice_1.py`. Open a terminal in the same folder and run this line. [`uv`](../resources/setup-guide.en.md#install-python) gets the SDK ready for you.

```bash
uv run --python 3.12 --with openai python practice_1.py
```

- Already have your own Python environment? Run `python -m pip install openai` once. After that, `python practice_1.py` is enough.
- Using the cloud version? Change `openai` to `anthropic` and the file name to `practice_1_anthropic.py`.
- Exercises 2, 3 and 6 run the same way. Just change the file name.
- If you see an error, look it up in the [list of common errors](#-stuck-see-which-kind-of-problem-it-is) after Exercise 3.

**Check the usage.** Local input and output counts are in `prompt_tokens` and `completion_tokens`. Cloud counts are in `input_tokens` and `output_tokens`.

**Per-call budget.** Ollama has a $0 model API charge. For Anthropic Haiku 5.5, use the input and output counts from your call. The rate is $0.10/$0.50 for prompts up to 100K tokens and $0.50/$2.50 for longer prompts. Both are USD per million input/output tokens.

<small>Rates checked · 2026-12-22 UTC</small>

**Stage budget.** Local runs still cost $0 in model API fees. Add up the actual charges from 3–5 cloud runs.

<details markdown="1" open>
<summary>📋 <b>Starter — local version (Ollama <code>gemma4:e4b</code>, default)</b> (copy to <code>practice_1.py</code>)</summary>

<a id="practice-1-local" name="user-content-practice-1-local"></a>

```python
# Package: openai (it can also connect to Ollama)
# Open Ollama first, then run once: ollama pull gemma4:e4b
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
<summary>📋 <b>Starter — cloud version (Anthropic API, optional)</b> (copy to <code>practice_1_anthropic.py</code>)</summary>

<a id="practice-1-cloud" name="user-content-practice-1-cloud"></a>

```python
# Package: anthropic
# Keep the key in the ANTHROPIC_API_KEY environment variable, never in this file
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

<a id="exercise-2-tokens"></a>
### Exercise 2: Do Chinese and English use the same number of tokens?

**Outcome** Ask for a one-sentence description of a cat in Chinese and English. Compare input tokens, then the shortest and longest replies.

**Budget** Local runs cost $0 in API fees (10 per language). Cloud runs make **40 requests**, 20 per language. To try just 4, change `range(20)` to `range(2)`. The code estimates the cost of this exercise.

<details markdown="1">
<summary>📋 <b>Starter — local version (Ollama <code>gemma4:e4b</code>, default)</b> (copy to <code>practice_2.py</code>)</summary>

```python
# Package: openai (it can also connect to Ollama)
# Open Ollama first, then run once: ollama pull gemma4:e4b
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
<summary>📋 <b>Starter — cloud version (Anthropic API, optional)</b> (copy to <code>practice_2_anthropic.py</code>)</summary>

```python
# Package: anthropic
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
        # The current Anthropic package has no temperature setting, so this uses the default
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

This exercise uses Haiku 4.5. Exercise 1 uses 5.5. If you switch models, update the rates in the calculation too. At [standard Haiku 4.5 rates](https://platform.claude.com/docs/en/about-claude/pricing), a million tokens cost US$1 for input or US$5 for output. The last two lines show usage and estimated cost for both languages combined.

<small>Rates checked · 2026-12-18 UTC</small>

</details>

<a id="exercise-3-pricing--latency"></a>
### Exercise 3: How long does it take, and what does it cost?

**Outcome** Ask the model to introduce itself. Time 5 local runs and average the wait (**latency**). Check the cost of 1 cloud call.

**Budget** Local API fees are $0. For Haiku 5.5, multiply each token count by its price per million, add, then divide by 1,000,000. The 1,000-call estimate assumes similar usage and rates. For a chapter total, price each exercise by model and usage, then add.

<details markdown="1">
<summary>📋 <b>Starter — local version (Ollama <code>gemma4:e4b</code>, measure latency)</b> (copy to <code>practice_3.py</code>)</summary>

```python
# Package: openai
# Open Ollama first, then run once: ollama pull gemma4:e4b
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
print("💡 For the cloud version, estimate 1000-call cost from actual input/output usage and official rates, then compare it with local waiting time.")
```

</details>

<details markdown="1">
<summary>📋 <b>Starter — cloud version (Anthropic API, calculate cost)</b> (copy to <code>practice_3_anthropic.py</code>)</summary>

```python
# Package: anthropic
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import anthropic

# Anthropic public pricing (USD per 1M tokens) — recheck before running: https://www.anthropic.com/pricing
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

<a id="-stuck-see-which-kind-of-problem-it-is"></a>

## 🙋 Trouble connecting, getting an answer or checking costs?

- **It cannot connect (`Connection error`, `Connection refused`).** Make sure Ollama is running, then check that `base_url` uses port `11434`. If it is not running, execute `ollama serve`.
- **It cannot find the model.** Run `ollama list` to see what is installed. If this chapter’s default model is missing, run `ollama pull gemma4:e4b`.
- **The answer stops halfway.** See why it stopped: `finish_reason` in the local version, `stop_reason` in the cloud version. `length` or `max_tokens` means it reached the token limit for one answer. Ask for a shorter answer or raise `max_tokens`. If the conversation is too long, remove what you no longer need.
- **A cloud request fails.** Record the model, status code and request ID. Check the key and input length first. Retry only temporary connection or service problems.
- **The bill differs from your estimate.** Check the input and output prices, then look for caching, batch and plan rates.
- **The same question gets a different answer each time.** That is normal. With a low temperature, the model is more likely to choose a high-probability token. With a high temperature, other tokens become more likely too.

<details markdown="1">
<summary>Is the Ollama answer empty?</summary>

The model may spend its tokens on thinking and reach `max_tokens` before it answers. You will then see `finish_reason="length"`. This is a per-call output limit, not a paid API quota.

That is why the local examples in Exercises 1, 2 and 6 turn thinking off with `reasoning_effort="none"` and accept only a complete answer with `finish_reason="stop"`. One reader met this with `gemma4:e4b` on Ollama 0.34.2. Check compatibility again if you change the model or use an older version.

</details>

## 🎯 Curated projects

<a id="recommended-capstone-personal-document-summary-costquality-comparer"></a>
### Recommended small project: compare summaries from two models

Can the assistant tell what’s confirmed from three travel notes?

```text
Summarize these notes
in two sentences.
Mark missing facts
as unconfirmed.

Day 3 is indoors.
The art museum
is closed that day.
We haven't checked
the history museum's
hours yet.
```

**Check the result** The art museum is closed. The history museum’s hours are unconfirmed. A summary that says it’s open adds information the notes never gave.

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

For code, try the official examples. For training, pick a Chinese tutorial or English course. Stars show our recommendations.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Learning resources" data-stage-projects="true">
<table align="center">
  <thead><tr><th scope="col">Category</th><th scope="col">Resource</th><th scope="col">Rating</th><th scope="col">Use / status</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Official API intro</th><td><a href="https://github.com/anthropics/claude-cookbooks">Anthropic Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Try tools, batch requests and prompt caching with Claude.</td></tr>
    <tr><td><a href="https://github.com/anthropics/courses">Anthropic Courses</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Archived. For working code, see the API Quickstart below.</td></tr>
    <tr><td><a href="https://github.com/openai/openai-cookbook">OpenAI Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Request structured answers or call functions.</td></tr>
    <tr><td><a href="https://platform.claude.com/docs/en/get-started">Anthropic Claude API Quickstart</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Make your first Claude API call. You only need it for the cloud version.</td></tr>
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
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Local runtime</th><td><a href="https://github.com/ollama/ollama">ollama</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Run the model for this chapter’s local version.</td></tr>
    <tr><td><a href="https://github.com/ggml-org/llama.cpp">llama.cpp</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Explore quantization and local inference.</td></tr>
    <tr><td><a href="https://github.com/mudler/LocalAI">LocalAI</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Host an OpenAI-compatible API yourself.</td></tr>
    <tr><td><a href="https://github.com/ml-explore/mlx">mlx</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Try machine learning on Apple silicon.</td></tr>
    <tr><td><a href="https://github.com/raullenchai/Rapid-MLX">Rapid-MLX</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Serve a local model on an Apple silicon Mac to both the OpenAI and Anthropic SDKs. Not tested here yet.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">From-scratch</th><td><a href="https://www.youtube.com/watch?v=kCc8FmEb1nY">Karpathy — Let's build GPT from scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Build GPT from scratch with PyTorch.</td></tr>
    <tr><td><a href="https://github.com/rasbt/LLMs-from-scratch">LLMs-from-scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Learn tokenization, attention and training with a book and code.</td></tr>
    <tr><td><a href="https://github.com/karpathy/LLM101n">LLM101n</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐</span></td><td>Archived syllabus. Historical reference only.</td></tr>
  </tbody>
</table>
</div>

<small>Data checked · 2026-12-22 UTC</small>

## 🧪 Optional exercises 4–6

For more practice, pick any of the next three exercises. If the program won’t run, check the [list of common errors](#-stuck-see-which-kind-of-problem-it-is).

Exercises 4 and 5 use files from this project. Need them? On [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh), choose **Code → Download ZIP** and unzip the file.

<a id="exercise-4-cross-provider-comparison"></a>
### Exercise 4: Ask different models the same question

**Outcome** Ask each model the same question. Check the answer and format. One question can’t rank models.

**Budget** Local cost is $0 per run and for the chapter. Run each cloud provider once and pay according to its token usage. To compare 3–5 sets of questions, add the cost of each set.

<details markdown="1">
<summary>Optional 4 How can I compare the same question?</summary>

Copy this question and use it in both places.

```text
We haven't checked the museum's hours. Can we say it's open? Why?
```

- **Local version** In [Exercise 1](#user-content-practice-1-local), replace the request for an introduction with the question above. Keep the double quotes in the code. This one asks for a reason, so also change `max_tokens=100` to `300`.
- **Cloud version** Open `starter.py` in the [cross-provider example](../examples/stage-1/04-cross-provider/). Replace the text inside the double quotes in `PROMPT` with the same question. The program calls Anthropic, OpenAI and Google in order, skipping providers without keys. At least one must reply.

Look at the prompt, model, settings, answer, and token counts together. Record why any run did not return an answer.

</details>

<a id="exercise-5-error-handling"></a>
### Exercise 5: Handle errors and retry

**Outcome** Retry after a network hiccup. If the key is wrong, stop and fix it.

**Budget** Local and simulated tests cost $0. For a cloud test, start with 1–2 runs and add the actual cost of each.

<details markdown="1">
<summary>Optional 5 How can I test whether the program stops?</summary>

- **Local version** Open the [error-handling example](../examples/stage-1/05-error-handling/), open a terminal in that folder, and run `uv run --python 3.12 --with-requirements requirements.txt python test.py`. The test simulates a connection failure, so you do not need to disconnect the network.
- **Cloud version** Change the last `test.py` to `test_anthropic.py` to see the simulated result. A key is needed only for a real cloud call.

When a connection is temporarily unavailable, double the wait after each try. This is **Exponential Backoff**, for example 1 second, then 2 and 4 seconds. Limit the retry count. If the key is wrong or the input is too long, stop and fix it.

</details>

<a id="exercise-6-local-llm"></a>
### Exercise 6: Ask a local model to explain a new term

**Outcome** Ask the local model to explain a new term in three sentences. Count how many it writes.

**Budget** Local API fees are $0, plus electricity. For an optional cloud comparison, budget one Haiku 4.5 call at the rates in Exercise 2.

**Want to try another model you can download?** [Inkling 2 Mini](https://thinkingmachines.ai/model-card/inkling-2-mini/) reads text and images and answers in text. It uses the Apache 2.0 license (checked 2026-12-01 UTC). We have not tested it here, so start with `gemma4:e4b`.

<details markdown="1">
<summary>Optional 6 Explain a term in three sentences · <code>practice_6.py</code></summary>

The term is **ReAct (Reasoning and Acting)**. For example, decide what to look up, look it up, then use the result to choose the next step.

**Local version (Ollama)**

Keep `gemma4:e4b` from Exercise 1. Switch to `qwen2.5:3b` for tool calls in C1.

If [Ollama](https://ollama.com) is open and Gemma is installed, skip to the Python code. If not, open Ollama, then run this line to download the model.

```bash
ollama pull gemma4:e4b
```

Can’t connect to Ollama? Run `ollama serve` in a second terminal and leave that window open.

Save this as `practice_6.py` and run it the same way as [Exercise 1](#exercise-1-ask-a-model-from-code).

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

**Cloud version (Anthropic)** Ask the cloud model the same question. Did both models stick to three sentences?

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
<a id="look-up-model-specifications"></a>
## 📖 Look up model specifications and prices

When you code with <a class="agent-product" href="https://openai.com/codex/"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Codex</strong></a>, the assistant can use a model from the **GPT** family. If you use <a class="agent-product" href="https://antigravity.google/"><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Google Antigravity</strong></a>, you can choose a **Gemini** model.

<details markdown="1">
<summary>Check specifications, prices and licenses for 18 model families</summary>

<a id="model-reference" name="user-content-model-reference"></a>

Select a family to see its models. To run one yourself, check the memory requirements and license. For a cloud service, check input and output prices separately.

<div class="reader-model-picker" markdown="1">

| Access | Model family |
| :--- | :--- |
| Run it yourself | <a href="#user-content-model-family-gemma"><strong>Gemma</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-llama"><strong>Llama</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-phi"><strong>Phi</strong></a> |
| Cloud API | <a href="#user-content-model-family-claude"><strong>Claude</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-gpt"><strong>GPT</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-gemini"><strong>Gemini</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-grok"><strong>Grok</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-jev"><strong>Jev</strong></a> |
| Both options | <a href="#user-content-model-family-qwen"><strong>Qwen</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-deepseek"><strong>DeepSeek</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-kimi"><strong>Kimi</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-minimax"><strong>MiniMax</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-muse"><strong>Muse</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-mistral"><strong>Mistral</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-hunyuan"><strong>Hunyuan</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-glm"><strong>GLM</strong></a> <span aria-hidden="true">·</span> <a href="#user-content-model-family-mimo"><strong>MiMo</strong></a> |
| Historical reference | <a href="#user-content-model-family-yi"><strong>Yi</strong></a> |

</div>

These groups describe the models covered here. **Open weights** means you can download the model files. Larger models may need a server. A family with both options may offer different versions for each.

**Two terms you may see**

- A **frontier model** is among the most capable models at the time. Try one of your own tasks. Can it use the tools you need, read the whole file and get the answer right?
- A **cache** lets a service reuse content it has already processed. Reading and writing can cost different amounts.

If an official source gives no reliable public number, the table says “Not published by the official source.” Prices use USD per 1M tokens unless the provider uses another unit.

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
    <tr><th scope="row">Context</th><td>E2B / E4B · 128K<br />12B / 26B A4B / 31B · 256K</td></tr>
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

<small>Checked · 2026-12-21 UTC</small>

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
    <tr><th scope="row">Context</th><td>Llama 4 Scout Instruct · 10M<br />Llama 4 Maverick Instruct · 1M<br />Llama 3.3 70B Instruct · 128K</td></tr>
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
    <tr><th scope="row">Official source</th><td><a href="https://dev.meta.ai/llama">Meta Llama</a> · <a href="https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct">Llama 4</a> · <a href="https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct">Llama 3.3</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-21 UTC</small>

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
    <tr><th scope="row">Context</th><td>Phi-4 14B · 16K<br />Phi-4 mini / multimodal · 128K</td></tr>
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
    <tr><th scope="row">Official source</th><td><a href="https://azure.microsoft.com/en-us/products/phi">Microsoft Phi</a> · <a href="https://huggingface.co/microsoft/phi-4">Phi-4 14B</a> · <a href="https://huggingface.co/microsoft/Phi-4-mini-instruct">Phi-4 mini</a> · <a href="https://huggingface.co/microsoft/Phi-4-multimodal-instruct">Phi-4 multimodal</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-21 UTC</small>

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
    <tr><td>Opus 5.6 (<code>claude-opus-5-6</code>)</td></tr>
    <tr><td>Sonnet 5.6 (<code>claude-sonnet-5-6</code>)</td></tr>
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
    <tr><th scope="row">Limits</th><td>Opus 5.6 and Fable 5.2 require 30 days of data retention. Only organizations that qualify with Anthropic can use zero data retention (ZDR). Keep your workspace privacy settings unchanged for these exercises.<br />Mythos 5.2 is limited to vetted cybersecurity and life-science users.<br />When switching to Opus or Sonnet 5.6, remove <code>temperature</code>, <code>top_p</code> and <code>top_k</code>. Only <code>auto</code> and <code>none</code> are supported for <code>tool_choice</code>. Other cloud providers may charge different prices.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://www.anthropic.com/claude-fable-and-mythos-5-2">Fable / Mythos 5.2 release</a> · <a href="https://platform.claude.com/docs/en/models/fable-5-2/overview">Fable 5.2</a> · <a href="https://platform.claude.com/docs/en/models/mythos-5-2/overview">Mythos 5.2</a> · <a href="https://platform.claude.com/docs/en/models/fable-5-2/migration-guide">5.2 migration</a> · <a href="https://platform.claude.com/docs/en/models/overview">Claude model overview</a> · <a href="https://platform.claude.com/docs/en/models/opus-5-6/overview">Opus 5.6</a> · <a href="https://platform.claude.com/docs/en/models/sonnet-5-6/overview">Sonnet 5.6</a> · <a href="https://platform.claude.com/docs/en/models/opus-5-6/migration-guide">Opus 5.6 migration guide</a> · <a href="https://platform.claude.com/docs/en/models/sonnet-5-6/migration-guide">Sonnet 5.6 migration guide</a> · <a href="https://platform.claude.com/docs/en/models/haiku-5-5/overview">Haiku 5.5</a> · <a href="https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide">Haiku 5.5 migration</a> · <a href="https://platform.claude.com/docs/en/about-claude/pricing">Claude API pricing</a></td></tr>
  </tbody>
</table>

Fable 5.2 and Mythos 5.2 were released on 2026-11-09. This is a documentation update, not a live API evaluation. Existing exercise defaults are unchanged. Before migrating, check thinking-block compatibility, prefix validation, computer-use tools, and advisor model pairing.

**Haiku 5.5 (released 2026-10-07)** suits classification, summarization, and narrowly scoped subagents; evaluate Sonnet/Opus for complex coding agents. Its fixed API ID is `claude-haiku-5-5`, without a date suffix or separate alias. Exercises 1 and 3 use 5.5; Exercise 2 and cross-stage examples retain a Haiku 4.5 compatibility baseline. With adaptive thinking enabled by default, select text by block `type`, preserve thinking blocks, and recount tokens; an ID-only swap is insufficient. See the [announcement](https://www.anthropic.com/claude-haiku-5-5) and [Haiku 5.5 migration guide](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide).

<small>Models and prices checked · 2027-01-01 UTC</small>

<small>Checked · Haiku · 2026-10-08 UTC · Fable / Mythos · 2026-11-09 UTC · Opus / Sonnet 5.6 · 2026-12-22 UTC</small>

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

**A faster response or more time to work?**

- [Ultrafast](https://developers.openai.com/api/docs/guides/ultrafast-mode) costs extra for lower latency. It supports GPT-6.2 Astra and GPT-6.2 Sol. GPT-6.3 Astra does not support it.
- [Persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning), in beta in the Responses API, gives GPT-6.3 Astra up to 24 hours to work on one task. Set tool permissions and a budget, and decide when it should stop and ask you.

<small>Ultrafast / Persistent Reasoning · 2026-12-21 UTC</small>

**Seen GPT-Ada in the news?** It is only for the companies and research organizations in [OpenAI Voyager](https://openai.com/index/voyager/). You don’t need to look for it yet, so choose from the table above.

<small>Models and prices checked · 2027-01-01 UTC</small>

<small>Checked · 2026-12-19 UTC · Astra 6.3 API and pricing · Other GPT models checked 2026-10-26 and 2026-11-19 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/gemini.svg" alt="" width="18" height="18" /> Gemini</strong></summary>

<a id="model-family-gemini" name="user-content-model-family-gemini"></a>

<table data-model-family="Gemini" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">Models</th><td>Gemini Helium<br /><code>gemini-helium</code></td></tr>
    <tr><td>Gemini 4 Hydrogen<br /><code>gemini-4-hydrogen</code></td></tr>
    <tr><td>Gemini 4 Neon<br /><code>gemini-4-neon</code></td></tr>
    <tr><td>Gemini 4 Carbon<br /><code>gemini-4-carbon</code></td></tr>
    <tr><td>Gemini 3.8 Flash · <code>gemini-3.8-flash</code></td></tr>
    <tr><td>Gemini 3.5 Flash-Lite · <code>gemini-3.5-flash-lite</code></td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">Status</th><td>Helium has been generally available on free and paid tiers in Google AI Studio and the Gemini API since 2026-12-18.</td></tr>
    <tr><td>Hydrogen is stable and available on free and paid tiers. Quotas vary by project and tier.</td></tr>
    <tr><td>Neon and Carbon: generally available on paid API tiers, with no free tier. Paid Carbon API access began on 2026-11-10.</td></tr>
    <tr><td>Flash: generally available.</td></tr>
    <tr><td>Gemini 4 Argon is deprecated. Since 2026-12-15, existing projects calling <code>gemini-4-argon</code> have been routed to Gemini 4 Carbon at Carbon rates. New projects cannot use that ID. <a href="https://aistudio.google.com/docs/changelog#12-15-2026">Official migration notice</a></td></tr>
    <tr><td>3.5 Flash-Lite is stable and available on the free and paid tiers.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">Context</th><td>Helium shares 1M tokens between input and output in the Gemini API. Output defaults to a maximum of 64K tokens per reply. In Antigravity, Helium has up to 512K tokens of context.</td></tr>
    <tr><td>Flash: 1,048,576 context / 65,536 max output.</td></tr>
    <tr><td>Carbon: Input and output share 1,048,576 tokens. Default synchronous output cap is 65,536.</td></tr>
    <tr><td>Neon: Input and output share 1,048,576 tokens. Default synchronous output cap is 65,536.</td></tr>
    <tr><td>Hydrogen: a unified 1,048,576-token window shared by input, thinking and output; the default synchronous cap of 65,536 includes thinking plus output. Long decode needs a higher max_output_tokens with background execution or client-side continuation, within the shared window.</td></tr>
    <tr><td>3.5 Flash-Lite accepts up to 1,048,576 input tokens and returns up to 65,536 output tokens.</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">Price or license</th><td>Helium Standard per million tokens in USD · $1.50 input, $7.50 output including thinking, $0.075 implicitly cached input.</td></tr>
    <tr><td>Standard API, US$ per million tokens. Each row labels its price order.</td></tr>
    <tr><td>Hydrogen Standard: per million tokens, input/output (including thinking) $1.50/$7.50; implicit cached input $0.075. Tool charges are separate.</td></tr>
    <tr><td>Neon: input/cache/output $3/$0.15/$15.</td></tr>
    <tr><td>Carbon: input/cache/output $4/$0.20/$20. The launch discount ended on 2026-11-30.</td></tr>
    <tr><td>Gemini 3.8 Flash costs $1.50/$7.50 per million input/output tokens. That price started on 2027-01-01 and matches Helium and Hydrogen.</td></tr>
    <tr><td>Google has announced that from 2027-01-12, Gemini 4 tokens written to the cache will cost 1.25 times the base input rate. You can disable writes per request.</td></tr>
    <tr><td>3.5 Flash-Lite per million tokens in USD · $0.30 input, $0.03 cache read, $2.50 output.</td></tr>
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
    <tr><th scope="rowgroup" rowspan="8" align="center" valign="middle">Official source</th><td><a href="https://aistudio.google.com/docs/changelog#12-18-2026">Helium</a> · <a href="https://aistudio.google.com/docs/latest-model">Limits</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-helium">API pricing</a> · <a href="https://antigravity.google/docs/models/">Antigravity</a></td></tr>
    <tr><td><a href="https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash">Gemini 3.8 Flash</a> · <a href="https://ai.google.dev/gemini-api/docs/pricing">Gemini API pricing</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-carbon">Carbon specs</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/">API availability</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-neon">Neon specs</a> · <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/">Launch announcement</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-4-hydrogen">Hydrogen specs</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-4-hydrogen">Hydrogen pricing</a> · <a href="https://aistudio.google.com/docs/whats-new-gemini-4-hydrogen">Hydrogen migration</a> · <a href="https://aistudio.google.com/docs/terms">Terms</a> · <a href="https://aistudio.google.com/docs/rate-limits">Rate limits</a> · <a href="https://aistudio.google.com/docs/long-decode">Long decode</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-helium">Helium specifications</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/caching#gemini-4-caching-pricing-changes">Gemini 4 cache pricing</a></td></tr>
    <tr><td><a href="https://aistudio.google.com/docs/models/gemini-3.5-flash-lite">Gemini 3.5 Flash-Lite</a> · <a href="https://aistudio.google.com/docs/pricing#gemini-3.5-flash-lite">Pricing</a></td></tr>
  </tbody>
</table>

Want to speak to an assistant and hear its answer? Start with [Gemini Live 1](https://aistudio.google.com/docs/changelog#12-16-2026) (`gemini-live-1`) · [Live 1 pricing](https://aistudio.google.com/docs/pricing#gemini-live-1). Existing integrations can still use [Gemini 4 Live](https://aistudio.google.com/docs/models/gemini-4-live). For live translation, see [Gemini 4 Live Translate](https://aistudio.google.com/docs/models/gemini-4-live-translate).

Want to interrupt the assistant while it speaks? [Gemini Live Duplex 1](https://aistudio.google.com/docs/models/gemini-live-duplex-1) (`gemini-live-duplex-1`, `v1beta`) can listen and respond at the same time. It listens continuously, so close the session when you finish. The paid tier [bills by the second](https://aistudio.google.com/docs/pricing#gemini-live-duplex-1) at US$0.09 per minute for audio or US$0.105 with video. Background reasoning and tools may cost extra.

<small>Models and prices checked · 2027-01-01 UTC</small>

<small>Checked · Gemini family 2026-10-29 UTC · Hydrogen 2026-11-15 UTC · Neon/Carbon 2026-11-19 UTC · Gemini 4 Live 2026-12-03 UTC · Helium / Antigravity / Argon / Live 1 2026-12-19 UTC · 3.8 Flash and Gemini 4 cache pricing 2027-01-01 UTC</small>

<small>3.5 Flash-Lite / Live Duplex 1 · 2026-12-21 UTC</small>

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
    <tr><th scope="row">Status</th><td>Grok 4.7 is generally available. The next one, Grok 5 (<code>grok-5-beta</code>), is still in beta, and its API is open only to selected enterprise teams. Most accounts won’t see it, so start with Grok 4.7.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>500K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>Grok API: US$2/$0.50/$6 per million input/cache-hit/output tokens; when the prompt reaches 200K, the entire request uses US$4/$1/$12</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Coding, tool calls, and multi-step agents</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Grok Bot is the assistant. Grok 4.7 is a model. The US regional endpoint costs 10% extra. Server tools may incur separate fees.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://docs.grok.com/developers/models/grok-4.7">Grok 4.7 specs</a> · <a href="https://docs.grok.com/developers/models">Model list</a> · <a href="https://docs.grok.com/developers/pricing">Grok API pricing</a></td></tr>
  </tbody>
</table>

<small>Checked · 2027-01-01 UTC</small>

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
    <tr><th scope="row">Status</th><td>The stable and Preview aliases can change. Pin the version ID when repeating a test. TypeSafe promises to keep <code>jev-1.16.0</code> until at least 2028-12-16.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>TypeSafe direct allows 64K per request and 32K per question including shared context. The Cloudflare route allows 32K.</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>On TypeSafe direct, Jev 1.14 and 1.16 both cost US$0.042 per million input tokens. Output is unmetered. Check the Cloudflare route separately.</td></tr>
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

A **Typed Decision Model** works with predefined answers. Which team should handle this email? Jev can pick an option (Choice), assign a rating (Score), or estimate the probability that a statement is true (Noul). Have a person review uncertain results.

<small>Checked · 2027-01-01 UTC</small>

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

<p class="model-release-note">New speech and image models arrived on 2026-12-30. Use <code>qwen-audio-4-asr</code> to turn recordings into text and <code>qwen-audio-4-tts</code> to read text aloud. Try <code>qwen-audio-4-live</code> to listen and talk at the same time, or <code>qwen-image-3.5</code> to create and edit images. <a href="https://www.alibabacloud.com/help/en/model-studio/newly-released-models">Official list of new models</a></p>

<small>Models and prices checked · 2027-01-01 UTC</small>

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
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Models</th><td>Kimi K3.1 Pro (<code>kimi-k3.1-pro</code>)</td></tr>
    <tr><td>Kimi K3.1 Pro Highspeed (<code>kimi-k3.1-pro-highspeed</code>)</td></tr>
    <tr><td>Kimi K3.2 Flash (<code>kimi-k3.2-flash</code>)</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="row">Status</th><td>All three are generally available through the API after a minimum US$1 top-up. K3.1 Pro also has <a href="https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/main">official weight shards</a> under the custom <code>kimi-k3.1-pro</code> license. The hardware requirements make this a poor fit for the beginner local exercise.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1,048,576 tokens.</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Price or license</th><td>International API, US$ per 1M tokens, input/cache read/cache write (5 minutes)/output; excluding taxes.</td></tr>
    <tr><td>Pro $2/$0.20/$2/$10.</td></tr>
    <tr><td>Highspeed $4/$0.20/$4/$20.</td></tr>
    <tr><td>K3.2 Flash $0.30/$0.006/$0.30/$1.20.</td></tr>
    <tr><td>Repeated prefixes are cached automatically; 1-hour retention has separate write rates. API usage billing is separate from Kimi membership or Kimi Code subscriptions.</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Use K3.1 Pro for harder coding and planning. For small jobs you do often, such as tidying documents or pulling out data, try the cheaper K3.2 Flash first. K3.1 Pro and K3.2 Flash can both read images and video. Test your own tasks; vendor scores do not guarantee outcomes.</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Limits</th><td>Thinking is always on. <code>reasoning_effort</code> supports <code>low</code>/<code>high</code>/<code>max</code>, default <code>max</code>. K3.2 Flash adds <code>medium</code> and <code>xhigh</code>; Kimi suggests starting everyday tasks at <code>high</code>. Preserve complete assistant messages in tool conversations.</td></tr>
    <tr><td>Kimi notes that K3.2 Flash, when used as an agent, may sometimes open files outside the area you gave it. Before you start, limit which folders it can open.</td></tr>
    <tr><td>K2.5 is retired. K2.6 and K2.7 Code, including the high-speed variants, were expected to retire by the end of 2026-12 and may already be gone. For new work, start with K3.1 Pro or K3.2 Flash.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart">K3.1 Pro guide</a> · <a href="https://platform.kimi.ai/docs/models">Models and migration</a> · <a href="https://platform.kimi.ai/">International API pricing</a> · <a href="https://platform.kimi.ai/docs/pricing/chat">Billing guide</a> · <a href="https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart">K3.2 Flash</a> · <a href="https://platform.kimi.ai/docs/guide/context-caching">Cache billing</a></td></tr>
  </tbody>
</table>

<p class="model-release-note">Alibaba Cloud Model Studio also offers <code>kimi-k3.1-pro-prime</code> as a low-latency hosted option. It is not a direct Moonshot API model ID or a separate set of weights. <a href="https://help.aliyun.com/en/model-studio/newly-released-models">Alibaba Cloud Model Studio</a></p>

<small>Checked · 2027-01-01 UTC</small>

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
    <tr><th scope="row">Status</th><td>M4, M4 Highspeed and M3.1 Flash are available by API. M3.1 Flash and M3 weights are downloadable.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>M4 / M4 Highspeed / M3.1 Flash · 1M tokens</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Price or license</th><td>Per million tokens, in input / cache read / output order.</td></tr>
    <tr><td>M4 · US$0.80/$0.05/$3.10</td></tr>
    <tr><td>M4 Highspeed · US$1.60/$0.10/$6.20</td></tr>
    <tr><td>M3.1 Flash · US$0.15/$0.015/$0.60</td></tr>
    <tr><td>M3.1 Flash and M3 weights · MiniMax Community License. The M3.1 Flash weights are free for non-commercial use.</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>M4: multi-step coding or visual tasks. M3.1 Flash: repeated simple tasks with text, images or video. For self-hosting, compare M3.1 Flash with M3</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Highspeed is pay-as-you-go. US partner hosting has separate rates. Read the license before self-hosting. Commercial use has extra conditions.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Official source</th><td><a href="https://platform.minimax.io/docs/pricing/overview">MiniMax API</a> · <a href="https://www.minimax.io/blog/m4">MiniMax M4</a> · <a href="https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash">M3.1 Flash</a> · <a href="https://huggingface.co/MiniMaxAI/MiniMax-M3">MiniMax M3</a></td></tr>
    <tr><td><a href="https://platform.minimax.io/docs/api-reference/text-openai-api">Models and context</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-26 UTC</small>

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
    <tr><td>You can download and run Glimmer and Spark Open yourself. Spark Open is also available through third-party APIs.</td></tr>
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
    <tr><td>Meta Muse is a personal assistant. Wonder, Spark and Ember are models. Wonder Full requires an eligible Muse Code subscription. Raising API reasoning effort does not unlock it.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Official source</th><td><a href="https://dev.meta.ai/docs/models">Meta Model API models</a> · <a href="https://dev.meta.ai/docs/pricing-rate-limits">Pricing and data plans</a> · <a href="https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B">Glimmer 1.5 weights</a></td></tr>
    <tr><td><a href="https://dev.meta.ai/docs/muse-ember">Muse Ember</a></td></tr>
    <tr><td><a href="https://dev.meta.ai/help/policies-and-privacy/contributor-tier">Contributor retirement</a> · <a href="https://dev.meta.ai/docs/muse-glimmer">Glimmer 1.5</a> · <a href="https://dev.meta.ai/docs/muse-spark-open">Spark Open</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-21 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/mistral.svg" alt="" width="18" height="18" /> Mistral</strong></summary>

<a id="model-family-mistral" name="user-content-model-family-mistral"></a>

<table data-model-family="Mistral" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Models</th><td>Mistral 5 Nano · <code>mistral-5-nano</code></td></tr>
    <tr><td>Mistral 5 Flash · <code>mistral-5-flash</code></td></tr>
    <tr><td>Mistral Large 4 (<code>mistral-large-4-0</code>)</td></tr>
    <tr><td>Small 4 (<code>mistral-small-4-0-26-03</code>)</td></tr>
    <tr><td>Ministral 3</td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Status</th><td>5 Nano and 5 Flash are in public API Preview with downloadable weights.</td></tr>
    <tr><td>Large 4 is available through the Mistral API. Its weights were released on 2026-10-29. Small 4 is generally available.</td></tr>
    <tr><td>Large 3 and Medium 3.5 (<code>mistral-medium-3-5-26-04</code>) were deprecated on 2026-10-31. Use Large 4 for new projects.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Context</th><td>5 Nano and 5 Flash each support a 1M context window with up to 256K output tokens.</td></tr>
    <tr><td>Large 4: 1M. Medium 3.5/Small 4: 256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Price or license</th><td>Per million tokens, in input / cache read / output order. Both use the Mistral 5 Ecosystem Open-Weight License.</td></tr>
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
    <tr><td><a href="https://docs.mistral.ai/resources/release-notes">Release status</a> · <a href="https://docs.mistral.ai/models/mistral-large-3-25-12">Large 3</a> · <a href="https://docs.mistral.ai/models/mistral-medium-3-5-26-04">Medium 3.5</a> · <a href="https://docs.mistral.ai/models/mistral-small-4-0-26-03">Small 4</a></td></tr>
    <tr><td><a href="https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview">Mistral 5 Nano / Flash</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-26 UTC</small>

</details>

<details class="model-family" markdown="1">
<summary><strong class="aaz-model-family-title"><img class="aaz-model-brand" src="../resources/ui/brands/hunyuan.svg" alt="" width="18" height="18" /> Hunyuan</strong></summary>

<a id="model-family-hunyuan" name="user-content-model-family-hunyuan"></a>

<table data-model-family="Hunyuan" align="center">
  <thead><tr><th scope="col">Field</th><th scope="col">Details</th></tr></thead>
  <tbody data-field="models">
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Models</th><td>Hy4 · <code>hy4</code></td></tr>
    <tr><td>Hy4.1 Flash · <code>hy4-flash</code></td></tr>
    <tr><td>Hy3 · <code>hy3</code></td></tr>
  </tbody>
  <tbody data-field="status">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Status</th><td>Hy4, Hy4.1 Flash and Hy3 are available through Tencent TokenHub.</td></tr>
    <tr><td>Hy4.1 Flash reads text and images. To run it locally, you can download the weights released on 2026-12-22.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Context</th><td>Hy4 / Hy4.1 Flash · 1M (960K input, 64K output)</td></tr>
    <tr><td>Hy3 · 256K</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">Price or license</th><td>Guangzhou list prices in CNY per million tokens, in input / cache hit / output order.</td></tr>
    <tr><td>Hy4 · 6/0.30/18</td></tr>
    <tr><td>Hy4 alone receives a 50% discount, now extended through 2027-03-31 23:59:59 Beijing time. List prices apply afterwards.</td></tr>
    <tr><td>Hy4.1 Flash · 0.50/0.02/2</td></tr>
    <tr><td>Hy3 · 1/0.25/4</td></tr>
    <tr><td>Hy4.1 Flash weights · Tencent Hy License 1.0</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Try the same image with Hy4 and Hy4.1 Flash to compare the fields they extract.</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Limits</th><td>Legacy versions <code>hy4-preview</code> and <code>hy3-preview</code> shut down on 2026-12-07 and 2026-08-31 respectively.</td></tr>
    <tr><td>Hy4.1 Flash has 220B parameters, so an ordinary laptop can’t run it. Read the license before commercial use.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://cloud.tencent.com/document/product/1823/130051">TokenHub model list</a> · <a href="https://cloud.tencent.com/document/product/1823/130055">TokenHub pricing</a> · <a href="https://cloud.tencent.com/announce/detail/2391">Hy3 migration notice</a> · <a href="https://huggingface.co/tencent/Hy4.1-flash">Hy4.1 Flash model card</a></td></tr>
  </tbody>
</table>

<small>Checked · 2026-12-20 UTC · Hy4.1 Flash model card 2026-12-26 UTC · TokenHub API 2027-01-01 UTC · Hy3 price 2026-12-28 UTC</small>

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
    <tr><th scope="row">Status</th><td>Available via the Z.ai Model API. The weights are also downloadable.</td></tr>
  </tbody>
  <tbody data-field="context">
    <tr><th scope="row">Context</th><td>1M tokens, up to 128K output</td></tr>
  </tbody>
  <tbody data-field="pricing">
    <tr><th scope="row">Price or license</th><td>API: US$1.40/$0.26/$4.40 per million tokens for input/cache hit/output</td></tr>
  </tbody>
  <tbody data-field="use">
    <tr><th scope="row">Good for</th><td>Accepts text, images, video and files, and returns text. Useful for coding from screenshots or using tools across several steps.</td></tr>
  </tbody>
  <tbody data-field="limits">
    <tr><th scope="row">Limits</th><td>Reasoning is always enabled. The GLM-5.4 License allows commercial use, with an extra condition for very large model-hosting companies. The weights are too large for an ordinary laptop.</td></tr>
  </tbody>
  <tbody data-field="sources">
    <tr><th scope="row">Official source</th><td><a href="https://docs.z.ai/guides/llm/glm-5.4">GLM-5.4</a> · <a href="https://docs.z.ai/guides/overview/pricing">Z.ai API</a> · <a href="https://huggingface.co/zai-org/GLM-5.4">GLM-5.4 weights</a> · <a href="https://huggingface.co/zai-org/GLM-5.3">GLM-5.3 weights</a></td></tr>
  </tbody>
</table>

<p class="model-release-note">The model is also available through <a href="https://mistral.ai/news/glm-5-4/">Mistral Cloud</a>. The Coding Plan can use <code>glm-5.4[1m]</code> in Claude Code. Its usage is separate from the Model API. <a href="https://zcode.z.ai/en/docs/qa">ZCode FAQ</a></p>

<small>Checked · 2026-12-26 UTC</small>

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
    <tr><th scope="row">Price or license</th><td>Yi code and weights use Apache 2.0. We could not verify current API prices.</td></tr>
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

<small>Checked · 2026-12-21 UTC</small>

</details>

**Optional · Choosing from a fixed list**

<!-- decision-electives:start -->
- **Decisions API (a judgment interface, generally available)**: asks `gpt-6-luna` to classify, score, or estimate a probability from fixed answers. Each request allows up to 400 questions and does not execute tools. Standard cache-miss input is US$0.10 per million tokens, with no output-token charge. Check the [official guide](https://developers.openai.com/api/docs/guides/decisions) for caching, long-context, and regional surcharges; this is not the price of ordinary text generation.
- **Clef (a self-hostable decision model)**: gives text, images, and fixed choices a probability per answer; it does not write prose. Cloudflare's 27B weights use Apache-2.0. It is not a Jev model or a chat model. The [official model card](https://huggingface.co/Cloudflare/clef) uses H200 hardware in its test environment, which does not guarantee an ordinary laptop can run it. This is optional reading, not a local-run test.
- **Gemini Decision 2 (also takes images, video and audio)**: picks from fixed answers and returns probabilities, not prose. The model ID is `gemini-decision-2`, with up to 1,000 questions per request. There is a free tier. Paid input costs US$0.10 per million tokens, with no output charge. [Official guide](https://aistudio.google.com/docs/decisions-api)

None of these scores is permission to act. Test errors with your own cases, then have code check permissions; hand uncertain or high-risk cases to a person.
<!-- decision-electives:end -->

<small>Decisions and Clef references checked · 2026-10-23 UTC · Gemini Decision 2 · 2026-12-26 UTC</small>

<small>Model table checked · 2026-12-20 UTC</small>

</details>

<details markdown="1">
<summary>Want to compare models yourself? Try these evaluation sites</summary>

[Artificial Analysis](https://artificialanalysis.ai/), [Arena AI](https://arena.ai/leaderboard/chat/text), [LLM Leaderboard](https://llmleaderboard.com/), [Hugging Face Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard), and [SuperCLUE](https://www.superclueai.com/) are tools for evaluating your task. They are not official provider specifications and cannot replace tests with your own data, prompts, and latency.

</details>

<a id="self-check"></a>

## ✅ Self-check

- [ ] Why is “umbrella” more likely after a mention of rain?
- [ ] Can I use an example to explain tokens, context and the context window?
- [ ] Why should I check for closures even when the temperature is low?
- [ ] Would I use a cloud model or a local model? Why?

**If you also tried the code, check these two.**

- [ ] I can use `usage` to find the input and output token counts.
- [ ] I can estimate one cloud call and explain when I would choose local use.

> ✅ [Write a prompt in Stage 2](02-prompt-engineering.en.md). Turn “keep it relaxed” into something you can check on an itinerary.
