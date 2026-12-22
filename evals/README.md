# Evals

`datasets/golden.jsonl`: one JSON object per line. Design the fields yourself in **S4-T02**; suggested:
`id`, `question`, `gold_sql`, `difficulty` (easy|medium|hard), `split` (dev|test), `order_matters` (bool).

Run: `uv run python evals/run_eval.py --split dev` (you'll build this in S4-T03).

Keep a log of every prompt change and its score in `EVAL_LOG.md`.
