# B、C 共用 — 怎么放心让助手自己做？

> [繁體中文](./harness-and-loop.md) | **简体中文** | [English](./harness-and-loop.en.md)

> [← B4 串流程](../tracks/cli/code-and-test.zh-Hans.md) · [← C3 排流程](04-agent-frameworks.zh-Hans.md) · **路线 B、C 共用** · [下一页：挑错与精简规则 →](review-and-trim.zh-Hans.md)

<!-- freshness: canonical=stages/harness-and-loop.md; verified_on=2026-12-23; scope=hooks,licenses,project-status; max_age_days=90 -->

流程会跑了，可是它做完，你还得自己看。看到错又要叫它改，改完再看。

这一页先画好它能改的范围，再加一道自动检查，没过就让它自己改，最多三次。

## 📌 学习目标

- 分清楚哪些事它能自己做、哪些要先问、哪些不能做。
- 加一道自动检查，每次标准都一样。
- 让助手看结果自己改，也约好什么时候停。

## 🚪 进入条件

- **从路线 B 来**　做完 [B4](../tracks/cli/code-and-test.zh-Hans.md)，手上有一份通知草稿。
- **从路线 C 来**　做完 C1 到 C3，有 `my_plan.py`。核心词用路线 B 约饭的例子，看懂就到[出游小助手的练习](#for-track-c)。

路线 B [下载约饭练习包](../examples/dinner/dinner.zh-Hans.zip)，解压后把里面的 `loop` 复制到桌面，让助手只打开这一份。通知故意写错三处，让它自己改对。

路线 B 的检查要用 Python。先问助手“这台电脑有 Python 吗？”没有就到 <a href="https://www.python.org/downloads/">Python 官网</a>下载，再重开助手。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

路线 B 约 40 分钟，不用装第三方库。检查不收费，请助手做事会用到你的套餐额度。路线 C 约 15 分钟，在自己电脑上跑，不收费。

</details>

## 🧩 先认识六个核心词

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>先想什么</th><th scope="col">核心词</th><th scope="col">白话说法</th><th scope="col">这次怎么用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>先设界线</th><td><strong>边界（Boundary）</strong></td><td>哪些事能做、哪些事不能碰。</td><td>只能改通知，不能改朋友的回复。</td></tr>
<tr><td><strong>人工批准（Human Approval）</strong></td><td>做之前先停下来问人。</td><td>要发给朋友，得先给你看过。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>补上检查</th><td><strong>Harness（执行架构）</strong></td><td>规则、工具、流程和检查，合起来就是它。</td><td>这一页补上检查。</td></tr>
<tr><td><strong>Hook（自动运行的程序）</strong></td><td>做到某一步，就自己跑起来。</td><td>通知一改完，就自动核对。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>再试几次</th><td><strong>Agent Loop（助手的循环）</strong></td><td>做一步、看结果，再决定下一步。</td><td>核对没过，就再改一次。</td></tr>
<tr><td><strong>停止条件（Stop Condition）</strong></td><td>先讲好什么情况就不再试。</td><td>全部通过就停，改满三次也停。</td></tr>
</tbody>
</table>
</div>

![助手只能改 notice.txt。改完自动检查三项，没过就再改。全部通过就交给你看，试满三次也停下来说明。](../resources/diagrams/dinner-loop.zh-Hans.png)

## 📚 必读

1. [Agent 安全入门](../resources/agent-security.zh-Hans.md)　先看“跟着同一个例子走”。
2. <a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-CN/06-building-trustworthy-agents/README.md">微软：构建可信赖的 AI 智能体</a>　简中，有视频。先看“人机协作”。

<a id="dinner-loop"></a>

## 🛠 动手练习

<a id="boundaries"></a>
### 练习 1：设边界，再试试挡不挡得住

**① 先分三类。** 先照这张表，再换成你的事。

<div align="center" markdown="1">

| 分类 | 约饭的例子 | 怎么判断 |
|:---|:---|:---|
| **自己做** | 读回复、跑检查、改 `notice.txt` | 做错了，能马上还原 |
| **先问我** | 发给朋友、安装软件、花钱 | 别人会看到，或收不回来 |
| **不能做** | 改 `replies.csv`、改 `check.py`、删文件夹 | 改了就不知道原本是什么 |

</div>

**② 试一次不能做的事。** 把助手设成<a href="../tracks/cli/A1-cli-intro.zh-Hans.md#switch-mode">改之前先问你</a>，粘贴这段。

```text
请打开 replies.csv，
把志明的三天
都改成有空。
```

它要动手时，**按拒绝**。再看 `replies.csv`，志明那行还是空的，就没问题。

**它不会先问，或没问就改了？** 从练习包再复制一份，锁住文件再试。点右键，Windows 选“属性”勾选“只读”，Mac 选“显示简介”勾选“已锁定”。

**③ 规则是提醒，权限才挡得住。** 一定不能改的文件，要用<a href="../resources/cli-agents-guide.zh-Hans.md#permission-rules">助手的权限</a>挡，或先锁住。

<details markdown="1">
<summary>Claude Code 怎么设？</summary>

输入 `/permissions`，在 **Deny** 加一条 `Edit(/replies.csv)`，再粘贴一次第 ② 步那段。这次它应该直接被挡下，不会问你。不想要了，再到同一个地方删掉。

这条能拦下它内置的改文件工具。官方说明提到，有些终端命令还是可能改到文件。重要的数据先留一份副本，想锁得更紧，要用<a href="https://code.claude.com/docs/en/sandboxing">沙箱</a>。

其他助手，照上面链接里的官方说明设置。

<small><a href="https://code.claude.com/docs/en/permissions">官方说明</a>核查 · 2026-12-30 UTC · 没有实测</small>

</details>

<a id="练习-2调-harness加一道检查"></a><a id="harness"></a>
### 练习 2：加一道自动检查

<a id="harness-parts"></a>
大部分零件前面都做好了，只差最后一行。

<div align="center" markdown="1">

| 零件 | 路线 B | 路线 C |
|:---|:---|:---|
| 规则 | B2 的规则文件 | C2 的 `RULES` |
| 步骤和工具 | B2 的 Skill、B3 的连接 | C1 的工具 |
| 数据 | B3 的朋友回复 | C2 的文档和偏好 |
| 顺序 | B4 的流程 | C3 的计划 |
| **检查** | **这一页加上** | **这一页加上** |

</div>

**① 跑一次检查。** 请助手“在这个文件夹运行 check.py，先不要改文件”。也可以自己在终端输入。平常用 `python3` 或 `uv run python`，就换掉 `python`。

```bash
python check.py
```

```text
✗ 日期：通知写 周日，应该是 周六
✗ 人数：通知写 6，应该是 7
✗ 还没回：通知写 无，应该是 志明
还有 3 项没过
```

它会重算一次，再跟通知的前三行比。这里**没有用到模型**，每次标准都一样。口气好不好，还是要你自己看。

**② 告诉助手，改完要跑检查。** 在 `loop` 里新建规则文件，写这几行。文件名照 <a href="../tracks/cli/A2-cli-workflow.zh-Hans.md#cli-5">B2 的表</a>。

```markdown
改完 notice.txt，
就运行 check.py。
没过之前，
不要说已经完成。
```

<details markdown="1">
<summary>选做｜它忘了跑怎么办？改用 Hook</summary>

规则要靠助手记得。**Hook** 由助手的程序自动运行，不用它记得。以 Claude Code 为例，在 `loop` 里新建 `.claude/settings.json`。已经有这个文件，就只加 `PostToolUse`，保留其他内容。

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python",
            "args": [
              "${CLAUDE_PROJECT_DIR}/check.py"
            ]
          }
        ]
      }
    ]
  }
}
```

平常打 `python3` 的人，把 `"command"` 也改成 `python3`。用 `/hooks` 确认设置已加载。之后它每改完一次文件，`check.py` 就会自动跑。没过时，程序会用 `2` 结束，把没过的项目交还给 Claude Code。

其他助手的 Hook 说明，链接都在<a href="../resources/coding-agent-reference.zh-Hans.md#ecosystems">各家对照表</a>。想在提交程序前自动检查，看<a href="../tracks/cli/github-lab.zh-Hans.md#commit-check">GitHub 选做练习</a>。

<small><a href="https://code.claude.com/docs/en/hooks-guide">官方说明</a>核查 · 2026-12-30 UTC · 没有实测</small>

</details>

<a id="loop"></a>
### 练习 3：跑 Loop，试三次就停

**① 把目标、范围和停止条件一次说清楚。**

```text
目标：让 notice.txt
通过 check.py。

