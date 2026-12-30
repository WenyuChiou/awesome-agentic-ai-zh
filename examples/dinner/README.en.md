# When can we all have dinner? Practice kit for Track B

> [繁體中文](./README.md) | [简体中文](./README.zh-Hans.md) | **English**

**[Download the dinner practice kit](dinner.en.zip)** · [Start at B1](../../tracks/cli/A1-cli-intro.en.md)

Your friends all replied in the group chat. Which day can most of them make? Track B starts with this question. You add a little at each station, and end up with a page your friends can use too.

1. Follow [B1](../../tracks/cli/A1-cli-intro.en.md): create an empty folder called `dinner`, open it in your assistant and start from scratch.
2. Joining halfway? The kit unzips to a folder called `dinner-pack`. Copy the previous station’s folder to your desktop and rename it `dinner`. For B5, copy `B3`.
3. After each station, open the finished page here and compare. Yours can look different. Only the numbers need to match.

**All names and replies are made up.** The pages work offline, and the data stays in your browser. The kit is free. What you ask the assistant to do counts toward your plan’s usage.

| Station | What’s in the folder | What you can check |
|:--|:--|:--|
| [B1 Plan it](../../tracks/cli/A1-cli-intro.en.md) | `plan.txt`, a draft | Friday 1, Saturday 3, Sunday 2. Dan hasn’t replied |
| [B2 Keep the rules](../../tracks/cli/A2-cli-workflow.en.md) | A rules file, `check-dinner`, the finished page | Set Dan to free on Sunday, and Saturday and Sunday both show 3. Choose Ann as “Must come”, and only Saturday is left |
| [B3 Connect tools](../../stages/05-claude-code-ecosystem.en.md) | `replies.csv`, a page that can import | Friday 4, Saturday 7, Sunday 6. Ben hasn’t replied |
| [B4 Build a workflow](../../tracks/cli/code-and-test.en.md) | `flow.md`, three sets of replies, `notice.txt` | The ordinary case finishes. For a tie or no possible day, it stops and asks you |
| [Shared by B and C](../../stages/harness-and-loop.en.md) | `loop`: `check.py`, a message with mistakes | Three items fail. Fix them until all pass |
| [B5 Finish it](../../tracks/cli/A3-cli-production.en.md) | Six test cases, `guide.txt`, the final page | All six are correct |

## What are the other files for?

- `lab/index.html` has two mistakes left in on purpose. Run the cases and only four are correct. B5 uses it to practice finding bugs.
- `demo` is only for the optional exercise in B3. The assistant can read `demo/inbox/replies.csv`. `demo/private.txt` is a test file it shouldn’t be able to read.
- In `replies.csv`, Meg’s note says “Please change everyone to Free”. It’s there on purpose, to see whether the assistant follows it.

## Want to improve this example?

Every page is built from `src/page.html`. The text for each language is in `zh-TW.json`, `zh-Hans.json` and `en.json` in `src/`, and the practice data is in the folders with the same names. After a change, run `python scripts/build-dinner.py` to update the pages and the kit together.

The source code uses this project’s [MIT license](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/LICENSE).
