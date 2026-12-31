# Weekend trip assistant · C4 passes the test

> [繁體中文](./README.md) | [简体中文](./README.zh-Hans.md) | **English**

[Back to C4](../../../stages/07-multi-agent-production.en.md#stage7-practice)

Your friends are about to use the assistant. First give it six questions, then keep a record of every step. Last, make sure a power cut and a rerun never send a message twice.

Starlight Hall, Moonriver Hall and the three friends are made up for practice.

The English files are in `examples/trip/en/C4`.

| File | What it does |
|:--|:--|
| `cases.json` | Six questions. You can add your own |
| `demo.py` | Compares three test results without a model |
| `starter.py` | Local grader, with Ollama. Exercise 1 looks like this when finished. It also compares with your last score |
| `starter_anthropic.py` | Cloud version. Tests Anthropic with the same questions |
| `record.py` | Writes one line per step. Exercise 2 looks like this when finished |
| `send_once.py` | Sends once, even after a power cut. Exercise 3 looks like this when finished |
| `web.py` | Optional chat page. The [steps below](#chat-page) end up like this. It uses the original rules |
| `test.py`, `test_anthropic.py` | Check the programs without a model |

It tests the assistant in `../C2` and records the one in `../C3`, so keep the three folders together.

## How do I run it?

Open a terminal with [`.venv` active](../../../resources/setup-guide.en.md#stage-3) and start from the project root.

```powershell
cd examples/trip/en/C4
python -m pip install -r requirements.txt
python demo.py
```

`python demo.py 2` takes out “Do not guess”. `python demo.py 3` adds “If the notices give a time or place, include it”. See which question changed.

### Local version (Ollama, API cost `$0`)

Start Ollama first. The models are the same as in C2, so you may have them already.

```powershell
ollama pull qwen2.5:3b
ollama pull qwen3-embedding:0.6b
python starter.py
python record.py
python send_once.py crash
python send_once.py
```

To test other rules, put the whole text after the command, such as `python starter.py "You are a trip assistant..."`.

- `last.json` keeps the last score to compare with next time.
- `record.jsonl` has one line per step. `python record.py show` shows the latest run.
- `outbox.txt` and `progress.json` hold the messages sent and the progress. Delete both to start over.

### Cloud version (Anthropic, set aside `$0.01` for six questions)

Claude Haiku 5.5 costs `$0.10 / $0.50` per million input and output tokens. Set aside `$0.10` for ten runs, enough for the whole station. First set `ANTHROPIC_API_KEY` as in the [key setup example](../../README.en.md#cloud-key), and start Ollama too.

```powershell
python starter_anthropic.py
```

The questions and the pieces it finds go to Anthropic. Don’t put anything private in them.

<a id="chat-page"></a>
## Optional: make a chat page and send friends a link

Your friends don’t use a terminal, and they don’t have your files. Put the notice assistant on a chat page, and they can ask it from a phone.

This uses [Gradio](https://github.com/gradio-app/gradio). It’s free, and a few lines of Python make a web page. The model runs on your computer, so the API cost is `$0`. Allow about 30 minutes. Finish [Exercise 1](../../../stages/07-multi-agent-production.en.md#core-exercise-1-eval) first, so the folder has `my_search.py` and `notices`.

Step ④ of Exercise 1 added one sentence to the rules. Move it to the end of `RULES` in `my_search.py`, and change the last line of `my_exam.py` back to `exam(RULES)`. The test and the chat page then use the same rules.

To use your own files, put `my_exam.py`, `cases.json` and the `my_web.py` you are about to write in your own folder, next to `my_search.py` and `notices`. Then replace the test questions, and the `examples` in `my_web.py`, with yours. Use `cd` to move to that folder before you run the commands below.

### ① Open it on your own computer first

```powershell
python -m pip install "gradio>=6,<7"
```

Add `my_web.py` and paste this in.

```python
import gradio as gr
from openai import OpenAI

from my_search import RULES, search

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


def chat(question, history):
    print("Someone asked:", question)
    found = search(question)
    reply = client.chat.completions.create(
        model="qwen2.5:3b",
        temperature=0,
        messages=[
            {"role": "system", "content": "\n\n".join([RULES, *found])},
            {"role": "user", "content": question},
        ],
    )
    titles = [chunk.split("\n")[0] for chunk in found]
    return reply.choices[0].message.content + "\n\nFound in: " + ", ".join(titles)


page = gr.ChatInterface(
    chat,
    title="Trip assistant",
    examples=["Can I bring lunch to Starlight Hall?", "What time does Starlight Hall open on Sunday?", "How much is a ticket to Starlight Hall?"],
    analytics_enabled=False,
)
page.launch()
```

Start Ollama and run `python my_web.py`. In a browser, open the address it prints, usually `http://127.0.0.1:7860`. Click a question to try it.

- **`chat`** Gradio calls it once per question. It does the same work as Exercise 1.
- **`history`** What was said before. It isn’t used here, so ask a full question each time, such as “What time does Starlight Hall open on Sunday?”
- **`Found in:`** Shows friends the source too. If an answer looks odd, they can check the notice.
- **`analytics_enabled=False`** Sends no usage statistics back to Gradio.

To stop it, press Ctrl+C in the terminal.

<details markdown="1">
<summary>Want to compare the cloud version (Anthropic)?</summary>

Set aside `$0.002` per question, or `$0.04` for twenty. First set `ANTHROPIC_API_KEY` as in the [key setup example](../../README.en.md#cloud-key), and start Ollama too. It uses the notices and rules that came with the exercise, so run it in the original `C4` folder.

```powershell
python web.py cloud
```

This version runs on your own computer only. You would pay for every question a friend asks, so the program won’t open a public link for it. Your question and the notices it finds go to Anthropic. Leave out anything private.

</details>

### ② Give a friend the link

This lets other people reach the page on your computer. Check three things first.

- **It can only look things up.** Don’t connect tools that send messages, pay or change files.
- **It uses a model on your computer.** With a paid model, you pay for every question your friends ask.
- **`notices` holds only public information.** Friends can ask about everything in it.

Replace the last line, `page.launch()`, with this. The program makes a new password each time.

```python
import secrets

password = secrets.token_hex(4)
print("Username friend, password", password)
page.launch(share=True, auth=("friend", password))
```

Run it again. It also prints the password and a link ending in `gradio.live`. Send your friend the link, the username `friend` and the password, and ask them to write full questions.

The link works only while your computer and the terminal stay open. Every run makes a new link and password, so send both again. Press Ctrl+C when you’re done. [Gradio says](https://github.com/gradio-app/gradio/blob/main/guides/04_additional-features/07_sharing-your-app.md) a link lasts one week at most, and that what friends type passes through its servers but isn’t stored. Even so, ask them not to type personal details.

### ③ Add the question it got wrong

The terminal prints “Someone asked”. If an answer was poor, look at “Found in:” after it first.

- **Wrong notice**: change how you search, or make the heading in the notice clearer.
- **Right notice, wrong answer**: add a sentence to `RULES` in `my_search.py`.

Add that question to `cases.json` and run `python my_exam.py`. When old and new questions pass, start the chat page again. A question a friend really asked is more useful than one you made up.

<small>Gradio 6.34.0 · checked 2026-12-31 UTC</small>

## Something looks different?

| What you see | Try this first |
|:--|:--|
| The score changes by one each time | Small models do that. Test twice more and only fix the question that fails often |
| “wrong notice” | Change how it searches, or make the heading in the notice clearer. The rules are not the cause |
| “wrong answer”, but it looks right | It used other words. Open `cases.json` and add that wording to `must say` |
| An error after you edit `cases.json` | Put a comma between questions, but not after the last one |
| `No module named 'search'` or `'plan'` | The `C2` or `C3` folder is missing or was moved |
| `Connection error` | Ollama is not running |
| `No module named 'gradio'` | Run the Gradio install line above first |
| You typed the wrong password | Enter the username and the password again |
| No `gradio.live` link appears | A work or school network, or antivirus software, may be blocking it. Try another network, or let your friend use your computer |

To use your own questions, see [Let one real friend use it](../../../stages/07-multi-agent-production.en.md#-recommended-mini-project-let-one-real-friend-use-it).