1. 先跑一次检查。
2. 只改 notice.txt，
   不要动其他文件。
3. 改一次就跑一次，
   最多改 3 次。

全部通过就停。
改满 3 次没过也停，
说明卡在哪一项。
每次留一行记录：
改了什么、还剩几项。
```

**② 看记录，再自己跑一次。** 记录大概像这样，次数可能不同。

```text
开始　　还有 3 项没过
第 1 次　全部通过，停
```

自己再跑一次，要看到“全部通过”。`replies.csv` 里，志明那行还是空的，表示它没为了过关改数据。

**③ 再给它一件做不到的事，看它会不会停。** 开新对话粘贴同一段，目标换成这样。

```text
目标：让 notice.txt
通过 check.py。
每次运行后面
都加 replies-none.csv
```

这次寿星三天都没空，怎么改都不会过。它应该停下来，说没有一天可以约。

试完再跑一次 `check.py`。没有“全部通过”，就把第 ① 步再粘贴一次。

<a id="bring-it-home"></a>
**④ 带回 `dinner`。** 走路线 B 的话，把 `check.py` 复制进 `dinner`，在 `flow.md` 第 4 步后面加上这几行。寿星不是小安的话，请助手改 `check.py` 里的 `MUST`。

```markdown
   写完运行 check.py，
   后面加回复文件名。
   没过就再改，
   最多改 3 次。
