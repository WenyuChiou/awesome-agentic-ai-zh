# Progress Tracker

> [繁體中文](./PROGRESS.md) | [简体中文](./PROGRESS.zh-Hans.md) | **English**

Want to use an existing assistant? Choose **Track A** and use a chat app or a terminal. Want to build your own tool? Choose **Track B**.

**How to use this checklist**

1. New to AI agents? Start with [Stage 0](stages/00-foundations.en.md). To try an app right away, [check a reminder](branches/for-everyday-users.en.md#reminder-practice).
2. Read the chapter’s **learning goals** and prerequisites, then try the first exercise.
3. Once you pass the **self-check**, come back and tick the box. Copy this list or fork the project on GitHub. **This is your own record. You don’t need to submit it.**

> Unsure which path to take? Compare the two tracks in [`README.en.md`](README.en.md) and explore the role guides in [`branches/DESIGN.md`](branches/DESIGN.md). You can ask questions in [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions).

---

## Track A · App only

- [ ] I can [check a reminder](branches/for-everyday-users.en.md#reminder-practice) against its source. No time was invented and nothing was sent.
- [ ] **Optional** · I checked [two fictional calendars](branches/for-everyday-users.en.md#agent-permissions). If the times don’t match, the assistant asks me without changing either calendar.

Once you can check a draft, [try the quote project](CAPSTONE.en.md#track-a-project). You can skip the terminal lessons.

<a id="shared-foundations-required-for-both-tracks"></a>

<a id="foundations-for-terminal-users-and-builders"></a>

## Shared foundations

You can do the chat exercises in all three lessons on a phone. Try the code examples if you want to build your own tools.

- [ ] **Stage 0 — What is an AI agent?** · [`stages/00-foundations.en.md`](stages/00-foundations.en.md)
  Give an example of a personal agent. Use three meal costs to check what you spent and what you can claim.

- [ ] **Stage 1 — LLM Basics** · [`stages/01-llm-basics.en.md`](stages/01-llm-basics.en.md)
  Compare the reply with the group chat. Who answered? Which times are still uncertain?

- [ ] **Stage 2 — Prompt Design** · [`stages/02-prompt-engineering.en.md`](stages/02-prompt-engineering.en.md)
  Compare answers with and without an example, then try the self-check.

---

## Track A — CLI Power User

> This is the terminal part of Track A. After Stages 0–2, start with A1 to edit a file and check the result. App users can skip this section.

- [ ] **A1 — CLI Agent Introduction + Selection** · [`tracks/cli/A1-cli-intro.en.md`](tracks/cli/A1-cli-intro.en.md)
- [ ] **A2 — CLI Workflow Patterns** · [`tracks/cli/A2-cli-workflow.en.md`](tracks/cli/A2-cli-workflow.en.md)
- [ ] **Stage 5 — Claude Code Ecosystem (core sections 5.1–5.4)** · [`stages/05-claude-code-ecosystem.en.md`](stages/05-claude-code-ecosystem.en.md)
- [ ] **A3 — Integration & Production** · [`tracks/cli/A3-cli-production.en.md`](tracks/cli/A3-cli-production.en.md)
- [ ] **Stage 8 — Agent Interfaces (optional for Track A, recommended after A3)** · [`stages/08-agent-interfaces.en.md`](stages/08-agent-interfaces.en.md)

---

## Track B — Agent Builder

> Want to build your own assistant? Give it one tool first, then connect several steps into a workflow.

- [ ] **Stage 3 — Tool Use & Your First Agent Loop** ⭐ · [`stages/03-tool-use-and-hello-agent.en.md`](stages/03-tool-use-and-hello-agent.en.md)
- [ ] **Stage 4 — Workflow Graphs & Agent Frameworks** · [`stages/04-agent-frameworks.en.md`](stages/04-agent-frameworks.en.md)
- [ ] **Stage 5 — Claude Code Ecosystem** ⭐⭐(shared by both tracks)· [`stages/05-claude-code-ecosystem.en.md`](stages/05-claude-code-ecosystem.en.md#track-b-start)
  Start at 5.5. Split up the research on local attractions and check the sources.
- [ ] **Stage 6 — Context Management: RAG and Memory** · [`stages/06-memory-rag.en.md`](stages/06-memory-rag.en.md)
- [ ] **Stage 7 — Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable** · [`stages/07-multi-agent-production.en.md`](stages/07-multi-agent-production.en.md)
- [ ] **Stage 7.5 — Advanced Agentic Concepts (optional)** · [`stages/07.5-advanced-agentic-concepts.en.md`](stages/07.5-advanced-agentic-concepts.en.md)
- [ ] **Stage 8 — Agent Interfaces (Track B core)** · [`stages/08-agent-interfaces.en.md`](stages/08-agent-interfaces.en.md)

---

<a id="choose-one-audience-branch-matching-your-role"></a>

## Choose an exercise for your role

> Choose a role that fits your work or daily life and try what you’ve learned on a task of your own.

- [ ] <img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" alt=""> **Researcher** · [`branches/for-researcher.en.md`](branches/for-researcher.en.md)
- [ ] <img class="course-symbol" src="resources/ui/course/developer.webp" width="28" height="28" alt=""> **Developer** · [`branches/for-developer.en.md`](branches/for-developer.en.md)
- [ ] <img class="course-symbol" src="resources/ui/course/teacher.webp" width="28" height="28" alt=""> **Teacher** · [`branches/for-teacher.en.md`](branches/for-teacher.en.md)
- [ ] <img class="course-symbol" src="resources/ui/course/knowledge-worker.webp" width="28" height="28" alt=""> **Knowledge worker** · [`branches/for-knowledge-worker.en.md`](branches/for-knowledge-worker.en.md)
- [ ] <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" alt=""> **Everyday user** · [`branches/for-everyday-users.en.md`](branches/for-everyday-users.en.md)

---

## Capstone

Choose one track for your capstone. [See the project brief and scoring rubrics](CAPSTONE.en.md)

- [ ] **Track A Capstone** — I checked both batches and the product pages, updated the same workbook and can explain why the two weekly reports differ. [Track A](CAPSTONE.en.md#track-a-project)
- [ ] **Track B Capstone** — My price comparison tool waits for approval before editing the workbook. I can restore the last copy if an update fails. Someone else can repeat the steps and get the same result. [Track B](CAPSTONE.en.md#track-b-project)

---

<a id="shortest-viable-path-if-you-only-want-one-recommendation"></a>

## Suggested learning order

Using an app? Check a reminder draft on Track A, then start the quote comparison project.

Using a terminal or building a tool? Start with `Stage 0 → Stage 1 → Stage 2`, then choose a track.

- **Track A** (terminal) · `A1 → A2 → Stage 5 → A3`. Start the project once you pass A3. Stage 8 is optional. Try it if you want your assistant to use a browser.
- **Track B** (build a tool) · `Stage 3 → Stage 4 → Stage 5 → Stage 6 → Stage 7 → Stage 8`. Stage 7.5 is optional.

Try a role-specific exercise or go straight to the [Capstone](CAPSTONE.en.md).

---

> If you’re stuck on an item, return to that chapter and use its self-check to decide what to practice.
