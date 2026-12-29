# How we run Scrum on this project (solo edition)

You are one person, so you play three roles. Be honest about which one you're in.

| Role | You, when you're... | Owns |
|---|---|---|
| **Product Owner** | deciding *what* to build and in what order | `docs/BACKLOG.md`, priorities, acceptance criteria |
| **Developer** | writing the code, tests, docs | the sprint's tasks, Definition of Done |
| **Scrum Master** | protecting the process | timeboxes, retros, removing blockers |
| *Coach / reviewer* | Claude | reviews your PRs, answers questions, never writes the code for you |

## Cadence

- **Sprint length:** 2 weeks (Mon to Fri of the next week). Sprint 0 is a short setup sprint.
- **Capacity assumption:** about 2–3 focused hours a day, 5 days a week. That's about **20 story points a sprint**.
  Change it after Sprint 1 based on your real velocity.
- **Release target:** `v1.0.0` on **Fri 26 Mar 2027**.

| Sprint | Dates | Goal |
|---|---|---|
| 0 | Wed 23 Dec 2026 – Sun 3 Jan 2027 | Foundations: tools, sample DB, config, CI skeleton |
| 1 | Mon 4 Jan – Fri 15 Jan 2027 | First agent: question in, SQL out (from a script) |
| 2 | Mon 18 Jan – Fri 29 Jan 2027 | Safe execution: validate, run read-only, self-correct |
| 3 | Mon 1 Feb – Fri 12 Feb 2027 | Real agent: tool-use loop, schema retrieval, follow-ups |
| 4 | Mon 15 Feb – Fri 26 Feb 2027 | Evaluation: golden set, accuracy metrics, CI gate |
| 5 | Mon 1 Mar – Fri 12 Mar 2027 | API + hardening: endpoints, auth, limits, logging, guardrails |
| 6 | Mon 15 Mar – Fri 26 Mar 2027 | Deploy & release v1.0.0 |

## Ceremonies (time-boxed)

| Ceremony | When | Timebox | Output |
|---|---|---|---|
| Sprint Planning | Day 1 of the sprint | 45 min | Sprint goal + committed tasks in the sprint file |
| Daily Stand-up | Every working day, before coding | 5 min | One entry in `docs/scrum/standup-log.md` |
| Backlog Refinement | Wednesday of week 1 | 30 min | Next sprint's stories estimated and "ready" |
| Sprint Review | Last day, first half | 30 min | Demo recording or notes (`templates/sprint-review.md`) |
| Retrospective | Last day, after review | 20 min | One concrete improvement for next sprint (`templates/retro.md`) |

**Stand-up questions:** What did I finish yesterday? What will I finish today? What is blocking me?

## Artifacts

- **Product Backlog:** `docs/BACKLOG.md` (epics + user stories, ordered by priority)
- **Sprint Backlog:** `docs/sprints/sprint-0N.md` (tasks, points, deadlines, status)
- **Increment:** whatever is merged to `main` and meets the Definition of Done
- Optional: mirror the tasks into a GitHub Projects board (columns: To Do / In Progress / In Review / Done)

## Estimation

Fibonacci story points: 1 (under 1h), 2 (an evening), 3 (1–2 days), 5 (3–4 days), 8 (most of a week; split it if you can).
Anything bigger than 8 must be split before it enters a sprint.

## Definition of Ready (a task can enter a sprint when…)

- It has acceptance criteria you can test
- It is estimated, and is 8 points or less
- Its dependencies are done or in the same sprint

## Definition of Done (a task is done when…)

- [ ] Code is on a branch `feat/<task-id>-short-name` and merged via PR (even solo: PRs give you a review habit)
- [ ] Unit tests written and passing (`pytest`)
- [ ] `ruff check` and `mypy` pass
- [ ] No secrets in code; config comes from env
- [ ] Docstrings for public functions; README/docs updated if behaviour changed
- [ ] Acceptance criteria all checked off in the sprint file
- [ ] Reviewed (ask Claude: *"review my PR for task S1-T05, don't rewrite it, just point out problems"*)

## Git workflow

```
main  (always green, deployable)
 └── feat/S1-T05-schema-introspector   (one branch per task)
```
Commit messages: `S1-T05: add FK extraction to introspector`.

## Working with Claude as your coach

Good prompts for learning:
- "Explain the concept behind S2-T03 before I start. No code."
- "Here's my approach for X. What will break in production?"
- "I'm stuck on this error: … Give me a hint, not the fix."
- "Review my branch against the acceptance criteria for S3-T04."

## Deadline rules

- Every task has a **due date**. If you miss one, don't silently slip it. Write it in the stand-up log and
  decide (as PO) whether to cut scope or move it to the next sprint.
- **Never move the sprint end date.** Cut scope instead. That's the core Scrum discipline.
