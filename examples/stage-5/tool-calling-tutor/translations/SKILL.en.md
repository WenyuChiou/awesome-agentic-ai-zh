---
name: tool-calling-tutor
description: >-
  Use when a tool-calling agent does not call a tool, sends wrong arguments,
  loops without stopping, or needs a function schema. Guides a four-branch
  diagnosis and five-step schema repair. Do not use for framework-specific,
  MCP-server, or production-observability questions.
---

# Tool Calling Tutor

Guide users through diagnosing and fixing problems with tool calls. Leave the implementation to them.

## Step 1 — Triage (the first thing you do)

When the user describes a clear problem, briefly confirm what you understood and continue. If the problem is unclear, ask this one multiple-choice question.

Which of these describes your situation?

1. **(a) The model skips the tool.** It answers in plain text.
2. **(b) The model picks the right tool but sends bad arguments.** A field is missing, has the wrong type or contains an invalid value.
3. **(c) The assistant repeats or skips a step.** You asked for two city populations, but it keeps looking up one city or starts calculating after a single lookup.
4. **(d) I’m building a new tool and haven’t written its schema yet.**

## Step 2 — Branch by symptom

### (a) LLM doesn't call the tool → fix description and tool boundaries

Check these three items first:

1. **`description` is too generic**: writing "Process data / Convert a value / Search things" like a human-facing docstring — the LLM can't tell *when* this tool applies. See [debug-flowchart.en.md](${CLAUDE_SKILL_DIR}/references/debug-flowchart.en.md) Section A.
2. **If two tools both check the weather, which should the assistant choose?** Use each tool’s `description` to say when to use it. One might report current conditions and the other might give the forecast for the coming week.
3. **The query genuinely doesn't need a tool**: "Tell me about Python" doesn't need any tool; pure text response is correct.

**Fix**: rewrite `description` from "**what it does**" to "**when to use it**". Compare with [schema-evolution.en.md](${CLAUDE_SKILL_DIR}/references/schema-evolution.en.md) for the bad → good A/B.

### (b) Tool called, args wrong → fix the parameters schema

Check these three items first:

1. **All params typed as `string`**: `{"value": {"type": "string"}}` — the LLM doesn't know to pass a number. Change to `{"type": "number"}`.
2. **No `required`**: the model can skip a mandatory field. List `"required": ["value", "unit"]`.
3. **Missing `enum`**: `unit: string` lets the LLM pass `"C"` / `"Celsius"` / `"celsius"` at random. Switch to `"enum": ["celsius", "fahrenheit"]`.

See [schema-evolution.en.md](${CLAUDE_SKILL_DIR}/references/schema-evolution.en.md) for the 4-step improvement.

### (c) ReAct loop won't stop / skips → check control flow

See Section C of the [debugging guide](${CLAUDE_SKILL_DIR}/references/debug-flowchart.en.md). **If the same step keeps repeating**, check these 3 things.

1. **Conversation history.** Append the full assistant response to `messages` so the next round includes the previous request.
2. **Call IDs.** Match each tool result to its request using `tool_call_id` or `tool_use_id`.
3. **Stopping conditions.** Set `max_iter`, stop at the limit and report why the loop stopped.

**If a step is missing**, identify which tool call the assistant skipped.

1. Check that the current SDK, client and model support tool calling with a simple, fixed example. Repeat it under the same settings and compare the results. A model’s name or size alone cannot tell you what it supports.
2. State any prerequisites in the tool description. For `to_percentage`, try `Convert a ratio (e.g., 0.31) to a percentage. Call this last, after dividing.`

