# Weekend trip assistant · C2 looks things up and remembers

> [繁體中文](./README.md) | [简体中文](./README.zh-Hans.md) | **English**

[Back to C2](../../../stages/06-memory-rag.en.md#stage6-practice)

“What time does Starlight Hall open on Sunday?” The answer is in a notice, so your program finds that piece first and lets the model answer from it. It remembers a preference only after you agree.

Starlight Hall, Moonriver Hall and their notices are made up for practice.

The English files are in `examples/trip/en/C2`.

| File | What it does |
|:--|:--|
| `notices/` | Three notices. You can open and change them |
| `demo.py` | Shows every step without a model |
| `starter.py` | Local version, with Ollama |
| `starter_anthropic.py` | Cloud version, with Anthropic. Finding the notices still uses Ollama |
| `search.py` | Finds the notices. Exercise 2 looks like this when finished |
| `memory.py` | Saves, shows and deletes preferences |
| `by_hand.py` | How exercise 3 looks when finished. Compare when you are stuck |
| `test.py`, `test_anthropic.py` | Check the programs without a model |

## How do I run it?

Open a terminal with [`.venv` active](../../../resources/setup-guide.en.md#stage-3) and start from the project root.

```powershell
cd examples/trip/en/C2
python -m pip install -r requirements.txt
python demo.py
```

You can add a number to `demo.py`. `python demo.py 2` asks for the ticket price, which no notice gives. `python demo.py 3` saves a preference.

### Local version (Ollama, API cost `$0`)

Start Ollama first. The two models are about 1.9 GB and 639 MB, so the first download takes a while.

```powershell
ollama pull qwen2.5:3b
ollama pull qwen3-embedding:0.6b
python starter.py
python starter.py "Please remember that I always take the metro."
python starter.py "How do I get to Starlight Hall?"
```

Preferences are saved in `my_memory.json`. `python memory.py` shows them, and `python memory.py forget 1` deletes number 1.

### Cloud version (Anthropic, set aside `$0.01` for one run)

Claude Haiku 5.5 costs `$0.10 / $0.50` per million input and output tokens. Set aside `$0.10` for ten runs, enough for the whole station. First set `ANTHROPIC_API_KEY` as in the [key setup example](../../README.en.md#cloud-key), and start Ollama too.

```powershell
python starter_anthropic.py
```

The pieces it finds and your preferences go to Anthropic. Don’t put anything private in them.

## Something looks different?

| What you see | Try this first |
|:--|:--|
| It finds another piece | Add detail to the question, such as the hall’s name |
| With your own files, it asks for a notice name | Start each file with `# name`, and put a `##` heading before each topic |
| It finds the right piece but answers wrong | Small models misread sometimes. Check against the notice |
| It says it saved something but never asked `(y/n)` | It didn’t save anything. Say it another way, such as “Please remember that I don’t eat spicy food.” |
| `Connection error` | Ollama is not running |
| `model 'qwen3-embedding:0.6b' not found` | Run `ollama pull qwen3-embedding:0.6b` first |

To use your own data, see [Switch to your own files](../../../stages/06-memory-rag.en.md#-recommended-mini-project-use-your-own-documents).
