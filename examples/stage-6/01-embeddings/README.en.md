<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 1: Find the 5 closest matches in 100 sentences

← Back to [C2 — Look things up and remember preferences](../../../stages/06-memory-rag.en.md#exercise-1-embeddings)

Imagine placing every sentence on a big map. Sentences that mean similar things end up standing close together. An **embedding** is just the numeric coordinates of a sentence on that map.

## 📌 Learning goals

- Say what **embedding**, **vector**, and **cosine similarity** are.
- Turn 100 sentences into vectors.
- Find the `top-k` sentences closest to a question.
- Tell local models and cloud embeddings apart.

## 🔑 Three core terms first

| Core term | Plain meaning | What you see in code |
|---|---|---|
| **Embedding** | Turning text into a row of numbers so a computer can compare meaning | `model.encode(...)` |
| **Vector** | That row of numbers | `[0.12, -0.04, ...]` |
| **Cosine similarity** | How alike two vectors' directions are; closer to `1` usually means closer in meaning | `sent_vecs @ q_vec` |

## 📚 Required reading and learning resources

- ★★★★★ [Sentence Transformers official docs](https://www.sbert.net/): first-party explanation and examples for local embeddings.
- ★★★★★ [OpenAI `text-embedding-3-small` official model page](https://developers.openai.com/api/docs/models/text-embedding-3-small): cloud model, use cases, and current pricing.
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) explains how text becomes a vector in **Section 8.3**. You can compare it with this exercise to see how the program finds sentences with similar meanings but different words.

<sub>Data verified: 2026-08-30 UTC.</sub>

<a id="-run-path-a-first-local-free"></a>
## ▶️ Run the local version first (free)

Open a terminal in the project folder that contains `stages` and `examples`. [Activate `.venv`](../../../resources/setup-guide.en.md#stage-3), then run `cd examples/stage-6/01-embeddings`. Now paste the commands.

```powershell
pip install -r requirements.txt
python starter.py
```

The first run downloads `sentence-transformers/all-MiniLM-L6-v2`. The model runs on your own machine, so the API cost is **$0**.

Look at the 5 results under `I love programming in Python`. Each `sim=` value is a similarity score. How does the first sentence differ from the fifth?

<details markdown="1">
<summary>Cloud version (OpenAI embeddings)</summary>

Use only an **OpenAI** key here. The file follows the course naming convention, `starter_anthropic.py`, and sends the 100 sample sentences and the query to OpenAI.

`text-embedding-3-small` is billed by input tokens:

```text
cost = input tokens ÷ 1,000,000 × price per million tokens
```

You can check the current rate on the official model page before you run it.

```powershell
pip install -r requirements.txt
```

Choose the command for your shell. At the prompt, paste your key and press Enter. Your input stays hidden.

**PowerShell**

```powershell
$env:OPENAI_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'OpenAI API key' -AsSecureString)).Password
```

<details markdown="1">
<summary>How do I set a key in Bash on macOS or Linux?</summary>

On a Mac, type `bash` and press Enter to start Bash.

```bash
read -r -s -p 'OpenAI API key: ' OPENAI_API_KEY && export OPENAI_API_KEY
```

</details>

Run the exercise in the same terminal.

```powershell
python starter_anthropic.py
```

Compare the top 5 sentences in each list. Which ones changed rank? For a different provider, see the Voyage AI example in the [Anthropic embeddings guide](https://platform.claude.com/docs/en/build-with-claude/embeddings).

</details>

**What do the five optional C2 exercises cost?** Running all five locally costs **$0** in model API fees. You still need time for downloads, disk space and electricity. If you want to try a cloud version, start with one exercise and check what you spent on embeddings or model replies before deciding whether to continue.

## ✅ Verify without downloading a model

```powershell
python test.py
python test_anthropic.py
```

The tests use fake vectors and a fake API reply, so nothing reaches the network and nothing gets billed.

## The program only does three things

```python
sent_vecs = model.encode(sentences, normalize_embeddings=True)
q_vec = model.encode([query], normalize_embeddings=True)[0]
sims = sent_vecs @ q_vec
top_idx = np.argsort(-sims)[:top_k]
```

1. Turn both the sentences and the question into vectors.
2. Compare the vectors' directions.
3. Put the `top-k` highest-scoring entries first.

Picture each nonzero vector as an arrow. **Normalize** each arrow by setting its length to 1 while keeping its direction. After this step, called L2 normalization, the dot product of two arrows equals their cosine similarity.

<details markdown="1">
<summary>Common pitfalls and next steps</summary>

- **Don't mix vectors from different models**: they're like two different maps — the coordinates aren't directly comparable.
- **Too-short queries**: one or two words isn't enough meaning, so search results tend to drift.
- **`top_k` isn't "bigger is better"**: pulling in too much content drags noise along with it.
- To compare models, see the [MTEB leaderboard](https://huggingface.co/spaces/mteb/leaderboard), but re-test with your own language and data.

</details>

Next: do [Exercise 2: Search by meaning in a vector database](../02-vector-db/README.en.md), so you don't have to compare against every sentence from scratch each time.
