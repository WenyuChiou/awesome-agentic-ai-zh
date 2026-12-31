# Weekend trip assistant · C3 follows a plan

> [繁體中文](./README.md) | [简体中文](./README.zh-Hans.md) | **English**

[Back to C3](../../../stages/04-agent-frameworks.en.md#stage4-practice)

“I want to go stargazing at Starlight Hall. Saturday or Sunday?” That needs a notice and the weather for two days. The assistant lists the steps, your program does them one by one, and it writes a draft. It sends only after you agree.

Starlight Hall, its notices and the chance of rain are made up for practice.

The English files are in `examples/trip/en/C3`.

| File | What it does |
|:--|:--|
| `demo.py` | Shows every step without a model |
| `plan.py` | The version you write by hand. Exercise 2 looks like this when finished |
| `starter.py` | Local version, with Ollama and LangGraph. Exercise 3 looks like this when finished |
| `starter_anthropic.py` | Cloud version, with Anthropic. Finding the notices still uses Ollama |
| `loop.py` | Checks its own draft, three tries at most. Used in [the shared page for B and C](../../../stages/harness-and-loop.en.md#for-track-c) |
| `test.py`, `test_anthropic.py` | Check the programs without a model |

It finds the notices with `search.py` from `../C2`, so keep the two folders together.

## How do I run it?

Open a terminal with [`.venv` active](../../../resources/setup-guide.en.md#stage-3) and start from the project root.

```powershell
cd examples/trip/en/C3
python -m pip install -r requirements.txt
python demo.py
```

In `python demo.py 2`, the model adds a step called “Book tickets”. Your program doesn’t know that step, so it skips it.

### Local version (Ollama, API cost `$0`)

Start Ollama first. The models are the same as in C2, so you may have them already.

```powershell
ollama pull qwen2.5:3b
ollama pull qwen3-embedding:0.6b
python starter.py
python starter.py y
```

The first run stops at the draft. Add `y` to send it, or `n` not to. Messages are saved in `outbox.txt`. Nothing is really sent. If the power goes out right after sending, a rerun may send it twice. C4 stops that by numbering each message.

Progress is saved in `progress.db`, so you can close the window and carry on later. To start over, delete both files.

### Cloud version (Anthropic, set aside `$0.01` for one run)

Claude Haiku 5.5 costs `$0.10 / $0.50` per million input and output tokens. Set aside `$0.10` for ten runs, enough for the whole station. First set `ANTHROPIC_API_KEY` as in the [key setup example](../../README.en.md#cloud-key), and start Ollama too.

```powershell
python starter_anthropic.py
python starter_anthropic.py y
```

Your question and the pieces it finds go to Anthropic. Don’t put anything private in them.

## Something looks different?

| What you see | Try this first |
|:--|:--|
| The plan is empty, or a step wasn’t done | Run it again. If it stays the same, make the question clearer |
| The plan has an odd extra step | Models sometimes copy the example. Change `PLANNER` in `plan.py` |
| It says no draft is waiting | Run `python starter.py` first |
| The draft doesn’t give a time | Small models often leave it out. Run `python loop.py` to see it fixed |
| `No module named 'search'` | The `C2` folder is missing or was moved |
| `Connection error` | Ollama is not running |

To use it for your own plans, see [Switch to three steps of your own](../../../stages/04-agent-frameworks.en.md#-recommended-mini-project-your-own-three-steps).
