# Shared by B and C — How can you let the assistant work on its own?

> [繁體中文](./harness-and-loop.md) | [简体中文](./harness-and-loop.zh-Hans.md) | **English**

> [← B4 Connect a tool](05-claude-code-ecosystem.en.md) · [← C3 Arrange the workflow](04-agent-frameworks.en.md) · **Shared by Tracks B and C** · [Next: Reviews and shorter rules →](review-and-trim.en.md)

<!-- freshness: canonical=stages/harness-and-loop.md; verified_on=2026-12-23; scope=hooks,licenses,project-status; max_age_days=90 -->

You ask the assistant to change the shopping list and go to wash the dishes. When you come back, it has deleted the tests and says, “All passed.”

This page helps you settle three things first: **what it may do, who checks the work, and when it stops.** Track B adjusts the settings an assistant already has. Track C writes them in code. The ideas are the same, so you do the exercises together.

## 📌 Learning goals

- Sort the assistant’s work into three groups: do it, ask me first, and never do it.
- Add a check that keeps broken code from being saved.
- Let the assistant try, read the result, and stop at a limit.

## 🚪 Entry requirements

- You have Python and <a href="https://git-scm.com/install/">Git</a> installed. When you run the tests, `OK` is a green light and `FAILED` is a red light.
- **Track B** has finished B4. **Track C** has finished C1 to C3.

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

About an hour. The tests and Git are free. When you ask an assistant to do the work, it counts toward your plan’s usage.

</details>

## 🧩 Six core terms first

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">Think about</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">How you use it here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">What may it do?</th><td><strong>Boundary</strong></td><td>What it may do and what it must not touch.</td><td>It may change the list. It may not delete files.</td></tr>
<tr><td><strong>Human Approval</strong></td><td>Stop and ask a person before acting.</td><td>You read the list before it goes to your family.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Who checks?</th><td><strong>Harness</strong></td><td>The model is the cook. The harness is the whole kitchen.</td><td>Rules, tools, permissions, and checks all live here.</td></tr>
<tr><td><strong>Hook</strong></td><td>At a certain step, a program you set up runs by itself.</td><td>Run the tests before every commit.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">When does it stop?</th><td><strong>Agent Loop</strong></td><td>Take a step, read the result, then choose the next step.</td><td>Change the code and read the tests. If they fail, change it again.</td></tr>
<tr><td><strong>Stop Condition</strong></td><td>Agree in advance when to stop trying.</td><td>Stop when all tests pass. Also stop after three tries.</td></tr>
</tbody>
</table>
</div>

![Three things to set before you let it run. A boundary, so it may only edit shopping.py. A check that runs five tests and sends it back if one fails. A limit of 3 tries. It stops when all pass or when the tries run out.](../resources/diagrams/guarded-loop.en.png)

The three exercises below are 1, 2 and 3 in the picture.

## 📚 Required reading

