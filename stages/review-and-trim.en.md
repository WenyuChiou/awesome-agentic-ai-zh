# Shared by B and C — Your model got better. What happens to your rules and checks?

> [繁體中文](./review-and-trim.md) | [简体中文](./review-and-trim.zh-Hans.md) | **English**

> [← Boundaries, harness and loop](harness-and-loop.en.md) · **Shared by Tracks B and C** · Next: [B5 Finish it](../tracks/cli/A3-cli-production.en.md) · [C4 Go live](07-multi-agent-production.en.md)

<!-- freshness: canonical=stages/review-and-trim.md; verified_on=2026-12-22; scope=agent-review,instruction-files,model-upgrades,licenses,pricing; max_age_days=90 -->

**Track B:** `check.py` on the previous page only reads the first three lines of the message. If the part written for your friends is wrong, will it notice?

**Try it yourself first.** Open `notice.txt` in `loop` and read the message under the first three lines. If it still says Sunday, the check has already missed a mistake. If it’s correct, change “Saturday” to “Sunday” there and run the check again. The first three lines haven’t changed, so it still says “All passed”.

An automatic check only finds what you told it to look for. For the rest, ask another assistant. Open a new read-only chat and paste this.

```text
Read only these files:
replies.csv
notice.txt
Ann is the birthday
guest.
Imagine you received
this message. What
would be wrong or
confusing?
For each problem,
quote the sentence
and say why.
Don't edit files.
If you find nothing,
say so.
```

