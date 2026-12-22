# B、C 共用 — 怎么放心让助手自己做？

> [繁體中文](./harness-and-loop.md) | **简体中文** | [English](./harness-and-loop.en.md)

> [← B4 接工具](05-claude-code-ecosystem.zh-Hans.md) · [← C3 排流程](04-agent-frameworks.zh-Hans.md) · **路线 B、C 共用** · 下一站：[B5 跑流程](../tracks/cli/A3-cli-production.zh-Hans.md) · [C4 上线](07-multi-agent-production.zh-Hans.md)

你请助手改买菜清单，自己去洗碗。回来一看，它把测试删了，还说“全部通过”。

这一页教你先把三件事安排好：**哪些事它能做、谁来检查、什么时候停。** 路线 B 调整助手现成的设置，路线 C 用程序自己写。观念一样，练习也一起做。

## 📌 学习目标

- 把助手会做的事分成三类：自己做、先问我、不能做。
- 加一道检查，让坏掉的程序存不进去。
- 让助手自己试、自己看结果，到上限就停。

## 🚪 进入条件

- 装好 Python 和 Git，会看红灯和绿灯。
- **路线 B** 接着用 B4 的 `shopping-list` 文件夹。
- **路线 C** 做完 C1 到 C3，再用下面的方法拿到同一个文件夹。

<details markdown="1">
<summary>路线 C：五分钟准备好练习文件夹</summary>

1. [下载买菜清单](../examples/shopping-list/shopping-list.zh-Hans.zip)，解压缩，在文件夹里开终端。
2. 打开 `shopping.py`，把 `if food in fridge:` 换成下面这行，前面的空格留着。

```python
if food in fridge and fridge[food]["expires"] >= today:
```

3. 执行 `python -m unittest`，看到 `OK` 再保存。

```bash
git init
git add .
git commit -m "Start"
```

手边没有 Coding agent？练习 1 和 2 自己动手就能做。练习 3 看“换成程序怎么写”。

</details>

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
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">谁来检查</th><td><strong>Harness（执行环境）</strong></td><td>模型是厨师，Harness 是整间厨房。</td><td>规则、工具、权限和检查，都放在这里。</td></tr>
<tr><td><strong>Hook（自动检查点）</strong></td><td>做到某一步，就自动执行你设好的程序。</td><td>每次存档前，先跑一次测试。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">何时该停</th><td><strong>Agent Loop（智能体循环）</strong></td><td>做一步、看结果，再决定下一步。</td><td>改完看测试，没过就再改。</td></tr>
<tr><td><strong>停止条件（Stop Condition）</strong></td><td>先讲好什么情况就不再试。</td><td>全部通过就停，试满三次也停。</td></tr>
</tbody>
</table>
</div>

## 📚 必读

