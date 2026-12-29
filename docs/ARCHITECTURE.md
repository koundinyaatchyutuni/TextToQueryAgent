# Architecture (target for v1.0)

```
              ┌────────────────────────────── FastAPI service ───────────────────────────────┐
 client ──►   │ api/routes ─► security/auth ─► security/rate_limit ─► cache/result_cache     │
 POST /v1/query│                                                        │ miss               │
              │                                                        ▼                     │
              │                                   agent/orchestrator  (the agent loop)      │
              │                                    │      ▲                                  │
              │               prompt + tools       │      │ tool calls                       │
              │                                    ▼      │                                  │
              │                               llm/client ─┘   ◄──► Gemini API                │
              │                                    │                                         │
              │   agent/tools ─► schema/retriever ─► schema/introspector (cached schema)    │
              │              └─► sql/validator (sqlglot AST rules) ─► sql/executor          │
              │                                                       │ read-only role,      │
              │                                                       │ timeout, row limit   │
              │  observability/ (logs, metrics, traces) wraps all of it                      │
              └───────────────────────────────────────────────────────┼──────────────────────┘
                                                                      ▼
                                                              PostgreSQL (read replica)
```

## Request lifecycle
1. **Auth + rate limit.** Who is asking, and are they allowed?
2. **Cache lookup.** Same question + same schema version means the stored answer.
3. **Schema retrieval.** Pick the relevant tables (you can't send a 500-table schema every time).
4. **Agent loop.** Gemini reasons, calls tools (`describe_tables`, `get_sample_values`, `run_sql`), reads results, fixes errors.
5. **Validation (every SQL, every time).** Single SELECT statement, allowed tables only, LIMIT enforced, no dangerous functions.
6. **Execution.** Read-only DB user, read-only transaction, statement timeout, max rows.
7. **Response.** `{sql, rows, columns, explanation, attempts, usage, request_id}`.

## The three safety layers (defence in depth)
Never rely on the LLM to "behave". Each layer must hold even if the one above fails:
1. **Prompt:** instructions say read-only (weakest; it can be bypassed).
2. **Validator:** AST-based rules reject anything that isn't a safe SELECT.
3. **Database:** the DB role physically *cannot* write. This is the layer that really protects you.

## Folder map
| Path | Responsibility | First touched |
|---|---|---|
| `src/text2query/config.py` | Typed settings from env | S0 |
| `src/text2query/main.py` | App factory, lifespan (pool open/close) | S5 |
| `src/text2query/api/` | HTTP routes, request/response models, dependencies | S5 |
| `src/text2query/db/` | Connection pool | S5 |
| `src/text2query/schema/` | Introspection, retrieval, business glossary | S1, S3 |
| `src/text2query/llm/` | Thin wrapper around the Google Gen AI SDK (`google-genai`) | S1 |
| `src/text2query/agent/` | Prompts, tool definitions, the loop | S1, S3 |
| `src/text2query/sql/` | Validator + executor | S2 |
| `src/text2query/core/` | Error types shared everywhere | S2 |
| `src/text2query/security/` | Auth, rate limiting, guardrails | S5 |
| `src/text2query/cache/` | Result cache | Backlog |
| `src/text2query/observability/` | Logging; metrics and tracing later | S5, Backlog |
| `evals/` | Golden dataset + eval runner | S4 |
| `tests/` | unit / integration / security tests | every sprint |
| `docker/`, `Dockerfile`, `docker-compose.yml` | Local + prod containers | S0, S6 |
