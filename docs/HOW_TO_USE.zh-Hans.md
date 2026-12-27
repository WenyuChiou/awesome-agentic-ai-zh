> [繁體中文](./HOW_TO_USE.md) | **简体中文** | [English](./HOW_TO_USE.en.md)

# 怎么用这份学习地图？

第一次接触 AI Agent？可以从一件常做的事开始，比如约朋友吃饭，或看看晚餐还缺哪些食材。

## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> 从哪里开始？

| 入口 | 想先试什么？ |
| :---: | --- |
| [<img class="course-symbol" src="../resources/ui/course/setup.webp" width="28" height="28" align="absmiddle" alt=""><br>Stage&nbsp;0](../stages/00-foundations.zh-Hans.md) | **共同基础（Stage 0–3）**　从核对一笔餐费开始，了解 AI 代理人怎么做事。 |
| [<img class="course-symbol" src="../resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""><br>A1](../branches/for-everyday-users.zh-Hans.md#reminder-practice) | **路线 A**　用手机请个人助手写一条聚餐提醒。 |
| [<img class="course-symbol" src="../resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""><br>B1](../tracks/cli/A1-cli-intro.zh-Hans.md) | **路线 B**　请 Codex 或 Antigravity 改一行购物清单的说明，再还原。 |
| [<img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""><br>C1](../stages/03-tool-use-and-hello-agent.zh-Hans.md) | **路线 C**　自己写助手，看看程序怎么把工具查到的结果交给模型。 |

手边有 ChatGPT 或 Meta Muse？用手机就可以试试下面这道题。

## <img class="course-symbol" src="../resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> 今晚吃什么？

准备出门买菜时，你可以这样问助手。

```text
今晚想做番茄炒蛋。
家里只有鸡蛋。
还要买什么？
调味料请另外列。
```

清单上有番茄吗？如果家里只有番茄，这次该买什么？

换道菜也一样。先看食谱，对照家里有的食材，再列出缺的。把这几步写下来，让助手下次也能照着做，就是一个简单的 **技能（Skill）**。[去 Stage 3 试试看](../stages/tools-and-skills.zh-Hans.md#step-card)。

## <img class="course-symbol" src="../resources/ui/course/prompt.webp" width="28" height="28" align="absmiddle" alt=""> 读到不懂的地方，怎么问？

你可以把看不懂的那段教材和这段话一起粘贴给助手。只用公开或虚构的内容。

```text
我刚开始学 AI Agent。
请举个生活中的例子，
说说这段话有什么用。
再出一题让我试试看。
等我答完，再给我提示。
```

也可以[请 AI 陪你练](../resources/study-plan.zh-Hans.md)。10 分钟练一步，20 分钟练两步。读到哪里，可以记在[学习进度表](../PROGRESS.zh-Hans.md)。

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" align="absmiddle" alt=""> 怎么知道自己学会了？

试着换个场景。假设你要去露营，朋友已经带了帐篷，助手却把帐篷列在购物清单里。你会请它再核对什么？

如果你想到“先问大家带了什么，再跟露营用品清单比一比”，就已经把今晚买菜的方法用在另一件事上了。

## <img class="course-symbol" src="../resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> 路线 C 选读

想自己写助手的话，可以从这个示例开始。在 C1，你会让程序查出台北和纽约的人口，再算出两地的人口比例。数字来自练习内置的数据，不能当成最新统计。

### 先认识 `starter.py`

`starter.py` 是可以直接运行的示例。还没有项目文件的话，可以到 [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 选 **Code → Download ZIP**，下载后解压缩。

在项目最外层打开终端。还没装 Python，可以先[安装 uv 和 Python 3.12](../resources/setup-guide.zh-Hans.md#install-python)，再[创建并激活虚拟环境](../resources/setup-guide.zh-Hans.md#stage-3)。

```powershell
cd examples/stage-3/03-react-from-scratch
pip install -r requirements.txt
python test.py
```

这样就能跑完离线测试，不用下载模型。想看模型怎么回答，可以打开 [Ollama](https://ollama.com/)，再运行下面两行。首次下载约 1.9 GB。本地运行不收 API 费用。

```powershell
ollama pull qwen2.5:3b
python starter.py
```

[这一题的说明（README）](../examples/stage-3/03-react-from-scratch/README.zh-Hans.md)也有云端版和费用说明。有些题目会另外提供 `test_anthropic.py`。

<a id="六步学习循环"></a>
### 改一行，看看结果有什么不同

1. 在 `test.py` 里找到 `test_calculator_basic`。它会检查计算器有没有算对。
2. 运行 `python test.py`，确认原本的测试会通过。
3. 这次只改一个数字，把 `2 + 3` 改成 `2 + 4`，先保留旁边的答案 `5`。
4. 猜猜看，哪一行会出错？
5. 保存后再运行测试，看看错误消息指向哪一行。
6. 把算式改回 `2 + 3`，再跑一次。你能说出刚才为什么没通过吗？

### 可以改什么？

还想试试看，可以把工具要查的城市换成数据里没有的地方，或是调低助手能尝试的次数（`max_iter`）。建议一次只改一处，这样比较容易找到原因。

<a id="每题做完问自己三句话"></a>
### 回头看看助手做了什么

程序把人口数放回对话记录（`messages`），模型才看得到结果。假如一直查不到数据，程序在哪一步会停？就算测试通过了，你会去哪里确认人口数是哪一年的？

### 章节怎么接

在 [C1](../stages/03-tool-use-and-hello-agent.zh-Hans.md)，助手用完工具，会根据结果决定下一步。这叫做 **代理人循环（Agent Loop）**。到了 [C2](../stages/06-memory-rag.zh-Hans.md)，你会让助手先查文档再回答，并记住你同意保存的偏好。

如果查不到数据，该再试一次，还是停下来问你？[C3（Workflow Graph／Agent Framework）](../stages/04-agent-frameworks.zh-Hans.md) 会带你画出分岔，再用框架接起来。接着可以学[怎么限制助手的操作](../stages/harness-and-loop.zh-Hans.md)和[怎么找出多余的步骤](../stages/review-and-trim.zh-Hans.md)，最后到 [C4](../stages/07-multi-agent-production.zh-Hans.md) 检查结果，练习从中断的地方继续。

<details markdown="1">
<summary><img class="course-symbol" src="../resources/ui/course/goal.webp" width="28" height="28" align="absmiddle" alt=""> 查看练习时间安排</summary>

练习时间可以自己安排。今天如果只够跑完原本的测试，可以记下打算改哪一行，下次就从那里开始。

</details>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> 如果卡住

看不懂助手的回答，可以请它指出根据哪一句话做判断，再回头对照原文。

如果是程序跑不起来，建议先看终端里的第一个错误。后面的消息可能都跟它有关。

1. 用 `git diff` 看刚才改了什么。下载 ZIP 的话，可以和原文件比较。先还原最后一处改动，再跑一次测试。
2. 对照这题 README 里的成功条件、常见问题和测试名称。如果助手选错工具，可以参考 `examples/stage-5/tool-calling-tutor/`。
3. 还找不到原因，可以到 GitHub 开 Issue 提问，附上指令、错误消息、版本和改动的几行。不要贴 API key 或私人数据。

<a id="给维护者"></a>

<details markdown="1">
<summary>给维护者</summary>

每个练习的可见入口要提供可直接复制的第一个动作、成功条件与“只改一件事”。不要再要求读者新建空白文本文件、改名藏起完整示例或整份重写。若未来添加留空的填写版，它必须是额外选项；现有可运行的 starter 与离线测试仍要保留。

</details>
