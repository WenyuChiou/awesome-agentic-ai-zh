# Extension Path: For Knowledge Workers

> [繁體中文](./for-knowledge-worker.md) | [简体中文](./for-knowledge-worker.zh-Hans.md) | **English**

<!-- freshness: canonical=branches/for-knowledge-worker.md; verified_on=2026-12-22; scope=apps,connectors,mcp,workflow-automation,permissions,project-status; max_age_days=90 -->

> [← Back to the main route](../README.en.md) · New to AI assistants? Try the meeting notes exercise below. Try the task once before connecting tools for repeat work.

<a id="use-cases-office-scenarios--how-ai-helps"></a>
## 📌 What this path helps you do
The help page goes live on Friday. Does Lin have to finish the FAQs by Friday too? Ask your assistant for a task list, then check what people actually said. Before using real meeting notes, make sure you can share them with the tool.

You can use the same approach to sort email, draft weekly reports, organize product requirements, summarize research and maintain a **knowledge base**.

<a id="choose-your-route"></a>
### Which track next?

Try the first exercise on this page. To learn more after that, pick a track for what you want to do.

<div class="reader-table-picker" align="center" markdown="1">

| What you want to do | Track | Start here |
|:---|:---|:---|
| Organize meeting notes, emails and weekly reports | **Track A** | [A1 Hand over a task](../tracks/personal/A1-read-messages.en.md) |
| Connect a calendar or cloud drive | **Track A** | [A2 Connections and permissions](../tracks/personal/A2-check-calendar.en.md) |
| Turn something you do every week into one workflow | **Track A** | [A3 Make a Skill](../tracks/personal/A3-save-the-method.en.md), then [A4 Build a workflow](../tracks/personal/A4-every-sunday.en.md) |
| Change many files at once, or edit a small tool | **Track B** | [B1 Plan it](../tracks/cli/A1-cli-intro.en.md) |
| Build a tool your colleagues can use too | **Track C** | [C1 Tools and the loop](../stages/03-tool-use-and-hello-agent.en.md) |

</div>

