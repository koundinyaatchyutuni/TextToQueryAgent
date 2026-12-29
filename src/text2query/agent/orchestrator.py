"""The agent: turns a question into a validated, executed answer.

TODO(S1-T08): v1: one LLM call that returns SQL (no execution). Run it from scripts/ask.py.
TODO(S2-T05): v2: validate + execute, feed errors back, max_attempts.
TODO(S3-T04): v3: the manual function-calling loop (handle every way a response can end;
    max iterations; time + token budget).
TODO(S3-T08): conversation history for follow-ups.
TODO(S4-T07): clarifying questions for ambiguous input.
"""
