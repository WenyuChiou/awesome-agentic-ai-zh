# Progress Tracker

> [繁體中文](./PROGRESS.md) | [简体中文](./PROGRESS.zh-Hans.md) | **English**

Start with the shared foundation, then choose one track. Choose **Track A** to use an assistant directly, **Track B** to have an assistant edit files or write code, or **Track C** to build your own workflow.

**How to use this checklist**

1. New to AI agents? Start with [Stage 0](stages/00-foundations.en.md). To try an app right away, [check a reminder](branches/for-everyday-users.en.md#reminder-practice).
2. Read the chapter’s **learning goals** and prerequisites, then try the first exercise.
3. Once you pass the **self-check**, come back and tick the box. Copy this list or fork the project on GitHub. **This is your own record. You don’t need to submit it.**

> Unsure which path to take? Compare the three tracks in [`README.en.md`](README.en.md) and explore the role guides in [`branches/DESIGN.md`](branches/DESIGN.md). You can ask questions in [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions).

---

<a id="track-a--app-only"></a>
## Track A · Use an AI agent directly

- [ ] I can [check a draft reminder](branches/for-everyday-users.en.md#reminder-practice) against its source. The assistant didn’t guess a time and nothing was sent. (A1)
- [ ] I can name [the permissions this task doesn’t need](branches/for-everyday-users.en.md#agent-permissions). If the times don’t match, the assistant asks me. (A2)
- [ ] I [made a Skill](branches/for-everyday-users.en.md#make-a-skill) for something I do often. It still works with different people and times. (A3)
- [ ] I [connected several steps into a workflow](branches/for-everyday-users.en.md#build-a-workflow). It stops when it should ask me. (A4)

Once you finish A1, you can [try the quote project](CAPSTONE.en.md#track-a-project). You can skip the terminal lessons.

<a id="shared-foundations-required-for-both-tracks"></a>

<a id="foundations-for-terminal-users-and-builders"></a>

<a id="shared-foundations"></a>

## Shared foundation

You can work through all four chapters on a phone. Try the code examples if you want to build your own tools.

- [ ] **Stage 0 — What is an AI agent?** · [`stages/00-foundations.en.md`](stages/00-foundations.en.md)
  Give an example of a personal agent. Use three meal costs to check what you spent and what you can claim.

- [ ] **Stage 1 — Language Models** · [`stages/01-llm-basics.en.md`](stages/01-llm-basics.en.md)
  Explain why rain suggests an umbrella and where to verify a museum’s opening hours.

- [ ] **Stage 2 — Prompt Design** · [`stages/02-prompt-engineering.en.md`](stages/02-prompt-engineering.en.md)
  Plan a trip to Tokyo, change one condition in the prompt and check the result.

- [ ] **Stage 3 — Tools, connections, skills, and memory** · [`stages/tools-and-skills.en.md`](stages/tools-and-skills.en.md)
  I can tell which tasks need a tool, which need a connected account and which the assistant should ask me about first. I’ve used a step card once.

---

<a id="track-a--cli-power-user"></a>

<a id="track-a--work-with-files-and-check-changes"></a>

## Track B — Have an assistant edit files, then check the changes

Want an assistant to read and edit files? Start at B1.

- [ ] **[B1](tracks/cli/A1-cli-intro.en.md)** I can have the assistant change just one line, then restore the file.
- [ ] **[B2](tracks/cli/code-and-test.en.md)** I can use tests to confirm the code is fixed, and I can go back to a save point.
- [ ] **[B3](tracks/cli/A2-cli-workflow.en.md)** I opened a new chat without repeating the rules, and the assistant still ran the tests. I also made a Skill that checks work before I share it.
- [ ] **[B4](stages/05-claude-code-ecosystem.en.md)** I can let the assistant read only the recipe folder. I also checked that it can’t read the diary next to it.
- [ ] **[Shared by B and C](stages/harness-and-loop.en.md)** I can say which actions need my approval first. I’ve seen a check block a mistake, and I’ve set how many tries to allow before it stops.
- [ ] **[B5](tracks/cli/A3-cli-production.en.md)** I can review the plan first, then check the result. I merge only after I’ve seen the changes and the checks are green.
- [ ] **[Operate web pages](stages/08-agent-interfaces.en.md)** (optional, recommended after B5) I can name the browser actions that need my permission.

---

<a id="track-b--agent-builder"></a>

## Track C — Build your own agentic workflow

> Want to build your own assistant? Give it one tool first, then connect several steps into a workflow.

- [ ] **C1 — Tool Use & Your First Agent Loop** ⭐ · [`stages/03-tool-use-and-hello-agent.en.md`](stages/03-tool-use-and-hello-agent.en.md)
- [ ] **C2 — Memory and RAG** · [`stages/06-memory-rag.en.md`](stages/06-memory-rag.en.md)
- [ ] **C3 — Arrange the workflow: Workflow Graphs & Agent Frameworks** · [`stages/04-agent-frameworks.en.md`](stages/04-agent-frameworks.en.md)
- [ ] **[Shared by B and C](stages/harness-and-loop.en.md)** I can write the boundaries, checks and stop conditions for my own workflow.
- [ ] **C4 — Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable** · [`stages/07-multi-agent-production.en.md`](stages/07-multi-agent-production.en.md)
- [ ] **B4 — Split up the research (optional, shared with Track B)** · [`stages/05-claude-code-ecosystem.en.md`](stages/05-claude-code-ecosystem.en.md#track-b-start)
  Start at 5.5. Split up the research on local attractions and check the sources.
- [ ] **Advanced design (optional, shared by B and C)** · [`stages/07.5-advanced-agentic-concepts.en.md`](stages/07.5-advanced-agentic-concepts.en.md)
- [ ] **Operate web pages and computers (optional)** · [`stages/08-agent-interfaces.en.md`](stages/08-agent-interfaces.en.md)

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

- [ ] **Track A and B project** — I checked both batches and the product pages, updated the same workbook and can explain why the two weekly reports differ. [See the project](CAPSTONE.en.md#track-a-project)
- [ ] **Track C project** — My price comparison tool waits for approval before editing the workbook. I can restore the last copy if an update fails. Someone else can repeat the steps and get the same result. [See the project](CAPSTONE.en.md#track-b-project)

---

<a id="shortest-viable-path-if-you-only-want-one-recommendation"></a>

## Suggested learning order

Start with the shared foundation, `Stage 0 → 1 → 2 → 3`, then choose a track.

- **Track A** (use an assistant directly) · `A1 → A2 → A3 → A4`. You can start the quote comparison project once you finish A1.
- **Track B** (have an assistant edit files and write code) · `B1 → B2 → B3 → B4 → Shared by B and C → B5`. You can start the quote comparison project once you pass B5.
- **Track C** (build your own workflow) · `C1 → C2 → C3 → Shared by B and C → C4`. Advanced design is optional.

Want the assistant to use web pages? On any track, you can take the [last chapter](stages/08-agent-interfaces.en.md) as an extra.

Try a role-specific exercise or go straight to the [Capstone](CAPSTONE.en.md).

---

> If you’re stuck on an item, return to that chapter and use its self-check to decide what to practice.