New to AI assistants? Read [Stage 0](../stages/00-foundations.en.md), then try Track A. For Track B or C, finish the [shared foundation, Stages 0–3](../README.en.md#shared-foundation-stages-03) first (about a week).

## 🎯 Learning goals
1. Find decisions, owners, deadlines, and evidence in the original text without letting AI fill gaps.
2. Distinguish one-off chat, **App/Connector**, **MCP Server**, and **Workflow Automation**.
3. Check data and permissions before tools read or modify company systems.
4. Keep email, data changes, and task creation behind an **Approval Gate**.

## 🧩 Nine core terms
- **Source**: the original email, transcript, document, or data row; answers must point back to it.
- **Action Item**: a task with what, who, and when.
- **Knowledge Base**: reusable information stored where people and tools can find it.
- **Private Data**: company, customer, employee, or personal data; do not give it to a new tool without policy and permission.
- **Human Review**: compare with the Source, check content, tone, recipients, and omissions before use.
- **App/Connector**: a bridge from an AI service to Gmail, Drive, Slack, and similar sources. ChatGPT renamed Connectors to Apps; other services may still use Connector.
- **MCP Server**: a small program built to the shared MCP standard. Assistants that support MCP can plug into it to get data or use tools. It is not a ChatGPT App, and it does not mean your company has approved it.
- **Workflow Automation**: the system acts when something happens. When someone submits a form, it creates a task. The form submission is the trigger. Creating the task is the action.
- **Approval Gate**: a pause for human confirmation before sending, posting, editing, or deleting.

**These three names mean different things.** An App or Connector is a bridge inside an AI service. An MCP Server is a small program you connect. Workflow Automation runs by itself when a condition is met. One product may include all three.

<a id="first-exercise"></a>
<a id="-first-exercise-turn-meeting-notes-into-a-checkable-action-table"></a>
## 🛠 First exercise: turn meeting notes into a to-do list
Copy these **fictional** notes into a chat. Leave out private data.

```text
Use only these notes.
List decisions and
tasks in a table.
Quote a short passage
in each row.

Use these six columns
in this order.
Decision
Action Item
Owner
Due date
Source sentence
Needs confirmation

Keep a name or
job title as the owner.
If the owner or due
date is missing,
write “unknown” only
in the missing field
and mark Needs
confirmation “yes”.
Do not invent names
or dates.
Do not send, post to
a group or update
any system.

Meeting notes
We agreed to publish
the help page Friday.
Lin will organize
the FAQs.
The support lead must
check the reply
template by
September 3.
After the meeting,
we’ll decide whether
to email all customers.
```

**Check the draft yourself (Human Review).** Friday applies to the page. Lin’s deadline is “unknown.” The notes don’t say who publishes the page, so that owner is “unknown” too. The support lead has until September 3 to check the template. No one has decided whether to send the email. Before sharing, check for sensitive details and verify the recipients.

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
<td align="left">Approved <strong>App/Connector</strong></td>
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

Do not install MCP just because you see it. First ask whether an in-service App/Connector is safe enough. Need a custom tool, or the same tool in another assistant? Then take Track B and practice connecting MCP in [B3](../stages/05-claude-code-ecosystem.en.md).

<a id="reading"></a>
## 📖 Required reading
1. [OpenAI — Connected apps in ChatGPT](https://help.openai.com/en/articles/11487775-connectors-in): capabilities, plans, regions, and admin limits.
2. [Anthropic — Skills, Connectors and Plugins directory](https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory): distinguish the three and do not treat installation as approval.
3. [Google — Gemini Connected Apps](https://support.google.com/gemini/answer/14959807?co=GENIE.Platform%3DDesktop): admin, account, and source limits.
4. [Microsoft — Understand Copilot connectors](https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-connectors): connectors should see only content the user already may access.
5. [Model Context Protocol — Registry](https://modelcontextprotocol.io/registry/about): the official list of MCP Servers, still in preview. A listing means the name was checked. It doesn’t mean the code is safe.
6. [Zapier — Classic Zaps quick start guide](https://help.zapier.com/hc/en-us/articles/22234847450893-Zap-workflows-quick-start-guide): triggers, actions, testing, and publishing.

<a id="curated-projects"></a>
## ⭐ Curated tools, projects, and official entry points
Stars rate how useful each one is for learning. They aren’t GitHub stars. Ask an administrator before using a cloud service; self-hosted tools still need updates, backups, permissions, and data-flow checks.

<small>Data verified: 2026-12-22 UTC</small>

<a id="workflow-tools"></a><strong>Workflow tools:</strong> use for repeated work; keep the first version at draft or Approval Gate.<br>
<a id="knowledge-worker-skills"></a><strong>Knowledge-worker Skills:</strong> reusable methods do not grant company-system access.<br>
<a id="knowledge-management--personal-ai"></a><strong>Knowledge management / personal AI:</strong> self-hosting does not guarantee local data; check provider and Connector settings.<br>
<a id="mcp-servers-useful-for-knowledge-workers"></a><strong>MCP Server:</strong> inspect source, code, permissions, credentials, and actions before use.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Resources by category, use and limits">
<table align="center"><thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Limits</th></tr></thead>
<tbody><tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">AI workspaces and organization Apps</th><td><div data-field="entry"><strong><a href="https://help.openai.com/en/articles/11487775-connectors-in">ChatGPT Apps</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Search sources or run allowed actions</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Plan, region, and admin dependent; retain human confirmation</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory">Claude directory</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Find Skills, Connectors, and Plugins</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Different purposes; administrator approval first</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://support.google.com/gemini/answer/14959807?co=GENIE.Platform%3DDesktop">Gemini Connected Apps</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Use Gmail, Drive, Calendar sources</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Account/admin dependent; check answers against sources</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-connectors">Microsoft 365 Copilot connectors</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Search Microsoft 365 and approved external content</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Original permissions still apply; administrator setup required</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Workflow automation</th><td><div data-field="entry"><strong><a href="https://github.com/n8n-io/n8n">n8n</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Connect services and AI steps</div></td><td><div data-field="status">Active; Sustainable Use License</div><div data-field="limits">Not MIT; you own self-hosting security, updates, backups, credentials</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://academy.make.com/courses/FoundationC01?pc=workflow">Make</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Visual cloud scenarios</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Test data, runs, retries, and cost need monitoring</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://learn.microsoft.com/en-us/training/powerplatform/power-automate">Power Automate</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Microsoft trigger/action flows</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Plans, Connectors, and data policy are administrator-controlled</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://help.zapier.com/hc/en-us/articles/22234847450893-Zap-workflows-quick-start-guide">Zapier</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Repeated cloud-App workflows</div></td><td><div data-field="status">Commercial; commercial cloud service</div><div data-field="limits">Test step by step; writing to the trigger can create an infinite loop</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Visual AI builders</th><td><div data-field="entry"><strong><a href="https://github.com/langflow-ai/langflow">Langflow</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Draw AI, data, and tool flows as nodes</div></td><td><div data-field="status">Active; MIT</div><div data-field="limits">A working demo isn’t ready to launch; add sign-in checks, safe key storage and monitoring</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/langgenius/dify">Dify</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Build AI workflows, knowledge bases, and apps</div></td><td><div data-field="status">Active; modified Apache-2.0</div><div data-field="limits">Multi-tenant and branding cases have commercial conditions</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">Knowledge workspaces</th><td><div data-field="entry"><strong><a href="https://github.com/khoj-ai/khoj">Khoj</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Self-hosted personal knowledge assistant</div></td><td><div data-field="status">Active; AGPL-3.0</div><div data-field="limits">Check AGPL and data configuration; manage model and backups</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/lobehub/lobehub">LobeHub</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Chat, knowledge bases, and team workspace</div></td><td><div data-field="status">Active; LobeHub Community License</div><div data-field="limits">Check commercial terms before distributing a derivative work</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/Mintplex-Labs/anything-llm">AnythingLLM</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">Self-hosted document Q&A, workspace, and agent</div></td><td><div data-field="status">Active; MIT</div><div data-field="limits">Outbound data depends on model provider, embedder, and Connector</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Skills and protocol entry points</th><td><div data-field="entry"><strong><a href="https://github.com/obra/superpowers">superpowers</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Reusable brainstorming, planning, and checking Skills</div></td><td><div data-field="status">Active; MIT</div><div data-field="limits">Examples lean toward software work. It is not your company’s Approval Gate, so adapt its rules first</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://modelcontextprotocol.io/registry/about">Official MCP Registry</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">Look up the name, version and source of public MCP Servers</div></td><td><div data-field="status">Preview; official list</div><div data-field="limits">A checked name is not a security review or an endorsement</div></td></tr></tbody></table>
</div>

<a id="workflows-you-can-build-by-frequency"></a>
## 🧪 More uses in office work

**Optional · Gemini agent for business** runs multi-step tasks from Google Workspace. For example, ask it to gather action items from Gmail into Sheets for you to check. The global rollout began on 2026-12-09 and timing varies by account and organization. **Minis**, configurable agents for repeated tasks, are still in preview. ([Google Cloud documentation](https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent))

<small>Access checked · 2026-12-11 UTC</small>

<details markdown="1"><summary>Advanced office workflows and product-manager use</summary>

| Work | Safe first version | Automate later |
|---|---|---|
| Email triage | Export a few de-identified test messages. Only classify them and draft replies | Read the inbox once an administrator approves the source. Keep the Approval Gate before sending |
| Meetings → Action Items | Turn the transcript into a table with a quote in each row | Have the host confirm owners and due dates before it writes to the task system |
| Weekly report | A person supplies approved metrics. AI only lists the differences and to-dos | Pull data on a schedule, but keep the source links and the review before sending |
| Product requirements | Sort fictional feedback into problems, evidence, assumptions and next steps | Before connecting a ticket system, limit the projects, fields and actions it can use |
| Knowledge Base | Draft categories for a few documents first | Back up before changing labels in bulk, and spot-check for wrong categories |
</details>

## 🙋 Accounts, costs, and help

<details markdown="1"><summary>🔐 Account, data, permission, and cost checks</summary>

- Ask whether the organization approves the tool, account, region, and data use.
- Grant minimum permissions; approve reading and writing separately.
- Keep keys and passwords where the tool stores them, never in chats, documents or screenshots.
- Test with fictional/de-identified data and retain an Approval Gate for high-risk actions.
- Check the cost of plans, runs, models and storage. Set a budget alert.
- When you no longer need a workflow, stop it, revoke its connections and delete the test data.
</details>
<details markdown="1"><summary>🧯 Alternatives and troubleshooting</summary>

- Missing data: check that you can open the Source yourself. Then check the account, date range, sync and admin settings.
- Did processing the same notes twice give Lin two tasks to prepare the FAQs? Compare the owner, task and, if available, the meeting date or unique ID. Ask someone to confirm if you’re unsure. For automated tasks, check whether the action of adding a task fires the same trigger again.
- Invented Owner / Due date: require a Source sentence on every row. If something is missing, write Needs confirmation.
- Unsure about MCP: start with the App / Connector inside the service. Consider an MCP Server only when no ready-made connection does the job.
- Self-hosting is too much work: start with a cloud service your organization has approved. Self-hosting is not a shortcut to privacy or security.
</details>

## ✅ Completion check and next stop
- [ ] I can tie a decision to a quote and point out what still needs confirmation.
- [ ] I can tell when to use chat, connect a tool or automate a task.
- [ ] I checked permission to use the data. I can make the assistant wait for approval before changing anything.
- [ ] I know which tool I need for this task and which ones I can skip.

**On your phone?** The meeting notes lack a deadline. The messages in [A1](../tracks/personal/A1-read-messages.en.md) leave things out too. Can you spot what needs checking? For more emails, try [Compare quotes with an assistant](../CAPSTONE.en.md#track-a-project).

**Next stop: pick one.**

- You tidy up notes after every weekly meeting. [Turn the steps into a Skill](../tracks/personal/A3-save-the-method.en.md).
- You want it to start on its own every week. Do A3 first, then see [A4 Build a workflow](../tracks/personal/A4-every-sunday.en.md). It stops to ask you before sending anything.
- You want to connect company data. Ask [five questions](../stages/05-claude-code-ecosystem.en.md#before-you-connect) first. To connect it yourself, finish B1–B2 on Track B. Then practice a read-only connection in [B3](../stages/05-claude-code-ecosystem.en.md).
- You want to build a tool your colleagues can use too. Take Track C, starting with [C1](../stages/03-tool-use-and-hello-agent.en.md).
