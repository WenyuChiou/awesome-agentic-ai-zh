> [繁體中文](./HOW_TO_USE.md) | [简体中文](./HOW_TO_USE.zh-Hans.md) | **English**

# How to use this curriculum — Change one thing at a time

**New here?** Check a meal claim in [Stage 0](../stages/00-foundations.en.md), then see how the assistant follows your instructions. For a quick phone exercise, draft a dinner reminder in [A1](../branches/for-everyday-users.en.md#reminder-practice).

**Want to try the code?** Run the example below, change one thing, then run the tests to see what changed.

## Meet `starter.py`

Each exercise folder has a **`starter.py`** that runs as it is. See what it does first. Then try changing one input.

No project files yet? Open [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh), choose **Code → Download ZIP** and unzip the file.

Here is an exercise from C1. Open a terminal in the top folder of the project. No Python yet? First [install uv and Python 3.12](../resources/setup-guide.en.md#install-python). If you installed Python with `uv`, then [create and activate the virtual environment](../resources/setup-guide.en.md#stage-3).

Then go into the exercise folder:

```powershell
cd examples/stage-3/03-react-from-scratch
```

Follow [the exercise README](../examples/stage-3/03-react-from-scratch/README.en.md) to install what it needs. Run the offline tests on the first line. They need no model. To see how a model answers, open Ollama (get it from [ollama.com](https://ollama.com/) if you do not have it) and run the next two lines. The model is about 1.9 GB, so the first download takes a while:

```powershell
python test.py
ollama pull qwen2.5:3b
python starter.py
```

Some exercises also have `test_anthropic.py` or other offline tests. Run the original version first, as that README explains. Then you can compare the results before and after your change.

## Six steps to learn

1. **See the result**: Read what you will get and how to tell it worked in the README.
2. **Run it**: Copy the first commands and let the original tests pass.
3. **Pick one small change**: Change only one input, rule, tool or stop condition.
4. **Guess first**: Write one sentence about what you think will happen.
5. **Run the tests again**: See if the result matches your guess. If not, read the error message.
6. **Say why**: Explain in your own words why that line changed the result.

You can repeat these steps as often as you like. Change one thing at a time, like swapping one block in a tower. If it falls, you know which block did it.

## What can you change?

Start with the smallest change you can undo:

- Replace a test input with an empty string, a very long text or an unknown value.
- Add one tool parameter, then add a test that fails.
- Lower `max_iter` and see how the Agent Loop stops.
- Take out one field for now and see what the schema check reports.
- Change one prompt rule, then compare the results before and after with the same cases.

Don't switch the model, edit the prompt, add a tool and change the tests all at once. When four things move together, it is hard to tell which one caused a failure.

## Ask yourself three questions after each exercise

1. **Why is it written this way?** After checking the weather, why put the temperature back into the conversation (`messages`)?
2. **What happens without this step?** With no limit on the number of tries (`max_iter`), will the assistant keep trying when it can't find the temperature?
3. **What else would you check before real use?** For example, does the program stop and wait for your OK before it sends the weather notice?

Tests only check the conditions you wrote down. Pick one exercise and try to answer these three questions. See which step you still want to understand.

## How the chapters connect

- **C1** lets the program check a request before it calls a tool. The model sees the result and picks the next step. That is the **Agent Loop**.
- **C2** lets the assistant look things up before it answers (**RAG**). It can also remember preferences you agreed to save (**Memory**).
- **C3 (Workflow Graph / Agent Framework)** first draws which step each case should take, then connects the steps with a framework.
- **C4** checks what the assistant did inside its **Harness** and scores the results (**Eval**). Then you practice carrying on after a run stops halfway.
- **B3** turns steps you repeat into a **Skill**, so the assistant can follow them next time.

You don't need every exercise to be perfect before you move on. If the first key term in the next chapter makes no sense, go back and redo one exercise from the chapter before.

<details markdown="1">
<summary>⏱️ Plan your practice time</summary>

Don't judge your progress by a fixed number of hours. Set aside one quiet hour and finish one round: run → small change → test → explain. If an exercise is too big, do only the first success check and carry on next time.

Short on time? Finish one exercise in each chapter. For the others, just read the results and success checks. One finished exercise usually helps more than rushing through five.

</details>

## If you get stuck

Work through this list in order:

1. Find the first error in the terminal. The messages after it may all come from that one.
2. Use `git diff` to see what you just changed. If you downloaded the ZIP, compare your file with the original. Undo only your last change, then run the tests again.
3. Read the success checks and common problems in the README, and the names of that exercise's tests.
4. If the assistant picks the wrong tool, see `examples/stage-5/tool-calling-tutor/`.
5. Still can't find the reason? Open an issue on GitHub. Include the command, the error message, your versions and the lines you changed. Don't paste API keys or private data.

When you change only one place at a time, a new result tells you where to look.

<a id="for-maintainers"></a>

<details markdown="1">
<summary>For maintainers</summary>

The visible start of every exercise needs a first action that readers can copy, a success check and "change only one thing". Don't ask readers to create a blank file, rename the finished example to hide it, or rewrite the whole solution. If a fill-in version is added later, it must be an extra option. Keep the runnable starter and the offline tests.

</details>
