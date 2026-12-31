# Weekend trip assistant · C1 checks the weather itself

> [繁體中文](./README.md) | [简体中文](./README.zh-Hans.md) | **English**

[Back to C1](../../../stages/03-tool-use-and-hello-agent.en.md#trip-run)

“Is Saturday or Sunday better for a day out?” The model doesn’t know the weather, so your program looks it up first. Then the model answers.

The weather here is a set of fixed practice numbers. It has nothing to do with the real weather.

The English files are in `examples/trip/en/C1`.

| File | What it does |
|:--|:--|
| `demo.py` | Shows every step without a model |
| `starter.py` | Local version, with Ollama |
| `starter_anthropic.py` | Cloud version, with Anthropic. Same tools and checks as the local version |
| `by_hand.py` | How exercises 2 and 3 look when finished. Compare when you are stuck |
| `test.py`, `test_anthropic.py` | Check the programs without a model |

## How do I run it?

Open a terminal with [`.venv` active](../../../resources/setup-guide.en.md#stage-3) and start from the project root.

```powershell
cd examples/trip/en/C1
python -m pip install -r requirements.txt
python demo.py
```

You can add a number to `demo.py`. `python demo.py 2` asks about Friday, which has no data. `python demo.py 3` keeps looking things up and stops at the 5th time.

### Local version (Ollama, API cost `$0`)

Start Ollama first. The model is about 1.9 GB, so the first download takes a while.

```powershell
ollama pull qwen2.5:3b
python starter.py
python starter.py "What is the temperature in Taipei on Saturday?"
```

The wording changes each time. Check that it looked up both days, then that it suggests Sunday.

### Cloud version (Anthropic, set aside `$0.01` for one run)

Claude Haiku 5.5 costs `$0.10 / $0.50` per million input and output tokens. Set aside `$0.10` for ten runs, enough for the whole station. First set `ANTHROPIC_API_KEY` as in the [key setup example](../../README.en.md#cloud-key).

```powershell
python starter_anthropic.py
```

## Something looks different?

| What you see | Try this first |
|:--|:--|
| It looked up only one day, or none | Small models do that sometimes. Run it again |
| It looked up both days but suggests Saturday | Compare the two numbers yourself, then run it again |
| `Connection error` | Ollama is not running |
| `model 'qwen2.5:3b' not found` | Run `ollama pull qwen2.5:3b` first |
| It says it asked 5 times and stopped | The limit is working. See what it keeps looking up |

To use your own data, see [Switch to a tool of your own](../../../stages/03-tool-use-and-hello-agent.en.md#-recommended-mini-project-put-in-your-own-tool).
