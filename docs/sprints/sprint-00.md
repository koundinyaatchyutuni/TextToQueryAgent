# Sprint 0: Foundations
**Dates:** Wed 23 Dec 2026 – Sun 3 Jan 2027 (holiday sprint, lighter load) · **Capacity:** ~14 pts
**Sprint goal:** `docker compose up` gives me a Postgres with sample data, and `pytest` + `ruff` run green locally and in CI.

| ID | Task | Pts | Due | Status |
|---|---|---|---|---|
| S0-T01 | Install tooling | 1 | Thu 24 Dec | ☑ |
| S0-T02 | Accept ADR-0001, fill `pyproject.toml`, create venv | 2 | Sat 26 Dec | ☑ (late) |
| S0-T03 | Postgres + sample DB in Docker | 3 | Mon 28 Dec | ☑ |
| S0-T04 | Typed config (`config.py`) | 2 | Tue 29 Dec | ☑ |
| S0-T05 | Lint, types, tests, pre-commit | 2 | Wed 30 Dec | ☐ files ready, commit pending |
| S0-T06 | CI workflow | 2 | Thu 31 Dec | ☐ file ready, needs a green PR |
| S0-T07 | Gemini API key + hello-world script | 1 | Wed 30 Dec | ☐ in progress |
| S0-T08 | Sprint review + retro | 1 | Sun 3 Jan | ☐ |

---
### S0-T01 Install tooling
Python 3.12, `uv`, Docker Desktop (WSL2 backend on Windows), Git, VS Code + Python/Ruff/Docker extensions, a DB GUI (DBeaver or pgAdmin).
**Done when:** `uv --version`, `docker run hello-world` and `git --version` all work.

### S0-T02 Project dependencies
Read [ADR-0001](../adr/0001-tech-stack.md), edit it, mark Accepted. Then `uv add` the runtime deps
(fastapi, uvicorn[standard], pydantic-settings, google-genai, psycopg[binary], psycopg-pool, sqlglot) and dev deps
(pytest, pytest-asyncio, ruff, mypy, httpx).
**Learn:** what a lockfile is, and why `uv.lock` gets committed.
**Done when:** `uv sync` on a fresh clone works and `uv.lock` is committed.

### S0-T03 Postgres + sample DB
Fill in `docker-compose.yml` (service `db`, `pgvector/pgvector:pg18`, volume, healthcheck). Download the **Pagila** (or Chinook)
SQL dump into `docker/postgres/init/` so it loads on first start.
**Learn:** docker-entrypoint-initdb.d, named volumes, healthchecks.
**Done when:** you can run `SELECT count(*) FROM film;` in your DB GUI.

### S0-T04 Typed config
Implement `src/text2query/config.py` with pydantic-settings: DB URL, Gemini API key and model name, timeouts, max rows,
log level. Copy `.env.example` to `.env` (git-ignored!).
**Learn:** 12-factor config, `SecretStr`.
**Done when:** a unit test proves a missing required env var raises a clear error.

### S0-T05 Quality tooling
Configure ruff + mypy (strict-ish) + pytest in `pyproject.toml`. Add `.pre-commit-config.yaml`.
**Done when:** `uv run ruff check .`, `uv run mypy src` and `uv run pytest` all pass.

### S0-T06 CI
Rename `.github/workflows/ci.yml.template` to `ci.yml` and write it: checkout, install uv, `uv sync`, ruff, mypy, pytest.
**Done when:** a PR shows a green check.

### S0-T07 Gemini API access
Create an API key in [Google AI Studio](https://aistudio.google.com) and put it in `.env` as `GEMINI_API_KEY`. Don't link a
billing account if you want to stay on the free tier. Write `scripts/hello_gemini.py` that asks Gemini one question and prints the answer.
**Learn:** read the [Gemini quickstart](https://aistudio.google.com/docs/get-started): client, `interactions.create`, `usage` field.
**Done when:** the script prints an answer plus its input/output token counts.

### S0-T08 Review + retro
Use the templates in `docs/scrum/templates/`. Record your actual velocity.
