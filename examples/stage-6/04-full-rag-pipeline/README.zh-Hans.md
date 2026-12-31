<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 4：先找资料，再请模型回答（RAG）

← 回到 [C2 — 查资料、记偏好](../../../stages/06-memory-rag.zh-Hans.md#练习-4完整-rag-流水线)

**RAG（Retrieval-Augmented Generation，检索增强生成）** 会先找数据，再让模型看着数据回答。它像开卷考试：先翻到对的页，再作答。

## 📌 学习目标

- 把 **chunk → embed → retrieve → generate** 四步接起来。
- 看懂 **grounding（依据数据回答）** 与 `top_k`。
- 用假的 LLM 回复离线测完整流程。
- 分清楚“找错数据”和“看对数据却答错”两种故障。

## 🔑 核心词

| 核心词 | 白话意思 |
|---|---|
| **Retrieval** | 先找回可能有答案的段落 |
| **Generation** | 模型读段落后组成答案 |
| **Grounding** | 答案要能在提供的数据中找到依据 |
| **Top-k** | 最多拿几段数据给模型看 |

## 📚 必读与学习资源

- ★★★★★ [OpenAI Retrieval 官方指南](https://developers.openai.com/api/docs/guides/retrieval)：受管 vector store 与搜索的第一手做法。
- ★★★★★ [LlamaIndex RAG 官方教程](https://docs.llamaindex.ai/en/stable/understanding/rag/)：拆解 ingestion、index、query。
- ★★★★★ [LangChain RAG 官方教程](https://docs.langchain.com/oss/python/langchain/rag)：比较 two-step 与 agentic RAG。
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **8.4 节** 带你做一个文档问答助手。你可以从答案往回找，看看引用的段落有没有提到那条规定。

<sub>资料核查：2026-08-30 UTC。</sub>

<a id="-path-aollama本机免费"></a>
## ▶️ 本地版（Ollama、免费）

在项目最外层打开终端，先[激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3)，再输入 `cd examples/stage-6/04-full-rag-pipeline`。接着粘贴命令。

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b
python starter.py
```

模型在本机执行，API 费用是 **$0**。

先看休假那道题。`contexts retrieved` 只显示找回了几段。想知道模型看到了什么？可以在 `starter.py` 找到打印答案的那一行。在它前面加上 `print(result['contexts'])`，两行的缩进要一样。对照 `Vacation Policy` 的原文，看看回答有没有说清楚每年 15 天带薪假适用于全职员工。

<details markdown="1">
<summary>云端版（Anthropic）</summary>

这道题会问模型两个问题。估算费用时，两次的输入和输出都要算进去。

这道题默认用 `claude-haiku-4-5`。按[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)，每百万个输入 token 收 1 美元，每百万个输出 token 收 5 美元。

如果这个账号只用来练习，建议先设置较低的[每月支出上限](https://platform.claude.com/docs/en/api/rate-limits)。例如账号允许的话，可以先设为 1 美元。如果用的是共享账号，建议先和管理员确认预算，以免调整上限影响其他人。

<small>模型与费率核查 · 2026-12-29 UTC</small>

```powershell
pip install -r requirements.txt
```

根据你使用的终端选择一组。看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

**PowerShell**

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

<details markdown="1">
<summary>macOS／Linux 怎么用 Bash 设置密钥？</summary>

如果用 Mac，可以先输入 `bash` 再按 Enter，切换到 Bash。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

</details>

在同一个窗口运行练习。

```powershell
python starter_anthropic.py
```

```text
费用 = 输入 token ÷ 1,000,000 × 1
     + 输出 token ÷ 1,000,000 × 5
```

</details>

**C2 的五个选做练习要花多少钱？** 在自己的电脑上做完五道题，模型 API 费用都是 **$0**，但仍然需要下载时间、硬盘空间和电费。想试云端版，可以先选一道题，看看把文字转成向量或请模型回答花了多少钱，再决定要不要继续。

## ✅ 不连 API 的完整检查

```powershell
python test.py
python test_anthropic.py
```

测试用模拟的模型和向量确认程序把段落放进了提示词。测试不下载模型、不扣款。真实模型的回答是否符合原文，还需要另外核对。

## RAG 四步

```text
文档 → 1. chunk → 2. embed/index → 3. retrieve top-k → 4. generate
```

```python
collection = build_kb(doc)
contexts = retrieve(collection, query, top_k=2)
answer = generate(query, contexts)
```

| 步骤 | 主要设置 | 出错时会看到什么 |
|---|---|---|
| **Chunk** | size、overlap、文档结构 | 正确句子被切断 |
| **Embed / index** | embedding model、数据更新 | 新数据找不到 |
| **Retrieve** | `top_k`、filter、reranker | 拿回错段落或漏段落 |
| **Generate** | prompt、模型、输出限制 | context 对，答案仍乱猜 |

## 最小 grounding 规则

```text
只根据提供的 context 回答。
如果 context 没有答案，就清楚说不知道。
```

再试一道文档里查不到的问题，例如“公司每天几点上班？”理想的回答会说明文档没写。但模型有时会编出文档里没有的细节。正式使用时，还要核对引用、检查回答并安排人工抽查。

<details markdown="1">
<summary>常见问题与下一步</summary>

- `top_k` 太小会漏数据；太大会把噪声和 token 成本一起放大。
- 每次问题都重建 index 很浪费；数据没变时应重用持久化 collection。
- 只测“答得出来”不够，也要测“数据没有答案时会拒答”。
- 进阶可加入 query rewriting、reranker、citation 与 evaluation；先一次只改一个零件。

</details>

下一步：到[练习 5：记住一项偏好](../05-long-term-memory/README.zh-Hans.md)，把外部文档换成用户说过的事。
