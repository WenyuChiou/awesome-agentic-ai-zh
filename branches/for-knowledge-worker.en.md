# Extension Path: For Knowledge Workers

> [繁體中文](./for-knowledge-worker.md) | [简体中文](./for-knowledge-worker.zh-Hans.md) | **English**

<!-- freshness: canonical=branches/for-knowledge-worker.md; verified_on=2026-08-29; scope=apps,connectors,mcp,workflow-automation,permissions,project-status; max_age_days=90 -->

> [← Back to the main route](../README.en.md) · New to AI assistants? Try the meeting notes exercise below. You can also pick up here after **A3 on Track A** or **Stage 7 on Track B**. Try the task once before connecting tools for repeat work.

<a id="use-cases-office-scenarios--how-ai-helps"></a>
## 📌 What this path helps you do
After a meeting, who needs to do what, and by when? Check that you have permission to use the notes. Ask the assistant to list the tasks, then check each one against the original before deciding what to keep.

You can use the same approach to sort email, draft weekly reports, organize product requirements, summarize research and maintain a **knowledge base**.

## 🎯 Learning goals
1. Find decisions, owners, deadlines, and evidence in the original text without letting AI fill gaps.
2. Distinguish one-off chat, **App／Connector**, **MCP Server**, and **Workflow Automation**.
3. Check data and permissions before tools read or modify company systems.
4. Keep email, data changes, and task creation behind an **Approval Gate**.

## 🧩 Nine core terms
- **Source**: the original email, transcript, document, or data row; answers must point back to it.
- **Action Item**: a task with what, who, and when.
- **Knowledge Base**: reusable information stored where people and tools can find it.
- **Private Data**: company, customer, employee, or personal data; do not give it to a new tool without policy and permission.
- **Human Review**: compare with the Source, check content, tone, recipients, and omissions before use.
- **App／Connector**: a bridge from an AI service to Gmail, Drive, Slack, and similar sources. ChatGPT renamed Connectors to Apps; other services may still use Connector.
- **MCP Server**: a service exposing data or tools to compatible clients through MCP; it is not a ChatGPT App or automatic approval.
- **Workflow Automation** — When someone submits a form, the system creates a task. The form submission is the trigger. Creating the task is the action.
- **Approval Gate**: a pause for human confirmation before sending, posting, editing, or deleting.

**Do not conflate them: App／Connector is a service bridge; MCP Server is a protocol endpoint; Workflow Automation repeats triggers, conditions, and actions.** One product may include more than one of them, but the names are not interchangeable.

## 🛠 First exercise: turn meeting notes into a checkable action table
Use fictional data only; do not include **Private Data**. Copy this prompt into an AI chat tool:
```text
You are a meeting-notes assistant. Use only the note below; do not invent names or dates.
Output a Markdown table with fixed columns:
Decision | Action Item | Owner | Due date | Source sentence | Needs confirmation
Rules:
1. Copy a short Source sentence in every row.
2. If Owner or Due date is unclear, write “unknown” and mark Needs confirmation “yes”.
3. Do not send, post, or write to any system; produce a draft only.
4. End with a Human Review checklist: source, owner, deadline, sensitive data, recipients.
Fictional meeting note: “The team decided to publish the help page Friday. Lin will organize FAQs, but no deadline is recorded. The support lead must confirm the reply template by September 3. Whether to email all customers will be decided after the meeting.”
```
Compare every Source sentence. If AI invents Lin’s deadline or the email decision, reject the draft: this is **Human Review**.

<a id="tier-recommendations"></a>
## 📚 Choose an entry point
<div class="reader-route-table" role="region" tabindex="0" aria-label="Knowledge worker entry points">
<table align="center">
<thead>
<tr>
<th scope="col" align="left">Need</th>
<th scope="col" align="left">Start with</th>
<th scope="col" align="left">Upgrade when</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">Occasionally organize approved text</td>
<td align="left"><strong>One-off chat</strong></td>
<td align="left">The same task repeats</td>
</tr>
<tr>
<td align="left">Search company Gmail, Drive, Slack, or Microsoft 365</td>
<td align="left">Approved <strong>App／Connector</strong></td>
<td align="left">Existing bridges cannot do it and an administrator approves a custom connection</td>
</tr>
<tr>
<td align="left">Run the same steps for each new email/form</td>
<td align="left"><strong>Workflow Automation</strong></td>
<td align="left">Test data works and you can add an Approval Gate</td>
</tr>
</tbody>
</table>
</div>

