<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 核心练习：用 Eval 检查 Agent

**Eval（评测）** 像一张固定考卷：每次改 Prompt、模型或程序后，都用同一批题目再考一次。

对应 [C4 — Agent 上线工程：可测、可看、可停、可恢复](../../../stages/07-multi-agent-production.zh-Hans.md) 核心练习 1。

## 🎯 学习目标

- 说清楚 **Eval case**：一题输入、预期结果和评分方法。
- 把 5 题 **development split（开发组）** 和 3 题 **holdout set（保留集）** 分开。
- 保存 **Baseline（基线）**，看下一版是进步、相同，还是 **Regression（退步）**。
- 先用固定规则评分；需要 **LLM-as-judge** 时，只接受完整的 `PASS`／`FAIL`。

## 先跑不花模型费的测试

第一行用 `uv` 为这道题创建独立的 Python 3.11 环境。如果还没装过 `uv`，先按[环境准备](../../../resources/setup-guide.zh-Hans.md#install-python)里的步骤安装，重新打开终端后运行 `uv --version`，看看有没有显示版本号。

在 `examples/stage-7/02-eval` 文件夹打开 PowerShell，依次运行以下命令。macOS／Linux 请用[另一组命令](#macos-linux)。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

两份测试都出现 `🎉`，说明 8 道题的数据格式和 5／3 分组都符合预期。重复评测、基线比较、空白回复处理和 Judge 格式检查也都通过了。这一步只用模拟回复，不需要 API 密钥。要看模型答对几道题，再运行下面的本地版。

**C4 的费用**　在本地做这道题或做完全部六道题，模型 API 费用都是 **$0**。如果也试了云端版，这一章的费用就是每次调用的费用总和，重复运行的也算。

<details markdown="1">
<summary>本地版｜用 Ollama 回答测试题</summary>

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```powershell
ollama pull qwen3.5:4b
.\.venv\Scripts\python.exe starter.py
```

第一次会跑 5 题开发组、每题 1 次，而且不写文件。要保存可比较的基线，直接复制：

```powershell
.\.venv\Scripts\python.exe starter.py --split dev --trials 3 --save-report reports/dev-baseline.json
```

改完 Prompt 或程序后，再跑：

```powershell
.\.venv\Scripts\python.exe starter.py --split dev --trials 3 --baseline reports/dev-baseline.json --save-report reports/dev-current.json
```

准备发布时才跑保留集：

```powershell
.\.venv\Scripts\python.exe starter.py --split holdout --trials 3 --save-report reports/holdout.json
```

Ollama 不收模型 API 费，但电力、硬件、下载与等待时间仍有成本。这 8 题只是教学样本，不能代表模型在你工作上的质量。

报告会保存 case ID 与模型输出，题目则留在版本化数据集；不要放秘密、个人信息或客户数据，也不要把敏感报告提交到 Git。`--trials` 限制为 1–20，避免手滑造成无上限的模型调用。

</details>

<details markdown="1">
<summary>云端版｜用 Anthropic 回答同一组题目</summary>

默认会问五道题。如果想把同一组题目试两轮，加上 `--trials 2` 就会问十次，两轮都会计费。

这道题默认用 `claude-haiku-4-5-20251001`。按[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)，每百万个输入 token 收 1 美元，每百万个输出 token 收 5 美元。

如果这个账号只用来练习，建议先设置较低的[每月支出上限](https://platform.claude.com/docs/en/api/rate-limits)。例如账号允许的话，可以先设为 1 美元。如果用的是共享账号，建议先和管理员确认预算，以免调整上限影响其他人。

<small>模型与费率核查 · 2026-12-29 UTC</small>

**PowerShell** 看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe starter_anthropic.py
```

云端版也支持上面的 `--split`、`--trials`、`--save-report` 与 `--baseline`。

```text
估算费用 = (input_tokens × $1 / 1M) + (output_tokens × $5 / 1M)
```

</details>

<a id="macos-linux"></a>
<details markdown="1">
<summary>macOS／Linux 指令</summary>

先跑测试，再用 Ollama 试一次。本地版不花模型费。

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
./.venv/bin/python test_anthropic.py
ollama pull qwen3.5:4b
./.venv/bin/python starter.py
```

想换成 Claude 试试，可以接着用下面的命令。这一步会按用量计费，费率见上面的云端版说明。

**Bash** 如果用 Mac，可以先输入 `bash` 再按 Enter，切换到 Bash。 看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python starter_anthropic.py
```

想存报告或跑保留集，把上面的 `.\.venv\Scripts\python.exe` 换成 `./.venv/bin/python`，后面照抄就好。

</details>

## 五个重要词

- **Golden／Reference Set（黄金／参考集）** 是一组经过人工核对的评测题。每题记录输入、成功条件和评分方法。把这些题目留给评测，不要拿来训练模型或用作 few-shot 提示示例。
- **Development split（开发组）**：改 Prompt 或程序时反复使用的题目；失败可以帮你修东西。
- **Holdout Set（保留集）**：像最后一张考卷。开发时先不看、不反复跑；准备发布时才用来检查是否只背熟开发题。
- **Baseline（基线）**：改东西以前保存的成绩单，而且要记住数据版本、split、模型与每题结果。
- **Regression（退步）**：新版本在同一份考卷上比基线差；先看失败题与多次 trials，再决定是否阻挡发布。

表格只收城市名称。标准答案是“台北”，助手填了“台北今天晴天”。你会给分吗？

**Deterministic evaluator（固定规则评分器）** 每次都按同一套规则评分。只要提到“台北”就算对（`substring`），这句话会通过。表格只收城市名，就要比对整个答案（`exact`），多了天气就不通过。要检查格式，也可以用正则表达式。

先决定要检查什么，再选评分规则。**LLM-as-judge** 能评开放式答案，但可能有偏差或格式错误，仍要人工抽查。

| 要检查什么 | 先用什么 | 为什么 |
|---|---|---|
| 答案必须提到 `9 a.m.`（上午 9 点开馆） | substring | 快、便宜、结果固定 |
| 公告没写票价，要回 `NOT STATED`（没写） | exact | 先讲好怎么答，对错就不用猜 |
| 必须符合 JSON schema | schema validator | 直接检查结构 |
| 语气是否清楚 | LLM-as-judge + 人工抽查 | 没有单一固定字符串 |

使用 Judge 时，程序只接受单独的 `PASS` 或 `FAIL`，会忽略大小写和首尾空白。回复 `PASS because...` 时，评测会停止并显示 `Eval stopped`。

## 只改一件事

打开 `eval_cases.json`，先看 C2 星光馆的两道题。开馆时间只要提到 `9 a.m.` 就算答对。票价那道题只能答 `NOT STATED`，多加一句解释就不算。逐题对照题目（`input`）、成功条件（`success_criteria`）和评分规则（`grader`）。`note` 用中文说明考什么，`source` 记录题目来源。

看完后，挑一题 `dev_` 开头的，换成你的助手真的答错过的问题。字段照原来的填，`id` 别和其他题重复，也别放机密。题目改了，就把 `dataset_version` 也改掉。再跑：

```powershell
.\.venv\Scripts\python.exe test.py
```

看到 `🎉` 表示格式写对了。出现错误时，先看最后一行，它会说哪里没写对。

想看模型答得对不对，可以按上面的本地版步骤运行 `starter.py`。没通过的题会列出 `id`。换过题目后，建议用新文件名另存一份基线，之后只比较同一版题目。

## 成功检查

- [ ] 每一题都有稳定且唯一的 `id`。
- [ ] 改过题目、成功条件或 grader 后，`dataset_version` 也有更新。
- [ ] 你知道开发组可以反复跑，holdout 不可边改边偷看。
- [ ] baseline 与当前报告的数据版本、split 和 case IDs 完全相同。
- [ ] 你能说明这题为什么先用固定规则，而不是 LLM Judge。
- [ ] 空答案不会被算成通过。
- [ ] 报告保留 provider、model、trials、分类结果、失败题与 improved／same／regressed。

<details markdown="1">
<summary>从 8 题教学数据走向真正的 Eval suite</summary>

教学流程是：

1. Agent 回答问题。
2. Evaluator 只看该题规则并打分。
3. Runner 保存每题结果与整体 pass rate。
4. 失败时回到具体 case，不只看一个总分。

正式项目还要加入真实用户案例、边界条件、安全案例与人工标注。门槛应由你的 baseline 与风险决定，不要照抄别人的固定百分比。

常见问题：

- cases 都太简单：加入过去真的答错过的问题。
- expected 写整句：只保留必要条件，避免同义句被误杀。
- 同一模型回答又评分：至少加入固定规则或人工抽查，降低自我偏好。
- 只保存总分：同时保存失败 `id`、模型 ID、Prompt 版本与日期。

</details>

## 📚 必读与学习资源

- ⭐⭐⭐⭐⭐ [promptfoo](https://github.com/promptfoo/promptfoo)：可把 cases、providers 和 assertions 放进版本控制。
- ⭐⭐⭐⭐⭐ [Anthropic Console Evals](https://console.anthropic.com/workbench/evals)：用官方界面创建与比较测试集。
- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **12.1 节** 介绍怎么评估助手的表现。打分前可以想想，答案里有正确的城市名称就够了吗？
- ⭐⭐⭐⭐ [LangSmith](https://smith.langchain.com/)：适合已使用 LangChain／LangGraph 的团队。
- ⭐⭐⭐⭐ [Weights & Biases Weave](https://wandb.ai/site/weave)：把 traces、数据与评测放在同一套工作流。
- ⭐⭐⭐⭐ [Braintrust](https://www.braintrust.dev/)：适合做多版本实验与结果追踪。

完整清单见 [C4 精选 Projects](../../../stages/07-multi-agent-production.zh-Hans.md#-精选-projects)。

<small>依赖包与链接核查：2026-09-13 UTC。</small>