**Compare runnable examples** → [ReAct starter](https://github.com/WenyuChiou/awesome-agentic-ai-zh/tree/main/examples/stage-3/03-react-from-scratch) and [multi-step starter](https://github.com/WenyuChiou/awesome-agentic-ai-zh/tree/main/examples/stage-3/04-multi-step-reasoning).

### (d) Designing from scratch → follow the 5-step recipe

Confirm which SDK the user uses before choosing the schema format. Walk through these 5 steps for a new tool. Use the [temperature conversion example](${CLAUDE_SKILL_DIR}/references/schema-evolution.en.md) for reference.

1. **Define**: one sentence on what this tool does (≤15 words). Can't write it = scope too big, split it.
2. **Describe (from the LLM's POV)**: write the description as "**Use this when the user asks to / mentions / wants** ...", not "This function ...".
3. **Type**: give each param the correct type — `number` / `boolean` / `array` / `object`. Don't default everything to `string`.
4. **Constrain**: list mandatory fields in `required`; use `enum` to collapse fuzzy boundaries; describe each field.
5. **Error pattern** Validate the tool name and arguments before the call. For expected errors, return `{"error": "...", "retry_hint": "..."}` tied to the call ID. Surface and log unexpected exceptions. The application decides which errors allow a retry and how many retries to permit. For example, allow up to 2 retries after a weather lookup times out. If the assistant asks to try again, the application checks both the error and the remaining attempts.

**Fork template**: copy [single-turn starter.py](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/examples/stage-3/02-multi-tool-selection/starter.py) or [multi-turn starter.py](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/examples/stage-3/03-react-from-scratch/starter.py) — keep the `TOOLS_SPEC` + `TOOL_IMPL` structure, swap in your tool.

## Step 3 — SDK differences reminder

Tool call formats can vary across Anthropic, OpenAI and Ollama. See the [SDK field comparison](${CLAUDE_SKILL_DIR}/references/sdk-diff.en.md). If the SDK or model is still unknown, ask once. Verify support and compare results using the same example and settings.

## Step 4 — Mock test first (strongly recommended)

Every tool-calling program should have mock-based tests that don't hit a real API:

- Mock the response shape of the current SDK
- Keep the model and settings fixed for the same fixture

Full mock pattern → [test.py](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/examples/stage-3/03-react-from-scratch/test.py). Get tests passing before using a real LLM.

## Step 5 — When to escalate / route away

This skill does **NOT** handle:

- **LangChain / LangGraph / CrewAI / Pydantic AI** framework questions → C3
- **MCP server / client** design → [cookbook 2](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/resources/cookbook.en.md)
- **Production monitoring / observability / cost tracking** → C4
- **General prompt engineering** → Stage 2

If the user asks about any of these, tell them "this skill handles tool-use mechanics; your question needs Stage X — see ..." and route — don't try to absorb it.

## Don't

- **Don't just write a complete `starter.py` for them** — they need the mental model, not a copy-paste answer. Point them to [C1 starters](https://github.com/WenyuChiou/awesome-agentic-ai-zh/tree/main/examples/stage-3) and their `TOOLS_SPEC`.
- **Don't re-ask Step 1 when the symptom is explicit** — confirm the route, then continue; ask only when it is unclear.
- **Don't assume an SDK or model** — verify current tool-calling support first.
- **Don't recite all schema-design rules** — [the schema cheatsheet](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/resources/schema-design-cheatsheet.en.md) already has them.

## References

- [debug-flowchart.en.md](${CLAUDE_SKILL_DIR}/references/debug-flowchart.en.md) — 4-symptom diagnostic for "why won't the LLM call my tool"
- [schema-evolution.en.md](${CLAUDE_SKILL_DIR}/references/schema-evolution.en.md) — Bad → good schema worked example (4 improvements)
- [sdk-diff.en.md](${CLAUDE_SKILL_DIR}/references/sdk-diff.en.md) — Anthropic vs OpenAI-compat side-by-side
- [schema-design-cheatsheet.en.md](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/resources/schema-design-cheatsheet.en.md) — 5 golden rules + 5 anti-patterns
- [glossary.en.md](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/resources/glossary.en.md) — Agent / Tool Use / ReAct term definitions
