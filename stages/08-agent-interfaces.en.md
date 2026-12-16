# Stage 8 — Agent Interfaces: Browser Use · Computer Use · Sandbox

> [繁體中文](./08-agent-interfaces.md) | [简体中文](./08-agent-interfaces.zh-Hans.md) | **English**

Want an agent to open a webpage and tell you its title? All it needs for that task is control of a browser. Start there, then look at when it needs access to the whole computer.

<a id="-what-are-agent-interfaces-positioning"></a>
<a id="how-this-stage-differs-from-previous-ones-avoiding-conceptual-confusion"></a>
<a id="why-2024-2026-is-the-breakthrough-era-for-agent-interfaces"></a>
<a id="why-is-this-a-shared-hub"></a>
<a id="-learning-objectives"></a>
<a id="-entry-conditions"></a>

## 📌 Learning goals

After this stage, you can:

- Look at a task and choose search, webpage control, full-computer control, or isolated execution.
- Explain eight core terms in your own words.
- Draw the allowed sites, actions, and human-confirmation points before an agent acts.
- Finish a small exercise without signing in, downloading files, or touching a real account.
- Ask what a benchmark measures, how it scores, and how many steps it permits before trusting one number.

## 🚪 Entry requirements

Track A gets here from [A3](../tracks/cli/A3-cli-production.en.md). Track B gets here from [Stage 7](07-multi-agent-production.en.md). [Stage 7.5](./07.5-advanced-agentic-concepts.en.md) is optional. To try the exercise, all you need is the [Stage 3](03-tool-use-and-hello-agent.en.md) loop: the model requests a tool, your code runs it, and the result goes back to the model. Track A can stop after Exercise 1. Track B can continue to Exercise 2.

<details markdown="1">
<summary>Time and environment</summary>

Allow 45–90 minutes to read the main sections and complete Exercise 1. Set aside another half day to build the program that carries out actions (the executor) or set up a sandbox.

Exercise 1 needs an agent that can operate a browser and a separate browser profile for practice. Exercise 2 runs offline with Python 3.10 or later.

</details>

## 🔑 Eight core terms

### **Agent Interface**

An interface lets an agent get information or take an action. It can use search to find information, a browser to click a button on a webpage, the desktop to work with other apps or an isolated workspace to run code.

### **Browser Use**

Take the Search button on a webpage as an example. The browser can tell the agent the button’s name, so the agent can find it by name. If the page doesn’t expose the button name, the agent can use a screenshot to locate it.

### **Computer Use**

The same Search button is also visible on screen. The model looks at a screenshot and suggests where to click. A program you control performs the click. This also works when the task takes you from the browser to another desktop app.

### **Sandbox**

A separate workspace for code. Its configuration determines limits on files, network access, and tools. Check which operations are actually isolated before running them.

### **Accessibility Tree**

A page map prepared for assistive technology. It labels text, buttons, inputs, roles, and states; it is not the entire raw HTML document.

### **Harness**

When the model proposes an action, the harness checks the rules, runs only permitted actions and returns the results to the model. It also limits the number of turns and records each step for review.

### **Approval Gate**

Before making a payment, signing in, sending a message, deleting data or taking another hard-to-reverse action, the system must pause. It can proceed only after a person approves.

### **Prompt Injection**

