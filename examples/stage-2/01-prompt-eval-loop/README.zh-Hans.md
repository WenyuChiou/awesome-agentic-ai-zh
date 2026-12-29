<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

# Stage 2 练习：改一件事，再看分数

请模型给**同一组六条消息**分类。提示词只改一个地方，加上三个示例，看看哪些答案跟着变了。

```text
同一组六题 → 跑原版 → 加三个示例 → 再跑一次 → 比分数
```

## 第一步：先运行不用模型的版本

在项目的 `examples/stage-2/01-prompt-eval-loop` 文件夹中运行：

```bash
python starter.py
```

用 `uv` 装 Python 的话，把 `python` 换成 `uv run --python 3.12 python`。第二步也一样。

程序内置两组固定答案，原版答对 `3/6`，加示例后答对 `6/6`。看第二条消息，用户说发票上的金额不对。它的标签怎么从 `other` 变成了 `billing`？

**换成真实模型，分数可能持平或下降。** 假如两次都答对四题，错的是同两题吗？挑一题，对照两次的回答和正确标签。

## 第二步：确认程序没有计算错误

```bash
python test.py
python test_anthropic.py
```

两个测试都不需要 API key，也不会连接模型。看到 `4/4 passed` 和 `2/2 passed` 就完成了。

> 🎓 **学习模式**：先运行提供的 `starter.py`（`python starter.py`），然后只改一个小地方，再重新运行现有测试：`python test.py` 和 `python test_anthropic.py`。如果测试失败，就撤销或修正这一个改动，再试一次。不需要重命名文件，也不需要重写整份解答。完整方法见[怎么用这份教材](../../../docs/HOW_TO_USE.zh-Hans.md)。

<details markdown="1">
<summary>可选：本地版，用 Ollama 运行真实模型</summary>

先打开 Ollama。需要手动启动时，**另开一个终端**运行 `ollama serve`，让那个窗口保持打开，再回到原来的窗口。

```bash
pip install -r requirements.txt
ollama pull gemma4:e4b
python starter.py --live
```

用 `uv` 装 Python 的话，跳过 `pip` 那行，把 `python` 都换成 `uv run --python 3.12 --with-requirements requirements.txt python`。

程序会调用本地模型 12 次：六题运行原版，再用同六题运行改进版。API 费用为 `$0`，但会使用你的电脑时间和电力。小模型的分数每次可能不同，这正是要用固定题目反复测试的原因。

</details>

<details markdown="1">
<summary>可选：云端版，用 Anthropic 运行真实模型</summary>

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
python starter_anthropic.py --live
```

Windows PowerShell 可改用：

```powershell
$env:ANTHROPIC_API_KEY = "sk-ant-..."
python starter_anthropic.py --live
```

用 `uv` 装 Python 的话，跳过 `pip` 那行，把 `python` 都换成 `uv run --python 3.12 --with-requirements requirements.txt python`。

默认模型是 `claude-haiku-4-5`。这个短 prompt 的单次调用预计低于 `$0.001`，12 次预计低于 `$0.01`；实际费用取决于 token 数量和当时的官方价格。第一次请先设置 `$0.05` 总上限；价格以 [Anthropic 官方定价](https://platform.claude.com/docs/en/about-claude/pricing)为准。

</details>

<details markdown="1">
<summary>程序怎么计分？遇到问题可以看哪里？</summary>

| 部分 | 白话说明 |
|---|---|
| `CASES` | 六条固定消息，每条都有正确标签 |
| `build_prompt()` | 原版和改进版只相差三个示例 |
| `evaluate()` | 每答对一题得 1 分 |
| `--live` | 把内置答案换成真实模型答案 |

常见卡点：

- 回答是 `billing，因为……`：本练习会判错，因为输出规则要求只返回一个标签。
- Ollama 连不上：先确认 `ollama serve` 仍在运行。
- Anthropic 报认证错误：确认 key 在环境变量中，不要写进程序或 commit。
- 想再试一次，先记下这次的分数和答错的题目，再改一个地方。

> 📚 **想多练一点？** 可以先跟着 [Anthropic Prompt Engineering Overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) 定好成功标准，再调整提示词。想知道怎么打分，可以看 [OpenAI Evals 指南](https://developers.openai.com/api/docs/guides/evals)。想一次跑完一批题目，可以试试 [promptfoo](https://github.com/promptfoo/promptfoo)。更多资源见 [Stage 2 精选 Projects](../../../stages/02-prompt-engineering.zh-Hans.md#-精选-projects)。

</details>
