<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# `examples/` — 可以直接运行的小练习

> [← 回到主路线](../README.zh-Hans.md)

<!-- freshness: canonical=examples/README.md; verified_on=2026-12-16; scope=example-inventory,local-model-tags,download-sizes,sdk-entry-points; max_age_days=90 -->

在章节里读过一个观念，来这里动手试一次。先挑一题，从它的 README 开始。只装这题需要的工具就好。

**走路线 C？** 四站的程序都在 [`trip/`](trip/C1/README.zh-Hans.md)，从 C1 开始。

**走路线 B？** 先看[约饭练习包](dinner/README.zh-Hans.md)，每一站做好的网页都能直接打开。想再做一个，还有[开源记账本](ledger/README.zh-Hans.md)。

> **云端示例兼容性**：示例保留 Haiku 4.5 兼容性基准。使用云端前先看该题预算；换新模型不能只改型号。离线测试不代表真实模型质量。

<a id="newer-model"></a>
<details markdown="1">
<summary>改用 Haiku 5.5 前要检查什么</summary>

**想换成 Haiku 5.5？** 示例先用 **Haiku 4.5**，它是兼容性基准，不代表最新或最低价的型号。新型号的固定 ID 是 `claude-haiku-5-5`。不能只换 ID，先看 [Haiku 5.5 迁移指南](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide)，再改这几处。

- 它默认会先思考（adaptive thinking，自适应思考）。只取 `type == "text"` 的内容当回答。
- 去掉 `temperature`、`top_p`、`top_k`。
- 重新计算词元（tokens）、输出上限和预算。
- 有工具的循环，要原样保留 thinking 区块，历史只往后加。

离线测试通过，不代表真的模型也答得好。

</details>

## 🧩 先分清五个词

<div align="center" markdown="1">

| 核心词 | 通俗解释 | 正确意思 |
|:---|:---|:---|
| **Example（示例）** | 一盒配好的积木 | 一个文件夹，里面有说明、程序和测试 |
| **Starter（起始程序）** | 盒子里先拼好的那一座 | 可以直接运行的一小段程序，通常是 `starter.py`。先跑一次，再改一个地方 |
| **本地版／云端版** | 同一题的两种跑法 | 本地版用你电脑上的模型，云端版用云端模型 |
| **Mock（模拟答案）** | 先用玩具电话练习 | 不连接真实模型，先检查程序逻辑 |
| **Live call（真实调用）** | 真的把电话打出去 | 连接本地或云端模型，结果、时间和费用都可能变化 |

</div>

## 🎯 你会学会什么

- 先用 **Mock** 找程序错误，再做 **Live call** 看模型行为。
- 知道 Ollama、Anthropic API 和测试各自负责什么。
- 从 Stage 索引找到正确文件夹，不用猜文件名。
- 看懂测试结果、diff 和限制，不把“有输出”误认为“已经正确”。

<a id="-必读阅读"></a>
## 📚 必修阅读

1. [安装与环境设置](../resources/setup-guide.zh-Hans.md)：先让 Python、Git 和你选的模型能用。
2. [Stage 1：认识语言模型](../stages/01-llm-basics.zh-Hans.md)：选择模型、看费用并理解 Context。
3. [CLI 助手指南](../resources/cli-agents-guide.zh-Hans.md)：分清 Coding Agent、Router 和 Local Runtime。

<a id="first-run"></a>
<a id="-第一次运行先跑不花模型费用的测试"></a>
## 🛠 第一次运行：先跑不花模型费的测试

