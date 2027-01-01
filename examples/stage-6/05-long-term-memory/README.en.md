<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 5: Remember a preference

← Back to [C2 — Look things up and remember preferences](../../../stages/06-memory-rag.en.md#exercise-5-long-term-memory)

Imagine you tell your assistant where you live and which language you prefer.

> `I live in Taipei and I prefer Python over JavaScript.`

When the program finds an English phrase such as `I live` or `I prefer`, it saves the whole sentence to disk. A sentence written entirely in Chinese won’t trigger this rule.

Can the program find that preference in the same database after a restart? That’s the test of **long-term memory** in this exercise.

## 📌 Learning goals

- Tell apart **chat history**, **working memory**, and **long-term memory**.
- Save a user preference with Chroma’s `PersistentClient`.
- Recover a memory after reopening the same database.
- Put relevant memories into the system prompt instead of stuffing in the entire history.

## 🔑 Core terms

| Core term | Plain meaning |
|---|---|
| **Working memory** | The small amount of information actively in use for the current task |
| **Long-term memory** | Information that survives across restarts or across sessions |
| **Recall** | Using the current question to find related memories |
| **Memory policy** | The rules for what can be remembered, updated, forgotten, and who can read it |

## 📚 Required reading and learning resources

- ★★★★★ [Chroma `PersistentClient` official docs](https://docs.trychroma.com/reference/python/client): the basis for actually persisting to disk in this exercise.
- ★★★★★ [LangGraph Memory official concepts page](https://docs.langchain.com/oss/python/concepts/memory): tells thread and cross-thread memory apart.
- ★★★★☆ [Mem0](https://github.com/mem0ai/mem0): a mature project for fact extraction, updates, and deletion.
- ★★★★☆ [Letta Code](https://github.com/letta-ai/letta-code): the current implementation of stateful agents with working and archival memory.
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) explains how an assistant manages memory in **Section 8.2**. In this exercise, which record would you update if the user changed a preference?

<sub>Data verified: 2026-08-30 UTC.</sub>

<a id="-path-a-ollama-local-and-free"></a>
## ▶️ Local version (Ollama, free)

Open a terminal in the project folder that contains `stages` and `examples`. [Activate `.venv`](../../../resources/setup-guide.en.md#stage-3), then run `cd examples/stage-6/05-long-term-memory`. Now paste the commands.

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b
python starter.py
```

The program stores data in `.stage06-memory`. The API cost is **$0**. Look for the sentence mentioning Python under `recalled:` in Turn 3. This shows recall within the conversation. Each run supplies the same sentence again, so use the offline test below to check what survives a restart.

<details markdown="1">
<summary>Cloud version (Anthropic)</summary>

Use only the sample data for this exercise.

The program sends the retrieved memories and your question to Claude. Both count toward input usage.

The default model is `claude-haiku-4-5`. At [standard rates](https://platform.claude.com/docs/en/about-claude/pricing), a million input tokens cost US$1 and a million output tokens cost US$5.

For a dedicated practice account, consider setting a low [monthly spending limit](https://platform.claude.com/docs/en/api/rate-limits), such as US$1 if your account allows it. On a shared account, check the budget with the administrator first. Changing the limit can affect everyone.

<small>Model and rates checked · 2026-12-29 UTC</small>

```powershell
pip install -r requirements.txt
```

Choose the command for your shell. At the prompt, paste your key and press Enter. Your input stays hidden.

**PowerShell**

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

<details markdown="1">
<summary>How do I set a key in Bash on macOS or Linux?</summary>

On a Mac, type `bash` and press Enter to start Bash.

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

</details>

Run the exercise in the same terminal.

```powershell
python starter_anthropic.py
```

</details>

**What do the five optional C2 exercises cost?** Running all five locally costs **$0** in model API fees. You still need time for downloads, disk space and electricity. If you want to try a cloud version, start with one exercise and check what you spent on embeddings or model replies before deciding whether to continue.

## ✅ Check without writing to the project folder or calling an API

```powershell
python test.py
python test_anthropic.py
```

Look for `test_persistent_store_survives_new_process` in the output of `python test.py`. The test uses `PersistentClient` to create a database in a temporary folder. One Python process writes `User prefers Python.` and exits. A second process reopens the same database and reads that sentence. The test then removes the temporary folder.

## Memory flow

```text
user says something
  → decide whether it's worth remembering
  → remember() writes it to disk
  → next question calls recall() first
  → only the relevant memories go into the prompt
```

```python
memory = MemoryStore(path=".stage06-memory")
memory.remember("User prefers Python.")
recalled = memory.recall("Which language should I learn?")
```

## Chat history and long-term memory aren't the same thing

| Comparison | Chat history | Long-term memory |
|---|---|---|
| Purpose | Keeps the current conversation coherent | Remembers important facts next time |
| Where it lives | The current messages | Disk or an external database |
| How it's read | Recent turns go straight into the prompt | Search first, then pull in a small relevant slice |
| Risk | The prompt grows too long | Remembering the wrong person, stale data, incomplete deletion |

What happens when someone changes their mind? You can read more about [updating and deleting memories](../../../resources/agent-memory.en.md#-a-memory-lifecycle). A production **memory policy** also needs to cover consent, separation of users’ data, retention periods and audit records.

<details markdown="1">
<summary>Common issues and what to check before launch</summary>

- Don't store every sentence; decide first whether it's genuinely worth keeping long-term.
- When the same fact shows up again, dedupe or update it instead of piling up new entries.
- When a user moves or changes a preference, let the new memory replace the old one.
- Every user needs their own isolated namespace — no cross-user visibility.
- When a user asks for deletion, you need to find every copy and actually delete it.
- For a full lifecycle, evaluate Mem0, Letta, or LangGraph persistence.

</details>

Once you're done, go back to [C2](../../../stages/06-memory-rag.en.md) for the success check, then move on to [C3](../../../stages/04-agent-frameworks.en.md).
