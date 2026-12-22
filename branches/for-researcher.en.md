# Extension Path: For Researchers

> [繁體中文](./for-researcher.md) | [简体中文](./for-researcher.zh-Hans.md) | **English**

[← Back to the main route](../README.en.md)

<!-- freshness: canonical=branches/for-researcher.md; verified_on=2026-12-16; scope=research-tools,citations,privacy,reproducibility,project-status; max_age_days=90 -->

<a id="use-cases"></a>

## 📌 What this path helps you do

**Can I cite this number?**

Your review is due tomorrow. AI finds two papers and writes this.

> ⚠️ Unverified draft — “AI answers only 51.5% of questions correctly.”

The number is real. What did the authors count?

[Search](#research-question) · [Take notes](#research-notes) · [Check a fact](#research-check)

![Find papers, check details, summarize, verify claims, write and cite.](../resources/diagrams/research-citation.en.png)

**Step 4, “Verify claims.”** Does 51.5% count questions or sentences? Flag missing papers. Revise or remove unsupported claims.

<a id="choose-your-route"></a>
### Which track next?

Try the first exercise on this page. To learn more after that, pick a track for what you want to do.

<div class="reader-table-picker" align="center" markdown="1">

| What you want to do | Track | Start here |
|:---|:---|:---|
| Find papers and take notes with a ready-made assistant | **Track A** | [A1 Hand over a task](./for-everyday-users.en.md#reminder-practice) |
| Have an assistant organize data files or change analysis code | **Track B** | [B1 Change one line, then undo it](../tracks/cli/A1-cli-intro.en.md) |
| Ask questions across hundreds of papers, with sources | **Track C** | [C1 Tools and the loop](../stages/03-tool-use-and-hello-agent.en.md), then [C2](../stages/06-memory-rag.en.md) |

</div>

New to AI assistants? Whichever track you pick, try the [shared foundation, Stages 0–3](../README.en.md#shared-foundation-stages-03) first. It takes about a week.

## 🎯 Learning goals

1. Verify two papers in a browser.
2. Record methods, findings and locations.
3. Explain 51.5% in a paragraph with citations.
4. Turn a difference into a testable question.

## 🧩 Eight core terms

- **Source**: original material such as a paper, dataset or lab record.
- **Claim**: a statement you can check against evidence.
- **Citation**: a pointer to evidence you still need to check.
- **Source Verification**: compare your words with the original and its limits.
- **Literature RAG**: retrieve permitted passages for a model to answer from.
- **Reproducibility**: others can repeat your steps with the same data and settings.
- **Private Data**: material you cannot freely share, such as unpublished drafts.
- **Human Review**: a person checks the work and takes responsibility.

<a id="research-question"></a>

## 🔎 From an interest to a research question

### 1. Find two papers

Start with the two free papers in the table below. Who checks the evidence in each?

| Paper | Who checks the evidence? |
|---|---|
| [Liu](https://aclanthology.org/2023.findings-emnlp.467/) | People check each statement (§2.3–2.4). See §4.2 for results. |
| [Gao](https://aclanthology.org/2023.emnlp-main.398/) | A model compares sentences with cited passages ([§3.3](https://aclanthology.org/2023.emnlp-main.398.pdf#page=4)). |

### 2. Check the record

A **bibliographic record** lists a title, authors and year. A **Digital Object Identifier (DOI)** identifies a work. Look up `10.18653/v1/2023.findings-emnlp.467` in [Crossref](https://search.crossref.org/). Match the title, first author (Nelson Liu) and year (2023) to the publisher’s page. No DOI? Search by title and author.

<a id="research-notes"></a>

### 3. Take notes

Read beyond the abstract. Mark details you can't check as unverified.

A **Skill** gives an assistant repeatable steps. Try the maintainer’s [AI Research Skills and Zotero Skills](../resources/mcp-skills-catalog.en.md#13-research-workflow-skills-academic--paper--lit). Use `zotero-skills` to find saved papers.

Check licenses and tool terms before sharing. Keep private data in approved systems. Use `paper-summarize` per paper or paste this into a regular chat tool with permitted excerpts.

```text
Use only my passages.
Make separate notes
for Liu and Gao.
What did they ask?
Who checked and how?
Results and limits?
What does each number
measure? Name the
section or table.
Mark gaps unverified.
```

Compare notes side by side or with `literature-triage-matrix`. Trace each result to the paper.

<a id="research-check"></a>

### 4. Check the number

Find `51.5%` in [Liu et al., §4.2](https://aclanthology.org/2023.findings-emnlp.467.pdf#page=7). **They checked individual statements.** One answer can contain ten.

Give Google Antigravity’s [Citation Checker](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/) your draft, reference and paper. A reference alone can’t show how you used a number.

<details markdown="1">
<summary>Optional prompts for finding papers and checking a draft</summary>

To find your own papers, try this in [Undermind](https://www.undermind.ai/) or an AI assistant with search.

```text
Find two studies on
whether citations
support AI claims.
One should use people,
one a model.
Give titles, authors,
years, source links
and reasons to choose
each. Note any gaps.
```

If you use Google Antigravity, you can install **Scientific Literature** from the [Science shelf](https://antigravity.google/use-cases/science/). Give **Paper Finder** a title or DOI to look for an open copy.

Attach the reference and text you may share, then paste this.

```text
Draft (Liu et al.,
2023): “AI answers
only 51.5% of questions
correctly.”
Check the reference,
then the paper.
Which section gives
this figure? What
does it measure?
Which words need work?
If you can't read it,
mark it unverified.
```

<small>Google Antigravity Scientific Literature setup and usage checked · 2026-12-14 UTC</small>

</details>

### 5. Write one paragraph

**Sample literature review**

> Liu et al. (2023) asked people to check four generative search engines. On average, citations fully supported 51.5% of statements. Gao et al. (2023) used a model to compare sentences with cited passages.

The percentage applies to those four systems. It tells us nothing about overall AI accuracy today.

<a id="want-help-organizing-your-notes"></a>

### What would you test next?

**Research question** for a future experiment

> Give a person and a model the same 10 statements and passages. Ask each to judge support independently. Where do they agree or differ?

Check for prior work. Use `gap-to-topic` to find open questions and `research-design-helper` to plan a test.

To link these steps together, start with [Which track next?](#choose-your-route).

<a id="literature-rag--qa"></a>
## 🛠 First exercise: verify three answers about one paper

You checked Liu’s 51.5% figure. [Revisit both studies](#research-question) or check three answers against a new paper.

Before uploading, confirm that the **license or copyright** and the **tool's terms** allow it. Public access is not permission to upload a paper to another service.

Try [Attention Is All You Need](https://arxiv.org/abs/1706.03762). Add the paper to the tool and paste this prompt.

```text
Use only this paper.
Give a citation and
the original sentence
for each answer.
Without evidence,
write “unsupported.”
Separate the authors'
claims from your own
inferences.

1. What problem do
   the authors tackle?
2. What are the main
   parts of the method?
3. Which experiments
   support the results?
   What limits do the
   authors mention?
```

Check numbers, datasets and scope. For question 3, find the results. Did the authors also state those limits? Mark unsubstantiated claims **unsupported**.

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

Google renamed NotebookLM to Gemini Notebook on 2026-07-16. Follow each citation to check the claim.

<a id="required-reading"></a>
## 📖 Required reading
Use the first guide to verify citations. Before uploading files, check the second guide to see how the service uses your data. The last four cover organizing papers, saving code and data, and sharing results.

1. [Gemini Notebook citation help](https://support.google.com/gemininotebook/answer/16179559): open citations and read context.
2. [Gemini Notebook privacy and terms](https://support.google.com/gemininotebook/answer/17004255): understand data handling before upload.
3. [Zotero quick start](https://www.zotero.org/support/quick_start_guide): organize authors, years, PDFs, and notes.
4. [PaperQA2 README](https://github.com/Future-House/paper-qa): connect literature RAG answers to documents.
5. [DVC command reference](https://doc.dvc.org/command-reference): version data and rerunnable pipelines with Git.
6. [Zenodo quickstart](https://help.zenodo.org/docs/get-started/quickstart/): preserve publishable data, code, or materials in a citable version.

<a id="curated-projects"></a><a id="outline--writing"></a><a id="citation-manager-integrations"></a>
## ⭐ Curated research tools and projects
<small>Names, licenses and status checked against official pages and GitHub API on 2026-12-16 UTC. Stars reflect our reading recommendations.</small>

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Resources by category, use and limits">
<table align="center"><thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Limits</th></tr></thead>
<tbody><tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">Start and organize</th><td><div data-field="entry"><strong><a href="https://notebooklm.google.com/">Gemini Notebook (formerly NotebookLM)</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Source-grounded Q&A and citations</div></td><td><div data-field="status">Available; cloud service</div><div data-field="limits">Check every citation; review policy before private data</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://www.zotero.org/">Zotero</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Manage PDFs, metadata, notes, and citations</div></td><td><div data-field="status">Available; desktop / web</div><div data-field="limits">Manages sources; does not judge research quality</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/Future-House/paper-qa">paper-qa</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Build citation-grounded literature RAG in Python</div></td><td><div data-field="status">Active; Apache-2.0</div><div data-field="limits">Configure model and sources; evaluate quality yourself</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Explore and write</th><td><div data-field="entry"><strong><a href="https://github.com/assafelovic/gpt-researcher">gpt-researcher</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Multi-source search and research briefs</div></td><td><div data-field="status">Active; Apache-2.0</div><div data-field="limits">Find candidate sources; not the final citation judge</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/stanford-oval/storm">storm</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Organize viewpoints, outlines, and long-form writing</div></td><td><div data-field="status">Usable; MIT; slower updates</div><div data-field="limits">Check dependencies and sources before use</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/kaixindelele/ChatPaper">ChatPaper</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Chinese paper summaries, translation, and writing support</div></td><td><div data-field="status">Usable; CC BY-NC-ND 4.0</div><div data-field="limits">Noncommercial use only. The license prohibits sharing modified versions.</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/MuiseDestiny/zotero-gpt">zotero-gpt</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Interact with literature in Zotero</div></td><td><div data-field="status">Usable; AGPL-3.0</div><div data-field="limits">Maintain plugin and model settings separately</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="5" align="center" valign="middle" width="80">Repeatable research and evidence</th><td><div data-field="entry"><strong><a href="https://github.com/asreview/asreview">asreview</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Active-learning support for systematic-review screening</div></td><td><div data-field="status">Active; Apache-2.0</div><div data-field="limits">Ranking saves time; human screening still decides inclusion and keeps the record</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/treeverse/dvc">dvc</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Keep data versions, models, and pipelines rerunnable</div></td><td><div data-field="status">Active; Apache-2.0</div><div data-field="limits">Needs Git and storage; versions do not prove conclusions</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/mlflow/mlflow">mlflow</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Track parameters, metrics, data, and artifacts across runs</div></td><td><div data-field="status">Active; Apache-2.0</div><div data-field="limits">Tracking does not make an experiment valid; keep secrets and participant data out</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://zenodo.org/">Zenodo</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Publish data, code, and materials with a DOI</div></td><td><div data-field="status">Available; cloud service</div><div data-field="limits">Metadata is public; de-identify private data under institutional rules</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/jupyterhub/repo2docker">repo2docker</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Rebuild a runnable environment from repository settings</div></td><td><div data-field="status">Active; BSD-3-Clause</div><div data-field="limits">A container preserves the environment; also preserve data, hardware needs, and external services</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Research automation</th><td><div data-field="entry"><strong><a href="https://github.com/flonat/flonat-research">flonat-research</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use">Research skills, agents, hooks, and LaTeX workflows</div></td><td><div data-field="status">Active; MIT</div><div data-field="limits">Infrastructure example, not universal for every field</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/SakanaAI/AI-Scientist-v2">AI-Scientist-v2</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">End-to-end multi-agent research experiments</div></td><td><div data-field="status">Research reference; custom source-code license</div><div data-field="limits">License requires disclosure of machine-generated manuscripts; authors remain responsible</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" width="80">History</th><td><div data-field="entry"><strong><a href="https://github.com/langchain-ai/open_deep_research">open_deep_research</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="use">Study early deep-research agent architecture</div></td><td><div data-field="status">Archived; MIT; historical reference</div><div data-field="limits">Not a current default</div></td></tr></tbody></table>
</div>

## ✅ Completion check and next stop
- [ ] I can explain what 51.5% measures and point to the passage.
- [ ] I compared two papers in a table and wrote one testable research question.
- [ ] I checked each of the three answers against the cited original text.
- [ ] I can tell what the authors said from what the assistant inferred.
- [ ] I did not upload unapproved Private Data.
- [ ] I saved sources, questions, tool name, date, and my judgment.

**Next stop: pick one.**

- You organize new papers every week. [Turn the checking steps into a Skill](./for-everyday-users.en.md#make-a-skill).
- You have too many papers and want answers with sources. Take Track C, from [C1](../stages/03-tool-use-and-hello-agent.en.md) to [C2](../stages/06-memory-rag.en.md).
- You want to know how many answers the assistant got right. See [evaluation in C4](../stages/07-multi-agent-production.en.md).
- You want to connect a reference manager or database. Ask [five questions](../stages/05-claude-code-ecosystem.en.md#before-you-connect) first, then check the [MCP / Skills catalog](../resources/mcp-skills-catalog.en.md).

<details markdown="1"><summary>⏱ Expand: time, accounts, cost, and data safety</summary>
The first exercise takes about 20–40 minutes. Before using private data, check the requirements of your Institutional Review Board (IRB), institutional policies, contracts and the tool’s terms. Confirm that the data owner has agreed to this use. [Gemini Notebook privacy guidance](https://support.google.com/gemininotebook/answer/17004255) says Google does not directly train foundation models on personal account content by default. Sending feedback can make related prompts, uploads and answers available for human review and training. Google Workspace and Education accounts have separate protections for uploads, prompts and answers. You still need approval to upload research data. Plans, quotas, and account rules change, so check official pages rather than preserving fixed prices.
</details>
<a id="research-workflow-marketplaces"></a><a id="multi-llm-research-stack-maintainer-setup"></a><a id="multi-agent-for-research"></a><a id="workflows-to-master"></a>
<details markdown="1"><summary>🧪 Expand: turn one-paper practice into a rerunnable workflow</summary>
### Literature inbox
Save DOI, URL, authors, year, and acquisition date; let tools summarize while linking each claim to the original; humans decide read, exclude, or verify and record why.
### Cross-paper synthesis
Ask what each paper says before comparing agreement, conflict, and conditions. Do not ask for a complete story before finding citations.
### Code and experiments
If a colleague reruns your experiment tomorrow, which data, environment, tool, model and prompt versions will they need? Record the random seed if the code samples at random. Keep the raw output and log manual edits separately. Check the conclusion even if the rerun succeeds.
### Before submission
Check every claim, citation, table, figure, program, and journal rule. Authors make the final judgment and disclose use under journal policy.
</details>
<details markdown="1"><summary>🧯 Expand: common errors, alternatives, and troubleshooting</summary>
| Problem | What to do first |
|---|---|
| Citation does not support the answer | Mark unsupported, narrow the question, and do not force a related citation |
| Tool cannot read a scanned PDF | OCR first, then spot-check pages and formulas |
| Conclusions from papers are mixed | Require paper name and page/paragraph for each claim before synthesis |
| Data cannot go to the cloud | Use an institutional environment; consider the local RAG route in [C2](../stages/06-memory-rag.en.md) |
| Automation is too complex | Return to one paper, three questions, and one-by-one checking |

Tools can help organize the evidence. You still need to follow IRB and data governance rules, use subject expertise to judge the conclusions and take responsibility for what you publish.
</details>
