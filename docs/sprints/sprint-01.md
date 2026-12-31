# Sprint 1: Walking skeleton (question in, SQL out)
**Dates:** Mon 4 Jan – Fri 15 Jan 2027 · **Capacity:** ~20 pts (16 planned)
**Sprint goal:** `uv run python scripts/ask.py "..."` prints a plausible SQL query for the sample DB. Nothing is executed yet.

> **Replanned 29 Dec 2026:** agent first. The API tasks S1-T02, S1-T03 and S1-T04 moved to [Sprint 5](sprint-05.md) and keep their IDs.

| ID | Task | Pts | Due | Status |
|---|---|---|---|---|
| S1-T01 | Sprint planning | 1 | Mon 4 Jan | ☐ |
| S1-T06 | LLM client wrapper | 3 | Wed 6 Jan | ☑ |
| S1-T05 | Schema introspector | 5 | Mon 11 Jan | ☑ |
| S1-T07 | Prompt v1 + structured output | 3 | Wed 13 Jan | ☑ |
| S1-T08 | Wire it up in a script (`scripts/ask.py`) + tests | 3 | Thu 14 Jan | ☑ |
| S1-T09 | Review + retro | 1 | Fri 15 Jan | ☐ |

---
### S1-T05 Schema introspector (`schema/introspector.py`)
Query `information_schema` / `pg_catalog` for tables, columns, types, nullability, primary keys, foreign keys and
**column comments**. Return typed objects, plus a function that renders a compact DDL-like text for the prompt.
Take an open `psycopg` connection as an argument (the pool comes with the API in Sprint 5). Cache the result in memory, with a "schema version" hash.
**Learn:** information_schema; why FKs are gold for the LLM (they tell it how to join).
**Done when:** an integration test checks that `film` ↔ `film_actor` ↔ `actor` FKs are detected.

### S1-T06 LLM client (`llm/client.py`)
A thin class around `genai.Client` from the `google-genai` SDK. API key, model, timeout, max_retries come from config. Log token usage.
Keep the rest of the code SDK-agnostic: other modules call *your* wrapper.
**Learn:** the SDK's error types, async client, timeouts and retry options. Use built-in retries if it has them; don't write your own
loop. Expect 429 errors on the free tier.
**Done when:** a unit test with a fake client checks that usage gets recorded.

### S1-T07 Prompt v1 (`agent/prompts.py`)
System prompt: role, SQL dialect (PostgreSQL), rules (read-only, always LIMIT, only use listed tables), the schema
text. Get **structured output** (JSON with `sql` + `explanation`) using the API's structured outputs feature
(`response_format` with a JSON schema), not by regex-parsing free text.
**Learn:** read the [structured output docs](https://aistudio.google.com/docs/structured-output); think about why stable content goes first (prompt caching later).
**Done when:** 5 hand-written questions produce syntactically valid SQL.

### S1-T08 Wire it up
`scripts/ask.py` → orchestrator → introspector → prompt → LLM → printed SQL + explanation. Keep the logic in
`agent/orchestrator.py` and the script tiny, so the API can reuse it later.
**Done when:** tests with a **mocked LLM** pass in CI (CI must never call the real API), and asking a real question from the script works.
