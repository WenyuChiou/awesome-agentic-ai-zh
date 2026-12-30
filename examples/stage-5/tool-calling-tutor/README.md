<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# tool-calling-tutor — Claude Code skill

> 你問台北幾度，模型卻沒查天氣就回答了？先照下方步驟安裝助教，再到 Claude Code 輸入 `/tool-calling-tutor`，告訴它你看到了什麼。

對應 [C1 — 工具使用與第一個 Agent Loop](../../../stages/03-tool-use-and-hello-agent.md)，也可以在 [B3](../../../stages/05-claude-code-ecosystem.md) 的 5.3 節學怎麼寫自己的 Skill。

## 為什麼這個 skill 存在

你可以先說說遇到了什麼問題。助教會根據下面四種情況，建議你從哪裡查起。

- 模型直接回答，沒有呼叫工具。
- 工具選對了，但收到的資料有錯，例如少了城市名稱。
- 程式一直重複呼叫工具，或是漏了一步。
- 你還沒定好工具要收哪些資料。助教會用五個步驟帶你寫好**工具規格（schema）**。

## 雙重用途

- **想修好練習**：安裝後輸入 `/tool-calling-tutor`，貼上你看到的結果。
- **想看一份完整的 Skill**　不用安裝，直接打開 [SKILL.md](./SKILL.md)。先讀開頭的四種情況，再看助教怎麼決定下一步。`references/` 裡有補充資料，`evals/evals.json` 裡有檢查案例。

## 怎麼安裝

這個助教在 Claude Code 裡用。還沒裝的話，先看[第一次開 Claude Code](../../../resources/setup-guide.md#-d--第一次開-claude-code)。

還沒有專案檔案？到 [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 選 **Code → Download ZIP** 並解壓縮。再到最外層（放著 `stages` 和 `examples` 的資料夾）開啟終端機。下面兩種安裝方式選一種就好。

<a id="option-auser-級所有-project-共用"></a>
### 做法 A：裝在個人資料夾（所有專案都能用）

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

<a id="option-bproject-級只在這個-repo-觸發"></a>
### 做法 B：裝在專案裡（只有這個專案能用）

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

如果助教問你遇到了什麼問題，可以試著說「查天氣時，模型漏傳了城市名稱」。接下來，看看助教有沒有帶你檢查送給工具的參數。如果你一開始就說清楚了，它通常會先跟你確認，再往下查。

請用上面的指令確認安裝。助教是否自動開啟，還要看當時的對話內容。

開啟 Claude Code 前，個人或專案的 `skills` 資料夾就已經存在了嗎？如果有，Claude Code 可以偵測到新加的助教。如果這次才建立最上層的 `skills` 資料夾，請重新啟動 Claude Code。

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

用 `uv` 裝 Python 的話，把 `python` 換成 `uv run --python 3.12 python`。

看到 `PASS: 5/5`，表示五個案例都寫了預期行為，連到的參考檔案也都找得到。這一步不會呼叫模型。想評估模型的實際回答，可以再看 [promptfoo](https://github.com/promptfoo/promptfoo)。這份 `evals.json` 是給本範例用的。

## 跟其他資源的關係

1. 在 [C1 的天氣範例](../../stage-3/01-function-calling/README.md)選本機版，執行 `python starter.py`。
2. 如果看到 `Expected exactly one tool call; received 0.`，表示模型沒有請程式查天氣。安裝助教後，在 Claude Code 輸入 `/tool-calling-tutor`，貼上這行訊息，問：「我該先檢查哪裡？」
3. 按建議改一處，再執行 `python starter.py`。看到 `C1 Exercise 1 Ollama check passed`，就表示這次成功了。

想查工具可以收哪些資料，請看[工具規格速查表](../../../resources/schema-design-cheatsheet.md)。遇到不熟的詞，可以查[名詞表](../../../resources/glossary.md)。

## 不處理什麼

| 情境 | 去哪裡 |
|---|---|
| LangChain / LangGraph / CrewAI / Pydantic AI | C3 |
| 寫 MCP server / client | `resources/cookbook.md` 2 |
| Production observability / cost tracking | C4 |
| 一般 prompt engineering | Stage 2 |

## 延伸

- **換成你習慣的說法**：在 SKILL.md 最上面的 `description` 加上你常用的句子，它會比較容易被叫出來。
- **記下你碰到的怪狀況**：在 `references/` 的 debug-flowchart 裡新增一節。
- **改成你的版本**：這個 Skill 就是 B3 5.3 的示範，歡迎複製一份來改。

<details markdown="1">
<summary>目前來源</summary>

簡短的目前參考（檢查於 2026-08-28 UTC）：[Claude Code skills](https://code.claude.com/docs/en/skills)、[Agent Skills](https://agentskills.io)、[Anthropic skills](https://github.com/anthropics/skills) 與 [promptfoo](https://github.com/promptfoo/promptfoo)。
</details>

## License

授權和這個 repo 一樣是 MIT，使用前先讀 [LICENSE](../../../LICENSE)。
