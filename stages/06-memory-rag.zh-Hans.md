# C2 — 查资料、记偏好

> [繁體中文](./06-memory-rag.md) | **简体中文** | [English](./06-memory-rag.en.md)

<a id="stage-6--查资料记偏好"></a>

> [← C1 工具与循环](03-tool-use-and-hello-agent.zh-Hans.md) · **路线 C · 自己做 Agent** · [下一站：C3 排流程](04-agent-frameworks.zh-Hans.md)

<!-- freshness: canonical=stages/06-memory-rag.md; verified_on=2026-12-16; scope=rag,retrieval,embeddings,vector-stores,memory,evaluation,project-status; max_age_days=90 -->

<a id="stage-6--rag-与-memory先找数据再记住重要的事"></a>

在 C1，气温有工具可以查。要是答案写在几百份文档里，怎么找到要看的那一段？拿虚构的星光馆来试试。你问“星光馆周二几点开？”

助手先找到星光馆的公告“周一休馆，周二至周日上午 9 点开馆”，再回答“周二上午 9 点。出处是星光馆的开馆公告。”

先找资料，再根据资料回答，叫做**检索增强生成**，英文是 **Retrieval-Augmented Generation（RAG）**。

你又说“下次也请先说时间，再列出处”。经你同意，助手可以存下这个偏好，下次再读取。这就是**记忆（Memory）**。开馆时间可能会改，下次还是要查公告。

<a id="agent-需要的两种-context-能力"></a>
<a id="-context-engineering-是什么先定位"></a>
<a id="在五层-stack-里的位置"></a>
<a id="本-stage-处理-4-个-sub-problem-中的-2-个lance-martin-2025-框架"></a>
<a id="四个常被混淆的概念"></a>
<a id="rag-vs-long-context-vs-fine-tuning--何时用什么"></a>
<a id="-进入条件"></a>
<a id="-必读材料"></a>
<a id="-单元指引渐进式流程"></a>
<a id="-进阶-rag-技巧跑完基础-rag-之后再看"></a>
<a id="-adaptive--agentic-rag--self-rag--crag--adaptive-rag2024-主轴"></a>

## 📌 学习目标

1. 分清楚哪些事要重新查，哪些事可以记住。
2. 把长文档分成小段，找出能回答问题的那一段。
3. 对照原文，检查答案有没有根据。
4. 用同一组问题比较两种找法。

## 🧩 先认识七个核心术语

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col" width="128" align="center" nowrap="nowrap">先处理什么</th><th scope="col" width="232" nowrap="nowrap">核心词</th><th scope="col" nowrap="nowrap">用通俗的话说</th><th scope="col" nowrap="nowrap">本章用法与注意事项</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">怎么回答</th><td><strong>Retrieval（检索）</strong></td><td>从大量文档中找出可能有答案的段落。</td><td>找到星光馆的开馆公告。</td></tr>
<tr><td><strong>Retrieval-Augmented Generation（RAG）</strong></td><td>把找到的段落交给模型，请它依据原文回答。</td><td>依公告回答“周二上午 9 点”。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">怎么找</th><td><strong>Embedding（嵌入向量）</strong></td><td>用一串数字表示一段话的意思。</td><td>“几点开”和“开馆时间”用词不同，意思却相近。</td></tr>
<tr><td><strong>Vector Store／Vector Database</strong></td><td>向量数据库会保存这些数字，方便比对意思。</td><td>用问题去找意思接近的段落。</td></tr>
<tr><td><strong>Chunk（文字片段）</strong></td><td>从长文档切出的一小段文本。这个动作叫切分（Chunking）。</td><td>让馆名和开馆时间留在同一段。</td></tr>
<tr><td><strong>Reranking（重新排序）</strong></td><td>把找回来的段落再评分一次。</td><td>问几点开，就把开馆公告排在交通信息前面。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">留下什么</th><td><strong>Memory（记忆）</strong></td><td>存下以后还需要的事，用到时再读回来。</td><td>记住你喜欢的回答顺序。别把整段对话都存下来。</td></tr>
</tbody>
</table>
</div>

![分成三块。知识库先把公告读进来、切小段再存好。RAG 遇到问题就找段落、排顺序、附上出处。Memory 经你同意才记下偏好，下次用得上。](../resources/diagrams/rag-memory-map.zh-Hans.png)

假设星光馆改了开馆时间。左上方的知识库要更新，右上方的 RAG 才查得到新公告。下方的 Memory 照样记得“先说时间，再列出处”。

