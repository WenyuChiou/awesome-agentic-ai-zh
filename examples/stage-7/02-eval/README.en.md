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

The first command uses `uv` to create a Python 3.11 environment for this exercise. If you need to [install `uv`](../../../resources/setup-guide.en.md#install-python), reopen your terminal afterwards and check that `uv --version` prints a version number.

Open PowerShell in `examples/stage-7/02-eval` and run these commands in order. On macOS or Linux, use the [macOS/Linux commands](#macos-linux).

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

Two `🎉` messages mean the offline checks passed for the 8 cases, the 5/3 split, repeated trials, baseline comparison, empty replies and Judge format. These tests use simulated replies and need no API key. Run the local version below to see how many questions the model gets right.

**C4 costs**　Running one exercise or all six locally costs **$0** in model API fees. If you also try cloud versions, add the charges for all calls across the chapter, including any repeats.

<details markdown="1">
<summary>Local · Try the test questions with Ollama</summary>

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
<summary>Cloud · Try the same questions with Anthropic</summary>

The default set has five questions. With `--trials 2`, the model answers each one twice. You pay for all ten calls.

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

The cloud version accepts the same `--split`, `--trials`, `--save-report`, and `--baseline` options shown above.

```text
estimated cost = (input_tokens × $1 / 1M) + (output_tokens × $5 / 1M)
```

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

To save a report or run the holdout set, replace `.\.venv\Scripts\python.exe` above with `./.venv/bin/python`. The rest stays the same.

</details>

## Five important terms

- A **Golden / Reference Set** contains cases that people have reviewed. Each case records an input, success criteria and a grading rule. Reserve these cases for evaluation and keep them out of training data and few-shot prompts.
- **Development split**: cases you may rerun while changing a prompt or program; failures help you fix things.
- **Holdout Set**: cases kept unseen during development and run for a release check, so you can notice when the system only memorized the development cases.
- **Baseline**: the saved scorecard from before a change, including dataset version, split, model, and per-case results.
- **Regression**: the new version performs worse on the same test sheet. Inspect failed cases and repeated trials before deciding whether to block a release.

A form accepts only a city name. You expect “Taipei” and the assistant enters “It’s sunny in Taipei today.” Would you give it credit?

A **deterministic evaluator** applies the same rule every time. A `substring` check passes because the reply mentions “Taipei”. For a city-only field, use `exact`. The extra words about the weather make this answer fail. A regular expression can check a particular format.

Decide what you want to check before choosing a rule. **LLM-as-judge** can assess open-ended answers, but it may be biased or use the wrong format. Have a person spot-check the results.

| What to check | Start with | Why |
|---|---|---|
| The answer must mention `9 a.m.` (the opening time) | substring | fast, inexpensive, and repeatable |
| The notice gives no ticket price, so the reply must be `NOT STATED` | exact | an agreed reply leaves nothing to guess |
| The answer must match a JSON schema | schema validator | checks the structure directly |
| The tone should be clear | LLM-as-judge + human sampling | no single required substring |

When you use a Judge, the program accepts only `PASS` or `FAIL`, ignoring case and surrounding whitespace. A reply such as `PASS because...` stops the evaluation with `Eval stopped`.

## Change one thing

Open `eval_cases.json` and find the two Starlight Museum questions from C2. The first looks for `9 a.m.` anywhere in the answer. The ticket price question expects only `NOT STATED`. Adding an explanation makes the answer fail. Compare each `input` with its `success_criteria` and `grader`. The `note` explains the task in Chinese, and `source` records where the case came from.

Then pick a case whose `id` starts with `dev_` and replace it with a question your own assistant really got wrong. Fill in the same fields, give it an `id` no other case has, and leave out anything private. Whenever you change a case, change `dataset_version` too. Then run:

```powershell
.\.venv\Scripts\python.exe test.py
```

`🎉` means the format is right. If you get an error, read the last line first. It says what to fix.

To check the assistant’s answers, run `starter.py` as in the local version above. It lists the `id` of each failed case. After changing a question, save a new baseline under a different filename and compare only runs using that version of the cases.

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
- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) introduces agent evaluation in **Section 12.1**. Before you score an answer, is it enough for it to contain the right city name?
- ⭐⭐⭐⭐ [LangSmith](https://smith.langchain.com/): useful for teams already using LangChain or LangGraph.
- ⭐⭐⭐⭐ [Weights & Biases Weave](https://wandb.ai/site/weave): connect traces, data, and evaluation workflows.
- ⭐⭐⭐⭐ [Braintrust](https://www.braintrust.dev/): track experiments across model and prompt versions.

See the full list in [C4 curated projects](../../../stages/07-multi-agent-production.en.md#-curated-projects).

<small>Packages and links checked: 2026-09-13 UTC.</small>
