<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# 进阶选修：两个 Agent 辩论，第三个裁决

你会做出三个角色：PRO 说“赞成”、CON 说“反对”，Judge 看完两边再选一边。

对应 [C4 — Agent 上线工程：可测、可看、可停、可恢复](../../../stages/07-multi-agent-production.zh-Hans.md) 选修 A。先完成单一 Agent 的 Eval、安全执行与 Deploy 核心路线，再比较多 Agent 是否真的更好。

## 🎯 学习目标

- 说清楚 **Multi-Agent**：多个 Agent 分工完成同一件事。
- 让 PRO 与 CON 各自作答，避免一开始就互相带答案。
- 用严格格式读 Judge 结果；格式错了就停止，不偷偷猜。

## 先跑不花模型费的测试

在项目的 `examples/stage-7/01-multi-agent-debate` 文件夹打开 PowerShell，直接复制。macOS／Linux 用[另一组指令](#macos-linux)。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

看到两份 `🎉`，就代表三次调用、空回复检查和 Judge 格式都通过。测试使用假回复，不会连接到模型。

<details markdown="1">
<summary>本地版：用 Ollama 实际辩论</summary>

1. 安装 [Ollama](https://ollama.com/) 并打开。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开。
2. 回到原来的窗口，下载模型并运行：

   ```powershell
   ollama pull qwen3.5:4b
   .\.venv\Scripts\python.exe starter.py
   ```

Ollama 不收模型 API 费，但下载时间、电力与电脑硬件仍有成本。模型较慢时，请等它完成，不要用固定秒数判断失败。

</details>

<details markdown="1">
<summary>云端版：用 Anthropic 比较结果与预算</summary>

```powershell
$env:ANTHROPIC_API_KEY = "粘贴你的密钥"
.\.venv\Scripts\python.exe starter_anthropic.py
```

这题会调用三次模型。程序默认用 `claude-haiku-4-5-20251001`。Haiku 4.5 的单价是 input `$1 / 1M` tokens、output `$5 / 1M` tokens：

```text
估算费用 = (input_tokens × $1 / 1M) + (output_tokens × $5 / 1M)
```

这是估算公式，不是账单保证。第一次练习前，可在 Anthropic Console 把供应商 spend limit 设成 `$1`；完成后移除 PowerShell 内的密钥。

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

想比较 Claude，再执行这两行，会按用量计费。

```bash
export ANTHROPIC_API_KEY="粘贴你的密钥"
./.venv/bin/python starter_anthropic.py
```

</details>

## 三个重要词

- **PRO / CON**：同一题的赞成方与反对方。
- **Judge**：读完两边答案，再选出较符合题目与证据的一边。
- **Output contract**：模型必须照约定格式回答。这题只接受 `WINNER=PRO. 理由` 或 `WINNER=CON. 理由`。

PRO 与 CON 都只看原题。Judge 才会看到原题和两份论点：

```text
题目 ─┬─> PRO ─┐
      └─> CON ─┴─> Judge ─> WINNER + 理由
```

这只能提供第二个视角，不保证答案正确。医疗、法律或高风险决策仍要交给合格的人检查。

## 只改一件事

把 `q` 换成你熟悉的问题，例如“小团队要不要先用 Agent framework？”再跑一次。看 Judge 的理由是否真的引用两边论点。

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
- 想减少顺序偏差：正式评测时交换 PRO／CON 显示顺序，再比较结果。

延伸方向：把两边改成“工程师／用户”、加入人工批准，或把多个题目交给 [promptfoo](https://github.com/promptfoo/promptfoo) 批次评测。

</details>

## 📚 必读与学习资源

- ⭐⭐⭐⭐⭐ [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents)：章节式中文 Agent 教材，适合补完整背景。
- ⭐⭐⭐⭐⭐ [Anthropic：Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)：先判断单 Agent 是否已足够，再增加协作。
- ⭐⭐⭐⭐ [Microsoft AutoGen](https://github.com/microsoft/autogen)：已归档，适合查旧有多 Agent 设计。

完整清单见 [C4 精选 Projects](../../../stages/07-multi-agent-production.zh-Hans.md#-精选-projects)。

<small>模型、价格、依赖包与链接核查：2026-08-28 UTC。AutoGen：2026-11-21 UTC。</small>