### 一张表先选对方法

<div class="reader-table-picker" align="center" markdown="1">

| 手边有什么 | 怎么做 | 什么时候用 |
|:---|:---|:---|
| 一份公告 | 直接贴给助手 | 这次用完就好。要一次读完很长的文档，模型得能容纳这么多文字（**长上下文，Long context**）。 |
| 几百份景点介绍 | 先找再答（**RAG**） | 每次问的景点不同。 |
| 下次还要用的偏好 | 经同意再记（**Memory**） | 你希望每次都先看到时间。 |
| 许多示范答案 | [微调模型（**Fine-tuning**）](../resources/model-training-guide.zh-Hans.md) | 要用示例训练模型，让它学会固定的答法。开馆时间仍要另查。 |

</div>

## 🚪 进入条件与阅读路径

先做完 [C1](03-tool-use-and-hello-agent.zh-Hans.md) 练习 1–3。

- **先练习查资料。** 从[练习 1](#stage6-practice) 做到第 4 题，看答案跟原文对不对得上。
- **再换你试。** 到[星光馆小项目](#stage6-museum)查开馆时间和票价，做完再[自我检查](#stage6-check)。想让助手记住偏好，再做[练习 5](#stage6-memory)。

<details markdown="1">
<summary>时间、环境、费用与资料安全</summary>

- 建议分 5–6 次做，每次 1–2 小时。
- 用 C1 建好的 `.venv`。每次做一题，安装步骤见该题的说明文档。
- 五题的本地版都不收取模型调用费。第一次运行要从 Hugging Face 下载模型，会用到网络和硬盘空间。连不上时，先跑该题说明里的离线测试，或把环境变量 `HF_ENDPOINT` 设成你信任的镜像站再试。
- 云端版第 1 题用 OpenAI，第 4、5 题用 Claude，按用量计费。第 2、3 题的选用版仍在本地。
- 只用获准的测试数据。别把密码、访问凭证、医疗数据或未经授权的公司文档发送到外部服务。
- 云端密钥放在环境变量里，别写进程序或提交到 Git。

</details>

## 📚 必修阅读

先读第 1 篇。后面三篇配合练习读。

1. [LangChain Retrieval](https://docs.langchain.com/oss/python/deepagents/retrieval) — 先看一份文档怎么分段、保存，再被找回来。
2. [LlamaIndex concepts](https://developers.llamaindex.ai/python/framework/getting_started/concepts/) — 做练习 1 时，看看怎么先整理文档，让下次提问时能更快找到答案。
3. [Chroma getting started](https://docs.trychroma.com/docs/overview/getting-started) — 做练习 2 时，跟着示例存一段文本，再把它找回来。
4. [LangGraph Agentic RAG](https://docs.langchain.com/oss/python/langgraph/agentic-rag) — 做完练习 4，再看助手怎么决定要不要查资料。

<a id="-动手练习基础示例性练习"></a>

## 🛠 动手练习

在项目文件夹打开终端，也就是看得到 `README.md` 和 `examples` 的那一层。先[激活 C1 建好的 `.venv`](../resources/setup-guide.zh-Hans.md#stage-3)。

一次做一题，整段复制就能运行本地版。每种系统都一样，最后一行会回到项目文件夹。第一次安装要下载很大的 PyTorch，建议连 Wi-Fi。

**先用示例数据。** 练习 4、5 要先照该题说明启动 Ollama，下载 `qwen2.5:3b`。没装好就把 `starter.py` 换成离线测试 `test.py`。

<a id="stage6-practice"></a>

<a id="练习-1embeddings"></a>
<a id="练习-1把两句话变成-embedding"></a>

### 练习 1：从 100 句话找出意思最接近的 5 句

**先找意思相近的句子。** 程序把 100 句话转成数字，再用“I love programming in Python”找出最相近的 5 句。每行的相似度（**similarity**，屏幕上写成 `sim`）越高，表示模型认为两句越像。

第一次会下载模型，连不上看上面的环境说明。本地版免密钥。

```bash
cd examples/stage-6/01-embeddings
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

排第一的句子跟 Python 或编程有关吗？[云端版示例](../examples/stage-6/01-embeddings/README.zh-Hans.md)改用 OpenAI，费用按输入的文本单位（token）数量计算。

<a id="练习-2vector-db"></a>

<a id="练习-2把-embedding-放进-vector-database"></a>
### 练习 2：存进向量数据库，按意思找

**换个找法，结果一样吗？** 程序会把 8 篇短文存进向量数据库 Chroma。看到 `Indexed 8 docs` 后，比较两份清单。一份按意思找，一份按关键词找。

```bash
cd examples/stage-6/02-vector-db
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

问题里有 `coffee`。哪一篇两份清单都有？顺序一样吗？[练习 2 说明](../examples/stage-6/02-vector-db/README.zh-Hans.md)的两种做法都在本地运行，不用付费。请勿放入个人信息。

<a id="练习-3chunking-对照"></a>

<a id="练习-3比较三种-chunking-方法"></a>
### 练习 3：同一份文档，三种切法

**如果文档很长呢？** 程序把同一份旅游指南按固定字数、段落、标题各切一次，再问相同的 5 个问题。

```bash
cd examples/stage-6/03-chunking-comparison
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

每题会显示排名第一的片段开头。选一题，对照原文，看哪种切法保留了完整答案。[练习 3 说明](../examples/stage-6/03-chunking-comparison/README.zh-Hans.md)的两种做法都在本地运行，不用付费。

<a id="练习-4完整-rag-流水线"></a>

<a id="练习-4串起完整-rag"></a>
### 练习 4：先找资料，再请模型回答（RAG）

先用示例里的新人手册练习，稍后再换回星光馆公告。程序会列出 3 题各找到几段，以及模型的回答。

```bash
cd examples/stage-6/04-full-rag-pipeline
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

打开 `starter.py`，找到 `15 days`。模型回答的休假天数跟原文一样吗？[练习 4 说明](../examples/stage-6/04-full-rag-pipeline/README.zh-Hans.md)列出本地版的准备步骤。选用 Claude 会按用量计费。

<a id="stage6-memory"></a>

<a id="练习-5long-term-memory"></a>

### 练习 5：记住一项偏好

**成果：** 把一项偏好存进 `.stage06-memory`，在同一次运行中读回来。想试试重开程序后还在不在，看[练习 5 说明](../examples/stage-6/05-long-term-memory/README.zh-Hans.md)。

```bash
cd examples/stage-6/05-long-term-memory
python -m pip install -r requirements.txt
python starter.py
cd ../../..
```

示例**没先问你**，就存下 `I live in Taipei and I prefer Python over JavaScript.`（住在台北、喜欢 Python）。自己做时要先问再存。看 `recalled` 那行有没有它。用 Claude 会按量计费。

<a id="stage6-museum"></a>
<a id="推荐小项目会查资料也会记偏好的助理"></a>

## 🎒 推荐小项目：会查资料、也会记偏好的助理

准备 3–5 份获准使用的小文档，其中一份是星光馆的开馆公告，先别放票价。

**不用从零开始。** 复制练习 4 的 `starter.py`，把 `KB_DOC` 换成你的公告，每份前面加一行 `## 公告名称`。再把问题换成下面两题。文件最后 `# === 自我驗證 ===` 那几行请先删掉。公告写中文的话，`EMBED_MODEL` 建议换成 `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`，会再下载一个模型。

1. 先按意思找。问“星光馆周二几点开？”，在 `generate()` 的提示里加一句，请助手列出公告名称和原句。
2. 问“票价多少？”公告没写，就该答“查不到票价”。保留两题的回答和出处，C4 会用到。
3. 改用关键词找。把 `rag()` 里 `contexts =` 那一行换成 `contexts = keyword_retrieve(doc, query, top_k)`，重问这两题。中文要用空格隔开关键词，例如“星光馆 开馆”。哪次找到公告？有没有乱猜？

**选做记忆功能。** 让助手问“下次也先告诉你时间，再列出处，好吗？”用户同意后再保存。请自己加上查看、修改、删除的功能。重开程序，确认偏好还在。删除后再重开，确认它不见了。

<a id="-rag-基础流水线"></a>
## 🌐 RAG 怎么从文档找到答案？

<details markdown="1">
<summary>资料怎么进去，答案怎么出来</summary>

**先整理数据。** 把文档切成小段，每段留下出处。遇到“周二开馆”这种看不出是哪个景点的句子，可以先补上馆名。

**问题来了，再找答案。** 可以先换个问法，把不同找法的结果合起来，再把最有用的段落排前面。最后用原文当证据，回答时附上来源。

- **2-step RAG** 每题都先查再答。先用这个做法，比较容易看出哪一步出了错。
- **Agentic RAG** 让助手决定要不要查，或换个问法再查一次。
- **Hybrid RAG** 把固定步骤和助手的判断接起来。例如先查公告，数据不足才由助手决定是否再查。
- **Hybrid Search（混合搜索）** 只管怎么找。它把按字词找和按意思找的结果合起来。

![上排先做一次，把公告读入、切段、转成数字，再连同出处存好。下排每次提问都走，先找相关段落，照原文回答，再附上出处。虚线框的三步可以晚点再加。](../resources/diagrams/rag-pipeline-overview.zh-Hans.png)

先看上排，公告怎么存进去？再看下排，问题怎么找回原文？回到章首的星光馆公告，圈出写着开馆时间的那一句。虚线框可以留到下次再看。

<div class="reader-table-picker" align="center" markdown="1">

| 步骤 | 要做什么 | 以星光馆为例 |
|:---|:---|:---|
| Load | 读入文档 | 打开景点指南 |
| Split（也叫 Chunking） | 切成段落 | 把开馆公告切出来 |
| Embed | 把文本转成数字 | 让用词不同的问题也有机会找到公告 |
| Store | 一起保存内容、数字与出处 | 留下馆名和公告名称 |
| Retrieve | 找相关段落 | 找到公告和交通信息 |
| Rerank（可选） | 重新排序 | 让开馆公告排在前面 |
| Generate | 请模型依原文回答 | 周二上午 9 点 |
| Cite／Evaluate | 标出来源并核对 | 回到公告检查星期和时间 |

</div>

负责找资料的部分叫做**检索器（Retriever）**。它可以查向量数据库（vector database），也可以搜索网站。想找特定馆名，可以用 **Best Matching 25（BM25）** 按关键词排序。查表格里的时间，可以用**结构化查询语言**，英文是 **Structured Query Language（SQL）**。

</details>

<a id="-rag-进阶技巧概览--2025-2026-年的三大主线-"></a>
<a id="-contextual-retrieval--anthropic-的-prompt-caching-解决方案"></a>
<a id="-hybrid-search--reranking--production-rag-的两个常见强化组件"></a>
<a id="-常用-memory--rag-工具推荐按用途分类"></a>
<a id="query-transformations--hyde--multi-query--rag-fusion"></a>
<a id="-raptor--阶层式递归检索iclr-2024"></a>
<a id="-dspy--不写-prompt用程序自动优化path-3-范式"></a>
<a id="stage-6--上下文管理context-engineeringrag-与-memory"></a>
<a id="先把名词切开retrieval--rag--vector-store--memory-不是同一件事"></a>
<a id="-5-个可上生产的-memory-layer按-use-case-选"></a>
<a id="2024-2026-最新-memory-作品--三大主线"></a>
<a id="进阶generative-agents--三重评分加权经典案例"></a>
<a id="-进阶-reasoning--reflection--2024-2026-年思潮--覆盖两种路径"></a>
<a id="path-1-prompt-based-reflection--reasoning传统做法"></a>
<a id="path-2-trained-in-reasoning--reflection2024-2026-年重大转变"></a>
<a id="两条路径如何选择"></a>
<a id="-精选-projects模板--规范--示例合集"></a>
<a id="进阶coala-framework--agent-memory-的-4-层分类法"></a>

## 🧭 想深入？把 RAG 与 Memory 分开学

遇到了哪种情况？

### [进阶 RAG：先找出哪一步坏了，再加新技巧](../resources/advanced-rag.zh-Hans.md)

**明明有公告，却答不出来？** 先看有没有找到公告。找到了却排得太后面，再检查排序。答案散在几份文档里时，再学怎么一起查。

### [Agent Memory：只记值得记、允许记、能删掉的事](../resources/agent-memory.zh-Hans.md)

**换个对话就忘了？** 先想想你希望助手记住什么。记住“我喜欢简短的回答”这项偏好，属于**语义记忆（Semantic Memory）**。记住“我上次查过星光馆”这件事，属于**情节记忆（Episodic Memory）**。第三种是记住怎么做，叫作**程序性记忆（Procedural Memory）**。比如，先找公告，再核对时间。

接着学怎么更新、删除记忆，让过期的数据失效，并把不同人的数据分开。

## 🎯 精选项目与学习资源

照练习 2 的做法，在 **Chroma** 新建一组数据，存入章首公告。问“星光馆周二几点开？”哪一句能证明是 9 点？若答案排得太靠后，看看 [Hugging Face 的重新排序示例](https://huggingface.co/learn/cookbook/en/advanced_rag)。

- 有明确的馆名，可以用 **Best Matching 25（BM25）**。它按关键词的匹配程度，把可能相关的文档排在前面。
- 时间存在表格里？用**结构化查询语言**，也就是 **Structured Query Language（SQL）** 查出星光馆周二的开馆时间。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精选项目与学习资源">
<table align="center">
  <thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">文档问答</th><td><div data-field="entry"><strong><a href="https://github.com/run-llama/llama_index">LlamaIndex</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 第一次做文档问答</div><div data-field="learn"><strong>能学什么：</strong> 整理文档、找段落、用原文回答</div></td><td><div data-field="status"><strong>状态／限制：</strong> MIT，先跑官方示例再加包</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/deepset-ai/haystack">Haystack</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 想比较不同找法</div><div data-field="learn"><strong>能学什么：</strong> 替换其中一步，让问题走不同路线</div></td><td><div data-field="status"><strong>状态／限制：</strong> Apache-2.0，先用一套框架就好</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/infiniflow/ragflow">RAGFlow</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 想看完整的网页应用</div><div data-field="learn"><strong>能学什么：</strong> 看文档怎么导入、搜索、显示</div></td><td><div data-field="status"><strong>状态／限制：</strong> Apache-2.0，部署比教学示例复杂</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">向量搜索</th><td><div data-field="entry"><strong><a href="https://github.com/chroma-core/chroma">Chroma</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 第一次在本地按意思搜索</div><div data-field="learn"><strong>能学什么：</strong> 创建一组数据，存入文本再查回来</div></td><td><div data-field="status"><strong>状态／限制：</strong> Apache-2.0，上线前还要调整设置</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/qdrant/qdrant">Qdrant</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 需要自建或托管服务</div><div data-field="learn"><strong>能学什么：</strong> 合并关键词和意思相近的结果</div></td><td><div data-field="status"><strong>状态／限制：</strong> Apache-2.0，要规划服务与备份</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/weaviate/weaviate">Weaviate</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 想先定好数据字段</div><div data-field="learn"><strong>能学什么：</strong> 把 BM25 和向量搜索接起来</div></td><td><div data-field="status"><strong>状态／限制：</strong> wl/ 目录另需企业授权，其余采用 BSD-3-Clause。先用少量数据试</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/pgvector/pgvector">pgvector</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 已经用 PostgreSQL</div><div data-field="learn"><strong>能学什么：</strong> 在同一个数据库用 SQL 查表格和向量</div></td><td><div data-field="status"><strong>状态／限制：</strong> PostgreSQL 扩展，仍要调整索引和查找方式</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">评测与完整产品</th><td><div data-field="entry"><strong><a href="https://github.com/vibrantlabsai/ragas">Ragas</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 想反复检查回答质量</div><div data-field="learn"><strong>能学什么：</strong> 用同一组问题比较两次结果</div></td><td><div data-field="status"><strong>状态／限制：</strong> Apache-2.0，评分方式要由人确认</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/onyx-dot-app/onyx">Onyx</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="audience"><strong>适合谁：</strong> 想了解完整的助手怎么运作</div><div data-field="learn"><strong>能学什么：</strong> 从导入文档、查资料一路看到对话与管理</div></td><td><div data-field="status"><strong>状态／限制：</strong> 适合看架构，第一次练习先用小示例</div></td></tr>
  </tbody>
</table>
</div>

<small>资料和项目状态核查于 2026-12-16 UTC。</small>

<a id="stage6-check"></a>

<a id="-进入-stage-7-前的自我检查"></a>
## ✅ 进 C3 前的自我检查

- [ ] 我能说出找公告、依公告回答和记住偏好有什么不同。
- [ ] 我能解释为什么要分段，以及怎么用数字找出意思相近的段落。
- [ ] 我会对照原文检查时间，也会测试公告没写票价时助手怎么答。
- [ ] 我用同一组问题比较过两种找法。
- [ ] 做了记忆功能的话，只存获准的数据，用户也能查看、修改和删除。

想请助手写一篇旅游简介，哪一步先做？谁来决定能不能发布？到 [C3 — 排流程](04-agent-frameworks.zh-Hans.md)把步骤画出来。

把开馆时间、票价两题和记录留着，C4 会拿来出考卷。
