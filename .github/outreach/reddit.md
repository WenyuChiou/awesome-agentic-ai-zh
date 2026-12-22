# Outreach draft — Reddit

> **Status**: draft, not submitted. Maintainer posts manually, ONE
> subreddit per day max, tailored each time (cross-posting identical
> text reads as spam and gets auto-removed). Always disclose you're the
> author. Read each sub's rules + "self-promotion" policy first.

## Targets (priority order)

| Sub | Why | Rule note |
|---|---|---|
| r/AI_Agents | Exact audience (agent builders) | Self-promo tolerated if it's substantive + you engage |
| r/LocalLLaMA | Huge, builder-heavy, likes curation | No pure self-promo on weekends; lead with value |
| r/ClaudeAI | Track B covers MCP and Skills, with a Claude Code reference section | Fits; flair appropriately |
| r/learnmachinelearning | "How do I learn agents" asked daily | Post as a resource, not a launch |
| r/MachineLearning | Strict; only if framed as a resource, low priority | Needs heavy substance, mod-gated — optional |

## r/AI_Agents (primary)

**Title**: `A staged roadmap to learn agentic AI (not a flat awesome-list) — feedback wanted`

**Body**:
```
I kept seeing "awesome-X" lists for agents — useful as references, but
none gave an ORDER to actually learn in. So I built a sequenced roadmap
and I'd like this sub to poke holes in the sequencing.

- Shared basics first: what an agent is, how a model works, prompts, tools and
  Skills. No code needed.
- Then 3 tracks: use an agent directly, develop with a coding agent, or build
  your own workflow (Agent Loop → RAG/memory → graphs → evals and deployment).
  Each stop has entry conditions + an end self-check.
- First exercises for 5 roles (researcher / dev / teacher / knowledge worker /
  everyday user).
- Curated projects (audience / what it teaches / how to run)
  + small runnable exercises. MIT.

Trilingual (the project is Chinese-origin but the English edition is
fully maintained, not MT slop). Rendered site:
https://wenyuchiou.github.io/awesome-agentic-ai-zh/

Honest bias: the coding-agent reference section uses Claude Code as its
worked example. What I want: where is the order wrong, and what's a glaring
omission?
```

## r/LocalLLaMA (variant — lead with the local-LLM angle)

**Title**: `Trilingual agentic-AI roadmap — code exercises run on Ollama/local first, Claude as the prod reference`

**Body**: (same skeleton, swap first paragraph)
```
Built a staged learn-path for agentic AI. Relevant to this sub
specifically: the hands-on exercises are dual-path — Ollama / local
runner first (llama.cpp, LocalAI, MLX listed), with Claude/Anthropic as
the production reference, so you can do the code exercises locally before
spending an API cent.
```
(then the same basics / 3-tracks / link / "honest bias" / "feedback
wanted" tail as r/AI_Agents)

## r/ClaudeAI (variant — lead with the ecosystem depth)

**Title**: `A learning path for coding agents: undo a change, run tests, save rules and Skills, connect MCP, merge`

**Body**: lead paragraph emphasising Track B and the Claude Code reference
section in B4 as the differentiator vs framework-only tutorials;
same tail.

## r/learnmachinelearning (variant — resource framing, not launch)

**Title**: `Resource: a free, staged roadmap for learning AI agents (with exit self-checks)`

**Body**: frame as "for the recurring 'how do I start with agents'
question" — emphasise the shared basics (Stages 0–3) + the self-check
gating; same link; lighter on the Track C detail.

## Don'ts
- ❌ Identical body across subs (auto-spam-flag).
- ❌ "Please star/upvote".
- ❌ Drive-by post then disappear — must reply to comments for ~24h.
- ❌ Posting to r/MachineLearning without resource framing (removal).
