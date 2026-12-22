# Sprint 5: Production hardening
**Dates:** Mon 1 Mar – Fri 12 Mar 2027 · **Capacity:** ~21 pts
**Sprint goal:** The service is secure, observable and cost-bounded enough for real users.

| ID | Task | Pts | Due | Status |
|---|---|---|---|---|
| S5-T01 | Sprint planning | 1 | Mon 1 Mar | ☐ |
| S5-T02 | API-key auth | 2 | Tue 2 Mar | ☐ |
| S5-T03 | Rate limiting | 2 | Wed 3 Mar | ☐ |
| S5-T04 | Structured logging | 2 | Thu 4 Mar | ☐ |
| S5-T05 | Metrics + tracing | 3 | Mon 8 Mar | ☐ |
| S5-T06 | Result cache + conversation store in Redis | 3 | Mon 8 Mar | ☐ |
| S5-T07 | Guardrails: PII columns, data-borne injection | 3 | Wed 10 Mar | ☐ |
| S5-T08 | Cost + time budgets end-to-end | 2 | Thu 11 Mar | ☐ |
| S5-T09 | Async correctness + graceful shutdown review | 2 | Thu 11 Mar | ☐ |
| S5-T10 | Review + retro | 1 | Fri 12 Mar | ☐ |

---
### S5-T02 Auth (`security/auth.py`)
API keys stored **hashed**, sent in the `Authorization` header and checked in a FastAPI dependency. Per-key config (allowed tables, limits).

### S5-T03 Rate limiting (`security/rate_limit.py`)
Token bucket in Redis per API key. Return 429 with a `Retry-After` header. Also handle Claude's own 429s gracefully.

### S5-T04 Logging (`observability/logging.py`)
JSON logs with `request_id`, key id, latency, tokens, attempts, outcome. **Don't log result rows or PII.**

### S5-T05 Metrics + tracing (`observability/metrics.py`, `tracing.py`)
Prometheus `/metrics`: request count/latency, LLM latency, tokens, validator rejections, cache hit rate.
OpenTelemetry spans: retrieve → llm → validate → execute.

### S5-T06 Cache (`cache/result_cache.py`)
Key = hash(normalized question + schema version + key's permissions). TTL. Know when *not* to cache (questions like "today", "now").

### S5-T07 Guardrails (`security/guardrails.py`)
Column deny-list (e.g. `customer.email`) enforced **in the validator** and hidden from the schema text.
Treat DB values and tool results as untrusted data: a row containing "ignore your instructions" must not change behaviour.

### S5-T08 Budgets
Per-request max: tool iterations, wall-clock time, tokens. Per-key daily spend cap. Expose `usage` in the response.
