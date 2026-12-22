# Outreach: HuggingFace 中文社群

> **Status**: not contacted · **Channel**: HF community post / Spaces card / discuss page
> **Primary lang**: en + zh-Hans (HF 國際化)
> **Last updated**: 2026-12-22

**Why this target**: HuggingFace 是英語 ML / agent 生態的中心，但中文社群也越來越大（中國團隊頻繁在 HF 發 model）。HF 沒有「learning roadmap for agentic AI」這個 slot——我們 trilingual + structured 的定位剛好填補。

**Pitch angle**: 我們不是模型 / dataset / Space，我們是「先把 agentic AI 學完再來用 HF」的入口。

**Their counter-value**: HF 流量 + 國際曝光；對英語讀者來說我們的 zh-TW / zh-Hans 段落是 bonus。

---

## Variant 1 — Social post (Twitter / X，~280 chars)

```
For folks asking "where do I start with agentic AI?" — built a trilingual
learning roadmap (zh-TW · zh-Hans · en). Shared basics first, then pick a
track: use an agent, develop with a coding agent, or build your own workflow.
Curated projects, runnable exercises, time estimates per track.

MIT
🔗 github.com/WenyuChiou/awesome-agentic-ai-zh
```

## Variant 2 — HF Community Post / Discuss (200-300 words)

**Title**: Trilingual agentic-AI learning roadmap (shared basics, then three tracks)

**Body**:

```markdown
Hi HF community,

I've been building [awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh)
— a trilingual (zh-TW canonical · zh-Hans · English) learning roadmap for agentic AI:

- **Shared basics (Stages 0–3)**: what an agent is, how a model picks the next
  word, prompts, tools and Skills. No code needed
- **Track A**: use an AI agent directly (hand over a task, connect one tool,
  save a Skill, chain a workflow)
- **Track B**: develop with a coding agent (undo a change, run tests, rules and
  Skills, MCP, from request to merge)
- **Track C**: build your own agentic workflow (Agent Loop, RAG and memory,
  Workflow Graphs and frameworks, evals and deployment)
- **Electives**: Computer Use, Browser Use, sandboxes, and advanced design

Each stop has prerequisites, hands-on exercises, a self-check, and curated
projects across the catalog. The catalog includes MCP servers, Skills,
and integrations grouped by use case — including a section
specifically for the Chinese-language ecosystem (Coze, Qwen-Agent, LangChain
zh learning, etc.).

Some HF community members may find it useful as a "**before you train your
first model**" structured path, especially folks asking where to start with
agents. Trilingual support is genuinely tested (not machine-translated).

MIT, contributors welcome. Popularity and traffic totals are intentionally omitted because they drift.

Happy to take feedback if any HF maintainer thinks specific pages should
reference HF resources more directly (Stage 1 already cites HF transformers
and HF model cards).

— Wenyu
```

## Variant 3 — Email / DM to specific HF maintainer (150 words)

```
Hi <name>,

I built awesome-agentic-ai-zh, a trilingual (zh-TW / zh-Hans / en)
learning roadmap for agentic AI. Everyone reads the shared basics, then picks
one of three tracks, from using an agent directly to building and deploying a
workflow. Popularity metrics are intentionally omitted.

Stage 1 (LLM basics) and station C3 (frameworks) reference HF transformers
and HF Hub fairly heavily. Wondering if there's a HF-side touchpoint that
makes sense — community blog post, discussion thread, or HF Learn linkage.

No urgency, no expectation. If interested, happy to chat. If not, no offense
taken.

— Wenyu
```

---

## Notes

- HF community page: huggingface.co/posts (treat like a discussion forum)
- **Do not** tag random HF people; if pitching to maintainer, identify by past
  ML/agent work specifically

- HF Learn: huggingface.co/learn — if our content ever gets featured, the
  HF Learn audience is exactly our target

- For zh-Hans segment: HF has a 中文社群 page; can post there separately
