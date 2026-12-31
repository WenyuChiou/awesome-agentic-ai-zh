> [繁體中文](./cli-agents-guide.md) | **简体中文** | [English](./cli-agents-guide.en.md)

# CLI 助手指南（CLI Agents）

> [← 回主路线](../README.zh-Hans.md) · [B1：想清楚](../tracks/cli/A1-cli-intro.zh-Hans.md)

想在终端里写程序？这里按用途比较 11 款命令行工具（CLI）。可以查官方文档，看看支持哪些模型、怎么登录、哪些操作能限制。

## 先分清楚：agent 不等于模型或 API

<table align="center">
<thead>
<tr><th scope="col">种类</th><th scope="col">它负责什么</th><th scope="col">例子</th><th scope="col">不要混淆</th></tr>
</thead>
<tbody>
<tr><th scope="row">LLM</th><td>生成文字、代码或工具调用</td><td>Claude、GPT、Gemini</td><td>模型不会自动拥有你电脑上的文件权限</td></tr>
<tr><th scope="row">Provider API</th><td>接收模型请求、验证身份并计费</td><td>Anthropic API、OpenAI API、Gemini API</td><td>程序通过它调用模型。要在终端下指令，还需要命令行工具</td></tr>
<tr><th scope="row">Router</th><td>把请求转接到多家 provider</td><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a></td><td>Router 不会代替 agent 管理文件或命令权限</td></tr>
<tr><th scope="row">Coding Agent / harness</th><td>在终端里读文件、编辑、执行命令并报告结果</td><td>Claude Code、Codex、OpenCode、Pi</td><td>它的 approval、sandbox 和 project trust 要另外确认</td></tr>
<tr><th scope="row">Local runtime</th><td>在本机加载并运行模型</td><td><a href="https://ollama.com/">Ollama</a></td><td>它可以供 agent 调用，但本身不是 coding agent</td></tr>
</tbody>
</table>

## 按你的场景找入口

<table align="center">
<thead>
<tr><th scope="col">你的条件</th><th scope="col">先查哪一类</th><th scope="col">要记录的差异</th></tr>
</thead>
<tbody>
<tr><th scope="row">已经有一家模型服务的账号</th><td>该生态的 CLI，例如 Claude Code、Codex 或 Antigravity CLI</td><td>登录流程、approval、sandbox、usage 页面</td></tr>
<tr><th scope="row">需要更换 provider</th><td>OpenCode、goose、Aider、Hermes Agent 或 Pi</td><td>支持的 endpoint、模型 ID、API key 存放位置</td></tr>
<tr><th scope="row">想把多个 provider 集中转接</th><td><a href="https://openrouter.ai/docs/faq">OpenRouter</a> 搭配一个 agent</td><td>实际路由到的 provider、数据政策、usage 和 billing</td></tr>
<tr><th scope="row">想在本机练习</th><td><a href="https://ollama.com/">Ollama</a> 搭配支持兼容 API 的 agent</td><td>模型是否在本机、agent 是否仍能执行 shell / 写文件</td></tr>
</tbody>
</table>

<a id="9-个-cli-工具"></a>
<a id="10-个-cli-工具"></a>
## 11 个 CLI 工具

以下工具资料直接展开。请把“查核日”与你的安装版本一起记下。官方资料查核日：**2026-08-30 UTC**。

