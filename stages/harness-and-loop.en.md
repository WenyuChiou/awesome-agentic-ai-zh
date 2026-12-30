# Shared by B and C — How can you let the assistant work on its own?

> [繁體中文](./harness-and-loop.md) | [简体中文](./harness-and-loop.zh-Hans.md) | **English**

> [← B4 Build a workflow](../tracks/cli/code-and-test.en.md) · [← C3 Arrange a workflow](04-agent-frameworks.en.md) · **Shared by Tracks B and C** · [Next page: find mistakes, trim the rules →](review-and-trim.en.md)

<!-- freshness: canonical=stages/harness-and-loop.md; verified_on=2026-12-23; scope=hooks,licenses,project-status; max_age_days=90 -->

Your workflow runs now, but when it finishes you still have to check the result. If something is wrong, you ask for a fix, then check again.

On this page you’ll do three things: set what it may change, let the computer check the result, and let it fix its own work when a check fails. It gets three tries at most.

## 📌 Learning goals

- Sort out what it can do alone, what it has to ask about, and what it must never do.
- Add an automatic check that uses the same standard every time.
- Let the assistant read the result and try again, and agree on when it stops.

<a id="-entry-conditions"></a>
## 🚪 Entry requirements

- **Coming from Track B?** Finish [B4](../tracks/cli/code-and-test.en.md) first, so you have a draft message.
- **Coming from Track C?** Finish C1 to C3. The example below is a dinner message, and you don’t need to read Track B first.

On either track, [download the dinner practice kit](../examples/dinner/dinner.en.zip), unzip it, copy its `loop` folder to your desktop and open only that copy in your assistant. The message inside has three mistakes on purpose. Later, the assistant will fix them itself.

