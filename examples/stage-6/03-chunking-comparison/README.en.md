<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 3: Cut one document three ways

← Back to [C2 — Look things up and remember preferences](../../../stages/06-memory-rag.en.md#exercise-3-chunking-comparison)

**Chunking** splits a long document into passages. Long passages can bury details. Short ones may cut a sentence in half. Try different lengths and see which helps you find a complete answer.

## 📌 Learning goals

- Compare three ways to split text. You can use a fixed character count (**fixed-length**), paragraph breaks (**paragraph-based**) or headings (**heading-aware**).
- See how passage length (**chunk size**) and the characters shared by adjacent passages (**overlap**) affect search results.
- Try the same questions on the same document. Which method makes it easier to find the whole answer?
- If each passage holds up to 200 characters, can two passages overlap by 200? See why the program rejects that setting.

## 🔑 Core terms

| Core term | Plain meaning |
|---|---|
| **Chunk** | A small piece cut out of a long document |
| **Chunk size** | The maximum number of characters in a passage |
| **Overlap** | Text repeated between two adjacent chunks, so a sentence doesn't get cut right in half |
| **Retrieval** | Using a question to pull back the most useful passages |

## 📚 Required reading and learning resources

- ★★★★★ [LangChain text splitters official concepts page](https://docs.langchain.com/oss/python/integrations/splitters): start with the simple cutting methods.
- ★★★★★ [LlamaIndex Semantic Splitter official API](https://docs.llamaindex.ai/en/stable/api_reference/node_parsers/semantic_splitter/): go deeper once you need semantic breakpoints.
- ★★★★☆ [Unstructured official docs](https://docs.unstructured.io/): an entry point for parsing complex formats like PDF, DOCX, and HTML.
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) covers document splitting in **Section 8.3**. If an answer spans two passages, would a little overlap help?

<sub>Data verified: 2026-08-30 UTC.</sub>

<a id="-run-path-a-first-local-provider-independent-free"></a>
## ▶️ Run the local version first (free, the same with any provider)

Open a terminal in the project folder that contains `stages` and `examples`. [Activate `.venv`](../../../resources/setup-guide.en.md#stage-3), then run `cd examples/stage-6/03-chunking-comparison`. Now paste the commands.

```powershell
pip install -r requirements.txt
python starter.py
```

The first run may download a local embedding model; the API cost is **$0**.

<details markdown="1">
<summary>Optional version (preview: how this step feeds into Claude later)</summary>

`starter_anthropic.py` also runs locally. It tries all three methods with a question about night market food and prints only the chunk counts. The API cost is **$0**. [Exercise 4](../04-full-rag-pipeline/README.en.md) splits a document by heading and gives the model the passages it retrieves.

```powershell
python starter_anthropic.py
```

</details>

**What do the five optional C2 exercises cost?** Running all five locally costs **$0** in model API fees. You still need time for downloads, disk space and electricity. If you want to try a cloud version, start with one exercise and check what you spent on embeddings or model replies before deciding whether to continue.

```powershell
python test.py
python test_anthropic.py
```

In `test.py`, `all pass` means the three splitting rules and the overlap checks passed. In `test_anthropic.py`, it means the optional example loaded. Neither test downloads a model. You still need the source text to see which method kept the answer together.

## Three cutting methods

| Strategy | How it cuts | Good for |
|---|---|---|
| **Fixed-length** | Cuts every N characters | Logs or chat transcripts with no clear format |
| **Paragraph-based** | Cuts on blank lines | Articles with tidy paragraphs |
| **Heading-aware** | Splits at `#`, `##` or `###` headings | READMEs, wikis and specifications |

```python
fixed = chunk_fixed(text, chunk_size=200, overlap=40)
paragraphs = chunk_paragraphs(text)
headings = chunk_headings(text)
```

`overlap` must satisfy:

```text
0 <= overlap < chunk_size
```

With 200 characters per passage and an overlap of 40, each new passage starts 160 characters later (200 − 40). An overlap of 200 would repeat the same passage forever. The program raises `ValueError`. For this example, you can choose any whole number from 0 to 199.

## How to judge which is better

Find `How much does the MRT cost?` in the output of `starter.py`. The `Transit` section in `SAMPLE_DOC` quotes a fare of `NT$20-65`. Which method kept the MRT and its fare in the same chunk?

You only see the first 80 characters of the highest-ranked chunk. If the fare is missing, change `best['chunk'][:80]` to `best['chunk']` and run the example again. The fare might be beyond the preview. To compare the three methods, ask the same questions and look at the highest-ranked `k` chunks (`top-k`) for each. This example keeps two (`k=2`). You can find both in `entry['top']`.

| What to check | Ask yourself |
|---|---|
| **Recall** | Was the correct passage retrieved at all? |
| **Precision** | Of what was retrieved, how much is actually useful? |
| **Completeness** | Did the sentences the answer needs get split across two chunks? |
| **Cost** | How much do embedding and storage grow as chunks multiply? |

<details markdown="1">
<summary>Common pitfalls and advanced practice</summary>

- Chunks too big: too many topics crammed into one piece, so the vector gets blurry.
- Chunks too small: the context an answer needs may end up scattered across different pieces.
- A PDF isn't plain text: handle columns, tables, headers, and footers before chunking.
- Don't hard-cut CJK text by byte count; use Python strings, a tokenizer, or a structured parser.
- Advanced approach: cut into large sections by heading first, then cut those sections into smaller fixed-length pieces.

</details>

Next: connect chunking, embedding, search, and answering in [Exercise 4: Find facts first, then answer (RAG)](../04-full-rag-pipeline/README.en.md).