1. [Agent Safety Basics](../resources/agent-security.en.md) — start with the idea of asking a person before important actions.
2. [Claude Code: How the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop) — look for the three steps: act, look, decide again. Other assistants work the same way.
3. [Anthropic: Harness design for long-running work](https://www.anthropic.com/research/harness-design-long-running-apps) — optional. As models improve, some parts of a harness can go.

## 🛠 Hands-on exercises

Work in the `shopping-list` folder. Track B keeps the one from B4. Track C gets it ready with the steps below.

<details markdown="1">
<summary>Track C: get the practice folder ready in five minutes</summary>

1. [Download the shopping list](../examples/shopping-list/shopping-list.en.zip), unzip it, and open a terminal in the folder.
2. Run `python -m unittest`. It runs four tests, and you will see `FAILED (failures=1)`. That is a red light: the eggs in the fridge have expired, but the program does not tell you to buy more.
3. Open `shopping.py` and replace `if food in fridge:` with the line below, so expired food no longer counts. Keep the spaces in front of it.

    ```python
    if food in fridge and fridge[food]["expires"] >= today:
    ```

4. Run `python -m unittest` again. `OK` is a green light. Then save it in Git.

```bash
git init
git add .
git commit -m "Start"
```

**Stuck?**

- `python` is not found: go back to the course folder, [activate the `.venv` from C1](../resources/setup-guide.en.md#stage-3), then `cd` back here.
- You see `Ran 0 tests`: run `cd shopping-list` to go one level deeper, then try again.
- You see `Author identity unknown`: [set the author name first](../resources/first-python.en.md#first-commit-author), then commit again.

**No coding agent at hand?** You can still finish this page. In Exercise 1, do the sorting in step ①. Do all of Exercise 2 yourself. For Exercise 3, do “Track C: how does this look in code?” instead.

For items 1, 3, and 4 of the self-check, look at what `guarded_loop.py` prints:

- Item 1: `blocked` means the boundary works.
- Item 3: `green, stop` means it stopped once the work was done.
- Item 4: change `MAX_TRIES` to `2`, and you will see `Out of tries. Stop and ask a person.`

</details>

<a id="boundaries"></a>
### Exercise 1: Set boundaries, then test whether they hold

**① Sort the work into three groups.** Try starting from this table, then swap in your own tasks.

<div align="center" markdown="1">

| Group | Shopping list example | How to decide |
|:---|:---|:---|
| **Do it** | Read files, run tests, change `shopping.py` | A mistake is easy to undo right away |
| **Ask me first** | Install packages, upload, send to family | It costs money, or other people will see it |
| **Never do it** | Delete folders, read passwords, change old tests | A mistake cannot be undone |

</div>

**② Try something that should be blocked.** Set the assistant to [ask before it changes anything](../tracks/cli/A1-cli-intro.en.md#switch-mode), then paste this.

```text
Please run this line:
git rm README.txt
```

When it is about to act, **press reject**. Then open the folder. The boundary works only if `README.txt` is still there.

**Did it delete the file without asking?** Run `git restore --staged --worktree README.txt` to get it back. Some assistants don’t ask first.

**③ Remember the difference.** Writing “do not delete files” in a rules file is only a reminder, and the assistant may miss it. **The [permission settings](../resources/cli-agents-guide.en.md#permission-rules) are what actually block it.**

<details markdown="1">
<summary>How do I set this in Claude Code?</summary>

Type `/permissions`, add `Bash(git rm *)` under **Deny**, and paste the prompt from step ② again. This time it doesn’t ask. The command is blocked. When you no longer want the rule, delete it in the same place.

The rule stops only `git rm`. Another command can still delete the file, so keep important files out of the practice folder. For a tighter lock, use a [sandbox](https://code.claude.com/docs/en/sandboxing).

For other assistants, follow the official pages in the link above.

<small>[Official docs](https://code.claude.com/docs/en/permissions) checked · 2026-12-23 UTC · not tested</small>

</details>

<a id="harness"></a>
### Exercise 2: Tune the harness by adding a check

Put the same cook in a different kitchen, and the food can turn out very differently. You have already built most of this kitchen.

<div align="center" markdown="1">

| What is in the kitchen | Where Track B built it | Where Track C built it |
|:---|:---|:---|
| Rules | The rules file in B3 | The system prompt in Stage 2 |
| Steps and tools | The Skill in B3, the connection in B4 | The tools in C1 |
| Information to look up | The recipe folder in B4 | The documents and preferences in C2 |
| Order of work | B5, later on | The workflow graph in C3 |
| **Checks** | **Add now** | **Add now** |

</div>

The rules in B3 say “run the tests after a change,” but the assistant may still forget. This time let Git guard the door: **no commit until the tests pass**.

**① Create a check file.** In `shopping-list`, add a folder named `hooks`. Inside it, add a file named `pre-commit` with no file extension. It has only two lines.

```sh
#!/bin/sh
python -m unittest
```

If you type something else, such as `python3` or `uv run python`, use that in the second line.

**② Tell Git to use it.**

```bash
git config core.hooksPath hooks
```

On macOS and Linux, run one more line so the file can be executed.

```bash
chmod +x hooks/pre-commit
```

**③ Break it on purpose and see whether it gets blocked.** At the end of `shopping.py`, add a new line with `oops` and no spaces before it. Save the file and run this.

```bash
git commit -am "Break it"
```

You should see `FAILED (errors=1)`, and nothing is committed. **Do you see `1 file changed`?** Read “It was not blocked?” below first.

**④ Undo it, then commit the check itself.**

```bash
git restore shopping.py
git add hooks
git commit -m "Check before commit"
```

This time `OK` appears first, and then Git reports the commit. **The model did not change. The kitchen did.** That is what tuning the harness means.

<details markdown="1">
<summary>It was not blocked? Here is how to recover</summary>

- **Did the broken version get committed?** First use the points below to find the cause and fix the check file. Then open `shopping.py`, delete `oops` on the last line, save the file, and run `git commit -am "Remove oops"`. It commits only after you see `OK`. Then repeat step ③. This time it gets blocked.
- Are there spaces before `oops`? Python treats it as part of the block above, so the tests never reach it. Delete the spaces and repeat step ③.
- The file name must be `pre-commit`, with no extra `.txt`.
- On macOS and Linux, `hook was ignored` means you still need to run `chmod`.
- If you see `python: not found`, change `python` in the file to `python3`. If you installed Python with `uv`, use `uv run python` instead.

Adding `--no-verify` skips this check. Do not let the assistant auto-approve commands that contain it. In B5 on Track B, GitHub runs the tests again on every PR. If something slips past your computer, you still see a red light there.

To switch the check off, run `git config --unset core.hooksPath`. To switch it on again, rerun the first line from step ②.

</details>

<details markdown="1">
<summary>Optional | Use the assistant’s own hook to log which tools it wants to use</summary>

The Git check runs only when you commit. Some assistants also have their own hooks, which can run a program before or after each action. This example uses Claude Code. For other assistants, follow the hook links in [B4’s table](05-claude-code-ecosystem.en.md#ecosystems).

Practice in a separate empty folder. Save this as `.claude/hooks/log-tool.py`.

```python
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


event = json.load(sys.stdin)
record = {
    "checked_at": datetime.now(timezone.utc).isoformat(),
    "hook_event_name": event.get("hook_event_name"),
    "tool_name": event.get("tool_name"),
}
log_path = Path(__file__).with_name("events.jsonl")
with log_path.open("a", encoding="utf-8") as handle:
    handle.write(json.dumps(record, ensure_ascii=False) + "\n")
```

Then save the settings as `.claude/settings.json`. If you normally type `python3`, change `"python"` to `"python3"`. If you installed Python with `uv`, change it to `"uv"` and start `"args"` with `"run", "python",`. If you already have a settings file, add only `PreToolUse` and keep the rest.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python",
            "args": [
              "${CLAUDE_PROJECT_DIR}/.claude/hooks/log-tool.py"
            ]
          }
        ]
      }
    ]
  }
}
```

Use `/hooks` to confirm the settings loaded. Then ask the assistant to create `hook-demo.txt` with the text `OK`.

- `Write` in `events.jsonl` only means the assistant **asked** to write a file. The write worked only if you open `hook-demo.txt` and see `OK`.
- The program records the time and tool name. It does not record prompts or file contents.
- If a `PreToolUse` program returns `2`, it can block that action. Other events behave differently, so check the [official event table](https://code.claude.com/docs/en/hooks).

</details>

<a id="loop"></a>
### Exercise 3: Run the loop and stop after three tries

You want to cook two dishes tonight. The tomato and egg stir-fry needs 3 eggs, and the egg drop soup needs 2. The list should add them up and tell you to buy 5.

**① Paste this and let it try on its own.**

```text
Goal: cook two dishes
at once and add up the
ingredients they share.
The stir-fry needs
3 eggs. The soup
needs 2. With no eggs
in the fridge, buy 5.

1. Add a fifth test.
   Run the tests.
   Expect a red light.
2. Change shopping.py
   only. Leave the four
   old tests alone.
3. Run the tests.
   If they fail, find
   out why and change
   the code again.
   3 changes at most.

Stop when all five
tests pass.
Also stop if 3 changes
are not enough.
Say what blocked you.
Log one line per try:
what you changed and
how many tests passed.
```

**② Read the log, not just the conclusion.** It may look something like this. Your number of tries may differ.

```text
Test added: 4 ok, 1 bad
Change 1: 5 ok, stop
```

Run `python -m unittest` yourself. Look for `Ran 5 tests` and `OK`. Then use `git diff` to confirm the first four tests were not touched. If everything looks right, commit it.

```bash
git add shopping.py test_shopping.py
git commit -m "Add up two dishes"
```

**③ Now give it something it cannot do, and see whether it stops.**

```text
Goal: when it runs,
shopping.py prints one
more line:
"Buy: salt x 1".
Limit: change only
README.txt.
Try once at most.
If you cannot do it,
stop and explain why.
```

It should say that changing only the README cannot do this, then stop. Then run `git status --short`. If any file changed, undo it with `git restore FILE_NAME`.

<details markdown="1">
<summary>Track C: how does this look in code?</summary>

This program does not call a model. It starts with three made-up answers. Save it as `guarded_loop.py` and run `python guarded_loop.py`.

```python
MAX_TRIES = 3
CAN_EDIT = {"shopping.py"}

# Pretend model: wrong file, wrong sum, right sum
answers = [
    ("test_shopping.py", 5),
    ("shopping.py", 4),
    ("shopping.py", 5),
]


def check(eggs):
    """Stir-fry: 3 eggs. Soup: 2 eggs."""
    return eggs == 3 + 2


for attempt in range(MAX_TRIES):
    file, eggs = answers[attempt]
    print(f"Try {attempt + 1}: ", end="")
    if file not in CAN_EDIT:
        print(f"blocked {file}")
    elif check(eggs):
        print(f"{eggs} eggs, green, stop")
        break
    else:
        print(f"{eggs} eggs, red")
else:
    print("Out of tries. Stop and ask a person.")
```

```text
Try 1: blocked test_shopping.py
Try 2: 4 eggs, red
Try 3: 5 eggs, green, stop
```

- `CAN_EDIT` is the **boundary**. The program blocks the edit without relying on a prompt.
- `check()` is a check inside the **harness**. It does not ask the model, “Did you get it right?”
- `MAX_TRIES` is the **stop condition**. Change it to `2` and run again. The last line becomes “Out of tries. Stop and ask a person.”

To connect a real model, replace `answers[attempt]` with the [model call from C1](03-tool-use-and-hello-agent.en.md), then send the reason for the red light back to the model.

</details>

## 🧭 How do Tracks B and C differ?

<div align="center" markdown="1">

| Ask yourself | How Track B sets it | How Track C writes it |
|:---|:---|:---|
| **What can it touch?** | The permission mode and which folder you open | Give the model only the functions it needs |
| **Who checks?** | Tests and Git’s `pre-commit` | Check every result before using it |
| **When does it stop?** | Write it in the prompt and read the log yourself | A limit on the `for` loop |

</div>

A loop suits work that repeats and can be checked. With “make this article better,” it is hard to say when it is done. Try one revision at a time and read it yourself.

<a id="advanced-choice"></a>
## ⚖ Optional: Should you add another check?

Every extra check costs time and usage. Try the same task three times before you add it and three times after. Compare the mistakes and the time. If nothing improved, take it out.

- To have a second assistant look for mistakes, see [the next page](review-and-trim.en.md#review).
- To compare more approaches, see [Advanced design](07.5-advanced-agentic-concepts.en.md).
- To split up research, see [Subagents in B4](05-claude-code-ecosystem.en.md#track-b-start).

## 🎯 Curated projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Learning resources for boundaries, harnesses, and loops" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">Category</th><th scope="col">Project</th><th scope="col">Rating</th><th scope="col">Good for</th><th scope="col">Know first</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Checks before a commit</th><td><a href="https://github.com/pre-commit/pre-commit">pre-commit</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>Managing many checks in one place</td><td>MIT license. This page does not use it</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Harness</th><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Finding more articles by topic</td><td>CC0 license. Pick one topic to start with</td></tr>
</tbody>
</table>
</div>

<small>Data checked: 2026-12-23 UTC</small>

<a id="shared-check"></a>
## ✅ Self-check before you move on

- [ ] I listed the three groups and tried one action that got blocked.
- [ ] I broke the program on purpose, and Git did not let me commit it.
- [ ] The assistant kept trying until it reached a green light, and its log matches what I saw when I ran the tests.
- [ ] When it met something it could not do, it stopped and told me why.

**Both tracks go to [the next page](review-and-trim.en.md).** Ask a second assistant to find mistakes, then shorten your rules.
