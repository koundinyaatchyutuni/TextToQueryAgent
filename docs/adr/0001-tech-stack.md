# ADR-0001: Initial tech stack

- **Status:** Accepted (2026-12-28). The LLM choice is superseded by [ADR-0002](0002-llm-provider-gemini.md).
- **Date:** 2026-12-22

## Decision (defaults suggested by your coach)
| Concern | Choice | Why |
|---|---|---|
| Language | Python 3.12 | Best ecosystem for LLM + data tooling |
| Package manager | `uv` | Fast, lockfile, manages Python versions |
| API framework | FastAPI | Async, typed, auto OpenAPI docs |
| Settings | pydantic-settings | Typed config from env vars |
| LLM (superseded by ADR-0002) | Anthropic Claude via official `anthropic` SDK, model `claude-opus-5-5` (configurable) | Strong at SQL + tool use |
| Target DB | PostgreSQL 18 with pgvector (Docker image `pgvector/pgvector:pg18`) and the Pagila sample dataset | Realistic schema with FKs; the vector extension is available if we need it |
| DB driver | `psycopg` 3 + `psycopg_pool` | Modern, async-capable |
| SQL parsing/validation | `sqlglot` | Parse SQL to an AST so you can enforce rules (never use regex for this) |
| Cache / rate limit store | Redis | Standard, simple |
| Tests | pytest, pytest-asyncio | |
| Lint/type | ruff, mypy | |
| Observability | structlog, Prometheus client, OpenTelemetry | |
| Container / CI | Docker, GitHub Actions | |

## Alternatives considered
- **LangChain / LlamaIndex SQL agents:** faster to demo, but they hide the parts you want to learn (the agent loop,
  validation). Build it yourself first; you'll understand the frameworks better afterwards.
- **Claude Managed Agents:** Anthropic hosts the agent loop and sandbox for you. That's great for production speed, but
  your database lives in your network and you want to learn the loop, so we start with the Messages API + tool use.
  Revisit this in Sprint 6.

## Consequences
You own the agent loop, retries and safety. That's more work and much more learning.
