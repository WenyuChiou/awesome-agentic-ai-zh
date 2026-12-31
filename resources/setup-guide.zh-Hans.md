> [繁體中文](./setup-guide.md) | **简体中文** | [English](./setup-guide.en.md)

# 🚀 从零开始 — 给新手的设置指南

> [← 回到主路线](../README.zh-Hans.md)

<!-- freshness: canonical=resources/setup-guide.md; verified_on=2026-12-16; scope=install-paths,api-keys,authentication,provider-entrypoints,project-status; max_age_days=90 -->

只想先跟 AI 聊天？打开浏览器就可以试。想写程序让模型回答问题？先看下表，再跟着步骤 1、2、3 完成设置。

已经会用 Python、Git 和终端，也知道怎么保护 **API Key（API 密钥）**？可以直接到 [Stage 1](../stages/01-llm-basics.zh-Hans.md)。

## 📌 这份指南会带你完成什么

- 分清 Web Chat、Desktop、IDE、**CLI Agent（命令行代理）** 和 **API（应用程序接口）**，不再把它们当成同一种工具。
- 知道 **API Key（API 密钥）** 为什么像密码，以及不能放在哪里。
- 用 `uv` 装好 Python 3.12，不必先懂依赖包管理。
- 复制一份 Python 程序，真的收到模型回复。
- 知道接下来该去哪一章。

<details markdown="1">
<summary>查看时间、设备与先决条件</summary>

- 只用 Web Chat：几分钟即可开始。
- 做完步骤 1–3：通常 20–40 分钟。账号审核、付款设置和网络状况可能让时间变长。
- 需要：可以安装软件的 Windows、macOS 或 Linux 电脑。走云端的话，还要一个能登录后台（Console）的账号。
- 不需要：先会写程序、先懂 Git，或先装整套开发软件。

公司或学校的电脑可能不让你安装程序或创建密钥。先问管理员，不要绕过限制。

</details>

<a id="-先选一扇门"></a>

## 🧭 先选你想做的事

下表列出五种用法。找到你想做的事，照着那一行的“第一个动作”试一次就好。

<div align="center" markdown="1">