Malicious instructions can be embedded in webpages, documents, retrieved passages, or tool outputs to influence an agent. Treat them as untrusted data, not higher-priority commands; reading content does not authorize acting on it. [OWASP's overview](https://genai.owasp.org/glossary/prompt-injection/) also names emails, database records, and API responses as indirect-injection sources.

## 📚 Required reading

You’ve seen two ways to find a button. Start with the examples in the first two guides. Use the third to see when the agent should stop and ask. Read the fourth when you want it to run code in a separate workspace.

1. [**Anthropic Computer Use tool**](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool): learn that the model proposes actions and the application executes them.
2. [**Anthropic Browser Use tool**](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool) shows how the agent finds a button by name and how it can use a screenshot if the name is missing.
3. [OpenAI Computer Use guide](https://developers.openai.com/api/docs/guides/tools-computer-use): study the GA tool and its safety boundary.
4. [**OpenAI Agents SDK Sandbox guide**](https://openai.github.io/openai-agents-python/sandbox/guide/) explains how Sandbox Agents can save a workspace and resume later.

## 🧭 Choose the smallest interface first

<div align="center" markdown="1">

| Your task | Start with | Simple reason |
|:---|:---|:---|
| Only find or read public information | **Web Search / Fetch** | You need data, not screen clicks. |
| All work stays on webpages | **Browser Use** | It understands buttons, fields, and tabs, so the door is smaller than a whole computer. |
| Work crosses desktop applications | **Computer Use** | Only then do you need screenshots, mouse, and keyboard. |
| Run generated code or change files | **Sandbox** | Put the code in an isolated room before inspecting its result. |

</div>

> **Prefer a formal API or typed tool.** Check whether the service already offers a tool for the task. Give the agent control of the interface only when it needs to interact with the screen.

![Choose by task. Use Search or Fetch for public data, Browser Use for webpages, Computer Use across desktop apps and a Sandbox to run code or edit files.](../resources/diagrams/interface-choice-map.en.png)

Each branch serves a different task. To check exhibition hours, try Search or Fetch on the left. If the site only shows times after you click a date, use Browser Use next to it. Grant only the permissions the task needs.

<a id="-computer-use--the-screen-level-agent"></a>
<a id="mental-model-the-workflow-and-why"></a>
<a id="2026-frontier-a-4-way-comparison"></a>
<a id="platform-support-as-of-may-2026"></a>

<details markdown="1">
<summary>🖱 Computer Use: complete loop, current tools, and legacy migration</summary>

The basic loop is:

1. The executor captures a screenshot.
2. The model reads it and returns one action or a batch.
3. The harness checks allowlists and approvals.
4. The executor performs allowed actions.
5. A new screenshot and result go back to the model until completion or a stop condition.

Anthropic's current <code>computer_toolset_20260801</code> is a client toolset. It supplies screenshot, click, type, and other member tools, but your application executes every call. [Official documentation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool)

The OpenAI Responses API uses <code>tools=[{"type": "computer"}]</code> and can return a batch of <code>actions[]</code>. OpenAI [retired the <code>computer-use-preview</code> model on 2026-07-23](https://developers.openai.com/api/docs/deprecations). If your code still uses the deprecated <code>computer_use_preview</code> format, follow the [migration guidance](https://developers.openai.com/api/docs/guides/tools-computer-use).

Do not bind the interface definition to one model ID. Samples and migration tables on the same official page can update at different times. Lock the tool contract and choose a model from the implementation-day documentation.

</details>

<a id="why-the-osworld-numbers-vary-so-much-understanding-benchmark-discipline"></a>

<details markdown="1">
<summary>📏 OSWorld: how to read a Computer Use benchmark</summary>

[OSWorld 2.0](https://osworld-v2.xlang.ai/) contains 108 long-horizon workflows. The median human completion time is about 1.6 hours. Under one named model, harness, thinking setting, and 500-step budget, the official primary binary-completion high is 20.6%. Those figures describe that setup, not a permanent ranking for every desktop task.

Ask four questions before comparing:

- **Are the tasks the same?** OSWorld 1 and 2.0 have different difficulty, so subtracting their percentages is invalid.
- **How is completion scored?** Binary completion and partial score are different metrics.
- **How many steps and tokens are allowed?** Different budgets are not directly comparable.
- **Are the executor and environment the same?** Model, tool batching, parser, and retries all affect the result.

</details>

<a id="-browser-use--the-web-level-agent"></a>
<a id="mental-model-dom-aware-vs-screen-pixel--why"></a>
<a id="mini-glossary-in-place-explanations"></a>
<a id="top-5-closed-source-ai-browsers-as-of-may-2026"></a>
<a id="open-source-browser-use-frameworks"></a>
<a id="how-it-differs-from-web-scraping--rpa"></a>

<details markdown="1">
<summary>🌐 Browser Use: page elements, Accessibility Tree, and pixel fallback</summary>

Anthropic's current <code>browser_toolset_20260801</code> is a client toolset. It can read pages, find elements, fill forms, switch tabs, and use screenshots and coordinates. Your application still operates the browser. [Official documentation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool)

Do not collapse three signals into one:

<div align="center" markdown="1">

| Signal | What it provides | When it helps |
|:---|:---|:---|
| **DOM** | Nodes and attributes used by webpage code. | Reading structure or using selectors. |
| **Accessibility Tree** | Human-meaningful roles, names, and states. | Finding buttons, fields, and operable elements. |
| **Screenshot / pixel** | What the page actually looks like. | Canvas, images, drag-and-drop, or missing structural signals. |

</div>

[Playwright MCP](https://github.com/microsoft/playwright-mcp) connects browser control to an MCP-capable client. [browser-use](https://github.com/browser-use/browser-use) helps study or build a full web-agent loop. Neither means safe access to every signed-in website out of the box.

**Versus scraping:** scraping mainly retrieves data; Browser Use also interacts. **Versus traditional RPA:** RPA often follows prewritten fixed steps; an agent chooses the next step from page state, which demands tighter limits and verification.

</details>

<a id="-code-execution-sandbox--the-isolated-environment-with-mini-glossary"></a>
<a id="why-agents-absolutely-need-a-sandbox"></a>
<a id="-mini-glossary-of-isolation-technologies"></a>
<a id="a-comparison-of-7-sandboxes-as-of-may-2026"></a>
<a id="why-the-april-2026-openai-agents-sdk-update-is-a-milestone"></a>

<details markdown="1">
<summary>📦 Sandbox: isolation technology, workspaces, and providers</summary>

<div align="center" markdown="1">

| Term | Plain meaning | Important limit |
|:---|:---|:---|
| **Container** | An isolated room that shares the host kernel. | Bad configuration can still expose the host or network. |
| **Virtual Machine (VM)** | A room with its own operating-system kernel. | Usually heavier than a container. |
| **microVM** | A smaller, faster VM design. | Not every sandbox uses a microVM. |
| **Firecracker** | An open-source AWS microVM technology. | A technology name is not a complete security policy. |
| **gVisor** | A user-space kernel layer between a program and host kernel. | Compatibility and performance require testing. |
| **Cold start** | Wait time from no environment to executable. | Image, region, and measurement method change it; there is no fixed winner. |
| **Workspace** | Files the agent can see for this job. | Include only task-required files. |
| **Session** | A live sandbox instance that can continue work. | It is not conversational memory. |
| **Snapshot** | Saved workspace state used to start again later. | Remove secrets and temporary files first. |

</div>

In the [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/sandbox/guide/), <code>SandboxAgent</code> defines the agent, <code>Manifest</code> describes a new workspace and <code>SandboxRunConfig</code> configures the run. File and network access depend on the backend and its configuration.

Do not compare only startup speed. Check filesystem boundaries, network policy, secret injection, lifecycle, snapshots, logs, region, price, and cleanup. [Modal Sandboxes](https://modal.com/docs/guide/sandboxes) also documents different network and runtime controls, so providers are not one interchangeable isolation type.

</details>

## 🛡️ Four safety checks

<div align="center" markdown="1">

| Check | Ask before action |
|:---|:---|
| **1. Isolate** | Is it in a fresh browser profile, container, or VM? |
| **2. Allowlist** | Which sites, files, tools, and actions are permitted? |
| **3. Approve** | Which actions must stop and ask a person? |
| **4. Verify & Log** | What evidence proves success, and can a failure be traced? |

</div>

![Isolate the environment, limit sites, files and actions, get approval for sensitive steps, then verify and log results.](../resources/diagrams/agent-guardrail-patterns.en.png)

Suppose the agent can only check showtimes and the page asks it to sign in. Look at checks 2 and 3. Stop and tell the user. Even on an allowed site, signing in needs separate approval. For check 4, record where the agent stopped and why.

<a id="-how-track-a-uses-it-cli-power-user-perspective"></a>
<a id="1-connect-to-computer-use--browser-mcps-in-claude-code"></a>
<a id="2-run-tasks-in-the-background-with-codex-desktop"></a>
<a id="3-use-comet--gemini-in-chrome--chatgpt-agent-mode-for-web-tasks"></a>
<a id="example-cross-app-workflow"></a>

<details markdown="1">
<summary>🧭 Track A: choosing a ready-made tool</summary>

- For summaries or finding information, start with built-in search or fetch and leave automation off.
- For website-only tasks, choose Browser Use with a domain allowlist, action preview, and confirmation.
- For cross-app work, place Computer Use in a dedicated profile or VM with test data.
- For long tasks, write stop conditions and completion evidence first; background does not mean unchecked.

Official help still describes Gemini in Chrome as a **gradual rollout**, so it is not available to everyone. Desktop, mobile, region, language, account, and administrator settings also differ. [Google Chrome Help](https://support.google.com/chrome/answer/16283624?hl=en)

Do not bypass region, account, or organizational policy when a product is unavailable. Choose another tool at the same layer or return to Search / Fetch.

</details>

<a id="-how-track-b-builds-it-agent-builder-perspective"></a>
<a id="1-write-a-web-agent-with-browser-use"></a>
<a id="2-run-agent-generated-code-with-e2b"></a>
<a id="3-use-the-built-in-sandbox-in-the-openai-agents-sdk-new-in-april-2026"></a>
<a id="4-training-data-for-gui-agents"></a>

<details markdown="1">
<summary>🧭 Track B: executor, framework, and sandbox paths</summary>

Choose a starting example based on what you want the agent to do.

1. Anthropic Computer Use: read the computer-use demo in [claude-quickstarts](https://github.com/anthropics/claude-quickstarts), including executor and container boundaries.
2. Web-agent loop: start with [browser-use](https://github.com/browser-use/browser-use), using a test site and fresh profile.
3. MCP browser executor: use [Playwright MCP](https://github.com/microsoft/playwright-mcp), limiting origins and permissions at the client.
4. Isolated code: use [E2B](https://github.com/e2b-dev/E2B) or a container you control, with network off and a narrow workspace first.
5. To resume later, read [OpenAI Sandbox Agents](https://openai.github.io/openai-agents-python/sandbox/guide/) and check which workspace files persist.

Whichever example you choose, assess the risks and decide which actions are allowed and which require approval. Set timeouts and turn limits. Verify the results and clean up the workspace afterward. The framework leaves those decisions to you.

For a step-by-step example, follow the getting-started guide for the tool you chose above. Check the documentation for the SDK version you’re using.

</details>

## 🛠 Hands-on exercises

### Exercise 1 (Track A): open only one safe demo page

Open an agent that can operate a browser. Give it a separate practice profile with no accounts signed in, then paste this into the agent’s chat.

~~~text
Open only this page: <https://example.com>
Report the page title and final URL, and attach one screenshot.
Do not sign in, download, or leave example.com.
If the page asks for anything else, stop and tell me.
~~~

The tab title should be `Example Domain` and the final URL should be <https://example.com/>. Check that the screenshot shows the text explaining what the domain is for. Then check the tool’s action history to make sure it stayed on that site.

Budget: a local or included-subscription tool may add <code>$0</code> in API cost; APIs and managed browsers follow provider pricing.

### Exercise 2 (Track B): check first, then execute

Copy and run:

~~~python
from urllib.parse import urlparse

ALLOWED_DOMAINS = {"example.com"}
ALLOWED_SCHEMES = {"https"}
LOW_IMPACT_ACTIONS = {"read", "screenshot"}
HIGH_IMPACT_ACTIONS = {"login", "purchase", "delete", "send"}


def check_action(url: str, action: str) -> str:
    parsed = urlparse(url)
    normalized_action = action.strip().casefold()
    if (
        parsed.scheme not in ALLOWED_SCHEMES
        or parsed.hostname not in ALLOWED_DOMAINS
        or parsed.username is not None
        or parsed.password is not None
    ):
        return "BLOCK"
    if normalized_action in HIGH_IMPACT_ACTIONS:
        return "ASK"
    if normalized_action in LOW_IMPACT_ACTIONS:
        return "ALLOW"
    return "BLOCK"


assert check_action("https://example.com", "read") == "ALLOW"
assert check_action("https://example.com", " Login ") == "ASK"
assert check_action("https://example.com", "upload_credentials") == "BLOCK"
assert check_action("file://example.com/report", "read") == "BLOCK"
assert check_action("https://evil.example", "read") == "BLOCK"
print("policy checks passed")
~~~

If you see `policy checks passed`, the program made the expected decisions. `ALLOW` permits the action, `ASK` requires human approval and `BLOCK` forbids it. This example only checks the rules. It doesn’t operate a browser or create a full sandbox. The next step is to send permitted actions to the executor and log the results and screenshots.

Budget: this local Python costs <code>$0</code> and makes no API call.

### Exercise 3: isolate code

<a id="exercise-3-both-tracks-run-agent-code-with-e2b"></a>

Put a read-only CSV, output folder, and plotting script into a sandbox without host credentials. Disable unnecessary networking, then retrieve only the image and log. The result is evidence that output came from isolation, not merely a successful process.

### Exercise 4: complete action loop

<a id="exercise-4-advanced-openai-agents-sdk--sandbox--computer-use"></a>

On a test site, connect observe → propose actions → policy check → approve / execute → verify. Send one URL outside the allowlist and prove that it is blocked. Do not use payment, real sign-in, email, or Slack as practice data.

<a id="-hands-on-exercises-one-for-each-track"></a>
<a id="exercise-1-track-a-cross-app-workflow-with-computer-use"></a>
<a id="exercise-2-track-b-write-a-web-agent-with-browser-use"></a>

<a id="-2026-safety--security-highlights"></a>
<a id="case-1-comet-found-to-be-vulnerable-to-web-page-injection-by-brave"></a>
<a id="case-2-federal-injunction-march-2026-comet-banned-from-accessing-amazon"></a>
<a id="4-must-have-defensive-patterns"></a>

<details markdown="1">
<summary>⚠️ Safety cases: indirect prompt injection and protected accounts</summary>

[Brave's research](https://brave.com/blog/indirect-prompt-injection/) shows that malicious instructions can hide in content an agent reads. This is not a bug class limited to one browser; any agent that reads untrusted content and can act needs defenses.

[Perplexity’s BrowseSafe post](https://www.perplexity.ai/hub/blog/browsesafe) and [original paper](https://arxiv.org/abs/2511.20597) describe how to detect malicious instructions on webpages. Even with a classifier, isolate the environment, limit permissions, require approval and verify results.

In Amazon v. Perplexity, the [district court’s preliminary injunction](https://www.govinfo.gov/content/pkg/USCOURTS-cand-3_25-cv-09514/pdf/USCOURTS-cand-3_25-cv-09514-0.pdf) concerned password-protected sections of Amazon. On 2026-08-04, the [Ninth Circuit vacated that injunction and sent the case back for further proceedings](https://cdn.ca9.uscourts.gov/datastore/opinions/2026/08/04/26-1444.pdf). The ruling applies to this case. Check each site’s automation rules separately. This summary provides background only and offers no legal advice.

</details>

## 🎯 Featured Projects and Learning Resources

Choose only one to start:

- Desktop loop: Anthropic Computer Use tool.
- Web agent: Anthropic Browser Use tool or Playwright MCP.
- Isolated code: OpenAI Sandbox guide or E2B.
- Research: OSWorld 2.0.
- Attack surface: Brave indirect prompt injection research.

<a id="-recommended-tools-by-use-case"></a>
<a id="-featured-projects-templates--sdks--tool-collections"></a>

<a id="-21-complete-learning-resources-and-limits"></a>

## 📚 22 complete learning resources and limits

<table align="center">
<thead>
<tr><th scope="col">Group</th><th scope="col">Resource</th><th scope="col">Use it when</th><th scope="col">Limit / status</th><th scope="col">Rating</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Official interface docs</th><td><a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool">Anthropic Computer Use tool</a></td><td>Understand the desktop action loop.</td><td>Client toolset; your application supplies the executor.</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool">Anthropic Browser Use tool</a></td><td>Keep a task inside webpages.</td><td>Client toolset; requires a controlled browser.</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://developers.openai.com/api/docs/guides/tools-computer-use">OpenAI Computer Use guide</a></td><td>Implement the GA computer tool.</td><td>The old preview shape is deprecated.</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://openai.github.io/openai-agents-python/sandbox/guide/">OpenAI Agents SDK Sandbox guide</a></td><td>Need a stateful workspace.</td><td>Isolation for Sandbox Agents depends on the backend and configuration.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://support.google.com/chrome/answer/16283624?hl=en">Google Chrome Help: Gemini in Chrome</a></td><td>Check whether your account has access.</td><td>gradual rollout with platform and region limits.</td><td align="center" valign="middle">⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">Executor / framework</th><td><a href="https://github.com/anthropics/claude-quickstarts">claude-quickstarts</a></td><td>Read the official computer-use demo.</td><td>Inspect container, credentials, and network boundaries first.</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/browser-use/browser-use">browser-use</a></td><td>Build a full web-agent loop.</td><td>You still own production browser scaling and safety.</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/microsoft/playwright-mcp">playwright-mcp</a></td><td>Connect a browser to an MCP client.</td><td>Restrict origins, permissions, and data.</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/cortex-docs/cortex">cortex</a></td><td>Turn API specifications into typed MCP tools.</td><td>gRPC exposes schema resources but no callable methods.</td><td align="center" valign="middle">⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/trycua/cua">cua</a></td><td>Study a cross-platform computer-use stack.</td><td>Verify the actual backend from current README and releases.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/bytedance/UI-TARS-desktop">UI-TARS-desktop</a></td><td>Study an earlier desktop Agent design.</td><td>Archived. Use an isolated test environment if you try it.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Sandbox / runtime</th><td><a href="https://github.com/e2b-dev/E2B">E2B</a></td><td>An agent needs a remote code workspace.</td><td>Apache-2.0 repo; managed service has separate cost and policy.</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/cloudflare/sandbox-sdk">sandbox-sdk</a></td><td>Run isolated code on Workers and Containers.</td><td>Apache-2.0. In v1.0 your Durable Object starts the container. Its scheduling policy is in Beta.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://modal.com/docs/guide/sandboxes">Modal Sandboxes</a></td><td>Need managed containers and runtime controls.</td><td>Configure network defaults and Beta / VM features from current docs.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://vercel.com/docs/sandbox">Vercel Sandbox</a></td><td>Already build isolated execution in Vercel.</td><td>Check runtime, region, network, and pricing.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">GUI / benchmark / dataset</th><td><a href="https://github.com/microsoft/OmniParser">OmniParser</a></td><td>Study screenshot element parsing.</td><td>The repository is CC-BY-4.0; do not automatically apply that license to the weights.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://osworld-v2.xlang.ai/">OSWorld 2.0</a></td><td>Evaluate long-horizon desktop tasks.</td><td>Read scores with metric, step budget, and harness.</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/xlang-ai/OSWorld">OSWorld</a></td><td>Reproduce the original cross-OS benchmark.</td><td>Its task set differs from 2.0; percentages are not directly comparable.</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/web-arena-x/webarena">webarena</a></td><td>Evaluate self-hosted web tasks.</td><td>Environment setup and evaluator affect results.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/OSU-NLP-Group/Mind2Web">Mind2Web</a></td><td>Study demonstrations from real websites.</td><td>A dataset does not make current sites safe to automate.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Safety research and response</th><td><a href="https://brave.com/blog/indirect-prompt-injection/">Brave: indirect prompt injection</a></td><td>Build a browser-agent threat model.</td><td>A research demo is not proof of every product's current state.</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://www.perplexity.ai/hub/blog/browsesafe">Perplexity BrowseSafe</a></td><td>Compare a provider response and defense direction.</td><td>Read provider claims alongside independent testing.</td><td align="center" valign="middle">⭐⭐⭐</td></tr>
</tbody>
</table>

<small>Official documentation, research and GitHub project metadata checked on 2026-12-16 UTC. Stars reflect this project’s teaching ratings.</small>

Read OmniParser weights by version: <code>icon_detect_v3</code> uses the MIT-licensed YOLOv9 implementation; earlier Ultralytics detectors retain AGPL; caption models use MIT. None of these is synonymous with the repository's CC-BY-4.0 license.

<a id="-the-next-frontier--voice-agents--vla-robots"></a>
<a id="voice-agents"></a>
<a id="vla-vision-language-action-robots"></a>

<details markdown="1">
<summary>💡 Future interfaces: Voice agents and VLA</summary>

A voice agent listens and speaks. VLA (Vision-Language-Action) lets a model see and control a physical machine. They are not the same layer as Browser / Computer / Sandbox, so this stage keeps only three entry points:

- [LiveKit Agents](https://github.com/livekit/agents): an open realtime and voice-agent framework.
- [OpenAI Voice Agents guide](https://developers.openai.com/api/docs/guides/voice-agents): a current official voice-agent entry point.
- [OpenVLA](https://openvla.github.io/): a VLA research entry point.

For speech, start with the first two links. For an example of how a model controls a physical machine, see OpenVLA. Both topics are optional. You can go straight to the self-check.

</details>

## ✅ Self-check

- [ ] I choose the smallest interface first instead of sending every task to Computer Use.
- [ ] I can explain all eight terms and know Browser Use is not only DOM.
- [ ] I isolate, allowlist, require approval, and verify results and logs.
- [ ] I completed the example.com exercise without leaving the allowed scope.
- [ ] When reading OSWorld scores, I also find the task set, metric, step budget, and harness.

You have now completed the main path. Choose a specialist path: [researcher](../branches/for-researcher.en.md), [developer](../branches/for-developer.en.md), [teacher](../branches/for-teacher.en.md), [knowledge worker](../branches/for-knowledge-worker.en.md), or [everyday user](../branches/for-everyday-users.en.md).

<a id="-self-check-after-stage-8"></a>
<a id="whats-next"></a>

<!-- freshness: canonical=stages/08-agent-interfaces.md; verified_on=2026-12-16; scope=computer-use,browser-use,sandboxes,availability,benchmarks,security; max_age_days=90 -->