> **稳定通道与局部查核（2026-10-11 UTC）：** 新手基线优先选官方 stable release。只有验证特定功能时，才在隔离 demo repo 中试用 alpha、preview 或 nightly；
> 先读 release notes、固定 exact version，并保留回退方式。官方发布页将 [Codex CLI `0.163.0-alpha.5`](https://github.com/openai/codex/releases/tag/rust-v0.163.0-alpha.5)
> 与 [Gemini CLI `0.65.0-nightly.20261010.g9b6e0265d`](https://github.com/google-gemini/gemini-cli/releases/tag/v0.65.0-nightly.20261010.g9b6e0265d) 标记为 pre-release，
> 两者都不作为稳定的新手入门基线。这里只局部核对发布通道；整张表最后一次完整查核仍为 2026-08-30 UTC。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具与学习资源">
<table align="center">
<thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle" width="80">官方模型生态</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Code</strong></div></td><td><div data-field="audience"><strong>适合：</strong> 想在终端使用 Anthropic 生态的人</div><div data-field="models"><strong>可用模型：</strong> Claude；Anthropic API</div></td><td><div data-field="auth"><strong>登录方式：</strong> Claude 账号或 Anthropic API key</div><div data-field="safety"><strong>先这样用：</strong> 拿练习文件夹试；照 <a href="../tracks/cli/A1-cli-intro.zh-Hans.md#switch-mode">B1</a> 切到改文件前先问你的模式</div><div data-field="status"><strong>状态：</strong> Anthropic 官方助手；也有桌面、IDE 和云端版</div><div data-field="sources"><strong>来源：</strong> <a href="https://code.claude.com/docs/en/overview">文档</a> · <a href="https://github.com/anthropics/claude-code">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> Codex CLI</strong></div></td><td><div data-field="audience"><strong>适合：</strong> 想在终端使用 OpenAI / ChatGPT 登录的人</div><div data-field="models"><strong>可用模型：</strong> GPT 系列；OpenAI API</div></td><td><div data-field="auth"><strong>登录方式：</strong> ChatGPT 登录或 OpenAI API key</div><div data-field="safety"><strong>先这样用：</strong> 用 workspace sandbox，请求自己审核（见下方）；先看 diff</div><div data-field="status"><strong>状态：</strong> OpenAI 开源的 terminal coding agent</div><div data-field="sources"><strong>来源：</strong> <a href="https://learn.chatgpt.com/docs/codex/cli">文档</a> · <a href="https://github.com/openai/codex">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> Antigravity CLI</strong></div></td><td><div data-field="audience"><strong>适合：</strong> 有个人 Google 账号的人</div><div data-field="models"><strong>可用模型：</strong> Gemini 为主；登录后用 <code>agy models</code> 查清单</div></td><td><div data-field="auth"><strong>登录方式：</strong> Google 账号，或在设置文件改用 Gemini API 密钥</div><div data-field="safety"><strong>先这样用：</strong> 先用 <code>agy --mode=plan</code>，只看不改</div><div data-field="status"><strong>状态：</strong> Google 官方终端助手，另有桌面版和<a href="https://antigravity.google/docs/mobile/overview/">手机 App</a></div><div data-field="sources"><strong>来源：</strong> <a href="https://antigravity.google/product/antigravity-cli">介绍</a> · <a href="https://antigravity.google/docs/cli/reference/">指令</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini CLI</strong></div></td><td><div data-field="audience"><strong>适合：</strong> 使用 Code Assist 或原有付费 API／Vertex AI 密钥的人</div><div data-field="models"><strong>可用模型：</strong> Gemini；Google AI API 或 Vertex AI</div></td><td><div data-field="auth"><strong>登录方式：</strong> 组织账号或适用的旧版密钥</div><div data-field="safety"><strong>先这样用：</strong> 使用 approval 模式；需要时明确开启 <code>--sandbox</code></div><div data-field="status"><strong>状态：</strong> Google 开源的 terminal agent</div><div data-field="sources"><strong>来源：</strong> <a href="https://geminicli.com/docs/">文档</a> · <a href="https://github.com/google-gemini/gemini-cli">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> Grok Build</strong></div></td><td><div data-field="audience"><strong>适合：</strong> 想试 Grok 官方终端助手，或原本用 Cursor CLI 的人</div><div data-field="models"><strong>可用模型：</strong> Grok，也能选其他家的模型；账号登录或 API key</div></td><td><div data-field="auth"><strong>登录方式：</strong> 首次交互时通过浏览器登录；CI 可用 <code>XAI_API_KEY</code></div><div data-field="safety"><strong>先这样用：</strong> 先用 demo repo；默认会自动放行它判断安全的操作，按 <code>Shift+Tab</code> 切到 <a href="https://docs.grok.com/build/features/permissions">Ask</a> 才会先问；不要复制 <code>~/.grok/auth.json</code></div><div data-field="status"><strong>状态：</strong> 官方开源 TUI coding agent；桌面版原名 Cursor</div><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/02-authentication.md">认证</a> · <a href="https://github.com/xai-org/grok-build">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> GitHub Copilot CLI</strong></div></td><td><div data-field="audience"><strong>适合：</strong> 已经有 GitHub Copilot 的人</div><div data-field="models"><strong>可用模型：</strong> GitHub Copilot 提供的模型；也能接自己的 API key 或 Ollama</div></td><td><div data-field="auth"><strong>登录方式：</strong> 用 <code>/login</code> 登录 GitHub 账号</div><div data-field="safety"><strong>先这样用：</strong> 用 demo repo；先按 <code>Shift+Tab</code> 切到 plan</div><div data-field="status"><strong>状态：</strong> GitHub 官方终端助手；VS Code 里也能用 Copilot</div><div data-field="sources"><strong>来源：</strong> <a href="https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli">文档</a> · <a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools">权限</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle" width="80">可换 provider</th><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> OpenCode</strong></div></td><td><div data-field="audience"><strong>适合：</strong> 需要在多个 provider 之间切换的人</div><div data-field="models"><strong>可用模型：</strong> 多个 provider；可以接 OpenRouter 或兼容 endpoint</div></td><td><div data-field="auth"><strong>登录方式：</strong> 根据 provider 设置 API key、OAuth 或环境变量</div><div data-field="safety"><strong>先这样用：</strong> 先检查 permission 设置；只在 demo repo 里试外部目录</div><div data-field="status"><strong>状态：</strong> 开源 terminal coding agent；<code>AGENTS.md</code> 优先，没有时才使用 <code>CLAUDE.md</code> 兼容 fallback</div><div data-field="sources"><strong>来源：</strong> <a href="https://opencode.ai/docs/providers/">provider</a> · <a href="https://github.com/anomalyco/opencode">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/goose.svg" alt="" width="24" height="24" align="absmiddle" /> goose</strong></div></td><td><div data-field="audience"><strong>适合：</strong> 需要 CLI、desktop 或 API，还想连接工具和数据源的人</div><div data-field="models"><strong>可用模型：</strong> 15+ provider，包括 Anthropic、OpenAI、Google、Ollama、OpenRouter</div></td><td><div data-field="auth"><strong>登录方式：</strong> provider API key，或部分已有订阅的 ACP 登录</div><div data-field="safety"><strong>先这样用：</strong> 先用低权限 extension 和 sandbox；不要连接 production 数据</div><div data-field="status"><strong>状态：</strong> AAIF 的开源本机 agent，提供 CLI、desktop、API</div><div data-field="sources"><strong>来源：</strong> <a href="https://goose-docs.ai/">文档</a> · <a href="https://github.com/aaif-goose/goose">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Aider</strong></div></td><td><div data-field="audience"><strong>适合：</strong> 希望用 git diff / commit 管理代码修改的人</div><div data-field="models"><strong>可用模型：</strong> 多家 cloud API、OpenRouter、OpenAI-compatible endpoint 和本地模型</div></td><td><div data-field="auth"><strong>登录方式：</strong> provider API key、配置文件或环境变量</div><div data-field="safety"><strong>先这样用：</strong> 先用干净的 demo repo；留意 Aider 的 git auto-commit 行为</div><div data-field="status"><strong>状态：</strong> 开源 terminal pair-programming 工具</div><div data-field="sources"><strong>来源：</strong> <a href="https://aider.chat/docs/">文档</a> · <a href="https://github.com/Aider-AI/aider">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/pi.svg" alt="" width="24" height="24" align="absmiddle" /> Pi</strong></div></td><td><div data-field="audience"><strong>适合：</strong> 想从小核心开始，用 extensions、skills 或 RPC 扩展的人</div><div data-field="models"><strong>可用模型：</strong> 订阅 provider、API key provider、自定义 provider；可以接本地 endpoint</div></td><td><div data-field="auth"><strong>登录方式：</strong> <code>/login</code> 或 provider API key</div><div data-field="safety"><strong>先这样用：</strong> Pi 没有内建 sandbox；使用 disposable repo 或容器，并人工审查命令</div><div data-field="status"><strong>状态：</strong> 可扩展的 minimal terminal coding harness</div><div data-field="sources"><strong>来源：</strong> <a href="https://pi.dev/docs/latest/providers">provider</a> · <a href="https://github.com/earendil-works/pi">repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><img class="aaz-brand-icon" src="../resources/ui/brands/hermes-agent.svg" alt="" width="24" height="24" align="absmiddle" /> Hermes Agent</strong></div></td><td><div data-field="audience"><strong>适合：</strong> 想在 terminal、desktop 或聊天平台使用同一个 agent 的人</div><div data-field="models"><strong>可用模型：</strong> Nous Portal、OpenRouter、Anthropic、Google 和其他 provider</div></td><td><div data-field="auth"><strong>登录方式：</strong> 用 <code>hermes model</code> 设置 API key 或 OAuth；Nous Portal 支持 OAuth</div><div data-field="safety"><strong>先这样用：</strong> 先在低风险 repo 中使用；逐项开启 skills、MCP 和 provider 权限</div><div data-field="status"><strong>状态：</strong> Nous Research 的开源 agent</div><div data-field="sources"><strong>来源：</strong> <a href="https://hermesagent.com/docs/integrations/providers/">provider</a> · <a href="https://github.com/NousResearch/hermes-agent">repo</a></div></td></tr>
</tbody>
</table>
</div>

<small>Google 账号适用范围核查 · 2026-12-16 UTC · Antigravity CLI、Grok Build、Copilot CLI 三行 · 2026-12-22 UTC</small>

<a id="openrouter-和-ollama-属于哪里"></a>
<details markdown="1">
<summary>OpenRouter 和 Ollama 属于哪里？</summary>

OpenRouter 是 Router，不列入上面的 11 个 coding CLI；它提供统一 API、provider routing 和集中 usage。Ollama 是 local runtime，不是 agent；它可以在 `http://localhost:11434/v1` 提供兼容 API，供 OpenCode、goose、Aider 或其他 client 使用。两者都不能取代 agent 的文件权限和 sandbox 设计。
</details>

<a id="permission-rules"></a>
## 在哪里设置权限？

写在规则文件的话只是提醒，助手可能漏看。要真的挡住，就用权限设置。每一款能设的不太一样，大致是哪些可以直接做、哪些要先问你、哪些不准做。打开你用的那一款，照官方说明设：

<ul>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Claude Code</strong>　<a href="https://code.claude.com/docs/en/permissions">权限设置</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Codex</strong>　<a href="https://learn.chatgpt.com/docs/permission-modes">权限模式</a> · <a href="https://learn.chatgpt.com/docs/agent-configuration/rules">指令规则</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Antigravity</strong>　<a href="https://antigravity.google/docs/permissions/">权限设置</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt="" width="24" height="24" align="absmiddle" /> <strong>Grok Build</strong>　<a href="https://docs.grok.com/build/features/permissions">终端</a> · <a href="https://docs.grok.com/build/agents-window/reference/permissions">桌面版</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>GitHub Copilot</strong>　<a href="https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools">Copilot CLI</a> · <a href="https://code.visualstudio.com/docs/agents/run/approvals">VS Code</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>OpenCode</strong>　<a href="https://opencode.ai/docs/permissions/">权限设置</a></li>
<li><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Gemini CLI</strong>　<a href="https://geminicli.com/docs/reference/policy-engine/">指令规则</a></li>
</ul>

<a id="prompt-在-cli-之间搬移时保留四件事"></a>
## 换一个 CLI，怎么试同一道题？

1. 先提交练习项目，用 `git log -1 --oneline` 记下起始编号。连同 `.git` 复制两份，各用一份。
2. 记下模型、提供商、登录方式、审批和文件权限。**不要记录或贴出密钥。**
3. 两边给相同的目标和可改的文件，先看做法再授权。`/login`、`/permissions` 只在支持时用。
4. 把编号填进 `git diff 起始编号` 比对修改，`git status --short` 看新文件。再比测试结果和未完成的事。

<details markdown="1">
<summary>展开规则文件、sandbox 和常见问题</summary>

- Claude Code 的项目规则是 `CLAUDE.md`，找不到时会改读 `AGENTS.md`（[2.1.277 版起](https://code.claude.com/docs/en/memory#agents-md) · 2026-12-31 UTC 核查）；Codex 使用 `AGENTS.md`。OpenCode 以 `AGENTS.md` 优先，没有时才使用 `CLAUDE.md` 兼容 fallback；不要把不存在的 `OPENCODE.md` 当作通用格式。
- Gemini CLI 的项目上下文和 `.gemini/` 设置以官方文档为准；`--sandbox`、approval mode 和 `--yolo` 的风险不同，第一次不要跳过确认。
- Codex CLI 0.180.0 起，有些允许修改文件的会话（`workspace-write`）会默认由 AI 审核请求。如果政策允许，在 `config.toml` 设置 `approvals_reviewer = "user"`，就由你审核需要批准的请求。[官方说明](https://learn.chatgpt.com/docs/agent-approvals-security#automatic-approval-reviews) · 2026-12-26 UTC 核查
- Pi 的 project trust 不是 sandbox，官方安全文档明确提醒它会以启动用户的权限运行；需要隔离时改用容器或其他 OS 层边界。
- Aider 官方文档说明编辑后的 git 集成和 auto-commit；先在干净的 demo repo 中观察，确认 commit 内容后再带入工作 repo。
- goose、Hermes Agent 和其他能连接 MCP / extension 的 agent，先开启一个低权限、只读的集成；不要把 Gmail、Slack 或 production DB 作为第一次外部连接。
- API key 只放在官方支持的 credential store 或环境变量中；不要放进 repo、prompt、截图或 issue。费用按当天的官方价格和实际 usage 计算，不要根据模型名称猜测。

<a id="官方查核入口2026-08-30-utc"></a>**官方查核入口（2026-08-30 UTC）**

- [Claude Code overview](https://code.claude.com/docs/en/overview) · [permissions](https://code.claude.com/docs/en/permissions)
- [GitHub Copilot CLI](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli) <small>2026-12-22 UTC</small>
- [OpenAI Codex CLI](https://learn.chatgpt.com/docs/codex/cli)
- [OpenCode](https://opencode.ai/docs/) · [权限设置](https://opencode.ai/docs/permissions/) · [canonical repository](https://github.com/anomalyco/opencode)
- [Antigravity CLI](https://antigravity.google/product/antigravity-cli) · 免费账号、Google AI Pro 和 Ultra 请用这个入口。[手机 App](https://antigravity.google/docs/mobile/overview/) <small>2026-12-26 UTC</small>
- [Gemini CLI](https://geminicli.com/docs/) <small>Google 账号适用范围核查 · 2026-12-16 UTC</small>
- [goose](https://goose-docs.ai/) · [canonical repository](https://github.com/aaif-goose/goose)
- [Aider](https://aider.chat/docs/)
- [Hermes Agent](https://hermesagent.com/docs/)
- [Grok Build](https://github.com/xai-org/grok-build) · [Cursor 改名说明](https://grok.com/news/cursor-is-now-grok-build)
- [Pi](https://pi.dev/docs/latest) · [canonical repository](https://github.com/earendil-works/pi)
- [OpenRouter FAQ](https://openrouter.ai/docs/faq) · [Ollama](https://ollama.com/)
</details>

<a id="回到-track-a"></a>
## 回到路线 B

- [B1](../tracks/cli/A1-cli-intro.zh-Hans.md) 想清楚，做草稿
- [B2](../tracks/cli/A2-cli-workflow.zh-Hans.md) 规则与 Skill
- [B3](../stages/05-claude-code-ecosystem.zh-Hans.md) 接工具
- [B4](../tracks/cli/code-and-test.zh-Hans.md) 串流程
- [B、C 共用](../stages/harness-and-loop.zh-Hans.md) 自动检查与 Loop
- [B5](../tracks/cli/A3-cli-production.zh-Hans.md) 考题与交付

> 维护原则：工具、登录、价格、sandbox 和 provider 都会变化；每次改表前重新查看官方文档，并更新查核日。这份表保持事实字段，不维护热门度或主观评分。