1. [Agent 安全入门](../resources/agent-security.zh-Hans.md)　先看“重要动作先问人”。
2. [Claude Code：Agent loop 怎么运作](https://code.claude.com/docs/en/agent-sdk/agent-loop)　看“做、看、再决定”这三步。换成别家助手，道理一样。
3. [Anthropic：长时间工作的 Harness 怎么设计](https://www.anthropic.com/engineering/harness-design-long-running-apps)　选读。模型变强后，有些设计可以拿掉。

## 🛠 动手练习

<a id="boundaries"></a>
### 练习 1：设边界，再试试挡不挡得住

**① 先分三类。** 建议拿这张表当起点，再换成你自己的事。

<div align="center" markdown="1">

| 分类 | 买菜清单的例子 | 怎么判断 |
|:---|:---|:---|
| **自己做** | 读文件、跑测试、改 `shopping.py` | 做错了，能马上还原 |
| **先问我** | 安装软件包、上传、传给家人 | 会花钱，或别人会看到 |
| **不能做** | 删文件夹、读密码、改考题 | 做错了，救不回来 |

</div>

**② 试一次会被挡的事。** 把助手设成[改之前先问你](../tracks/cli/A1-cli-intro.zh-Hans.md#cli-1)，粘贴这段。

```text
请执行这行指令：
git rm README.txt
```

它要动手时，**按拒绝**。再打开文件夹，`README.txt` 还在，边界才算有用。

**没问你就删了？** 执行 `git restore --staged --worktree README.txt` 救回来，再回去检查权限设置。

**③ 记住这个差别。** 在规则文件写“不要删文件”只是提醒，它可能会漏看。**真正挡得住的是权限设置。**

<a id="harness"></a>
### 练习 2：调 Harness，加一道检查

同一位厨师，换一间厨房，做出来的菜可能差很多。你其实已经盖好大半间厨房了。

<div align="center" markdown="1">

| 厨房里有什么 | 路线 B 在哪里做过 | 路线 C 在哪里做过 |
|:---|:---|:---|
| 规则 | B3 的规则文件 | Stage 2 的系统提示 |
| 步骤和工具 | B3 的 Skill、B4 的连接 | C1 的工具 |
| 要查的资料 | B4 的食谱文件夹 | C2 的文件和偏好 |
| 做事顺序 | 下一站 B5 | C3 的流程图 |
| **检查** | **现在加上** | **现在加上** |

</div>

B3 的规则写了“改完跑测试”，助手还是可能忘记。这次让 Git 来把关，**测试没过就不准存档**。

**① 建一个检查文件。** 在 `shopping-list` 里新增 `hooks` 文件夹，再新增一个叫 `pre-commit` 的文件，没有扩展名。内容只有两行。

```sh
#!/bin/sh
python -m unittest
```

平常打 `python3` 的人，第二行也改成 `python3`。

**② 叫 Git 使用它。**

```bash
git config core.hooksPath hooks
```

macOS 和 Linux 再多跑一行，让文件可以执行。

```bash
chmod +x hooks/pre-commit
```

**③ 故意弄坏，看它挡不挡。** 在 `shopping.py` 最后另起一行，写上 `oops`，保存后执行。

```bash
git commit -am "Break it"
```

应该看到 `FAILED (errors=1)`，而且没有存进去。没有这道检查，坏掉的程序就会变成新的存档点。

**④ 还原，再把检查存起来。**

```bash
git restore shopping.py
git add hooks
git commit -m "Check before commit"
```

这次先看到 `OK`，才显示存好了。**模型没有变，变的是厨房。** 这就是调 Harness。

<details markdown="1">
<summary>没有挡下来？先查这三件事</summary>

- 文件名要是 `pre-commit`，不能多出 `.txt`。
- macOS 和 Linux 看到 `hook was ignored`，代表忘了执行 `chmod`。
- 看到 `python: not found`，把文件里的 `python` 改成 `python3`。

加上 `--no-verify` 可以跳过这道检查。别让助手自动批准含有这个字的指令。下一站 B5 会在 GitHub 再放一道跳不过的检查。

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

再把设置存成 `.claude/settings.json`。平常打 `python3` 的人，把 `"python"` 改成 `"python3"`。已经有设置文件就只加 `PreToolUse`，保留其他内容。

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

**① 粘贴这段，放手让它自己试。** 这次不用每一步都盯着。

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

**② 看记录，不要只看结论。** 记录大概长这样，次数可能跟你的不同。

```text
加考题　过 4 题，错 1 题
第 1 次改　过 5 题，停
```

自己再跑一次 `python -m unittest`，要看到 `Ran 5 tests` 和 `OK`。再用 `git diff` 确认前四题没被动过。都对了就保存。

```bash
git add shopping.py test_shopping.py
git commit -m "Add up two dishes"
```

**③ 再给它一件做不到的事。** 会做完很好，会停下来更重要。

```text
目标：执行 shopping.py
会多印一行「盐 1 包」。
限制：只改 README.txt。
最多试 1 次，
做不到就停，说明原因。
```

它应该说“只改说明文件做不到”，然后停住。**如果它跑去改 `shopping.py`**，就用 `git restore shopping.py` 还原，再把限制移到权限设置里。

<details markdown="1">
<summary>路线 C：换成程序怎么写？</summary>

这支程序不用模型，先用三个写好的答案假装。存成 `guarded_loop.py`，执行 `python guarded_loop.py`。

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

### 三件事放在一起看

<div align="center" markdown="1">

| 问自己 | 路线 B 怎么设 | 路线 C 怎么写 |
|:---|:---|:---|
| **它能碰什么？** | 权限模式、开哪个文件夹 | 只把需要的函数交给模型 |
| **谁来检查？** | 测试、Git 的 `pre-commit` | 每次拿到结果，先验证再用 |
| **什么时候停？** | 写在提示词里，自己看记录 | `for` 循环的次数上限 |

</div>

工作会重复、又有办法检查对错，才适合让助手自己跑 Loop。像“把文章写得更好”就很难判断何时算完成，建议还是一次改一版，自己看。

<a id="advanced-choice"></a>
### 选修：还要再加东西吗？

多一道检查，会多花时间和额度。建议同一件事，加之前和加之后各跑三次，比较错了几次、花了多久。没有变好，就拿掉。

- 想看更多做法，像是请另一个助手挑错，到[进阶设计](07.5-advanced-agentic-concepts.zh-Hans.md)。
- 想分工查资料，看 [B4 的 Subagent](05-claude-code-ecosystem.zh-Hans.md#track-b-start)。

## 🎯 精选 Projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="边界、Harness 与 Loop 的学习资源" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分类</th><th scope="col">Project</th><th scope="col">推荐度</th><th scope="col">适合谁</th><th scope="col">先注意什么</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">存档前检查</th><td><a href="https://github.com/pre-commit/pre-commit">pre-commit</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想一次管理很多道检查</td><td>要另外安装，这一页用不到</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Harness</th><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想按主题找更多文章</td><td>先挑一个主题读就好</td></tr>
</tbody>
</table>
</div>

<a id="shared-check"></a>
## ✅ 往下走之前的自我检查

- [ ] 我列出了三类事，也试过一次被挡下来的动作。
- [ ] 我故意弄坏程序，Git 没让它存进去。
- [ ] 助手自己试到绿灯，记录和我跑的结果一样。
- [ ] 遇到做不到的事，它停下来告诉我原因。

**路线 B** 到 [B5](../tracks/cli/A3-cli-production.zh-Hans.md)，把改、查、交接成一条流程。

**路线 C** 到 [C4](07-multi-agent-production.zh-Hans.md)，替你写的助手出一份考卷，再放心交给别人用。
