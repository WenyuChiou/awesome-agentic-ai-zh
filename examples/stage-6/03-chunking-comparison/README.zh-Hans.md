<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 3：同一份文档，三种切法

← 回到 [C2 — 查资料、记偏好](../../../stages/06-memory-rag.zh-Hans.md#练习-3chunking-对照)

**切分**（Chunking）是把长文档分成几段。每段太长，细节容易被忽略。每段太短，一句话可能只剩一半。这次试试不同长度，看看哪一种比较容易找到完整答案。

## 📌 学习目标

- 比较三种切法。一种用固定字数（**fixed-length**）。另外两种按段落（**paragraph-based**）或标题（**heading-aware**）切。
- 观察每段的长度（**chunk size**）和相邻两段重复的字数（**overlap**）怎样影响搜索结果。
- 用同一份文档问同样的问题，看看哪种切法更容易找到完整答案。
- 如果每段最多 200 个字，两段能重复 200 个字吗？你会看到程序为什么拒绝这个设置。

## 🔑 核心词

| 核心词 | 白话意思 |
|---|---|
| **Chunk** | 长文档切出来的一小段 |
| **Chunk size** | 每段最多可以有多少个字 |
| **Overlap** | 前后两段重复保留的文字，避免句子刚好被切断 |
| **Retrieval** | 用问题找回最有用的段落 |

## 📚 必读与学习资源

- ★★★★★ [LangChain text splitters 官方概念页](https://docs.langchain.com/oss/python/integrations/splitters)：从简单切法开始。
- ★★★★★ [LlamaIndex Semantic Splitter 官方 API](https://docs.llamaindex.ai/en/stable/api_reference/node_parsers/semantic_splitter/)：需要语义断点时再进阶。
- ★★★★☆ [Unstructured 官方文档](https://docs.unstructured.io/)：PDF、DOCX、HTML 等复杂格式的解析入口。
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **8.3 节** 介绍怎么切分文档。如果答案刚好跨了两段，让前后两段重叠一小段文字会有帮助吗？

<sub>资料核查：2026-08-30 UTC。</sub>

<a id="-先直接跑-path-a本机与厂商无关免费"></a>
## ▶️ 先直接跑本地版（免费，用哪家模型都一样）

在项目最外层打开终端，先[激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3)，再输入 `cd examples/stage-6/03-chunking-comparison`。接着粘贴命令。

```powershell
pip install -r requirements.txt
python starter.py
```

第一次执行可能下载本机 embedding 模型，API 费用是 **$0**。

<details markdown="1">
<summary>选用版（预览：这一步之后怎么接到 Claude）</summary>

`starter_anthropic.py` 也在本地切分文档。它用夜市美食这道题试三种切法，只打印各自切成几段，API 费用是 **$0**。在[练习 4](../04-full-rag-pipeline/README.zh-Hans.md)，程序会按标题切分，再找出相关段落交给模型回答。

```powershell
python starter_anthropic.py
```

</details>

**C2 的五个选做练习要花多少钱？** 在自己的电脑上做完五道题，模型 API 费用都是 **$0**，但仍然需要下载时间、硬盘空间和电费。想试云端版，可以先选一道题，看看把文字转成向量或请模型回答花了多少钱，再决定要不要继续。

```powershell
python test.py
python test_anthropic.py
```

`test.py` 显示 `all pass`，说明三种切分规则和重叠范围检查都通过了。`test_anthropic.py` 只检查可选版本能否加载。两个测试都不下载模型。哪种切法能保留完整答案，还要对照原文看。

## 三种切法

| 策略 | 怎么切 | 适合什么 |
|---|---|---|
| **Fixed-length** | 每 N 个字切一段 | 没有清楚格式的 log 或聊天记录 |
| **Paragraph-based** | 遇到空白行就切 | 段落整齐的文章 |
| **Heading-aware** | 遇到 `#`、`##` 或 `###` 标题就切 | README、wiki、规格说明 |

```python
fixed = chunk_fixed(text, chunk_size=200, overlap=40)
paragraphs = chunk_paragraphs(text)
headings = chunk_headings(text)
```

`overlap` 必须满足：

```text
0 <= overlap < chunk_size
```

每段 200 个字，相邻两段重复 40 个字。下一段的起点就往后移 160 个字（200 − 40）。如果 200 个字全都重复，程序就会一直读到同一段。这时会看到 `ValueError`，可以把重复字数改成 0 到 199 之间的整数。

## 怎么判断哪种比较好

先看 `starter.py` 的 `How much does the MRT cost?`。原文 `SAMPLE_DOC` 的 `Transit` 段落写着 `NT$20-65`。哪种切法把地铁和票价留在同一段？

屏幕只显示第一名的前 80 个字符。没看到票价时，先把 `best['chunk'][:80]` 改成 `best['chunk']` 再运行一次。票价可能在预览没显示的地方。想比较三种切法，可以用同一组问题，看看各自排在最前面的 `k` 段（`top-k`）。这个示例取两段（`k=2`），两段都在 `entry['top']` 里。

| 要看什么 | 问自己 |
|---|---|
| **Recall** | 正确段落有没有被找回来？ |
| **Precision** | 找回来的段落里，有多少真的有用？ |
| **完整性** | 答案需要的句子有没有被切到两边？ |
| **成本** | chunk 变多后，embedding 与存储量增加多少？ |

<details markdown="1">
<summary>常见问题与进阶做法</summary>

- Chunk 太大：一段塞太多主题，向量会变得模糊。
- Chunk 太小：答案需要的前后文可能分散在不同段。
- PDF 不等于纯文本：先处理分栏、表格、页眉页脚，再切分。
- CJK 文字不要用 byte 数硬切；用 Python 字符串、tokenizer 或结构化 parser。
- 进阶做法：先按 heading 切大段，再在段内用固定长度切小段。

</details>

下一步：到[练习 4：先找资料，再请模型回答（RAG）](../04-full-rag-pipeline/README.zh-Hans.md)，把切分、embedding、搜索和回答接起来。
