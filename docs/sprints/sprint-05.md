# Sprint 5: API + production hardening
**Dates:** Mon 1 Mar – Fri 12 Mar 2027 · **Capacity:** ~22 pts
**Sprint goal:** The agent is available through an API that is secure, logged and cost-bounded.

> **Replanned 29 Dec 2026:** the API tasks moved here from Sprint 1. To make room, S5-T05 (metrics + tracing) and S5-T06
> (Redis cache) moved to the [backlog](../BACKLOG.md).

| ID | Task | Pts | Due | Status |
|---|---|---|---|---|
| S5-T01 | Sprint planning | 1 | Mon 1 Mar | ☐ |
| S1-T02 | App factory + `/health` + `/ready` | 2 | Tue 2 Mar | ☐ |
| S1-T03 | Request/response schemas | 1 | Tue 2 Mar | ☐ |
| S1-T04 | DB connection pool + lifespan | 3 | Wed 3 Mar | ☐ |
| S5-T11 | `POST /v1/query` + HTTP error mapping | 1 | Thu 4 Mar | ☐ |
| S5-T02 | API-key auth | 2 | Fri 5 Mar | ☐ |
| S5-T03 | Rate limiting | 2 | Mon 8 Mar | ☐ |
| S5-T04 | Structured logging | 2 | Tue 9 Mar | ☐ |
| S5-T07 | Guardrails: PII columns, data-borne injection | 3 | Wed 10 Mar | ☐ |
| S5-T08 | Cost + time budgets end-to-end | 2 | Thu 11 Mar | ☐ |
| S5-T09 | Async correctness + graceful shutdown review | 2 | Thu 11 Mar | ☐ |
| S5-T10 | Review + retro | 1 | Fri 12 Mar | ☐ |

---
### S1-T02 App factory (`main.py`, `api/routes.py`)
`create_app()` function; `/health` (process alive) vs `/ready` (DB reachable). Know why Kubernetes wants both.
**Done when:** `uv run uvicorn text2query.main:app --reload` and `/docs` shows the endpoints.

### S1-T03 Schemas (`api/schemas.py`)
`QueryRequest(question: str, 1–1000 chars)`, `QueryResponse(sql, explanation, request_id)`. Pydantic validation.
**Done when:** an empty question returns 422.

### S1-T04 Connection pool (`db/pool.py`)
Open a `psycopg_pool` pool in FastAPI's **lifespan**, close it on shutdown, and expose it via a dependency.
**Learn:** why you never open a connection per request in production.
**Done when:** `/ready` uses the pool, and stopping Postgres makes `/ready` return 503.

### S5-T11 Query endpoint (`api/routes.py`)
`POST /v1/query` calls the orchestrator from Sprints 1–3 and adds a `request_id` to every response. Map the error types from
S2-T06 to consistent JSON errors with the right status codes.
**Done when:** a manual curl returns rows, and an unsafe query returns a clean 4xx error.

### S5-T02 Auth (`security/auth.py`)
API keys stored **hashed**, sent in the `Authorization` header and checked in a FastAPI dependency. Per-key config (allowed tables, limits).

### S5-T03 Rate limiting (`security/rate_limit.py`)
Token bucket in Redis per API key. Return 429 with a `Retry-After` header. Also handle Gemini's own 429s gracefully.

### S5-T04 Logging (`observability/logging.py`)
JSON logs with `request_id`, key id, latency, tokens, attempts, outcome. **Don't log result rows or PII.**

### S5-T07 Guardrails (`security/guardrails.py`)
Column deny-list (e.g. `customer.email`) enforced **in the validator** and hidden from the schema text.
Treat DB values and tool results as untrusted data: a row containing "ignore your instructions" must not change behaviour.

### S5-T08 Budgets
Per-request max: tool iterations, wall-clock time, tokens. Per-key daily spend cap. Expose `usage` in the response.
