# Optional | Daybook, an expense tracker

> [繁體中文](./README.md) | [简体中文](./README.zh-Hans.md) | **English**

> [← Back to B4](../../tracks/cli/code-and-test.en.md#ledger-options) · **A second project for Track B**

<a id="daybook--track-b"></a>
<!-- freshness: canonical=examples/ledger/README.md; verified_on=2026-12-30; scope=actual-budget-license,firefly-iii-license; max_age_days=90 -->

Finished the dinner page and want to use the same approach again? This one starts with a small question. Three meals cost 360. How much can you claim?

The page grows in five steps. Each step has a request you can paste and numbers you can check yourself.

## Before you start

1. **[Download the offline kit](ledger.en.zip)**, unzip it and open `work/index.html` in a browser. Try adding, editing and deleting an entry.
2. Open the `work` folder with your assistant. Never used one? See [how to start in B1](../../tracks/cli/A1-cli-intro.en.md).
3. Want to start midway? The kit’s `B1` to `B5` folders hold a finished version of each step. Copy the previous step’s `index.html` into an empty folder and work on that copy.

**Practice with made-up data only.** The page works offline, and reloading brings the sample back. The kit is free. Asking the assistant to edit counts toward your plan’s usage.

| Step | What it adds | Where you learned it |
|:--|:--|:--|
| [Step 1](#step-1) | Mark what you can claim | [B1 Say what you want](../../tracks/cli/A1-cli-intro.en.md#ledger-b1) |
| [Step 2](#step-2) | Categories and refunds | [B2 Save the rules](../../tracks/cli/A2-cli-workflow.en.md#ledger-b2) |
| [Step 3](#step-3) | Import statements | [B3 Read outside data](../../stages/05-claude-code-ecosystem.en.md#ledger-b3) |
| [Step 4](#step-4) | A claim list for each month | [B4 Follow the steps](../../tracks/cli/code-and-test.en.md#ledger-b4) |
| [Step 5](#step-5) | Back up and restore | [B5 Check with test cases](../../tracks/cli/A3-cli-production.en.md#ledger-b5) |

<a id="step-1"></a>
## Step 1: You can claim lunch. What about dinner?

```text
What would you change?
Only edit index.html.
Let me mark expenses
I can claim. Show both
spending and claims.
Keep all features.
```

Read the plan before you let it edit. Reopen the page and tick breakfast (80) and lunch (130), but not dinner (150). Spending is **360** and claims are **210**. Untick lunch, and claims drop to **80** while spending stays the same.

![Breakfast and lunch account for 210 of the 360 spent](screens/B1.en.png)

<a id="step-2"></a>
## Step 2: You returned part of a book order. How do you record it?

```text
Only edit index.html.
Add food, books,
travel and unsorted
categories.
Allow refunds. Load
five January entries:
the meals, a book
(300) and a refund
(100).
Mark only breakfast
and lunch as claims.
```

The books really cost 200. With the meals, **net spending is 560 and claims are 210**. If you see 760, the refund may be missing its minus sign.

“Record refunds as negative numbers” is something to follow every time, so it can go in your [rules file](../../tracks/cli/A2-cli-workflow.en.md). The kit also has a set of checking steps, `check-ledger`. You can turn it into a Skill the way B2 shows.

![A negative refund offsets part of the book purchase alongside three meals](screens/B2.en.png)

<a id="step-3"></a>
## Step 3: Statements keep coming. Will anything be counted twice?

Open `A.csv` and `B.csv` from `bills` in a text editor. The transaction ID, `id`, comes first in one and last in the other. Paste both into the chat, then say what you want.

```text
Only edit index.html.
Preview before import.
Match both CSV formats
by column name. Skip
repeated IDs. Reject
missing dates. Count
breakfast as food and
unknown stores as
unsorted.
```

Import A, then preview B. Before you confirm, the total is **620**. Confirm, then import A again. It’s still **740**, because the repeated entry wasn’t counted. February accounts for **180** of that.

![The second statement previews one unsorted entry for 120 before it is added](screens/B3.en.png)

<a id="step-4"></a>
## Step 4: Can the monthly claim list make itself?

```text
Edit only index.html.
Chart each month by
category. Compare net
spending to last month
or flag missing data.
Show unknown shops as
unsorted. Count them.

List checked items for
that month by date,
name and amount. Add a
total and a text file
download. If empty,
show 0 and disable
the download button.
```

Once it’s done, reopen the page and import `A.csv` and `B.csv` first. Then check both months:

- **January**: net spending is **560**. The downloaded list has only breakfast (80) and lunch (130), a total of **210**.
- **February**: net spending is **180** and claims are **0**, so there’s nothing to download. If you see just 60, check whether the unsorted 120 was left out.

![January net spending is 560. Only breakfast at 80 and lunch at 130 are selected, so the downloaded list totals 210.](screens/B4.en.png)

<a id="step-5"></a>
## Step 5: Close the page. Is your data still there?

```text
Only edit index.html.
Let me download a full
backup and load it in
another window.
Ask before replacing
my entries.
Keep the old data if
the file won't load.
Don't upload anything.
```

Once it’s done, reopen the page and import `A.csv` and `B.csv` first. Then try these four things:

1. Import `A.csv` again. February is still **180**.
2. Import `another.csv`. It’s a second breakfast on the same day, so February becomes **240**.
3. Choose `missing.csv`, which has no date. The page should warn you, and the total shouldn’t change.
4. Download a backup and load it in another window. Cancel once and check that nothing was replaced. Then load it again and confirm. February is back to **240**.

![Download a complete backup, load it in a new window and confirm before replacing entries](screens/B5.en.png)

Finally, ask a friend to try it with the assistant closed. Can they import a statement and download January’s list on their own?

## Want to see how others do it?

Both are free, open-source projects that many people use. Look at how they’re designed. You don’t need to install them.

| Project | What to look at |
|:--|:--|
| [Actual Budget](https://github.com/actualbudget/actual) ⭐⭐⭐⭐ | [How it matches columns when importing](https://actualbudget.org/docs/transactions/importing/). MIT license |
| [Firefly III](https://github.com/firefly-iii/firefly-iii) ⭐⭐⭐⭐ | How it separates accounts and builds reports. AGPL-3.0, so if you offer a changed version to others, share its source too |

<small>Licenses checked · 2026-12-30 UTC</small>

<a id="whats-in-the-kit"></a>
## What else is in the kit?

- `bills/A.csv` and `B.csv` use different column orders. The exercise supports only these two formats, whole amounts, and item names without quotes or commas. IDs never repeat within the kit. Real statements may not have them.
- `check-ledger/SKILL.md` is for your assistant. Opening the page doesn’t start one.
- `demo/inbox` holds two sample statements, and `demo/private.txt` is a fake file for testing. To practice a read-only connection, follow [the steps in B3](../../stages/05-claude-code-ecosystem.en.md#connect-recipes) with this `demo` folder. Ask “Which statements are there?” instead, then confirm that the assistant can’t read the file outside.
- `lab/index.html` deliberately counts January claims in February. Fix a copy and compare it with `B4/index.html`.

## Want to improve this open-source example?

Edit a copy first. To contribute to the course, see [the GitHub guide](../../resources/github-guide.en.md). The source and kit use the project’s [MIT license](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/LICENSE). Include `LICENSE` when you share the page, and leave out personal statements and backups.
