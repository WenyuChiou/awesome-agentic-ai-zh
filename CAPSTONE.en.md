# Capstone

> [繁體中文](./CAPSTONE.md) | [简体中文](./CAPSTONE.zh-Hans.md) | **English**

Once you finish a track, **build a project you can show someone**. There’s no single right answer. Use the rubric below to see what works and what you could improve.

**Where do I start?**

1. What takes up too much time at work, in your research or at home? Pick **a problem you want to solve**.
2. Check the prerequisites for your track. Make sure you’ve passed the self-check for each required stage.
3. Use the **rubric** to rate each part of your project on a four-point scale from Not yet to Basic, Good or Excellent.
4. Want feedback? Share your project and self-assessment in [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions).

> To review a stage, open that chapter and look for its learning goals, prerequisites and self-check.

---

<a id="track-a-project"></a>

## Track A Capstone — CLI Power User

**Prerequisites** — Pass the self-checks for Stage 0 through Stage 2, A1, A2, the core of Stage 5 (5.1–5.4) and A3. This project focuses on a CLI workflow. Sections 5.5–5.8 and Stage 8 are optional. Stage 8 is recommended.

**Brief**: Assemble a CLI-agent workflow **you will reuse**, automating something you currently do by hand.

**Continuing the A3 handout exercise?** Ask the assistant to [check the handout link](tracks/cli/A3-cli-production.en.md#cli-10). Suppose `README.md` links to `handout.md`, but the file is missing. The first report should locate the link, name the missing file and suggest a fix. Fix it and check that the problem disappears. Save both reports so a classmate can repeat the checks. Share the handout yourself.

**Requirements** (all mandatory):

- A CLI agent (Claude Code or equivalent) at the core
- At least **1** MCP server **or** a skill / command you wrote yourself
- A clear input → a usable artifact out (not "chatting with it")
- **Reproducible by someone else**: include `how to run` (install, configure, run, expected output)
- Handles at least **1 failure case** (missing input, API failure, what happens when the result is wrong)

**Deliverables**: a folder / repo with the artifact + `README` + evidence of at least one real run (log / screenshot / output file) + a reflection under 150 words (where you got stuck, what you'd change next time).

**Time**: 3–8 hours (not counting time spent learning the stages).

### Track A scoring rubric (self-assessed, 4 levels)

<div align="center" markdown="1">

| Dimension | Not yet | Basic | Good | Excellent |
|:---|:---|:---|:---|:---|
| Problem realism | Toy problem | Somewhat useful | Real, will reuse | Real, with a quantifiable metric (time saved / fewer errors etc.) |
| Tool use | Plain chat only | Used a CLI agent | + MCP or self-written skill/command | Multi-component, with justified choices |
| Reproducibility | Only runs for you | Steps incomplete | Others can run it from the README | One-click / fully automated with pre-checks |
| Robustness | Crashes on any error | Risks mentioned | Handles 1 failure | Multiple failures have fallbacks |
| Docs & reflection | None | Has a README | Clear README + reflection | Reflection points to a concrete next improvement |

</div>

---

## Track B Capstone — Agent Builder

**Prerequisites** — Pass the self-checks for Stages 0–8. This includes Stage 7.5, even if you skipped it on your first pass.

**Brief**: Design, build, and **evaluate** a small system that solves a concrete problem. Pick one:

- **A. Multi-agent**: ≥ 2 cooperating agents with orchestration logic; or
- **B. RAG system**: a complete retrieval + generation pipeline.

**Requirements** (all mandatory):

- Has tool use
- Has one outward interface (CLI / API / chat — any one, mapping to Stage 8)
- **Has explicit evaluation**: version an Eval suite with at least 5 development cases + 3 frozen holdout cases; define success criteria, grader, trial count, and baseline, then report quantitative and qualitative results
- **Failure-mode analysis**: write down under what conditions it breaks and how you'd know
- An architecture sketch (a diagram or a paragraph describing components and data flow)

**Deliverables**: a code repo + architecture description + Eval report (dataset version, development/holdout split, per-case results, trial count, baseline, and regression) + `README` + a reflection under 200 words.

**Time**: 8–20 hours (not counting time spent learning the stages).

### Track B scoring rubric (self-assessed, 4 levels)

<div align="center" markdown="1">

| Dimension | Not yet | Basic | Good | Excellent |
|:---|:---|:---|:---|:---|
| Problem definition | Vague | Has a goal | Clear scope, acceptance-checkable | Clear, and states why it's worth doing |
| Architecture | No design | Just runs | Justified multi-agent / RAG choice | Can articulate the trade-offs |
| Implementation correctness | Doesn't run | Main path runs | Handles edge cases | Stable and the code is readable |
| **Evaluation rigor** | Not tested | Tried it a few times by hand | Versioned development/holdout cases, success criteria, and grader | Multiple trials, baseline comparison, rerunnable regression, and no holdout tuning |
| Robustness & failure analysis | None | Risks mentioned | Concrete failure modes | Failures are detected + mitigated |
| Interface & docs | None | Runs | Interface + clear README | Others can use it directly |
| Reflection | None | One sentence | Concrete (names a specific problem in the architecture or component choice) | Points to an architecture-level next step |

</div>

---

## Pick a brief by role (audience flavor)

Same capstone — just swap in your scenario; no need to do a separate one:

- <img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" alt=""> **researcher**: literature Q&A / experiment-log organization / data-preprocessing agent
- <img class="course-symbol" src="resources/ui/course/developer.webp" width="28" height="28" alt=""> **developer**: a review/triage agent inside CI / repo Q&A / automated release notes
- <img class="course-symbol" src="resources/ui/course/teacher.webp" width="28" height="28" alt=""> **teacher**: question generation + grading support / material rewriting / course Q&A (mind the academic-integrity boundary)
- <img class="course-symbol" src="resources/ui/course/knowledge-worker.webp" width="28" height="28" alt=""> **knowledge-worker**: meeting notes → action items / cross-document synthesis / first-draft weekly report
- <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" alt=""> **everyday-user**: personal-data consolidation / scheduling and reminders / repetitive-chore automation

---

## How to show your work

- Choose a category in [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions) and share a link to your project along with your self-assessment.
- Add the project to GitHub or your portfolio. Explain **what you built, how you tested it and what you found**.
- When reviewing someone else’s project, use the rubric for their track and suggest specific improvements to the work.

> Use this rubric for the capstone. To check whether you’ve completed a stage, use that stage’s self-check.
