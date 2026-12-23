# B、C 共用 — 怎么放心让助手自己做？

> [繁體中文](./harness-and-loop.md) | **简体中文** | [English](./harness-and-loop.en.md)

> [← B4 接工具](05-claude-code-ecosystem.zh-Hans.md) · [← C3 排流程](04-agent-frameworks.zh-Hans.md) · **路线 B、C 共用** · [下一页：挑错与精简规则 →](review-and-trim.zh-Hans.md)

<!-- freshness: canonical=stages/harness-and-loop.md; verified_on=2026-12-23; scope=hooks,licenses,project-status; max_age_days=90 -->

你请助手改买菜清单，自己去洗碗。回来一看，它把测试删了，还说“全部通过”。

这一页教你先安排三件事：**哪些事它能做、谁来检查、什么时候停。** 路线 B 调整助手现成的设置，路线 C 用程序自己写。观念和练习都一样。

## 📌 学习目标

- 把助手会做的事分成三类：自己做、先问我、不能做。
- 加一道检查，让坏掉的程序存不进去。
- 让助手自己试、自己看结果，到上限就停。

## 🚪 进入条件

- 装好 Python 和 <a href="https://git-scm.com/install/">Git</a>。测试显示 `OK` 叫绿灯，`FAILED` 叫红灯。“考题”就是 `test_shopping.py`。
- **路线 B** 做完 B4，**路线 C** 做完 C1 到 C3。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

大约一小时。测试和 Git 不收费。请助手做事的部分，照你的方案计算额度。

</details>

## 🧩 先认识六个核心词

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">先想什么</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">能做什么</th><td><strong>边界（Boundary）</strong></td><td>哪些事能做、哪些事不能碰。</td><td>可以改清单，不能删文件。</td></tr>
<tr><td><strong>人工批准（Human Approval）</strong></td><td>做之前先停下来问人。</td><td>要传给家人，得先给你看过。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">谁来检查</th><td><strong>Harness（执行架构）</strong></td><td>模型是厨师，Harness 是整间厨房。</td><td>规则、工具、权限和检查，都放在这里。</td></tr>
<tr><td><strong>Hook（自动检查点）</strong></td><td>做到某一步，就自动执行你设好的程序。</td><td>每次存档前，先跑一次测试。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">何时该停</th><td><strong>Agent Loop（智能体循环）</strong></td><td>做一步、看结果，再决定下一步。</td><td>改完看测试，没过就再改。</td></tr>
<tr><td><strong>停止条件（Stop Condition）</strong></td><td>先讲好什么情况就不再试。</td><td>全部通过就停，试满三次也停。</td></tr>
</tbody>
</table>
</div>

![放手让它做之前，先安排三件事。设边界，只能改 shopping.py。加检查，自动跑五道测试，没过就再改一次。定上限，最多改 3 次。全部通过或试满 3 次，都会停下来。](../resources/diagrams/guarded-loop.zh-Hans.png)

下面三个练习，就是图上的 1、2、3。

## 📚 必读

