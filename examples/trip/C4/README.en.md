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
| `test.py`, `test_anthropic.py` | Check the programs without a model |

It tests the assistant in `../C2` and records the one in `../C3`, so keep the three folders together.

## How do I run it?

Open a terminal with [`.venv` active](../../../resources/setup-guide.en.md#stage-3) and start from the project root.

```powershell
cd examples/trip/en/C4
python -m pip install -r requirements.txt
python demo.py
```

`python demo.py 2` takes out “Do not guess”. `python demo.py 3` adds “Include the time and place”. See which question changed.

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

## Something looks different?

| What you see | Try this first |
|:--|:--|
| The score changes by one each time | Small models do that. Test twice more and only fix the question that fails often |
| “wrong notice” | Change how it searches, or make the heading in the notice clearer. The rules are not the cause |
| “wrong answer”, but it looks right | It used other words. Open `cases.json` and add that wording to `must say` |
| An error after you edit `cases.json` | Put a comma between questions, but not after the last one |
| `No module named 'search'` or `'plan'` | The `C2` or `C3` folder is missing or was moved |
| `Connection error` | Ollama is not running |

To use your own questions, see [Let one real friend use it](../../../stages/07-multi-agent-production.en.md#-recommended-mini-project-let-one-real-friend-use-it).
