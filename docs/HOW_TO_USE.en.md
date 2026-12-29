> [繁體中文](./HOW_TO_USE.md) | [简体中文](./HOW_TO_USE.zh-Hans.md) | **English**

<a id="how-to-use-this-curriculum--change-one-thing-at-a-time"></a>

# How to use this roadmap

If you’re new to AI agents, you might start with something familiar, like planning dinner with friends or checking what you need to buy.

<a id="where-should-i-start"></a>

## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> Where should I start?

| Start | What would you like to try? |
| :---: | --- |
| [<img class="course-symbol" src="../resources/ui/course/setup.webp" width="28" height="28" align="absmiddle" alt=""><br>Stage&nbsp;0](../stages/00-foundations.en.md) | **Stages 0–3** How does an AI agent check a meal expense? |
| [<img class="course-symbol" src="../resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""><br>A1](../branches/for-everyday-users.en.md#reminder-practice) | **Track A** Find two questions in a client email on your phone. |
| [<img class="course-symbol" src="../resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""><br>B1](../tracks/cli/A1-cli-intro.en.md) | **Track B** Codex or Antigravity can change one line in the shopping list instructions and undo the edit. |
| [<img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""><br>C1](../stages/03-tool-use-and-hello-agent.en.md) | **Track C** When you build an agent, how does your program pass a tool’s result back to the model? |

If you already use ChatGPT or Meta Muse, you can try the next example on your phone.

<a id="whats-for-dinner"></a>

## <img class="course-symbol" src="../resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> What's for dinner?

Here’s a question you could ask your assistant before you go shopping.

```text
I’m making scrambled
eggs with tomatoes.
I only have eggs.
What should I buy?
List seasonings
separately, please.
```

Are tomatoes on the list? What would you buy if you only had tomatoes instead?

With a different dish, you’d still compare the recipe with what you have at home to see what’s missing. Once you write that method down for your assistant to reuse, you have a simple **Skill**. You can see this in [Stage 3](../stages/tools-and-skills.en.md#step-card).

<a id="what-if-a-passage-is-hard-to-follow"></a>

## <img class="course-symbol" src="../resources/ui/course/prompt.webp" width="28" height="28" align="absmiddle" alt=""> What if a passage is hard to follow?

You can paste a passage you’re struggling with into the chat along with this question. Only public or fictional material belongs in this exercise.

```text
I’m new to AI agents.
When would I use this
in everyday life?
Could you show me an
example and give me
one question to try?
Can I try first?
If I need a hint,
I’ll ask for one.
```

Want more practice? [Practice with AI](../resources/study-plan.en.md) takes 10 minutes for one step or 20 for two. You can save your place on the [progress checklist](../PROGRESS.en.md).

<a id="how-can-i-tell-if-ive-got-it"></a>

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" align="absmiddle" alt=""> How can I tell if I’ve got it?

Imagine you’re going camping this weekend. A friend is bringing a tent, but your assistant has put one on your shopping list. What would you ask it to check?

If you thought of finding out what everyone is bringing and comparing that with the camping checklist, you’ve just used the dinner idea in a new setting.

<a id="optional-practice-for-track-c"></a>

## <img class="course-symbol" src="../resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> Optional practice for Track C

In C1, you’ll build a tool that returns a fixed temperature. This page uses a different exercise from C1. The assistant looks up sample populations for Taipei and New York, then divides one by the other.

### Meet `starter.py`

You can run `starter.py` as it is. If you need the files, you can download them from [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh) under **Code → Download ZIP** and unzip them on your computer.

You can open a terminal in the project’s root folder (the top folder). If you don’t have Python yet, you can [install uv and Python 3.12](../resources/setup-guide.en.md#install-python) and then [create and activate a virtual environment](../resources/setup-guide.en.md#stage-3).

```powershell
cd examples/stage-3/03-react-from-scratch
pip install -r requirements.txt
python test.py
```

The offline tests work without a model. If you’d like to see how the model responds, you can open [Ollama](https://ollama.com/) and run these two commands. The first download is about 1.9 GB. There’s no API fee for a local run.

```powershell
ollama pull qwen2.5:3b
python starter.py
```

The [exercise README](../examples/stage-3/03-react-from-scratch/README.en.md) also describes the cloud version and its costs. Some exercises include a separate `test_anthropic.py`.

<a id="six-steps-to-learn"></a>
### Change one line and see what happens

1. Once the assistant has both population figures, it divides Taipei’s by New York’s. How do you know its calculator works? Take a look at `test_calculator_basic` in `test.py`.
2. You can run `python test.py` before changing the code. If all the tests pass, the last line will say `all pass`.
3. This time you could change just one number, replacing `2 + 3` with `2 + 4` while leaving the expected answer at `5`.
4. Which line do you think will fail?
5. Once you save the file and rerun the tests, does the error point to the line you expected?
6. What happens if you restore `2 + 3` and rerun the tests? Can you explain why the test failed before?

### What can you change?

You could try looking up a city the tool has no data for, or lower the limit on how many times the assistant can try (`max_iter`). Changing one thing at a time makes it easier to tell what happened.

<a id="ask-yourself-three-questions-after-each-exercise"></a>
### Look back at what the assistant did

The program puts the population figures in the conversation history (`messages`) so the model can see them. If the lookup keeps failing, when will the program stop? Even if the tests pass, where would you check which year those figures came from?

### How the chapters connect

In [C1](../stages/03-tool-use-and-hello-agent.en.md), the assistant uses a tool and decides what to do next based on the result. That’s the **agent loop**. In [C2](../stages/06-memory-rag.en.md), you’ll help it look through documents before answering and remember preferences you agree to save.

If a lookup fails, should the agent try again or ask you for help? [C3 (Workflow Graphs and Agent Frameworks)](../stages/04-agent-frameworks.en.md) shows how to draw the different paths and connect them with a framework. Next, you can learn how to [set limits on what the assistant can do](../stages/harness-and-loop.en.md) and [look for unnecessary steps](../stages/review-and-trim.en.md). In [C4](../stages/07-multi-agent-production.en.md), you’ll check the result and practice resuming an interrupted task.

<details markdown="1">
<summary><img class="course-symbol" src="../resources/ui/course/goal.webp" width="28" height="28" align="absmiddle" alt=""> Plan your practice time</summary>

You can go at your own pace. If you only have time to run the original tests today, jot down which line you’d like to change next time.

</details>

<a id="if-you-get-stuck"></a>
<a id="-if-you-get-stuck"></a>
<a id="unclear-answer-or-a-program-that-wont-run"></a>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> Unclear answer or a program that won’t run?

If an answer is hard to follow, you could ask which sentence the assistant relied on. That gives you a place to check in the original text.

If the program won’t run, the first error in the terminal is a good place to start. It may explain the messages that follow.

1. You can see what changed with `git diff`. If you downloaded a ZIP, you can compare your file with the original. Does the test pass again if you undo your last edit?
2. The exercise README lists the success criteria, common problems and test names. Did your assistant give a temperature for Taipei without checking the weather? The [tool calling tutor for Claude Code](../examples/stage-5/tool-calling-tutor/README.en.md) can help you find out why.
3. If that doesn’t help, you can open an issue on GitHub. The command, error message, software versions and the lines you changed help others figure out what happened. Never post API keys or private data.

<a id="for-maintainers"></a>

<details markdown="1">
<summary>For maintainers</summary>

The visible start of every exercise needs a first action that readers can copy, a success check and "change only one thing". Don't ask readers to create a blank file, rename the finished example to hide it, or rewrite the whole solution. If a fill-in version is added later, it must be an extra option. Keep the runnable starter and the offline tests.

</details>
