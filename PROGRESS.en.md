# Progress Tracker

> [繁體中文](./PROGRESS.md) | [简体中文](./PROGRESS.zh-Hans.md) | **English**

Start with the shared foundation, then choose one track. Choose **Track A** to hand over small tasks on your phone, **Track B** to have an assistant edit files or write code, or **Track C** to build your own agent.

**How to use this checklist**

1. New to AI agents? Start with [Stage 0](stages/00-foundations.en.md). To try an app right away, [check a reminder](branches/for-everyday-users.en.md#reminder-practice).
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
- [ ] [**Stage 3 — Tools, connections, skills, and memory**](stages/tools-and-skills.en.md) I can tell which tasks need a tool, which need a connected account and which the assistant should ask me about first. I’ve used a step card once.

---

<a id="track-a--app-only"></a>
<a id="track-a--use-an-ai-agent-directly"></a>
## Track A · Use a personal agent

- [ ] I can [check a draft reminder](branches/for-everyday-users.en.md#reminder-practice) against its source. The assistant didn’t guess a time and nothing was sent. (A1)
- [ ] I can name [the permissions this task doesn’t need](branches/for-everyday-users.en.md#agent-permissions). If the times don’t match, the assistant asks me. (A2)
- [ ] I [made a Skill](branches/for-everyday-users.en.md#make-a-skill) for something I do often. It still works with different people and times. (A3)
- [ ] I [connected several steps into a workflow](branches/for-everyday-users.en.md#build-a-workflow). It stops when it should ask me. (A4)

Once you finish A1, you can [try the quote project](CAPSTONE.en.md#track-a-project). You can skip the terminal lessons.

---

<a id="track-a--cli-power-user"></a>

<a id="track-a--work-with-files-and-check-changes"></a>

<a id="track-b--develop-with-a-coding-agent"></a>
## Track B · Use a coding agent

Want an assistant to read and edit files? Start at B1.

- [ ] **[B1](tracks/cli/A1-cli-intro.en.md)** I can have the assistant change just one line, then restore the file.
- [ ] **[B2](tracks/cli/code-and-test.en.md)** I can use tests to confirm the code is fixed, and I can go back to a save point.
- [ ] **[B3](tracks/cli/A2-cli-workflow.en.md)** I opened a new chat without repeating the rules, and the assistant still ran the tests. I also made a Skill that checks work before I share it.
- [ ] **[B4](stages/05-claude-code-ecosystem.en.md)** I read the recipe through `recipes`, verified the diary denial in the tool log and removed the connection. A chat reply alone doesn’t count. Skipped setup? Explain read-only access, the folder limit and how to disconnect instead.
- [ ] **[Shared by B and C](stages/harness-and-loop.en.md)** I can say which actions need my approval first. I’ve seen a check block a mistake, and I’ve set how many tries to allow before it stops.
- [ ] **[Shared by B and C, page two](stages/review-and-trim.en.md)** A second assistant looked for mistakes in a change, and I deleted one kind of rule I no longer need.
- [ ] **[B5](tracks/cli/A3-cli-production.en.md)** I can review the plan first, then check the result. I merge only after I’ve seen the changes and the checks are green.
- [ ] **[Operate web pages](stages/08-agent-interfaces.en.md)** (optional, recommended after B5) I can name the browser actions that need my permission.

---

<a id="track-b--agent-builder"></a>

<a id="track-c--build-your-own-agentic-workflow"></a>
## Track C · Build your own agent

> Want to build your own assistant? Give it one tool first, then connect several steps into a workflow.

- [ ] [**C1 — Tool Use & Your First Agent Loop**](stages/03-tool-use-and-hello-agent.en.md) I can say where 26°C came from, and I’ve seen a request get blocked.
- [ ] [**C2 — Look things up and remember preferences**](stages/06-memory-rag.en.md) My assistant finds the notice before it answers. It saves only the preferences I agree to.
- [ ] [**C3 — Arrange the workflow: Workflow Graphs & Agent Frameworks**](stages/04-agent-frameworks.en.md) I can draw who decides at each step, and I’ve run the five offline tests.
- [ ] **[Shared by B and C](stages/harness-and-loop.en.md)** I can write the boundaries, checks and stop conditions for my own workflow.
- [ ] **[Shared by B and C, page two](stages/review-and-trim.en.md)** A second assistant looked for mistakes in a change, and I tried my system prompt with one sentence less.
- [ ] [**C4 — Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable**](stages/07-multi-agent-production.en.md) I can look up the record of any run. Nothing is published without approval, and a rerun doesn’t publish twice.
- [ ] [**B4 — Split up the research (optional, shared with Track B)**](stages/05-claude-code-ecosystem.en.md#track-b-start) I read 5.5 and can name the three checks to make before handing work to another assistant.
- [ ] [**Advanced design (optional, shared by B and C)**](stages/07.5-advanced-agentic-concepts.en.md) I can say whether one more check is worth adding.
- [ ] [**Operate web pages and computers (optional)**](stages/08-agent-interfaces.en.md) I know which web actions need my permission, and I can read the run log.

---

<a id="choose-one-audience-branch-matching-your-role"></a>

## Choose an exercise for your role

> Choose a role that fits your work or daily life and try what you’ve learned on a task of your own.

- [ ] <img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" align="absmiddle" alt=""> [**Researcher**](branches/for-researcher.en.md)
- [ ] <img class="course-symbol" src="resources/ui/course/developer.webp" width="28" height="28" align="absmiddle" alt=""> [**Developer**](branches/for-developer.en.md)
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

Start with the shared foundation, `Stage 0 → 1 → 2 → 3`, then choose a track.

- **Track A** (use a personal agent) · `A1 → A2 → A3 → A4`. You can start the quote comparison project once you finish A1. It goes more smoothly after all four.
- **Track B** (use a coding agent) · `B1 → B2 → B3 → B4 → Shared by B and C → B5`. You can start the quote comparison project once you pass B5.
- **Track C** (build your own agent) · `C1 → C2 → C3 → Shared by B and C → C4`. Advanced design is optional.

Want the assistant to use web pages? On any track, you can take the [last chapter](stages/08-agent-interfaces.en.md) as an extra.

Try a role-specific exercise or go straight to the [Capstone](CAPSTONE.en.md).

---

> If you’re stuck on an item, return to that chapter and use its self-check to decide what to practice.