It should point out that the two days don’t match. After you fix that, add a line to [check-dinner from B2](../tracks/cli/A2-cli-workflow.en.md#shopping-skill): “The day in the message must match the first three lines.” Next time it will check that as well.

That’s all for Track B, so go on to [B5](../tracks/cli/A3-cli-production.en.md). The shopping list below is optional. To learn only how to trim rules, see [Exercise 2](#trim).

**Track C:** Your `check` on the previous page also looks only for the words in `MUST`. Run `python my_loop.py` again. Paste the “Found” lines and the last draft into a chat assistant such as ChatGPT, Claude or Gemini, with this at the top.

```text
You are the friend who
got this message. Use
only the notes below.
What is wrong, missing
or confusing? If you
find nothing, say so.
```

Check what it says. If it says stargazing is missing, and the notes do mention it, add that to `MUST`. If the notes don’t cover it, such as where to meet, leave it.

Rules need testing too. [Take one sentence out](#trim-rules-c) to see which you need, then go on to [C4](07-multi-agent-production.en.md).

<a id="dinner-review"></a>
## 📌 Learning goals

- Ask for a review in a new chat, then try out what it says.
- Turn a real mistake into a test. Repeat it after trimming the rules.

<a id="-entry-conditions"></a>
## 🚪 Entry requirements

Track B keeps using the message from the previous page. Only the optional shopping list needs Python and Git. No coding agent? Paste the exercise into a chat assistant and ask it to find mistakes.

Track C needs `my_loop.py` (C3), `my_search.py` (C2) and a chat assistant. Learn **False Positive**, **False Negative** and **Regression**.

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

Allow about an hour for the shopping exercise and 20 minutes for Track C. Tests and Git are free. Agent reviews count toward your plan.

</details>

## 🧩 Six core terms first

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>Think about</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">Here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Who finds mistakes</th><td><strong>Agent review</strong></td><td>One assistant does the work, another looks for mistakes.</td><td>See whether the message has the wrong day.</td></tr>
<tr><td><strong>Diff</strong></td><td>Only the lines that changed.</td><td>Give this to the assistant that checks.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Is it right?</th><td><strong>False Positive</strong></td><td>It reports a mistake that isn’t one.</td><td>Try it yourself. If nothing is wrong, leave it.</td></tr>
<tr><td><strong>False Negative</strong></td><td>There is a mistake, and it misses it.</td><td>Even when it finds nothing, run the tests.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Do you still need the rule?</th><td><strong>Rules file (AGENTS.md, CLAUDE.md)</strong></td><td>Notes the assistant reads every time it starts.</td><td>Keep only what it can’t find out by itself.</td></tr>
<tr><td><strong>Regression</strong></td><td>After a change, something that used to work stops working.</td><td>Delete a rule, then repeat the same task.</td></tr>
</tbody>
</table>
</div>

![Review changes in a new chat. Reproduce a mistake yourself, add a test, then ask for a fix.](../resources/diagrams/agent-review-loop.en.png)

## 📚 Required reading

1. <a href="https://code.claude.com/docs/en/best-practices#what-you-can-stop-doing">Claude Code: What you can stop doing</a>. Compare the table with your rules.
2. <a href="https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra">OpenAI: Keep your AGENTS.md lean</a>. Which rules could you drop?
3. <a href="https://claude.dev/blog/solving-code-review-at-anthropic/">How the Claude Code team reviews changes</a>. Read “Layer by layer.”

<a id="ledger-options"></a>
## 🛠 Hands-on exercises

<a id="review"></a>
### Exercise 1: All the tests pass. What could still be wrong?

**Optional: the shopping list.** Start with the [Git practice](../tracks/cli/shopping-list-lab.en.md#save-point). All four tests pass. Could it still miss something you need to buy?

**① [Download the shopping list](../examples/shopping-list/shopping-list.en.zip)** and unzip it in an empty folder. Rename `shopping-list` to `review-practice` and open a terminal there.

```bash
git init
git add .
git commit -m "Start"
```

See `Author identity unknown`? <a href="../resources/first-python.en.md#first-commit-author">Set your author name</a>.

Imagine this was the assistant’s edit. In `shopping.py`, replace `def to_buy` through `return result` with this code and save.

```python
def to_buy(recipe, fridge, today):
    """Return the food that is still missing and how many to buy."""
    result = {}
    for food, need in recipe.items():
        if food not in fridge:
            continue
        have = fridge[food]["count"]
        if fridge[food]["expires"] < today:
            have = 0
        if have < need:
            result[food] = need - have
    return result
```

**② See how right it looks.** No `python`? Always use `uv run python`.

```bash
python -m unittest
python shopping.py
```

All four questions pass, and you see `OK`. The list says `Buy: egg x 3`. **So far, nothing looks wrong.**

**③ Open a new chat in `review-practice` and ask it to find mistakes.** [Make the assistant read-only](../tracks/cli/A1-cli-intro.en.md#permission-modes), then paste this.

```text
I saved my edits but
have yet to commit.
Please review them.
Look only. Don't edit.
I asked for this: buy
expired food again.
Nothing else changes.
Read git diff first.
Then look for wrong
results. Ignore style.
For each problem, say:
which line, when it
fails, the answer now,
and the right answer.
If you find nothing,
say so.
```

If you use a chat assistant, or it says it can’t run commands, run `git diff` yourself and paste the output after the prompt.

A new chat can avoid some bias from the earlier explanation. Even if it finds nothing, try the example yourself.

**④ Try it yourself before you believe it.** It may say, “Food that isn’t in the fridge gets skipped.” Replace the `RECIPE` line with the one below, which adds an onion. Save it and run `shopping.py` again.

```python
RECIPE = {"tomato": 2, "egg": 3, "onion": 1}
```

You have no onion at home, and the list doesn’t tell you to buy one. **This time it was right.** If you try its example and the result is correct, that’s a false positive. Leave the code alone.

**⑤ Turn the mistake into a test.** If it happens again, the test catches it first. Open another chat that <a href="../tracks/cli/A1-cli-intro.en.md#switch-mode">can edit files</a>, and paste this.

```text
If the fridge has none
of an ingredient, it
never makes the list.
1. Add a 5th question.
   The recipe needs
   1 onion.
   None in the fridge.
   Answer: buy 1.
2. Run the tests and
   see the red light.
3. Edit shopping.py
   only. Stop when all
   five pass.
```

Rerun both commands. Look for `Ran 5 tests`, `OK` and the onion on the list before committing.

```bash
git add .
git commit -m "Buy food that is not at home"
```

<details markdown="1">
<summary>It found nothing, or you have no coding agent to fix it?</summary>

**It found nothing.** That’s a false negative. In the prompt, replace “Then look for wrong results” with “Work out the answer for an empty fridge, expired food, and food on its last day.” Then try again. You can also switch models.

**Fix it yourself.** Open `test_shopping.py` and add this question above `if __name__`. Put four spaces before `def`, like the other questions.

```python
    def test_5_not_at_home(self):
        self.assertEqual(to_buy({"onion": 1}, {}, TODAY), {"onion": 1}, "Not at home, so buy it")
```

Run the tests and see the red light. Then in `shopping.py`, replace the five lines from `if food not in fridge:` to `have = 0` with these three.

```python
        have = 0
        if food in fridge and fridge[food]["expires"] >= today:
            have = fridge[food]["count"]
```

</details>

Prioritize incorrect results. **You decide what to accept.** Always run the tests. If three rounds don’t fix the issue, stop and try another approach.

<details markdown="1">
<summary>Does your assistant have a review command?</summary>

**On your own computer**

- **Claude Code**: type [`/code-review`](https://code.claude.com/docs/en/code-review-local). A helper that hasn’t seen your chat reads the change. It edits files only if you add `--fix`.
- **Codex**: type [`/review`](https://learn.chatgpt.com/docs/code-review), then choose “Review uncommitted changes.”
- **Any other assistant**: open a new chat and use the prompt from Exercise 1.

**On a GitHub pull request**

- <a href="https://code.claude.com/docs/en/code-review">Claude Code Review</a> is for Team and Enterprise plans. You can write what to check in <a href="https://code.claude.com/docs/en/code-review-customize">REVIEW.md</a>.
- <a href="https://learn.chatgpt.com/docs/third-party/github">Codex</a>: comment `@codex review` on the pull request.
- <a href="https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review">GitHub Copilot</a>: choose Copilot under Reviewers.
- <a href="https://docs.grok.com/build/agents-window/bugbot">Bugbot in Grok Build</a>

Plans and prices differ, so read the official docs before you turn one on. If it will run automatically, read [this list of risks](../tracks/cli/github-lab.en.md#ai-in-ci) first.

<small>Features checked · 2026-12-22 UTC · From the official docs, not each one tested</small>

</details>

<a id="trim"></a>
### Exercise 2: A new model? Shorten the rules first

The longer the rules file, the easier it is to miss the important lines.

**① Practice on these nine rules.** Which can go? Which should stay?

```text
1. VERY IMPORTANT!!
   Think step by step
2. Don't be lazy
3. The list code is in
   shopping.py
4. The tests are in
   test_shopping.py
5. Food is still fine
   on its expiry date
6. Write dates with
   zeros: 2026-01-05
7. When done, run
   python -m unittest
8. Before sharing,
   check for private
   data, update notes,
   zip it, then unzip
   and test it
9. Never delete files
```

<div align="center" markdown="1">

| What kind of rule is it? | What to do | Why |
|:---|:---|:---|
| Cheering it on, or shouting | **Delete** | New models follow plain words. |
| Anyone can see it in the project | **Delete** | The assistant reads the files itself. |
| Only you know it, or you corrected it twice | **Keep** | It can’t guess this. |
| Several steps, needed now and then | **Move to a Skill** | It’s read only when needed. |
| It must never go wrong | **Use a permission or a check** | A written rule is only a reminder. |

</div>

<details markdown="1">
<summary>Check your answer: nine rules become three</summary>

- **Delete** rules 1, 2, 3 and 4.
- **Keep** rules 5, 6 and 7. A test already covers rule 5, but it’s your family’s own rule and nobody would guess it, so keep one line. Rule 6 is easy to miss: without the zero, this program can compare dates incorrectly.
- **Move to a Skill:** rule 8. [“Check before sharing”](../tracks/cli/github-lab.en.md#share-check) works this way.
- **Turn rule 9 into a permission or a check.** Set it up as in [Exercise 1 on the previous page](harness-and-loop.en.md#boundaries).

</details>

For each rule you keep, <a href="https://claude.dev/blog/rethinking-claude-code-best-practices/#remove-unnecessary-instructions">add the reason</a>, like “Use leading zeros so dates compare correctly.” The assistant then knows what to do in cases you did not write down.

<a id="trim-rules-c"></a>
<details markdown="1">
<summary>On Track C? Take one sentence out of <code>RULES</code></summary>

Go back to the `C2` folder. The rules are in `my_search.py` from [C2](06-memory-rag.en.md#stage6-museum). First add one more question at the very end, 4 spaces in: `answer("Can I bring my dog to Starlight Hall?")`.

1. Run `python my_search.py` and note the three answers.
2. Take out “Do not guess.” and run it again. Which answers changed?
3. Put it back, take out the last sentence, “If the notices do not mention something, tell the user so.”, and run it once more.
4. Put everything back. C4 uses these rules.

In our test, step 2 changed nothing. In step 3 it said dogs are not allowed, which no notice says. The other two answers still looked fine, so without that question you would have missed it. [C4](07-multi-agent-production.en.md) looks at six questions together.

</details>

**② Return to `review-practice` from Exercise 1.** If you have no rules file, paste the nine rules above and ask the agent to review them directly.

```text
Read the rules file of
this project. Make a
list. Don't edit it.
Label each rule:
DELETE: the files show
  it, or it's just
  cheering on
KEEP: only I know it
MOVE: steps needed now
  and then
BLOCK: must never go
  wrong
Give one sentence per
rule to say why.
```

Claude Code’s [`/doctor prompt-audit`](https://code.claude.com/docs/en/memory#audit-your-instruction-files) flags outdated or conflicting rules. It waits for approval before changing them.

**③ Try one change at a time.** Give the agent all nine rules and ask it to change the recipe to use 4 eggs. Drop rule 2, “Don't be lazy,” and try the remaining eight in a new chat. With your own rules file, try removing a duplicate line.

- Did it run the tests by itself?
- Did it change any other files?
- How many times did you correct it?

After each try, make sure only the practice recipe changed and undo it with `git restore shopping.py`. If the rules file was committed and results got worse, use `git restore` with its name. If results held up and only the rules file changed, save it with `git commit -am "Trim rules"`.

<a href="https://www.anthropic.com/research/harness-design-long-running-apps">Anthropic’s approach</a> when a model improves is to remove one step at a time and retest.

![Retest the same cases. Keep a step if mistakes return. Otherwise, simplify. Keep permissions, sandbox, logs, human approval and rollback.](../resources/diagrams/model-harness-fit.en.png)

It is best to keep permissions, human approval and a way to undo. Look at the rules again when you change models or one stops working.

<a id="reports"></a>
## 📊 What do the public reports say?

Most companies tested their own tools, so your results may vary. Borrow the methods.

**Do more rules help?**

<div align="center" markdown="1">

| Published by | What they saw | What you can borrow |
|:---|:---|:---|
| Anthropic<br />[Fewer rules for new models](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/) | They cut over 80% of Claude Code’s built-in rules for new models. Their coding tests showed no measurable loss. | Have a test first. Then you can tell whether a cut made things worse. |
| OpenAI<br />[A rules file is a map](https://openai.com/index/harness-engineering/) | One huge file hid what mattered and soon went out of date. They now keep about 100 lines. | Say where to look. Put the details in other files. |
| LangChain<br />[Test before you cut](https://www.langchain.com/blog/how-we-benchmark-deep-agents) | Some instructions that were once needed may not be now. Three sets of tests help them decide what to drop. | Run the same task a few times before you compare. One run isn’t enough. |
| A study<br />[Do rules files help?](https://arxiv.org/abs/2602.11988) | Adding one generally didn’t raise the success rate. Cost went up by over 20% on average. | Write only what’s unusual about your project. |

</div>

**How much checking is enough?**

<div align="center" markdown="1">

| Published by | What they saw | What you can borrow |
|:---|:---|:---|
| Anthropic<br />[Its own reviews](https://claude.com/resources/articles/code-review) | In changes over 1,000 lines, 84% had findings. Under 50 lines, it was 31%. | Change a small piece at a time. It’s easier to check. |
| Anthropic<br />[How the Claude Code team reviews changes](https://claude.dev/blog/solving-code-review-at-anthropic/) | Two agents spent more than fifty rounds on one change overnight. The reviewer now asks the author to reconsider the approach after three rounds. | Consider agreeing on a limit before you start. If you reach it, ask someone to review the approach. |
| Anthropic<br />[Checking every step](https://claude.dev/blog/unhobbling-agent-harnesses/) | In a small support-desk test, a second model checked every step. Cost went up by about 89%, and accuracy didn’t improve. | Check once when the work is done, not at every step. |
| OpenAI<br />[Rules for the reviewer](https://developers.openai.com/blog/custom-code-review-rules-for-codex) | With written rules, reviews found 98% of the target problems. Without them, 58.3%. | Tell the checker the two or three things you worry about most. |

</div>

<details markdown="1">
<summary>🆕 Three from December 2026</summary>

<div align="center" markdown="1">

| Published by | What they saw | What you can borrow |
|:---|:---|:---|
| OpenAI<br />[Can people keep up?](https://openai.com/index/human-oversight-of-ai-research/) | Researchers had three possible answers to “What did Codex do in this situation?” On the questions they rated most important and tried to answer, they got about half right (51%). | Ask “What did you decide for me?” before you look at the result. |
| OpenAI<br />[One rule at a time](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra) | The GPT-6.3 guide suggests trying to remove broad rules about formatting and style. | Remove one at a time and compare on the same tasks. |
| Anthropic<br />[Say how much checking you want](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/) | Opus 5.6 checks its own work more often, so some tasks take longer. | For a small fix, just say “Check once, then stop.” |

</div>

<small>Checked · 2026-12-26 UTC</small>

</details>

## 🎯 Curated projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Learning resources for agent reviews and rules files" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">Category</th><th scope="col">Project</th><th scope="col">Rating</th><th scope="col">Best for</th><th scope="col">Watch first</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Reviews</th><td><a href="https://github.com/anthropics/claude-quickstarts/tree/main/pr-review-crew">claude-quickstarts: PR review crew</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You finished C4 and want to build your own review agents</td><td>MIT license. Needs Linux and an API key. One demo run costs about US$1</td></tr>
<tr><td><a href="https://github.com/google/elephant-goldfish-model">Elephant–Goldfish</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You want one assistant to check another’s draft</td><td>Apache-2.0. The second one sees only the draft</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Rules files</th><td><a href="https://github.com/agentsmd/agents.md">agents.md</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>You want one rules file for several assistants</td><td>MIT license. First check <a href="../tracks/cli/A2-cli-workflow.en.md#cli-5">which file name your assistant reads</a></td></tr>
</tbody>
</table>
</div>

Building review agents? Read the <a href="https://platform.claude.com/cookbook/claude-agent-sdk-pr-review-crew-pr-review-crew">official tutorial</a> first. One run costs about US$0.25.

<small>Data verified: 2026-12-22 UTC</small>

<a id="shared-review-check"></a>
## ✅ Self-check before you move on

- [ ] I asked for a review in a new chat and checked the results myself.
- [ ] In the optional exercise I added a fifth test and compared results after trimming a rule.
- [ ] Track C: I took a sentence out of `RULES` and can say which answer changed.

**Track B:** Go to [B5](../tracks/cli/A3-cli-production.en.md) and use six test cases to see whether your page still gets it right.

**Track C:** Go to [C4](07-multi-agent-production.en.md). Give it six test questions, then pull the plug halfway and see whether a friend gets the message twice.
