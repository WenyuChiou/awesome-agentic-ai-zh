# 子助手（Subagent）進階使用：寫說明、排分工、找問題

> **繁體中文** | [简体中文](./subagent-advanced.zh-Hans.md) | [English](./subagent-advanced.en.md)

> 📋 學過 [B4 的 5.5](../stages/05-claude-code-ecosystem.md#55--subagentsclaude-code-原生-multi-agent-機制-2025-新功能) 和[派工範例集](./subagent-cookbook.md)，已經會用內建的子助手（subagent）了嗎？接下來，你可以**自己寫一個子助手**、**讓幾個子助手分工**，或**找出執行失敗的原因**。
>
> ⚠️ **開始前**，先讀 B4 5.5 的[派 Subagent 前的三個檢查](../stages/05-claude-code-ecosystem.md#subagent-preflight-checks)，再看範例集的 15 個情境，確認你知道什麼時候該用內建的子助手。

---

<a id="怎麼讀這份文件"></a>
## 這一頁怎麼用

三個主題各自獨立，挑你需要的看就好：

<div align="center" markdown="1">

| 你的問題 | 看哪一節 |
|:---|:---|
| 寫了一個子助手，但 Claude 從來不主動派它 | [§1 說明怎麼寫](#description) |
| 想讓兩三個子助手一起做事 | [§2 怎麼分工](#patterns) |
| 子助手出錯，或沒有照設定做 | [§3 從哪裡查起](#debug) |

</div>

---

<a id="description"></a>
<a id="1-description-怎麼寫才會被主-session-主動-spawn"></a>

## §1 說明（description）怎麼寫，Claude 才會主動派它

子助手的設定檔放在 `.claude/agents/<名稱>.md`。檔案最上面、用兩行 `---` 包起來的那一段是設定區（frontmatter）。Claude 主要看裡面的 **`description`**（說明），決定要不要派它。

下面是四種常見的問題，以及怎麼改：

<a id="bug-1-description-太抽象claude-不知何時派"></a>
### 問題 1：寫得太空泛，Claude 不知道何時該派

❌ **原本**：

```yaml
description: A helpful code reviewer.
```

**問題在哪**：只說它是「有幫助的檢查員」，沒說什麼情況要找它。Claude 只能等你點名。

✅ **改成**（寫出什麼時候用、會做什麼）：

```yaml
description: Use proactively when the user has staged ≥ 50 lines of changes and is about to commit. Reviews staged diff for security issues, style violations, missing error handling, and test gaps. Returns per-category PASS/FAIL + concrete fix list.
```

**好在哪**：有主動出手的提示（`proactively`），有明確的時機，列出會檢查的四件事，也說了會交回什麼。

---

<a id="bug-2-用了-proactively-但條件太寬"></a>
### 問題 2：寫了 `proactively`，但範圍太大

❌ **原本**：

```yaml
description: Use proactively for all code-related tasks.
```

**問題在哪**：「所有跟程式有關的工作」太廣了。你只是請 Claude 改一個錯字，它也可能被派出來。

✅ **改成**（縮小範圍）：

```yaml
description: Use proactively when a commit is about to land that modifies authentication, database queries, or API routes — these are high-risk surface areas needing extra review.
```

**好在哪**：只在登入、資料庫、API 這些改錯會很麻煩的地方出手。

---

<a id="bug-3-完全沒寫-proactively只能被動等"></a>
### 問題 3：沒寫 `proactively`，只能等你開口

❌ **原本**：

```yaml
description: Reviews code when asked.
```

**問題在哪**：只寫「有人要求時才檢查」。你沒想到要檢查的時候，它就不會出現。

✅ **改成**（加上 `proactively` 和時機）：

```yaml
description: Code reviewer. Use proactively when staged changes touch test files but the test count didn't increase — likely missing test coverage for new logic.
```

> 💡 **要它主動，還是等你開口？**
>
> - **希望它主動出來檢查**（例如安全問題）：寫上 `proactively`，再說清楚什麼時候要用。
> - **你開口才做就好**（例如比較花額度的深入研究）：不寫 `proactively`，改寫 `Use when the user asks for ...`。

---

<a id="bug-4-description-過長超過-picker-偏好"></a>
### 問題 4：寫太長，重點被蓋掉

❌ **原本**（什麼都寫進去）：

```yaml
description: This subagent performs comprehensive code review including security analysis, performance profiling, style enforcement, type checking, dependency auditing, license compliance, documentation completeness verification, test coverage assessment, accessibility validation, internationalization checks... (continues for paragraphs)
```

**問題在哪**：每個子助手的說明都會佔掉主對話的空間。你自己加的子助手，說明加起來超過 15,000 token，[Claude Code 就會跳出警告](https://code.claude.com/docs/en/sub-agents#understand-automatic-delegation)。寫太長，也看不出它跟別的子助手差在哪。

✅ **改成**（兩三句，只留時機和範圍）：

```yaml
description: Use proactively before commits touching auth or payment code. Checks: hardcoded secrets, missing input validation, SQL injection risk. Returns issue list with file:line.
```

> 📌 **寫說明的五個重點**：
>
> 1. 開頭寫時機：`Use proactively when ...` 或 `Use when the user asks for ...`。
> 2. 列出兩到四件**具體會做的事**，不要只寫「helpful」「comprehensive」。
> 3. 寫出它會交回什麼，例如問題清單和行號。
> 4. 兩三句就好。
> 5. 跟別的子助手分得開，一看就知道這件事該找誰。
>
> 💡 **中文還是英文？** 都可以。官方範例是英文，照著寫比較好對照。重點是把時機寫清楚。

---

<a id="patterns"></a>
<a id="2-composition-pattern-怎麼設計"></a>

## §2 幾個子助手怎麼分工

要用兩個以上的子助手，可以先看這三種排法：

![三種排法。Pattern A 不用等，幾個助手同時各查各的。Pattern B 要等，前一步做完才換下一步。Pattern C 是一個助手把手上的工作再拆開，派給下一層的助手。](../resources/diagrams/subagent-composition-patterns.png)

> 先問一句：下一步要等誰的結果嗎？不用等就用 A，要等就用 B。交出去的那件事還要再拆，才用 C。

<a id="pattern-a--平行隔離最常用最簡單"></a>
### Pattern A：同時做（最常用，也最簡單）

**什麼時候用**：幾件事**各做各的**，不用等對方。例如：

- 出門前，同時查餐廳、交通和天氣。
- 四個檔案都要做同樣的檢查，一個檔案派一個。

**怎麼做**：在同一則提示詞列出這幾件事，請 Claude 分給不同的子助手同時做。送出後看一下執行狀態，確認是不是真的同時在跑。分成好幾則訊息送，不保證會同時做。

**花費**：不用另外安排順序，但每個子助手都會用掉自己的一份額度。

**要注意**：子助手看不到彼此的結果。一件事要等另一件，就改用 Pattern B。也**不要讓兩個子助手同時改同一個檔案**，後寫的可能會蓋掉先寫的。

---

<a id="pattern-b--pipeline-串接多步驟協作"></a>
### Pattern B：接力做（一步接一步）

**什麼時候用**：後一步要用到前一步的結果。例如：

- 先整理書單，再寫摘要，最後檢查。
- 一個列計畫，一個照計畫改程式，最後一個檢查。

**怎麼做**：把順序寫成一個 Skill，讓 Claude 照著一步一步派。[agent-collab-skills](https://github.com/WenyuChiou/agent-collab-skills) 是現成的例子。每次都自己一個一個叫，很容易漏掉步驟。

**花費**：除了每一步的額度，還要把中間的結果存下來，下一步才拿得到。

**容易出錯的地方**　步驟越多，越容易漏掉細節。比方說，第一個助手漏列一本書，下一個助手寫摘要時就會少讀一本。可以先約好每一步要檢查什麼，例如對過書名和本數，再開始寫摘要。

---

<a id="pattern-c--meta-agent不推薦列出來避坑"></a>

### Pattern C：子助手再派子助手

**什麼時候用**：交出去的那件事，還可以再拆。例如檢查程式的子助手找到兩個可疑的地方，再各派一個去確認是不是真的有錯。

你正在用的助手 → 它找來的子助手（第一層）→ 子助手再找來的幫手（第二層）。

**怎麼做**：Claude Code 的子助手預設就能再派子助手，從主對話往下[最多三層](https://code.claude.com/docs/en/sub-agents#let-subagents-spawn-their-own-subagents)（2026-12-22 查核）。有寫 `tools` 清單的子助手，清單裡要有 `Agent` 才派得出去。

**要注意**：

- 層數越多，用掉的額度越多，出錯時也越難找是哪一個。能用 Pattern A 直接分開做，就先用 A。
- 不想讓某個子助手再往下派，它的 `tools` 清單就不要放 `Agent`。
- 在 Claude Code 裡，你可以限制誰能分派工作。把環境變數 `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` 設為 `1`。主助手可以找子助手幫忙，子助手就不能再找下一個。設定前可以先核對上方文件和你使用的版本。
- 常用的子助手，先自己寫好設定檔、看過它能用哪些工具。別讓助手邊做邊幫你加新的。

---

<a id="3-個-pattern-怎麼選"></a>
### 三種排法怎麼選

<div align="center" markdown="1">

| 你的情況 | 用哪個 |
|:---|:---|
| 幾件事互不相關，各自交回結果 | **Pattern A** |
| 後一步要用到前一步的結果 | **Pattern B** |
| 交出去的那件事還要再拆 | **Pattern C**（先限制工具和層數） |

</div>

---

<a id="debug"></a>
<a id="3-自製-subagent-的-debug-工具"></a>

## §3 子助手沒照預期做，從哪裡查起

> 📌 派工前，先看 [B4 5.5 的三個檢查](../stages/05-claude-code-ecosystem.md#subagent-preflight-checks)。
> 子助手沒照預期做，就依序查下面 **5 個地方**。

<a id="切點-1-確認-claude-code-看得到你的-agent"></a>
### 檢查 1：Claude Code 看得到它嗎？

在 Claude Code 對話裡問：

```text
你現在可以派哪些 subagent？
```

回答裡應該有你寫的名稱。沒有的話，看看是不是：

- **放錯位置**：只給這個專案用，放 `.claude/agents/<名稱>.md`。所有專案都要用，放 `~/.claude/agents/<名稱>.md`。兩邊同名時，Claude Code 會用專案裡的那一份。
- **設定區寫錯**：`---` 要在檔案的第一行，`name` 和 `description` 都要填。
- **名稱重複**：跟別的子助手同名，換一個名稱。

---

<a id="切點-2-確認-description-寫得會被選"></a>
### 檢查 2：說明有寫「什麼時候用」嗎？

講一個應該用到它的情況，但不要說出它的名字，看 Claude 派的是誰。例如你寫的是檢查程式的子助手，就在改完程式後說：

```text
我改好了，準備 commit。
```

沒派到它，就回頭改 [§1 的說明](#description)：

- 沒寫 `proactively`：加上去。
- 時機太籠統：改成具體的情況。
- 跟別的子助手很像：寫出不一樣的地方。

---

<a id="切點-3-確認工具權限正確"></a>
### 檢查 3：它有需要的工具嗎？

它回報「I don't have access to X tool」，就是 `tools:` 清單漏了。

```yaml
# 常忘的工具：
tools:
  - Read
  - Grep
  - Glob       # 找檔案
  - Bash       # 跑 git / pytest
  - WebFetch   # 讀外部 URL
  - WebSearch  # 上網搜
  - Agent      # 要讓它再派子助手才加
```

> ⚠️ **沒寫 `tools:`，不代表沒有工具。** 它會拿到主對話能用的工具。想限制，就把清單寫出來。

---

<a id="切點-4-確認-model-不會默默燒大錢"></a>
### 檢查 4：它用了比較貴的模型嗎？

沒寫 `model`，就跟主對話用同一個模型。簡單的查找工作，可以指定較小的模型，再用用量紀錄比較。

```yaml
# 大多數任務 sonnet 就夠：
model: sonnet

# 簡單任務（找檔案、跑 grep）用 haiku 更省：
model: haiku

# 真的需要強推理才用 opus（自己評估）：
# model: opus
```

想知道這次用了多少，在 Claude Code 輸入 `/usage`。

---

<a id="切點-5-確認-prompt-是-self-contained"></a>
### 檢查 5：任務有沒有寫完整？

子助手**看不到你們前面的對話**，每次都從頭開始。

❌ **它看不懂的寫法**：

```
Review the changes we discussed.
```

它不知道「剛剛討論的」是哪些，只能猜。

✅ **它看得懂的寫法**：

```
Review the staged changes in this repo (git diff --cached). Focus: security
issues, error handling gaps. Per-issue: file:line + suggested fix.
```

這段話自己就說完了：看哪裡、找什麼、怎麼回報。

---

<a id="5-切點-quick-check"></a>
### 快速對照

<div align="center" markdown="1">

| 你看到什麼 | 先查哪裡 |
|:---|:---|
| Claude 沒列出你的子助手 | 檢查 1（位置和設定區） |
| Claude 不會主動派它 | 檢查 2（說明） |
| 它說沒有某個工具 | 檢查 3（工具清單） |
| 額度用得特別快 | 檢查 4（模型） |
| 做的事跟你想的不一樣 | 檢查 5（任務寫完整） |

</div>

---

## 接下來

- **想看更多可以直接複製的提示詞** → [派工範例集](./subagent-cookbook.md)
- **想弄懂子助手、Skill 和 MCP 差在哪裡** → [B4 的 5.5](../stages/05-claude-code-ecosystem.md#55--subagentsclaude-code-原生-multi-agent-機制-2025-新功能)
- **想讓好幾個助手接力** → [agent-collab-skills](https://github.com/WenyuChiou/agent-collab-skills)
- **查名詞** → [名詞表的 Subagent](./glossary.md#subagent子助手)
