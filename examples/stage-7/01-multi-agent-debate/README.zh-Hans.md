<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 进阶选修：两个 Agent 辩论，第三个裁决

你会做出三个角色：PRO 说“赞成”、CON 说“反对”，Judge 看完两边再选一边。

这是 [C4 — Agent 上线工程：可测、可看、可停、可恢复](../../../stages/07-multi-agent-production.zh-Hans.md)的选修 A。想先试辩论，可以从下面的离线测试开始。要比较分工有没有帮助，先用单个 Agent 走完 C4 的评测、观测、批准与恢复、部署四步。

## 🎯 学习目标

- 说清楚 **Multi-Agent**：多个 Agent 分工完成同一件事。
- 让 PRO 与 CON 各自作答，避免一开始就互相带答案。
- 用严格格式读 Judge 结果；格式错了就停止，不偷偷猜。

## 先跑不花模型费的测试

第一行用 `uv` 为这道题创建独立的 Python 3.11 环境。如果还没装过 `uv`，先按[环境准备](../../../resources/setup-guide.zh-Hans.md#install-python)里的步骤安装，重新打开终端后运行 `uv --version`，看看有没有显示版本号。

在 `examples/stage-7/01-multi-agent-debate` 文件夹打开 PowerShell。接着依次运行以下命令。macOS／Linux 请用[另一组命令](#macos-linux)。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

两份测试都出现 `🎉`，说明程序能依次调用三个角色、拒绝空白回复并检查 Judge 的格式。测试用的是模拟回复。评审的理由是否站得住脚，要读过双方的论点才能判断。

**C4 的费用**　在本地做这道题或做完全部六道题，模型 API 费用都是 **$0**。如果也试了云端版，这一章的费用就是每次调用的费用总和，重复运行的也算。

<details markdown="1">
<summary>本地版｜用 Ollama 看正反双方怎么回答</summary>

1. 安装 [Ollama](https://ollama.com/) 并打开。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开。
2. 回到原来的窗口，下载模型并运行：

   ```powershell
   ollama pull qwen3.5:4b
   .\.venv\Scripts\python.exe starter.py
   ```

Ollama 不收模型 API 费，但下载时间、电力与电脑硬件仍有成本。模型较慢时，请等它完成，不要用固定秒数判断失败。

</details>

<details markdown="1">
<summary>云端版｜改用 Anthropic 辩论，估算费用</summary>

一场辩论会问模型三次。先听正方，再听反方，最后请它选出更有说服力的一方。三次都会计费。

这道题默认用 `claude-haiku-4-5-20251001`。按[标准费率](https://platform.claude.com/docs/en/about-claude/pricing)，每百万个输入 token 收 1 美元，每百万个输出 token 收 5 美元。

如果这个账号只用来练习，建议先设置较低的[每月支出上限](https://platform.claude.com/docs/en/api/rate-limits)。例如账号允许的话，可以先设为 1 美元。如果用的是共享账号，建议先和管理员确认预算，以免调整上限影响其他人。

<small>模型与费率核查 · 2026-12-29 UTC</small>

**PowerShell** 看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe starter_anthropic.py
```

```text
估算费用 = (input_tokens × $1 / 1M) + (output_tokens × $5 / 1M)
```

密钥保存在当前终端的环境变量中，从这里启动的程序也能读取它。练习结束后，建议关闭这个窗口。

</details>

<a id="macos-linux"></a>
<details markdown="1">
<summary>macOS／Linux 指令</summary>

先跑测试，再用 Ollama 试一次。本地版不花模型费。

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
./.venv/bin/python test_anthropic.py
ollama pull qwen3.5:4b
./.venv/bin/python starter.py
```

想换成 Claude 试试，可以接着用下面的命令。这一步会按用量计费，费率见上面的云端版说明。

**Bash** 如果用 Mac，可以先输入 `bash` 再按 Enter，切换到 Bash。 看到提示后再粘贴密钥，按 Enter。屏幕上不会显示密钥。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python starter_anthropic.py
```

</details>

## 三个重要词

- **PRO / CON**：同一题的赞成方与反对方。
- **Judge**：读完两边答案，再选出较符合题目与证据的一边。
- **Output contract** 是约定好的回答格式。这道题要先写赢家，再附上理由，例如 `WINNER=PRO. 理由` 或 `WINNER=CON. 理由`。

PRO 与 CON 都只看原题。Judge 才会看到原题和两份论点：

```text
题目 ─┬─> PRO ─┐
      └─> CON ─┴─> Judge ─> WINNER + 理由
```

这只能提供第二个视角，不保证答案正确。医疗、法律或高风险决策仍要交给合格的人检查。

## 只改一件事

如果先让评审看到反方，它还会选同一边吗？想试试的话，可以先打开 Ollama，在练习文件夹中运行下面的命令。根据你使用的系统选一行就好。

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe starter.py --compare-order
```

**macOS / Linux**

```bash
./.venv/bin/python starter.py --compare-order
```

程序先请正反双方各写一次，再让同一个模型评两次。第一次先看正方（`PRO → CON`），第二次先看反方（`CON → PRO`）。两次的题目、论点和评审指令都相同。

评审两次都选了同一方吗？理由有没有变？即使顺序不变，模型也可能给出不同答案。只比一次，还无法判断是不是顺序造成的。

## 成功检查

- [ ] PRO 与 CON 都不是空白。
- [ ] Judge 只输出一个 Winner，并附上理由。
- [ ] 乱回 `Maybe WINNER=PRO` 时，测试会拒绝它。
- [ ] 你知道多 Agent 是分工方法，不是正确答案保证。

<details markdown="1">
<summary>程序怎么走、常见问题与延伸</summary>

1. `llm_call()` 先拒绝空字符串。
2. `debate()` 分别取得 PRO、CON、Judge 三份文字。
3. `parse_winner()` 用 `fullmatch()` 检查整份 Judge 回复，不做子字符串猜测。

常见问题：

- 两边说得太像：把角色、要保护的目标与限制写得更明确。
- Judge 格式错误：保留错误并重试一次，不要默默选一边。
- 想用同一组论点比较两种顺序，可以加上 `--compare-order`。每次重新运行程序，正反双方都会重新写论点，所以要看同一次运行里的两个结果。

延伸方向：把两边改成“工程师／用户”、加入人工批准，或把多个题目交给 [promptfoo](https://github.com/promptfoo/promptfoo) 批次评测。

</details>

## 📚 必读与学习资源

- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **6.4 节** 用两个助手合写一本书。和这道题的辩论比一比，合作写作时双方各需要知道什么？
- ⭐⭐⭐⭐⭐ [Anthropic：Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)：先判断单 Agent 是否已足够，再增加协作。
- ⭐⭐⭐⭐ [Microsoft AutoGen](https://github.com/microsoft/autogen)：已归档，适合查旧有多 Agent 设计。

完整清单见 [C4 精选 Projects](../../../stages/07-multi-agent-production.zh-Hans.md#-精选-projects)。

<small>依赖包与链接核查：2026-08-28 UTC。AutoGen：2026-11-21 UTC。</small>
