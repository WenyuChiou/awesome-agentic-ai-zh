<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Core exercise: Pause, save, and continue safely

If you say no, does the assistant still send the message? This exercise uses no model, sends no email and changes no external data. Check the local JSON log to see which simulated actions ran.

Pairs with core exercise 3 in [C4 — Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable](../../../stages/07-multi-agent-production.en.md).

## 🎯 Learning goals

- **Human Approval** pauses the program before a sensitive action so you can choose `approve` or `reject`.
- **Checkpoint** saves your progress to a file while the program waits for approval.
- **Resume** lets you pick up where you left off with the same task ID after restarting the program.
- During **Recovery**, a damaged checkpoint or a key linked to a different action stops the program. Check what happened last time before continuing. This is what it means to **fail closed**.
- **Idempotency** means repeating an action has the same effect as doing it once. Here, resuming an approved action with the same `key` leaves just one entry for that action in the log.

**C4 costs**　Running one exercise or all six locally costs **$0** in model API fees. If you also try cloud versions, add the charges for all calls across the chapter, including any repeats.

## Run the model-free tests first

Open a terminal in `examples/stage-7/06-safe-execution`. Follow the [setup guide](../../../resources/setup-guide.en.md#install-python) if you need to install `uv`. The same command works on Windows, macOS and Linux.

```powershell
uv run --python 3.11 python test.py
```

When you see `8/8 passed`, all eight offline tests passed. They check that the program pauses for approval or rejection, resumes from a saved file, checks the execution log (ledger) and stops if the checkpoint is damaged. If you approve the same action twice with the same key, the program runs it only once.

## Walk through pause → approve → resume

This first command saves a checkpoint. **It won’t simulate publishing yet.**

```powershell
uv run --python 3.11 python starter.py start --action "publish draft" --key demo-001
```

Once `status` shows `waiting_for_approval`, you can close the terminal. Your progress is saved in `.cache/safe-execution-state.json`.

Try approving the action first. If you closed the terminal, reopen it and return to the same exercise folder.

```powershell
uv run --python 3.11 python starter.py resume --decision approve
```

Check that `status` is `completed`, then run the same approval command again. Open the ledger in `.cache/safe-execution-ledger.json`. Under `executed`, look for exactly one entry with the key `demo-001` and action `publish draft`.

Once the previous round is complete, remove only its practice checkpoint. Keep the ledger so you can check whether rejection adds an entry. If you see `STOPPED`, inspect both files before making any changes.

```powershell
Remove-Item .cache\safe-execution-state.json
```

On macOS or Linux, use `rm .cache/safe-execution-state.json`. Try a new key and reject the action this time.

```powershell
uv run --python 3.11 python starter.py start --action "publish draft" --key demo-002
uv run --python 3.11 python starter.py resume --decision reject
```

This time the checkpoint should show `cancelled`. The ledger still has `demo-001` and no `demo-002`. The program recorded your rejection without simulating a second publication.

## Understand the two files

| File | What it stores | What it must not store |
|---|---|---|
| Checkpoint state | Task ID, action, status, approval decision, schema version | API keys, passwords, unredacted customer data |
| Execution log (ledger) | Executed actions and their `idempotency_key` | Pending or rejected actions |

The ledger shows what the local simulation did. For real email, you’d also check the result with the mail service. Production systems need access controls, backups, retention periods and versioning for their checkpoints.

## Change one thing

Try two more rounds with `send reviewed summary` in place of `publish draft`. Before each round, confirm the last one finished or was cancelled, then remove only its practice checkpoint as shown above. Keep the ledger and use a new key.

1. Start with `demo-003`, then reject it. Open `.cache/safe-execution-ledger.json`. `demo-003` should not be there.
2. Start with `demo-004`, then approve it. This time the ledger gains one entry, `demo-004`.

## Success check

- [ ] While the action awaits approval, it has no entry in the ledger.
- [ ] After rejection, the status is `cancelled` and the action hasn’t run.
- [ ] After approval and execution, the status is `completed`.
- [ ] Resuming twice with the same key leaves only one entry for that action.
- [ ] When the checkpoint still says waiting but the ledger already has the same key and action, the program marks the task `completed`. A late rejection can’t undo it.
- [ ] The program stops if the JSON is damaged or the same key refers to a different action.

## 📚 Required reading and learning resources

- ⭐⭐⭐⭐⭐ [OpenAI Agents SDK — Human-in-the-loop](https://openai.github.io/openai-agents-python/human_in_the_loop/): tool approval, saving `RunState`, and resume.
- ⭐⭐⭐⭐⭐ [LangGraph — Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts): pause, approve/reject, checkpoint, resume, and idempotent side effects before an interrupt.
- ⭐⭐⭐⭐⭐ [LangGraph — Persistence](https://docs.langchain.com/oss/python/langgraph/persistence): the boundary between checkpointers, stores, thread state, and fault tolerance.
- ⭐⭐⭐⭐⭐ [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): check the outside-world Outcome and complete Trajectory, not only what the Agent says.

<small>Official documents and links checked: 2026-08-31 UTC.</small>

<details markdown="1">
<summary>Why write to the ledger before marking the checkpoint complete?</summary>

If the program stops after writing the ledger but before marking the task `completed`, the next `resume` checks the key and action. A match lets it repair just the checkpoint. If the checkpoint says the action is complete but the ledger entry is missing, you’ll see `STOPPED`. Check what happened before retrying.

</details>

<details markdown="1">
<summary>Expand: common mistakes and safety boundaries</summary>

- If the tool sends the email or pays first, it’s too late to ask for approval.
- If the network times out, retrying without the same `idempotency key` could send the same email twice.
- Without the data format and program versions, updated software may misread an old checkpoint.
- Save only what you need to resume. Leave out full prompts, access tokens and customer data. Plan how to encrypt the file, who can read it and when to delete it.
- `status=completed` tells you the program finished a step. For an **outcome evaluation (Outcome Eval)**, check the actual result. For instance, did the mail service send the email?

</details>

Next: return to [C4’s four-step release route](../../../stages/07-multi-agent-production.en.md#-four-release-steps-eval--observability--approval--recovery--deploy), then do the Deploy exercise.
