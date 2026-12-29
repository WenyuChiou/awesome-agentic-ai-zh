<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 核心练习：先停下、存好，再安全地继续

你按下拒绝后，助手还会发送消息吗？这题不用模型，也不会真的发邮件或修改外部数据。程序会把模拟动作记在本机的 JSON 文件，让你核对执行了哪些操作。

对应 [C4 — Agent 上线工程：可测、可看、可停、可恢复](../../../stages/07-multi-agent-production.zh-Hans.md) 核心练习 3。

## 🎯 学习目标

- **Human Approval（人工批准）** 让程序在重要操作前先暂停。你可以批准（`approve`）或拒绝（`reject`）。
- **Checkpoint（检查点）** 会把当前进度保存到文件里，等你批准。
- **Resume（继续运行）** 是重启程序后，用原来的任务编号（task ID）接着做。
- **Recovery（恢复）** 时，如果进度文件损坏，或同一个编号对应了不同操作，程序会先停下来，等你查清楚上次做了什么。这种做法叫 `fail closed`。
- **Idempotency（幂等）** 表示重试同一个操作，结果和做一次一样。这里批准后用同一个编号（`key`）继续运行，这个操作的执行记录仍然只有一条。

<a id="先跑不花模型费用的测试"></a>

**C4 的费用**　在本地做这道题或做完全部六道题，模型 API 费用都是 **$0**。如果也试了云端版，这一章的费用就是每次调用的费用总和，重复运行的也算。

## 先跑不花模型费的测试

在 `examples/stage-7/06-safe-execution` 文件夹打开终端。还没装过 `uv`，先看[环境准备](../../../resources/setup-guide.zh-Hans.md#install-python)。Windows、macOS 和 Linux 都用下面这条命令。

```powershell
uv run --python 3.11 python test.py
```

看到 `8/8 passed`，说明八项离线测试都通过了。它们会检查程序能否暂停等你决定、读取进度文件后继续、核对执行记录（ledger），以及遇到损坏的进度文件时能否停下来。用同一个编号批准同一个操作两次，程序也只会执行一次。

## 亲手走一次 pause → approve → resume

第一步会创建进度文件，**还不会模拟发布**。

```powershell
uv run --python 3.11 python starter.py start --action "publish draft" --key demo-001
```

看到 `status` 显示 `waiting_for_approval`，就可以关闭终端。进度已经保存在 `.cache/safe-execution-state.json`。

这一轮先试试批准。如果刚才关闭了终端，重新打开后记得回到同一个练习文件夹。

```powershell
uv run --python 3.11 python starter.py resume --decision approve
```

确认屏幕上的 `status` 是 `completed`。再运行一次相同的批准命令。接着打开执行记录（ledger）`.cache/safe-execution-ledger.json`。在 `executed` 里应该只会看到一条 `demo-001`，操作是 `publish draft`。

确认上一轮已完成，接着只删除这次练习的进度文件。保留执行记录，才能看出拒绝后有没有多一条。看到 `STOPPED` 时先核对两个文件，不要删文件重跑。

```powershell
Remove-Item .cache\safe-execution-state.json
```

macOS 或 Linux 可以用 `rm .cache/safe-execution-state.json`。接着换一个编号，这次试试拒绝。

```powershell
uv run --python 3.11 python starter.py start --action "publish draft" --key demo-002
uv run --python 3.11 python starter.py resume --decision reject
```

这次进度文件的 `status` 应该是 `cancelled`。再看执行记录，`demo-001` 还在，`demo-002` 没有出现。程序记下了你的拒绝，没有执行第二次模拟发布。

## 看懂两份文件

| 文件 | 它保存什么 | 不应该放什么 |
|---|---|---|
| checkpoint state | task ID、动作、状态、批准结果、schema version | API key、密码、未遮罩的客户资料 |
| 执行记录（ledger） | 已执行的操作和对应的 `idempotency_key` | 还在等批准或已拒绝的操作 |

这份记录只能证明本地模拟做了什么。真正发邮件时，还要向邮件服务核对结果。正式系统也要为进度文件设置访问权限、备份、保存期限和版本管理。

## 只改一件事

这次把 `publish draft` 改成 `send reviewed summary`，再试两轮。确认上一轮已完成或取消，再按上面的方法删除练习用的进度文件。每轮都换个编号，保留执行记录。

1. 用 `demo-003` 开始，这次选择拒绝。打开 `.cache/safe-execution-ledger.json`，应该找不到 `demo-003`。
2. 换成 `demo-004`，这次选择批准。执行记录里应该只多一条 `demo-004`。

## 成功检查

- [ ] 等待批准时，执行记录里还没有这个操作。
- [ ] 拒绝后，状态变成 `cancelled`，这个操作没有执行。
- [ ] 批准并执行后，状态变成 `completed`。
- [ ] 用相同的编号继续运行两次，这个操作仍然只有一条执行记录。
- [ ] 进度文件还在等批准，执行记录却已有相同编号和操作时，程序会补记 `completed`。这时才拒绝，也无法取消已完成的操作。
- [ ] JSON 文件损坏，或同一个编号对应不同操作时，程序会停下来。

## 📚 必读与学习资源

- ⭐⭐⭐⭐⭐ [OpenAI Agents SDK — Human-in-the-loop](https://openai.github.io/openai-agents-python/human_in_the_loop/)：tool approval、`RunState` 保存与 resume。
- ⭐⭐⭐⭐⭐ [LangGraph — Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)：pause、approve／reject、checkpoint、resume 与 interrupt 前的幂等副作用。
- ⭐⭐⭐⭐⭐ [LangGraph — Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)：checkpointer、store、thread state 与 fault tolerance 的边界。
- ⭐⭐⭐⭐⭐ [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)：不要只看 Agent 说了什么，也要检查外部 Outcome 与完整 Trajectory。

<small>官方文档与链接核查：2026-08-31 UTC。</small>

<details markdown="1">
<summary>为什么要先写下执行记录，再把进度标为已完成？</summary>

如果程序写完执行记录，还没来得及把进度改成 `completed` 就中断，下一次 `resume` 会先核对编号和操作。两者都相符，就只补上完成状态。如果进度显示已完成，执行记录却少了这一条，程序会显示 `STOPPED`。这时先查清楚上次有没有执行，不要直接重试。

</details>

<details markdown="1">
<summary>展开：常见错误与安全边界</summary>

- 如果先发邮件或付款，事后才问你，即使你拒绝也来不及了。
- 网络超时后，如果直接重试，没有用同一个编号（`idempotency key`）核对，可能把同一封邮件发两次。
- 如果进度文件没有记录数据格式和程序版本，更新后可能就无法读取旧文件。
- 进度文件只需要保存下次继续时会用到的信息。完整提示词、访问令牌（access token）和客户数据都不该放进去。还要规划加密方式、谁能读取，以及何时删除。
- `status=completed` 只表示程序已完成这一步。还要核对事情是否真的办妥，例如到邮件服务查看这封邮件有没有发出。这就是**结果评测（Outcome Eval）**。

</details>

下一步：回到 [C4 上线四步](../../../stages/07-multi-agent-production.zh-Hans.md#-上线四步eval--observability--approvalrecovery--deploy)，再做 Deploy 练习。
