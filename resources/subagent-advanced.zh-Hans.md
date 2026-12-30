# 子助手（Subagent）进阶使用：写说明、排分工、找问题

> [繁體中文](./subagent-advanced.md) | **简体中文** | [English](./subagent-advanced.en.md)

> 📋 学过 [B3 的 5.5](../stages/05-claude-code-ecosystem.zh-Hans.md#55--subagentsclaude-code-原生-multi-agent-机制-2025-新功能) 和[派工示例集](./subagent-cookbook.zh-Hans.md)，已经会用内置的子助手（subagent）了吗？接下来，你可以**自己写一个子助手**、**让几个子助手分工**，或**找出运行失败的原因**。
>
> ⚠️ **开始前**，先读 B3 5.5 的[派 Subagent 前的三个检查](../stages/05-claude-code-ecosystem.zh-Hans.md#subagent-preflight-checks)，再看示例集的 15 个情境，确认你知道什么时候该用内置的子助手。

---

<a id="怎么读这份文件"></a>
## 这一页怎么用

三个主题各自独立，挑你需要的看就好：

<div align="center" markdown="1">

| 你的问题 | 看哪一节 |
|:---|:---|
| 写了一个子助手，但 Claude 从来不主动派它 | [§1 说明怎么写](#description) |
| 想让两三个子助手一起做事 | [§2 怎么分工](#patterns) |
| 子助手出错，或没有照设置做 | [§3 从哪里查起](#debug) |

</div>

---

<a id="description"></a>
<a id="1-description-怎么写才会被主-session-主动-spawn"></a>

## §1 说明（description）怎么写，Claude 才会主动派它

子助手的配置文件放在 `.claude/agents/<名称>.md`。文件最上面、用两行 `---` 包起来的那一段是设置区（frontmatter）。Claude 主要看里面的 **`description`**（说明），决定要不要派它。

下面是四种常见的问题，以及怎么改：

<a id="bug-1-description-太抽象claude-不知道何时派遣"></a>
### 问题 1：写得太空泛，Claude 不知道何时该派

❌ **原本**：

```yaml
description: A helpful code reviewer.
```

**问题在哪**：只说它是“有帮助的检查员”，没说什么情况要找它。Claude 只能等你点名。

✅ **改成**（写出什么时候用、会做什么）：

```yaml
description: Use proactively when the user has staged ≥ 50 lines of changes and is about to commit. Reviews staged diff for security issues, style violations, missing error handling, and test gaps. Returns per-category PASS/FAIL + concrete fix list.
```

**好在哪**：有主动出手的提示（`proactively`），有明确的时机，列出会检查的四件事，也说了会交回什么。

---

<a id="bug-2-用了-proactively但条件太宽"></a>
### 问题 2：写了 `proactively`，但范围太大

❌ **原本**：

```yaml
description: Use proactively for all code-related tasks.
```

**问题在哪**：“所有跟代码有关的工作”太广了。你只是请 Claude 改一个错字，它也可能被派出来。

✅ **改成**（缩小范围）：

```yaml
description: Use proactively when a commit is about to land that modifies authentication, database queries, or API routes — these are high-risk surface areas needing extra review.
```

**好在哪**：只在登录、数据库、API 这些改错会很麻烦的地方出手。

---

<a id="bug-3-完全没写-proactively只能被动等"></a>
### 问题 3：没写 `proactively`，只能等你开口

❌ **原本**：

```yaml
description: Reviews code when asked.
```

**问题在哪**：只写“有人要求时才检查”。你没想到要检查的时候，它就不会出现。

✅ **改成**（加上 `proactively` 和时机）：

```yaml
description: Code reviewer. Use proactively when staged changes touch test files but the test count didn't increase — likely missing test coverage for new logic.
```

> 💡 **要它主动，还是等你开口？**
>
> - **希望它主动出来检查**（例如安全问题）：写上 `proactively`，再说清楚什么时候要用。
> - **你开口才做就好**（例如比较花额度的深入研究）：不写 `proactively`，改写 `Use when the user asks for ...`。

---

<a id="bug-4-description-过长超过-picker-偏好"></a>
### 问题 4：写太长，重点被盖掉

❌ **原本**（什么都写进去）：

```yaml
description: This subagent performs comprehensive code review including security analysis, performance profiling, style enforcement, type checking, dependency auditing, license compliance, documentation completeness verification, test coverage assessment, accessibility validation, internationalization checks... (continues for paragraphs)
```

**问题在哪**：每个子助手的说明都会占掉主对话的空间。你自己加的子助手，说明加起来超过 15,000 token，[Claude Code 就会跳出警告](https://code.claude.com/docs/en/sub-agents#understand-automatic-delegation)。写太长，也看不出它跟别的子助手差在哪。

✅ **改成**（两三句，只留时机和范围）：

```yaml
description: Use proactively before commits touching auth or payment code. Checks: hardcoded secrets, missing input validation, SQL injection risk. Returns issue list with file:line.
```

> 📌 **写说明的五个重点**：
>
> 1. 开头写时机：`Use proactively when ...` 或 `Use when the user asks for ...`。
> 2. 列出两到四件**具体会做的事**，不要只写“helpful”“comprehensive”。
> 3. 写出它会交回什么，例如问题清单和行号。
> 4. 两三句就好。
> 5. 跟别的子助手分得开，一看就知道这件事该找谁。
>
> 💡 **中文还是英文？** 都可以。官方示例是英文，照着写比较好对照。重点是把时机写清楚。

---

<a id="patterns"></a>
<a id="2-composition-pattern-怎么设计"></a>

## §2 几个子助手怎么分工

要用两个以上的子助手，可以先看这三种排法：

![三种排法。Pattern A 不用等，几个助手同时各查各的。Pattern B 要等，前一步做完才换下一步。Pattern C 是一个助手把手上的工作再拆开，派给下一层的助手。](../resources/diagrams/subagent-composition-patterns.zh-Hans.png)

> 先问一句：下一步要等谁的结果吗？不用等就用 A，要等就用 B。交出去的那件事还要再拆，才用 C。

<a id="pattern-a--平行隔离最常用最简单"></a>
### Pattern A：同时做（最常用，也最简单）

**什么时候用**：几件事**各做各的**，不用等对方。例如：

- 出门前，同时查餐厅、交通和天气。
- 四个文件都要做同样的检查，一个文件派一个。

**怎么做**：在同一条提示词列出这几件事，请 Claude 分给不同的子助手同时做。发出后看一下运行状态，确认是不是真的同时在跑。分成好几条消息发，不保证会同时做。

**花费**：不用另外安排顺序，但每个子助手都会用掉自己的一份额度。

**要注意**：子助手看不到彼此的结果。一件事要等另一件，就改用 Pattern B。也**不要让两个子助手同时改同一个文件**，后写的可能会盖掉先写的。

---

<a id="pattern-b--pipeline-串接多步骤协作"></a>
### Pattern B：接力做（一步接一步）

**什么时候用**：后一步要用到前一步的结果。例如：

- 先整理书单，再写摘要，最后检查。
- 一个列计划，一个照计划改代码，最后一个检查。

**怎么做**：把顺序写成一个 Skill，让 Claude 照着一步一步派。[agent-collab-skills](https://github.com/WenyuChiou/agent-collab-skills) 是现成的例子。每次都自己一个一个叫，很容易漏掉步骤。

**花费**：除了每一步的额度，还要把中间的结果存下来，下一步才拿得到。

**容易出错的地方**　步骤越多，越容易漏掉细节。比如，第一个助手漏列一本书，下一个助手写摘要时就会少读一本。可以先说好每一步要检查什么，比如核对书名和数量，再开始写摘要。

---

<a id="pattern-c--meta-agent不推荐列出来避坑"></a>

### Pattern C：子助手再派子助手

**什么时候用**：交出去的那件事，还可以再拆。例如检查代码的子助手找到两个可疑的地方，再各派一个去确认是不是真的有错。

你正在用的助手 → 它找来的子助手（第一层）→ 子助手再找来的帮手（第二层）。

**怎么做**：Claude Code 的子助手默认就能再派子助手，从主对话往下[最多三层](https://code.claude.com/docs/en/sub-agents#let-subagents-spawn-their-own-subagents)（2026-12-22 查核）。有写 `tools` 清单的子助手，清单里要有 `Agent` 才派得出去。

**要注意**：

- 层数越多，用掉的额度越多，出错时也越难找是哪一个。能用 Pattern A 直接分开做，就先用 A。
- 不想让某个子助手再往下派，它的 `tools` 清单就不要放 `Agent`。
- 在 Claude Code 里，你可以限制谁能分配任务。把环境变量 `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` 设为 `1`。主助手可以找子助手帮忙，子助手就不能再找下一个。设置前可以先核对上方文档和你使用的版本。
- 常用的子助手，先自己写好配置文件、看过它能用哪些工具。别让助手边做边帮你加新的。

---

<a id="3-个-pattern-怎么选"></a>
### 三种排法怎么选

<div align="center" markdown="1">

| 你的情况 | 用哪个 |
|:---|:---|
| 几件事互不相关，各自交回结果 | **Pattern A** |
| 后一步要用到前一步的结果 | **Pattern B** |
| 交出去的那件事还要再拆 | **Pattern C**（先限制工具和层数） |

</div>

---

<a id="debug"></a>
<a id="3-自制-subagent-的-debug-工具"></a>

## §3 子助手没照预期做，从哪里查起

> 📌 派工前，先看 [B3 5.5 的三个检查](../stages/05-claude-code-ecosystem.zh-Hans.md#subagent-preflight-checks)。
> 子助手没照预期做，就依序查下面 **5 个地方**。

<a id="切点-1-确认-claude-code-看得到你的-agent"></a>
### 检查 1：Claude Code 看得到它吗？

在 Claude Code 对话里问：

```text
你现在可以派哪些 subagent？
```

回答里应该有你写的名称。没有的话，看看是不是：

- **放错位置**：只给这个项目用，放 `.claude/agents/<名称>.md`。所有项目都要用，放 `~/.claude/agents/<名称>.md`。两边同名时，Claude Code 会用项目里的那一份。
- **设置区写错**：`---` 要在文件的第一行，`name` 和 `description` 都要填。
- **名称重复**：跟别的子助手同名，换一个名称。

---

<a id="切点-2-确认-description-写得会被选"></a>
### 检查 2：说明有写“什么时候用”吗？

讲一个应该用到它的情况，但不要说出它的名字，看 Claude 派的是谁。例如你写的是检查代码的子助手，就在改完代码后说：

```text
我改好了，准备 commit。
```

没派到它，就回头改 [§1 的说明](#description)：

- 没写 `proactively`：加上去。
- 时机太笼统：改成具体的情况。
- 跟别的子助手很像：写出不一样的地方。

---

<a id="切点-3-确认工具权限正确"></a>
### 检查 3：它有需要的工具吗？

它回报“I don't have access to X tool”，就是 `tools:` 清单漏了。

```yaml
# 常忘的工具：
tools:
  - Read
  - Grep
  - Glob       # 找文件
  - Bash       # 跑 git / pytest
  - WebFetch   # 读外部 URL
  - WebSearch  # 上网搜
  - Agent      # 要让它再派子助手才加
```

> ⚠️ **没写 `tools:`，不代表没有工具。** 它会拿到主对话能用的工具。想限制，就把清单写出来。

---

<a id="切点-4-确认-model-不会默默烧大钱"></a>
### 检查 4：它用了比较贵的模型吗？

没写 `model`，就跟主对话用同一个模型。简单的查找工作，可以指定较小的模型，再用用量记录比较。

```yaml
# 大多数任务 sonnet 就够：
model: sonnet

# 简单任务（找文件、跑 grep）用 haiku 更省：
model: haiku

# 真的需要强推理才用 opus（自己评估）：
# model: opus
```

想知道这次用了多少，在 Claude Code 输入 `/usage`。

---

<a id="切点-5-确认-prompt-是-self-contained"></a>
### 检查 5：任务有没有写完整？

子助手**看不到你们前面的对话**，每次都从头开始。

❌ **它看不懂的写法**：

```
Review the changes we discussed.
```

它不知道“刚刚讨论的”是哪些，只能猜。

✅ **它看得懂的写法**：

```
Review the staged changes in this repo (git diff --cached). Focus: security
issues, error handling gaps. Per-issue: file:line + suggested fix.
```

这段话自己就说完了：看哪里、找什么、怎么回报。

---

<a id="5-切点-quick-check"></a>
### 快速对照

<div align="center" markdown="1">

| 你看到什么 | 先查哪里 |
|:---|:---|
| Claude 没列出你的子助手 | 检查 1（位置和设置区） |
| Claude 不会主动派它 | 检查 2（说明） |
| 它说没有某个工具 | 检查 3（工具清单） |
| 额度用得特别快 | 检查 4（模型） |
| 做的事跟你想的不一样 | 检查 5（任务写完整） |

</div>

---

## 接下来

- **想看更多可以直接复制的提示词** → [派工示例集](./subagent-cookbook.zh-Hans.md)
- **想弄懂子助手、Skill 和 MCP 差在哪里** → [B3 的 5.5](../stages/05-claude-code-ecosystem.zh-Hans.md#55--subagentsclaude-code-原生-multi-agent-机制-2025-新功能)
- **想让好几个助手接力** → [agent-collab-skills](https://github.com/WenyuChiou/agent-collab-skills)
- **查名词** → [术语表的 Subagent](./glossary.zh-Hans.md#subagent子助手)
