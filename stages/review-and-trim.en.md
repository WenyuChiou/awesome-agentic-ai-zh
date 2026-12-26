# Shared by B and C — Your model got better. What happens to your rules and checks?

> [繁體中文](./review-and-trim.md) | [简体中文](./review-and-trim.zh-Hans.md) | **English**

> [← Boundaries, harness, and loop](harness-and-loop.en.md) · **Shared by Tracks B and C** · Next: [B5 From request to merge](../tracks/cli/A3-cli-production.en.md) · [C4 Go live](07-multi-agent-production.en.md)

<!-- freshness: canonical=stages/review-and-trim.md; verified_on=2026-12-22; scope=agent-review,instruction-files,model-upgrades,licenses,pricing; max_age_days=90 -->

You switch to a new model. The assistant now changes several files at once, more than you can read. Your rules file still says “Think step by step. Don’t be lazy,” which you wrote six months ago.

This page does two things: **ask a second assistant to find mistakes, then delete the rules you no longer need.** As assistants get better at the work, you can say less about how to do it, and check the result more.

## 📌 Learning goals

- Ask an assistant that hasn’t seen the chat to find mistakes, then try its example yourself.
- Turn a real mistake into a test, so it gets caught next time.
- Shorten your rules file, then repeat the same task to see whether anything got worse.

## 🚪 Entry requirements

- You finished [the previous page](harness-and-loop.en.md). You can tell a red light from a green light, and you can save and undo with Git.
- No coding agent? Paste the text into any chat assistant and ask it to find mistakes.

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

About an hour. The tests and Git are free. When you ask an assistant to read a change, it counts toward your plan’s usage.

</details>

## 🧩 Six core terms first

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">Think about</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">How you use it here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Who looks for mistakes?</th><td><strong>Agent Review</strong></td><td>One assistant does the work. Another looks for mistakes.</td><td>Find where the shopping list goes wrong.</td></tr>
<tr><td><strong>Diff</strong></td><td>Only the lines that changed.</td><td>Give this to the assistant that checks.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Is it right?</th><td><strong>False Positive</strong></td><td>It reports a mistake that isn’t one.</td><td>Try it yourself. If nothing is wrong, leave it.</td></tr>
<tr><td><strong>False Negative</strong></td><td>There is a mistake, and it misses it.</td><td>Even when it finds nothing, run the tests.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Do you still need the rule?</th><td><strong>Rules file (AGENTS.md, CLAUDE.md)</strong></td><td>Notes the assistant reads every time it starts.</td><td>Keep only what it can’t find out by itself.</td></tr>
<tr><td><strong>Regression</strong></td><td>After a change, something that used to work stops working.</td><td>Delete a rule, then repeat the same task.</td></tr>
</tbody>
</table>
</div>

![A second agent checks. You decide. The first agent edits the code and all tests pass. The checker opens a new chat, only reads the diff, and shows a case that goes wrong. You try it yourself. If it is wrong, add a test and ask for a fix. If not, leave it.](../resources/diagrams/agent-review-loop.en.png)

Exercise 1 follows this picture.

## 📚 Required reading

