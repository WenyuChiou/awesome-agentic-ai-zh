# 派工示例集

> [繁體中文](./subagent-cookbook.md) | **简体中文** | [English](./subagent-cookbook.en.md)

> **这件事值得多找一个助手吗？** 两件事能分开做吗？做完后，你能看出结果对不对吗？如果还不确定，先看[适合留在原对话的四种情况](#什么时候不该派子助手)。
>
> 📋 [B4 的 5.5](../stages/05-claude-code-ecosystem.zh-Hans.md#55--subagentsclaude-code-原生-multi-agent-机制-2025-新功能) 介绍子助手（subagent）。这里整理了 **15 个情境**。每个情境都会说明适合用哪个子助手、什么时候用不到，并附上可以直接复制的提示词（Prompt）。
>
> ⚠️ **第一次用子助手？** 先看 B4 5.5 的[派 Subagent 前的三个检查](../stages/05-claude-code-ecosystem.zh-Hans.md#subagent-preflight-checks)，把工具和回合数限制好再开始。
>
> **用别家助手？** Codex、Antigravity、Grok Build 和 Copilot 也能分工，做法见 [B4 的对照表](../stages/05-claude-code-ecosystem.zh-Hans.md#ecosystems)。

---

<a id="怎么读这份-cookbook"></a>
## 怎么读这份示例集

每个示例（Recipe）都分成同样的 4 段：

<div align="center" markdown="1">

| 段 | 内容 | 为什么有这段 |
|:---|:---|:---|
| **情境** | 你今天可能会碰到的状况 | 从“我遇到什么问题”开始找就好 |
| **Subagent** | 用哪一个子助手（`code-reviewer` 要先自己创建，其他是内置） | 名字直接复制，不用猜 |
| **Prompt 模板** | 可以直接粘贴的提示词 | 不用自己从头想 |
| **何时不用** | 有更简单的做法时 | 小事自己做比较快 |

</div>

> 💡 **怎么派子助手**：把提示词**直接贴进 Claude Code 的对话框**就好，不用记命令，也没有特别的格式。Claude 会找对应的子助手去做，做完再把重点带回来。想指定哪一个，就在开头加一句“请派 `Explore` 去做”。
>
> 📌 不知道该把任务交给哪个助手？先看本页最后的 [Recipe 索引](#recipe-索引按子助手找)。选好后，再从这里的 15 个例子找一个试试。

---

<a id="先确认你有哪些-subagent-可用"></a>
## 先确认你有哪些子助手可用

在 Claude Code 里直接问：“你现在可以派哪些 subagent？”它会列出内置的、插件（plugin）带来的，还有你自己写的。新版的 `/agents` 不再显示清单。

这份示例集会用到四个**内置**的子助手：`Explore`、`Plan`、`general-purpose` 和 `claude-code-guide`（2026-12-22 查核[官方文档](https://code.claude.com/docs/en/sub-agents)）。

**`code-reviewer` 不是内置的，要先自己创建。** Recipe 1、4、8 会用到它。在项目里新建 `.claude/agents/code-reviewer.md`，粘贴这段再保存，等几秒就能用：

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

Claude 找不到它时，再重开一次 Claude Code。不想建文件，就请 Claude 改派 `general-purpose`，提示词照用。

> 📌 每个内置子助手的用途，以[官方清单](https://code.claude.com/docs/en/sub-agents)为准。什么工作值得分出去，看 [B4 的 5.5](../stages/05-claude-code-ecosystem.zh-Hans.md#可派遣的-subagent-有哪些)。哪种任务用哪一个，看本页最后的索引。

> 💡 **Claude 列出的名称跟这一页不一样？** 可能是你装了插件，或 Claude Code 的版本不同。找用途最接近的来用就好。例如没有 `Explore`，用 `general-purpose` 也能找文件。

都确认好了，就从下面 15 个示例挑一个符合你情况的，把 Prompt 模板贴进 Claude Code。

---

<a id="15-个-recipe"></a>
## 15 个示例

<a id="recipe-1-写完一批新-code要-commit-前的-review"></a>
### Recipe 1：写完一批代码，commit 前先检查

**情境**：你刚写了 50 行以上的新代码，想在 commit 之前，先看看有没有错误或安全问题。

**Subagent**：`code-reviewer`

**Prompt 模板**：
```
Review the staged changes in this repo (git diff --cached).
Focus on: (1) security issues (hardcoded secrets, SQL injection, XSS),
(2) error handling gaps, (3) missing tests, (4) violations of CLAUDE.md
conventions. Per-category PASS/FAIL + concrete fix for each issue with
file:line reference + overall verdict (APPROVE / REQUEST CHANGES).
```

**何时不用**：只改错字或排版，不到 20 行。自己看一下 `git diff` 就好，不用多花额度。

---

<a id="recipe-2-进入新-repo不知道该从哪个-file-开始读"></a>
### Recipe 2：第一次看别人的项目，不知道从哪个文件开始

**情境**：你刚复制一份别人的项目，`README.md` 没写清楚该从哪里开始看。

**Subagent**：`Explore`

**Prompt 模板**：
```
Map the entry points and core structure of this codebase. Report:
(1) main entry script(s) — what file gets run first,
(2) core module organization — top 3-5 directories and what each does,
(3) test directory layout,
(4) any "where to start reading" guidance in docs/.
Under 300 words with file paths.
```

**何时不用**：你已经知道要看哪个文件，直接请 Claude 读它就好。

---

<a id="recipe-3-设计-refactor--migration-plan先想清楚再动手"></a>
### Recipe 3：要大改代码，先列计划再动手

**情境**：你要重新整理一大块代码，或换成另一套框架，想先有一份步骤再开始。

**Subagent**：`Plan`

**Prompt 模板**：
```
Design a step-by-step plan to refactor <module-name> (currently a single
file with tight coupling) into clear, testable components with explicit
interfaces. Include: (1) phased breakdown (≤ 5 phases), (2) which files
touched per phase, (3) what tests gate each phase, (4) rollback strategy
if a phase fails. Don't write code — just the plan.
```

**何时不用**：只改一两个文件。直接动手就好，不用先请它列计划。

---

<a id="recipe-4-多文件--跨-locale-parity-审查"></a>
### Recipe 4：好几种语言的版本，内容有没有对上

**情境**：你改了繁中、简中、英文三个版本，想确认三边讲的是同一件事。

**Subagent**：`code-reviewer`

**Prompt 模板**：
```
Review the staged diff for cross-locale parity across the 3 locale
variants of <file-stem> (.md / .zh-Hans.md / .en.md). Check: (1) same
section structure (## headers match), (2) same table row counts, (3)
same required terms present in each locale, (4) locale conventions
correct (zh-Hans uses "" not 「」; en uses English). Report per-file
PASS/FAIL.
```

**何时不用**：项目只有一种语言，没有东西要对。

---

<a id="recipe-5-多-source-fact-check--research"></a>
### Recipe 5：查好几个来源，确认一件事是不是真的

**情境**：你要引用一个说法，但不确定几个来源讲的是不是同一件事，想互相比对。

**Subagent**：`general-purpose`

**Prompt 模板**：
```
Fact-check this claim: "<claim>". Search for: (1) primary source / official
docs / paper, (2) 2-3 independent secondary sources, (3) any contradictions
or version differences. Report: confirmed / contradicted / nuanced, with
direct quotes and URLs. Under 400 words.
```

**何时不用**：你已经有一个可靠的官方来源，直接读它就好。

---

<a id="recipe-6-找某个-symbol--function-在哪定义"></a>
### Recipe 6：找一个函数写在哪里

**情境**：程序里到处都用到 `parse_config`，你想知道它写在哪个文件。

**Subagent**：`Explore`

**Prompt 模板**：
```
Find where `<symbol-name>` is defined in this codebase. Report: (1) the
file:line where it's defined, (2) what it does (1-line summary), (3) which
files import / use it (top 5). Use Grep, not full file reads.
```

**何时不用**：你的编辑器可以直接跳到定义（Go to definition），那样更快。

---

<a id="recipe-7-比较多篇-paper--source-的-claim-是否一致"></a>
### Recipe 7：几篇论文说法不同，差在哪里

**情境**：你在写文献回顾，三篇论文对同一件事说法不同，不知道该相信哪一篇。

**Subagent**：`general-purpose`

**Prompt 模板**：
```
Find and compare 3 independent sources on the topic <topic>. For each
source, capture: title + author + year + URL. Then report: (1) what
they agree on, (2) where they disagree (with direct quotes), (3) which
is most recent / authoritative, (4) suggested phrasing if you had to
summarize the consensus. Flag if a key source is behind a paywall and
unreadable.
```

**何时不用**：三篇都出自同一个作者或同一个研究团队，比不出不同的看法。

---

<a id="recipe-8-release-commit-security-audit"></a>
### Recipe 8：发布新版本前，再扫一次安全问题

**情境**：你要发布 v1.0 或升级大版本，想在发布前做最后一次安全检查。

**Subagent**：`code-reviewer`

**Prompt 模板**：
```
Pre-release security audit for <release-tag> (use git log to find the
relevant commit range since last release). Check: (1) hardcoded
credentials / API keys, (2) eval() / exec() / shell injection risks,
(3) deprecated dependencies with known CVEs, (4) any auth / session
handling changes since last release, (5) public API surface changes
(breaking? documented?). Per-category PASS/FAIL + remediation per
finding.
```

**何时不用**：只改一行的小修正，自己看一眼就好。

---

<a id="recipe-9-评估架构变动的-blast-radius"></a>
### Recipe 9：改一个共用的地方，会影响多少文件

**情境**：你想改一个很多地方都在用的类或工具函数，不确定会牵动多少文件。

**Subagent**：`Plan`

**Prompt 模板**：
```
Assess the blast radius of changing <component>. Report: (1) direct
dependents (which files import this), (2) indirect dependents (transitive
imports), (3) tests that gate the change, (4) suggested rollout order
(safest → riskiest), (5) feature flag / kill switch strategy if available.
Don't make the change yet — just the impact analysis.
```

**何时不用**：只改一个文件内部，影响不到别处，就不用评估。

---

<a id="recipe-10-spawn-并行-subagent-跑同一任务--多目标"></a>
### Recipe 10：同时派几个子助手，各做一份同样的工作

**情境**：有四个文件要做同样的检查，你想让四份同时进行。

**Subagent**：`general-purpose`（一个文件派一个）

> 💡 **怎么同时做**：把四个文件写在同一则提示词，请 Claude 分给不同的子助手。送出后看一下运行状态，确认是不是真的同时在跑。

**Prompt 模板**（换成你的四个文件路径）：
```
Use separate subagents to audit these files in parallel: A.md, B.md, C.md, D.md.
Each subagent reports on one file. Check: (1) over-engineering
jargon without first-use explanation, (2) clarity (long sentences,
vague pronouns), (3) unsupported % claims, (4) persona-fit (wrong
technical level for the file's stated target audience — see the
file's banner / intro callout for who it's for). Report 4-category
PASS/FAIL + fix-list with line numbers. Under 500 words.
```

**何时不用**：只有一个文件，派一个就够了。

---

<a id="recipe-11-找跨-repo-的相似-implementation"></a>
### Recipe 11：另一个项目里，有没有类似的写法

**情境**：你在一个项目看到不错的写法，想知道另一个项目有没有类似的。

**Subagent**：`Explore`

**Prompt 模板**：
```
In <repo-path>, search for code patterns similar to: <description of
pattern, e.g., "retry decorator with exponential backoff">. Report:
(1) up to 5 candidates with file:line, (2) brief description of each,
(3) which is most idiomatic for this codebase's style.
```

**何时不用**：你已经知道函数名称。用 Recipe 6 直接找比较快。

---

<a id="recipe-12-llm-as-judge-evalstructured-pass--fail"></a>
### Recipe 12：请子助手当评审，逐题判断有没有过

**情境**：你跑了 100 题测试，要判断每一题的输出符不符合规格，不想一题一题看。

**Subagent**：`general-purpose`

**Prompt 模板**：
```
Evaluate the agent outputs in <eval-file.jsonl> against the spec stated
in the file's first 5 lines (or in <spec-file.md>). For each row: PASS /
FAIL with 1-sentence reason. Aggregate: pass rate + top-3 failure modes.
Output as structured JSON: {"case_id": "...", "verdict": "PASS|FAIL",
"reason": "..."}.
```

**何时不用**：不到 5 题，自己看比较快。答案好不好要靠个人感觉的，也先不要交给模型评。

---

<a id="recipe-13-ui-component-design--accessibility-audit"></a>
### Recipe 13：检查网页组件，手机、键盘和读屏软件都能用吗

**情境**：你写好一个 React 组件，想确认读屏软件读得懂、只用键盘也能操作、手机上不会错位。

**Subagent**：`general-purpose`

**Prompt 模板**：
```
Audit <component-file> for: (1) ARIA roles + labels (screen reader
compatibility), (2) keyboard navigation (tab order, Enter / Esc / arrows
behavior), (3) responsive breakpoints (mobile 360px / tablet 768px /
desktop 1280px), (4) color contrast (WCAG AA), (5) touch target size
(≥ 44px). Report per-category findings + fixes.
```

**何时不用**：后端程序或终端工具，没有画面可以检查。

---

<a id="recipe-14-问-claude-code-feature-怎么用"></a>
### Recipe 14：问 Claude Code 的功能怎么用

**情境**：你忘了 hooks 怎么设置，或忘了某个配置文件要填哪些字段，想查文档。

**Subagent**：`claude-code-guide`

**Prompt 模板**：
```
How do I <specific Claude Code feature question, e.g., "configure a
PreToolUse hook to block dangerous bash commands">? Show: (1) minimum
config in settings.json, (2) example hook script (Python or shell),
(3) 1 common gotcha, (4) where in the official docs to read more.
```

**何时不用**：你以前设置过。直接看自己的 `~/.claude/settings.json` 比较快。

---

<a id="recipe-15-写-react-form-validation-逻辑"></a>
### Recipe 15：写一个会检查输入内容的 React 表单

**情境**：你要做一个注册表单，用户一边打字，画面就一边检查 Email 格式和密码强度。

**Subagent**：`general-purpose`

**Prompt 模板**：
```
Implement a React sign-up form with: (1) email format validation
(real-time, debounce 300ms), (2) password strength meter (≥ 8 chars,
mixed case, digit, symbol), (3) inline error messages with ARIA
live region, (4) submit button disabled until valid. Use <library, e.g.,
React Hook Form + Zod>. Include: component code, validation schema,
1 happy-path test, 1 error-path test.
```

**何时不用**：你的项目不是用 React。先把提示词里的 React 和依赖包名称换成你用的。

---

<a id="recipe-索引按-subagent-type-找"></a>

## Recipe 索引（按子助手找）

不确定该用哪个子助手？看右栏，找最像你的任务：

<div align="center" markdown="1">

| Subagent | 适合的示例 |
|:---|:---|
| `code-reviewer` | **1**（commit 前检查）、**4**（比对多语言版本）、**8**（发布前的安全检查） |
| `Explore` | **2**（看懂别人的项目）、**6**（找函数）、**11**（找类似的写法） |
| `Plan` | **3**（大改前的计划）、**9**（改动会影响多少文件） |
| `general-purpose` | **5**（查证说法）、**7**（比较论文）、**10**（同时做几份）、**12**（当评审）、**13**（检查网页组件）、**15**（写表单） |
| `claude-code-guide` | **14**（问 Claude Code 的功能） |

</div>

---

<a id="何时-not-该用-subagent"></a>
## 什么时候不该派子助手

派子助手要多花额度，也要等。下面四种事，留在原本的对话做比较好：

1. **自己 5 分钟内做得完的事**：派子助手还要交代背景、等它回报，反而更慢。
2. **做到一半要问你意见的事**：子助手做完才回报一次，中间没办法停下来问你。
3. **要靠前面对话才懂的事**：子助手看不到你们前面聊过什么。会用到“刚刚讨论的那个”，就别派出去。
4. **需要来回讨论的决定**：例如“架构该怎么选”，要一起权衡，不适合丢出去等答案。

> 💡 **快速判断**：能写成一份说明，让没参与过的人照着做，就适合派子助手。需要“我跟你讨论一下”的，就留在原本的对话。

---

## 接下来

- **想弄懂子助手、Skill 和 MCP 差在哪里** → [B4 的 5.5](../stages/05-claude-code-ecosystem.zh-Hans.md#55--subagentsclaude-code-原生-multi-agent-机制-2025-新功能)
- **想自己写子助手、让几个分工，或找出问题** → [子助手进阶使用](./subagent-advanced.zh-Hans.md)
- **想看子助手跟其他 Agent 做法的差别** → [Agent 工具怎么分](./agent-paradigms.zh-Hans.md#subagent--在-agent-runtime-里再-spawn-agent)
- **查名词** → [术语表的 Subagent](./glossary.zh-Hans.md#subagent子助手)
