<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Advanced option: Show the answer while checking the cache

**Streaming** lets you read the first words before the full answer is ready. **Prompt caching** lets a service reuse work on an identical opening passage, such as a long set of instructions.

Pairs with Option B in [C4 — Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable](../../../stages/07-multi-agent-production.en.md). Streaming and caching are experience and cost techniques; they do not replace Approval, Checkpoint, or Recovery.

## 🎯 Learning goals

- Measure your own first-token and total latency instead of copying a fixed number.
- Skip empty chunks correctly and fail when the entire stream contains no text.
- Use `cache_creation_input_tokens` and `cache_read_input_tokens` to describe what actually happened.

## Run the model-free tests first

The first command uses `uv` to create a Python 3.11 environment for this exercise. If you need to [install `uv`](../../../resources/setup-guide.en.md#install-python), reopen your terminal afterwards and check that `uv --version` prints a version number.

Open PowerShell in `examples/stage-7/04-sdk-advanced` and run these commands in order. On macOS or Linux, use the [macOS/Linux commands](#macos-linux).

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

Two `🎉` messages mean the program handled simulated streams and blank replies, and included `cache_control` in the request. The tests never contact a cloud model, so they can’t show a cache hit.

**C4 costs**　Running one exercise or all six locally costs **$0** in model API fees. If you also try cloud versions, add the charges for all calls across the chapter, including any repeats.

<details markdown="1">
<summary>Local · Watch an Ollama response arrive in chunks</summary>

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
ollama pull qwen3.5:4b
.\.venv\Scripts\python.exe starter.py
```

The local version prints text as it arrives. `Total` shows the time for the entire answer in seconds. To measure the wait for the first visible text, see `stream_to_string()` in `starter.py`. It returns `first_token_ms` and `total_latency_ms`. The default display shows only the total. Ollama charges no model API fee. Hardware, electricity and time still have costs.

</details>

<details markdown="1">
<summary>Cloud · Watch Anthropic stream a response and check cache usage</summary>

One run sends a streaming request followed by two requests for the cache demo. All three are billed by usage.

The default model is `claude-haiku-4-5-20251001`. At [standard rates](https://platform.claude.com/docs/en/about-claude/pricing), a million input tokens cost US$1 and a million output tokens cost US$5.

A five-minute cache write costs US$1.25 per million tokens. Reading cached input costs US$0.10 per million.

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
estimated cost =
  normal_input_tokens × $1 / 1M
  + cache_creation_input_tokens × $1.25 / 1M
  + cache_read_input_tokens × $0.10 / 1M
  + output_tokens × $5 / 1M
```

A `cache_read` value above zero on `Call 2` means the second request read from the cache.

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

## Four important terms

- **Chunk**: one small piece of text arriving through a stream; it is not necessarily one token.
- **First-token latency**: time from sending the request to receiving the first displayable text.
- **Total latency**: time until the complete answer finishes.
- **Cache breakpoint**: the place where an API marks the preceding content as reusable.

The cloud demo uses Haiku 4.5, with a minimum of **4,096 tokens** for caching. The program repeats reference text to create a long prefix. The displayed word count differs from a token count. Check the two usage fields below to see what the provider reported.

- `cache_create` displays `cache_creation_input_tokens`. A positive count means the provider created a cache entry.
- `cache_read` displays `cache_read_input_tokens`. A positive count means the provider read from the cache.
- Two zeros mean you saw no evidence of either operation. Check the prefix length, whether the prefixes match and whether the cache expired.

## Change one thing

The cloud version already changes one thing. In `starter_anthropic.py`, the question changes from `2+2` to `3+3` while `big_system` stays the same. Compare `cache_read` on `Call 1` and `Call 2`. Did the second call read from the cache? You can tell from one run without editing the code or paying for another run.

## Success check

- [ ] Streaming prints text in pieces and skips `None`.
- [ ] A stream with no text fails.
- [ ] I can explain why the cloud demo uses a shared prefix of at least 4,096 tokens.
- [ ] You describe creation, a hit, or no observed cache only from usage.

<details markdown="1">
<summary>When caching helps and common problems</summary>

Good fit: the same long system prompt, tool schema, or reference document is reused within a short period.

Poor fit: the prefix changes each time, content is short, or the next call usually arrives after the cache TTL.

Common problems:

- `cache_control` marks the wrong block: put the breakpoint at the end of the stable prefix.
- The second prefix changed: whitespace, tool order, or model changes may create a different cache key.
- Only the theoretical discount is counted: include write premium, read tokens, misses, and output tokens.
- A stream stops halfway: the production UI must mark it incomplete instead of treating half an answer as success.

</details>

## 📚 Required reading and learning resources

- ⭐⭐⭐⭐⭐ [Anthropic Prompt caching documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching): the primary source for minimum length, TTL, breakpoints, and usage fields.
- ⭐⭐⭐⭐⭐ [Anthropic Pricing](https://platform.claude.com/docs/en/about-claude/pricing): recalculate with current prices instead of preserving an old fixed bill.
- ⭐⭐⭐⭐ [Anthropic Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing): explore batch jobs for non-interactive bulk work.
- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) includes a streaming example in **Section 7.4**. You can compare how the two programs put short pieces of text together into one reply.

See the full list in [C4 curated projects](../../../stages/07-multi-agent-production.en.md#-curated-projects).

<small>Packages, cache conditions, and links checked: 2026-08-28 UTC.</small>