1. [Agent 安全入门](../resources/agent-security.zh-Hans.md)　先看“重要动作先问人”。
2. [Claude Code：Agent loop 怎么运作](https://code.claude.com/docs/en/agent-sdk/agent-loop)　看“做、看、再决定”这三步。换成别家助手，道理一样。
3. [Anthropic：长时间工作的 Harness 怎么设计](https://www.anthropic.com/research/harness-design-long-running-apps)　选读。模型变强后，有些设计可以拿掉。

## 🛠 动手练习

在 `shopping-list` 文件夹里做。路线 B 用 B4 那一份，路线 C 先照下面准备。

<details markdown="1">
<summary>路线 C：五分钟准备好练习文件夹</summary>

1. [下载买菜清单](../examples/shopping-list/shopping-list.zh-Hans.zip)，解压缩，在文件夹里开终端。
2. 执行 `python -m unittest` 跑四题考题，会看到 `FAILED (failures=1)`，这是红灯。冰箱的蛋过期了，程序却没叫你重买。
3. 打开 `shopping.py`，把 `if food in fridge:` 换成下面这行，过期的食材就不算数。前面的空格留着。

    ```python
    if food in fridge and fridge[food]["expires"] >= today:
    ```

4. 再执行一次 `python -m unittest`，看到 `OK` 就是绿灯，再存档。

```bash
git init
git add .
git commit -m "Start"
```

**卡住了？**

- 找不到 `python`：先回课程文件夹[激活 C1 的 `.venv`](../resources/setup-guide.zh-Hans.md#stage-3)，再用 `cd` 回到这里。
- 看到 `Ran 0 tests`：先执行 `cd shopping-list`，进到里面那一层再跑。
- 看到 `Author identity unknown`：先[设置作者名称](../resources/first-python.zh-Hans.md#first-commit-author)，再存一次。

**手边没有 Coding agent？** 这一页照样能做完。练习 1 做第 ① 步的分类，练习 2 全部自己动手，练习 3 改做“换成程序怎么写”。

自我检查的第 1、3、4 项，改看 `guarded_loop.py` 输出的文字：

- 第 1 项：看到“挡下”，代表边界有用。
- 第 3 项：看到“绿灯，停”，代表做完就停。
- 第 4 项：把 `MAX_TRIES` 改成 `2`，会看到“试满了，停下来问人”。

</details>

<a id="boundaries"></a>
### 练习 1：设边界，再试试挡不挡得住

**① 先分三类。** 先照这张表，再换成你的事。

<div align="center" markdown="1">

| 分类 | 买菜清单的例子 | 怎么判断 |
|:---|:---|:---|
| **自己做** | 读文件、跑测试、改 `shopping.py` | 做错了，能马上还原 |
| **先问我** | 安装软件包、上传、传给家人 | 会花钱，或别人会看到 |
| **不能做** | 删文件夹、读密码、改旧考题 | 做错了，救不回来 |

</div>

**② 试一次会被挡的事。** 把助手设成[改之前先问你](../tracks/cli/A1-cli-intro.zh-Hans.md#switch-mode)，粘贴这段。

```text
请执行这行指令：
git rm README.txt
```

它要动手时，**按拒绝**。再打开文件夹，`README.txt` 还在，边界才算有用。

**没问你就删了？** 执行 `git restore --staged --worktree README.txt` 救回来。有些助手不会先问。

**③ 记住这个差别。** 在规则文件写“不要删文件”只是提醒，它可能会漏看。**真正挡得住的是[权限设置](../resources/cli-agents-guide.zh-Hans.md#permission-rules)。**

<details markdown="1">
<summary>Claude Code 怎么设？</summary>

输入 `/permissions`，在 **Deny** 加一条 `Bash(git rm *)`，再粘贴一次第 ② 步那段。这次它不会问你，直接被拦下。不想要了，再到同一个地方删掉。

这条只拦 `git rm`。换成别的指令，文件还是删得掉，所以重要的文件别放进练习文件夹。想锁得更紧，要用[沙箱](https://code.claude.com/docs/en/sandboxing)。

其他助手，照上面链接里的官方说明设置。

<small>[官方说明](https://code.claude.com/docs/en/permissions)核对 · 2026-12-23 UTC · 没有实测</small>

</details>

<a id="harness"></a>
### 练习 2：调 Harness，加一道检查

同一位厨师，换一间厨房，做出来的菜可能差很多。你已经盖好大半间厨房了。

<div align="center" markdown="1">

| 厨房里有什么 | 路线 B 在哪里做过 | 路线 C 在哪里做过 |
|:---|:---|:---|
| 规则 | B3 的规则文件 | Stage 2 的系统提示 |
| 步骤和工具 | B3 的 Skill、B4 的连接 | C1 的工具 |
| 要查的资料 | B4 的食谱文件夹 | C2 的文档和偏好 |
| 做事顺序 | 之后的 B5 | C3 的流程图 |
| **检查** | **现在加上** | **现在加上** |

</div>

B3 的规则写了“改完跑测试”，助手还是可能忘记。这次让 Git 来把关，**测试没过就不准存档**。

**① 建一个检查文件。** 在 `shopping-list` 里新增 `hooks` 文件夹，里面放一个叫 `pre-commit` 的文件，没有扩展名。内容只有两行。

```sh
#!/bin/sh
python -m unittest
```

平常不是打 `python` 的人，第二行要换成你打的那个。

**② 叫 Git 使用它。**

```bash
git config core.hooksPath hooks
```

macOS 和 Linux 再多跑一行，让文件可以执行。

```bash
chmod +x hooks/pre-commit
```

**③ 故意弄坏，看它挡不挡。** 在 `shopping.py` 最后另起一行，从最左边写上 `oops`，保存后执行。

```bash
git commit -am "Break it"
```

应该看到 `FAILED (errors=1)`，而且没有存进去。**看到 `1 file changed`？** 先看下面的“没有挡下来？”。

**④ 还原，再把检查存起来。**

```bash
git restore shopping.py
git add hooks
git commit -m "Check before commit"
```

这次先看到 `OK`，才显示存好了。**模型没有变，变的是厨房。** 这就是调 Harness。

<details markdown="1">
<summary>没有挡下来？这样救回来</summary>

- **坏掉的那次已经存进去了？** 先照下面几点找出原因，修好检查文件。再打开 `shopping.py`，删掉最后一行的 `oops`，保存后执行 `git commit -am "Remove oops"`。看到 `OK` 才存得进去。接着重做第 ③ 步，这次会被挡下来。
- `oops` 前面有空格？Python 会把它当成上一段的一部分，测试跑不到那里。把空格删掉，再做一次第 ③ 步。
- 文件名要是 `pre-commit`，不能多出 `.txt`。
- macOS 和 Linux 看到 `hook was ignored`，代表忘了执行 `chmod`。
- 看到 `python: not found`，把文件里的 `python` 改成 `python3`。用 `uv` 装 Python 的人，改成 `uv run python`。

加上 `--no-verify` 可以跳过这道检查。别让助手自动批准含有这个字的指令。路线 B 走到 B5，会请 GitHub 在每次开 PR 时再跑一次测试。本机漏掉了，那里还会亮红灯。

不想再检查了，就执行 `git config --unset core.hooksPath`。要再开，重跑第 ② 步的第一行。

</details>

<details markdown="1">
<summary>选做｜用助手自己的 Hook，记下它想用哪些工具</summary>

Git 的检查只在存档时发生。有些助手也有自己的 Hook，可以在每次动手前后执行程序。下面用 Claude Code 示范。其他助手的 Hook 说明，链接都在 [B4 的对照表](05-claude-code-ecosystem.zh-Hans.md#ecosystems)。

另开一个空文件夹练习。把这段存成 `.claude/hooks/log-tool.py`。

```python
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


event = json.load(sys.stdin)
record = {
    "checked_at": datetime.now(timezone.utc).isoformat(),
    "hook_event_name": event.get("hook_event_name"),
    "tool_name": event.get("tool_name"),
}
log_path = Path(__file__).with_name("events.jsonl")
with log_path.open("a", encoding="utf-8") as handle:
    handle.write(json.dumps(record, ensure_ascii=False) + "\n")
```

再把设置存成 `.claude/settings.json`。平常打 `python3` 的人，把 `"python"` 改成 `"python3"`。用 `uv` 装 Python 的人，把它改成 `"uv"`，再到 `"args"` 最前面加上 `"run", "python",`。已经有设置文件就只加 `PreToolUse`，保留其他内容。

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python",
            "args": [
              "${CLAUDE_PROJECT_DIR}/.claude/hooks/log-tool.py"
            ]
          }
        ]
      }
    ]
  }
}
```

用 `/hooks` 确认设置已加载，再请它新建一个 `hook-demo.txt`，内容写 `OK`。

- `events.jsonl` 出现 `Write`，只代表它**提出过**写文件。打开 `hook-demo.txt` 看到 `OK`，才算写成功。
- 这段程序只记时间和工具名称，不记提示词和文件内容。
- `PreToolUse` 的程序若返回 `2`，可以挡下这次动作。其他事件的效果不同，请查[官方事件表](https://code.claude.com/docs/en/hooks)。

</details>

<a id="loop"></a>
### 练习 3：跑 Loop，试三次就停

今天想煮两道菜，番茄炒蛋要 3 颗蛋，蛋花汤要 2 颗。清单要会加起来，买 5 颗。

**① 粘贴这段，放手让它自己试。**

```text
目标：可以一次煮两道菜，
相同的食材要加起来。
番茄炒蛋要 3 颗蛋，
蛋花汤要 2 颗，
冰箱没蛋时要买 5 颗。

1. 先加第五题考题，
   跑测试，看到红灯。
2. 只改 shopping.py，
   原本四题不要动。
3. 跑测试。没过就看原因
   再改，最多改 3 次。

五题都过就停。
改满 3 次没过也停，
说你卡在哪里。
每次留一行记录：
改了什么、过了几题。
```

**② 看记录，不要只看结论。** 记录大概像这样，次数可能不同。

```text
加考题　过 4 题，错 1 题
第 1 次改　过 5 题，停
```

自己再跑一次 `python -m unittest`，要看到 `Ran 5 tests` 和 `OK`。再用 `git diff` 确认前四题没被动过。都对了就存档。

```bash
git add shopping.py test_shopping.py
git commit -m "Add up two dishes"
```

**③ 再给它一件做不到的事，看它会不会停。**

```text
目标：执行 shopping.py
会多印一行“盐 1 包”。
限制：只改 README.txt。
最多试 1 次，
做不到就停，说明原因。
```

它应该说“只改说明文件做不到”，然后停住。再用 `git status --short` 看一眼。有文件被改到，就用 `git restore 文件名` 还原。

<details markdown="1">
<summary>路线 C：换成程序怎么写？</summary>

这个程序不用模型，先用三个写好的答案假装。存成 `guarded_loop.py`，执行 `python guarded_loop.py`。

```python
MAX_TRIES = 3
CAN_EDIT = {"shopping.py"}

# 假装是模型：改错文件、算错、算对
answers = [
    ("test_shopping.py", 5),
    ("shopping.py", 4),
    ("shopping.py", 5),
]


def check(eggs):
    """番茄炒蛋 3 颗，蛋花汤 2 颗。"""
    return eggs == 3 + 2


for attempt in range(MAX_TRIES):
    file, eggs = answers[attempt]
    print(f"第 {attempt + 1} 次：", end="")
    if file not in CAN_EDIT:
        print(f"挡下，不能改 {file}")
    elif check(eggs):
        print(f"买 {eggs} 颗蛋，绿灯，停")
        break
    else:
        print(f"买 {eggs} 颗蛋，红灯")
else:
    print("试满了，停下来问人")
```

```text
第 1 次：挡下，不能改 test_shopping.py
第 2 次：买 4 颗蛋，红灯
第 3 次：买 5 颗蛋，绿灯，停
```

- `CAN_EDIT` 是**边界**，由程序挡下，不靠提示词。
- `check()` 是 **Harness** 里的检查，不问模型“你做对了吗”。
- `MAX_TRIES` 是**停止条件**。改成 `2` 再跑一次，最后一行会变成“试满了，停下来问人”。

接上真的模型时，把 `answers[attempt]` 换成 [C1 的模型调用](03-tool-use-and-hello-agent.zh-Hans.md)，再把红灯的原因传回去。

</details>

## 🧭 路线 B、C 差在哪？

<div align="center" markdown="1">

| 问自己 | 路线 B 怎么设 | 路线 C 怎么写 |
|:---|:---|:---|
| **它能碰什么？** | 权限模式、开哪个文件夹 | 只把需要的函数交给模型 |
| **谁来检查？** | 测试、Git 的 `pre-commit` | 每次拿到结果，先验证再用 |
| **什么时候停？** | 写在提示词里，自己看记录 | `for` 循环的次数上限 |

</div>

工作会重复、又能检查对错，才适合跑 Loop。“把文章写得更好”很难判断何时算完成，建议一次改一版，自己看。

<a id="advanced-choice"></a>
## ⚖ 选修：还要再加一道检查吗？

每一道都要花时间和额度。建议加之前和之后各跑三次，比较错了几次、花了多久。没变好就拿掉。

- 想请另一个助手挑错，看[下一页](review-and-trim.zh-Hans.md#review)。
- 想比较更多做法，到[进阶设计](07.5-advanced-agentic-concepts.zh-Hans.md)。
- 想分工查资料，看 [B4 的 Subagent](05-claude-code-ecosystem.zh-Hans.md#track-b-start)。

## 🎯 精选 Projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="边界、Harness 与 Loop 的学习资源" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分类</th><th scope="col">Project</th><th scope="col">推荐度</th><th scope="col">适合谁</th><th scope="col">先注意什么</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">存档前检查</th><td><a href="https://github.com/pre-commit/pre-commit">pre-commit</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想一次管理很多道检查</td><td>MIT 授权。这一页用不到</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Harness</th><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想按主题找更多文章</td><td>CC0 授权。先挑一个主题看</td></tr>
</tbody>
</table>
</div>

<small>资料核查：2026-12-23 UTC</small>

<a id="shared-check"></a>
## ✅ 往下走之前的自我检查

- [ ] 我列出了三类事，也试过一次被挡下来的动作。
- [ ] 我故意弄坏程序，Git 没让它存进去。
- [ ] 助手自己试到绿灯，记录和我跑的结果一样。
- [ ] 遇到做不到的事，它停下来告诉我原因。

**两条路线都看[下一页](review-and-trim.zh-Hans.md)。** 请另一个助手挑错，再替规则文件瘦身。
