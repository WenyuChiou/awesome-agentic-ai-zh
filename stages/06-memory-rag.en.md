# C2 — Look things up and remember preferences

> [繁體中文](./06-memory-rag.md) | [简体中文](./06-memory-rag.zh-Hans.md) | **English**

> [← C1 Tools and the loop](03-tool-use-and-hello-agent.en.md) · **Track C · Build your own agent** · [Next: C3 Arrange the workflow](04-agent-frameworks.en.md)

<!-- freshness: canonical=stages/06-memory-rag.md; verified_on=2026-12-16; scope=rag,retrieval,embeddings,vector-stores,memory,evaluation,project-status; max_age_days=90 -->

<a id="stage-6--rag-and-memory-find-the-source-first-then-remember-what-matters"></a>
<a id="stage-6--looking-things-up-and-remembering-preferences"></a>

In C1, a tool looked up the temperature. What if the answer is in one of hundreds of documents? Ask about a fictional museum. “When does Starlight Museum open on Tuesday?”

The assistant finds “Closed Mondays. Open from 9 a.m. Tuesday through Sunday.” It replies, “9 a.m. Tuesday, according to the museum’s notice.”

Finding a source and generating an answer from it is **Retrieval-Augmented Generation (RAG)**.

“Next time, give the time first, then the source.” With permission, **Memory** saves that preference. Recheck the hours. They may change.

<a id="the-two-context-capabilities-an-agent-needs"></a>
<a id="-what-is-context-engineering-positioning"></a>
<a id="where-it-sits-in-the-five-layer-stack"></a>
<a id="this-stage-covers-2-of-the-4-sub-problems-lance-martin-2025-framing"></a>
<a id="four-concepts-commonly-mixed-up"></a>
<a id="rag-vs-long-context-vs-fine-tuning--when-to-use-what"></a>
<a id="-learning-objectives"></a>
<a id="-prerequisites"></a>
<a id="-unit-guide-progressive-flow"></a>
<a id="-adaptive--agentic-rag--self-rag--crag--adaptive-rag-2024-focus"></a>
<a id="3-design-patterns-when-to-use-what--essential-for-track-b"></a>
<a id="-want-to-implement--dive-deeper"></a>

## 📌 Learning goals

1. Decide what to look up again and what to remember.
2. Split a document into passages and find the one with the answer.
3. Check the answer against the original text.
4. Compare two ways of searching with the same questions.

## 🧩 Meet seven core terms first

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">Question</th><th scope="col" nowrap="nowrap">Core term</th><th scope="col" nowrap="nowrap">Meaning</th><th scope="col" nowrap="nowrap">In this chapter</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Answer</th><td><strong>Retrieval</strong></td><td>Find passages that could answer a question.</td><td>Find the opening hours notice.</td></tr>
<tr><td><strong>Retrieval-Augmented Generation (RAG)</strong></td><td>Give those passages to the model so it can answer from the text.</td><td>Use the notice to answer “9 a.m. on Tuesday.”</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Search</th><td><strong>Embedding</strong></td><td>A list of numbers for a passage’s meaning.</td><td>“When do the doors open?” and “opening hours” use different words for similar ideas.</td></tr>
<tr><td><strong>Vector Store / Vector Database</strong></td><td>Store those numbers so you can compare meanings.</td><td>Find passages close in meaning to the question.</td></tr>
<tr><td><strong>Chunk</strong></td><td>One short passage cut from a longer document. Splitting is called chunking.</td><td>Keep the museum name and hours together.</td></tr>
<tr><td><strong>Reranking</strong></td><td>Score results again to put useful ones first.</td><td>Put the hours notice ahead of directions.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Remember</th><td><strong>Memory</strong></td><td>Save something you’ll need again.</td><td>Keep the preferred answer order, not the whole chat.</td></tr>
</tbody>
</table>
</div>

![The knowledge base loads, splits, embeds and stores the notice. RAG retrieves and reranks parts, then cites the source. Memory saves a habit only after you agree.](../resources/diagrams/rag-memory-map.en.png)

