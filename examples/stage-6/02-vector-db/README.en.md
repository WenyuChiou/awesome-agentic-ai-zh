<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 2: Search by meaning in a vector database

← Back to [C2 — Look things up and remember preferences](../../../stages/06-memory-rag.en.md#exercise-2-vector-db)

Can you find the same document if you rephrase a question? Save the documents and their vectors in a **vector database (Vector DB)**, then search with two questions that mean the same thing.

## 📌 Learning goals

- Say what tells **vector database**, **semantic search**, and **keyword search** apart.
- Store 8 documents in a Chroma collection.
- Compare semantic search against keyword search on the same question.
- Know when to use `EphemeralClient` versus `PersistentClient`.

## 🔑 Core terms

| Core term | Plain meaning |
|---|---|
| **Collection** | A drawer holding documents, vectors, and metadata |
| **Semantic search** | Compares meaning; the wording doesn't need to match exactly |
| **Keyword search** | Looks for the same words; precise on proper nouns, but easy to miss synonyms |
| **Metadata filter** | Narrows the search with tags first, e.g. only `category=tech` |

## 📚 Required reading and learning resources

- ★★★★★ [Chroma Clients official docs](https://docs.trychroma.com/reference/python/client): tells in-memory and on-disk storage apart.
- ★★★★★ [Chroma Embedding Functions official docs](https://docs.trychroma.com/docs/embeddings/embedding-functions): see how a collection builds its vectors.
- ★★★★☆ [VectorDBBench](https://github.com/zilliztech/VectorDBBench): once you need to compare larger deployments, benchmark them with your own workload.
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) explains how vectors are stored and retrieved in **Section 8.3**. Can you find the sentence you saved if you change the wording of the question?

<sub>Data verified: 2026-08-30 UTC.</sub>

<a id="-run-path-a-first-local-provider-independent-free"></a>
## ▶️ Run the local version first (free, the same with any provider)

Open a terminal in the project folder that contains `stages` and `examples`. [Activate `.venv`](../../../resources/setup-guide.en.md#stage-3), then run `cd examples/stage-6/02-vector-db`. Now paste the commands.

```powershell
pip install -r requirements.txt
python starter.py
```

This exercise uses local Chroma, so the API cost is **$0**. The first run may download a local embedding model.

Find `Semantic search` and `Keyword search` in the output. Both searches look for places to get coffee. Which document IDs appear in both lists? Do they appear in the same order?

<details markdown="1">
<summary>Optional version (preview: how this step feeds into Claude later)</summary>

`starter_anthropic.py` also searches Chroma locally. It shows two semantic matches for `coffee in Asian cities`. The API cost is **$0**. In [Exercise 4](../04-full-rag-pipeline/README.en.md), you’ll give retrieved passages to Ollama or Claude to answer a question.

```powershell
python starter_anthropic.py
```

</details>

**What do the five optional C2 exercises cost?** Running all five locally costs **$0** in model API fees. You still need time for downloads, disk space and electricity. If you want to try a cloud version, start with one exercise and check what you spent on embeddings or model replies before deciding whether to continue.

```powershell
python test.py
python test_anthropic.py
```

The tests don't download a model. The vector DB isn't tied to Claude, OpenAI, or Ollama, so the optional version reuses the same storage and search code.

## Choosing between the two kinds of search

| Need | Keyword search | Semantic search |
|---|---|---|
| Find an exact ID or name | A great fit | Can get confused |
| Find content phrased differently | Easy to miss | A great fit |
| Simple and fast | A great fit | Needs embedding first |
| What this example does | Lists substring matches in document order | Sorts by vector distance, closest first |

When looking up [the warranty for AB-123](../../../resources/advanced-rag.en.md#-start-with-the-symptom-then-choose-a-method), you may want to rank documents by how well they match your keywords. **BM25** is one way to do that. The starter uses simple substring matching, so there’s nothing extra to install.

Combining keyword and vector results is called **hybrid search**. If you’d like to try other tools, [C2’s project list](../../../stages/06-memory-rag.en.md#-curated-projects-and-learning-resources) links to Qdrant and Weaviate.

## Chroma's two storage modes

```python
# Exercises and tests: data disappears when the program closes
client = chromadb.EphemeralClient()

# Local use where you need data to persist: still readable after restarting
client = chromadb.PersistentClient(path="./chroma_db")
```

The official docs position `PersistentClient` for local development and testing; real large-scale services usually move to server-backed Chroma or another managed service.

## Program flow

```python
collection = build_collection()
index_docs(collection, DOCS)
results = semantic_query(collection, "where to drink coffee", top_k=3)
```

1. Create a collection.
2. Write in `id`, documents, and metadata.
3. Query and get back the closest `top-k` entries.

<details markdown="1">
<summary>Common pitfalls and advanced practice</summary>

- `index_docs()` skips an `id` it has already stored. Use `.upsert()` to update an existing document.
- Indexing and querying must use the same embedding function.
- Too large a `top_k` brings back noise; test `3`, `5`, and `10` with real questions first.
- When you need the data to persist on disk, pass `build_collection(path="./chroma_db")` a clear folder.
- Try the same questions with both methods. Which missing documents turn up when you combine the results?

</details>

Next: learn how to split documents in [Exercise 3: Cut one document three ways](../03-chunking-comparison/README.en.md) before assembling a complete RAG pipeline.
