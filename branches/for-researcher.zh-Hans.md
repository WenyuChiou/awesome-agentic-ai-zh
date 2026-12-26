# 研究人员延伸路线（For Researchers）

> [繁體中文](./for-researcher.md) | **简体中文** | [English](./for-researcher.en.md)

[← 回到主路线](../README.zh-Hans.md)

<!-- freshness: canonical=branches/for-researcher.md; verified_on=2026-12-16; scope=research-tools,citations,privacy,reproducibility,project-status; max_age_days=90 -->

<a id="使用场景研究阶段-ai-怎么帮"></a>

## 📌 这条路帮你做什么

**这句话，能写进文献综述吗？**

明天要交文献综述。AI 找来两篇论文，还写了一句话。

> ⚠️ 待核对的草稿“AI 的回答正确率只有 51.5%。”

两篇论文都找得到，数字也抄对了。可是，作者算的真是“答对几题”吗？

[找文献](#research-question) · [做阅读笔记](#research-notes) · [核对一句话](#research-check)

![五步：找论文、查书目、做笔记、对原文、写段落。找不到论文就先标“待查”。原文不支持这句话，就改写或删掉。](../resources/diagrams/research-citation.zh-Hans.png)

**第 4 步“对原文”**，先圈出 51.5%，再看作者数的是“题目”还是“句子”。

<a id="choose-your-route"></a>
### 接下来走哪一条？

先做[第一个练习](#first-exercise)，查出 51.5% 在算什么。想再往下学，照你要做的事挑一条。

<div class="reader-table-picker" align="center" markdown="1">

| 你想做的事 | 走哪一条 | 从这里开始 |
|:---|:---|:---|
| 找论文、做笔记 | **路线 A** | [A1 交代事情](./for-everyday-users.zh-Hans.md#reminder-practice) |
| 整理资料文件、改分析程序 | **路线 B** | [B1 改一行，再还原](../tracks/cli/A1-cli-intro.zh-Hans.md) |
| 对几百篇论文提问 | **路线 C** | [C1 工具与循环](../stages/03-tool-use-and-hello-agent.zh-Hans.md)，再到 [C2](../stages/06-memory-rag.zh-Hans.md) |

</div>

第一次用 AI 助手？先读[共用基础 Stage 0–3](../README.zh-Hans.md#共用基础stage-03)，约一周。

## 🎯 学习目标

1. 用浏览器找到两篇论文，核对标题、作者和年份。
2. 各做一张笔记，记下方法、结果和原文位置。
3. 查清楚 51.5% 的意思，写一段有出处的文献综述。
4. 从两篇研究的差异，提出一句能验证的研究问题。

## 🧩 八个核心词

- **Source（来源）**：用来查证的原始材料，如 paper、数据集或研究记录。
- **Claim（主张）**：可检查的说法，例如“方法 A 在数据集 B 上更好”。
- **Citation（引用）**：带你回到来源位置的路标，不保证来源真的支持主张。
- **Source Verification（来源核对）**：打开原文，检查内容、范围与限制是否和答案一致。
- **Literature RAG（文献 RAG）**：先从获准使用的文献找片段，再交给模型回答。
- **Reproducibility（可重复性）**：别人拿到同样的数据、步骤和设置，能重新跑出差不多的结果。
- **Private Data（私人资料）**：不能任意公开或上传的内容，如受试者数据、病历、未公开手稿和公司机密。
- **Human Review（人工审查）**：由人检查文字、引用、代码和表格，也由人负责。AI 不能替你签名。

<a id="research-question"></a>

## 🔎 从兴趣找到研究问题

### 1. 找两篇做法不同的论文

先打开下表两篇免费论文。找找看，谁负责核对引用？

| 论文 | 怎么查引用？ |
|---|---|
| [Liu](https://aclanthology.org/2023.findings-emnlp.467/) | §2.3–2.4 由人逐句核对。§4.2 报告四个搜索引擎的结果。 |
| [Gao](https://aclanthology.org/2023.emnlp-main.398/) | [§3.3](https://aclanthology.org/2023.emnlp-main.398.pdf#page=4) 用模型比对句子和引用段落，判断证据是否足够。 |

### 2. 查书目，确认找对了论文

**DOI（数字对象标识符）** 是论文的固定编号。没有 DOI，可以用标题和作者查**书目**。

打开 [Crossref](https://api.crossref.org/works/10.18653/v1/2023.findings-emnlp.467)，对照上表的 Liu 论文。找 `title` 核对标题。看 `author` 第一条，名（`given`）是 Nelson，姓（`family`）是 Liu。出版年份在 `published` 的 `date-parts` 里，是 2023。

<a id="research-notes"></a>

### 3. 做两张能回查的笔记

读完摘要，再找方法和结果。只有摘要时，无法核对的细节先记“待查”。

**Skill（技能）** 是一套步骤。助手支持时，可以试试 [AI Research Skills 与 Zotero Skills](../resources/mcp-skills-catalog.zh-Hans.md#13-研究工作流-skills学术--paper--文献) 的 `paper-summarize`。一般聊天工具也能用下方提示词。

**查不到？** 用 `zotero-skills` 查本地文献，得先打开 Zotero 并启用本地访问。试找一篇存过的论文。

先看授权和工具条款，只粘贴能分享的段落。未公开的资料只留在获准的环境。

```text
只读我提供的段落。
Liu 和 Gao 的论文
请各做一张笔记。
作者想知道什么？
谁来检查？怎么判断？
结果和限制是什么？
说明每个数字的意思，
附上小节或表格编号。
缺资料就写“待查”。
```

把笔记并排，或用 `literature-triage-matrix` 做比较表。每个结果都要能回到原文。

<a id="first-exercise"></a>
<a id="research-check"></a>

### 4. 对原文，找出草稿错在哪里

打开 [Liu 等人的论文 §4.2](https://aclanthology.org/2023.findings-emnlp.467.pdf#page=7)，搜索 `51.5%`。作者在数“答对的题目”，还是“有充分证据的陈述”？

**看的是每一句话有没有根据。** 一份回答中可能有十句话，每句都要分开查。

用 Google Antigravity 的 [Citation Checker](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/) 时，请把**草稿、书目和原文**一起交给它。只给书目，工具无法判断你用对了数字没有。

<details markdown="1">
<summary>选读：自己找文献、请助手核对草稿</summary>

想自己找？用 [Undermind](https://www.undermind.ai/) 或能搜索的 AI 助手，试试这段。

```text
找两篇研究，看看
AI 的说法有没有
引用资料支持。
一篇请人查，
另一篇用模型查。
列出标题、作者、年份、
原文链接和入选理由。
缺哪一种也请注明。
```

在 [Science 专区](https://antigravity.google/use-cases/science/)安装 **Scientific Literature** 插件。拿到标题或 DOI 后，请 **Paper Finder** 找公开全文。

查引用时，附上可以分享的原文与书目，再粘贴这段。

```text
草稿“AI 的回答正确率
只有 51.5%。”
（Liu 等人，2023）
先核对书目，再读原文。
哪一节提到这个数字？
作者在算什么？
草稿哪几个字需要改？
读不到就写“待查”。
```

<small>Google Antigravity 的 Scientific Literature 安装与使用说明核对 · 2026-12-14 UTC</small>

</details>

### 5. 把两篇写成一段

**文献综述示范**

> Liu 等人（2023）请人逐句检查四个生成式搜索引擎的回答。平均有 51.5% 的陈述得到引用资料的完整支持。Gao 等人（2023）则用模型比对句子与引用段落。

这个百分比只描述第一篇研究测试的四个系统。它无法说明今天的 AI 能答对几题。

<a id="想让-ai-帮你整理"></a>

### 接下来，你还想知道什么？

两篇研究的做法不同，刚好能带出一个**研究问题**。下面是可以试的设计，还没有实验结果。

> 拿同样的 10 句话和相同的引用资料，让人和模型分开判断证据是否充分。有几句判断一致？哪些句子有分歧？

先查是否有人做过。需要协助时，用 `gap-to-topic` 整理还没解答的问题，再用 `research-design-helper` 设计比较方式。

<a id="文献-rag--qa"></a><a id="-第一个练习核对一篇-paper-的三个答案"></a>
## 🛠 再练一次：核对一篇 paper 的三个答案

想复习“51.5% 在算什么”，可以[回看两篇研究](#research-question)。这次换一篇论文。助手答了三题，你能替每个回答找到原文吗？

上传前先确认**许可或版权**与**工具条款**都允许。论文公开可读，不代表可以交给另一个服务。

这次用 [Attention Is All You Need](https://arxiv.org/abs/1706.03762)。把论文加到工具后，粘贴这段。

```text
只根据这篇论文回答。
每题附上引用和原句。
没根据就写“未支持”。
请分清原文和你的推测。

1. 作者想解决什么问题？
2. 方法有哪些主要部分？
3. 哪些实验支持结果？
   作者提到哪些限制？
```

点开引用，对照数字、数据集和适用范围。第三题要分开查。实验结果在哪里？作者真的提过助手列出的限制吗？原文没说的部分，标为**未支持**。

<a id="层级建议"></a>
## 📚 先选一个入口
<div class="reader-route-table" role="region" tabindex="0" aria-label="研究入口比较">
<table align="center">
<thead>
<tr>
<th scope="col" align="left">你想做什么</th>
<th scope="col" align="left" width="340">先用什么</th>
<th scope="col" align="left">为什么</th>
<th scope="col" align="left">推荐度</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">用浏览器问一篇 paper</td>
<td align="left"><a href="https://notebooklm.google.com/">Gemini Notebook</a>（原 NotebookLM）</td>
<td align="left">上传来源后可从 citation 回到原文</td>
<td align="left">⭐⭐⭐⭐⭐</td>
</tr>
<tr>
<td align="left">整理自己的文献库</td>
<td align="left"><a href="https://www.zotero.org/">Zotero</a></td>
<td align="left">先整理 PDF、作者、年份和笔记</td>
<td align="left">⭐⭐⭐⭐⭐</td>
</tr>
<tr>
<td align="left">用 Python 做可重跑的文献 RAG</td>
<td align="left"><a href="https://github.com/Future-House/paper-qa">PaperQA2</a></td>
<td align="left">以科学文献和引用为中心</td>
<td align="left">⭐⭐⭐⭐⭐</td>
</tr>
</tbody>
</table>
</div>

引用只是查证的入口。点回原文，确认它真的支持答案。

<a id="必修阅读"></a>
## 📖 必读材料

上传文件前，建议先读前两份。

1. [Gemini Notebook citation 说明](https://support.google.com/gemininotebook/answer/16179559)：点 citation 回到原文并读完整上下文。
2. [Gemini Notebook 隐私与使用条款](https://support.google.com/gemininotebook/answer/17004255)：上传前了解数据怎样被处理。
3. [Zotero 快速入门](https://www.zotero.org/support/quick_start_guide)：整理作者、年份、PDF 和笔记。
4. [PaperQA2 README](https://github.com/Future-House/paper-qa)：了解文献 RAG 如何把回答连回文献。
5. [DVC 常用流程](https://doc.dvc.org/command-reference)：用 Git 管理数据版本和可重跑 pipeline。
6. [Zenodo 快速入门](https://help.zenodo.org/docs/get-started/quickstart/)：将可公开的数据、代码或材料保存成可引用版本。

<a id="精选-projects"></a><a id="大纲与写作"></a><a id="文献管理集成"></a>
## ⭐ 精选研究工具与项目
<small>工具名称、授权与 repository 状态于 2026-12-16 UTC 依据官方页面与 GitHub API 核查。推荐度是编辑评分，不是 GitHub stars。</small>

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="资源表（分类、用途与限制）">
<table align="center"><thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
<tbody><tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">开始与整理</th><td><div data-field="entry"><strong><a href="https://notebooklm.google.com/">Gemini Notebook（原 NotebookLM）</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">用来源问答并回到 citation</div></td><td><div data-field="status">正式可用；云服务</div><div data-field="limits">引用仍要逐条核对；私人数据先看政策</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://www.zotero.org/">Zotero</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">管理 PDF、metadata、笔记与引用</div></td><td><div data-field="status">正式可用；桌面／Web</div><div data-field="limits">解决来源管理，不替你判断研究质量</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/Future-House/paper-qa">paper-qa</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">用 Python 建立 citation-grounded literature RAG</div></td><td><div data-field="status">活跃；Apache-2.0</div><div data-field="limits">需设置模型与文献来源，质量仍要自行评测</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">探索与写作</th><td><div data-field="entry"><strong><a href="https://github.com/assafelovic/gpt-researcher">gpt-researcher</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">多来源搜索与 research brief</div></td><td><div data-field="status">活跃；Apache-2.0</div><div data-field="limits">适合找候选来源；引用仍要自己核对</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/stanford-oval/storm">storm</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">整理多种观点，再写大纲与长文</div></td><td><div data-field="status">可用；MIT；更新较慢</div><div data-field="limits">使用前确认依赖与数据来源仍兼容</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/kaixindelele/ChatPaper">ChatPaper</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">中文 paper 摘要、翻译与写作辅助</div></td><td><div data-field="status">可用；自定义许可 MITNC-1.0</div><div data-field="limits">不授权给 Anthropic；先读条款（2026-12-23 核查）</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/MuiseDestiny/zotero-gpt">zotero-gpt</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">在 Zotero 中与文献互动</div></td><td><div data-field="status">可用；AGPL-3.0</div><div data-field="limits">插件与模型设置要另外维护</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="5" align="center" valign="middle" width="80">可重复与证据</th><td><div data-field="entry"><strong><a href="https://github.com/asreview/asreview">asreview</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">用 active learning 辅助系统性回顾筛选文献</div></td><td><div data-field="status">活跃；Apache-2.0</div><div data-field="limits">排序能省时间；纳入／排除理由仍需人工筛选并记录</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/treeverse/dvc">dvc</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">保存数据版本、模型和可重跑 pipeline</div></td><td><div data-field="status">活跃；Apache-2.0</div><div data-field="limits">需要 Git 与数据存储位置；版本不证明结论正确</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/mlflow/mlflow">mlflow</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">记录每次 run 的参数、指标、数据和产物</div></td><td><div data-field="status">活跃；Apache-2.0</div><div data-field="limits">有记录不等于实验有效；不要把密钥或受试者数据写入 tracking</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://zenodo.org/">Zenodo</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">保存并发布数据、代码和研究材料，取得 DOI</div></td><td><div data-field="status">正式可用；云服务</div><div data-field="limits">metadata 会公开；私人资料按机构规则去标识或使用已批准的环境</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/jupyterhub/repo2docker">repo2docker</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">从 repository 设置重建可运行研究环境</div></td><td><div data-field="status">活跃；BSD-3-Clause</div><div data-field="limits">container 能保存环境；仍需另存数据、硬件需求与外部服务</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">研究自动化</th><td><div data-field="entry"><strong><a href="https://github.com/flonat/flonat-research">flonat-research</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use">参考研究 skills、agents、hooks 与 LaTeX 流程</div></td><td><div data-field="status">活跃；MIT</div><div data-field="limits">基础设施示例，不适用于所有领域</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/SakanaAI/AI-Scientist-v2">AI-Scientist-v2</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">研究端到端 multi-agent 实验架构</div></td><td><div data-field="status">研究参考；custom source-code license</div><div data-field="limits">授权要求披露机器生成的科学稿件；作者仍要人工审查并负责</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" width="80">历史</th><td><div data-field="entry"><strong><a href="https://github.com/langchain-ai/open_deep_research">open_deep_research</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use">阅读早期 deep-research agent 架构</div></td><td><div data-field="status">已归档；MIT</div><div data-field="limits">只作历史参考，不是新项目的现行默认</div></td></tr></tbody></table>
</div>

<a id="研究流程-marketplace"></a><a id="multi-llm-研究组合本-repo-维护者的研究-setup"></a><a id="multi-agent-for-research"></a><a id="必练流程按使用频率"></a>
## 🧪 更多研究用法

<details markdown="1"><summary>把单篇练习变成可重跑研究流程</summary>

<a id="文献-inbox"></a>**文献 inbox**

1. 先保存 DOI、URL、作者、年份与取得日期。
2. 让工具生成摘要，但把每个 claim 连回原文。
3. 人工决定“阅读、排除、待确认”，并记下理由。

<a id="跨-paper-synthesis"></a>**跨 paper synthesis**

先问每篇 paper 各自说什么，再比较它们在哪里同意、冲突或使用不同条件。不要先要求模型写一个看起来完整的故事，才回头找引用。

<a id="代码与实验"></a>**代码与实验**

明天换同学重新运行实验，他需要哪版数据、运行环境、工具、模型和提示词？如果程序会随机抽样，也记下随机种子（seed）。保留原始输出，另记你手动改过的地方。重新运行后，仍要核对结论。

<a id="投稿前"></a>**投稿前**

逐一核对 claim、citation、表格、图、代码与期刊规范。AI 可以提供第二双眼睛；作者仍要做最后判断，并按期刊政策披露使用方式。
</details>

## 🙋 时间、费用与常见问题

<details markdown="1"><summary>⏱ 时间、账号、费用与数据安全</summary>

查 51.5% 只要几分钟，再练一次约需 20–40 分钟。使用私人数据前，请先查看机构审查委员会（Institutional Review Board，IRB）的要求、机构政策、合同和工具条款，并确认数据所有者已同意。

[Gemini Notebook 隐私说明](https://support.google.com/gemininotebook/answer/17004255)指出，个人账号的内容默认不直接用于训练基础模型。提交反馈时，相关提问、文件和回答可能交由人工审核并用于训练。Google Workspace 和教育版账号的上传内容、提问和回答另有保护。这不等于你的研究资料自动获准上传。病历、受试者数据、未公开稿件和公司机密，仍要遵守各自的治理规则。

付费功能、配额与机构账号规则会变化。开始前查看官方页面，教材不保存容易过期的固定价格。
</details>

<details markdown="1"><summary>🧯 常见错误、替代方案与排错</summary>

| 问题 | 先怎么做 |
|---|---|
| 点开引用，内容不支持答案 | 把句子标为未支持，再缩小问题。不要换一个看似相关的引用硬补 |
| 工具读不到扫描 PDF | 先做 OCR，再抽查页码与公式有没有坏掉 |
| 多篇 paper 的结论混在一起 | 要求每个 claim 都列 paper 名称、页码或段落，再做 synthesis |
| 资料不能上传云端 | 使用机构批准的环境；必要时看 [C2](../stages/06-memory-rag.zh-Hans.md) 的本机 RAG 路线 |
| 自动化太复杂 | 回到“一篇 paper、三个问题、逐条核对”，确认小流程可靠后再加工具 |

工具可以协助整理数据。你仍要遵守 IRB 和数据管理规定，用专业知识判断研究结论，并为自己署名的内容负责。
</details>

## ✅ 完成检查与下一站
- [ ] 我能说明 51.5% 在算什么，并指出原文位置。
- [ ] 我用一张表比较两篇论文，写出一句能验证的研究问题。
- [ ] 我逐一核对了三个答案和引用的原文。
- [ ] 我能分出哪些是作者说的，哪些只是助手的推测。
- [ ] 我没有上传未获允许的 Private Data。
- [ ] 我保存了来源、问题、工具、日期与自己的判断。

**下一站，挑一个。**

- 每周都有新论文：把核对步骤[做成 Skill](./for-everyday-users.zh-Hans.md#make-a-skill)。
- 文献太多：走路线 C，从 [C1](../stages/03-tool-use-and-hello-agent.zh-Hans.md) 学到 [C2](../stages/06-memory-rag.zh-Hans.md)。
- 想知道答对几题：看 [C4 的评测](../stages/07-multi-agent-production.zh-Hans.md)。
- 想接书目软件：先问[五个问题](../stages/05-claude-code-ecosystem.zh-Hans.md#before-you-connect)，再查 [MCP／Skills 目录](../resources/mcp-skills-catalog.zh-Hans.md)。
