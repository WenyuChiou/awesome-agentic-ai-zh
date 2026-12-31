# B5 — Before you give it to a friend, how do you know it works?

> [繁體中文](./A3-cli-production.md) | [简体中文](./A3-cli-production.zh-Hans.md) | **English**

<!-- freshness: canonical=tracks/cli/A3-cli-production.md; verified_on=2026-12-30; scope=evaluation-resources; max_age_days=90 -->

<a id="b5--can-you-take-your-tracker-to-another-computer"></a>
<a id="b5--from-one-request-to-a-change-you-can-merge"></a>
<a id="a3--check-links-with-github"></a>
<a id="a3--connect-a-cli-agent-to-a-safe-team-workflow"></a>

> [← Shared by B and C](../../stages/review-and-trim.en.md) · **Track B · Use a coding agent** · Next: [Capstone](../../CAPSTONE.en.md#track-a-project)

The page works well for you. Now a friend wants to use it, with other people and other days. Will it still get the answer right?

Here you’ll prepare six test cases and use a [loop](../../stages/harness-and-loop.en.md#loop) to fix the page until all of them pass. Then a friend tries being the organizer. After that, the idea you started with in B1 is a tool other people can use.

## 📌 Learning goals

- Turn the tricky situations into test cases, and run them all after every change.
- Have the assistant fix the page until every case passes, or stop and ask you.
- Write a short guide, so a friend can use it without asking you.
- Optional: put it on GitHub and work on it with others.

<a id="which-files-can-the-assistant-read"></a>
## 🚪 Entry requirements

Keep using the `dinner` folder from [B4](code-and-test.en.md). Your page needs to import replies. Joining halfway? [Download the dinner practice kit](../../examples/dinner/dinner.en.zip), unzip it, copy its `B3` folder to your desktop and rename it `dinner`.

Then copy in `cases.csv` and `guide.txt` from the kit’s `B5` folder. The [last two pages](../../stages/harness-and-loop.en.md) used `loop`, so switch your assistant back to `dinner`.

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

About an hour, plus the time your friend needs to try it. Nothing to install. What you ask the assistant to do counts toward your plan’s usage.

</details>

## 🧩 Four core terms first

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>When</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">Here</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Test it yourself</th><td><strong>Testing</strong></td><td>Write the questions and answers first, then see whether the page gets them right.</td><td>All six cases are in <code>cases.csv</code>.</td></tr>
<tr><td><strong>Evaluation (eval)</strong></td><td>Run the same cases again and see whether anything got worse.</td><td>After every change, rerun all six.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Let someone else use it</th><td><strong>Review</strong></td><td>Ask someone else to use it and find what you didn’t think of.</td><td>A friend plays the organizer. Note where they get stuck.</td></tr>
<tr><td><strong>Delivery</strong></td><td>It counts as handed over when the other person can use it without you there.</td><td>Add <code>guide.txt</code>, which explains how to use it.</td></tr>
</tbody>
</table>
</div>

## 📚 Required reading

1. <a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md">Microsoft: AI Agents in Production</a>. Includes a video. Start with “Offline Evaluation”, which is what the six cases do here.
2. [Previous page: ask another assistant to find mistakes](../../stages/review-and-trim.en.md). Read the Track B part at the top. A review catches what the test cases don’t cover.

<a id="ledger-b5"></a><a id="try-a-second-breakfast"></a><a id="dinner-b5"></a>

## 🛠 Hands-on exercises

### Exercise 1: Turn the tricky situations into test cases

You’ve now met several kinds of trouble. Turn them into six cases.

<table align="center">
<thead><tr><th scope="col">Test case</th><th scope="col">What the page should do</th></tr></thead>
<tbody>
<tr><th scope="row">One clear winner</th><td>Suggest that day</td></tr>
<tr><th scope="row">Two days tie</th><td>List both days</td></tr>
<tr><th scope="row">Birthday guest is busy</th><td>Don’t suggest that day</td></tr>
<tr><th scope="row">Nobody replied</th><td>Don’t force a day</td></tr>
<tr><th scope="row">Someone replied twice</th><td>Use the later one</td></tr>
<tr><th scope="row">Unclear reply</th><td>Don’t count it as free</td></tr>
</tbody>
</table>

They’re all in `cases.csv`. Each case has a few friends’ replies and the day the page should suggest. Keep a copy of your page, then ask the assistant to add a button.

```text
Only edit index.html.
Do just one thing:
add a button called
"Run the cases" that
lets me pick
cases.csv.

Work out each case the
same way the page
already does.
Show "Expected" next
to "Page says".
Leave my replies
alone.
```

Click it and see how many are correct. Some may be wrong. That’s what test cases are for.

<a id="fix-until-pass"></a>
### Exercise 2: Use a loop until all six pass

You used a loop to fix a message. This time it fixes the page. Again, set the limits, the check and the stop condition first.

```text
Goal: all six cases in
cases.csv pass.

1. Only edit
   index.html. Don't
   change the cases.
2. After every edit,
   run all six again.
3. Make 3 edits at
   most.

Stop when all pass.
Also stop after 3
edits and say which
case is stuck.
If you can't open the
page, ask me to click.
I'll paste the result.
```

**Click it once more yourself at the end.** You’re done when all six are correct. Run the ones that passed before too, because fixing case 6 might break case 2.

<a class="aaz-live-demo" href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/en/examples/dinner/B5/index.html"><img src="../../examples/dinner/screens/B5.en.png" alt="The result of running the cases. All six are correct, and each one lists the expected day next to what the page says." width="560" /></a>

Compare it with <a href="https://wenyuchiou.github.io/awesome-agentic-ai-zh/en/examples/dinner/B5/index.html">the finished page</a>. If you’d like the assistant to open the page and click the button itself, see [Playwright CLI](https://github.com/microsoft/playwright-cli).

<details markdown="1">
<summary>Your page passed first time? Practice finding bugs</summary>

The kit’s `lab/index.html` has two mistakes left in on purpose, yet it looks perfectly normal. Run `cases.csv` in it, and only four cases are correct. Open the `lab` folder in your assistant for this, then switch back to `dinner`.

Guess where it goes wrong first, then ask the assistant.

```text
Don't edit files yet.
Why are cases 5 and 6
wrong?
Show me which part of
the code it is, and
explain it in plain
words.
```

In case 5, Jay replied twice and the page counted both. In case 6, “It depends” was treated as free. Check that its explanation makes sense, then use the loop above to have it fixed.

</details>

<a id="hand-over"></a>
### Exercise 3: Let a friend be the organizer

**① Get three files ready.** Give your friend `index.html`, `guide.txt` and the made-up `replies.csv` from the kit’s `B3` folder. Your real replies contain names, so leave those out for now. Send them as one zip file, to unzip on a computer.

The guide can look like this. Put it in your own words.

```text
When can we all have
dinner? How to use it

1. Open index.html in
   a browser.
2. Click "Import
   replies" and pick
   your CSV file.
   Its first row needs
   Name and the days.
   Fill the cells with
   "Free" or "Busy".
3. If someone must
   come, choose them
   from the menu.

Before you use it:
- Data stays in this
  computer's browser.
  Nothing is uploaded.
- Blank or unclear
  replies don't count
  as free. They are
  listed separately.
- If someone replies
  twice, the later one
  counts.
```

**② Ask your friend to do three things. Try not to help.**

1. Follow the guide and import the replies.
2. Pick a friend who must come.
3. Tell you which day to choose.

**③ Note where they stop.** Write down buttons they couldn’t find or words that confused them. Test cases can’t show you this.

**④ Improve the page, then run all six cases again.** When they pass, give your friend the new version.

<details markdown="1">
<summary>Can I see my friend’s replies?</summary>

No. The data stays in their own browser. It isn’t sent to you or uploaded.

</details>

## 📦 Look back: how much has this folder grown?

<table align="center">
<thead><tr><th scope="col">Station</th><th scope="col">What you added</th><th scope="col">What it solved</th></tr></thead>
<tbody>
<tr><td>B1</td><td><code>plan.txt</code>, a draft</td><td>You can say what you want</td></tr>
<tr><td>B2</td><td>A rules file, <code>check-dinner</code></td><td>No more repeating yourself</td></tr>
<tr><td>B3</td><td>Import, a connector</td><td>No more copying cell by cell</td></tr>
<tr><td>B4</td><td><code>flow.md</code></td><td>You ask once, and it’s done</td></tr>
<tr><td>B and C shared</td><td><code>check.py</code>, a stop condition</td><td>It checks and fixes its own work</td></tr>
<tr><td>B5</td><td><code>cases.csv</code>, <code>guide.txt</code></td><td>Other people can use it</td></tr>
</tbody>
</table>

You can follow the same order with a different idea. For practice, try the [expense tracker](../../examples/ledger/README.en.md), or pick a problem of your own.

<a id="three-questions-before-you-grant-more-access"></a><a id="exercise-8-hand-it-to-someone-else"></a><a id="remember-only-this-production-safety-loop"></a><a id="follow-the-safety-ladder-first"></a>
## 🔑 Want it to do more? Ask three questions first

- **What can it reach?** One more folder or one more account counts.
- **Where can I see what it did?** Logs, test results and the previous version of a file all help.
- **How do I undo a mistake?**

If you can’t answer one of them, keep the permissions you have. After an assistant upgrade, run the six cases again too, then see [whether you can shorten the rules](../../stages/review-and-trim.en.md#trim).

<a id="github-practice"></a><a id="optional--work-on-the-code-together"></a><a id="-three-core-terms-first"></a><a id="put-online"></a><a id="exercise-1-put-the-project-on-github"></a><a id="cli-10"></a><a id="hands-on-exercise-cli-10-give-a-pr-one-more-read-only-checker"></a><a id="plan-first"></a><a id="exercise-2-ask-github-to-run-the-tests-too"></a><a id="exercise-3-read-the-plan-before-you-say-yes"></a><a id="run-the-flow"></a><a id="exercise-4-let-it-finish-then-take-over"></a><a id="open-pr"></a><a id="exercise-5-open-a-pr-and-confirm-the-check-really-works"></a><a id="you-decide"></a><a id="exercise-6-you-decide-whether-to-merge"></a><a id="cli-11"></a><a id="hands-on-exercise-cli-11-read-the-receipt-for-one-run"></a><a id="exercise-7-keep-a-receipt"></a><a id="cli-12"></a><a id="exercise-7-how-long-did-it-take-with-the-assistant"></a><a id="hands-on-exercise-cli-12-safely-hand-a-skill-to-a-teammate"></a><a id="ai-in-ci"></a><a id="optional-let-ai-look-at-the-pr-too"></a><a id="cli-9"></a><a id="-playbook-4-dispatching-subagents-for-independent-tasks"></a><a id="hands-on-exercise-cli-9-connect-only-one-mcp-server"></a><a id="verify-list"></a><a id="borrow-accounts"></a><a id="hand-it-to-someone-else"></a><a id="ledger-options"></a><a id="optional--test-a-different-project"></a>
### What else would you like to learn?

- [Work with others on GitHub](github-lab.en.md). Tests run automatically on every change, and you decide what to accept.
- [How two assistants divide the work](../../resources/coding-agent-reference.en.md#track-b-start) · [Subagent cookbook](../../resources/subagent-cookbook.en.md)
- [Compare multiple runs](../../stages/07-multi-agent-production.en.md)
- <a id="from-your-phone"></a>[Leave your computer and follow along on your phone](../../resources/coding-agent-reference.en.md#from-your-phone)

## 📖 Want to know more? These are all free

Pick just one to start. For the paper, the abstract at the top is enough.

<table align="center">
<thead><tr><th scope="col">You might wonder</th><th scope="col">Try this</th></tr></thead>
<tbody>
<tr><th scope="row">Where do test cases come from?</th><td>Article: <a href="https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents">Anthropic: Demystifying evals for AI agents</a><br>Start with “Going from zero to one”.</td></tr>
<tr><th scope="row">Can test cases run by themselves?</th><td>GitHub: <a href="https://github.com/promptfoo/promptfoo#readme">promptfoo’s getting started guide</a><br>Write the cases in a text file and run them all at once.</td></tr>
<tr><th scope="row">People say an assistant is great. How was it tested?</th><td>Paper: <a href="https://arxiv.org/abs/2310.06770">SWE-bench</a><br>It uses 2,294 real issues from 12 open-source projects as test cases.</td></tr>
</tbody>
</table>

<small>Checked · 2026-12-30 UTC</small>

<a id="b5-resources"></a>
## 🎯 Curated projects

Stars show this course’s recommendations. Start with five-star entries.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI tools and learning resources">
<table align="center">
<thead><tr><th scope="col">Group</th><th scope="col">Project / document</th><th scope="col">Rating</th><th scope="col">Use</th><th scope="col">Sources</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">Observability and evaluation</th><td><div data-field="entry"><strong><code>langfuse</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Steps, usage and scores for each run</div><div data-field="when"><strong>Use for:</strong> Viewing many runs together</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/langfuse/langfuse">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>phoenix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Recording steps and scoring runs</div><div data-field="when"><strong>Use for:</strong> Watching runs locally</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/Arize-ai/phoenix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>helicone</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Requests pass through it, so see where data goes</div><div data-field="when"><strong>Use for:</strong> Recording every model call</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/Helicone/helicone">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>promptfoo</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Writing test cases and running them automatically</div><div data-field="when"><strong>Use for:</strong> Seeing if a change made results worse</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/promptfoo/promptfoo">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">Sharing Skills/plugins</th><td><div data-field="entry"><strong>Claude Code Plugins</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Structure, installation and marketplaces</div><div data-field="when"><strong>Use for:</strong> Packaging Skills for Claude Code</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://code.claude.com/docs/en/plugins/overview">Official docs</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> The official plugin directory</div><div data-field="when"><strong>Use for:</strong> Finding real examples</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers-marketplace</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> The least a plugin marketplace needs</div><div data-field="when"><strong>Use for:</strong> Making your own plugin list</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/obra/superpowers-marketplace">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Directories and complete examples</th><td><div data-field="entry"><strong><code>awesome-mcp-servers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> Browse by category, then check each source</div><div data-field="when"><strong>Use for:</strong> Tools the official lists don’t have</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/wong2/awesome-mcp-servers">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>Read:</strong> How Skills, rules and steps fit together</div><div data-field="when"><strong>Use for:</strong> A complete example after this stop</div></td><td><div data-field="sources"><strong>Source:</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>

<a id="a3-check"></a>

<a id="-track-a-completion-check"></a>

<a id="b5-check"></a>

## ✅ Track B completion check

- [ ] All six cases pass, and I ran them again after my last change.
- [ ] My friend found the right day with the page, without asking me.
- [ ] I can explain what testing, evaluation and review each do.

Pick a direction for what comes next.

- To use the whole flow at work, do the [Capstone](../../CAPSTONE.en.md#track-a-project), with quotes and a weekly report.
- To have an assistant operate web pages, see [Operate web pages (optional)](../../stages/08-agent-interfaces.en.md).
- To write an assistant of your own, start with [C1](../../stages/03-tool-use-and-hello-agent.en.md).
