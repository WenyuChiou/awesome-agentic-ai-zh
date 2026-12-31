<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 2：存进向量数据库，按意思找

← 回到 [C2 — 查资料、记偏好](../../../stages/06-memory-rag.zh-Hans.md#练习-2vector-db)

用不同的字问同一个问题，还能找到同一份文档吗？把文档和代表它们的向量存进**向量数据库（Vector DB）**，再试着用意思相近的问题搜索。

## 📌 学习目标

- 说出 **vector database**、**semantic search**、**keyword search** 的差别。
- 把 8 份文档存进 Chroma collection。
- 用同一个问题比较语义搜索和字面搜索。
- 知道 `EphemeralClient` 与 `PersistentClient` 何时使用。

## 🔑 核心词

| 核心词 | 白话意思 |
|---|---|
| **Collection** | 装文档、向量和 metadata 的一个抽屉 |
| **Semantic search** | 比较意思，不要求文字一模一样 |
| **Keyword search** | 寻找相同字词，专有名词很准，但同义词容易漏 |
| **Metadata filter** | 先用标签缩小范围，例如只找 `category=tech` |

## 📚 必读与学习资源

- ★★★★★ [Chroma Clients 官方文档](https://docs.trychroma.com/reference/python/client)：分清楚内存与磁盘存储。
- ★★★★★ [Chroma Embedding Functions 官方文档](https://docs.trychroma.com/docs/embeddings/embedding-functions)：看 collection 如何建立向量。
- ★★★★☆ [VectorDBBench](https://github.com/zilliztech/VectorDBBench)：需要比较大型部署时，再用自己的负载做 benchmark。
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **8.3 节** 介绍向量怎么存、怎么查。换个问法，还能找到刚才存的那句话吗？

<sub>资料核查：2026-08-30 UTC。</sub>

<a id="-先直接跑-path-a本机与厂商无关免费"></a>
## ▶️ 先直接跑本地版（免费，用哪家模型都一样）

在项目最外层打开终端，先[激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3)，再输入 `cd examples/stage-6/02-vector-db`。接着粘贴命令。

```powershell
pip install -r requirements.txt
python starter.py
```

本练习使用本机 Chroma，API 费用是 **$0**。第一次执行可能会下载本机 embedding 模型。

在屏幕上找到 `Semantic search` 和 `Keyword search`。两边都在找喝咖啡的地方。哪些文档编号两边都有？顺序一样吗？

<details markdown="1">
<summary>选用版（预览：这一步之后怎么接到 Claude）</summary>

`starter_anthropic.py` 也在本地查询 Chroma。它用 `coffee in Asian cities` 搜索，列出两条语义搜索结果，API 费用是 **$0**。到[练习 4](../04-full-rag-pipeline/README.zh-Hans.md) 才会把找到的段落交给 Ollama 或 Claude 回答。

```powershell
python starter_anthropic.py
```

</details>

**C2 的五个选做练习要花多少钱？** 在自己的电脑上做完五道题，模型 API 费用都是 **$0**，但仍然需要下载时间、硬盘空间和电费。想试云端版，可以先选一道题，看看把文字转成向量或请模型回答花了多少钱，再决定要不要继续。

```powershell
python test.py
python test_anthropic.py
```

测试不下载模型。Vector DB 不绑定 Claude、OpenAI 或 Ollama，所以选用版重用同一套存储与搜索程序。

## 两种搜索怎么选

| 需求 | Keyword search | Semantic search |
|---|---|---|
| 找完全相同的编号或名称 | 很适合 | 可能混淆 |
| 找换句话说的内容 | 容易漏 | 很适合 |
| 要简单、快速 | 很适合 | 要先做 embedding |
| 这道题怎么找 | 匹配字符串，按文档原来的顺序列出匹配项 | 按向量距离从近到远排列 |

如果想查[产品 AB-123 的保修期](../../../resources/advanced-rag.zh-Hans.md#-先看症状再选方法)，可以按关键词的匹配程度给文档排名。**BM25** 是其中一种排名方法，这道题只做简单的字符串匹配，无需另外安装。

把关键词和向量搜索的结果合在一起，就是 **hybrid search（混合搜索）**。想试试其他工具，可以到 [C2 的精选项目](../../../stages/06-memory-rag.zh-Hans.md#-精选项目与学习资源)看看 Qdrant 和 Weaviate。

## Chroma 的两种存储方式

```python
# 练习与测试：关掉程序后数据消失
client = chromadb.EphemeralClient()

# 本机需要留下数据：重新开程序还读得到
client = chromadb.PersistentClient(path="./chroma_db")
```

官方文档把 `PersistentClient` 定位为本机开发与测试用；正式大型服务通常改用 server-backed Chroma 或其他受管服务。

## 程序流程

```python
collection = build_collection()
index_docs(collection, DOCS)
results = semantic_query(collection, "where to drink coffee", top_k=3)
```

1. 创建 collection。
2. 写入 `id`、文档与 metadata。
3. 查询并取回距离最近的 `top-k` 笔。

<details markdown="1">
<summary>常见问题与进阶做法</summary>

- `index_docs()` 会跳过已经存过的 `id`。想更新同一份文档时，可以用 `.upsert()`。
- 创建与查询必须使用相同 embedding function。
- `top_k` 太大会带回噪声；先用真实问题测 `3`、`5`、`10`。
- 需要磁盘保存时，把 `build_collection(path="./chroma_db")` 传入清楚的文件夹。
- 比较搜索方法时，用同一组问题看看合并结果后找回了哪些原来漏掉的文档。

</details>

下一步：先在[练习 3：同一份文档，三种切法](../03-chunking-comparison/README.zh-Hans.md)学会怎么切文档，再组成完整的 RAG。
