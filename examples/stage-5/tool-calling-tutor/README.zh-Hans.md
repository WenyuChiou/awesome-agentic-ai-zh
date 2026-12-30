<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# tool-calling-tutor — Claude Code skill

> 你问台北多少度，模型却没查天气就回答了？先按下方步骤安装助教，再到 Claude Code 输入 `/tool-calling-tutor`，告诉它你看到了什么。

对应 [C1 — 工具使用与第一个 Agent Loop](../../../stages/03-tool-use-and-hello-agent.zh-Hans.md)，也可以在 [B3](../../../stages/05-claude-code-ecosystem.zh-Hans.md) 的 5.3 节学怎么写自己的 Skill。

## 为什么这个 skill 存在

你可以先说说遇到了什么问题。助教会根据下面四种情况，建议你从哪里查起。

- 模型直接回答，没有调用工具。
- 工具选对了，但收到的数据有错，例如少了城市名称。
- 程序一直重复调用工具，或是漏了一步。
- 你还没定好工具要接收哪些数据。助教会用五个步骤带你写好**工具规格（schema）**。

## 双重用途

- **想找出练习哪里出错**：安装后输入 `/tool-calling-tutor`，粘贴你看到的结果。
- **想看一份完整的 Skill**　不用安装，直接打开 [SKILL.md](./translations/SKILL.zh-Hans.md)。先读开头的四种情况，再看助教怎么决定下一步。`references/` 里有补充资料，`evals/evals.json` 里有检查案例。

## 怎么安装

