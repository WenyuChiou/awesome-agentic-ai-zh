# Daybook · Track B

> [繁體中文](./README.md) | [简体中文](./README.zh-Hans.md) | **English**

**[Download the offline kit](ledger.en.zip)** · [First time using a coding agent](../../tracks/cli/A1-cli-intro.en.md#ledger-b1)

Three meals cost 360. How much can you claim? Start there and work with a coding agent to turn a simple page into a monthly expense tracker.

1. Extract the ZIP. Open `work/index.html` in a browser. Add, edit and delete an entry.
2. Open `work` in your coding agent. Follow a lesson below and check the result in the browser.
3. Joining midway? Copy the previous lesson’s `index.html` into an empty folder and work on that copy. Each page stands alone.

**Use fictional data only.** The page works offline. Reloading resets entries. B5 lets you save backups. The kit is free. Coding agent charges depend on your plan.

| Start here | Reference | Check |
|:--|:--|:--|
| [B1](../../tracks/cli/A1-cli-intro.en.md#ledger-b1) | `B1/index.html` | Claim breakfast and lunch. Spent 360, claim 210. |
| [B2](../../tracks/cli/A2-cli-workflow.en.md#ledger-b2) | `B2/index.html` | Book 300, refund −100. Net 560. |
| [B3](../../stages/05-claude-code-ecosystem.en.md#ledger-b3) | `B3/index.html` | Import A, B, A. February stays at 180. |
| [B4](../../tracks/cli/code-and-test.en.md#ledger-b4) | `B4/index.html` | January claims total 210. February net spending is 180 with 0 to claim. |
| [B5](../../tracks/cli/A3-cli-production.en.md#ledger-b5) | `B5/index.html` | Import another breakfast. Restore the backup. February is 240. |

## What’s in the kit?

- `bills/A.csv` and `B.csv` use different column orders. Use only these formats, whole amounts, item names without commas or quotes, and transaction IDs unique across the kit.
- `another.csv` contains a second breakfast. The date in `missing.csv` is deliberately blank.
- `check-ledger/SKILL.md` guides your assistant. Opening the page does not start an agent.
- For optional B3 practice, let `ledger-bills` read only the two samples in `demo/inbox`. Check that this connection denies access to `demo/private.txt`. Other tools have separate permissions.
- In B4, `lab/index.html` deliberately counts January claims in February. Fix a copy and compare it with `B4/index.html`.

## Want to improve this open-source example?

Edit a copy first. To contribute, see [the GitHub guide](../../resources/github-guide.en.md). The source and kit use the project’s [MIT license](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/LICENSE). Include `LICENSE` when sharing. Leave out personal statements and backups.
