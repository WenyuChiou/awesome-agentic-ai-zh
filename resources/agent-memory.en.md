# Agent Memory: save only what is useful, permitted, and removable

> [繁體中文](./agent-memory.md) | [简体中文](./agent-memory.zh-Hans.md) | **English**

<!-- freshness: canonical=resources/agent-memory.md; verified_on=2026-12-16; scope=memory,privacy,retention,isolation,project-status; max_age_days=90 -->

← [Back to C2: Look things up and remember preferences](../stages/06-memory-rag.en.md)

How can an assistant remember you prefer Celsius? With **Agent Memory**, store only useful details the user agrees to keep. Let them view, edit and delete those details.

## 📌 Learning goals

By the end of this page, you can:

1. Distinguish chat history, context, RAG, and Memory.
2. Distinguish short-term from long-term memory, and semantic, episodic, and procedural memory.
3. Draw a memory’s lifecycle from writing and search through update and deletion.
4. Set an owner, source, retention period, and deletion method for every memory.
5. Use fixed tests to check that needed memories are found and unneeded ones are gone.

## 🧩 Separate these four things first

<div align="center" markdown="1">

| Core term | Plain-language picture | Precise meaning |
|:---|:---|:---|
| **Chat History** | A transcript of this conversation | A message record. Not every message needs saving forever or a place in the model context. |
| **Context** | The material on the desk right now | The instructions, messages, tool results and retrieved content the model sees in this call. |
| **RAG** | Go to the bookshelf when there is a question | Find evidence in an outside knowledge source, then give it to the model. |
| **Memory** | A short note the assistant leaves for next time | Details the next conversation must read back, with rules for writing and managing them. |

</div>

Keep manuals in a knowledge base, progress in short-term state and user preferences in long-term memory only with consent.

## 📚 Required reading