1. [Claude Code: What you can stop doing](https://code.claude.com/docs/en/best-practices#what-you-can-stop-doing). Compare the table with your own rules file. Do you have the same lines?
2. [OpenAI: Keep your AGENTS.md lean](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra). Read the section with that title.
3. [Anthropic: How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/). Optional and longer. Start with “Layer by layer” to see which mistakes each check catches.

## 🛠 Hands-on exercises

<a id="review"></a>
### Exercise 1: All the tests pass. What could still be wrong?

The assistant says, “Expired eggs are on the list now. All four questions pass.” The change below hides one mistake. See whether another assistant can find it.

**① Get a practice copy ready.** [Download the shopping list](../examples/shopping-list/shopping-list.en.zip), unzip it in an empty folder, and rename `shopping-list` to `review-practice`. Open a terminal there.

```bash
git init
git add .
git commit -m "Start"
```

`Author identity unknown` again? <a href="../resources/first-python.en.md#first-commit-author">Fill in your name</a> for this new folder.

Open `shopping.py`. Replace everything from `def to_buy` to `return result` with the code below, then save the file. Pretend your assistant just handed it back.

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
Check the change that
isn't committed yet.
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

Why a new chat? The first assistant has just talked itself into the change. A new chat sees only the change, so it spots gaps more easily.

**④ Try it yourself before you believe it.** It may say, “Food that isn’t in the fridge gets skipped.” Replace the `RECIPE` line with the one below, which adds an onion. Save it and run `shopping.py` again.

```python
RECIPE = {"tomato": 2, "egg": 3, "onion": 1}
```

You have no onion at home, and the list doesn’t tell you to buy one. **This time it was right.** If you try its example and the result is correct, that’s a false positive. Leave the code alone.

**⑤ Turn the mistake into a test.** If it happens again, the test catches it first. Open another chat that <a href="../tracks/cli/A1-cli-intro.en.md#switch-mode">can edit files</a>, and paste this.

```text
Food that isn't in the
fridge gets skipped, so
the list misses it.
1. Add a 5th question.
   The recipe needs
   1 onion.
   The fridge has none.
   Answer: buy 1.
2. Run the tests and
   see the red light.
3. Edit shopping.py
   only. Stop when all
   five pass.
```

Run the two commands yourself. When you see `Ran 5 tests`, `OK`, and the onion on the list, save your work.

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

**Four things to remember**

- Ask it for mistakes, and it will almost always find some. Fix the ones that give a wrong result first. You can skip the rest.
- “No problems found” doesn’t mean there are none. Keep running the tests.
- Still not right after three rounds? Stop and try another way.
- You decide what to accept.

<details markdown="1">
<summary>Does your assistant have a review command?</summary>

**On your own computer**

- **Claude Code**: type [`/code-review`](https://code.claude.com/docs/en/code-review-local). A helper that hasn’t seen your chat reads the change. It edits files only if you add `--fix`.
- **Codex**: type [`/review`](https://learn.chatgpt.com/docs/code-review), then choose “Review uncommitted changes.”
- **Any other assistant**: open a new chat and use the prompt from Exercise 1.

**On a GitHub pull request**

- [Claude Code Review](https://code.claude.com/docs/en/code-review) is for Team and Enterprise plans. You can write what to check in [REVIEW.md](https://code.claude.com/docs/en/code-review-customize).
- [Codex](https://learn.chatgpt.com/docs/third-party/github): comment `@codex review` on the pull request.
- [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review): choose Copilot under Reviewers.
- [Bugbot in Grok Build](https://docs.grok.com/build/agents-window/bugbot)

Plans and prices differ, so read the official page before you turn one on. To run reviews automatically, read [the risk list in B5](../tracks/cli/A3-cli-production.en.md#ai-in-ci) first.

<small>Features checked · 2026-12-22 UTC · From the official docs, not each one tested</small>

</details>

<a id="trim"></a>
### Exercise 2: A new model? Shorten the rules first

The assistant reads the whole rules file every time it starts. When the file is too long, the important rules get overlooked. Many things you had to repeat before, a new model does by itself.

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
8. Before sharing, look
   for private data,
   update notes, zip,
   then unzip and try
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
- **Move rule 8 to a Skill.** That’s what [“check before sharing” in B3](../tracks/cli/A2-cli-workflow.en.md#cli-6) does.
- **Turn rule 9 into a permission or a check.** Set it up as in [Exercise 1 on the previous page](harness-and-loop.en.md#boundaries).

</details>

**Add a reason to each rule you keep.** For example, “Write dates with zeros, or they compare wrongly.” When something new comes up, the assistant [can judge it better](https://claude.dev/blog/rethinking-claude-code-best-practices/#remove-unnecessary-instructions).

**Track C**: for steps ② and ③, use the prompt in your program instead, such as `generate()` in the [Starlight Museum project from C2](06-memory-rag.en.md#stage6-museum). Remove one sentence at a time. Ask about the opening hours and ticket price again and see whether the answers get worse. In [C4](07-multi-agent-production.en.md) you’ll write an exam, which makes this comparison more reliable.

**② Now use your own rules file.** Go back to `shopping-list` first. Ask for a list, and don’t let the assistant edit yet.

```text
Read the rules file of
this project. Make a
list. Don't edit it.
Give each rule a label:
DELETE: the files show
  it, or it's just
  cheering on
KEEP: only I know it
MOVE: steps needed now
  and then
BLOCK: must never go
  wrong
Say why in one sentence
for each rule.
```

In Claude Code, you can type [`/doctor prompt-audit`](https://code.claude.com/docs/en/memory#audit-your-instruction-files) instead. It finds rules written for older models, rules that contradict each other, and rules about files that no longer exist. It changes nothing until you agree.

**③ Delete one kind at a time, then repeat the same task.** Before and after you delete, open a new chat and ask for the same small task, such as “dinner for three tonight” from B3.

- Did it run the tests by itself?
- Did it change a file it shouldn’t?
- How many times did you correct it?

**No rule marked DELETE?** The five from B3 are already lean. Delete rule 1 and see whether the assistant edits other files too.

After each try, run `git restore shopping.py` to put the recipe back before the next one.

If it’s just as good, run `git commit -am "Trim rules"`. If it’s worse, go back with `git restore RULES_FILE`. Replace `RULES_FILE` with your file name.

Anthropic’s engineers found that every extra step <a href="https://www.anthropic.com/research/harness-design-long-running-apps">makes up for something the model couldn’t do</a> at the time. When the model gets better, remove one step and compare.

![New model. Is this step still needed? Pick one step, remove or simplify it, then take the same test. Keep it if the mistake returns, simplify it if fewer steps still pass, remove it if nothing got worse. Permissions, sandbox, audit log, approval and rollback always stay.](../resources/diagrams/model-harness-fit.en.png)

**Some things stay, however good the model gets.** Always keep permissions, human approval, and a way to undo.

**When should you look again?** When you switch models, or when a rule is written down and it still isn’t followed.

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
| Anthropic<br />[Stop after three rounds](https://claude.dev/blog/solving-code-review-at-anthropic/) | One change went through more than fifty rounds of review overnight. Now, after three rounds, they step back and rethink the approach. | Agree on a limit first. |
| Anthropic<br />[Checking every step](https://claude.dev/blog/unhobbling-agent-harnesses/) | In a small support-desk test, a second model checked every step. Cost went up by about 89%, and accuracy didn’t improve. | Check once when the work is done, not at every step. |
| OpenAI<br />[Rules for the reviewer](https://developers.openai.com/blog/custom-code-review-rules-for-codex) | With written rules, reviews found 98% of the target problems. Without them, 58.3%. | Tell the checker the two or three things you worry about most. |

</div>

<details markdown="1">
<summary>🆕 Three from December 2026</summary>

<div align="center" markdown="1">

| Published by | What they saw | What you can borrow |
|:---|:---|:---|
| OpenAI<br />[Can people keep up?](https://openai.com/index/human-oversight-of-ai-research/) | Researchers had three possible answers to “What did Codex do in this situation?” On questions they rated 7/7 for importance, 51% of the answers they attempted were correct. | Ask “What did you decide for me?” before you look at the result. |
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
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Reviews</th><td><a href="https://github.com/anthropics/claude-quickstarts/tree/main/pr-review-crew">claude-quickstarts: PR review crew</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>You finished C4 and want to build your own review agents</td><td>MIT license. Needs Linux and an API key. One demo run costs about US$1</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Rules files</th><td><a href="https://github.com/agentsmd/agents.md">agents.md</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>You want one rules file for several assistants</td><td>MIT license. First check <a href="../tracks/cli/A2-cli-workflow.en.md#cli-5">which file name your assistant reads</a></td></tr>
</tbody>
</table>
</div>

Building review agents? Read the <a href="https://platform.claude.com/cookbook/claude-agent-sdk-pr-review-crew-pr-review-crew">official tutorial</a> first. One run costs about US$0.25.

<small>Data checked: 2026-12-22 UTC</small>

<a id="shared-review-check"></a>
## ✅ Self-check before you move on

- [ ] I opened a new chat to find mistakes, and I tried its example myself.
- [ ] I turned the mistake into a fifth question, and all five pass.
- [ ] I can name three kinds of lines that don’t belong in a rules file.
- [ ] I deleted one kind of rule and compared the same task before and after.

**Track B** goes to [B5](../tracks/cli/A3-cli-production.en.md), where editing, checking and handing over become one flow.

**Track C** goes to [C4](07-multi-agent-production.en.md), where you write an exam for your own assistant before other people use it.
