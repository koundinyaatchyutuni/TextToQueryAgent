# Product Backlog

Ordered by priority. Each story maps to tasks in a sprint file.

**Vision:** A business user types a question in plain English and gets back a correct, safe answer from the
company database, with the SQL shown, in under 10 seconds.

| Epic | Story | Sprint |
|---|---|---|
| **E0 Foundations** | As a developer, I can run the DB and app locally with one command | 0 |
| **E1 NL→SQL core** | As a user, I send a question and get back the SQL that would answer it | 1 |
| | As a developer, the model sees an accurate, compact description of the schema | 1 |
| **E2 Safe execution** | As a user, I get actual result rows, not just SQL | 2 |
| | As an operator, I'm certain no query can modify or overload the database | 2 |
| | As a user, if the first SQL fails, the system fixes it without me noticing | 2 |
| **E3 Agentic reasoning** | As a user, questions spanning many tables still work on a large schema | 3 |
| | As a user, I can ask a follow-up ("now by month") | 3 |
| | As a PO, business terms ("active customer", "revenue") mean what the business says | 3 |
| **E4 Quality** | As a PO, I can measure accuracy and know whether a change helped or hurt | 4 |
| | As a user, ambiguous questions get a clarifying question instead of a wrong answer | 4 |
| **E5 Production readiness** | As a user, I can ask questions through an HTTP API | 5 |
| | As an operator, only authenticated clients can call the API, within limits | 5 |
| | As an operator, I can see logs and token usage per request | 5 |
| | As a security reviewer, sensitive columns are never exposed, and injected text in data can't hijack the agent | 5 |
| **E6 Delivery** | As an operator, I can deploy a versioned container through CI/CD with a runbook | 6 |

## Deferred from Sprint 5 (pick up if there is time before v1.0)
**S5-T05 Metrics + tracing (`observability/metrics.py`, `tracing.py`)**
Prometheus `/metrics`: request count/latency, LLM latency, tokens, validator rejections, cache hit rate.
OpenTelemetry spans: retrieve → llm → validate → execute.

**S5-T06 Cache (`cache/result_cache.py`)**
Key = hash(normalized question + schema version + key's permissions). TTL. Know when *not* to cache (questions like "today", "now").

## Icebox (after v1.0)
- Web UI (chat + result table + chart)
- Multiple database dialects (MySQL, Snowflake, BigQuery): `sqlglot` makes this possible
- Row-level security per tenant
- Query explanations with chart suggestions
- Move the agent loop to a hosted agent service and compare