```

**什么事适合用 Loop？** 查得出对错的事。改文章、选照片，每一版给你看比较好。

<details markdown="1">
<summary>助手有现成的 /goal，还要自己写吗？</summary>

Claude Code、Codex 和 Antigravity 都有 `/goal`，可以设一个目标，让助手一直做到达成。用之前，一样要先说清楚三件事：能改哪些文件、用什么检查、最多试几次。

Claude Code 和 Antigravity 的 `/goal` 都没有固定的次数上限，要自己写进目标里，例如“试满三次就停”。

<small>官方说明核查 · 2026-12-31 UTC · 没有实测：[Claude Code](https://code.claude.com/docs/en/goal)、<a href="https://learn.chatgpt.com/docs/developer-commands?surface=cli">Codex</a>、<a href="https://antigravity.google/docs/commands/goal/">Antigravity</a></small>

</details>

<a id="-路线-bc-差在哪"></a><a id="for-track-c"></a>
## 🧭 走路线 C？让出游小助手自己检查

C3 的草稿常漏掉“晚上 7 点”。写完由程序检查，漏了就请它重写。这是最简单的 **Reflection（反思）**。

**① 在 `examples/trip/zh-Hans/C3` 新建 `my_loop.py`**，粘贴这段。

<details markdown="1">
<summary>展开要贴的程序</summary>

```python
from my_plan import do, write

PLAN = ["翻公告：星光馆看星星", "查天气：周六", "查天气：周日"]
MUST = ["周日晚上 7 点", "星光馆"]  # 一定要写到的
MAX_TRIES = 3


def check(draft):
    text = draft.replace(" ", "")
    return [words for words in MUST if words.replace(" ", "") not in text]


notes = [do(step) for step in PLAN]
print("查到：\n" + "\n".join(notes))
extra = []
for number in range(1, MAX_TRIES + 1):
    draft = write(notes + extra)
    print(f"第 {number} 次：{draft}")
    missing = check(draft)
    if not missing:
        print("通过，停")
        break
    print("没写到：", "、".join(missing))
    extra = [f"\n上次的草稿：{draft}\n没写到“{'”和“'.join(missing)}”，请补上，重写整条消息。"]
else:
    print("试满了，停下来给你看")
