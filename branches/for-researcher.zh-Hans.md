# 研究人员延伸路线（For Researchers）

> [繁體中文](./for-researcher.md) | **简体中文** | [English](./for-researcher.en.md)

[← 回到主路线](../README.zh-Hans.md)

<!-- freshness: canonical=branches/for-researcher.md; verified_on=2026-08-29; scope=research-tools,citations,privacy,reproducibility,project-status; max_age_days=90 -->

<a id="使用场景研究阶段-ai-怎么帮"></a>

## 📌 这条路帮你做什么

**AI 附了引用，就能相信它的回答吗？**

从这个疑问出发，读两篇论文，做一张比较表。最后，把你想知道的事写成一句能验证的**研究问题**。

有浏览器就能[开始选题](#research-question)，不用写代码或安装工具。想把步骤串起来，再看 [Track A 的 A3](../tracks/cli/A3-cli-production.zh-Hans.md) 或 [Track B 的 Stage 7](../stages/07-multi-agent-production.zh-Hans.md)。

## 🎯 学习目标

1. 比较两篇论文怎样查证同一件事。
2. 写出要比较的两种做法，以及判断结果的标准。
3. 回到原文，逐句核对 AI 的回答。
4. 确认数据能否上传，记下来源和核对过程。

## 🧩 八个核心词

- **Source（来源）**：用来查证的原始材料，如 paper、数据集或研究记录。
- **Claim（主张）**：可检查的说法，例如“方法 A 在数据集 B 上更好”。
- **Citation（引用）**：带你回到来源位置的路标，不保证来源真的支持主张。
- **Source Verification（来源核对）**：打开原文，检查内容、范围与限制是否和答案一致。
- **Literature RAG（文献 RAG）**：先从获准使用的文献找片段，再交给模型回答。
- **Reproducibility（可重复性）**：别人拿到数据、步骤、版本与设置后，可以重新跑出可比较结果。
- **Private Data（私人资料）**：不能任意公开或上传的内容，如受试者数据、病历、未公开手稿和公司机密。
- **Human Review（人工审查）**：由人对 claim、citation、代码、表格和最终决定负责；AI 不能替你签名或承担责任。

<a id="research-question"></a>

## 🔎 从兴趣找到研究问题

**1. 找线索。** 想知道 AI 的引用靠不靠谱，可以搜索 `AI citation accuracy`（AI 引用准确度）。先用下面两篇练习。

**2. 做一张比较表。** 先读摘要，再打开论文，找到表中标出的小节。每篇写一行，记下谁来检查、怎么判断。写完再对照下表。

| 论文 | 谁来检查？怎么判断？ |
|---|---|
| [Liu 等人](https://aclanthology.org/2023.findings-emnlp.467/) §2.3–2.4 | **由人核对**。逐句读回答，检查引用的资料能否支持那句话。 |
| [Gao 等人](https://aclanthology.org/2023.emnlp-main.398/) §3.3 | **用模型自动检查**。逐句比对回答和引用的段落，找出缺少根据的说法。 |

**3. 换个问法。** 两篇研究都在检查写好的答案。换个角度想，如果请 AI 先找证据再回答，会有什么不同？

> 用同一个模型、同一篇文章和相同的 10 道题，比较“先找原句再回答”和“直接回答”，哪种做法能让更多答案有原文支持？

换成你关心的题目，写下一句话。读者能看出你要**改变什么**、**固定什么**、**怎么判断结果**吗？要知道是否已经有人回答过这个问题，还得再查文献。

### 想让 AI 帮你整理？

**Skill（技能）** 是写给 AI 助手的一套做事步骤。下面用本教材维护者开发的 [AI Research Skills 与 Zotero Skills](../resources/mcp-skills-catalog.zh-Hans.md#13-研究工作流-skills学术--paper--文献) 示范。用到哪一步，再选那个工具。

- 选题时，用 `gap-to-topic` 检查问题是否值得追下去。
- 找资料时，用 `zotero-skills` 搜索你已存进 Zotero 的论文。
- 阅读时，用 `paper-summarize` 整理单篇重点，再用 `literature-triage-matrix` 比较两篇。
- 要设计实验时，用 `research-design-helper` 说清楚怎么测。

先确认论文授权和工具条款都允许分享。把两篇论文的相关段落交给助手，再贴上这段。没装 Skill 也能用一般聊天工具试。

```text
请只根据我提供的段落，
比较 Liu 和 Gao 的研究。
每篇一行，列出谁来检查、
怎么判断、证据在哪一节。
没写的地方填“未提及”。
```

回到原文核对每一行。只读到摘要时，把无法确认的细节标成“待查”。

<a id="文献-rag--qa"></a>
## 🛠 第一个练习：核对一篇 paper 的三个答案

还没选好题目？可以先[比较两篇研究](#research-question)。这一题练习核对单篇论文，请用能点开引用的工具。

上传前先确认**许可或版权**与**工具条款**都允许。论文公开可读，不代表可以交给另一个服务。

这次用 [Attention Is All You Need](https://arxiv.org/abs/1706.03762)。把论文加到工具后，贴上这段。

```text
只根据这篇论文回答。
每题附上引用和对应的原句。
找不到根据就写“未支持”。
请分清作者的话和你的推测。

1. 作者想解决什么问题？
2. 方法有哪些主要部分？
3. 哪些实验支持结果？
   作者提到哪些限制？
```

点开每个引用，对照原文的数字、数据集和适用范围。原文无法支持的说法，标为**未支持**。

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
<td align="left">以科学文件和引用为中心</td>
<td align="left">⭐⭐⭐⭐⭐</td>
</tr>
</tbody>
</table>
</div>

Gemini Notebook 是 Google 于 2026-07-16 为 NotebookLM 使用的现行名称；旧名称仅用于辨识。citation 是查证入口，不保证答案正确。

<a id="必修阅读"></a>
## 📖 必读材料
按顺序阅读。前两份提醒你不要把 citation 当保证，后四份帮助保存来源、代码、数据和研究成果：
1. [Gemini Notebook citation 说明](https://support.google.com/gemininotebook/answer/16179559)：点 citation 回到原文并读完整上下文。
2. [Gemini Notebook 隐私与使用条款](https://support.google.com/gemininotebook/answer/17004255)：上传前了解数据怎样被处理。
3. [Zotero 快速入门](https://www.zotero.org/support/quick_start_guide)：整理作者、年份、PDF 和笔记。
4. [PaperQA2 README](https://github.com/Future-House/paper-qa)：了解文献 RAG 如何把回答连回文件。
5. [DVC 常用流程](https://doc.dvc.org/command-reference)：用 Git 管理数据版本和可重跑 pipeline。
6. [Zenodo 快速入门](https://help.zenodo.org/docs/get-started/quickstart/)：将可公开的数据、代码或材料保存成可引用版本。

<a id="精选-projects"></a><a id="大纲与写作"></a><a id="文献管理集成"></a>
## ⭐ 精选研究工具与项目
<small>工具名称、授权与 repository 状态于 2026-08-29 UTC 依据官方页面与 GitHub API 核查。推荐度是本学习地图的编辑评分，不是 GitHub stars 或排行榜。</small>

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="资源表（分类、用途与限制）">
<table align="center"><thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
<tbody><tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">开始与整理</th><td><div data-field="entry"><strong><a href="https://notebooklm.google.com/">Gemini Notebook（原 NotebookLM）</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">用来源问答并回到 citation</div></td><td><div data-field="status">正式可用；云服务</div><div data-field="limits">引用仍要逐条核对；私人数据先看政策</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://www.zotero.org/">Zotero</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">管理 PDF、metadata、笔记与引用</div></td><td><div data-field="status">正式可用；桌面／Web</div><div data-field="limits">解决来源管理，不替你判断研究质量</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/Future-House/paper-qa">paper-qa</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">用 Python 建立 citation-grounded literature RAG</div></td><td><div data-field="status">活跃；Apache-2.0</div><div data-field="limits">需设置模型与文献来源，质量仍要自行评测</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">探索与写作</th><td><div data-field="entry"><strong><a href="https://github.com/assafelovic/gpt-researcher">gpt-researcher</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">多来源搜索与 research brief</div></td><td><div data-field="status">活跃；Apache-2.0</div><div data-field="limits">适合找候选来源，不是引用正确性的最后裁判</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/stanford-oval/storm">storm</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">整理多种观点，再写大纲与长文</div></td><td><div data-field="status">可用；MIT；更新较慢</div><div data-field="limits">使用前确认依赖与数据来源仍兼容</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/kaixindelele/ChatPaper">ChatPaper</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">中文 paper 摘要、翻译与写作辅助</div></td><td><div data-field="status">可用；CC BY-NC-ND 4.0</div><div data-field="limits">禁止商业使用与改作，不是一般开源程序授权</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/MuiseDestiny/zotero-gpt">zotero-gpt</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">在 Zotero 中与文献互动</div></td><td><div data-field="status">可用；AGPL-3.0</div><div data-field="limits">插件与模型设置要另外维护</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="5" align="center" valign="middle" width="80">可重复与证据</th><td><div data-field="entry"><strong><a href="https://github.com/asreview/asreview">asreview</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">用 active learning 辅助系统性回顾筛选文献</div></td><td><div data-field="status">活跃；Apache-2.0</div><div data-field="limits">排序能省时间；纳入／排除理由仍需人工筛选并记录</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/treeverse/dvc">dvc</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">保存数据版本、模型和可重跑 pipeline</div></td><td><div data-field="status">活跃；Apache-2.0</div><div data-field="limits">需要 Git 与数据存储位置；版本不证明结论正确</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/mlflow/mlflow">mlflow</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">记录每次 run 的参数、指标、数据和产物</div></td><td><div data-field="status">活跃；Apache-2.0</div><div data-field="limits">有记录不等于实验有效；不要把密钥或受试者数据写入 tracking</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://zenodo.org/">Zenodo</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">保存并发布数据、代码和研究材料，取得 DOI</div></td><td><div data-field="status">正式可用；云服务</div><div data-field="limits">metadata 会公开；私人资料按机构规则去标识或使用核准环境</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/jupyterhub/repo2docker">repo2docker</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">从 repository 设置重建可运行研究环境</div></td><td><div data-field="status">活跃；BSD-3-Clause</div><div data-field="limits">container 能保存环境；仍需另存数据、硬件需求与外部服务</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">研究自动化</th><td><div data-field="entry"><strong><a href="https://github.com/flonat/flonat-research">flonat-research</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use">参考研究 skills、agents、hooks 与 LaTeX 流程</div></td><td><div data-field="status">活跃；MIT</div><div data-field="limits">基础设施示例，不适用于所有领域</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/SakanaAI/AI-Scientist-v2">AI-Scientist-v2</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">研究端到端 multi-agent 实验架构</div></td><td><div data-field="status">研究参考；custom source-code license</div><div data-field="limits">授权要求披露机器生成的科学稿件；作者仍要人工审查并负责</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" width="80">历史</th><td><div data-field="entry"><strong><a href="https://github.com/langchain-ai/open_deep_research">open_deep_research</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use">阅读早期 deep-research agent 架构</div></td><td><div data-field="status">已封存；MIT</div><div data-field="limits">只作历史参考，不是新项目的现行默认</div></td></tr></tbody></table>
</div>

## ✅ 完成检查与下一站
- [ ] 我用一张表比较两篇论文，写出一句能验证的研究问题。
- [ ] 我逐一核对了三个答案和引用的原文。
- [ ] 我找到一个“原文支持”或“未支持”的例子。
- [ ] 我没有上传未获允许的 Private Data。
- [ ] 我保存了来源、问题、工具名称、日期与自己的判断。

下一站：想做文献 RAG，走 [Stage 6](../stages/06-memory-rag.zh-Hans.md)；想学习怎样评测结果、让人确认后再发送，走 [Stage 7](../stages/07-multi-agent-production.zh-Hans.md)；想连接外部工具，看 [MCP／Skills catalog](../resources/mcp-skills-catalog.zh-Hans.md)。

<details markdown="1"><summary>⏱ 展开：时间、账号、费用与数据安全</summary>
第一个练习约需 20–40 分钟。私人数据先停下确认 IRB、机构政策、合约、数据拥有者同意与工具条款。[Gemini Notebook 隐私说明](https://support.google.com/gemininotebook/answer/17004255)称，一般内容不会直接用于训练基础模型，除非用户选择提供 feedback；feedback 可能连同内容交由人员查看。这不等于研究资料自动获准上传。付费功能、配额与机构账号规则会变化，开始前查看官方页面，不保存容易过期的固定价格。
</details>
<a id="研究流程-marketplace"></a><a id="multi-llm-研究组合本-repo-维护者的研究-setup"></a><a id="multi-agent-for-research"></a><a id="必练流程按使用频率"></a>
<details markdown="1"><summary>🧪 展开：把单篇练习变成可重跑研究流程</summary>
### 文献 inbox
保存 DOI、URL、作者、年份与取得日期；让工具生成摘要但把每个 claim 连回原文；由人工决定“阅读、排除、待确认”并记录理由。
### 跨 paper synthesis
先问每篇 paper 各自说什么，再比较同意、冲突和不同条件。不要先要求模型写完整故事，再回头找引用。
### 代码与实验
保存数据版本、environment、seed、prompt、模型／工具版本、输出与人工修改。能重新执行不代表结论正确，但没有记录更难找到错误。
### 投稿前
逐一核对 claim、citation、表格、图、代码与期刊规范；作者仍须最后判断并按期刊政策披露 AI 使用。
</details>
<details markdown="1"><summary>🧯 展开：常见错误、替代方案与排错</summary>
| 问题 | 先怎么做 |
|---|---|
| citation 不支持答案 | 标为未支持，缩小问题，不要硬补相关引用 |
| 工具读不到扫描 PDF | 先做 OCR，再抽查页码与公式 |
| 多篇 paper 结论混在一起 | 要求每个 claim 列 paper 名称、页码或段落，再 synthesis |
| 数据不能上传云端 | 使用机构核准环境；必要时看 [Stage 6](../stages/06-memory-rag.zh-Hans.md) 的本机 RAG 路线 |
| 自动化太复杂 | 回到“一篇 paper、三个问题、逐条核对” |

没有工具能代替 IRB、数据治理、作者责任或领域专家判断。
</details>
