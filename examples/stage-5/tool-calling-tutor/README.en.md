<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# tool-calling-tutor — Claude Code skill

> You ask for the temperature in Taipei, but the model answers without checking the weather. Follow the steps below to install the tutor. Then type `/tool-calling-tutor` in Claude Code and describe what you saw.

Use this with [C1 — Tool Use & Your First Agent Loop](../../../stages/03-tool-use-and-hello-agent.en.md). To write your own Skill, see section 5.3 in [B3](../../../stages/05-claude-code-ecosystem.en.md).

## Why this skill exists

Describe what happened. The tutor uses these four situations to choose what to check next.

- The model answers without calling the tool.
- It picks the right tool but sends the wrong data, such as a missing city name.
- The program keeps calling tools or skips a step.
- You haven’t decided what data the tool should accept yet. The tutor walks you through five steps to write its **schema**.

## Dual purpose

- **To fix an exercise**, install the tutor, type `/tool-calling-tutor`, and paste the result you saw.
- **To see how a Skill works**, open [SKILL.md](./translations/SKILL.en.md) without installing it. Start with the four cases and follow how the tutor decides what to check next. The supporting material is in `references/` and the test cases are in `evals/evals.json`.

## Install

The tutor runs inside Claude Code. If you have not installed it, see [Open Claude Code for the first time](../../../resources/setup-guide.en.md#-d--open-claude-code-for-the-first-time).

Need the project files? On [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh), choose **Code → Download ZIP** and unzip the file. Then open a terminal in the folder that contains `stages` and `examples`. Choose one of the two install options below.

### Option A: user-level (shared across all projects)

```powershell
$repoRoot = Get-Location
$skillSource = Join-Path $repoRoot "examples\stage-5\tool-calling-tutor"
$skillTarget = Join-Path $env:USERPROFILE ".claude\skills\tool-calling-tutor"
New-Item -ItemType Directory -Force -Path $skillTarget | Out-Null
Copy-Item -Force -LiteralPath (Join-Path $skillSource "translations\SKILL.en.md") -Destination (Join-Path $skillTarget "SKILL.md")
Copy-Item -Recurse -Force -LiteralPath (Join-Path $skillSource "references") -Destination $skillTarget
Copy-Item -Recurse -Force -LiteralPath (Join-Path $skillSource "evals") -Destination $skillTarget
```

For Traditional Chinese, copy `SKILL.md` instead. For Simplified Chinese, copy `translations/SKILL.zh-Hans.md` instead.

### Option B: project-level (only triggers in this repo)

```powershell
$repoRoot = Get-Location
$skillSource = Join-Path $repoRoot "examples\stage-5\tool-calling-tutor"
$skillTarget = Join-Path $repoRoot ".claude\skills\tool-calling-tutor"
New-Item -ItemType Directory -Force -Path $skillTarget | Out-Null
Copy-Item -Force -LiteralPath (Join-Path $skillSource "translations\SKILL.en.md") -Destination (Join-Path $skillTarget "SKILL.md")
Copy-Item -Recurse -Force -LiteralPath (Join-Path $skillSource "references") -Destination $skillTarget
Copy-Item -Recurse -Force -LiteralPath (Join-Path $skillSource "evals") -Destination $skillTarget
```

<details markdown="1">
<summary>macOS/Linux commands</summary>

Option A: Use the tutor in all projects

```bash
skill_source="examples/stage-5/tool-calling-tutor"
mkdir -p ~/.claude/skills/tool-calling-tutor
cp "$skill_source/translations/SKILL.en.md" ~/.claude/skills/tool-calling-tutor/SKILL.md
cp -R "$skill_source/references" "$skill_source/evals" ~/.claude/skills/tool-calling-tutor/
```

Option B: Use the tutor only in this project

```bash
skill_source="examples/stage-5/tool-calling-tutor"
mkdir -p .claude/skills/tool-calling-tutor
cp "$skill_source/translations/SKILL.en.md" .claude/skills/tool-calling-tutor/SKILL.md
cp -R "$skill_source/references" "$skill_source/evals" .claude/skills/tool-calling-tutor/
```
</details>

### Verify the install

Enter this command in Claude Code:

```
/tool-calling-tutor
```

The tutor should ask what happened. Try “The model called the weather tool but left out the city.” It should guide you through checking the arguments sent to the tool. If you describe the problem up front, it should confirm what it understood and continue.

Use the command above to check the installation. Whether the tutor opens automatically depends on the conversation.

Claude Code can detect a new tutor in an existing personal or project `skills` directory. Restart Claude Code if you created the top-level `skills` directory during this session.

## What's inside

```
tool-calling-tutor/
├── SKILL.md # main skill file (zh-TW canonical)
├── README.md / .en.md / .zh-Hans.md # this file
├── references/
│ ├── debug-flowchart.md # 4-symptom diagnostic
│ ├── schema-evolution.md # bad → good schema worked example
│ └── sdk-diff.md # Anthropic vs OpenAI-compat side-by-side
│ (each has .en.md / .zh-Hans.md translations)
├── translations/
│ ├── SKILL.en.md # English version of SKILL.md
│ └── SKILL.zh-Hans.md # Simplified Chinese version
└── evals/
    ├── evals.json # 5 offline contract cases
    └── check_evals.py # checker that does not call a model
```

## Run evals (optional)

From the top-level project folder, run this command to check the tutor’s five practice cases.

```powershell
python examples/stage-5/tool-calling-tutor/evals/check_evals.py
```

If you installed Python with `uv`, replace `python` with `uv run --python 3.12 python`.

If you see `PASS: 5/5`, all five cases describe the expected behavior and the referenced files were found. This check runs without a model. To grade actual model responses, see [promptfoo](https://github.com/promptfoo/promptfoo). The bundled `evals.json` is for this example’s checker.

## Relationship to other resources

1. Open the [C1 weather example](../../stage-3/01-function-calling/README.en.md), choose the local version, and run `python starter.py`.
2. If you see `Expected exactly one tool call; received 0.`, the model didn’t ask the program to check the weather. After installing the tutor, type `/tool-calling-tutor` in Claude Code, paste the message, and ask, “What should I check first?”
3. Make one change and run `python starter.py` again. Look for `C1 Exercise 1 Ollama check passed` to confirm it worked.

To check what data a tool can accept, use the [schema design cheatsheet](../../../resources/schema-design-cheatsheet.en.md). Look up unfamiliar terms in the [glossary](../../../resources/glossary.en.md).

## What this skill does NOT handle

| Situation | Route to |
|---|---|
| LangChain / LangGraph / CrewAI / Pydantic AI | C3 |
| Building MCP server / client | `resources/cookbook.en.md` 2 |
| Production observability / cost tracking | C4 |
| General prompt engineering | Stage 2 |

## Extensions

- **Use your own words**: add phrases you often use to the `description` at the top of SKILL.md, so it gets picked up more easily.
- **Note the odd cases you hit**: add a section to debug-flowchart in `references/`.
- **Make it yours**: this Skill is the example for B3, section 5.3. Copy it and change it.

<details markdown="1">
<summary>Current sources</summary>

Small, current references (checked 2026-08-28 UTC): [Claude Code skills](https://code.claude.com/docs/en/skills), [Agent Skills](https://agentskills.io), [Anthropic skills](https://github.com/anthropics/skills), and [promptfoo](https://github.com/promptfoo/promptfoo).
</details>

## License

MIT, the same as this repo. Read the [LICENSE](../../../LICENSE) before you use it.
