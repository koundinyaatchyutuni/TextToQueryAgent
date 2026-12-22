# Sprint 4: Evaluation (you can't improve what you don't measure)
**Dates:** Mon 15 Feb – Fri 26 Feb 2027 · **Capacity:** ~20 pts
**Sprint goal:** One command tells me the agent's accuracy, latency and cost, and CI blocks a merge that makes accuracy worse.

| ID | Task | Pts | Due | Status |
|---|---|---|---|---|
| S4-T01 | Sprint planning | 1 | Mon 15 Feb | ☐ |
| S4-T02 | Golden dataset (50 questions) | 5 | Wed 17 Feb | ☐ |
| S4-T03 | Eval runner: execution accuracy | 3 | Fri 19 Feb | ☐ |
| S4-T04 | Latency, tokens, cost, attempts metrics | 2 | Mon 22 Feb | ☐ |
| S4-T05 | CI eval gate | 2 | Tue 23 Feb | ☐ |
| S4-T06 | Prompt iteration (2 rounds, logged) | 3 | Thu 25 Feb | ☐ |
| S4-T07 | Clarifying questions for ambiguity | 3 | Thu 25 Feb | ☐ |
| S4-T08 | Review + retro | 1 | Fri 26 Feb | ☐ |

---
### S4-T02 Golden set (`evals/datasets/golden.jsonl`)
50 questions with gold SQL you've verified by hand. Tag them by difficulty: easy (1 table), medium (joins, group by),
hard (window functions, date logic, ambiguity). Split them into **dev** (40) and **held-out test** (10). Never tune on the test split.

### S4-T03 Runner (`evals/run_eval.py`)
Run gold SQL and agent SQL, then compare **result sets** (order-insensitive unless the question says "top"/"sorted").
Exact-string SQL comparison is wrong; explain why in the README.

### S4-T04 Metrics
Per question: correct?, latency, input/output/cache tokens, $ cost, attempts. Aggregate: accuracy by difficulty, p50/p95 latency, cost per correct answer.

### S4-T05 CI gate
Run a small subset (about 10 questions) on PRs that touch `agent/` or `schema/`, with a secret API key. Fail below the threshold.
Write down the cost per CI run.

### S4-T06 Prompt iteration
Change ONE thing at a time, run the evals, and log the results in `evals/EVAL_LOG.md`. Keep or revert based on the numbers.

### S4-T07 Ambiguity
When the question is ambiguous ("best customers": by spend? by count?), the agent returns `needs_clarification` with options instead of guessing.
