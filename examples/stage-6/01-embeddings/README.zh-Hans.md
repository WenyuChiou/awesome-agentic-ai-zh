<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 练习 1：从 100 句话找出意思最接近的 5 句

← 回到 [C2 — 查资料、记偏好](../../../stages/06-memory-rag.zh-Hans.md#练习-1embeddings)

想象你把每句话放到一张大地图上。意思接近的句子会站得比较近。**Embedding（嵌入向量）**，就是每句话在这张地图上的数字坐标。

## 📌 学习目标

- 说出 **embedding**、**vector（向量）**、**cosine similarity（余弦相似度）** 是什么。
- 把 100 个句子转成向量。
- 找出最接近问题的前 `top-k` 个句子。
- 分清楚本机模型和云端 embedding 的差别。

## 🔑 先懂三个核心词

| 核心词 | 白话意思 | 程序里看到什么 |
|---|---|---|
| **Embedding** | 把文字变成一排数字，方便电脑比较意思 | `model.encode(...)` |
| **Vector** | 那一排数字 | `[0.12, -0.04, ...]` |
| **Cosine similarity** | 看两个向量的方向有多像；越接近 `1`，意思通常越近 | `sent_vecs @ q_vec` |

## 📚 必读与学习资源

- ★★★★★ [Sentence Transformers 官方文档](https://www.sbert.net/)：本机 embedding 的第一手说明与示例。
- ★★★★★ [OpenAI `text-embedding-3-small` 官方模型页](https://developers.openai.com/api/docs/models/text-embedding-3-small)：云端模型、用途与现行价格。
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **8.3 节** 说明文本怎么转换为向量。你可以对照这道题，看看两句话用词不同，意思却很接近时，程序怎么把它们找出来。

<sub>资料核查：2026-08-30 UTC。</sub>

<a id="-先直接跑-path-a本机免费"></a>
## ▶️ 先直接跑本地版（免费）

在项目最外层打开终端，先[激活 `.venv`](../../../resources/setup-guide.zh-Hans.md#stage-3)，再输入 `cd examples/stage-6/01-embeddings`。接着粘贴命令。

```powershell
pip install -r requirements.txt
python starter.py
```

第一次执行会下载 `sentence-transformers/all-MiniLM-L6-v2`。模型在你的电脑执行，API 费用是 **$0**。

看 `I love programming in Python` 下方的 5 条结果。`sim=` 后面是相似度，第一句和第五句的意思有什么不同？

<details markdown="1">
<summary>云端版（OpenAI embedding）</summary>

这道题只用 **OpenAI** 密钥。云端版沿用其他练习的文件名 `starter_anthropic.py`。程序会把 100 个示例句子和查询句发给 OpenAI。

`text-embedding-3-small` 的费用按输入 token 计算：

```text
费用 = 输入 token 数 ÷ 1,000,000 × 每百万 token 价格
```

运行前可以到官方模型页确认单价。

```powershell
pip install -r requirements.txt
```

根据你使用的终端选择一组。看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

**PowerShell**

```powershell
$env:OPENAI_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'OpenAI API key' -AsSecureString)).Password
```

<details markdown="1">
<summary>macOS／Linux 怎么用 Bash 设置密钥？</summary>

如果用 Mac，可以先输入 `bash` 再按 Enter，切换到 Bash。

```bash
read -r -s -p 'OpenAI API key: ' OPENAI_API_KEY && export OPENAI_API_KEY
```

</details>

在同一个窗口运行练习。

```powershell
python starter_anthropic.py
```

对照两份结果的前 5 句，哪些句子的排名变了？想了解其他选择，可以看 [Anthropic 官方 embedding 指南](https://platform.claude.com/docs/en/build-with-claude/embeddings)里的 Voyage AI 示例。

</details>

**C2 的五个选做练习要花多少钱？** 在自己的电脑上做完五道题，模型 API 费用都是 **$0**，但仍然需要下载时间、硬盘空间和电费。想试云端版，可以先选一道题，看看把文字转成向量或请模型回答花了多少钱，再决定要不要继续。

## ✅ 不下载模型也能验证

```powershell
python test.py
python test_anthropic.py
```

测试使用假的向量与假的 API 回复，所以不会连外、不会扣款。

## 程序只做三件事

```python
sent_vecs = model.encode(sentences, normalize_embeddings=True)
q_vec = model.encode([query], normalize_embeddings=True)[0]
sims = sent_vecs @ q_vec
top_idx = np.argsort(-sims)[:top_k]
```

1. 把句子和问题都变成向量。
2. 比较向量方向。
3. 把分数最高的 `top-k` 笔放到前面。

把每个非零向量想成一支箭。保持方向不变，把每支箭的长度都调成 1，这一步叫 **L2 归一化（Normalize）**。这时，两支箭的点积（dot product）就等于余弦相似度（cosine similarity）。

<details markdown="1">
<summary>常见问题与下一步</summary>

- **不同模型的向量不能混用**：它们像两张不同的地图，坐标不能直接比较。
- **查询太短**：只有一两个字时，意思不够清楚，搜索结果容易飘。
- **`top_k` 不是越大越好**：拿太多内容会把噪声一起带回来。
- 想比较模型时，可看 [MTEB](https://huggingface.co/spaces/mteb/leaderboard)，但要用自己的语言与数据再测一次。

</details>

下一步：做[练习 2：存进向量数据库，按意思找](../02-vector-db/README.zh-Hans.md)，不必每次从头比较全部句子。