RAG finds the notice. Memory keeps your preference to see the time first.

### Choose the right method with one table

<div class="reader-table-picker" align="center" markdown="1">

| What you have | What to try | When it helps |
|:---|:---|:---|
| One notice | Paste it into the chat | You need it once. A very long one must fit in the model all at once (**long context**). |
| Hundreds of entries | Find the relevant passages first (**RAG**) | Each question is about a different place. |
| A preference to reuse | Ask before saving it (**Memory**) | You always want to see the time first. |
| Many sample answers | [**Fine-tuning**](../resources/model-training-guide.en.md) | Teach a response style. You still look up the hours. |

</div>

## 🚪 Entry requirements and reading paths

Finish Exercises 1–3 in [C1](03-tool-use-and-hello-agent.en.md) first.

- **Search.** Try [Exercises 1–4](#stage6-practice). Check each answer against its source.
- **[Museum project](#stage6-museum).** Check hours and prices. [Check your work](#stage6-check). To save a preference, try [Exercise 5](#stage6-memory).

<details markdown="1">
<summary>Time, environment, cost, and data safety</summary>

- Plan 5–6 sessions of 1–2 hours.
- Use the `.venv` from C1. Try one exercise at a time. Each guide covers setup.
- All five local versions have no model usage fees. The first run downloads models from Hugging Face, which uses bandwidth and disk space. Can’t connect? Run that exercise’s offline tests first, or set the `HF_ENDPOINT` environment variable to a mirror you trust.
- The cloud version uses OpenAI in Exercise 1 and Claude in Exercises 4 and 5, and charges by usage. Exercises 2 and 3 have an optional version that stays local.
- Use approved test data. Keep passwords, credentials, medical records and unauthorized company files out of external services.
- Keep cloud keys in environment variables. Don’t put them in code or commit them to Git.

</details>

## 📚 Required reading

Read the first guide now, the rest as you practice.

1. [LangChain Retrieval](https://docs.langchain.com/oss/python/deepagents/retrieval) — Follow a document from splitting to retrieval.
2. [LlamaIndex concepts](https://developers.llamaindex.ai/python/framework/getting_started/concepts/) — Exercise 1. Prepare documents for search.
3. [Chroma getting started](https://docs.trychroma.com/docs/overview/getting-started) — Exercise 2. Store a passage and find it again.
4. [LangGraph Agentic RAG](https://docs.langchain.com/oss/python/langgraph/agentic-rag) — After Exercise 4, see how an assistant decides when to search.

<a id="-hands-on-exercises-illustrative-basics"></a>

## 🛠 Hands-on exercises

Open a terminal in the project folder (with `README.md` and `examples`) and [activate the `.venv` from C1](../resources/setup-guide.en.md#stage-3).

Paste one block at a time to run the local version on any system. The last line returns to the project folder. The first install is large (PyTorch), so use Wi-Fi.

**Use sample data.** Exercises 4–5 need Ollama and `qwen2.5:3b`. Not ready? Run the offline `test.py` instead of `starter.py`.

<a id="stage6-practice"></a>

<a id="exercise-1-embeddings"></a>
<a id="exercise-1-turn-two-sentences-into-embeddings"></a>

### Exercise 1: Find the 5 closest matches in 100 sentences

**Which sentences mean something similar?** The program converts 100 sentences to numbers and finds the 5 closest to “I love programming in Python.” Higher **similarity** (`sim`) means a closer match.

The first run downloads the model. No cloud key or model fees.

```bash
cd examples/stage-6/01-embeddings
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

Is the first match about Python or programming? The [cloud example](../examples/stage-6/01-embeddings/README.en.md) uses OpenAI, which charges by the number of text units (tokens) you send.

<a id="exercise-2-vector-db"></a>

<a id="exercise-2-put-embeddings-in-a-vector-database"></a>
### Exercise 2: Search by meaning in a vector database

**Same question, same results?** Chroma, a vector database, stores 8 short texts. After `Indexed 8 docs`, compare the two lists. One matches meaning, the other keywords.

```bash
cd examples/stage-6/02-vector-db
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

The question includes `coffee`. Which texts appear in both lists? In the same order? Both [Exercise 2](../examples/stage-6/02-vector-db/README.en.md) versions are local and free. Leave out personal data.

<a id="exercise-3-chunking-comparison"></a>

<a id="exercise-3-compare-three-chunking-methods"></a>
### Exercise 3: Cut one document three ways

**What about long documents?** Split one travel guide by character count, paragraph and heading. The program asks the same 5 questions for each split.

```bash
cd examples/stage-6/03-chunking-comparison
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

You’ll see the start of the top passage. Pick one question and check the original guide. Which split kept the answer whole? Both [Exercise 3](../examples/stage-6/03-chunking-comparison/README.en.md) versions are local and free.

<a id="exercise-4-full-rag-pipeline"></a>

<a id="exercise-4-connect-a-complete-rag-pipeline"></a>
### Exercise 4: Find facts first, then answer (RAG)

Try the handbook before the museum notice. For each of 3 questions, the program lists the passage count and the model’s answer.

```bash
cd examples/stage-6/04-full-rag-pipeline
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

Find `15 days` in `starter.py`. Do the vacation days match? See [Exercise 4](../examples/stage-6/04-full-rag-pipeline/README.en.md) for setup. Optional Claude usage is billed.

<a id="stage6-memory"></a>

<a id="exercise-5-long-term-memory"></a>

### Exercise 5: Remember a preference

**Result:** Save one preference in `.stage06-memory` and read it back in the same run. To read it back after restarting, see [Exercise 5](../examples/stage-6/05-long-term-memory/README.en.md).

```bash
cd examples/stage-6/05-long-term-memory
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

The demo saves “I live in Taipei and I prefer Python over JavaScript.” **without asking**. Ask first in yours. Look for it on the `recalled` line. Optional Claude usage is billed.

<a id="stage6-museum"></a>
<a id="recommended-mini-project-an-assistant-that-retrieves-and-remembers"></a>

## 🎒 Recommended mini-project: an assistant that retrieves and remembers

Use 3–5 short documents you may use. Include Starlight Museum’s opening hours but no ticket prices.

**Start from Exercise 4.** Copy its `starter.py`. Put your notices in `KB_DOC`, each under a `## Title` line, and ask the questions below. Delete the self-check at the end. For other languages, set `EMBED_MODEL` to `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, one more download.

1. This file searches by meaning. Ask “When does Starlight Museum open on Tuesday?” In the `generate()` prompt, also ask for the title and exact quote.
2. “How much is a ticket?” Expect “I can’t find the price.” Keep both answers and sources for C4.
3. Search by keyword. In `rag()`, change the `contexts =` line to `contexts = keyword_retrieve(doc, query, top_k)` and ask both again. Which found the notice? Did either invent a price?

**Optional memory project.** Have the assistant ask “Next time, should I give you the time before the source?” Save it only with permission. Let people view, edit and delete it. Restart: is it still there? Delete it and check again.

<a id="-basic-rag-pipeline"></a>
## 🌐 How RAG finds answers

<details markdown="1">
<summary>How data goes in and answers come out</summary>

**Before anyone asks**, the program prepares the data. Split the documents into passages and keep the source of each. If a passage says only “open Tuesday,” you can add the museum’s name.

**When a question arrives**, you can rephrase it, combine search results and put the most useful passages first. Answer using the original text as evidence and include citations.

- **2-step RAG** always searches first and then answers. Start here so you can tell which step went wrong.
- **Agentic RAG** lets the assistant decide whether to search or try another wording.
- **Hybrid RAG** combines fixed steps with those decisions. For example, always look up the notice, then let the assistant decide whether to search again if information is missing.
- **Hybrid Search** changes how you search. It combines keyword matches with matches based on meaning.

![The top row runs once. It loads, splits, embeds and stores the notice with its source. The bottom row runs for every question. It retrieves parts, answers and cites. Dashed steps are optional.](../resources/diagrams/rag-pipeline-overview.en.png)

The top row stores the notice. Follow the bottom row to the evidence for “9 a.m. on Tuesday.” Skip dashed boxes at first.

<div class="reader-table-picker" align="center" markdown="1">

| Step | What happens | Museum example |
|:---|:---|:---|
| Load | Read the document | Open the guide |
| Split (or chunk) | Cut it into passages | Separate the opening hours notice |
| Embed | Turn the text into numbers | Match different ways of asking about hours |
| Store | Keep the text, numbers and source together | Save the museum name and notice title |
| Retrieve | Find relevant passages | Find the notice and directions |
| Rerank (optional) | Reorder the results | Put the notice first |
| Generate | Ask the model to answer from the text | 9 a.m. on Tuesday |
| Cite / Evaluate | Name the source and check the answer | Check the day and time against the notice |

</div>

The part that finds information is the **Retriever**. It can search a vector database or the web. For a museum name, **Best Matching 25 (BM25)** ranks documents by keyword matches. To look up hours in a table, try **Structured Query Language (SQL)**.

</details>

<a id="-advanced-rag-techniques-read-after-basic-rag"></a>
<a id="-overview-of-advanced-rag-techniques--2025-2026-main-themes-"></a>
<a id="-graphrag--knowledge-graph--rag"></a>
<a id="-contextual-retrieval--anthropics-prompt-caching-solution"></a>
<a id="-hybrid-search--reranking--two-common-reinforcement-components-for-production-rag"></a>
<a id="-recommended-tools-for-common-memory--rag-use-cases-categorized-by-purpose"></a>
<a id="query-transformations--hyde--multi-query--rag-fusion"></a>
<a id="-raptor--hierarchical-recursive-retrieval-iclr-2024"></a>
<a id="-dspy--programmatic-optimization-without-prompting-path-3-paradigm"></a>
<a id="stage-6--context-engineering-rag-and-memory"></a>
<a id="separate-the-terms-first-retrieval--rag--vector-store--memory-are-not-the-same-thing"></a>
<a id="-from-rag-to-memory--why-rag-isnt-enough"></a>
<a id="-5-mainstream-memory-layers-that-can-ship-choose-by-use-case"></a>
<a id="2024-2026-latest-memory-works--3-main-themes"></a>
<a id="advanced-generative-agents--triple-score-weighting-classic-case-study"></a>
<a id="-advanced-reasoning--reflection--2024-2026-trends--covers-both-tracks"></a>
<a id="path-1-prompt-based-reflection--reasoning-traditional-approach"></a>
<a id="path-2-trained-in-reasoning--reflection-major-shift-in-2024-2026"></a>
<a id="how-to-choose-between-the-two-paths"></a>
<a id="-rag--memory-eval--running-is-not-running-accurately"></a>
<a id="-featured-projects-templates--specs--example-collections"></a>
<a id="-what-is-memory--how-to-design-it"></a>
<a id="advanced-coala-framework--a-4-layer-taxonomy-for-agent-memory"></a>
<a id="-advanced-full-reflexion-with-persistent-memory--track-b-elective"></a>

## 🧭 Want to go deeper? Learn RAG and Memory separately

Which happened to you?

### [Advanced RAG: find the broken step before adding new techniques](../resources/advanced-rag.en.md)

**Missing an answer?** Check whether the search found the notice. Then check its rank. If you need several documents, learn to search them together.

### [Agent Memory: save only what is useful, permitted, and removable](../resources/agent-memory.en.md)

**What should carry over to a new chat?** Liking short answers is **Semantic Memory**. Your last search for Starlight Museum is **Episodic Memory**. Knowing how to find a notice and check the hours is **Procedural Memory**.

Next, learn to update, expire and delete memories, and keep users’ data separate.

## 🎯 Curated projects and learning resources

Add the notice to a new **Chroma** collection in Exercise 2. Which line confirms 9 a.m. Tuesday? If it ranks low, try [reranking](https://huggingface.co/learn/cookbook/en/advanced_rag).

- **Best Matching 25 (BM25)** ranks keyword matches, such as a museum name.
- **Structured Query Language (SQL)** finds a table row, such as Tuesday’s hours.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Selected projects and learning resources">
<table align="center">
  <thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Limits</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">Document questions</th><td><div data-field="entry"><strong><a href="https://github.com/run-llama/llama_index">LlamaIndex</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> First document assistant</div><div data-field="learn"><strong>What you can learn:</strong> Organize files, find passages and answer from them</div></td><td><div data-field="status"><strong>Status/limits:</strong> MIT. Try the official example before adding packages</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/deepset-ai/haystack">Haystack</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Comparing methods</div><div data-field="learn"><strong>What you can learn:</strong> Swap a step or route questions differently</div></td><td><div data-field="status"><strong>Status/limits:</strong> Apache-2.0. Start with one framework</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/infiniflow/ragflow">RAGFlow</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Exploring a web app</div><div data-field="learn"><strong>What you can learn:</strong> Follow documents from upload to search</div></td><td><div data-field="status"><strong>Status/limits:</strong> Apache-2.0. More setup than a tutorial</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Vector databases</th><td><div data-field="entry"><strong><a href="https://github.com/chroma-core/chroma">Chroma</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> First local search by meaning</div><div data-field="learn"><strong>What you can learn:</strong> Group, store and retrieve text</div></td><td><div data-field="status"><strong>Status/limits:</strong> Apache-2.0. Check settings before deployment</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/qdrant/qdrant">Qdrant</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Self-hosted or managed search</div><div data-field="learn"><strong>What you can learn:</strong> Combine keyword and meaning-based matches</div></td><td><div data-field="status"><strong>Status/limits:</strong> Apache-2.0. Plan for operations and backups</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/weaviate/weaviate">Weaviate</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Defining fields in advance</div><div data-field="learn"><strong>What you can learn:</strong> Combine BM25 and vector search</div></td><td><div data-field="status"><strong>Status/limits:</strong> BSD-3-Clause. The wl/ directory needs an enterprise license. Start small</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/pgvector/pgvector">pgvector</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> PostgreSQL users</div><div data-field="learn"><strong>What you can learn:</strong> Query tables and vectors with SQL</div></td><td><div data-field="status"><strong>Status/limits:</strong> PostgreSQL extension. Tune indexes and queries</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Evaluation and complete products</th><td><div data-field="entry"><strong><a href="https://github.com/vibrantlabsai/ragas">Ragas</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Checking answer quality</div><div data-field="learn"><strong>What you can learn:</strong> Compare runs on the same questions</div></td><td><div data-field="status"><strong>Status/limits:</strong> Apache-2.0. Review scoring by hand</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/onyx-dot-app/onyx">Onyx</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Exploring an assistant</div><div data-field="learn"><strong>What you can learn:</strong> Trace uploads, search, chat and administration</div></td><td><div data-field="status"><strong>Status/limits:</strong> Study the design. Practice on a smaller example</div></td></tr>
  </tbody>
</table>
</div>

<small>Documentation and project status checked on 2026-12-16 UTC.</small>

<a id="-self-check-before-entering-stage-7"></a>

<a id="stage6-check"></a>

<a id="-self-check-before-stage-7"></a>
## ✅ Self-check before C3

- [ ] I can tell finding, answering and remembering apart.
- [ ] I can explain why we split documents and how numbers help match meaning.
- [ ] I checked the hours against the notice and asked about a missing price.
- [ ] I compared two search methods on the same questions.
- [ ] If I added memory, it saves only approved information, and users can view, edit and delete it.

Next, ask for a short travel guide. Which step comes first? Who decides to publish it? Draw the steps in [C3](04-agent-frameworks.en.md).

Keep your two questions (hours, ticket price) and records for C4.
