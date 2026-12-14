# Extension Path: For Researchers

> [繁體中文](./for-researcher.md) | [简体中文](./for-researcher.zh-Hans.md) | **English**

[← Back to the main route](../README.en.md)

<!-- freshness: canonical=branches/for-researcher.md; verified_on=2026-08-29; scope=research-tools,citations,privacy,reproducibility,project-status; max_age_days=90 -->

<a id="use-cases"></a>

## 📌 What this path helps you do

**If an AI answer cites a source, can you trust it?**

Read two papers and compare them in a table. Then turn your curiosity into a **research question** you can test.

You can [start with a browser](#research-question). No coding or installation needed. To connect the steps, see [Track A, A3](../tracks/cli/A3-cli-production.en.md) or [Track B, Stage 7](../stages/07-multi-agent-production.en.md).

## 🎯 Learning goals

1. Compare how two studies check the evidence behind AI answers.
2. Name the two approaches you will compare and how you will judge the result.
3. Check each sentence of an AI answer against the source.
4. Check whether you can upload the data. Record your sources and how you checked them.

## 🧩 Eight core terms
- **Source**: original material used for verification, such as a paper, dataset, or research record.
- **Claim**: a checkable statement, such as “method A performs better on dataset B.”
- **Citation**: a signpost back to a source location; it does not guarantee that the source supports the claim.
- **Source Verification**: open the original and check that content, scope, and limitations match the answer.
- **Literature RAG**: retrieve passages from permitted literature, then give them to a model to answer.
- **Reproducibility**: others can rerun comparable results from your data, steps, versions, and settings.
- **Private Data**: content that cannot be freely published or uploaded, such as participant data, medical records, unpublished manuscripts, or company secrets.
- **Human Review**: a person is responsible for claims, citations, code, tables, and the final decision; AI cannot sign or assume responsibility.

<a id="research-question"></a>

## 🔎 From an interest to a research question

**1. Find a lead.** Curious about AI citations? Search for `AI citation accuracy`. Start with the two papers below.

**2. Make a table.** Read the abstracts, then open the sections listed below. For each paper, write down who checks the citations and how. Compare your notes with this table.

| Paper | Who checks the citations and how? |
|---|---|
| [Liu et al.](https://aclanthology.org/2023.findings-emnlp.467/) §2.3–2.4 | **People** check whether the cited sources support each sentence. |
| [Gao et al.](https://aclanthology.org/2023.emnlp-main.398/) §3.3 | **A model** compares each sentence with the cited passages to flag unsupported claims. |

**3. Ask a new question.** Both studies check answers after they are written. What if the AI looked for evidence first?

> With the same model, paper, and 10 questions, which approach gives more answers backed by the paper — finding a supporting sentence first or answering directly?

Write a one-sentence question for your own topic. Can readers tell what you will **change**, **keep the same**, and **measure**? Check the literature to see if anyone has already answered it.

### Want help organizing your notes?

A **Skill** is a set of steps an AI assistant can follow. The maintainer of this guide developed [AI Research Skills and Zotero Skills](../resources/mcp-skills-catalog.en.md#13-research-workflow-skills-academic--paper--lit). Pick the tool that fits your next step.

- Use `gap-to-topic` to decide if a question is worth pursuing.
- Use `zotero-skills` to search papers already in your Zotero library.
- Use `paper-summarize` for one paper, then `literature-triage-matrix` to compare two.
- Use `research-design-helper` to plan how to test your idea.

Check that the papers' licenses and the tool's terms allow sharing. Give the assistant the relevant passages from both papers, then paste this prompt. A regular chat tool works without any Skills.

```text
Use only the passages I provide.
Compare Liu and Gao.
Write one row per paper.
Who checks the citations?
How? Which section shows this?
If a detail is missing, write
“not mentioned.”
```

Check each row against the papers. If you only have the abstracts, mark anything you cannot confirm as “to check.”

<a id="literature-rag--qa"></a>
## 🛠 First exercise: verify three answers about one paper

Still choosing a topic? [Compare the two papers first](#research-question). For this exercise, check one paper with a tool that lets you open each citation.

Before uploading, confirm that the **license or copyright** and the **tool's terms** allow it. Public access is not permission to upload a paper to another service.

Try [Attention Is All You Need](https://arxiv.org/abs/1706.03762). Add the paper to the tool and paste this prompt.

```text
Use only this paper.
Give a citation and the original
sentence for each answer.
If you find no evidence, write
“unsupported.”
Separate the authors' claims
from your own inferences.

1. What problem do they tackle?
2. What are the main parts
   of their method?
3. Which experiments support
   the results? What limits
   do the authors mention?
```

Open each citation. Check the numbers, datasets, and scope against the paper. Mark any claim the paper does not back up as **unsupported**.

<a id="tier-recommendations"></a>
## 📚 Choose an entry point
<div class="reader-route-table" role="region" tabindex="0" aria-label="Research entry point comparison">
<table align="center">
<thead>
<tr>
<th scope="col" align="left">What you want</th>
<th scope="col" align="left" width="340">Start with</th>
<th scope="col" align="left">Why</th>
<th scope="col" align="left">Rating</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">Ask about one paper in a browser</td>
<td align="left"><a href="https://notebooklm.google.com/">Gemini Notebook</a> (formerly NotebookLM)</td>
<td align="left">Return from source uploads to citations</td>
<td align="left">⭐⭐⭐⭐⭐</td>
</tr>
<tr>
<td align="left">Organize your literature library</td>
<td align="left"><a href="https://www.zotero.org/">Zotero</a></td>
<td align="left">Organize PDFs, authors, years, and notes first</td>
<td align="left">⭐⭐⭐⭐⭐</td>
</tr>
<tr>
<td align="left">Build rerunnable literature RAG in Python</td>
<td align="left"><a href="https://github.com/Future-House/paper-qa">PaperQA2</a></td>
<td align="left">Science-document and citation-centered workflow</td>
<td align="left">⭐⭐⭐⭐⭐</td>
</tr>
</tbody>
</table>
</div>

Gemini Notebook is Google’s current name for NotebookLM as of 2026-07-16; the old name remains for recognition. A citation is an entry point for checking, not a guarantee.

<a id="required-reading"></a>
## 📖 Required reading
Read in order. The first two prevent treating citations as guarantees; the next four help preserve sources, code, data, and results:
1. [Gemini Notebook citation help](https://support.google.com/gemininotebook/answer/16179559): open citations and read context.
2. [Gemini Notebook privacy and terms](https://support.google.com/gemininotebook/answer/17004255): understand data handling before upload.
3. [Zotero quick start](https://www.zotero.org/support/quick_start_guide): organize authors, years, PDFs, and notes.
4. [PaperQA2 README](https://github.com/Future-House/paper-qa): connect literature RAG answers to documents.
5. [DVC command reference](https://doc.dvc.org/command-reference): version data and rerunnable pipelines with Git.
6. [Zenodo quickstart](https://help.zenodo.org/docs/get-started/quickstart/): preserve publishable data, code, or materials in a citable version.

<a id="curated-projects"></a><a id="outline--writing"></a><a id="citation-manager-integrations"></a>
## ⭐ Curated research tools and projects
<small>Tool names, licenses, and repository status were checked against official pages and the GitHub API on 2026-08-29 UTC. Ratings are editorial ratings for this map, not GitHub stars or rankings.</small>

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Resources by category, use and limits">
<table align="center"><thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Limits</th></tr></thead>
<tbody><tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">Start and organize</th><td><div data-field="entry"><strong><a href="https://notebooklm.google.com/">Gemini Notebook (formerly NotebookLM)</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Source-grounded Q&A and citations</div></td><td><div data-field="status">Available; cloud service</div><div data-field="limits">Check every citation; review policy before private data</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://www.zotero.org/">Zotero</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Manage PDFs, metadata, notes, and citations</div></td><td><div data-field="status">Available; desktop / web</div><div data-field="limits">Manages sources; does not judge research quality</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/Future-House/paper-qa">paper-qa</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Build citation-grounded literature RAG in Python</div></td><td><div data-field="status">Active; Apache-2.0</div><div data-field="limits">Configure model and sources; evaluate quality yourself</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Explore and write</th><td><div data-field="entry"><strong><a href="https://github.com/assafelovic/gpt-researcher">gpt-researcher</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Multi-source search and research briefs</div></td><td><div data-field="status">Active; Apache-2.0</div><div data-field="limits">Find candidate sources; not the final citation judge</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/stanford-oval/storm">storm</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Organize viewpoints, outlines, and long-form writing</div></td><td><div data-field="status">Usable; MIT; slower updates</div><div data-field="limits">Check dependencies and sources before use</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/kaixindelele/ChatPaper">ChatPaper</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Chinese paper summaries, translation, and writing support</div></td><td><div data-field="status">Usable; CC BY-NC-ND 4.0</div><div data-field="limits">Noncommercial, no-derivatives license; not a general open-source license</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/MuiseDestiny/zotero-gpt">zotero-gpt</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Interact with literature in Zotero</div></td><td><div data-field="status">Usable; AGPL-3.0</div><div data-field="limits">Maintain plugin and model settings separately</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="5" align="center" valign="middle" width="80">Repeatable research and evidence</th><td><div data-field="entry"><strong><a href="https://github.com/asreview/asreview">asreview</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Active-learning support for systematic-review screening</div></td><td><div data-field="status">Active; Apache-2.0</div><div data-field="limits">Ranking saves time; human screening still decides inclusion and keeps the record</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/treeverse/dvc">dvc</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Keep data versions, models, and pipelines rerunnable</div></td><td><div data-field="status">Active; Apache-2.0</div><div data-field="limits">Needs Git and storage; versions do not prove conclusions</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/mlflow/mlflow">mlflow</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Track parameters, metrics, data, and artifacts across runs</div></td><td><div data-field="status">Active; Apache-2.0</div><div data-field="limits">Tracking does not make an experiment valid; keep secrets and participant data out</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://zenodo.org/">Zenodo</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Publish data, code, and materials with a DOI</div></td><td><div data-field="status">Available; cloud service</div><div data-field="limits">Metadata is public; de-identify private data under institutional rules</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/jupyterhub/repo2docker">repo2docker</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Rebuild a runnable environment from repository settings</div></td><td><div data-field="status">Active; BSD-3-Clause</div><div data-field="limits">A container preserves the environment; also preserve data, hardware needs, and external services</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Research automation</th><td><div data-field="entry"><strong><a href="https://github.com/flonat/flonat-research">flonat-research</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use">Research skills, agents, hooks, and LaTeX workflows</div></td><td><div data-field="status">Active; MIT</div><div data-field="limits">Infrastructure example, not universal for every field</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/SakanaAI/AI-Scientist-v2">AI-Scientist-v2</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">End-to-end multi-agent research experiments</div></td><td><div data-field="status">Research reference; custom source-code license</div><div data-field="limits">License requires disclosure of machine-generated manuscripts; authors remain responsible</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" width="80">History</th><td><div data-field="entry"><strong><a href="https://github.com/langchain-ai/open_deep_research">open_deep_research</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use">Study early deep-research agent architecture</div></td><td><div data-field="status">Archived; MIT; historical reference</div><div data-field="limits">Not a current default</div></td></tr></tbody></table>
</div>

## ✅ Completion check and next stop
- [ ] I compared two papers in a table and wrote one testable research question.
- [ ] I checked each of the three answers against the cited original text.
- [ ] I found an example supported by the original or marked unsupported.
- [ ] I did not upload unapproved Private Data.
- [ ] I saved sources, questions, tool name, date, and my judgment.

Next: use [Stage 6](../stages/06-memory-rag.en.md) for literature RAG; [Stage 7](../stages/07-multi-agent-production.en.md) to learn evaluation and human approval before sending; and the [MCP / Skills catalog](../resources/mcp-skills-catalog.en.md) for external tools.

<details markdown="1"><summary>⏱ Expand: time, accounts, cost, and data safety</summary>
The first exercise takes about 20–40 minutes. For Private Data, pause and confirm IRB, institutional policy, contracts, data-owner consent, and tool terms. [Gemini Notebook privacy guidance](https://support.google.com/gemininotebook/answer/17004255) says general content is not directly used to train foundation models unless feedback is provided, and feedback may be reviewed by people; this does not automatically approve research uploads. Plans, quotas, and account rules change, so check official pages rather than preserving fixed prices.
</details>
<a id="research-workflow-marketplaces"></a><a id="multi-llm-research-stack-maintainer-setup"></a><a id="multi-agent-for-research"></a><a id="workflows-to-master"></a>
<details markdown="1"><summary>🧪 Expand: turn one-paper practice into a rerunnable workflow</summary>
### Literature inbox
Save DOI, URL, authors, year, and acquisition date; let tools summarize while linking each claim to the original; humans decide read, exclude, or verify and record why.
### Cross-paper synthesis
Ask what each paper says before comparing agreement, conflict, and conditions. Do not ask for a complete story before finding citations.
### Code and experiments
Save data versions, environment, seed, prompt, model/tool versions, outputs, and human edits. Rerunning does not prove correctness, but missing records hide errors.
### Before submission
Check every claim, citation, table, figure, program, and journal rule. Authors make the final judgment and disclose use under journal policy.
</details>
<details markdown="1"><summary>🧯 Expand: common errors, alternatives, and troubleshooting</summary>
| Problem | What to do first |
|---|---|
| Citation does not support the answer | Mark unsupported, narrow the question, and do not force a related citation |
| Tool cannot read a scanned PDF | OCR first, then spot-check pages and formulas |
| Conclusions from papers are mixed | Require paper name and page/paragraph for each claim before synthesis |
| Data cannot go to the cloud | Use an institutional environment; consider the local RAG route in [Stage 6](../stages/06-memory-rag.en.md) |
| Automation is too complex | Return to one paper, three questions, and one-by-one checking |

No tool replaces IRB, data governance, author responsibility, or domain expertise.
</details>