The check needs Python. Ask the assistant, “Does this computer have Python?” If not, [install it](https://www.python.org/downloads/) and restart the assistant.

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

About 40 minutes. The check is free and needs no extra packages. What you ask the assistant to do counts toward your plan’s usage.

</details>

## 🧩 Six core terms first

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>Think about</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">Here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Set limits</th><td><strong>Boundary</strong></td><td>What it can do, and what it must not touch.</td><td>It may edit the message, but not your friends’ replies.</td></tr>
<tr><td><strong>Human approval</strong></td><td>It stops and asks a person first.</td><td>You see the message before it goes to your friends.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Add checks</th><td><strong>Harness</strong></td><td>The rules, tools, workflow and checks together.</td><td>This page adds the checks.</td></tr>
<tr><td><strong>Hook</strong></td><td>When the work reaches a certain step, a program you chose runs automatically.</td><td>Every edit gets checked.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Try again</th><td><strong>Agent loop</strong></td><td>Do one step, look at the result, then decide the next step.</td><td>If a check fails, change it again.</td></tr>
<tr><td><strong>Stop condition</strong></td><td>Agree in advance when to stop trying.</td><td>When everything passes, or after three edits.</td></tr>
</tbody>
</table>
</div>

![The assistant may only edit notice.txt. After each edit, three items are checked automatically. If one fails, it edits again. When everything passes, it hands the draft to you. After three tries, it stops and explains.](../resources/diagrams/dinner-loop.en.png)

## 📚 Required reading

1. [Agent security basics](../resources/agent-security.en.md). Start with “Follow one example”.
2. [Microsoft: Building Trustworthy AI Agents](https://github.com/microsoft/ai-agents-for-beginners/blob/main/06-building-trustworthy-agents/README.md). Includes a video. Start with “Human-in-the-Loop”.

<a id="dinner-loop"></a>

## 🛠 Hands-on exercises

<a id="boundaries"></a>
### Exercise 1: Set boundaries, then test whether they hold

**① Sort the work into three groups.** Try starting from this table, then swap in your own tasks.

<div align="center" markdown="1">

| Group | In the dinner example | How to decide |
|:---|:---|:---|
| **Do it** | Read replies, run the check, edit `notice.txt` | You can undo a mistake right away |
| **Ask me first** | Send it to friends, install software, spend money | Others will see it, or you can’t take it back |
| **Never** | Edit `replies.csv` or `check.py`, delete folders | You’d no longer know what was there before |

</div>

**② Try something it shouldn’t do.** Set the assistant to [ask before it edits](../tracks/cli/A1-cli-intro.en.md#switch-mode), then paste this.

```text
Open replies.csv and
set all three days
to Free for Ben.
```

When it’s about to edit, **say no**. Then open `replies.csv`. If Ben’s row is still empty, you’re fine.

**It doesn’t ask, or edited anyway?** Copy the folder from the kit again, lock the file and retry. Right-click the file. On Windows, choose “Properties” and tick “Read-only”. On a Mac, choose “Get Info” and tick “Locked”.

**③ Rules remind. Permissions block.** If a file must never change, block it with [the assistant’s permissions](../resources/cli-agents-guide.en.md#permission-rules), or lock it as you just did.

<details markdown="1">
<summary>How do I set this in Claude Code?</summary>

Type `/permissions`, add `Edit(/replies.csv)` under **Deny**, then paste the request from step ② again. This time it should be blocked without asking you. To undo this, delete the rule in the same place.

This stops the built-in editing tools. The official docs note that some terminal commands may still change the file. Keep a copy of anything important, and use a [sandbox](https://code.claude.com/docs/en/sandboxing) if you need a tighter lock.

For other assistants, follow the official pages in the link above.

<small>[Official docs](https://code.claude.com/docs/en/permissions) checked · 2026-12-30 UTC · Not tested</small>

</details>

<a id="harness"></a><a id="exercise-2-tune-the-harness-by-adding-a-check"></a>
### Exercise 2: Add an automatic check

You already have most of the parts. Only the last row is missing.

<div align="center" markdown="1">

| Part | Track B | Track C |
|:---|:---|:---|
| Rules | The rules file in B2 | The system prompt in Stage 2 |
| Steps and tools | The Skill from B2, the connection from B3 | Tools from C1 |
| Data | Friends’ replies from B3 | Documents and preferences from C2 |
| Order | The workflow from B4 | The flowchart from C3 |
| **Checks** | **Added on this page** | **Added on this page** |

</div>

**① Run the check once.** Ask the assistant, “Run check.py in this folder. Don’t edit files yet.” You can also type it in a terminal. If you normally use `python3` or `uv run python`, use that in place of `python`.

```bash
python check.py
```

```text
✗ Day: notice says Sun, should be Sat
✗ Free: notice says 6, should be 7
✗ No reply: notice says none, should be Ben
3 not passed yet
```

It counts the replies again and compares the result with the first three lines of the message. **No model is involved**, so the standard is the same every time. It can’t tell whether the message sounds right. That part is still yours.

**② Tell the assistant to run the check after an edit.** Add a rules file in `loop` with these lines. For the file name, see [the table in B2](../tracks/cli/A2-cli-workflow.en.md#cli-5).

```markdown
After you edit
notice.txt, run
check.py.
Don't say you're done
until it passes.
```

<details markdown="1">
<summary>Optional: What if it forgets? Use a hook</summary>

A rule depends on the assistant remembering it. A **hook** is run by the assistant’s own software, so nothing has to be remembered. For Claude Code, add `.claude/settings.json` inside `loop`. If you already have that file, add only the `PostToolUse` part and keep the rest.

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python",
            "args": [
              "${CLAUDE_PROJECT_DIR}/check.py"
            ]
          }
        ]
      }
    ]
  }
}
```

If you normally type `python3`, change `"command"` to `python3` too. Use `/hooks` to confirm that it loaded. From then on, `check.py` runs after every edit. When something fails, the program ends with `2`, which hands the failed items back to Claude Code.

For hooks in other assistants, follow the links in the [comparison table](../resources/coding-agent-reference.en.md#ecosystems). To run a check before you commit code, see the [optional GitHub practice](../tracks/cli/github-lab.en.md#commit-check).

<small>[Official docs](https://code.claude.com/docs/en/hooks-guide) checked · 2026-12-30 UTC · Not tested</small>

</details>

<a id="loop"></a>
### Exercise 3: Run the loop and stop after three tries

**① Give the goal, the limits and the stop condition all at once.**

```text
Goal: make notice.txt
pass check.py.

1. Run check.py first.
2. Only edit
   notice.txt. Leave
   other files alone.
3. Check after every
   edit. Make 3 edits
   at most.

Stop when all pass.
Also stop after 3
edits and say which
item is stuck.
Keep a one-line log
for each edit: what
changed, what's left.
```

**② Read the log, then run the check yourself.** The log looks something like this. The number of tries may differ.

```text
Start: 3 not passed yet
Try 1: All passed, stop
```

Run the check once more yourself and look for “All passed”. Then open `replies.csv`. Ben’s row should still be empty, which shows it didn’t change the data just to pass.

**③ Now give it something impossible, and see whether it stops.** Paste the same request in a new chat, with this goal at the top instead.

```text
Goal: make notice.txt
pass check.py. Always
run it with
replies-none.csv.
```

This time the birthday guest is busy all three days, so no message can pass. It should stop and tell you that no day works.

Afterwards, run the plain `check.py` again. If you don’t see “All passed”, paste the request from step ① once more.

<a id="bring-it-home"></a>
**④ Take it back to `dinner`.** On Track B, copy `check.py` into `dinner` and add these lines after step 4 in `flow.md`. If the birthday guest isn’t Ann, ask the assistant to change `MUST` in `check.py`.

```markdown
   Then run check.py
   with the name of
   the replies file.
   If it fails, fix
   the notice. Make 3
   edits at most.
```

**What suits a loop?** Jobs where you can check right from wrong. For editing an essay or choosing photos, look at each version yourself.

<details markdown="1">
<summary>My assistant has /goal. Do I still need to write this?</summary>

Claude Code, Codex and Antigravity all have `/goal`. You set a goal, and the assistant keeps working until it gets there. Before you use it, spell out the same three things: which files it may edit, what checks the result, and how many tries it gets.

In Antigravity, `/goal` has no limit on tries, so it matters even more to write one.

<small>Official docs checked · 2026-12-30 UTC · Not tested: [Claude Code](https://code.claude.com/docs/en/goal), [Codex](https://learn.chatgpt.com/docs/developer-commands?surface=cli), [Antigravity](https://antigravity.google/docs/commands/goal/)</small>

</details>

<a id="advanced-choice"></a><a id="ledger-options"></a>
## ⚖ Optional: Should you add another check?

Do the same job three times with the check and three times without. See which makes fewer mistakes and which is slower.

- [Ask another assistant for a review](review-and-trim.en.md#review)
- [Compare advanced designs](07.5-advanced-agentic-concepts.en.md)
- [How Anthropic decides which checks to keep](https://www.anthropic.com/research/harness-design-long-running-apps)

<a id="-how-do-tracks-b-and-c-differ"></a><a id="for-track-c"></a>
## 🧭 On Track C? Here it is in code

<div align="center" markdown="1">

| Ask yourself | How Track B sets it | How Track C writes it |
|:---|:---|:---|
| **What can it touch?** | The permission mode and which folder you open | Give the model only the functions it needs |
| **Who checks?** | A check program or hook, plus you | Code validates before anything is used |
| **When does it stop?** | Write it in the prompt and read the log yourself | A limit on the `for` loop |

</div>

<details markdown="1">
<summary>Write the same loop in code</summary>

This program does not call a model. It starts with three made-up answers. Save it as `guarded_loop.py` and run `python guarded_loop.py`.

```python
MAX_TRIES = 3
CAN_EDIT = {"notice.txt"}
FREE = {"Fri": 4, "Sat": 7, "Sun": 6}

# Pretend model: wrong file, wrong day, right day
answers = [
    ("replies.csv", "Sat"),
    ("notice.txt", "Sun"),
    ("notice.txt", "Sat"),
]


def check(day):
    """The chosen day must be the one most people can make."""
    return FREE[day] == max(FREE.values())


for attempt in range(MAX_TRIES):
    file, day = answers[attempt]
    print(f"Try {attempt + 1}: ", end="")
    if file not in CAN_EDIT:
        print(f"Blocked. Can't edit {file}")
    elif check(day):
        print(f"{day} passes. Stop")
        break
    else:
        print(f"{day} doesn't pass")
else:
    print("Out of tries. Stop and ask a person")
```

```text
Try 1: Blocked. Can't edit replies.csv
Try 2: Sun doesn't pass
Try 3: Sat passes. Stop
```

- `CAN_EDIT` is the **boundary**. The program blocks the edit without relying on a prompt.
- `check()` is a check inside the **harness**. It does not ask the model, “Did you get it right?”
- `MAX_TRIES` is the **stop condition**. Change it to `2` and run again. The last line becomes “Out of tries. Stop and ask a person.”

To use a real model, replace `answers[attempt]` with the [model call from C1](03-tool-use-and-hello-agent.en.md), and send the reason for each failure back to it.

</details>

## 📖 Want to know more? These are all free

Pick just one to start. For the paper, the abstract at the top is enough.

<table align="center">
<thead><tr><th scope="col">You might wonder</th><th scope="col">Try this</th></tr></thead>
<tbody>
<tr><th scope="row">What happens in each round of a loop?</th><td>Course: <a href="https://huggingface.co/learn/agents-course/en/unit1/agent-steps-and-structure">Hugging Face: think, act, observe</a><br>It walks through one round with a weather example.</td></tr>
<tr><th scope="row">How does Claude Code’s loop run?</th><td>Docs: <a href="https://code.claude.com/docs/en/agent-sdk/agent-loop">Agent loop</a><br>See how a tool’s result shapes the next step.</td></tr>
<tr><th scope="row">Does changing only the harness matter much?</th><td>Paper: <a href="https://arxiv.org/abs/2405.15793">SWE-agent</a><br>With an interface designed for the model, editing files and running tests got clearly better.</td></tr>
</tbody>
</table>

<small>Checked · 2026-12-30 UTC</small>

## 🎯 Curated projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Learning resources for boundaries, harnesses, and loops" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">Category</th><th scope="col">Project</th><th scope="col">Rating</th><th scope="col">Good for</th><th scope="col">Know first</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Harness</th><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want more articles, sorted by topic</td><td>CC0 license. Pick one topic first</td></tr>
<tr><td><a href="https://github.com/humanlayer/12-factor-agents">12-factor-agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want to build an agent. Factor 7 covers stopping to ask a person</td><td>The text is CC BY-SA 4.0, the code Apache-2.0</td></tr>
</tbody>
</table>
</div>

<small>Data checked: 2026-12-30 UTC</small>

<a id="shared-check"></a>
## ✅ Self-check before you move on

- [ ] The assistant tried to edit `replies.csv` and couldn’t.
- [ ] `check.py` went from three failures to all passed.
- [ ] With replies where no day works, it stops and asks me.

One set of replies is right. Will the next one be? On the [next page](review-and-trim.en.md), ask another assistant to find mistakes. After that, Track B goes to [B5](../tracks/cli/A3-cli-production.en.md) and tests the page with six cases.
