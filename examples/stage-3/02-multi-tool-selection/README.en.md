<div align="right">
  <a href="./README.md">繁體中文</a> | <a href="./README.zh-Hans.md">简体中文</a> | <strong>English</strong>
</div>

# Exercise 2: Three tools, pick the right one

Corresponds to [C1 — Tool Use & Your First Agent Loop](../../../stages/03-tool-use-and-hello-agent.en.md) Exercise 2.
> 🎓 **How to use this**: First run the provided `starter.py` (`python starter.py`), then change exactly one small thing and run the existing test again: `python test.py`. If the test fails, undo or fix that one change and try again. You do not need to rename the file or rewrite the whole solution. See [`docs/HOW_TO_USE.en.md`](../../../docs/HOW_TO_USE.en.md) for the full method.

> 📚 **Start with tool selection.** Read the three tool descriptions. Which line tells you to use `calculator` for the arithmetic problem?
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents) — a chapter-by-chapter course in Chinese. **This exercise maps to hello-agents' tool-calling / multi-tool dispatch chapter**
> - [Anthropic Tool Use Cookbook](https://github.com/anthropics/claude-cookbooks/tree/main/tool_use) (complete notebooks: single tool → multi-tool → parallel)
> - Full references in [C1 curated projects](../../../stages/03-tool-use-and-hello-agent.en.md#-curated-projects)


## Why this matters

Ask the model, “Do I have a meeting tomorrow?” Will it pick `web_search`, `calculator` or `calendar_lookup`? Change the `name`, `description` or `parameters` in a tool’s schema and see whether the model makes a different choice.

<a id="how-to-run--two-paths"></a>
## How to run — two versions

<a id="path-a-default-free-local"></a>
### Local version (default, free)

Open Ollama first. To start it yourself, **open a second terminal**, run `ollama serve` and leave that window open. Then come back to this one.

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b
python starter.py
```

Budget: **$0 API cost**; hardware, memory, and electricity are excluded.

<a id="path-b-anthropic-cloud-comparison"></a>
### Cloud version (Anthropic, for comparison)

```powershell
pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "your-key"
python starter_anthropic.py
```

Budget: reserve **$0.05** per run. Actual cost is `input tokens × $1 / 1,000,000 + output tokens × $5 / 1,000,000`; Tool Use also adds prompt tokens. Prices checked on `2026-08-27`.

Expected output (local version). The program prints in Chinese, so this is a translation:

```
❓ Question: What is (19 * 42) - 8? Use the best available tool. (using Ollama qwen2.5:3b)
   tool: calculator
   tool_input: {'expression': '(19 * 42) - 8'}
   observation: 790
✅ Exercise 2 passed — you ran multi-tool selection locally on qwen2.5:3b, $0/run
```

## Validate the logic without API credits (mock-based)

```powershell
python test.py            # tests the local version, starter.py
python test_anthropic.py  # tests the cloud version, starter_anthropic.py
```

Both tests use `unittest.mock`, so they make no real API calls and cost $0. The local version returns the OpenAI-compatible shape. The cloud version returns Anthropic content blocks.

<a id="sdk-differences-between-the-two-paths"></a>
## SDK differences between the two versions

Three key differences (everything else is identical):

| Part | Cloud version (Anthropic) | Local version (OpenAI-compat / Ollama) |
|---|---|---|
| Schema wrap | `tools=[{name, description, input_schema}, ...]` | `tools=[{"type": "function", "function": {name, description, parameters}}, ...]` |
| Reading tool call | `resp.content[i].type == "tool_use"` | `resp.choices[0].message.tool_calls[i]` |
| input format | `call.input` is already a dict | `call.function.arguments` is a JSON string — needs `json.loads(...)` |

**To compare models**, use the same prompt, tool schema and test questions. Record how often each model picks the right tool and where it goes wrong.

## Common pitfalls

The most common failure in multi-tool design is descriptions that read like documentation, not decision rules:

- `calendar_lookup` described as "calendar" is ambiguous with `web_search`; "look up events for a specific date" is clearer
- `web_search` is for "external / recent / uncertain info", `calculator` for arithmetic — the clearer the boundary, the fewer wrong picks
- Models may react differently to description quality; do not assume one is more stable. Measure with the same fixed eval.

## Want smarter answers?

Default is the pinned ID `claude-haiku-4-5-20251001`. To compare Sonnet:

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

Or in the local version, try `qwen2.5:7b`; measure behavior and cost with the same fixed eval:

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
```

`MODEL` stays set in this terminal. To go back to the default, run `Remove-Item Env:MODEL` (`unset MODEL` on macOS or Linux).

## Extensions

- **Add more tools** — add one entry each to `TOOLS_SPEC`, `TOOL_IMPL` and `TOOL_FIELDS`
- **Make it multi-turn ReAct** — wrap the single call in a `while` loop; see [`../03-react-from-scratch/`](../03-react-from-scratch/)
- **Dig into schema design** — see [`../06-schema-design/`](../06-schema-design/) for a bad vs good schema A/B