Do not install MCP just because you see it. Ask whether an in-service App／Connector is safe enough; use [Stage 5.2 — MCP](../stages/05-claude-code-ecosystem.en.md#52--mcp-model-context-protocol--foundation) only for custom tools or reuse across clients.

<a id="reading"></a>
## 📖 Required reading
1. [OpenAI — Apps in ChatGPT](https://help.openai.com/en/articles/11487775-connectors-in): capabilities, plans, regions, and admin limits.
2. [Anthropic — Skills, Connectors and Plugins directory](https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory): distinguish the three and do not treat installation as approval.
3. [Google — Gemini Connected Apps](https://support.google.com/gemini/answer/14959807?co=GENIE.Platform%3DDesktop&hl=en): admin, account, and source limits.
4. [Microsoft — Understand Copilot connectors](https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-connectors): connectors should see only content the user already may access.
5. [Model Context Protocol — Registry](https://modelcontextprotocol.io/registry/about): Preview metadata is not code security review.
6. [Zapier — workflow quick start](https://help.zapier.com/hc/en-us/articles/22234847450893-Zap-workflows-quick-start-guide): triggers, actions, testing, and publishing.

**Optional · Gemini agent for business** runs multi-step tasks from Google Workspace. For example, ask it to gather action items from Gmail into Sheets for you to check. The global rollout began on 2026-12-09 and timing varies by account and organization. **Minis**, configurable agents for repeated tasks, are still in preview. ([Google Cloud documentation](https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent)) <small>Access checked · 2026-12-11 UTC</small>

<a id="curated-projects"></a>
## ⭐ Curated tools, projects, and official entry points
Stars are this project’s teaching-fit ratings, not GitHub stars. Ask an administrator before using a cloud service; self-hosted tools still need updates, backups, permissions, and data-flow checks.

<small>Data verified: 2026-08-29 UTC</small>

<a id="workflow-tools"></a><strong>Workflow tools:</strong> use for repeated work; keep the first version at draft or Approval Gate.<br>
<a id="knowledge-worker-skills"></a><strong>Knowledge-worker Skills:</strong> reusable methods do not grant company-system access.<br>
<a id="knowledge-management--personal-ai"></a><strong>Knowledge management / personal AI:</strong> self-hosting does not guarantee local data; check provider and Connector settings.<br>
<a id="mcp-servers-useful-for-knowledge-workers"></a><strong>MCP Server:</strong> inspect source, code, permissions, credentials, and actions before use.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Resources by category, use and limits">
<table align="center"><thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Limits</th></tr></thead>
<tbody><tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">AI workspaces and organization Apps</th><td><div data-field="entry"><strong><a href="https://help.openai.com/en/articles/11487775-connectors-in">ChatGPT Apps</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Search sources or run allowed actions</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Plan, region, and admin dependent; retain human confirmation</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory">Claude directory</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Find Skills, Connectors, and Plugins</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Different purposes; administrator approval first</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://support.google.com/gemini/answer/14959807?co=GENIE.Platform%3DDesktop&hl=en">Gemini Connected Apps</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Use Gmail, Drive, Calendar sources</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Account/admin dependent; check answers against sources</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-connectors">Microsoft 365 Copilot connectors</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Search Microsoft 365 and approved external content</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Original permissions still apply; administrator setup required</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Workflow automation</th><td><div data-field="entry"><strong><a href="https://github.com/n8n-io/n8n">n8n</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Connect services and AI steps</div></td><td><div data-field="status">Active; Sustainable Use License</div><div data-field="limits">Not MIT; you own self-hosting security, updates, backups, credentials</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://academy.make.com/courses/FoundationC01?pc=workflow">Make</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Visual cloud scenarios</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Test data, runs, retries, and cost need monitoring</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://learn.microsoft.com/en-us/training/powerplatform/power-automate">Power Automate</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Microsoft trigger/action flows</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Plans, Connectors, and data policy are administrator-controlled</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://help.zapier.com/hc/en-us/articles/22234847450893-Zap-workflows-quick-start-guide">Zapier</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Repeated cloud-App workflows</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Test step by step; writing to the trigger can create an infinite loop</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Visual AI builders</th><td><div data-field="entry"><strong><a href="https://github.com/langflow-ai/langflow">Langflow</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Draw AI, data, and tool flows as nodes</div></td><td><div data-field="status">Active; MIT</div><div data-field="limits">Demo success is not production security; add auth, secrets, monitoring</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/langgenius/dify">Dify</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Build AI workflows, knowledge bases, and apps</div></td><td><div data-field="status">Active; modified Apache-2.0</div><div data-field="limits">Multi-tenant and branding cases have commercial conditions</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">Knowledge workspaces</th><td><div data-field="entry"><strong><a href="https://github.com/khoj-ai/khoj">Khoj</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Self-hosted personal knowledge assistant</div></td><td><div data-field="status">Active; AGPL-3.0</div><div data-field="limits">Check AGPL and data configuration; manage model and backups</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/lobehub/lobehub">LobeHub</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Chat, knowledge bases, and team workspace</div></td><td><div data-field="status">Active; LobeHub Community License</div><div data-field="limits">Check commercial terms before distributing a derivative work</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/Mintplex-Labs/anything-llm">AnythingLLM</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Self-hosted document Q&A, workspace, and agent</div></td><td><div data-field="status">Active; MIT</div><div data-field="limits">Outbound data depends on model provider, embedder, and Connector</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Skills and protocol entry points</th><td><div data-field="entry"><strong><a href="https://github.com/obra/superpowers">superpowers</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Reusable brainstorming, planning, and checking Skills</div></td><td><div data-field="status">Active; MIT</div><div data-field="limits">Not an organization Approval Gate; adapt its rules</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://modelcontextprotocol.io/registry/about">Official MCP Registry</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Standardized metadata for public MCP Servers</div></td><td><div data-field="status">Preview; official metadata service</div><div data-field="limits">Namespace validation is not a security review or endorsement</div></td></tr></tbody></table>
</div>

<a id="workflows-you-can-build-by-frequency"></a>
<details markdown="1"><summary>🧪 Expand: advanced office workflows and product-manager use</summary>
| Work | Safe first version | Automate later |
|---|---|---|
| Email triage | De-identified test messages; draft classifications/replies | Admin-approved inbox; Approval Gate before sending |
| Meetings → Action Items | Transcript to Source-sentence table | Host confirms Owner and Due date before task write |
| Weekly report | Human-provided approved metrics | Preserve source links and pre-send review |
| Product requirements | Fictional feedback → problem, evidence, hypothesis, next step | Restrict project, fields, and actions before ticket connection |
| Knowledge Base | Classify a few documents | Back up and sample-check before batch retagging |
</details>
<details markdown="1"><summary>🔐 Expand: account, data, permission, and cost checks</summary>
- Ask whether the organization approves the tool, account, region, and data use.
- Grant minimum permissions; approve reading and writing separately.
- Keep secrets in credential stores or environment variables, never prompts, documents, or screenshots.
- Test with fictional/de-identified data and retain an Approval Gate for high-risk actions.
- Check plans, runs, models, and storage; set budget alerts. When finished, stop workflows, revoke connections, and delete test data.
</details>
<details markdown="1"><summary>🧯 Expand: alternatives and troubleshooting</summary>
- Missing data: confirm direct Source access, then account, dates, sync, and admin settings.
- Duplicate tasks: check whether an action retriggers itself; add unique IDs or deduplication.
- Invented Owner/Due date: require Source sentence and Needs confirmation.
- Unsure about MCP: use an in-service App／Connector first.
- Self-hosting is heavy: use an approved cloud service; it is not a privacy shortcut.
</details>

## ✅ Completion check and next stop
- [ ] I can list each decision and action item from fictional meeting notes and find the source sentence for each one.
- [ ] I can explain what an app, a connector, an MCP server and workflow automation each do.
- [ ] I check policies and permissions before using private data. Before writing to an external system, I make the workflow wait for human approval at an approval gate.
- [ ] I know which tool I need for this task and which ones I can skip.

**Want to keep going on your phone?** Pick a task from the meeting notes and [ask for a reminder draft](./for-everyday-users.en.md#reminder-practice). Leave the due date blank if the notes don’t give one. To practice checking several emails, try the [quote comparison project](../CAPSTONE.en.md#track-a-project).

To connect a custom tool, see [Stage 5.2 — MCP](../stages/05-claude-code-ecosystem.en.md#52--mcp-model-context-protocol--foundation). To resume interrupted work, see [Stage 7](../stages/07-multi-agent-production.en.md). To write or review code, follow the [Developer path](./for-developer.en.md).