1. [LangChain: Memory overview](https://docs.langchain.com/oss/python/concepts/memory) — tell short-term from long-term memory, then see the semantic, episodic and procedural types.
2. [LangGraph: Add and manage memory](https://docs.langchain.com/oss/python/langgraph/add-memory) — see how LangGraph saves progress and separates each person’s data. You can come back after C3.
3. [CoALA paper](https://arxiv.org/abs/2309.02427) — see one shared framework for how language agents store and use memory.
4. [Generative Agents paper](https://arxiv.org/abs/2304.03442) — study the classic design for recency, importance, relevance, and reflection.
5. [Mem0](https://github.com/mem0ai/mem0) or [Letta Code](https://github.com/letta-ai/letta-code) — pick one and see how it saves and finds state. The [Letta project entry](https://github.com/letta-ai/letta) is now a landing page. The current source and App Server are in Letta Code.

## ⏱ Two time ranges

- **Short-term Memory** serves one conversation (a **thread**) or task. It holds messages, files, tool results and progress. LangGraph stores that progress with a **checkpointer** (used in C3 Exercise 3).
- **Long-term Memory** is still needed in a new conversation, such as approved preferences, project facts and lessons. A **namespace** is a label that keeps each user’s and app’s data apart.

Scope and retention matter. Short-term state can persist on disk. Long-term memory can expire.

## 🧠 Three content types

<div align="center" markdown="1">

| Type | What it stores | Example | Risk |
|:---|:---|:---|:---|
| **Semantic Memory** | Relatively stable facts | The user prefers short answers; the project uses Python 3.13 | Facts can expire or conflict |
| **Episodic Memory** | Events and outcomes | Where the last deployment failed and which fix worked | One success is no promise it always works |
| **Procedural Memory** | Rules and steps for doing work | Which gates to run before a release | Malicious content can poison future behavior |

</div>

**Semantic memory** stores facts. **Semantic search** finds related information by meaning.

## 🔄 A Memory lifecycle

1. **Propose a write:** ask if the next conversation will need it.
2. **Get consent:** for sensitive data or preferences, tell the user why you save it.
3. **Normalize:** save a short fact, not the whole conversation.
4. **Add metadata:** at minimum, owner, source, created_at, updated_at, expires_at, and sensitivity.
5. **Store in isolation:** give each user and workspace its own namespace, and check permissions before search.
6. **Search and use:** fetch only the few memories this task needs, and keep the source.
7. **Update or resolve conflicts:** do not leave old and new facts side by side. Mark which one replaces the other.
8. **Delete and forget:** users can view, change, and delete. Expired data is cleared automatically, and backups need a rule too.

## 🧱 Choose the simplest design first

<div align="center" markdown="1">

| Problem | Start with | Upgrade when |
|:---|:---|:---|
| Fixed fields such as language, time zone or notification choice | **A direct state table** | Field types grow or fuzzy search is needed |
| Freer content such as short summaries or reusable experience | **Searchable text memory** | Relationships, time, and conflicts become the main problem |
| People, events, and relationships change over time | **Temporal Knowledge Graph** | Tests show a plain table or search is not enough |
| You only need to carry on the same job | **Checkpoint (saved progress)** | A new conversation needs it too |

</div>

**Start with a data table** for fixed fields. Use short-term state when a task needs no lasting memory.

## 🛡️ Memory safety floor

- Do not save passwords, API keys, payment details, medical secrets, or unconsented personal data by default.
- Do not let users, tenants, workspaces, or agents share an unisolated namespace.
- Check permissions before retrieval. Do not fetch a secret and then ask the model not to reveal it.
- Treat memory content as untrusted. Check schema, source and prompt-injection risks before writing.
- Every memory must say who wrote it, where it came from, when it changed and when it goes.
- Deletion must cover primary storage, search indexes, caches, and policy-managed backups.

A web page can hide a line that sounds like a preference. The assistant may store it as yours and carry it into every later conversation. This is **memory poisoning**. Check two things before storing:

1. **Who said it?** You can store what the user said. Hold content from web pages, documents, and tools for review.
2. **What will be stored?** Show the reviewer the full original text and its source, not just a summary.

Review stored memories regularly and delete any whose source you don't recognize. If users paste a web page themselves, the program can't tell and still stores it. [C2 exercise 5](../examples/stage-6/05-long-term-memory/README.en.md#memory-source) shows how to hold it back.

## 🛠 A minimal Memory exercise

Save one non-sensitive preference only, such as “give the short version first.”

You can start from `MemoryStore` in [C2 Exercise 5](../examples/stage-6/05-long-term-memory/README.en.md). It already saves and searches. Add `user_id`, update and delete, and give each user a separate `path`.

1. Write the preference with `user_id`, source, time, and retention period. ChromaDB can keep these fields in `metadatas`.
2. Close the program, open it again and search with the same `user_id`. The preference should still be there.
3. **Test isolation before deletion.** The same search should hide the record for another `user_id` and show it again for the original user.
4. Switch to “show a table first” and verify it replaces the old preference.
5. Delete it. The original `user_id` should now find no record.

**Done when:** tests for add, search, update, delete, and user isolation all pass. `add` alone is not enough.

<details markdown="1">
<summary>Hot path, background writes, and conflicts</summary>

- **Hot-path write:** write immediately before answering. The result is current, but latency increases and errors affect the user directly.
- **Background write:** organize asynchronously after a reply. Interaction is faster, but you must handle failure, retries, and late updates.
- When one fact has newer and older versions, save time, source, and valid scope; do not randomly select one based only on vector similarity.
- Put “memory suggested by the model” in a review area first, then let rules or a user approve it; this suits high-risk content.

</details>

<details markdown="1">
<summary>Common failures and a debugging order</summary>

1. Nothing found: check the namespace, permission, filter, and whether storage succeeded.
2. Old data found: check whether updates left conflicting versions and whether the cache refreshed.
3. Too much stored: raise the write threshold and shorten retention; do not only expand the context window.
4. Wrong memory: retain source and confidence, let users correct it, and never treat model inference as fact.
5. Incomplete deletion: trace deletion through the primary store, index, cache, event stream, and backups.

**TencentDB reading note (this entry checked: 2026-10-16 UTC):** Chat Memory extracts facts and experience; Skill stores reusable procedures; LLM-Wiki organizes documents; CodeGraph indexes code relationships. Wiki and CodeGraph are knowledge-retrieval assets, not necessarily personal memory. Complete the minimal exercise first. <a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/README.md">Reviewed README</a> / <a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/LICENSE">MIT license</a>.

</details>

## 🎯 Curated projects and learning resources

Ratings represent educational value for this learning map, not a project-quality leaderboard. Choose a memory shape first, then a tool.

<small>Memory and project details checked on 2026-12-16 UTC. See the pinned TencentDB example below.</small>

Local or self-hosted does not mean zero model or storage cost.
When evaluating a memory tool, test update and deletion, not only write and search.
Also test user/workspace isolation and whether malicious content can poison future behavior.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Selected projects and learning resources">
<table align="center">
  <thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Limits</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="8" align="center" valign="middle" width="80">Memory layer</th><td><div data-field="entry"><strong><a href="https://github.com/mem0ai/mem0">Mem0</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> First cross-session memory</div><div data-field="learn"><strong>What you can learn:</strong> library, server, cloud, and search lifecycle</div></td><td><div data-field="status"><strong>Status/limits:</strong> Apache-2.0; distinguish OSS from managed capabilities</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/langchain-ai/langmem">LangMem</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Teams already using LangGraph</div><div data-field="learn"><strong>What you can learn:</strong> hot-path/background memory</div></td><td><div data-field="status"><strong>Status/limits:</strong> MIT; understand the LangGraph store first</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/letta-ai/letta">Letta project entry</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Understanding the Letta product boundary first</div><div data-field="learn"><strong>What you can learn:</strong> current installation, docs, and source locations</div></td><td><div data-field="status"><strong>Status/limits:</strong> Landing page; the retired V1 server remains only on the archive branch</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/letta-ai/letta-code">Letta Code</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Building a stateful agent or App Server</div><div data-field="learn"><strong>What you can learn:</strong> agent harness, git-backed MemFS, persistent identity</div></td><td><div data-field="status"><strong>Status/limits:</strong> Current source; a product-oriented harness, not a general memory database</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/vshulcz/deja-vu">deja-vu</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Using the memory that already exists on disk</div><div data-field="learn"><strong>What you can learn:</strong> episodic memory built from coding-agent session files; lexical (BM25) retrieval with no embeddings by default, plus optional semantic recall through <code>deja embed</code></div></td><td><div data-field="status"><strong>Status/limits:</strong> MIT. Indexing and search run locally by default. The program checks for updates. A remote embedding endpoint receives indexed text after credential redaction. Choose a local Ollama or LM Studio endpoint to keep that text on the machine.</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/hindsightai/hindsight">Hindsight</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Readers comparing explicit memory operations</div><div data-field="learn"><strong>What you can learn:</strong> <code>retain</code> / <code>recall</code> / <code>reflect</code>: store, retrieve, and reason over memories to answer</div></td><td><div data-field="status"><strong>Status/limits:</strong> MIT; do not treat vendor benchmarks as your own quality evidence</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/volcengine/OpenViking">OpenViking</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐ (advanced)</span></td><td><div data-field="audience"><strong>Best for:</strong> Teams organizing large agent contexts</div><div data-field="learn"><strong>What you can learn:</strong> Filesystem-like organization for resources, memories, and skills</div></td><td><div data-field="status"><strong>Status/limits:</strong> Main project: AGPL-3.0. CLI/examples are separately licensed. The README adds rewriting language.</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/TencentCloud/TencentDB-Agent-Memory">TencentDB Agent Memory</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Memory-governance readers</div><div data-field="learn"><strong>What you can learn:</strong> Chat Memory, Skill, LLM-Wiki, CodeGraph; owners, versions, visibility, agent bindings</div></td><td><div data-field="status"><strong>Status/limits:</strong> MIT. The version linked below defaults to SQLite. Extraction requires a model endpoint. Review network access, permissions and data flows before self-hosting.</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">Time and relationships</th><td><div data-field="entry"><strong><a href="https://github.com/getzep/graphiti">Graphiti</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Applications whose relationships change over time</div><div data-field="learn"><strong>What you can learn:</strong> bi-temporal facts, temporal graphs</div></td><td><div data-field="status"><strong>Status/limits:</strong> Apache-2.0; requires a graph database and governance</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/getzep/zep">Zep examples</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Teams evaluating Zep Cloud</div><div data-field="learn"><strong>What you can learn:</strong> integration and examples entry point</div></td><td><div data-field="status"><strong>Status/limits:</strong> The former Community Edition is legacy/deprecated</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://docs.langchain.com/oss/python/concepts/memory">LangChain Memory overview</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Readers learning concepts first</div><div data-field="learn"><strong>What you can learn:</strong> thread state, stores, three memory types</div></td><td><div data-field="status"><strong>Status/limits:</strong> Framework docs; concepts transfer, APIs are version-specific</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Research and evaluation</th><td><div data-field="entry"><strong><a href="https://arxiv.org/abs/2309.02427">CoALA</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Researching agent-memory architecture</div><div data-field="learn"><strong>What you can learn:</strong> working, episodic, semantic, procedural memory</div></td><td><div data-field="status"><strong>Status/limits:</strong> An analytical framework, not an installable product</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://arxiv.org/abs/2304.03442">Generative Agents</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Researching reflection and memory retrieval</div><div data-field="learn"><strong>What you can learn:</strong> recency, importance, relevance</div></td><td><div data-field="status"><strong>Status/limits:</strong> Classic research, not a production standard answer</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://arxiv.org/abs/2303.11366">Reflexion</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Readers researching feedback from experience</div><div data-field="learn"><strong>What you can learn:</strong> verbal feedback and the next attempt</div></td><td><div data-field="status"><strong>Status/limits:</strong> Reflection becomes cross-session memory only after durable storage</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/mem0ai/memory-benchmarks">Mem0 Memory Benchmarks</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>Best for:</strong> Developers testing memory quality</div><div data-field="learn"><strong>What you can learn:</strong> datasets and a rerunnable evaluation entry point</div></td><td><div data-field="status"><strong>Status/limits:</strong> Vendor-maintained; add your own isolation/deletion tests</div></td></tr>
  </tbody>
</table>
</div>

These settings refer to the version reviewed on 2026-10-16. Self-hosting does not guarantee offline use: extraction/Proxy use configured models; Tencent Cloud is optional. The Docker example disables Gateway Bearer auth; some read-only Knowledge routes need no service key. Avoid untrusted networks; check consent, providers, and retention/deletion before imports. <a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/deploy/global-images/.env.example">deployment configuration</a> / <a href="https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/e9a82935b52741e0c798c75326e90b7144eb4d5f/MemoryKnowledge/src/middleware/auth.ts">service authentication boundaries</a>. Docs/config reviewed; performance and isolation untested.

Read OpenViking's <a href="https://github.com/volcengine/OpenViking/blob/main/LICENSE">LICENSE</a> before integration.

## ✅ Self-check

- [ ] I do not treat Chat History, Context, RAG, and Memory as the same thing.
- [ ] Every long-term memory has an owner, source, time, and deletion method.
- [ ] I can explain the difference between semantic memory and semantic search.
- [ ] I have tested updates, deletion, and cross-user isolation, not only writing and search.
- [ ] Sensitive data is not written by default, and users can see and control what is saved.

← [Back to C2: Look things up and remember preferences](../stages/06-memory-rag.en.md)
