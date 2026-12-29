# 派工範例集

> **繁體中文** | [简体中文](./subagent-cookbook.zh-Hans.md) | [English](./subagent-cookbook.en.md)

> **這件事值得多找一個助手嗎？** 兩件事能分開做嗎？做完後，你看得出結果對不對嗎？如果還不確定，先看[適合留在原對話的四種情況](#什麼時候不該派子助手)。
>
> 📋 [B4 的 5.5](../stages/05-claude-code-ecosystem.md#55--subagentsclaude-code-原生-multi-agent-機制-2025-新功能) 介紹子助手（subagent）。這裡整理了 **15 個情境**。每個情境都會說明適合用哪個子助手、什麼時候用不到，並附上可以直接複製的提示詞（Prompt）。
>
> ⚠️ **第一次用子助手？** 先看 B4 5.5 的[派 Subagent 前的三個檢查](../stages/05-claude-code-ecosystem.md#subagent-preflight-checks)，把工具和回合數限制好再開始。
>
> **用別家助手？** Codex、Antigravity、Grok Build 和 Copilot 也能分工，做法見 [B4 的對照表](../stages/05-claude-code-ecosystem.md#ecosystems)。

---

<a id="怎麼讀這份-cookbook"></a>
## 怎麼讀這份範例集

每個範例（Recipe）都分成同樣的 4 段：

<div align="center" markdown="1">

| 段 | 內容 | 為什麼有這段 |
|:---|:---|:---|
| **情境** | 你今天可能會碰到的狀況 | 從「我遇到什麼問題」開始找就好 |
| **Subagent** | 用哪一個子助手（`code-reviewer` 要先自己建立，其他是內建） | 名字直接複製，不用猜 |
| **Prompt 範本** | 可以直接貼上的提示詞 | 不用自己從頭想 |
| **何時不用** | 有更簡單的做法時 | 小事自己做比較快 |

</div>

> 💡 **怎麼派子助手**：把提示詞**直接貼進 Claude Code 的對話框**就好，不用記指令，也沒有特別的格式。Claude 會找對應的子助手去做，做完再把重點帶回來。想指定哪一個，就在開頭加一句「請派 `Explore` 去做」。
>
> 📌 不知道該把任務交給哪個助手？先看本頁最後的 [Recipe 索引](#recipe-索引依子助手找)。選好後，再從這裡的 15 個例子找一個試試。

---

<a id="先確認你有哪些-subagent-可用"></a>
## 先確認你有哪些子助手可用

在 Claude Code 裡直接問：「你現在可以派哪些 subagent？」它會列出內建的、外掛（plugin）帶來的，還有你自己寫的。新版的 `/agents` 不再顯示清單。

這份範例集會用到四個**內建**的子助手：`Explore`、`Plan`、`general-purpose` 和 `claude-code-guide`（2026-12-22 查核[官方文件](https://code.claude.com/docs/en/sub-agents)）。

**`code-reviewer` 不是內建的，要先自己建立。** Recipe 1、4、8 會用到它。在專案裡新增 `.claude/agents/code-reviewer.md`，貼上這段再存檔，等幾秒就能用：

```markdown
---
name: code-reviewer
description: Reviews code changes for bugs, security issues, and missing tests.
tools: Read, Glob, Grep, Bash
---

You review code changes. Use git diff or git log to find what changed,
then read the related files. Report each problem with file:line and a
suggested fix. Do not edit files.
```

Claude 找不到它時，再重開一次 Claude Code。不想建檔案，就請 Claude 改派 `general-purpose`，提示詞照用。

> 📌 每個內建子助手的用途，以[官方清單](https://code.claude.com/docs/en/sub-agents)為準。什麼工作值得分出去，看 [B4 的 5.5](../stages/05-claude-code-ecosystem.md#可派遣的-subagent-有哪些)。哪種任務用哪一個，看本頁最後的索引。

> 💡 **Claude 列出的名稱跟這一頁不一樣？** 可能是你裝了外掛，或 Claude Code 的版本不同。找用途最接近的來用就好。例如沒有 `Explore`，用 `general-purpose` 也能找檔案。

都確認好了，就從下面 15 個範例挑一個符合你情況的，把 Prompt 範本貼進 Claude Code。

---

<a id="15-個-recipe"></a>
## 15 個範例

<a id="recipe-1-寫完一批新-code要-commit-前的-review"></a>
### Recipe 1：寫完一批程式，commit 前先檢查

**情境**：你剛寫了 50 行以上的新程式，想在 commit 之前，先看看有沒有錯誤或安全問題。

**Subagent**：`code-reviewer`

**Prompt 範本**：
```
Review the staged changes in this repo (git diff --cached).
Focus on: (1) security issues (hardcoded secrets, SQL injection, XSS),
(2) error handling gaps, (3) missing tests, (4) violations of CLAUDE.md
conventions. Per-category PASS/FAIL + concrete fix for each issue with
file:line reference + overall verdict (APPROVE / REQUEST CHANGES).
```

**何時不用**：只改錯字或排版，不到 20 行。自己看一下 `git diff` 就好，不用多花額度。

---

<a id="recipe-2-進新-repo不知該從哪個-file-開始讀"></a>
### Recipe 2：第一次看別人的專案，不知道從哪個檔案開始

**情境**：你剛複製一份別人的專案，`README.md` 沒寫清楚該從哪裡開始看。

**Subagent**：`Explore`

**Prompt 範本**：
```
Map the entry points and core structure of this codebase. Report:
(1) main entry script(s) — what file gets run first,
(2) core module organization — top 3-5 directories and what each does,
(3) test directory layout,
(4) any "where to start reading" guidance in docs/.
Under 300 words with file paths.
```

**何時不用**：你已經知道要看哪個檔案，直接請 Claude 讀它就好。

---

<a id="recipe-3-設計-refactor--migration-plan先想清楚再動手"></a>
### Recipe 3：要大改程式，先列計畫再動手

**情境**：你要重新整理一大塊程式，或換成另一套框架，想先有一份步驟再開始。

**Subagent**：`Plan`

**Prompt 範本**：
```
Design a step-by-step plan to refactor <module-name> (currently a single
file with tight coupling) into clear, testable components with explicit
interfaces. Include: (1) phased breakdown (≤ 5 phases), (2) which files
touched per phase, (3) what tests gate each phase, (4) rollback strategy
if a phase fails. Don't write code — just the plan.
```

**何時不用**：只改一兩個檔案。直接動手就好，不用先請它列計畫。

---

<a id="recipe-4-多檔--跨-locale-parity-審查"></a>
### Recipe 4：好幾種語言的版本，內容有沒有對上

**情境**：你改了繁中、簡中、英文三個版本，想確認三邊講的是同一件事。

**Subagent**：`code-reviewer`

**Prompt 範本**：
```
Review the staged diff for cross-locale parity across the 3 locale
variants of <file-stem> (.md / .zh-Hans.md / .en.md). Check: (1) same
section structure (## headers match), (2) same table row counts, (3)
same required terms present in each locale, (4) locale conventions
correct (zh-Hans uses "" not 「」; en uses English). Report per-file
PASS/FAIL.
```

**何時不用**：專案只有一種語言，沒有東西要對。

---

<a id="recipe-5-多-source-fact-check--research"></a>
### Recipe 5：查好幾個來源，確認一件事是不是真的

**情境**：你要引用一個說法，但不確定幾個來源講的是不是同一件事，想互相比對。

**Subagent**：`general-purpose`

**Prompt 範本**：
```
Fact-check this claim: "<claim>". Search for: (1) primary source / official
docs / paper, (2) 2-3 independent secondary sources, (3) any contradictions
or version differences. Report: confirmed / contradicted / nuanced, with
direct quotes and URLs. Under 400 words.
```

**何時不用**：你已經有一個可靠的官方來源，直接讀它就好。

---

<a id="recipe-6-找某個-symbol--function-在哪定義"></a>
### Recipe 6：找一個函式寫在哪裡

**情境**：程式裡到處都用到 `parse_config`，你想知道它寫在哪個檔案。

**Subagent**：`Explore`

**Prompt 範本**：
```
Find where `<symbol-name>` is defined in this codebase. Report: (1) the
file:line where it's defined, (2) what it does (1-line summary), (3) which
files import / use it (top 5). Use Grep, not full file reads.
```

**何時不用**：你的編輯器可以直接跳到定義（Go to definition），那樣更快。

---

<a id="recipe-7-比較多-paper--source-的-claim-是否一致"></a>
### Recipe 7：幾篇論文說法不同，差在哪裡

**情境**：你在寫文獻回顧，三篇論文對同一件事說法不同，不知道該相信哪一篇。

**Subagent**：`general-purpose`

**Prompt 範本**：
```
Find and compare 3 independent sources on the topic <topic>. For each
source, capture: title + author + year + URL. Then report: (1) what
they agree on, (2) where they disagree (with direct quotes), (3) which
is most recent / authoritative, (4) suggested phrasing if you had to
summarize the consensus. Flag if a key source is behind a paywall and
unreadable.
```

**何時不用**：三篇都出自同一個作者或同一個研究團隊，比不出不同的看法。

---

<a id="recipe-8-release-commit-security-audit"></a>
### Recipe 8：發布新版本前，再掃一次安全問題

**情境**：你要發布 v1.0 或升級大版本，想在發布前做最後一次安全檢查。

**Subagent**：`code-reviewer`

**Prompt 範本**：
```
Pre-release security audit for <release-tag> (use git log to find the
relevant commit range since last release). Check: (1) hardcoded
credentials / API keys, (2) eval() / exec() / shell injection risks,
(3) deprecated dependencies with known CVEs, (4) any auth / session
handling changes since last release, (5) public API surface changes
(breaking? documented?). Per-category PASS/FAIL + remediation per
finding.
```

**何時不用**：只改一行的小修正，自己看一眼就好。

---

<a id="recipe-9-評估架構變動的-blast-radius"></a>
### Recipe 9：改一個共用的地方，會影響多少檔案

**情境**：你想改一個很多地方都在用的類別或工具函式，不確定會牽動多少檔案。

**Subagent**：`Plan`

**Prompt 範本**：
```
Assess the blast radius of changing <component>. Report: (1) direct
dependents (which files import this), (2) indirect dependents (transitive
imports), (3) tests that gate the change, (4) suggested rollout order
(safest → riskiest), (5) feature flag / kill switch strategy if available.
Don't make the change yet — just the impact analysis.
```

**何時不用**：只改一個檔案內部，影響不到別處，就不用評估。

---

<a id="recipe-10-spawn-並行-subagent-跑同一任務--多目標"></a>
### Recipe 10：同時派幾個子助手，各做一份同樣的工作

**情境**：有四個檔案要做同樣的檢查，你想讓四份同時進行。

**Subagent**：`general-purpose`（一個檔案派一個）

> 💡 **怎麼同時做**：把四個檔案寫在同一則提示詞，請 Claude 分給不同的子助手。送出後看一下執行狀態，確認是不是真的同時在跑。

**Prompt 範本**（換成你的四個檔案路徑）：
```
Use separate subagents to audit these files in parallel: A.md, B.md, C.md, D.md.
Each subagent reports on one file. Check: (1) over-engineering
jargon without first-use explanation, (2) clarity (long sentences,
vague pronouns), (3) unsupported % claims, (4) persona-fit (wrong
technical level for the file's stated target audience — see the
file's banner / intro callout for who it's for). Report 4-category
PASS/FAIL + fix-list with line numbers. Under 500 words.
```

**何時不用**：只有一個檔案，派一個就夠了。

---

<a id="recipe-11-找跨-repo-的相似-implementation"></a>
### Recipe 11：另一個專案裡，有沒有類似的寫法

**情境**：你在一個專案看到不錯的寫法，想知道另一個專案有沒有類似的。

**Subagent**：`Explore`

**Prompt 範本**：
```
In <repo-path>, search for code patterns similar to: <description of
pattern, e.g., "retry decorator with exponential backoff">. Report:
(1) up to 5 candidates with file:line, (2) brief description of each,
(3) which is most idiomatic for this codebase's style.
```

**何時不用**：你已經知道函式名稱。用 Recipe 6 直接找比較快。

---

<a id="recipe-12-llm-as-judge-evalstructured-pass--fail"></a>
### Recipe 12：請子助手當評審，逐題判斷有沒有過

**情境**：你跑了 100 題測試，要判斷每一題的輸出符不符合規格，不想一題一題看。

**Subagent**：`general-purpose`

**Prompt 範本**：
```
Evaluate the agent outputs in <eval-file.jsonl> against the spec stated
in the file's first 5 lines (or in <spec-file.md>). For each row: PASS /
FAIL with 1-sentence reason. Aggregate: pass rate + top-3 failure modes.
Output as structured JSON: {"case_id": "...", "verdict": "PASS|FAIL",
"reason": "..."}.
```

**何時不用**：不到 5 題，自己看比較快。答案好不好要靠個人感覺的，也先不要交給模型評。

---

<a id="recipe-13-ui-component-design--accessibility-audit"></a>
### Recipe 13：檢查網頁元件，手機、鍵盤和螢幕報讀都能用嗎

**情境**：你寫好一個 React 元件，想確認螢幕報讀軟體讀得懂、只用鍵盤也能操作、手機上不會跑版。

**Subagent**：`general-purpose`

**Prompt 範本**：
```
Audit <component-file> for: (1) ARIA roles + labels (screen reader
compatibility), (2) keyboard navigation (tab order, Enter / Esc / arrows
behavior), (3) responsive breakpoints (mobile 360px / tablet 768px /
desktop 1280px), (4) color contrast (WCAG AA), (5) touch target size
(≥ 44px). Report per-category findings + fixes.
```

**何時不用**：後端程式或終端機工具，沒有畫面可以檢查。

---

<a id="recipe-14-問-claude-code-feature-怎麼用"></a>
### Recipe 14：問 Claude Code 的功能怎麼用

**情境**：你忘了 hooks 怎麼設定，或忘了某個設定檔要填哪些欄位，想查文件。

**Subagent**：`claude-code-guide`

**Prompt 範本**：
```
How do I <specific Claude Code feature question, e.g., "configure a
PreToolUse hook to block dangerous bash commands">? Show: (1) minimum
config in settings.json, (2) example hook script (Python or shell),
(3) 1 common gotcha, (4) where in the official docs to read more.
```

**何時不用**：你以前設定過。直接看自己的 `~/.claude/settings.json` 比較快。

---

<a id="recipe-15-寫-react-form-validation-邏輯"></a>
### Recipe 15：寫一個會檢查輸入內容的 React 表單

**情境**：你要做一個註冊表單，使用者一邊打字，畫面就一邊檢查 Email 格式和密碼強度。

**Subagent**：`general-purpose`

**Prompt 範本**：
```
Implement a React sign-up form with: (1) email format validation
(real-time, debounce 300ms), (2) password strength meter (≥ 8 chars,
mixed case, digit, symbol), (3) inline error messages with ARIA
live region, (4) submit button disabled until valid. Use <library, e.g.,
React Hook Form + Zod>. Include: component code, validation schema,
1 happy-path test, 1 error-path test.
```

**何時不用**：你的專案不是用 React。先把提示詞裡的 React 和套件名稱換成你用的。

---

<a id="recipe-索引按-subagent-type-找"></a>

## Recipe 索引（依子助手找）

不確定該用哪個子助手？看右欄，找最像你的任務：

<div align="center" markdown="1">

| Subagent | 適合的範例 |
|:---|:---|
| `code-reviewer` | **1**（commit 前檢查）、**4**（比對多語言版本）、**8**（發布前的安全檢查） |
| `Explore` | **2**（看懂別人的專案）、**6**（找函式）、**11**（找類似的寫法） |
| `Plan` | **3**（大改前的計畫）、**9**（改動會影響多少檔案） |
| `general-purpose` | **5**（查證說法）、**7**（比較論文）、**10**（同時做幾份）、**12**（當評審）、**13**（檢查網頁元件）、**15**（寫表單） |
| `claude-code-guide` | **14**（問 Claude Code 的功能） |

</div>

---

<a id="何時-not-該用-subagent"></a>
## 什麼時候不該派子助手

派子助手要多花額度，也要等。下面四種事，留在原本的對話做比較好：

1. **自己 5 分鐘內做得完的事**：派子助手還要交代背景、等它回報，反而更慢。
2. **做到一半要問你意見的事**：子助手做完才回報一次，中間沒辦法停下來問你。
3. **要靠前面對話才懂的事**：子助手看不到你們前面聊過什麼。會用到「剛剛討論的那個」，就別派出去。
4. **需要來回討論的決定**：例如「架構該怎麼選」，要一起權衡，不適合丟出去等答案。

> 💡 **快速判斷**：能寫成一份說明，讓沒參與過的人照著做，就適合派子助手。需要「我跟你討論一下」的，就留在原本的對話。

---

## 接下來

- **想弄懂子助手、Skill 和 MCP 差在哪裡** → [B4 的 5.5](../stages/05-claude-code-ecosystem.md#55--subagentsclaude-code-原生-multi-agent-機制-2025-新功能)
- **想自己寫子助手、讓幾個分工，或找出問題** → [子助手進階使用](./subagent-advanced.md)
- **想看子助手跟其他 Agent 做法的差別** → [Agent 工具怎麼分](./agent-paradigms.md#subagent--在-agent-runtime-裡再-spawn-agent)
- **查名詞** → [名詞表的 Subagent](./glossary.md#subagent子助手)
