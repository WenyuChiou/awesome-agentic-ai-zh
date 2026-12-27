> [繁體中文](./HOW_TO_USE.md) | [简体中文](./HOW_TO_USE.zh-Hans.md) | **English**

# How to use this roadmap

New to AI agents? Start with something familiar, like planning dinner with friends or checking what you need to buy.

## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> Where should I start?

| Start | What would you like to try? |
| :---: | --- |
| [<img class="course-symbol" src="../resources/ui/course/setup.webp" width="28" height="28" align="absmiddle" alt=""><br>Stage&nbsp;0](../stages/00-foundations.en.md) | **Stages 0–3** See how an AI agent works by checking a meal expense. |
| [<img class="course-symbol" src="../resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""><br>A1](../branches/for-everyday-users.en.md#reminder-practice) | **Track A** Ask a personal assistant on your phone to write a dinner reminder. |
| [<img class="course-symbol" src="../resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""><br>B1](../tracks/cli/A1-cli-intro.en.md) | **Track B** Have Codex or Antigravity change one line in the shopping list instructions, then undo it. |
| [<img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""><br>C1](../stages/03-tool-use-and-hello-agent.en.md) | **Track C** Build your own agent and see how a program passes a tool result back to the model. |

Already use ChatGPT or Meta Muse? Try this on your phone.

## <img class="course-symbol" src="../resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> What's for dinner?

Before you go shopping, try asking your assistant this.

```text
I’m making scrambled
eggs with tomatoes.
I only have eggs.
What should I buy?
List seasonings
separately, please.
```

Are tomatoes on the list? What would you buy if you only had tomatoes instead?

The same steps work for any dish. Check the recipe, see what you have and list what’s missing. Write those steps down for your assistant to reuse and you have a simple **Skill**. [Try it in Stage 3](../stages/tools-and-skills.en.md#step-card).

## <img class="course-symbol" src="../resources/ui/course/prompt.webp" width="28" height="28" align="absmiddle" alt=""> What if a passage is hard to follow?

Try pasting the passage into the chat with this request. Use only public or fictional material.

```text
I’m new to AI agents.
Can you explain this
with an everyday
example and tell me
when I’d use it?
Give me one question.
Wait for my answer
before giving a hint.
```

Try [Practice with AI](../resources/study-plan.en.md) for 10 minutes, or take 20 to do two steps. Mark your place on the [progress checklist](../PROGRESS.en.md).

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" align="absmiddle" alt=""> How can I tell if I’ve got it?

Try a different situation. You’re going camping. A friend is bringing a tent, but the assistant has put a tent on your shopping list. What would you ask it to check?

If you thought of finding out what everyone is bringing and comparing that with the camping checklist, you’ve just used the dinner idea in a new setting.

## <img class="course-symbol" src="../resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> Optional practice for Track C

Ready to write your own agent? The C1 example looks up the populations of Taipei and New York and calculates their ratio. The numbers are built into the exercise. They aren’t current statistics.

### Meet `starter.py`

You can run `starter.py` as it is. To get the files, visit [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh), choose **Code → Download ZIP**, and unzip the download.

Open a terminal in the top folder of the project. If you need Python, [install uv and Python 3.12](../resources/setup-guide.en.md#install-python), then [create and activate a virtual environment](../resources/setup-guide.en.md#stage-3).

```powershell
cd examples/stage-3/03-react-from-scratch
pip install -r requirements.txt
python test.py
```

The offline tests work without a model. To see a model answer, open [Ollama](https://ollama.com/) and run these two commands. The first download is about 1.9 GB. There’s no API fee for a local run.

```powershell
ollama pull qwen2.5:3b
python starter.py
```

The [exercise README](../examples/stage-3/03-react-from-scratch/README.en.md) also describes the cloud version and its costs. Some exercises include a separate `test_anthropic.py`.

<a id="six-steps-to-learn"></a>
### Change one line and see what happens

1. Find `test_calculator_basic` in `test.py`. It checks the calculator’s answers.
2. Run `python test.py` to check that the original tests pass.
3. Change just one number. Replace `2 + 3` with `2 + 4` but leave the expected answer at `5`.
4. Which line do you think will fail?
5. Save the file and run the tests again. Which line does the error point to?
6. Restore `2 + 3` and rerun the tests. Can you explain why the test failed before?

### What can you change?

You could try looking up a city the tool has no data for, or lower the limit on how many times the assistant can try (`max_iter`). Changing one thing at a time makes it easier to tell what happened.

<a id="ask-yourself-three-questions-after-each-exercise"></a>
### Look back at what the assistant did

The program puts the population figures in the conversation history (`messages`) so the model can see them. If the lookup keeps failing, when will the program stop? Even if the tests pass, where would you check which year those figures came from?

### How the chapters connect

In [C1](../stages/03-tool-use-and-hello-agent.en.md), the assistant uses a tool and decides what to do next based on the result. That’s the **agent loop**. In [C2](../stages/06-memory-rag.en.md), you’ll help it look through documents before answering and remember preferences you agree to save.

If a lookup fails, should the agent try again or ask you for help? [C3 (Workflow Graphs and Agent Frameworks)](../stages/04-agent-frameworks.en.md) shows how to draw the different paths and connect them with a framework. Next, [set limits on what the assistant can do](../stages/harness-and-loop.en.md) and [look for unnecessary steps](../stages/review-and-trim.en.md). In [C4](../stages/07-multi-agent-production.en.md), check the result and practice resuming an interrupted task.

<details markdown="1">
<summary><img class="course-symbol" src="../resources/ui/course/goal.webp" width="28" height="28" align="absmiddle" alt=""> Plan your practice time</summary>

You can go at your own pace. If you only have time to run the original tests today, jot down which line you’d like to change next time.

</details>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> If you get stuck

If an answer is hard to follow, ask the assistant which sentence it relied on and compare it with the original.

If the program won’t run, look at the first error in the terminal. It may explain the messages that follow.

1. Use `git diff` to see what changed. If you downloaded the ZIP, compare your file with the original. Undo the last change and rerun the tests.
2. Check the success criteria, common problems and test names in the exercise README. If the assistant picks the wrong tool, try `examples/stage-5/tool-calling-tutor/`.
3. Still stuck? You can open an issue on GitHub. Include the command, error, software versions and the lines you changed. Never post API keys or private data.

<a id="for-maintainers"></a>

<details markdown="1">
<summary>For maintainers</summary>

The visible start of every exercise needs a first action that readers can copy, a success check and "change only one thing". Don't ask readers to create a blank file, rename the finished example to hide it, or rewrite the whole solution. If a fill-in version is added later, it must be an extra option. Keep the runnable starter and the offline tests.

</details>
