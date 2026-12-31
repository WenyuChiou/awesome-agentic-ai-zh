# C4 — Your friends want to use it. Is it still right with other questions?

> [繁體中文](./07-multi-agent-production.md) | [简体中文](./07-multi-agent-production.zh-Hans.md) | **English**

> [← Shared by B and C](review-and-trim.en.md) · **Track C · Build your own agent** · Next: [Capstone](../CAPSTONE.en.md#track-b-project)

<a id="c4--agent-production-engineering-testable-observable-stoppable-and-recoverable"></a>
<a id="stage-7--agent-production-engineering-testable-observable-stoppable-and-recoverable"></a>
<!-- freshness: canonical=stages/07-multi-agent-production.md; verified_on=2026-12-16; scope=evals,observability,human-approval,persistence,recovery,orchestration,resources; max_age_days=90 -->

Your assistant checks the weather, reads the notices, follows a plan and asks before it sends. When you use it yourself, all goes well.

Your friends ask other things: “Can I bring lunch?” “Can I bring my dog?” You can’t ask every question again by hand each time you change something.

So first, **write a test with six questions** and rerun it after every change.

```text
✓  What time does Starlight Hall
   open on Sunday?
    Starlight Hall opens at 9 am
    on Sundays.
...
✗ wrong answer  Does Starlight Hall
   have guided tours on Sunday?
    The notice does not specify
    guided tours on Sunday.
✓  How much is a ticket to
   Starlight Hall?
    The notices do not mention
    the cost...
......
5/6 passed
```

Then **keep a record**, so you can find the step that went wrong. Last, make sure that **a power cut and a rerun never send a message twice**. Nothing goes online yet. First make sure it is steady enough for other people to use. You can [start right away](#stage7-practice).

<a id="-what-this-stop-does-start-here"></a>

## 📌 Learning goals

- Write a set of test questions and run it after every change, instead of going by feel.
- Look at the result and the process separately, so you know what to change.
- Use a record to find which step failed and which one is slowest.
- Run it again after an interruption, and each friend still gets just one message.

## 🚪 Entry requirements

Finish [C1](03-tool-use-and-hello-agent.en.md), [C2](06-memory-rag.en.md), [C3](04-agent-frameworks.en.md) and the [first](harness-and-loop.en.md) and [second](review-and-trim.en.md) pages shared by B and C. Keep your `my_search.py` from C2 and `my_plan.py` from C3. They are what you test here.

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

**Time**: about 2 to 3 hours for exercises 1–3. Pick optional ones only if they interest you.

The **local version** uses Ollama, so **the API cost is `$0`**. Exercises 1–3 use the same models as C2, with nothing new to download.

The **cloud version** uses Claude Haiku 5.5 and is optional. It costs `$0.10 / $0.50` per million input and output tokens. Set aside `$0.01` for one run of six questions. Finding the notices still uses Ollama on your computer.

Some exercises in “Want more practice?” need another model, a download of about 4 GB. Each one states its own cost and budget.

<small>[Standard rates](https://platform.claude.com/docs/en/about-claude/pricing) checked · 2026-12-22 UTC</small>

</details>

<a id="-meet-the-core-terms-first"></a>
<a id="-meet-nineteen-core-terms-first"></a>
## 🧩 Seven core terms first

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>When</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">In this chapter</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" nowrap>Test after a change</th><td nowrap><strong>Evaluation / Eval</strong></td><td>Test it again and again with the same questions and the same standard.</td><td>Six questions, run after every change.</td></tr>
<tr><td nowrap><strong>Outcome</strong></td><td>Whether the final answer is right.</td><td>Does it say “9 am”?</td></tr>
<tr><td nowrap><strong>Trajectory</strong></td><td>How it got there.</td><td>Did it find the right piece of the notice?</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>Find the mistake</th><td nowrap><strong>Trace</strong></td><td>What each step did, how long it took and where it failed.</td><td>One line per step, saved in <code>my_record.jsonl</code>.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Carry on after a break</th><td nowrap><strong>Recovery</strong></td><td>Where to pick up after something goes wrong.</td><td>The power goes out at the second friend. The rerun carries on.</td></tr>
<tr><td nowrap><strong>Idempotency</strong></td><td>Doing something twice has the same result as doing it once.</td><td>Each message has a number. If it was sent, skip it.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>Hand it over</th><td nowrap><strong>Deploy</strong></td><td>Put it where other people can use it.</td><td>Give it to friends only after everything above passes.</td></tr>
</tbody>
</table>
</div>

<a id="agent-harness"></a>
<a id="-graph-engineering--arrange-steps-loops-and-approvals-into-a-complete-route"></a>

## 📚 Required reading

Start with the first one. Look at the other two as you go.

1. <a href="https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents">Demystifying evals for AI agents</a> ⭐⭐⭐⭐⭐ — See why the result and the process are graded separately.
2. <a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter12/Chapter12-Agent-Performance-Evaluation.md">Hello-Agents, chapter 12</a> ⭐⭐⭐⭐⭐ — Section 12.1 is enough to start.
3. <a href="https://docs.langchain.com/oss/python/langgraph/interrupts">LangGraph Interrupts</a> ⭐⭐⭐⭐⭐ — For exercise 3. See why some work runs twice when you pause and carry on.

<a id="-four-release-steps-eval--observability--approval--recovery--deploy"></a>
## 🛠 Hands-on exercises

<a id="stage7-practice"></a>
The files are in `examples/trip/en/C4`. Open a terminal with [`.venv` active](../resources/setup-guide.en.md#stage-3), go to the folder where you can see `examples`, and run these two lines.

```powershell
cd examples/trip/en/C4
python -m pip install -r requirements.txt
```

<a id="core-exercise-1-eval"></a>
### Exercise 1: Write six questions and run them after every change

**① Look at three test results, with no model yet.** The answers came from a real model and were saved in advance. The grading runs for real.

```powershell
python demo.py
python demo.py 2
python demo.py 3
```

The first time, 5 pass. It found the notice about tours, then said the tours were not mentioned. The second time, the rules lose “Do not guess” and the sentence after it. **It is still 5, but a different question fails**: no notice mentions dogs, and it made up a rule about pets.

The total alone looks the same. What matters is **which question changed**. The third time all six pass, with one more sentence in the rules. You will try that yourself in ④.

**② See what a question looks like.** Open `cases.json`. Each question has three parts.

- **`question`**: something a friend might ask.
- **`must say`**: the answer must contain at least one of these. This is the outcome.
- **`found in`**: the piece of the notice it should find. This is the trajectory.

The notices say nothing about two of the six. “Not mentioned” is the right answer there. Making something up gets no credit.

**③ Write your own grader.** Copy your program and the notices from C2.

```powershell
cp ../C2/my_search.py .
cp -r ../C2/notices .
```

If you didn’t keep yours, use `cp ../C2/search.py my_search.py` as the first line.

Add `my_exam.py` and paste this.

```python
import json
from pathlib import Path

from openai import OpenAI

from my_search import RULES, search

cases = json.loads(Path("cases.json").read_text(encoding="utf-8"))
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


def answer(rules, found, question):
    reply = client.chat.completions.create(
        model="qwen2.5:3b",
        temperature=0,
        messages=[
            {"role": "system", "content": "\n\n".join([rules, *found])},
            {"role": "user", "content": question},
        ],
    )
    return reply.choices[0].message.content


def grade(case, found, reply):
    titles = [chunk.split("\n")[0] for chunk in found]
    if case["found in"] and case["found in"] not in titles:
        return "wrong notice"
    text = reply.replace(" ", "").lower()
    if not any(words.replace(" ", "").lower() in text for words in case["must say"]):
        return "wrong answer"
    return ""


def exam(rules):
    right = 0
    for case in cases:
        found = search(case["question"])
        reply = answer(rules, found, case["question"])
        wrong = grade(case, found, reply)
        if not wrong:
            right += 1
        print("✗ " + wrong if wrong else "✓", case["question"])
        print("   ", reply)
    print(f"{right}/{len(cases)} passed")


exam(RULES)
```

Run `python my_exam.py`. Your score may differ by one. Write down which question fails.

- **`answer`** works as in C2: the rules plus the pieces it found, then the question.
- **`grade`** first checks whether it found the right piece, then the answer. For **wrong notice**, change how you search. For **wrong answer**, change the rules.
- **Spaces and capitals don’t count.** The code removes spaces and ignores case, so `9 AM` and `9am` both pass.

**④ Change one sentence and test again.** For the tours question it found the right piece but did not use it. Replace the last line, `exam(RULES)`, with this.

```python
exam(RULES + " If the notices give a time or place, include it.")
```

In our test all six passed. Check the questions that were right before as well. **Did any of them get worse?**

**⑤ Add a question of your own.** Follow the format in `cases.json`, add one and test again. Whenever a friend’s question trips it up, add that one too.

- **`must say`** can hold several wordings, such as `["not allowed", "cannot"]`. One match is enough.
- **`found in`** takes “notice name | heading”. Leave it empty if the notices don’t cover it.

**Tests miss things too.** Look at the lunch question in `python demo.py 3`. The answer says nothing is mentioned about the exhibition rooms, but the notice says no food there. It passed, as `must say` only has `courtyard`. Try `No food` and rerun the demo: now it fails. Then put `courtyard` back.

Stuck? Compare with `starter.py`. It also remembers your last score and tells you which question got better or worse.

<a id="core-exercise-2-observability"></a>
### Exercise 2: Keep a record and see which step went wrong

One run of the C3 assistant takes five steps. When the result looks odd, the draft alone won’t tell you which step to blame.

Copy the `my_plan.py` you wrote in C3.

```powershell
cp ../C3/my_plan.py .
```

If you didn’t keep it, run `python record.py` for this exercise and read the finished version.

**① Write one line after every step.** Add `my_record.py`.

```python
import json
import time

from my_plan import QUESTION, do, make_plan, write


def record(name, function, *args):
    line = {"step": name}
    start = time.perf_counter()
    try:
        line["result"] = function(*args)
        return line["result"]
    except Exception as problem:
        line["error"] = str(problem)
        raise
    finally:
        line["seconds"] = round(time.perf_counter() - start, 1)
        print(line)
        with open("my_record.jsonl", "a", encoding="utf-8") as file:
            file.write(json.dumps(line, ensure_ascii=False) + "\n")


notes = []
for step in record("Write the plan", make_plan, QUESTION):
    notes.append(record(step, do, step))
record("Write the draft", write, notes)
```

Run `python my_record.py` and you will see five lines. Which step is slowest? Usually the two that ask the model.

- **`record`** calls the function for you, so it can time the step and write it down. These lines are a trace.
- **`*args`** passes on whatever the function needs, unchanged.
- **`finally`** writes a line whether the step works or fails.
- **`raise`** passes the error on, so the program still stops.

**② Break one thing on purpose, then find it in the record.** In the `my_plan.py` you just copied, change `"Sunday": 10` to `"Sunday": 90` and rerun `my_record.py`.

The draft may still look fine or have an odd reason. In the record, the “Check weather: Sunday” line already says rain is likely. **The problem is in the data, so don’t touch the rules you give the model.** Change it back to `10` afterwards.

**③ Now try a real failure.** Quit Ollama and run it again. On Windows or a Mac, click the Ollama icon in the taskbar or menu bar and choose Quit.

You will see a long message. If the last line says `Connection error`, that is right. Open `my_record.jsonl`: the last line has an “error” too. Then start Ollama again.

The record keeps your questions and what was found. Before you hand this to friends, tell them what it saves. Keep passwords and phone numbers out.

<a id="core-exercise-3-approval-checkpoint-and-recovery"></a>
<a id="stage7-send"></a>
### Exercise 3: Lose power, run it again, send only once

You approved the draft and it goes to three friends. At the second one, the power goes out. What happens when you run it again?

**① First write one that gets it wrong.** Add `my_send.py`. Nothing is really sent. It only writes to `outbox.txt`.

```python
import json
import sys
from pathlib import Path

FRIENDS = ["Ann", "Leo", "Mia"]
TEXT = "Let's go stargazing at Starlight Hall on Sunday at 7 pm!"
OUTBOX = Path("outbox.txt")
PROGRESS = Path("my_sent.json")


def read(file):
    return file.read_text(encoding="utf-8") if file.exists() else ""


def send(friend):
    with OUTBOX.open("a", encoding="utf-8") as file:
        file.write(f"{friend} | {TEXT}\n")


done = json.loads(read(PROGRESS) or "[]")
for friend in FRIENDS:
    if friend in done:
        continue
    send(friend)
    if "crash" in sys.argv and friend == "Leo":
        sys.exit("Power cut! This one was sent, but not written down yet")
    done.append(friend)
    PROGRESS.write_text(json.dumps(done, ensure_ascii=False), encoding="utf-8")

for friend in FRIENDS:
    print(friend, "got", read(OUTBOX).count(friend), "message(s)")
```

Let it stop halfway, then run it again.

```powershell
python my_send.py crash
python my_send.py
```

Ann and Mia got 1 each. **Leo got 2.** The message went out but was not written down yet, so the rerun thought it had never been sent.

**② Give every message a number.** Replace `send` with this.

```python
def send(friend):
    number = f"stars-{friend}"
    if f"{number} | " in read(OUTBOX):
        print(friend, "already sent, skipped")
        return
    with OUTBOX.open("a", encoding="utf-8") as file:
        file.write(f"{number} | {TEXT}\n")
```

Delete `outbox.txt` and `my_sent.json`, then run the two lines from ① again. This time everyone gets 1.

![Without a number, the power goes out right after the message to Leo, and the rerun sends it again, so Leo gets two. With a number on each message, the rerun sees it was sent, skips it and goes on to the next friend, so Leo gets one.](../resources/diagrams/trip-send-once.en.png)

**Why not write it down first, then send?** If the power goes out in between, Leo gets nothing at all. A number is safer.

**Who checks the number when you send for real?** Here you look in your own `outbox.txt`. For real email or payments, the service checks it for you. Look for “Idempotency Key” in its docs when you choose one.

`my_graph.py` from C3 has the same problem. If the power goes out right after sending, LangGraph runs that whole node again, so its `send` needs a number too.

The finished versions are `record.py` and `send_once.py`. Before you run `send_once.py`, delete your own `outbox.txt`. To start over, delete `progress.json` too.

<details markdown="1">
<summary>Something looks different? Check these first</summary>

- **`No module named 'my_search'` or `'my_plan'`**: your terminal is not in `examples/trip/en/C4`, or you haven’t copied the file.
- **Every question about a notice says “wrong notice”**: the `notices` folder wasn’t copied.
- **It looks right but says “wrong answer”**: it used other words. Add that wording to `must say`.
- **The score changes by one each time**: small models do that. Test the same rules twice more, and only fix the question that fails often.
- **An error after you edit `cases.json`**: put a comma between questions, but not after the last one.
- **2 messages even without crash**: the old `outbox.txt` is still there. Delete both files and try again.
- **cmd does not know `cp`**: copy the files in File Explorer instead.
- **`Connection error`**: Ollama is not running.
- **Still stuck?** Read the [README](../examples/trip/C4/README.en.md) for C4.

</details>

<details markdown="1">
<summary>Want to test a cloud model? (Anthropic, set aside <code>$0.01</code>)</summary>

Set `ANTHROPIC_API_KEY` as in the [key setup example](../examples/README.en.md#cloud-key), then run this line. Finding the notices still uses Ollama on your computer, so start it first.

```powershell
python starter_anthropic.py
```

The questions and the grading are the same, so you can compare the two models directly. The questions and the pieces it finds go to Anthropic.

To check the programs without a model or a key, run `python test.py` and `python test_anthropic.py`. Look for `all pass`.

</details>

<a id="core-exercise-4-deploy"></a>
## 🚀 Four checks before you hand it to friends

Go from top to bottom. If one fails, don’t hand it over yet.

<div class="reader-reference-table" align="center" markdown="1">

| Order | Ask yourself | What you need |
|:---|:---|:---|
| 1. **Test** | After a change, is everything that was right still right? | This score and the last one |
| 2. **Record** | If a friend says it looks odd, can you find the step? | One line for each step |
| 3. **Stop** | Does it ask before it sends, pays or deletes? After a break, could it do something twice? | Your approval from C3 and the numbers from exercise 3 |
| 4. **Deploy** | If it breaks, how do you turn it off or go back? | A way to stop it and the old files |

</div>

On your own computer, closing the terminal stops it. Before you change the rules, keep a copy of `my_search.py`. That copy is your old version.

For more users, the [full checklist on the reference page](../resources/agent-build-reference.en.md#production-checklist) shows what proof to keep at each step.

<a id="-recommended-mini-project-a-research-assistant-with-a-receipt"></a>
<a id="-mini-project-did-the-research-assistant-send-it-twice"></a>
## 🎒 Recommended mini-project: Let one real friend use it

1. Pick the version you filled with your own data in C2 or C3.
2. Write five questions first. At least one should not be covered by your data.
3. Sit next to a friend and let them ask five questions. Only watch. Don’t help. Far away? Share the C2 one as a [chat page](../examples/trip/C4/README.en.md#chat-page).
4. When an answer is wrong, find the step in the record or “Found in” and add that question to your test.
5. Keep going until old and new questions pass, then ask your friend to try again.

It is best not to let it send anything for your friend yet. Save messages to a file, read them, and send them yourself. Keep your friend’s personal details out of the questions and the record.

<a id="-advanced-options-keep-the-entrances-visible"></a>
<a id="core-exercise-1-check-an-agent-with-evals"></a>
<a id="core-exercise-2-see-what-happens-inside-an-agent"></a>
<a id="core-exercise-3-pause-save-and-continue-safely"></a>
<a id="core-exercise-4-put-an-agent-behind-fastapi-and-docker"></a>
## 🔎 Want more practice? Pick just one

All optional. Each has its own guide, and tests that need no model.

<a id="option-a-multi-agent-debate"></a><a id="option-b-streaming-and-prompt-caching"></a>
<table align="center">
<thead><tr><th scope="col">You may wonder</th><th scope="col">Exercise</th></tr></thead>
<tbody>
<tr><th scope="row">With more questions, how do I compare two versions?</th><td><a href="../examples/stage-7/02-eval/README.en.md">Ask each question several times and find the one that got worse</a></td></tr>
<tr><th scope="row">How many tokens does each step use?</th><td><a href="../examples/stage-7/03-observability/README.en.md">Record time, tokens and errors</a></td></tr>
<tr><th scope="row">How do approval, saving and recovery work together?</th><td><a href="../examples/stage-7/06-safe-execution/README.en.md">Stop, save, then carry on safely</a>, with no model</td></tr>
<tr><th scope="row">How can friends use it from a web address?</th><td><a href="../examples/trip/C4/README.en.md#chat-page">Make a chat page and send them the link</a></td></tr>
<tr><th scope="row">What if it should stay on all the time?</th><td><a href="../examples/stage-7/05-deploy/README.en.md">Put it in FastAPI and Docker</a></td></tr>
<tr><th scope="row">The wait is long. Can it show words as it goes?</th><td><a href="../examples/stage-7/04-sdk-advanced/README.en.md">Streaming and prompt caching</a></td></tr>
<tr><th scope="row">Do two assistants that argue get better answers?</th><td><a href="../examples/stage-7/01-multi-agent-debate/README.en.md">Two debate and a third decides</a></td></tr>
</tbody>
</table>

<a id="-agent-benchmark-landscape-how-to-read-it-not-just-the-leaderboard---reward-hacking-warning"></a>
<a id="-advanced-options"></a>
<a id="-agent-harness-prepare-the-safe-workspace"></a>
<a id="-agent-loop-act-observe-then-decide"></a>
<a id="-approval-checkpoint-resume-and-recovery-stop-then-continue-safely"></a>
<a id="-complete-production-route-eval--observability--approval--recovery--deploy"></a>
<a id="-entry-conditions"></a>
<a id="-eval-state-what-good-means-then-decide-how-to-grade"></a>
<a id="-harness-loop-graph-and-eval-how-they-work-together"></a>
<a id="-how-to-read-an-agent-benchmark"></a>
<a id="-observability-see-which-step-failed"></a>
<a id="-what-is-the-difference-between-openrouter-pi-opencode-orca-and-qm"></a>
<a id="-what-this-stage-does-start-here"></a>
<a id="-workflow-graph-know-where-to-go-at-a-branch"></a>
<a id="option-a-two-agents-debate-a-third-judges"></a>
<a id="option-b-show-the-answer-while-checking-the-cache"></a>
<a id="the-8-core-components-of-a-harness"></a>
<a id="the-five-layer-engineering-split-prompt--context--harness--loop--graph"></a>
## 📖 Want to know more?

<table align="center">
<thead><tr><th scope="col">What happened</th><th scope="col">Read next</th></tr></thead>
<tbody>
<tr><th scope="row">You want better test questions</th><td><a href="../resources/agent-build-reference.en.md#eval-parts">Reference page: write and compare tests</a></td></tr>
<tr><th scope="row">You saw a leaderboard. Can you trust it?</th><td><a href="../resources/agent-build-reference.en.md#benchmarks">Reference page: how to read a leaderboard</a></td></tr>
<tr><th scope="row">You don’t want to run a server</th><td><a href="../resources/agent-build-reference.en.md#hosted-agents">Reference page: let a provider host it</a></td></tr>
<tr><th scope="row">You want several assistants to share the work</th><td><a href="../resources/agent-build-reference.en.md#agent-patterns">Reference page: one agent or several?</a></td></tr>
<tr><th scope="row">You worry it may do something dangerous</th><td><a href="../resources/agent-security.en.md">Agent security basics</a></td></tr>
<tr><th scope="row">Could it get worse after launch?</th><td><a href="https://www.langchain.com/state-of-agent-engineering">LangChain’s survey, late 2026</a>. 87% test with evals. Only 12% are very confident they would quickly notice it getting worse</td></tr>
</tbody>
</table>

<a id="-featured-projects"></a>
<a id="-featured-projects-templates--sdks--tool-collections"></a>
## 🎯 Curated projects

> Stars show our reading advice for this chapter, not GitHub stars. Start with five stars.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Curated projects and learning resources" data-stage-projects="true">
<table align="center">
  <thead><tr><th scope="col">Category</th><th scope="col">Project</th><th scope="col">Recommendation</th><th scope="col">Start here</th><th scope="col">Status / license</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Tests</th><td><a href="https://github.com/promptfoo/promptfoo">promptfoo</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>When you have more questions, run them here and read the comparison table.</td><td>MIT</td></tr>
    <tr><td><a href="https://adk.dev/evaluate/">Google ADK: evaluation</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>See how it checks the answer and the tools used together.</td><td>Official docs</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Records</th><td><a href="https://github.com/langfuse/langfuse">Langfuse</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>For viewing every step on a web page.</td><td>MIT, except enterprise folders such as <code>ee/</code></td></tr>
    <tr><td><a href="https://github.com/Arize-ai/phoenix">Arize Phoenix</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>For viewing records on your own computer.</td><td>ELv2. You may not offer it to others as a hosted service</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>Carrying on</th><td><a href="https://github.com/temporalio/sdk-python">Temporal Python SDK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>For work that runs for days and must survive a break.</td><td>MIT. Needs a separate Temporal service</td></tr>
  </tbody>
</table>
</div>

More projects and docs are on the [reference page](../resources/agent-build-reference.en.md#projects).

<small>Project status and licenses checked on 2026-12-16 UTC.</small>

<a id="-self-check-after-stage-7"></a>
## ✅ Self-check after C4

- [ ] I changed one sentence in the rules and can say which question got better or worse.
- [ ] When the notices don’t cover something, it says so and doesn’t make it up.
- [ ] From the record, I can tell bad data from a bad draft.
- [ ] After a power cut and a rerun, all three friends got just one message.
- [ ] It asks me before sending. I know how to turn it off, and I kept the old version.

Your trip assistant is done, and you have two programs. To ask whatever comes to mind, use `my_agent.py` from C2, which remembers your preferences. To write a message step by step and send it only after you agree, use `my_graph.py` from C3.

<a id="stage7-show"></a>
**Want to show it to someone? Keep these three things.**

1. **Test results before and after a change.** Same questions, and which one got fixed.
2. **How you found one mistake.** Paste that line of the record and note what you changed.
3. **How it stops before sending.** Two screenshots: it waits for you, and each friend still has 1 message after a rerun.

Put them at the top of your README. Take out keys and friends’ details first.

Here is where you can go next.

- **Build one of your own**: make a price comparison tool in the [Capstone](../CAPSTONE.en.md#track-b-project). The test questions and “a rerun does nothing twice” both come in handy there.
- **See a full travel assistant**: read <a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter13/Chapter13-Intelligent-Travel-Assistant.md">Hello-Agents, chapter 13</a>. It has maps, a web page and several assistants sharing the work.
- **Go deeper**: try the electives [Advanced design](07.5-advanced-agentic-concepts.en.md) and [Operate web pages](08-agent-interfaces.en.md). To do it all again on another topic, follow [7 steps to a paper-reading assistant](../walkthroughs/build-first-agent-in-7-steps.en.md), which uses a paid API.
