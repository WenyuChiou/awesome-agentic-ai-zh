<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Track C | Would a colleague trust your quote comparison?

<a id="track-b--would-a-colleague-trust-your-quote-comparison"></a>

On GitHub, open the repository home, select the branch you’re reading and choose **Code → Download ZIP**. Unzip it and find `examples/capstone/quotation-review`. Keep `materials` and `builder` side by side. The kit for Tracks A and B contains only data.

All three guides use the same program. It reads the practice emails and C’s saved product page in Traditional Chinese from `materials/zh-TW`. To follow along in English, look for the same email ID under `materials/en`. A’s original Q17 terms were transcribed by hand. If the program can’t read C’s page, the preview shows `unavailable`.

Open a terminal in `builder` and run the first batch with Python 3.11 or later. Preview and scoring work offline with the standard library and no account.

```powershell
python starter.py
python starter.py score --save
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 starter.py
python3 starter.py score --save
```

</details>

If you installed Python with `uv`, replace `python` or `python3` with `uv run --python 3.12 python`. Do the same in the next section.

Check [E08](../materials/en/batch-1/E08.txt). A cut the unit price from TWD 90 to 85. With shipping, 120 drives cost **TWD 10,500**. Now look for `B_total`. The preview shows `null` because the starter hasn’t calculated B’s total yet. That explains the failure on `D2`. Carrying last week’s table forward passes **2/5** cases. The starter passes **4/5**.

`--save` stores each answer in `.cache/dev-before.json`. Run it once before you edit the rules. If the file already exists, the program leaves it intact.

## Complete B's quote

1. Find the two `TODO` comments in `quote_rules.py`. In [E10](../materials/en/batch-1/E10.txt), `10 支一盒` means 10 drives per box. A box costs TWD 800 and shipping is free. How many whole boxes do you need for 120 drives? Calculate `B_total` including shipping. E10 only promises shipment, so leave `B_arrival` as `null`.
2. Run `python starter.py preview --batch 2` (macOS / Linux: `python3 starter.py preview --batch 2`). The command reads both batches together. Check [E18](../materials/en/batch-2/E18.txt). When did B later promise delivery? Keep the original total and update arrival in Taipei time using `YYYY-MM-DD HH:MM`.
3. Update `VERSION` and run `python starter.py score --compare --trials 2` (macOS / Linux users can run `python3 starter.py score --compare --trials 2`). Both runs compare each answer with the one you saved. Note which cases failed, why, and how you fixed them.

    A **regression** means a case that passed before now fails. Say you add B’s quote but drop A’s discount. Case `D1` will show `true` for `regression`. Without `--compare`, the program compares your results with last week’s table.

4. Save your version before running `python starter.py score --split final` (macOS / Linux: `python3 starter.py score --split final`). Each of the last 3 cases uses new messages. They’re public, so replace any case you used to tune your rules. All 8 cases test rules only.

## Reject once, then approve

Close Excel first. Create a separate Python environment in this folder. Keep using the same terminal for the remaining steps. With `uv`, replace the first line with `uv venv --python 3.12 --seed .venv` and type the other lines as written.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install openpyxl==3.1.5
python starter.py stage
python starter.py approve
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install openpyxl==3.1.5
python3 starter.py stage
python3 starter.py approve
```

</details>

It’s best to have just one person edit the file at a time. The `stage` command lists A’s revision (E8), unit price (G8), source (M8) and check time (N8) in `.cache/review.json`. `E8` is a cell. `E08` is an email ID.

Once you approve, the demo writes only those four cells to the practice copy. B’s total and arrival time still appear only in the preview. You’ll need to add the workbook updates for B, the quote history and the weekly report, and record how you recover from an interruption. The program can’t access a mailbox, run on a schedule, send mail or place orders.

1. Press Enter to reject. Check that the original workbook has not changed.
2. **Simulate an interruption.** Rename `.cache/review.json` to `paused.json`. Run `python starter.py approve`. With the plan missing, the program should stop without writing. Record the error.
3. Run `python starter.py stage` again to create a fresh plan. Run `python starter.py approve`, check each cell and type `APPLY` followed by the displayed ID. Record how you recovered and which cells changed.

If the messages or workbook change, rerun `stage` and check the new plan.

After approval, the program verifies the proposed workbook, saves `.cache/before.xlsx` and atomically replaces `.cache/practice.xlsx`. The original `quotes.xlsx` stays unchanged. If interrupted, inspect the copy, then rerun `stage`. A completed update shows `No changes`. Reopen the copy in Excel to check the recalculated K8 and the note in O8.

After the first rejection, no copy has been written. Check K8 in the original for 11,100. After approval, open the copy and let the formulas recalculate. K8 should be 10,500 and O8 should retain the original mailroom note.

## Optional model exercise

Paste E10 into your assistant, then ask this question.

~~~text
From E10 alone, extract units per box, box price and whether delivery is guaranteed. Which words support your answer?
~~~

The code requests JSON from a fixed E10 excerpt and displays a suggestion separately from scoring and workbook edits.

<details markdown="1">
<summary>Local version | Ollama (default)</summary>

```powershell
python -m pip install -r requirements.txt
ollama pull qwen3.5:4b
python starter.py suggest
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 -m pip install -r requirements.txt
ollama pull qwen3.5:4b
python3 starter.py suggest
```

</details>

Start Ollama first. Model API fees are $0 per run and for the full offline or local exercise. Downloads, computing and electricity have separate costs.

</details>

<details markdown="1">
<summary>Cloud version | Optional Anthropic comparison</summary>

Install `requirements.txt` and set the `ANTHROPIC_API_KEY` environment variable. Run `python starter_anthropic.py` only if you agree to send this fictional excerpt to the cloud. Each run makes one `claude-haiku-5-5` request with a 512-token output limit and no automatic retries. The full comparison uses one cloud call, billed for actual input and output at your account rates. Extra runs cost extra.

**Example cost**　At 500 input and 512 output tokens, one call costs about US$0.000306. One comparison uses one call, so the total is US$0.000306. [Anthropic’s standard rates](https://platform.claude.com/docs/en/about-claude/pricing) for prompts up to 100,000 tokens are US$0.10 per million input tokens and US$0.50 per million output tokens.

<small>Anthropic model ID and rates checked · 2026-12-19 UTC</small>

If you’re setting a key for the first time, [Stage 1](../../../../stages/01-llm-basics.en.md#want-to-ask-a-model-from-your-code-optional) has the PowerShell and macOS/Linux commands. Run the following commands in the same terminal only after setting the key and deciding to share the practice text.

```powershell
python -m pip install -r requirements.txt
python starter_anthropic.py
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 -m pip install -r requirements.txt
python3 starter_anthropic.py
```

</details>

</details>

```powershell
python test.py
python test_anthropic.py
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 test.py
python3 test_anthropic.py
```

</details>

`python test.py` and `python test_anthropic.py` use mock replies to check formats. They cannot establish live model quality. Return to the [project requirements](../../../../CAPSTONE.en.md#track-b-project) or see [C4 approval and recovery](../../../stage-7/06-safe-execution/README.en.md).