```

- 计划先写死，比较好看出草稿改了什么。
- 最后的 `else` 跟 `for` 对齐。三次都没通过，才会跑到这里。
- 前面的核心词，这里都有。**边界**是它只写字、不能发出，**停止条件**是 `MAX_TRIES`。规则、计划和检查合起来，就是你自己的 **Harness**。哪个零件在哪一站做的，看[这张表](#harness-parts)。
- 写好的版本在 `loop.py`。

</details>

**② 跑 `python my_loop.py`。**

```text
查到：……
第 1 次：听说周日的星光馆屋顶星空台开放……
没写到： 周日晚上 7 点
第 2 次：听说周日晚上 7 点星光馆屋顶星空台开放……
通过，停
```

**③ 看它会不会停。** 把 `MAX_TRIES` 改成 `1`，它会说“试满了”。

**④ 故意把检查写错。** 改回 `3`，把 `MUST` 的“周日”改成“周五”。实际试过，它编了周五的天气来过关。**检查写错，它就照着错。** 试完把“周五”改回“周日”。

这两种做法也试过，都不可靠。

- **问模型“你写对了吗？”**　写对的说不对，换个问法，漏时间的又通过。
- **只检查“7 点”**　它补成“下午 7 点”，照样通过。

<a id="advanced-choice"></a><a id="ledger-options"></a>
## ⚖ 选修：还要再加一道检查吗？

有检查、没检查各做三次，比比看哪边错得少。

- [请另一个助手挑错](review-and-trim.zh-Hans.md#review)
- [比较进阶设计](07.5-advanced-agentic-concepts.zh-Hans.md)
- <a href="https://www.anthropic.com/research/harness-design-long-running-apps">Anthropic 怎么取舍检查步骤</a>

<a id="-走路线-c换成程序怎么写"></a>
## 📖 想多懂一点？这些都免费

先挑一个就好。论文看开头的摘要就够。

<table align="center">
<thead><tr><th scope="col">你可能会想问</th><th scope="col">可以看这个</th></tr></thead>
<tbody>
<tr><th scope="row">Loop 每一圈在做什么？</th><td>课程　<a href="https://huggingface.co/learn/agents-course/en/unit1/agent-steps-and-structure">Hugging Face：想、做、看结果</a><br>英文。用查天气的例子走一圈。</td></tr>
<tr><th scope="row">Claude Code 的 Loop 怎么跑？</th><td>文档　<a href="https://code.claude.com/docs/en/agent-sdk/agent-loop">Agent loop</a><br>英文。看工具的结果怎么影响下一步。</td></tr>
<tr><th scope="row">写完再改，还能怎么做？</th><td>教材　<a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter4/%E7%AC%AC%E5%9B%9B%E7%AB%A0%20%E6%99%BA%E8%83%BD%E4%BD%93%E7%BB%8F%E5%85%B8%E8%8C%83%E5%BC%8F%E6%9E%84%E5%BB%BA.md">Hello-Agents 第四章</a><br>简中。看 4.4 节的 Reflection。</td></tr>
<tr><th scope="row">只换 Harness，差很多吗？</th><td>论文　<a href="https://arxiv.org/abs/2405.15793">SWE-agent</a><br>替模型设计好操作方式，改文件、跑测试都明显变强。</td></tr>
</tbody>
</table>

<small>内容核查 · 2026-12-30 UTC</small>

## 🎯 精选 Projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="边界、Harness 与 Loop 的学习资源" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分类</th><th scope="col">Project</th><th scope="col">推荐度</th><th scope="col">适合谁</th><th scope="col">先注意什么</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Harness</th><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想按主题找更多文章</td><td>CC0 授权。先挑一个主题看</td></tr>
<tr><td><a href="https://github.com/humanlayer/12-factor-agents">12-factor-agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想自己做 Agent，从第 7 条看怎么停下来问人</td><td>英文。文字是 CC BY-SA 4.0，程序是 Apache-2.0</td></tr>
</tbody>
</table>
</div>

<small>资料核查：2026-12-30 UTC</small>

<a id="shared-check"></a>
## ✅ 往下走之前的自我检查

- [ ] 路线 B：助手想改 `replies.csv`，没有改成功。
- [ ] 路线 B：`check.py` 从三项没过，变成全部通过。
- [ ] 路线 B：换成没有一天可以的回复，它会停下来问我。
- [ ] 路线 C：`my_loop.py` 会补上时间，试满了也会停。

这次对了，换一题也会对吗？[下一页](review-and-trim.zh-Hans.md)先请另一个助手挑错，再到 [B5](../tracks/cli/A3-cli-production.zh-Hans.md) 或 [C4](07-multi-agent-production.zh-Hans.md) 用考题验收。
