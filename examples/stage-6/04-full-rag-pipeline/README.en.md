<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 4: Find facts first, then answer (RAG)

← Back to [C2 — Look things up and remember preferences](../../../stages/06-memory-rag.en.md#exercise-4-full-rag-pipeline)

**RAG (Retrieval-Augmented Generation)** looks things up first, then has the model answer while looking at what it found. It's like an open-book exam: flip to the right page first, then answer.

## 📌 Learning goals

- Wire up the four steps **chunk → embed → retrieve → generate**.
- Understand **grounding** (answering based on the retrieved data) and `top_k`.
- Test the full pipeline offline with a fake LLM reply.
- Tell apart two failure modes: "retrieved the wrong data" versus "saw the right data but still answered wrong."

## 🔑 Core terms

| Core term | Plain meaning |
|---|---|
| **Retrieval** | Finding the passages that might contain the answer |
| **Generation** | The model reading those passages and composing an answer |
| **Grounding** | The answer must be traceable back to the supplied data |
| **Top-k** | The maximum number of passages handed to the model |

## 📚 Required reading and learning resources

- ★★★★★ [OpenAI Retrieval official guide](https://developers.openai.com/api/docs/guides/retrieval): first-party approach to managed vector stores and search.
- ★★★★★ [LlamaIndex RAG official tutorial](https://docs.llamaindex.ai/en/stable/understanding/rag/): breaks down ingestion, indexing, and querying.
- ★★★★★ [LangChain RAG official tutorial](https://docs.langchain.com/oss/python/langchain/rag): compares two-step RAG against agentic RAG.
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) walks through building a document Q&A assistant in **Section 8.4**. You can trace the answer back to the cited passage to see if it mentions that policy.

<sub>Data verified: 2026-08-30 UTC.</sub>

<a id="-path-a-ollama-local-and-free"></a>
## ▶️ Local version (Ollama, free)

Open a terminal in the project folder that contains `stages` and `examples`. [Activate `.venv`](../../../resources/setup-guide.en.md#stage-3), then run `cd examples/stage-6/04-full-rag-pipeline`. Now paste the commands.

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b
python starter.py
```

The model runs locally, so the API cost is **$0**.

Look at the vacation question first. `contexts retrieved` gives you a count. To see what the model read, add `print(result['contexts'])` just above the line that prints the answer in `starter.py`, with the same indentation. Does the answer include the detail in `Vacation Policy` that the 15 days of paid vacation per year apply to full-time employees?

<details markdown="1">
<summary>Cloud version (Anthropic)</summary>

The example asks two questions. The cost includes both input and output tokens from both calls.

The default model is `claude-haiku-4-5`. At [standard rates](https://platform.claude.com/docs/en/about-claude/pricing), a million input tokens cost US$1 and a million output tokens cost US$5.

For a dedicated practice account, consider setting a low [monthly spending limit](https://platform.claude.com/docs/en/api/rate-limits), such as US$1 if your account allows it. On a shared account, check the budget with the administrator first. Changing the limit can affect everyone.

<small>Model and rates checked · 2026-12-29 UTC</small>

```powershell
pip install -r requirements.txt
```

Choose the command for your shell. At the prompt, paste your key and press Enter. Your input stays hidden.

**PowerShell**

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

<details markdown="1">
<summary>How do I set a key in Bash on macOS or Linux?</summary>

On a Mac, type `bash` and press Enter to start Bash.

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

</details>

Run the exercise in the same terminal.

```powershell
python starter_anthropic.py
```

```text
cost = input tokens ÷ 1,000,000 × 1
     + output tokens ÷ 1,000,000 × 5
```

</details>

**What do the five optional C2 exercises cost?** Running all five locally costs **$0** in model API fees. You still need time for downloads, disk space and electricity. If you want to try a cloud version, start with one exercise and check what you spent on embeddings or model replies before deciding whether to continue.

## ✅ Full check without hitting the API

```powershell
python test.py
python test_anthropic.py
```

The tests use simulated replies and embeddings to check that the passages reach the prompt. They require no model download or API fees. Check a real model’s answer against the source separately.

## The four steps of RAG

```text
document → 1. chunk → 2. embed/index → 3. retrieve top-k → 4. generate
```

```python
collection = build_kb(doc)
contexts = retrieve(collection, query, top_k=2)
answer = generate(query, contexts)
```

| Step | Main settings | What breaking looks like |
|---|---|---|
| **Chunk** | size, overlap, document structure | correct sentences get split apart |
| **Embed / index** | embedding model, data refresh | new data can't be found |
| **Retrieve** | `top_k`, filters, reranker | wrong or missing passages come back |
| **Generate** | prompt, model, output limits | context is right, but the answer still guesses |

## The minimum grounding rule

```text
Answer only from the provided context.
If the context doesn't have the answer, say clearly that you don't know.
```

Try a question the document leaves unanswered, such as “What time does the workday start?” The model should say the document doesn’t specify. It can still invent details, so check citations, validate outputs and arrange human spot checks before relying on it.

<details markdown="1">
<summary>Common pitfalls and next steps</summary>

- Too small a `top_k` misses data; too large amplifies noise and token cost together.
- Rebuilding the index on every question is wasteful; reuse a persisted collection when the data hasn't changed.
- Testing "it can answer" isn't enough — also test that it refuses when the data has no answer.
- You can add query rewriting, a reranker, citations, and evaluation as you go — change one part at a time.

</details>

Next: in [Exercise 5: Remember a preference](../05-long-term-memory/README.en.md), swap external documents for things the user has said.