这个助教在 Claude Code 里用。还没装的话，先看[第一次打开 Claude Code](../../../resources/setup-guide.zh-Hans.md#-d--第一次打开-claude-code)。

还没有项目文件？到 [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 选择 **Code → Download ZIP** 并解压。再到最外层（包含 `stages` 和 `examples` 的文件夹）打开终端。下面两种安装方式选一种就好。

<a id="option-auser-级所有-project-共用"></a>
### 做法 A：装在个人文件夹（所有项目都能用）

```powershell
$repoRoot = Get-Location
$skillSource = Join-Path $repoRoot "examples\stage-5\tool-calling-tutor"
$skillTarget = Join-Path $env:USERPROFILE ".claude\skills\tool-calling-tutor"
New-Item -ItemType Directory -Force -Path $skillTarget | Out-Null
Copy-Item -Force -LiteralPath (Join-Path $skillSource "translations\SKILL.zh-Hans.md") -Destination (Join-Path $skillTarget "SKILL.md")
Copy-Item -Recurse -Force -LiteralPath (Join-Path $skillSource "references") -Destination $skillTarget
Copy-Item -Recurse -Force -LiteralPath (Join-Path $skillSource "evals") -Destination $skillTarget
```

繁体中文请改为复制 `SKILL.md`；英文请改为复制 `translations/SKILL.en.md`。

<a id="option-bproject-级只在这个-repo-触发"></a>
### 做法 B：装在项目里（只有这个项目能用）

```powershell
$repoRoot = Get-Location
$skillSource = Join-Path $repoRoot "examples\stage-5\tool-calling-tutor"
$skillTarget = Join-Path $repoRoot ".claude\skills\tool-calling-tutor"
New-Item -ItemType Directory -Force -Path $skillTarget | Out-Null
Copy-Item -Force -LiteralPath (Join-Path $skillSource "translations\SKILL.zh-Hans.md") -Destination (Join-Path $skillTarget "SKILL.md")
Copy-Item -Recurse -Force -LiteralPath (Join-Path $skillSource "references") -Destination $skillTarget
Copy-Item -Recurse -Force -LiteralPath (Join-Path $skillSource "evals") -Destination $skillTarget
```

<details markdown="1">
<summary>macOS/Linux 命令</summary>

选 A：所有项目共用

```bash
skill_source="examples/stage-5/tool-calling-tutor"
mkdir -p ~/.claude/skills/tool-calling-tutor
cp "$skill_source/translations/SKILL.zh-Hans.md" ~/.claude/skills/tool-calling-tutor/SKILL.md
cp -R "$skill_source/references" "$skill_source/evals" ~/.claude/skills/tool-calling-tutor/
```

选 B：只在这个项目使用

```bash
skill_source="examples/stage-5/tool-calling-tutor"
mkdir -p .claude/skills/tool-calling-tutor
cp "$skill_source/translations/SKILL.zh-Hans.md" .claude/skills/tool-calling-tutor/SKILL.md
cp -R "$skill_source/references" "$skill_source/evals" .claude/skills/tool-calling-tutor/
```
</details>

### 验证安装

在 Claude Code 中输入：

```
/tool-calling-tutor
```

如果助教问你遇到了什么问题，可以试着说“查天气时，模型漏传了城市名称”。接下来，看看助教有没有带你检查发给工具的参数。如果你一开始就说清楚了，它通常会先跟你确认，再往下查。

请用上面的命令确认安装。助教是否自动打开，还要看当时的对话内容。

打开 Claude Code 前，个人或项目的 `skills` 文件夹就已经存在了吗？如果有，Claude Code 可以检测到新添加的助教。如果这次才创建最上层的 `skills` 文件夹，请重新启动 Claude Code。

## 包含什么

```
tool-calling-tutor/
├── SKILL.md # 主 skill 档（zh-TW canonical）
├── README.md / .en.md / .zh-Hans.md # 你正在看的这份
├── references/
│ ├── debug-flowchart.md # 4-symptom 诊断流程
│ ├── schema-evolution.md # bad → good schema 4-step worked example
│ └── sdk-diff.md # Anthropic vs OpenAI-compat 并排对照
│ （以上每份都有 .en.md / .zh-Hans.md 翻译）
├── translations/
│ ├── SKILL.en.md # SKILL.md 英文版（给英语用户装）
│ └── SKILL.zh-Hans.md # SKILL.md 简体版
└── evals/
    ├── evals.json # 5 个离线 contract case
    └── check_evals.py # 不调用 model 的检查器
```

## 跑 evals（选择性）

回到项目最外层，粘贴这行就能检查助教的五个练习案例。

```powershell
python examples/stage-5/tool-calling-tutor/evals/check_evals.py
```

用 `uv` 装 Python 的话，把 `python` 换成 `uv run --python 3.12 python`。

看到 `PASS: 5/5`，表示五个案例都写了预期行为，链接的参考文件也都能找到。这一步不会调用模型。想评估模型的实际回答，可以再看 [promptfoo](https://github.com/promptfoo/promptfoo)。这份 `evals.json` 供本示例使用。

## 跟其他资源的关系

1. 在 [C1 的天气示例](../../stage-3/01-function-calling/README.zh-Hans.md)选本地版，执行 `python starter.py`。
2. 如果看到 `Expected exactly one tool call; received 0.`，说明模型没有请程序查天气。安装助教后，在 Claude Code 输入 `/tool-calling-tutor`，粘贴这行消息，问：“我该先检查哪里？”
3. 按建议改一处，再运行 `python starter.py`。看到 `C1 Exercise 1 Ollama check passed`，就表示这次成功了。

想查工具可以接收哪些数据，请看[工具规格速查表](../../../resources/schema-design-cheatsheet.zh-Hans.md)。遇到不熟悉的词，可以查[术语表](../../../resources/glossary.zh-Hans.md)。

## 不处理什么

| 情境 | 去哪里 |
|---|---|
| LangChain / LangGraph / CrewAI / Pydantic AI | C3 |
| 写 MCP server / client | `resources/cookbook.zh-Hans.md` 2 |
| Production observability / cost tracking | C4 |
| 一般 prompt engineering | Stage 2 |

## 延伸

- **换成你习惯的说法**：在 SKILL.md 最上面的 `description` 加上你常用的句子，它会更容易被叫出来。
- **记下你碰到的怪情况**：在 `references/` 的 debug-flowchart 里新增一节。
- **改成你的版本**：这个 Skill 就是 B3 5.3 的示范，欢迎复制一份来改。

<details markdown="1">
<summary>当前来源</summary>

简短的当前参考（检查于 2026-08-28 UTC）：[Claude Code skills](https://code.claude.com/docs/en/skills)、[Agent Skills](https://agentskills.io)、[Anthropic skills](https://github.com/anthropics/skills) 与 [promptfoo](https://github.com/promptfoo/promptfoo)。
</details>

## License

授权和这个 repo 一样是 MIT，使用前先读 [LICENSE](../../../LICENSE)。