| 你想做什么 | 用什么工具 | 第一个动作 |
|:---|:---|:---|
| 先和模型聊天 | **Web Chat**：在浏览器里对话 | 打开 [Claude](https://claude.ai)、[ChatGPT](https://chatgpt.com)、[Gemini](https://gemini.google.com) 或 [Mistral Vibe](https://chat.mistral.ai) |
| 在电脑 App 里聊天或处理文件 | **Desktop App**：装在电脑上的聊天界面 | 从产品的官方下载页安装 |
| 写程序时请 AI 协助 | **IDE Assistant** 就在代码编辑器里 | 先看[开发者路线](../branches/for-developer.zh-Hans.md) |
| 让助手在指定文件夹读取和修改文件，或执行命令 | **CLI Agent** 在终端里工作 | 先看 [CLI 助手指南](cli-agents-guide.zh-Hans.md) |
| 自己写程序调用模型 | **API** 让程序向模型服务发出请求 | 照着下方的步骤 1、2、3 做 |

</div>

<details markdown="1">
<summary>查看 Web、Desktop、IDE 与 CLI 的完整官方入口</summary>

下表是入口清单，不是排名。推荐度表示“这份学习地图是否适合把它作为起点”。

<table align="center">
<thead><tr><th scope="col">类型</th><th scope="col">官方入口／项目</th><th scope="col">先知道什么</th><th scope="col">推荐度</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Web Chat</th><td><a href="https://claude.ai"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> Claude</a></td><td>云端聊天界面；方案和功能依账号、地区而异</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://chatgpt.com"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../resources/ui/brands/openai.svg" alt='' width="24" height="24" align="absmiddle" /></picture> ChatGPT</a></td><td>云端聊天界面；ChatGPT 订阅不等于 OpenAI API 额度</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://gemini.google.com"><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt='' width="24" height="24" align="absmiddle" /> Gemini</a></td><td>云端聊天界面；连接服务前先看数据权限</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://chat.mistral.ai"><img class="aaz-brand-icon" src="../resources/ui/brands/mistral.svg" alt='' width="24" height="24" align="absmiddle" /> Mistral Vibe</a></td><td>原名 Le Chat。想先和模型聊几句，可以从 Vibe Work 开始。</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Desktop</th><td><a href="https://claude.com/download"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> Claude Desktop</a></td><td>Windows、macOS 和 Linux。Linux 版仍在测试，支持 Ubuntu 和 Debian</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://chatgpt.com/download"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../resources/ui/brands/openai.svg" alt='' width="24" height="24" align="absmiddle" /></picture> ChatGPT Desktop</a></td><td>平台要求以官方下载页为准</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://gemini.google/mac"><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt='' width="24" height="24" align="absmiddle" /> Gemini for desktop</a></td><td>可下载 Windows 或 macOS 版，也可通过浏览器打开</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://lmstudio.ai/download">LM Studio</a></td><td>在自己的电脑上跑模型，有图形界面。先看硬件需求和文件权限</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">IDE／Editor</th><td><a href="https://docs.grok.com/build"><img class="aaz-brand-icon" src="../resources/ui/brands/grok.png" alt='' width="24" height="24" align="absmiddle" /> Grok Build（原 Cursor）</a></td><td>会用 AI 的程序编辑器。每次修改、运行命令前先看一眼</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://devin.ai/desktop">Devin Desktop（原 Windsurf）</a></td><td>Windsurf 改名后的桌面版 Coding Agent。先看工具权限和方案</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://cline.bot"><img class="aaz-brand-icon" src="../resources/ui/brands/cline.svg" alt='' width="24" height="24" align="absmiddle" /> Cline</a></td><td>装在 VS Code 里的 Coding Agent。先只开必要的权限</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://zed.dev/ai">Zed AI</a></td><td>Zed 编辑器内置的 AI 功能</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/features/copilot"><img class="aaz-brand-icon" src="../resources/ui/brands/github-copilot.svg" alt='' width="24" height="24" align="absmiddle" /> GitHub Copilot</a></td><td>GitHub、编辑器和其他地方都能用，权限各不相同</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">CLI Agent</th><td><a href="https://code.claude.com/docs/en/quickstart"><img class="aaz-brand-icon" src="../resources/ui/brands/claude.svg" alt='' width="24" height="24" align="absmiddle" /> Claude Code</a></td><td>先保留每次动手前的询问，从小文件夹开始</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/openai/codex"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt='' width="24" height="24" align="absmiddle" /> OpenAI Codex</a></td><td>先确认它在隔离环境里运行、动手前会问你，也看得到改了哪里</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/google-gemini/gemini-cli"><img class="aaz-brand-icon" src="../resources/ui/brands/gemini.svg" alt='' width="24" height="24" align="absmiddle" /> Gemini CLI</a></td><td>主要面向企业的 Gemini Code Assist。个人免费账号和 Google AI Pro／Ultra 用户请看 Antigravity CLI</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/anomalyco/opencode"><img class="aaz-brand-icon" src="../resources/ui/brands/opencode.svg" alt='' width="24" height="24" align="absmiddle" /> OpenCode</a></td><td>能换不同厂商模型的 Coding Agent，本身不是模型</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/aaif-goose/goose"><img class="aaz-brand-icon" src="../resources/ui/brands/goose.svg" alt='' width="24" height="24" align="absmiddle" /> goose</a></td><td>可以接不同厂商的模型和插件。先缩小工具权限</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://aider.chat/docs/">Aider</a></td><td>跟 Git 绑在一起，会自动 commit。每一次提交还是要自己看过</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/NousResearch/hermes-agent"><img class="aaz-brand-icon" src="../resources/ui/brands/hermes-agent.svg" alt='' width="24" height="24" align="absmiddle" /> Hermes Agent</a></td><td>什么事都能试的助手。先在隔离环境做小任务</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
</table>

<small>Mistral Vibe 名称核查 · 2026-12-06 UTC · <a href="https://docs.mistral.ai/vibe">Vibe 官方说明</a></small>

</details>

## 🧩 先分清七个核心词

- **Chat Surface（聊天界面）**：你打字、贴文件、看回复的画面，例如 Claude.ai。它不是模型 API。
- **API（应用程序接口）**：程序发送请求、拿回结果的入口。人通常不直接在 API 画面聊天。
- **API Key（API 密钥）**：让服务知道“这个程序可以使用哪个账号”的秘密字符串。拿到它的人可能花掉你的额度。
- **Environment Variable（环境变量）**：把设置交给程序看的小抽屉。程序可以读它，不必把秘密写进代码。
- **Runtime（运行环境）**：真正把东西跑起来的软件。Python 跑程序，Ollama 在你的电脑上跑模型。
- **Package Manager（包管理器）**：帮你安装和运行别人写好的包。这份指南使用 `uv`。
- **CLI Agent（命令行代理）**：在终端里读文件、改文件、运行工具的助手。它不是模型，也不是 API 服务。

## 📚 必读与官方起点

如果你看到的画面和步骤不同，先查下方的官方说明。

<table align="center">
<thead><tr><th scope="col">类别</th><th scope="col">官方资源</th><th scope="col">用它解决什么</th><th scope="col">推荐度</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Claude API</th><td><a href="https://platform.claude.com/docs/en/get-started">Claude API Quickstart</a></td><td>创建密钥、发出第一个请求</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://platform.claude.com/docs/en/api/sdks/python">Anthropic Python SDK</a></td><td>查 Python 版本、环境变量和最新写法</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
</tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Python 工具</th><td><a href="https://docs.astral.sh/uv/getting-started/installation/">uv Installation</a></td><td>按操作系统安装或更新 uv</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">CLI 入门</th><td><a href="https://code.claude.com/docs/en/terminal-guide">Claude Code Terminal Guide</a></td><td>第一次打开终端、切换文件夹、运行命令</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">秘密安全</th><td><a href="https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning">GitHub Secret Scanning</a></td><td>了解密钥为什么不能进 Git 历史</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr></tbody>
</table>

<a id="a--申请第一个-api-key约-10-分钟"></a>

<a id="-a--拿到第一把-api-key"></a>
## 🔑 步骤 1 — 拿到第一把 API Key

选了云端练习？下面示范怎么用 Claude API。它和 Claude.ai 的聊天订阅分开计费。选了本地练习？跳过这一步，做完[步骤 2](#install-python)，再回 [Stage 1 的本地练习](../stages/01-llm-basics.zh-Hans.md#第一次练习怎样开始)。

1. 打开 [Claude Console](https://platform.claude.com/)。
2. 进入 **API Keys**，创建练习用的个人密钥。将 **Linked account** 设为自己，范围限于一个工作区（workspace）。
3. 选择合适的短期限。如果只能用组织范围的密钥，请先按[官方说明](https://platform.claude.com/docs/en/manage-claude/api-keys)添加 `anthropic-workspace-id` 请求头。下方示例使用单个工作区的密钥。
4. 复制密钥，先放进密码管理器。别贴到聊天窗口。
5. 先在 Console 看账单和用量。能设花费上限或提醒，就先设一个小额，再开始调用 API。

**API Key 三不规则：**

- **不贴**到聊天、群组、邮件、GitHub issue 或截图。
- **不写**进代码，也不进 Git 历史。
- **不共用**。一个项目用一把，不用了就撤销。

<details markdown="1">
<summary>想用其他厂商的 API，或在自己的电脑上跑模型？</summary>

下表是官方入口。价格、免费额度和可用模型常变，请点进官方页查看。

<table align="center">
<thead><tr><th scope="col">类型</th><th scope="col">官方入口</th><th scope="col">兼容性与限制</th><th scope="col">推荐度</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="7" align="center" valign="middle">Cloud API</th><td><a href="https://platform.openai.com/docs/quickstart">OpenAI API</a></td><td>ChatGPT 订阅和 API 分开计费</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://ai.google.dev/gemini-api/docs/openai">Gemini API</a></td><td>可以沿用 OpenAI 的依赖包，做法看官方说明</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://docs.api.nvidia.com/nim/reference/llm-apis">NVIDIA NIM</a></td><td>每个网址支持的格式和模型不同，先查官方页</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://api-docs.deepseek.com/">DeepSeek API</a></td><td>可以沿用 OpenAI 的依赖包</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://platform.kimi.com/docs/api/overview">Kimi API</a></td><td>地区、网址和模型以官方 Console 为准</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://help.aliyun.com/en/model-studio/base-url">Alibaba Model Studio／Qwen</a></td><td>每个地区的网址不同。可以沿用 OpenAI 的依赖包</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://docs.z.ai/api-reference/introduction">Z.ai／GLM API</a></td><td>网址以官方文档为准</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
<tbody><tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">本地 Runtime</th><td><a href="https://docs.ollama.com/api/openai-compatibility">Ollama</a></td><td>可以沿用 OpenAI 的依赖包，但只支持一部分功能。要另外下载模型</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr></tbody>
</table>

在自己的电脑上跑模型，没有 API 账单。硬件、电费、下载时间和文件安全还是要自己顾。完整做法看 [Cookbook 的本地模型教程](cookbook.zh-Hans.md#6-用自己电脑上的模型改代码)。

**想确定资料只留在自己的电脑？** 建议先看这两份说明。

- Ollama 也有[云端模型](https://docs.ollama.com/cloud)。只想用本机，依[常见问题](https://docs.ollama.com/faq)设置 `disable_ollama_cloud` 或 `OLLAMA_NO_CLOUD=1`。
- LM Studio 下载好模型后可以[离线使用](https://lmstudio.ai/docs/app/offline)。哪些功能会连网，看[隐私说明](https://lmstudio.ai/app-privacy)。

这份教材的练习主要用这几个本地模型：Stage 1–2 用 `gemma4:e4b`，C1–C4 用 `qwen2.5:3b`，C2–C4 找资料再加 `qwen3-embedding:0.6b`，C4 的选做练习用 `qwen3.5:4b`。这是教材的默认，不是模型排名。

</details>

<a id="b--装本机环境约-10-分钟"></a>

<a id="-b--装好-python-运行环境"></a>

<a id="install-python"></a>

## 📦 步骤 2 — 装好 Python 运行环境

这里用 `uv` 同时管理 Python 和包。先安装 `uv`：

macOS、Linux 或 WSL：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows PowerShell：

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

关掉终端再重新打开，依次粘贴：

```bash
uv --version
uv python install 3.12
uv run --python 3.12 python --version
```

最后一行看到 `Python 3.12` 就装好了。

- 从 Stage 1 或 Python 示例过来的，可以回去继续。
- 想试云端模型，到步骤 3 跑 `hello-claude.py`。它需要 API 密钥，会计费。
- 要做路线 C 的 C1，接着创建下方的虚拟环境。

<details markdown="1">
<summary>安装失败时，查看各操作系统替代方式</summary>

- Windows 可以使用 `winget install --id=astral-sh.uv -e`。
- macOS 可以使用 `brew install uv`。
- 也可以从 [uv 官方安装页](https://docs.astral.sh/uv/getting-started/installation/)下载安装包。
- 公司电脑拦下安装程序？先停下来问管理员，别关掉防护软件。

已经有 Python 3.10–3.14 也没关系，`uv` 会自己找。上面的命令只是让大家都用同一版 3.12。

</details>

<a id="stage-3"></a>
### 做 C1 之前：建立虚拟环境

还没有项目文件？到 [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 选择 **Code → Download ZIP** 并解压。

在项目最外层（能看到 `examples/stage-3` 的文件夹）打开终端。还没有 `.venv` 的话，运行一次这行，创建虚拟环境。练习用的依赖包只会装在这个项目里。

```bash
uv venv --python 3.12 --seed .venv
```

每次重新打开终端，都要回到项目最外层，选一行激活环境。

- macOS／Linux（bash、zsh）用 `source .venv/bin/activate`
- Windows PowerShell 用 `.\.venv\Scripts\Activate.ps1`
- Windows 命令提示符（cmd）用 `.venv\Scripts\activate.bat`

如果 PowerShell 不允许运行脚本，请改用命令提示符（cmd）。回到项目最外层，运行上面 cmd 那一行。cmd 没有 `cp`，练习要复制文件时，用文件资源管理器就好。

在刚才的窗口执行 `python -m pip --version`，确认路径包含 `.venv`，版本显示 `python 3.12`。回到 [C1](../stages/03-tool-use-and-hello-agent.zh-Hans.md)，用同一个终端做练习。

<a id="c--跑第一个-hello-claudepy约-5-分钟"></a>

<a id="-c--跑第一个-hello-claudepy"></a>
## 💻 步骤 3 — 跑第一个 `hello-claude.py`

### 1. 建立练习文件夹

PowerShell、macOS 和 Linux 的终端都能用：

```bash
mkdir my-first-llm
cd my-first-llm
```

用文本编辑器（例如 VS Code）在 `my-first-llm` 文件夹建立以下文件。保存时保留完整文件名，别加 `.txt`。

### 2. 先建立 `.gitignore`

建立名为 `.gitignore` 的文件，粘贴：

```gitignore
.env
__pycache__/
*.pyc
```

先排除 `.env`，再放密钥，比较不会不小心存进 Git。

### 3. 再建立 `.env`

创建名为 `.env` 的文件，把 `PASTE_YOUR_KEY_HERE` 换成你的密钥。这个文件别分享，也别 commit。

```dotenv
ANTHROPIC_API_KEY=PASTE_YOUR_KEY_HERE
```

### 4. 复制 Python 程序

建立 `hello-claude.py`：

```python
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic()  # 从 ANTHROPIC_API_KEY 读取密钥

message = client.messages.create(
    model="claude-sonnet-5-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "请用一句话介绍你自己。"}],
)

for block in message.content:
    if block.type == "text":
        print(block.text)
```

### 5. 直接执行

```bash
uv run --python 3.12 --with anthropic --with python-dotenv python hello-claude.py
```

看到模型打印一句介绍，就代表 Python、依赖包、密钥和网络都接通了。程序把输出限制在 1,024 个词元，这一次最多约 1 美分。

<details markdown="1">
<summary>查看常见错误与安全恢复</summary>

<div align="center" markdown="1">

| 你看到什么 | 通常代表什么 | 先做什么 |
|:---|:---|:---|
| `401`、`authentication_error` 或 `Could not resolve authentication method` | 密钥没读到、失效或贴错 | 先确认文件名是 `.env`，不是 `.env.txt`。还是不行，就撤销旧密钥，换一把新的 |
| `429`／`rate_limit_error` | 调用太频繁，或已达支出上限 | 先看错误信息和 Console 用量。如果有 `retry-after`，等指定时间再试。如果已达支出上限，等额度恢复再试 |
| `ModuleNotFoundError` | 少了依赖包 | 复制整行 `uv run --with …`，不要只跑 `python hello-claude.py` |
| 找不到 `uv` | 终端还不知道 `uv` 装好了 | 关掉终端再重新打开。还是找不到，看 uv 官方安装页 |
| 连接错误 | 网络、防火墙或服务暂时有问题 | 先看服务商的状态页。公司或学校网络请问管理员 |

</div>

密钥出现在 Git、聊天或截图过？只删掉文字不够，请立刻到 Console 撤销，换一把新的。

</details>

<a id="d--第一次装-claude-code约-10-分钟stage-5--for-developer-会用到"></a>

<a id="-d--第一次打开-claude-code"></a>
## 🤖 选做 — 第一次打开 Claude Code

路线 B 会用到 Coding Agent，Claude Code 是其中一个选择。照下面安装，不用先装 Node.js。

macOS、Linux 或 WSL：

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Windows PowerShell：

```powershell
irm https://claude.ai/install.ps1 | iex
```

装好后先跑 `claude --version`，再到一个小型练习文件夹运行 `claude`。其他安装法看[官方安装说明](https://code.claude.com/docs/en/installation)。

<details markdown="1">
<summary>查看登录、系统要求与第一份 CLAUDE.md</summary>

Claude Code 要付费方案、Console 账号，或官方支持的云端服务才能用。免费的 Claude.ai 方案不包含。运行 `claude` 后照浏览器的提示登录，各种账号的差别看[登录说明](https://code.claude.com/docs/en/authentication)。

电脑要有 4 GB 以上内存和网络，Windows、macOS、Linux 都可以。Windows 直接用 PowerShell 就好，需要 Linux 工具或隔离环境时再考虑 WSL 2。

也可以在项目最外层放一份 `CLAUDE.md`，写下你的规则：

```markdown
# 这个项目要做什么
这是一个学习用的小项目。

# 工作规则
- 先说明要改哪些文件，再开始修改。
- 不要读取或改写 `.env`。
- 不要自动 commit；完成后让我先看 diff。
- 删除文件、安装包或联网前先问我。

# 完成条件
- 跑过跟这次修改有关的测试。
- 说明改了什么、测试了什么、还有什么风险。
```

`CLAUDE.md` 只是提醒，拦不住它动手。动手前的询问、版本记录和自己看过一遍，都要留着。

</details>

<a id="e--第一个-skill-示例约-5-分钟stage-53-会用到"></a>

<a id="-e--建立第一个-skill"></a>
## 🛠 选做 — 建立第一个 Skill

**Skill（技能包）** 是一个文件夹，写好名称、什么时候用、怎么做，下次就能重复用。它不会帮你拦下危险动作。

先创建 `.claude/skills/hello-skill/SKILL.md`。测试时，分开看两件事。回复有两种语言吗？工具有没有记录这次用到 `hello-skill`？

<details markdown="1">
<summary>查看可以直接复制的 SKILL.md</summary>

```markdown
---
name: hello-skill
description: 当用户明确请你打招呼时，用两种语言回复。
---

当用户请你打招呼时：

1. 先用繁体中文打个招呼。
2. 再用英语打个招呼。
3. 不读文件、不联网、不执行其他工具。
```

在这个项目里打开 `claude`，输入“请跟我打个招呼”。先看回复是否先用繁体中文、再用英语，并确认没有其他操作。

再查这次的使用记录，看看有没有列出 `hello-skill`。如果工具没有显示记录，就只记下回复是否符合预期。光看回答，无法确定助手用了哪个 Skill。

换个说法再试一次，比如“请向新同事打招呼”。

想多了解，看 [B3 5.3 — Skills](coding-agent-reference.zh-Hans.md#53--skillsclaude-code-的行为层-claude-code-生态最关键的一层)，更多示例看 [Cookbook](cookbook.zh-Hans.md)。

</details>

## ✅ 完成检查

做到下面任一条，就可以离开这份指南，不必把所有入口都装完：

- 我已经能在 Web Chat 完成一次对话，而且知道它不是 API。
- 我完成步骤 1、2、3，看到 `hello-claude.py` 打印模型回复。
- 我选择 CLI 路径，能说出 CLI Agent 的工作文件夹与权限范围。

还要确认：

- 密钥没有出现在代码、Git、聊天或截图里。
- 我知道怎么撤销密钥，也知道 API 费用和聊天订阅是分开的。
- 助手自动做完的事，我还是会看改了哪里，也会跑测试。

<a id="接下来去哪"></a>
## 🚀 接下来去哪

<div align="center" markdown="1">

| 你现在想做什么 | 下一站 |
|:---|:---|
| 认识模型、词元和上下文窗口 | [Stage 1 — 认识语言模型](../stages/01-llm-basics.zh-Hans.md) |
| 直接学怎么写提示词 | [Stage 2 — 提示词设计](../stages/02-prompt-engineering.zh-Hans.md) |
| 用终端里的助手工作 | [B1 — 想清楚](../tracks/cli/A1-cli-intro.zh-Hans.md) |
| 把工具接给助手，看各家还能做什么 | [B3 — 接工具](../stages/05-claude-code-ecosystem.zh-Hans.md) |
| 用自己电脑上的模型 | [Cookbook：本地模型教程](cookbook.zh-Hans.md#6-用自己电脑上的模型改代码) |
| 还分不清 OpenRouter、Ollama、OpenCode 或 Pi | [术语表：先分清五种工具身份](glossary.zh-Hans.md#-先分清五种工具身份) |

</div>

<small>安装方式、登录和工具入口核查于 2026-12-16 UTC。</small>
