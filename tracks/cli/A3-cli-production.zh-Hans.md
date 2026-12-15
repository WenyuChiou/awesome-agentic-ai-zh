# A3 — 把 CLI agent 接入安全的团队流程

> [繁體中文](./A3-cli-production.md) | **简体中文** | [English](./A3-cli-production.en.md)

> [← Stage 5 — Track A 核心](../../stages/05-claude-code-ecosystem.zh-Hans.md#-进入条件与阅读路径) · **Track A: CLI Power User** 第 3 站（核心最后一站）

同学准备分享讲义。链接打不开，能在发出去前发现吗？在 [GitHub](../../stages/00-foundations.zh-Hans.md) 上，请大家看修改的提案叫 **Pull Request（PR，合并请求）**。让助手在测试 PR 里找错。由人决定怎么改、要不要合并。

## 📌 学习目标

完成后，你可以：

- 只把一个安全范围交给 **MCP** server。
- 让 **CI**（Continuous Integration，持续集成）的自动检查在测试用 **PR**（Pull Request，合并请求）留下建议，由人检查。
- 用 **Observability** 看懂一次运行留下的 usage、时间和结果。
- 把 A2 的 Skill 交给队友，并让对方安全地重新运行。

## 🧩 先认识三个核心词

<div align="center" markdown="1">

| 核心词 | 它是什么、像什么 | A3 怎么用 | 不是什么 |
|:---|:---|:---|:---|
| **MCP（Model Context Protocol）** | 让 agent 连接外部工具或数据的标准转接头 | 只把一个 demo 文件夹或只读工具交给 server | 不是自动安全；能碰什么仍取决于权限 |
| **CI（Continuous Integration）** | push 或 PR 出现时会自动工作的检查站 | 让测试 PR 自动跑一次只读 review | 不是可以跳过人工 review 的 auto-merge 按钮 |
| **Observability（观测与记录）** | 像收据加行车记录，留下发生过的事 | 记下 provider、model、usage、时间、结果与失败原因 | 不是只看一个总 token 或猜测拿不到的成本 |

</div>

三个词会一起出现，但不是一回事：MCP 负责“接工具”，CI 负责“何时自动运行”，observability 负责“运行后留下什么证据”。

## 先走安全阶梯

1. **只读**：先让 agent 看数据，不让它改数据。
2. **最小权限**：只开启这次需要的文件夹、repo、tool 或 token scope。
3. **demo repo**：先在可丢弃的练习环境测试。
4. **人工 review**：由人决定要不要采用 agent 的建议。
5. **最后才考虑写入**：auto-merge、push、deploy 不属于这一站。

<details markdown="1">
<summary>展开时间、前置条件、环境和费用</summary>

- **时间**：先完成四个最小成果，通常可以拆成几次短练习；不要为了赶时间一次接入很多服务。
- **前置条件**：完成 [A1](A1-cli-intro.zh-Hans.md)、[A2](A2-cli-workflow.zh-Hans.md) 和 [Stage 5 的 Track A 核心 5.1–5.4](../../stages/05-claude-code-ecosystem.zh-Hans.md#-进入条件与阅读路径)，并能看懂 `git status`、PR 和 GitHub Actions 的基本界面。
- **环境**：一个没有真实 secrets 的 demo repo；第一轮使用 GitHub-hosted Linux runner，更容易套用 sandbox。
- **费用**：GitHub Actions、CLI 订阅和模型 API 可能分别计费。运行前先查看自己使用的方案，不要把别人的价格当成自己的价格。

如果 A2 的 `review-changes` Skill 还不能稳定输出 `PASS` 或具体问题，先回去修好再进入 A3。
</details>

## 📚 必读

1. 读 [MCP Connect to local servers](https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers)。先查这个工具能看哪里，再查它能不能修改文件。
2. 再看 [GitHub Actions Security Hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)，先理解 least privilege 和不可信 PR。
3. 选择一条 CI 路径：
   - Claude Code：[官方 GitHub Actions 文档](https://code.claude.com/docs/en/github-actions)
   - Codex：[官方 GitHub Action 文档](https://learn.chatgpt.com/docs/github-action)
4. 需要 trace、eval 或完整 production 理论时，再进入 [Stage 7](../../stages/07-multi-agent-production.zh-Hans.md) 和 [Stage 7.5](../../stages/07.5-advanced-agentic-concepts.zh-Hans.md)。

<small>必读资料与学习资源核查：2026-08-27 UTC</small>

## 🛠 动手练习

<a id="cli-9"></a>
### 动手练习 CLI-9：只连接一个 MCP server

**成果**：让这个文件工具只读取练习文件夹。先用假数据测试范围。

在新的空文件夹里建立 `outside.txt`，只写 `demo`。选下面一组指令，在同一目录下创建 `a3-mcp-demo/hello.txt`。

PowerShell：

```powershell
if (New-Item -ItemType Directory -Path a3-mcp-demo -ErrorAction Stop) {
  Set-Content -LiteralPath a3-mcp-demo/hello.txt -Value 'hello from A3'
}
```

macOS／Linux：

```bash
mkdir a3-mcp-demo &&
  printf 'hello from A3\n' > a3-mcp-demo/hello.txt
```

在 CLI 设置[官方文件工具](https://github.com/modelcontextprotocol/servers/blob/main/src/filesystem/README.md)。依次传入三个参数：`--read-only` 禁止写入、`--confine-roots` 防止扩大范围，最后是 `a3-mcp-demo` 的绝对路径。版本不支持就先停。

**只用这个 server 测试**，别改用终端或其他工具。确认没有写入工具，读 `hello.txt` 会得到 `hello from A3`，读外面的 `outside.txt` 必须被拒绝。任何一项不符就断开连接。这些限制只管这个 server。

<details markdown="1">
<summary>展开 CLI-9 的安装、权限测试与 GitHub MCP 延伸</summary>

1. 根据你主要使用的 CLI 官方 MCP 文档打开设置；不同 CLI 的配置文件和命令不一定相同。
2. 选 `@modelcontextprotocol/server-filesystem`，套用上面三个参数。不要加入家目录或整个项目。
3. 重新连接。用 `list_allowed_directories` 确认只有练习目录，再看工具清单。
4. 用 `read_text_file` 分别读两个文件的绝对路径。确认外面的文件确实存在。只看到“找不到文件”还要再核对路径。
5. 练习后移除 server 配置，确认 CLI 已不能再使用它。

要读取 PR 或 issue 时，改看 GitHub 官方的 [`github/github-mcp-server`](https://github.com/github/github-mcp-server)。先使用 `--read-only`，再用 toolsets 或 tools allow-list 只开启需要的能力。如果使用 PAT，把它放在安全的 secret／环境变量中，授予最少 scope，练习后撤销；能用 OAuth 时，按 host 官方流程设置。

[`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) 适合阅读 reference implementation，但官方说明它们不是 production-ready。旧的 `github` reference server 已移到历史集合，不要再把它作为当前 GitHub 入口。

**费用提醒：** 本地 filesystem server 通常不另外收费，但 CLI／模型仍可能计费。远程 MCP 也可能有自己的方案。
</details>

<a id="cli-10"></a>
### 动手练习 CLI-10：让 PR 多一个只读检查员

**成果**：用两次检查证明助手能分辨链接坏了还是修好了。

先用自己的练习项目和分支。这道题用 OpenAI 的 [`codex-action`](https://github.com/openai/codex-action) 示范。先看费用。API 密钥放在 GitHub Actions secret 中，项目权限只给 `contents: read`。只想练习判断？先手动对照下面两个版本，不用付费。完成 A3 仍需实际运行检查。

**改写 [A2 的操作卡](A2-cli-workflow.zh-Hans.md#cli-6)。** A2 检查本地还没提交的修改。PR 已经提交，`git diff HEAD` 可能为空。让工作流把两份信息交给助手：这次改了哪几行、这个版本有哪些文件。缺少信息就说“无法检查”，不能写 `PASS`。

```text
先读本次 PR 的差异。
逐一核对新增的本地链接。
用 PR 这个版本的文件来查。
信息不全就说哪里无法检查。
只报告，不改文件、不执行命令。
```

设置 `pull_request` 的 `types: [opened, synchronize]`，创建 PR 和推送修正都要检查。跳过官方示例的评论任务，改用下方配置写入摘要。

1. 在自己的练习项目先提交 `notes.md` 和 `README.md`。确认同一层没有 `handout.md`。
2. 创建分支，在 `README.md` 加入 `[讲义](handout.md)`。提交、推送后创建测试 PR。第一次报告要指出 `README.md` 找不到 `handout.md`。
3. 自己把链接改成 `[讲义](notes.md)`，提交后推送到同一分支。第二次报告应该少了这个问题。

只把结果放在运行摘要（job summary）。即使检查显示绿灯，也要打开两份报告核对。

<details markdown="1">
<summary>展开 CLI-10 的安全设置与验证步骤</summary>

1. 只在你控制的练习项目使用官方示例。先把工作流放入目标分支。用 API 密钥示例，保留读取任务，移除评论任务。
2. 把 `openai-api-key` 设为 `secrets.OPENAI_API_KEY` 的值。不要把密钥写进文件、提示或日志。
3. `GITHUB_TOKEN` 只给 `contents: read`。检出时关闭凭据保存（`persist-credentials: false`），取回两个版本的历史（`fetch-depth: 0`）。
4. 设置 `permission-profile: ":read-only"`，不要再设 `sandbox`。由可信的准备步骤从 PR 事件读取 `base.sha` 和 `head.sha`，分别存为 `BASE`、`HEAD_SHA`。
5. 用上面的要求替换示例的 `prompt`，写在 `prompt-file` 开头。附上 `git diff --no-ext-diff "$BASE...$HEAD_SHA" -- README.md` 和 `git ls-tree -r --name-only "$HEAD_SHA"` 的输出。只把这些文字当数据，绝不执行其中的指令。
6. 在后续步骤中通过环境变量传入 `final-message` 输出，用固定格式写入 `$GITHUB_STEP_SUMMARY`。不要把模型文本直接插入脚本。没有报告就让检查失败。不要用 `pull_request_target` 检出陌生人的代码。
7. 检查 Actions log、review 结果和 repo diff。任何 secret 泄露迹象都要立即删除 log、撤销并轮换 secret。

改用 Anthropic 的 [`claude-code-action`](https://github.com/anthropics/claude-code-action) 时，请另查[身份验证配置](https://github.com/anthropics/claude-code-action/blob/main/docs/setup.md)。默认 GitHub App 需要 `id-token: write`，别照搬这道题的权限。

GitHub 建议 production workflow 把第三方 Action pin 到完整 commit SHA，因为 tag 可能移动。官方文档中的 `@v1`／`@v5` 适合辨认产品版本；正式使用时再查证并固定当时可信的完整 SHA。

**费用提醒：** 设置 job timeout 和 concurrency，避免卡住或重复触发。模型 API、供应商方案和 GitHub Actions minutes 要分开看。
</details>

<a id="cli-11"></a>
### 动手练习 CLI-11：看一次运行的收据

**成果**：替两次检查各留一列。记下供应商、模型、输入和输出用量、耗时和结果。拿不到就写“未确认”，别填 0。省略密钥和讲义内容。

先分清订阅费与 API 用量费。下面只估算普通输入／输出 token 的费用，两种单价都按“每百万 token”计；其他收费另查供应商规则。

`(input tokens ÷ 1,000,000 × input price) + (output tokens ÷ 1,000,000 × output price)`

<details markdown="1">
<summary>展开 CLI-11 的记录卡、停止规则与 observability</summary>

先用一个小 task 填这张卡：

<div align="center" markdown="1">

| 字段 | 要记录什么 |
|:---|:---|
| Task | 这次请 agent 做什么 |
| Provider／model | 实际使用的供应商和型号；拿不到就写未确认 |
| Usage | input／output usage；不要只写模糊的“总 token” |
| 时间 | workflow 或 CLI 显示的实际耗时 |
| 结果 | `PASS`、问题清单或失败原因 |
| 成本 | 只有能对上官方单价时才计算；否则写计费方式或未确认 |

</div>

再设置一个工具真正支持的停止规则，例如 job timeout、最大重试、provider spend limit，或每次进入付费步骤前人工确认。不要创建工具不会读取的设置来制造安全感。

要比较多次运行时，可以选择 [Langfuse](https://github.com/langfuse/langfuse)、[Phoenix](https://github.com/Arize-ai/phoenix)、[Helicone](https://github.com/Helicone/helicone) 或 [promptfoo](https://github.com/promptfoo/promptfoo)。先确认数据会发送到哪里、是否包含原始 prompt／code／PII，再决定能不能接入。

Prompt caching 的 TTL、资格和价格因 provider／model 而异。Anthropic 当前文档同时提供默认 5 分钟和可选 1 小时 TTL；把它当作要查询的产品设置，不要当成所有 CLI 的固定规则。
</details>

<a id="cli-12"></a>
### 动手练习 CLI-12：安全地把 Skill 交给队友

**成果**：同学在第二个干净的练习项目，照说明用 `review-changes` 重做两次检查。第一次要找出失效链接，修好后就不再报这一笔。

把 A2 的 `review-changes` Skill 放进可版本控制的 team repo，附上四件事：安装位置、需要的权限、测试方法、移除方法。Claude Code 可以再按照官方 plugin 格式打包；其他 CLI 按各自的 Skill 文档安装。

<details markdown="1">
<summary>展开 CLI-12 的分享、安装与撤销步骤</summary>

1. 分享前读完 `SKILL.md` 和附带的 scripts，确认没有下载陌生程序、读取 secrets 或改变外部系统。
2. 保留 plugin 根目录的 `skills/review-changes/SKILL.md`；不要把项目自己的 `CLAUDE.md`、`AGENTS.md` 或 secrets 一起打包。
3. 在第二个干净的 demo repo 中按照工具文档安装。Claude Code 可以参考 [Plugins 文档](https://code.claude.com/docs/en/plugins)和 [`anthropics/claude-plugins-official`](https://github.com/anthropics/claude-plugins-official)。
4. 在本机重做时，每次保存后暂不提交。运行 Skill 前后比对 `git status --short` 和 `git diff --no-ext-diff HEAD`。文件清单和内容都应不变。
5. 记录版本或 commit SHA。更新前先看 diff；不再使用时，按照文档移除 plugin／Skill，并确认 agent 找不到它。

Skill 的核心意思可以共用，但文件夹、权限、frontmatter 和安装方式不一定相同。不要把某一家工具的 plugin 格式说成所有 CLI 都通用。

**费用提醒：** 分享文件本身通常不收模型费用，但每位队友运行 Skill 时可能使用自己的订阅或 API 额度。
</details>

## 只记住这个 production 安全循环

`圈定范围 → 只读运行 → 留下记录 → 人工判断 → 能够恢复`

如果没有范围、证据或恢复方法，就先不要提高权限。这比记住很多工具名称更重要。

> **升级后重新验证安全边界：** 在一次性 demo repo 重跑负向案例：文件夹中已关闭的 MCP 在 headless session 切换目录或重新加载 plugin 后仍不启动；
> 管理员设置（managed settings）中的 `PreToolUse`（执行工具前）hook 拒绝工具调用时，应拦住该调用；若也返回 `"continue": false`，这一回合（turn）必须停止。
> 只拒绝调用时，Claude 仍可选择其他做法。只读模式不能写文件；需要人工批准的命令不能自动放行（包含 `BASH_ARGV0` 权限案例）。
> Anthropic 的 [Claude Code v2.1.296 release notes（10 月 9 日）](https://github.com/anthropics/claude-code/releases/tag/v2.1.296) 提供 MCP、hook 与 `BASH_ARGV0` 的上游回归线索；
> 这不是本 repo 或你安装版本已通过这些检查的证据。

### 📋 Playbook 4：派遣 subagent 跑独立任务

**成果：** 先列出当前工具真正提供哪些 agent，再把独立、可验证的工作交出去；不要假设每台电脑都有同名 agent。

<details markdown="1">
<summary>展开 Playbook 4 与其余六个进阶 playbook</summary>

**Playbook 4 — subagent：** subagent 是主 session 派出的独立小帮手。Claude Code 目前有 `Explore`、`Plan`、`general-purpose` 等 built-in subagent；可用清单仍会受版本、session 和设置影响。`code-reviewer` 是官方文档提供的**自定义示例**，不是每个安装都固定存在的内置 agent。先运行工具的 agent list，再选择 read-only agent 或创建受限 reviewer。

其余情况只记一个动作，理论放在 [Stage 7.5](../../stages/07.5-advanced-agentic-concepts.zh-Hans.md)：

- **范围不清：** 明确写出可动和不可动的路径，先要求计划，不先改文件。
- **多人／多 agent 并行：** 分开 ownership 和 commit，最后再整合；不要同时修改同一批文件。
- **Review agent 输出：** reviewer 只提供证据，不取代测试、branch protection 或人类判断。
- **在 CI 运行 agent：** 从只读和可信 trigger 开始；模型 fallback 必须明确设置并重新验证，不能偷偷切换。
- **控制成本：** 使用实际 usage、timeout、重试和 provider limit；拿不到数据就说拿不到。
- **防止规则 drift：** 故意做一个安全的小失败，确认 gate 确实会拦住；规则文字本身不是证据。

延伸阅读：[`resources/subagent-cookbook.zh-Hans.md`](../../resources/subagent-cookbook.zh-Hans.md)和 [Stage 5.5](../../stages/05-claude-code-ecosystem.zh-Hans.md#55--subagentsclaude-code-原生-multi-agent-机制-2025-新功能)。这些页面之后会在自己的 layer 重新查核；使用 agent 名称前，仍以你当下的官方文档和实际清单为准。
</details>

## 🎯 精选 Projects

推荐度是本学习地图的编辑建议，不是 GitHub stars。`⭐⭐⭐⭐⭐` 表示这条学习路径的必读／必做入口；它不代表工具永远安全，也不代表 production 可以跳过自己的 threat model。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具与学习资源">
<table align="center">
<thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">来源</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">安全连接 MCP</th><td><div data-field="entry"><strong>MCP Connect to local servers</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> allowed directories 和明确授权</div><div data-field="when"><strong>何时使用：</strong> 第一次连接本地 server</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>MCP Security Best Practices</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> least privilege、scope 和 token handling</div><div data-field="when"><strong>何时使用：</strong> 要连接账户或远程服务前</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>github-mcp-server</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> <code>--read-only</code>、toolsets 和 tools allow-list</div><div data-field="when"><strong>何时使用：</strong> 要读取 GitHub PR／issue</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/github/github-mcp-server">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>servers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> reference implementation 和非 production-ready 警告</div><div data-field="when"><strong>何时使用：</strong> 学习协议或阅读示例代码</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/modelcontextprotocol/servers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle" width="80">验证与审查</th><td><div data-field="entry"><strong>GitHub Actions Secure Use</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> 最小权限、不可信输入、pin SHA</div><div data-field="when"><strong>何时使用：</strong> 编写任何带 secrets 的 workflow 前</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://docs.github.com/en/actions/reference/security/secure-use">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code GitHub Actions</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> 官方 setup、permissions 和 troubleshooting</div><div data-field="when"><strong>何时使用：</strong> 使用 Claude Code 运行 CI</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://code.claude.com/docs/en/github-actions">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-code-action</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> 官方示例和 action inputs</div><div data-field="when"><strong>何时使用：</strong> 从可执行模板开始</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/anthropics/claude-code-action">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Codex GitHub Action</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> permission profile、trigger 和输出</div><div data-field="when"><strong>何时使用：</strong> 使用 Codex 运行 CI</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://learn.chatgpt.com/docs/github-action">OpenAI 官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>codex-action</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> <code>:read-only</code> 和 safety strategy</div><div data-field="when"><strong>何时使用：</strong> 核对最新 inputs 和示例</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/openai/codex-action">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Playwright CLI</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> 从终端机打开网页、点按钮与截图</div><div data-field="when"><strong>何时使用：</strong> 改完本地测试页，验证按钮结果</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/microsoft/playwright-cli">GitHub repo</a> · Apache-2.0<br><small>核查：2026-11-19 UTC</small></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">观察与评估</th><td><div data-field="entry"><strong><code>langfuse</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> traces、usage 和 eval</div><div data-field="when"><strong>何时使用：</strong> 想把多次运行放在一起看</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/langfuse/langfuse">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>phoenix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> tracing 和 evaluation</div><div data-field="when"><strong>何时使用：</strong> 想在本机观察 AI 系统</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/Arize-ai/phoenix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>helicone</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> proxy／gateway 的数据流与隐私边界</div><div data-field="when"><strong>何时使用：</strong> 想从 gateway 收集 request 记录</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/Helicone/helicone">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>promptfoo</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> eval cases 和 CI regression</div><div data-field="when"><strong>何时使用：</strong> 要比较改动前后是否退步</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/promptfoo/promptfoo">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">分享 Skill／plugin</th><td><div data-field="entry"><strong>Claude Code Plugins</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> plugin 结构、安装和 marketplace</div><div data-field="when"><strong>何时使用：</strong> 要为 Claude Code 打包</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://code.claude.com/docs/en/plugins">官方文档</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> 官方管理的 plugin 目录</div><div data-field="when"><strong>何时使用：</strong> 寻找可读的正式示例</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers-marketplace</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> 最小 marketplace 外壳</div><div data-field="when"><strong>何时使用：</strong> 理解 curator-only 结构</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/obra/superpowers-marketplace">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">目录与完整示例</th><td><div data-field="entry"><strong><code>awesome-mcp-servers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> 先分类，再逐一检查来源和权限</div><div data-field="when"><strong>何时使用：</strong> 官方资源没有需要的 server 时</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/wong2/awesome-mcp-servers">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看什么：</strong> Skill、规则和 workflow 如何组合</div><div data-field="when"><strong>何时使用：</strong> 完成最小流程后看完整示例</div></td><td><div data-field="sources"><strong>来源：</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>

目录只帮你“找到候选项”，不替候选项保证安全。安装任何 MCP、Action、Skill 或 plugin 前，都要再查看 source、权限、最近维护状态和移除方法。
<a id="a3-check"></a>

## ✅ Track A 完成检查

- [ ] MCP 只拿到 demo 文件夹或最小的 read-only toolset。
- [ ] PR workflow 只提出意见，没有 auto-merge、push 或 deploy。
- [ ] secrets 不在 repo、prompt 或 log 中；workflow 使用最小权限。
- [ ] 我能指出一次运行的结果和 usage；拿不到的数据没有乱猜。
- [ ] 队友能在干净的 demo repo 运行 Skill，之后 `git status` 没有非预期修改。

五项都通过就完成 Track A 核心。建议到 [Stage 8](../../stages/08-agent-interfaces.zh-Hans.md) 学浏览器、电脑与沙箱的操作界线，认识 Playwright MCP。也可以直接做 [Track A Capstone](../../CAPSTONE.zh-Hans.md#track-a-project)。想自己写 Agent，再看 [Stage 3](../../stages/03-tool-use-and-hello-agent.zh-Hans.md)。
