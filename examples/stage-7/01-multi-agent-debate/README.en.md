<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Advanced option: Two agents debate, a third judges

You will make three roles: PRO argues yes, CON argues no, and a Judge reads both sides before choosing one.

This is Option A in [C4 — Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable](../../../stages/07-multi-agent-production.en.md). To try the debate, start with the offline tests below. To compare the results against a single agent, first take that agent through evaluation, observability, approval and recovery, and deployment.

## 🎯 Learning goals

- Explain **Multi-Agent**: several agents divide one job.
- Let PRO and CON answer independently so one does not seed the other's answer.
- Parse the Judge with a strict format; stop on bad output instead of guessing.

## Run the model-free tests first

The first command uses `uv` to create a Python 3.11 environment for this exercise. If you need to [install `uv`](../../../resources/setup-guide.en.md#install-python), reopen your terminal afterwards and check that `uv --version` prints a version number.

Open PowerShell in `examples/stage-7/01-multi-agent-debate` and run these commands in order. On macOS or Linux, use the [macOS/Linux commands](#macos-linux).

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

Both tests use simulated replies. Two `🎉` messages mean the program called the three roles in order, rejected empty replies and checked the Judge’s format. To assess the verdict, read the reasons alongside both arguments.

**C4 costs**　Running one exercise or all six locally costs **$0** in model API fees. If you also try cloud versions, add the charges for all calls across the chapter, including any repeats.

<details markdown="1">
<summary>Local · See how each side argues with Ollama</summary>

1. Install [Ollama](https://ollama.com/) and open it. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open.
2. Back in the first window, download the model and run the example:

   ```powershell
   ollama pull qwen3.5:4b
   .\.venv\Scripts\python.exe starter.py
   ```

Ollama does not charge a provider model API fee. Downloads, electricity, hardware, and your time still have costs. Wait for completion instead of treating a fixed number of seconds as a failure rule.

</details>

<details markdown="1">
<summary>Cloud · Try the debate with Anthropic and estimate the cost</summary>

One debate makes three paid calls. The model argues for the proposal, argues against it, then judges the two arguments.

The default model is `claude-haiku-4-5-20251001`. At [standard rates](https://platform.claude.com/docs/en/about-claude/pricing), a million input tokens cost US$1 and a million output tokens cost US$5.

For a dedicated practice account, consider setting a low [monthly spending limit](https://platform.claude.com/docs/en/api/rate-limits), such as US$1 if your account allows it. On a shared account, check the budget with the administrator first. Changing the limit can affect everyone.

<small>Model and rates checked · 2026-12-29 UTC</small>

**PowerShell** At the prompt, paste your key and press Enter. Your input stays hidden.

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe starter_anthropic.py
```

```text
estimated cost = (input_tokens × $1 / 1M) + (output_tokens × $5 / 1M)
```

The key is in this terminal’s environment. Programs you start here can read it too. It’s a good idea to close this terminal session after the exercise.

</details>

<a id="macos-linux"></a>
<details markdown="1">
<summary>Commands for macOS and Linux</summary>

Run the tests, then try it with Ollama. The local version has no model fees.

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
./.venv/bin/python test_anthropic.py
ollama pull qwen3.5:4b
./.venv/bin/python starter.py
```

You can also try Claude with the commands below. This step incurs usage charges at the rates listed in the cloud section above.

**Bash** On a Mac, type `bash` and press Enter to start Bash. At the prompt, paste your key and press Enter. Your input stays hidden.

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python starter_anthropic.py
```

</details>

## Three important terms

- **PRO / CON**: the side for and the side against the same question.
- **Judge**: reads both answers, then picks the side better supported by the question and evidence.
- An **output contract** specifies the format of a reply. Here the Judge names a winner and gives a reason, as in `WINNER=PRO. reason` or `WINNER=CON. reason`.

PRO and CON see only the original question. The Judge sees the question and both arguments:

```text
question ─┬─> PRO ─┐
          └─> CON ─┴─> Judge ─> WINNER + reason
```

This provides a second viewpoint; it does not guarantee truth. Qualified humans must still check medical, legal, and other high-risk decisions.

## Change one thing

Would the judge pick the same winner if it saw the opposing argument first? With Ollama running, try the command for your system in the exercise folder.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe starter.py --compare-order
```

**macOS / Linux**

```bash
./.venv/bin/python starter.py --compare-order
```

The program generates each argument once. The same model judges the arguments in both orders, `PRO → CON` and `CON → PRO`. Both calls use the same question, arguments and judging instructions.

Did the winner or the reasoning change? A model can give a different answer even when the order stays the same, so one comparison cannot establish the cause.

## Success check

- [ ] PRO and CON are both non-empty.
- [ ] The Judge returns one winner and a reason.
- [ ] A reply such as `Maybe WINNER=PRO` is rejected.
- [ ] You know Multi-Agent is a division-of-work method, not a correctness guarantee.

<details markdown="1">
<summary>Program flow, common problems, and extensions</summary>

1. `llm_call()` rejects empty text.
2. `debate()` collects separate PRO, CON, and Judge replies.
3. `parse_winner()` uses `fullmatch()` on the whole Judge reply; it does not search for a convenient substring.

Common problems:

- Both sides sound alike: state each role's goal and constraints more clearly.
- The Judge breaks the format: preserve the error and retry once; do not silently choose a side.
- Compare the two verdicts from the same `--compare-order` run. Starting the program again generates fresh arguments.

Next, replace the roles with “engineer/user,” add human approval, or evaluate many questions with [promptfoo](https://github.com/promptfoo/promptfoo).

</details>

## 📚 Required reading and learning resources

- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) pairs two assistants to write a book in **Section 6.4**. How does the information they need differ from what each side needs in a debate?
- ⭐⭐⭐⭐⭐ [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents): decide whether one agent is enough before adding collaboration.
- ⭐⭐⭐⭐ [Microsoft AutoGen](https://github.com/microsoft/autogen): archived reference for older multi-agent designs.

See the full list in [C4 curated projects](../../../stages/07-multi-agent-production.en.md#-curated-projects).

<small>Packages and links checked: 2026-08-28 UTC. AutoGen: 2026-11-21 UTC.</small>
