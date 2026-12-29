<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Stage 2 exercise: Change one thing, then check the score

Try two prompts on the **same six messages**. Add three examples to the second prompt and see which messages get a different label.

```text
same six questions → run the original → add three examples → run again → compare scores
```

## Step 1: Run the no-model version first

Run this in the project folder `examples/stage-2/01-prompt-eval-loop`:

```bash
python starter.py
```

If you installed Python with `uv`, replace `python` with `uv run --python 3.12 python`. Do the same in Step 2.

The program uses two fixed sets of answers. The original scores `3/6` and the version with examples scores `6/6`. Look at the second message, about an incorrect invoice amount. Its label changes from `other` to `billing`.

**With a live model, the score can stay the same or drop.** If both prompts get four right, did they miss the same two? Pick one message and compare both answers with the expected label.

## Step 2: Confirm that the program calculates correctly

```bash
python test.py
python test_anthropic.py
```

Neither test needs an API key or connects to a model. Seeing `4/4 passed` and `2/2 passed` means you are done.

> 🎓 **Learning mode**: First run the provided `starter.py` (`python starter.py`), then change exactly one small thing and run the existing tests again: `python test.py` and `python test_anthropic.py`. If a test fails, undo or fix that one change and try again. You do not need to rename the file or rewrite the whole solution. See [How to use this curriculum](../../../docs/HOW_TO_USE.en.md) for the full method.

<details markdown="1">
<summary>Optional: the local version, a real model with Ollama</summary>

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```bash
pip install -r requirements.txt
ollama pull gemma4:e4b
python starter.py --live
```

If you installed Python with `uv`, skip the `pip` line and replace each `python` with `uv run --python 3.12 --with-requirements requirements.txt python`.

The program calls the local model 12 times: six questions with the original prompt, then the same six with the improved prompt. API cost is `$0`, but it uses your computer's time and electricity. A small model's score may differ from run to run, which is exactly why fixed questions and repeated tests matter.

</details>

<details markdown="1">
<summary>Optional: the cloud version, a real model with Anthropic</summary>

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
python starter_anthropic.py --live
```

On Windows PowerShell, use:

```powershell
$env:ANTHROPIC_API_KEY = "sk-ant-..."
python starter_anthropic.py --live
```

If you installed Python with `uv`, skip the `pip` line and replace each `python` with `uv run --python 3.12 --with-requirements requirements.txt python`.

The default model is `claude-haiku-4-5`. One short prompt call is estimated below `$0.001`; 12 calls are estimated below `$0.01`. Actual cost depends on token count and current official pricing. Set a `$0.05` total cap for your first run; see [Anthropic's official pricing](https://platform.claude.com/docs/en/about-claude/pricing).

</details>

<details markdown="1">
<summary>How does scoring work? What should I check if something goes wrong?</summary>

| Part | Plain-language explanation |
|---|---|
| `CASES` | Six fixed messages, each with its expected label |
| `build_prompt()` | The original and improved versions differ by three examples only |
| `evaluate()` | One point for each correct answer |
| `--live` | Replaces built-in answers with real model answers |

Common snags:

- An answer such as `billing, because...` is marked wrong because the output rule requires one label only.
- If Ollama cannot connect, make sure `ollama serve` is still running.
- For an Anthropic authentication error, check the environment variable; do not put the key in code or commit it.
- Before you try another change, record the score and which messages the prompt misclassified.

> 📚 **Want more practice?** You can start with [Anthropic's Prompt Engineering Overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) to define success before you edit a prompt. The [OpenAI Evals guide](https://developers.openai.com/api/docs/guides/evals) covers scoring. For batch tests, you can try [promptfoo](https://github.com/promptfoo/promptfoo). You’ll find more resources in [Stage 2 Curated Projects](../../../stages/02-prompt-engineering.en.md#-curated-projects).

</details>