从项目最外层打开终端。下面的示例有完整的 `test.py`，先运行这三行。按设置指南用 `uv` 装 Python 的话，要先[建立并激活虚拟环境](../resources/setup-guide.zh-Hans.md#stage-3)。

```powershell
cd examples/stage-3/01-function-calling
python -m pip install -r requirements.txt
python test.py
```

测试通过，说明程序能处理这些固定案例。模型会怎么回答，还要实际试一次。

大多数题目有两种跑法。**本地版**用你电脑上的 Ollama，**云端版**用云端 API。建议先跑本地版，想比较云端模型的回答，再跑云端版。

<div align="center" markdown="1">

| 怎么运行 | 谁真的生成答案 | 先做什么 | 适合什么时候 |
|:---|:---|:---|:---|
| **离线测试（Mock）** | 固定的假答案 | `python test.py` | 第一步；先找程序错误 |
| **本地版：Ollama** | 你电脑上的模型 | 安装 Ollama、pull 题目指定的模型 | 练习真实模型行为，不产生供应商模型 API 账单 |
| **云端版：Anthropic** | Anthropic 云端模型 | 设置 `ANTHROPIC_API_KEY` | 想用同一道题比较云端质量时 |

</div>

<details markdown="1">
<summary>本地版怎么用 Ollama 运行？</summary>

<a id="path-aollama"></a><a id="本地版ollama"></a>**本地版：Ollama**

先打开 Ollama。如果用命令启动服务，在另一个终端运行 `ollama serve` 并保持开启。回到刚才运行测试的终端，执行下面两行。

```powershell
ollama pull qwen2.5:3b
python starter.py
```

本地运行不会产生供应商模型 API 账单，但仍会使用下载空间、内存、电力和时间。文件、log 和工具权限仍要保护。

</details>

<a id="cloud-key"></a>

<a id="path-banthropic-api"></a><a id="云端版anthropic-api"></a>

**云端版｜怎么设置 Anthropic API 密钥？**

程序会用你的 **API 密钥** 调用 Claude，费用会记在你的账号上。还没有密钥的话，可以参考 [Claude 官方入门指南](https://platform.claude.com/docs/en/get-started)，在 Claude Console 创建一个。

第一次试用前，可以看看还剩多少额度，估算一次要花多少钱。只在终端提示时输入密钥，别粘贴到代码里或提交到 Git。

根据你使用的终端选择一组。看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

**PowerShell**

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

**Bash** 如果用 Mac，可以先输入 `bash` 再按 Enter，切换到 Bash。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

设置好后可以回到原来的练习，在同一个窗口运行程序。

密钥会保存在这个终端的环境变量里。从这里启动的程序可以读取它。练习结束后，建议关闭这个窗口。

**选做**　如果你还在前面测试工具的文件夹（`01-function-calling`），可以运行下面这行，看看 Claude 怎么回答。这一步会使用账户额度。

```powershell
python starter_anthropic.py
```

<a id="-根据-stage-找范例"></a>
## 🧭 根据 Stage 找示例

先在表格左栏找你正在读的章节，再看右栏的文件夹。C1–C4 的主要练习放在 `trip/`。`stage-3/`、`stage-4/`、`stage-6/`、`stage-7/` 是选做练习，沿用早期编号。**做 `stage-4/` 时，每道题都要单独创建一个 Python 3.11 环境。** 有些短练习直接放在章节里。

<div align="center" markdown="1">

| Stage | 这一关在学什么 | 可运行文件夹 |
|:---|:---|:---|
| [Stage 1](../stages/01-llm-basics.zh-Hans.md) | 认识语言模型、处理错误 | `stage-1/`：2 个 |
| [Stage 2](../stages/02-prompt-engineering.zh-Hans.md) | 提示词设计和小型评测循环 | `stage-2/`：1 个 |
| [C1](../stages/03-tool-use-and-hello-agent.zh-Hans.md) | **工具与循环** | [`trip/C1`](trip/C1/README.zh-Hans.md)。选做：`stage-3/`，6 个 |
| [C3](../stages/04-agent-frameworks.zh-Hans.md) | **排流程** | [`trip/C3`](trip/C3/README.zh-Hans.md)。选做：`stage-4/`，5 个，各用自己的 Python 3.11 环境 |
| [B3](../stages/05-claude-code-ecosystem.zh-Hans.md) | 接工具、Claude Code 零件与 Skill | `stage-5/`：1 个；其余是章内练习 |
| [C2](../stages/06-memory-rag.zh-Hans.md) | **查资料、记偏好** | [`trip/C2`](trip/C2/README.zh-Hans.md)。选做：`stage-6/`，5 个 |
| [C4](../stages/07-multi-agent-production.zh-Hans.md) | **上线** | [`trip/C4`](trip/C4/README.zh-Hans.md)。选做：`stage-7/`，6 个，可以照 Eval → Observability → Safe Execution → Deploy 的顺序做 |
| [B1–B5](../tracks/cli/A1-cli-intro.zh-Hans.md) | 用 Coding Agent 做约饭网页 | [约饭练习包](dinner/README.zh-Hans.md)。选做：[离线记账本](ledger/README.zh-Hans.md)、[买菜清单](shopping-list/shopping-list.zh-Hans.zip) |
| [选修：操作网页](../stages/08-agent-interfaces.zh-Hans.md) | 请助手买一盒蛋，停在付款前 | [练习步骤](../stages/08-agent-interfaces.zh-Hans.md#s8-read)，网页在 `practice-shop/`，不用安装 |

</div>

## 🧠 本地模型怎么选

先用题目指定的 tag。下表是 Ollama 官方标签页在 **2026-12-16 UTC** 显示的下载大小，运行时需要的内存会因设置而异。

<div align="center" markdown="1">

| 范围 | 默认 tag | 官方显示下载大小 | 为什么 |
|:---|:---|---:|:---|
| Stage 1–2 | [`gemma4:e4b`](https://ollama.com/library/gemma4:e4b) | 9.5 GB | 纯对话和 Prompt 练习 |
| C1–C4 | [`qwen2.5:3b`](https://ollama.com/library/qwen2.5:3b) | 1.9 GB | 出游小助手和工具调用练习 |
| C2–C4 | [`qwen3-embedding:0.6b`](https://ollama.com/library/qwen3-embedding:0.6b) | 639 MB | 找出意思相近的公告（2026-12-30 核查） |
| C4 选做 | [`qwen3.5:4b`](https://ollama.com/library/qwen3.5:4b) | 4.0 GB | `stage-7/` 的评测、观测与部署；`06-safe-execution` 不需要模型 |

</div>

**C2 的选做练习**，前三题练习文字向量、检索与切分，第 4 题才用语言模型生成答案。第 1 题的云端版用 OpenAI 向量 API，请先看该题的密钥和费用说明。

完整的现行模型、价格、Context 和替代方案只在 [Stage 1](../stages/01-llm-basics.zh-Hans.md) 维护，避免两个页面讲成不同版本。

## ✅ 文件夹并不都长得一样

先打开这道题的 `README`。文件名会跟着要学的内容改变，不要因为没看到普通的 `starter.py` 就以为文件坏了。

<div align="center" markdown="1">

| 形状 | 实际文件夹 | 你会看到什么 |
|:---|:---|:---|
| 本地版＋云端版 | 大多数 Python 练习 | `starter.py`、`starter_anthropic.py`、两个离线测试、三语 README、`requirements.txt` |
| Provider 切换 | `stage-1/04-cross-provider/` | 三家各用自己的 SDK，一个文件比完，所以只有 `starter.py` 和 `test.py` |
| Schema 好坏比较 | `stage-3/06-schema-design/` | `starter_bad*` 和 `starter_good*`，不是普通 starter 文件名 |
| Framework／部署加项 | `stage-4/01-same-agent-two-frameworks/`<br>`stage-4/04-codeact-vs-json-tool/`<br>`stage-7/05-deploy/` | 在本地版和云端版之外，再加入 CrewAI、Docker smoke test 或 `Dockerfile` |
| Safe Execution | `stage-7/06-safe-execution/` | 只有 `starter.py`、`test.py` 与三语 README；用本机 JSON 假动作教 approval、checkpoint、resume 与 idempotency，不调用模型 |
| Skill 包 | `stage-5/tool-calling-tutor/` | `SKILL.md`、references、translations 和三语 README；它不是 Python starter 项目 |

</div>

**想补充示例吗？** 建议起始程序只放练习需要的部分。Python 的固定逻辑要能离线测试，Skill 包要通过项目的文件结构检查。需要密钥时，可以沿用上面的输入方式，让读者等提示出现后再粘贴。测试真实模型时，可以用固定题目比较结果。有些步骤会在指定时机自动执行（Hook）。请保留必要的 Hook 和批准步骤。

<details markdown="1">
<summary>展开 Windows 编码、贡献规则和故障排查</summary>

- Windows 的 `starter.py`／`test.py` 需要把 stdout 设置为 UTF-8，避免 cp950 无法输出中文或 emoji。
- 一个 starter 原则上不超过 80 LOC；更深入的完整教学改为链接官方文档或 canonical tutorial。
- 无法运行时，先记录文件夹、Python 版本、完整错误、运行命令，还有你跑的是本地版还是云端版，再开 issue。
- 不要上传真实 API key、`.env`、私人数据或模型回复 log。

</details>

## 🎯 精选 Projects 与学习资源

星星是本学习地图的阅读优先级，不是 GitHub stars，也不是工具总排名。

<div class="reader-reference-table" role="region" tabindex="0" aria-label="精选学习资源">
<table align="center">
<thead><tr><th scope="col">分类</th><th scope="col">资源</th><th scope="col">先学什么</th><th scope="col">评分</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">模型运行</th><td><a href="https://github.com/ollama/ollama">ollama</a></td><td>先在本地运行一个模型，再让 starter 调用它</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/vllm-project/vllm">vllm</a></td><td>需要服务器级吞吐量时再学</td><td align="center" valign="middle">⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Python SDK</th><td><a href="https://github.com/openai/openai-python">openai-python</a></td><td>理解 OpenAI-compatible client 和 response shape</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/anthropics/anthropic-sdk-python">anthropic-sdk-python</a></td><td>比较 Anthropic messages 和 tool schema</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">验证与数据</th><td><a href="https://github.com/pytest-dev/pytest">pytest</a></td><td>从小型 assert 走向可重复的测试</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/pydantic/pydantic">pydantic</a></td><td>验证工具输入、结构化输出和错误</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
</table>
</div>

## ✅ 完成检查

- [ ] 我能从 Stage 索引找到一个实际存在的文件夹。
- [ ] 我先跑 Mock，再决定要不要做 Live call。
- [ ] 我知道 Ollama 在我的电脑上运行模型，云端 API 在服务商那边运行。
- [ ] 我没有把 key 或私人数据写进 repo。
- [ ] 我用测试和 diff 判断结果，不只看“程序有输出”。

<small>示例目录、模型 tag 与官方入口核查：2026-12-16 UTC。</small>
