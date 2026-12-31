# Progress Tracker

> [繁體中文](./PROGRESS.md) | [简体中文](./PROGRESS.zh-Hans.md) | **English**

Start with Stage 0, then choose one track. Choose **Track A** to hand over small tasks on your phone, **Track B** to have an assistant edit files or write code, or **Track C** to build your own agent.

**How to use this checklist**

1. New to AI agents? Start with [Stage 0](stages/00-foundations.en.md). To try an app right away, [sort a week of messages](tracks/personal/A1-read-messages.en.md).
2. Read the chapter’s **learning goals** and prerequisites, then try the first exercise.
3. Copy this list into your notes or fork the project on GitHub. After each **self-check**, tick the box in your copy. **This is your own record. You don’t need to submit it.**

> Not sure yet? Compare the [three tracks](README.en.md#-course-map), or pick an [exercise that fits your work](#choose-an-exercise-for-your-role). You can ask questions in [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions).

---

<a id="shared-foundations-required-for-both-tracks"></a>
<a id="foundations-for-terminal-users-and-builders"></a>
<a id="shared-foundations"></a>

## Shared foundation

You can work through all four chapters on a phone. Try the code examples if you want to build your own tools.

- [ ] [**Stage 0 — What is an AI agent?**](stages/00-foundations.en.md) I can give an example of a personal agent. I used three meal costs to work out what I spent and what I can claim.
- [ ] [**Stage 1 — Language Models**](stages/01-llm-basics.en.md) I can explain why rain makes the model think of an umbrella, and where to check when a museum is closed.
- [ ] [**Stage 2 — Prompt Design**](stages/02-prompt-engineering.en.md) I planned a trip to Tokyo with a prompt, changed one condition and checked the result.
- [ ] [**Stage 3 — Tools, connections, skills, and memory**](stages/tools-and-skills.en.md) I can tell when the assistant needs a tool or a connected account and when it should ask me first. I can follow the same steps to list missing ingredients for a different dish.

---

<a id="track-a--app-only"></a>
<a id="track-a--use-an-ai-agent-directly"></a>
## Track A · Use a personal agent

- [ ] I can [turn a pile of messages into one list](tracks/personal/A1-read-messages.en.md) and mark what’s “to confirm”. (A1)
- [ ] I can [check my calendar for clashes](tracks/personal/A2-check-calendar.en.md) and take the access back. (A2)
- [ ] I can [save the method as a Skill](tracks/personal/A3-save-the-method.en.md) and reuse it on another week. (A3)
- [ ] I [set a schedule or alarm for every Sunday](tracks/personal/A4-every-sunday.en.md) and know how to pause it. (A4)

Once you finish A1, you can [try the quote project](CAPSTONE.en.md#track-a-project). You can skip the terminal lessons.

---

<a id="track-a--cli-power-user"></a>

<a id="track-a--work-with-files-and-check-changes"></a>

<a id="track-b--develop-with-a-coding-agent"></a>
## Track B · Use a coding agent

Start at B1 and build one dinner page with an assistant. Git is optional.

- [ ] **[B1](tracks/cli/A1-cli-intro.en.md)** The assistant asked me its questions, we made a draft of the dinner page, and I noted the three things it’s missing.
- [ ] **[B2](tracks/cli/A2-cli-workflow.en.md)** In a new chat, it knows that no reply doesn’t count as free. All three gaps in the draft are filled, and I have a Skill for checking.
- [ ] **[B3](stages/05-claude-code-ecosystem.en.md)** I imported `replies.csv` and saw 4, 7 and 6. When the assistant read the replies, it didn’t follow the instruction hidden in a note. Setting up MCP myself is optional.
- [ ] **[B4](tracks/cli/code-and-test.en.md)** I asked once, and it turned the replies into a draft message. When two days tied, it stopped and asked me.
- [ ] **[Shared by B and C](stages/harness-and-loop.en.md)** I know which files the assistant may edit. I’ve seen it check and fix its own work, and stop after three tries.
- [ ] **[Shared by B and C, page two](stages/review-and-trim.en.md)** I checked a case suggested by a second assistant.
- [ ] **[B5](tracks/cli/A3-cli-production.en.md)** All six test cases pass. A friend could use the page without asking me. GitHub is optional.
- [ ] **[Operate web pages](stages/08-agent-interfaces.en.md)** (optional, recommended after B5) I can name the browser actions that need my permission.

---

<a id="track-b--agent-builder"></a>

<a id="track-c--build-your-own-agentic-workflow"></a>
## Track C · Build your own agent

> Want to build your own assistant? Give it one tool first, then connect several steps into a workflow.

- [ ] [**C1 — Tools and the loop**](stages/03-tool-use-and-hello-agent.en.md) My assistant checks Saturday’s and Sunday’s weather by itself, then stops.
- [ ] [**C2 — Look things up and remember preferences**](stages/06-memory-rag.en.md) My assistant finds the notice before it answers. It saves only the preferences I agree to.
- [ ] [**C3 — Arrange the workflow**](stages/04-agent-frameworks.en.md) My assistant lists the steps first. It sends nothing until I type `y`.
- [ ] **[Shared by B and C](stages/harness-and-loop.en.md)** I can write the boundaries, checks and stop conditions for my own workflow.
- [ ] **[Shared by B and C, page two](stages/review-and-trim.en.md)** A second assistant looked for mistakes in a change, and I tried my system prompt with one sentence less.
- [ ] [**C4 — Go live**](stages/07-multi-agent-production.en.md) I rerun six test questions after every change and can find the step that failed. After a power cut, a friend still gets one message.
- [ ] [**B3 — Split up the research (from Track B, optional here)**](resources/coding-agent-reference.en.md#track-b-start) I can name three things to check before asking another assistant to do research.
- [ ] [**Advanced design (optional, shared by B and C)**](stages/07.5-advanced-agentic-concepts.en.md) I can say whether one more check is worth adding.
- [ ] [**Operate web pages and computers (optional)**](stages/08-agent-interfaces.en.md) I know which web actions need my permission, and I can read the run log.

---

<a id="choose-one-audience-branch-matching-your-role"></a>

## Choose an exercise for your role

> Choose a role that fits your work or daily life and try what you’ve learned on a task of your own.

- [ ] <img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" align="absmiddle" alt=""> [**Researcher**](branches/for-researcher.en.md)
- [ ] <img class="course-symbol" src="resources/ui/course/developer.webp" width="28" height="28" align="absmiddle" alt=""> [**Developer**](branches/for-developer.en.md)
- [ ] <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> [**Student or self-learner**](branches/for-student.en.md)
- [ ] <img class="course-symbol" src="resources/ui/course/teacher.webp" width="28" height="28" align="absmiddle" alt=""> [**Teacher**](branches/for-teacher.en.md)
- [ ] <img class="course-symbol" src="resources/ui/course/knowledge-worker.webp" width="28" height="28" align="absmiddle" alt=""> [**Knowledge worker**](branches/for-knowledge-worker.en.md)
- [ ] <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> [**Everyday user**](branches/for-everyday-users.en.md)

---

## Capstone

Choose one track for your capstone. [See the project brief and scoring rubrics](CAPSTONE.en.md)

- [ ] **Track A and B project** — I checked both batches and the product pages, updated the same workbook and can explain why the two weekly reports differ. [See the project](CAPSTONE.en.md#track-a-project)
- [ ] **Track C project** — My price comparison tool waits for approval before editing the workbook. I can restore the last copy if an update fails. Someone else can repeat the steps and get the same result. [See the project](CAPSTONE.en.md#track-b-project)

---

<a id="shortest-viable-path-if-you-only-want-one-recommendation"></a>

## Suggested learning order

On Track A, you can start A1 right after Stage 0. Read Stage 3 before A3. For Track B or C, finish the shared foundation first: `Stage 0 → 1 → 2 → 3`.

- **Track A** (use a personal agent) · `A1 → A2 → A3 → A4`. You can start the quote comparison project once you finish A1. It goes more smoothly after all four.
- **Track B** (use a coding agent) · `B1 → B2 → B3 → B4 → Shared by B and C → B5`. You can start the quote comparison project once you pass B5.
- **Track C** (build your own agent) · `C1 → C2 → C3 → Shared by B and C → C4`. Advanced design is optional.

Want the assistant to use web pages? On any track, you can take the [last chapter](stages/08-agent-interfaces.en.md) as an extra.

Try a role-specific exercise or go straight to the [Capstone](CAPSTONE.en.md).

---

> If you’re stuck on an item, return to that chapter and use its self-check to decide what to practice.
