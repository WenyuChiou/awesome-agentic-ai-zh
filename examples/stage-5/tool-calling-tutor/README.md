<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# tool-calling-tutor — Claude Code skill

> 你問台北幾度，模型卻沒查天氣就回答了？先照下方步驟安裝助教，再到 Claude Code 輸入 `/tool-calling-tutor`，告訴它你看到了什麼。

對應 [Stage 3 — 工具使用與第一個 Agent Loop](../../../stages/03-tool-use-and-hello-agent.md)，也可以在 [Stage 5](../../../stages/05-claude-code-ecosystem.md) 的 5.3 節學怎麼寫自己的 Skill。

## 為什麼這個 skill 存在

先說你卡在哪裡。助教會依照這四種情況，帶你檢查下一步。

- 模型直接回答，沒有呼叫工具。
- 工具選對了，但收到的資料有錯，例如少了城市名稱。
- 程式一直重複呼叫工具，或是漏了一步。
- 你還沒定好工具要收哪些資料。助教會用五個步驟帶你寫好**工具規格（schema）**。

## 雙重用途

- **想修好練習**：安裝後輸入 `/tool-calling-tutor`，貼上你看到的結果。
- **想寫自己的助教**：打開 [SKILL.md](./SKILL.md)，看它怎麼說明何時使用、何時跳過。`references/` 放補充資料，`evals/evals.json` 放檢查案例。

## 怎麼安裝

在專案最外層（放著 `stages` 和 `examples` 的資料夾）開啟終端機。下面兩種安裝方式選一種就好。

### Option A：user 級（所有 project 共用）

```powershell
$repoRoot = Get-Location
$skillSource = Join-Path $repoRoot "examples\stage-5\tool-calling-tutor"
$skillTarget = Join-Path $env:USERPROFILE ".claude\skills\tool-calling-tutor"
New-Item -ItemType Directory -Force -Path $skillTarget | Out-Null
Copy-Item -Force -LiteralPath (Join-Path $skillSource "SKILL.md") -Destination (Join-Path $skillTarget "SKILL.md")
Copy-Item -Recurse -Force -LiteralPath (Join-Path $skillSource "references") -Destination $skillTarget
Copy-Item -Recurse -Force -LiteralPath (Join-Path $skillSource "evals") -Destination $skillTarget
```

English 請改複製 `translations/SKILL.en.md`；簡體中文請改複製 `translations/SKILL.zh-Hans.md`。

### Option B：project 級（只在這個 repo 觸發）

```powershell
$repoRoot = Get-Location
$skillSource = Join-Path $repoRoot "examples\stage-5\tool-calling-tutor"
$skillTarget = Join-Path $repoRoot ".claude\skills\tool-calling-tutor"
New-Item -ItemType Directory -Force -Path $skillTarget | Out-Null
Copy-Item -Force -LiteralPath (Join-Path $skillSource "SKILL.md") -Destination (Join-Path $skillTarget "SKILL.md")
Copy-Item -Recurse -Force -LiteralPath (Join-Path $skillSource "references") -Destination $skillTarget
Copy-Item -Recurse -Force -LiteralPath (Join-Path $skillSource "evals") -Destination $skillTarget
```

<details markdown="1">
<summary>macOS/Linux 指令</summary>

選 A：所有專案共用

```bash
skill_source="examples/stage-5/tool-calling-tutor"
mkdir -p ~/.claude/skills/tool-calling-tutor
cp "$skill_source/SKILL.md" ~/.claude/skills/tool-calling-tutor/SKILL.md
cp -R "$skill_source/references" "$skill_source/evals" ~/.claude/skills/tool-calling-tutor/
```

選 B：只在這個專案使用

```bash
skill_source="examples/stage-5/tool-calling-tutor"
mkdir -p .claude/skills/tool-calling-tutor
cp "$skill_source/SKILL.md" .claude/skills/tool-calling-tutor/SKILL.md
cp -R "$skill_source/references" "$skill_source/evals" .claude/skills/tool-calling-tutor/
```
</details>

### 驗證安裝

在 Claude Code 中輸入：

```
/tool-calling-tutor
```

預期：skill 會開啟，並詢問或確認對應的 symptom 路線。這是確定的安裝檢查。自動載入會受上下文影響，不能當作安裝成功的證明。

Claude Code 會在目前 session 偵測既有 personal 或 project skills 目錄中的變更。只有在 session 開始時頂層 skills 目錄不存在，才需要重啟。

## 包含什麼

```
tool-calling-tutor/
├── SKILL.md # 主 skill 檔（zh-TW canonical）
├── README.md / .en.md / .zh-Hans.md # 你正在看的這份
├── references/
│ ├── debug-flowchart.md # 4-symptom 診斷流程
│ ├── schema-evolution.md # bad → good schema 4-step worked example
│ └── sdk-diff.md # Anthropic vs OpenAI-compat 並排對照
│ （以上每份都有 .en.md / .zh-Hans.md 翻譯）
├── translations/
│ ├── SKILL.en.md # SKILL.md 英文版（給英語使用者裝）
│ └── SKILL.zh-Hans.md # SKILL.md 簡體版
└── evals/
    ├── evals.json # 5 個離線 contract case
    └── check_evals.py # 不呼叫 model 的檢查器
```

## 跑 evals（選擇性）

回到專案最外層，貼上這行就能檢查助教的五個練習案例。

```powershell
python examples/stage-5/tool-calling-tutor/evals/check_evals.py
```

看到 `PASS: 5/5`，表示五個案例都寫了預期行為，連到的參考檔案也都找得到。這一步不會呼叫模型。想評估模型的實際回答，可以再看 [promptfoo](https://github.com/promptfoo/promptfoo)。這份 `evals.json` 是給本範例用的。

## 跟其他資源的關係

1. 在 [Stage 3 的天氣範例](../../stage-3/01-function-calling/README.md)選本機路線，執行 `python starter.py`。
2. 如果看到 `Expected exactly one tool call; received 0.`，表示模型沒有請程式查天氣。安裝助教後，在 Claude Code 輸入 `/tool-calling-tutor`，貼上這行訊息，問：「我該先檢查哪裡？」
3. 按建議改一處，再執行 `python starter.py`。看到 `Stage 3 Exercise 1 Ollama check passed`，就表示這次成功了。

想查工具可以收哪些資料，請看[工具規格速查表](../../../resources/schema-design-cheatsheet.md)。遇到不熟的詞，可以查[名詞表](../../../resources/glossary.md)。

## 不處理什麼

| 情境 | 路 |
|---|---|
| LangChain / LangGraph / CrewAI / Pydantic AI | Stage 4 |
| 寫 MCP server / client | `resources/cookbook.md` 2 |
| Production observability / cost tracking | Stage 7 |
| 一般 prompt engineering | Stage 2 |

## 延伸

- **改 trigger phrases**：在 SKILL.md frontmatter `description` 加你自己常用的觸發句
- **加你的 case 到 references/**：debug-flowchart 裡開新 Section、把你碰到的 weird case 記下來
- **fork 成你的版本**：這個 skill 設計就是 Stage 5 5.3 的 meta-example、歡迎 fork

<details markdown="1">
<summary>目前來源</summary>

簡短的目前參考（檢查於 2026-08-28 UTC）：[Claude Code skills](https://code.claude.com/docs/en/skills)、[Agent Skills](https://agentskills.io)、[Anthropic skills](https://github.com/anthropics/skills) 與 [promptfoo](https://github.com/promptfoo/promptfoo)。
</details>

## License

跟 repo 一致（MIT）。Skill body 改寫、fork、商用都 OK。
