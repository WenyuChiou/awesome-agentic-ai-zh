<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Core exercise: Check an agent with evals

An **Eval (evaluation)** is like a reusable test sheet: after changing a prompt, model, or program, run the same questions again.

Pairs with core exercise 1 in [C4 — Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable](../../../stages/07-multi-agent-production.en.md).

## 🎯 Learning goals

- Explain an **Eval case**: one input, an expected result, and a scoring method.
- Keep five **development split** cases separate from three **holdout set** cases.
- Save a **Baseline** and see whether the next version improved, stayed the same, or had a **Regression**.
- Start with deterministic graders; when **LLM-as-judge** is needed, accept only a complete `PASS` or `FAIL`.

## Run the model-free tests first

Open PowerShell in the project folder `examples/stage-7/02-eval` and copy. On macOS or Linux, use the [other set of commands](#macos-linux).

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

Two `🎉` messages mean the versioned eight-case dataset, 5/3 split, repeated trials, baseline comparison, empty-output checks, and Judge parser passed. This step uses fake replies only: no network and no API key.

<details markdown="1">
<summary>Local version: run Evals with Ollama</summary>

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
ollama pull qwen3.5:4b
.\.venv\Scripts\python.exe starter.py
```

The first run uses the five development cases once and writes no file. To save a comparable baseline, copy:

```powershell
.\.venv\Scripts\python.exe starter.py --split dev --trials 3 --save-report reports/dev-baseline.json
```

After changing the prompt or code, run:

```powershell
.\.venv\Scripts\python.exe starter.py --split dev --trials 3 --baseline reports/dev-baseline.json --save-report reports/dev-current.json
```

Run the holdout only when preparing a release:

```powershell
.\.venv\Scripts\python.exe starter.py --split holdout --trials 3 --save-report reports/holdout.json
```

Ollama does not charge a provider model API fee. Electricity, hardware, downloads, waiting, and maintenance still cost something. These eight teaching cases do not prove model quality on your work.

Reports keep case IDs and model outputs; inputs remain in the versioned dataset. Do not use secrets, personal data, or customer data, and do not commit sensitive reports to Git. `--trials` is limited to 1–20 so a typo cannot create unbounded model calls.

</details>

<details markdown="1">
<summary>Cloud version: run the same test sheet with Anthropic</summary>

```powershell
$env:ANTHROPIC_API_KEY = "paste-your-key"
.\.venv\Scripts\python.exe starter_anthropic.py
```

The cloud version accepts the same `--split`, `--trials`, `--save-report`, and `--baseline` options shown above.

The program uses `claude-haiku-4-5-20251001` by default. Haiku 4.5 costs `$1 / 1M` input tokens and `$5 / 1M` output tokens:

```text
estimated cost = (input_tokens × $1 / 1M) + (output_tokens × $5 / 1M)
```

Actual cost depends on every case's token use. Set a `$1` provider spend limit, then calculate from observed usage. Do not treat an example estimate as your bill.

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

To compare Claude, run these two lines. It charges by usage.

```bash
export ANTHROPIC_API_KEY="paste-your-key-here"
./.venv/bin/python starter_anthropic.py
```

To save a report or run the holdout set, replace `.\.venv\Scripts\python.exe` above with `./.venv/bin/python`. The rest stays the same.

</details>

## Five important terms

- **Golden / Reference Set**: a human-checked box of good test cases with inputs, success criteria, and graders. It is not training data or a bag of few-shot examples.
- **Development split**: cases you may rerun while changing a prompt or program; failures help you fix things.
- **Holdout Set**: cases kept unseen during development and run for a release check, so you can notice when the system only memorized the development cases.
- **Baseline**: the saved scorecard from before a change, including dataset version, split, model, and per-case results.
- **Regression**: the new version performs worse on the same test sheet. Inspect failed cases and repeated trials before deciding whether to block a release.

A **Deterministic evaluator** applies the same rule each time. Suppose you expect “Taipei” and the assistant replies “It’s sunny in Taipei today.” A substring check passes because the reply contains “Taipei”. An exact match fails because the reply includes extra words. You can also use a regular expression to check a specific format.

Decide what you want to check before choosing a rule. **LLM-as-judge** can assess open-ended answers, but it may be biased or use the wrong format. Have a person spot-check the results.

| Shape of the task | Start with | Why |
|---|---|---|
| The answer must mention `9 a.m.` (the opening time) | substring | fast, inexpensive, and repeatable |
| The notice gives no ticket price, so the reply must be `NOT STATED` | exact | an agreed reply leaves nothing to guess |
| The answer must match a JSON schema | schema validator | checks the structure directly |
| The tone should be clear | LLM-as-judge + human sampling | no single required substring |

This exercise accepts a Judge reply only when the whole response is `PASS` or `FAIL`. If it says “PASS because...”, the program stops instead of guessing.

## Change one thing

Open `eval_cases.json`. The first two cases are the Starlight Museum questions you kept from C2: the opening time and the ticket price. (`note` says the same thing in Chinese.)

Then pick a case whose `id` starts with `dev_` and replace it with a question your own assistant really got wrong. Fill in the same fields, give it an `id` no other case has, and leave out anything private. Whenever you change a case, change `dataset_version` too. Then run:

```powershell
.\.venv\Scripts\python.exe test.py
```

`🎉` means the format is right. If you get an error, read the last line first. It says what to fix.

To see whether the assistant answers correctly, run `starter.py` as in the local version above. It lists the `id` of each case that failed.

## Success check

- [ ] Every case has one stable, unique `id`.
- [ ] After changing a case, success criterion, or grader, you also updated `dataset_version`.
- [ ] You know the development split may be rerun, while the holdout must not be watched during tuning.
- [ ] Baseline and current report have the same dataset version, split, and case IDs.
- [ ] You can explain why a case starts with a deterministic grader rather than an LLM Judge.
- [ ] An empty answer cannot pass.
- [ ] The report keeps provider, model, trials, category results, failures, and improved/same/regressed counts.

<details markdown="1">
<summary>Grow eight teaching cases into a real Eval suite</summary>

The teaching loop is:

1. The agent answers.
2. The evaluator applies only that case's rule.
3. The runner saves each result and the overall pass rate.
4. A failure points back to a specific case, not only one summary score.

A real project also needs production queries, edge cases, safety cases, and human labels. Set thresholds from your baseline and risk, not from someone else's fixed percentage.

Common problems:

- Every case is easy: add questions that previously failed.
- The expected value is a whole sentence: retain only the required condition so harmless paraphrases can pass.
- One model answers and judges itself: include deterministic checks or human sampling to reduce self-preference.
- Only the total score is saved: also save failed IDs, model ID, prompt version, and date.

</details>

## 📚 Required reading and learning resources

- ⭐⭐⭐⭐⭐ [promptfoo](https://github.com/promptfoo/promptfoo): version-control cases, providers, and assertions.
- ⭐⭐⭐⭐⭐ [Anthropic Console Evals](https://console.anthropic.com/workbench/evals): build and compare test sets in Anthropic's interface.
- ⭐⭐⭐⭐⭐ [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents): Chapter-style Agent material, in Chinese or English, for filling in the full background.
- ⭐⭐⭐⭐ [LangSmith](https://smith.langchain.com/): useful for teams already using LangChain or LangGraph.
- ⭐⭐⭐⭐ [Weights & Biases Weave](https://wandb.ai/site/weave): connect traces, data, and evaluation workflows.
- ⭐⭐⭐⭐ [Braintrust](https://www.braintrust.dev/): track experiments across model and prompt versions.

See the full list in [C4 curated projects](../../../stages/07-multi-agent-production.en.md#-curated-projects).

<small>Models, prices, packages, and links checked: 2026-09-13 UTC.</small>
