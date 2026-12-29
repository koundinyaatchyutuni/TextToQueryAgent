# TextToQueryAgent
TextToQueryAgent is an AI agent that lets people talk to their database in everyday language. Ask a question like "Which five products sold best last month?" and the agent works out what you mean, matches it to your database's tables and columns, and writes the query for you.

> **Status:** learning project, built sprint by sprint. Target release **v1.0.0 on 26 Mar 2027**.

## Start here
1. [docs/scrum/SCRUM_GUIDE.md](docs/scrum/SCRUM_GUIDE.md): how the project is run, the sprint calendar, Definition of Done
2. [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): what you're building and why it's shaped this way
3. [docs/BACKLOG.md](docs/BACKLOG.md): the product backlog
4. [docs/sprints/sprint-00.md](docs/sprints/sprint-00.md): your first tasks

Every `TODO(Sx-Tyy)` in the code points to a task in a sprint file.

## Quick start
```bash
cp .env.example .env
docker compose up -d db
uv sync
uv run python scripts/ask.py "Which 5 films were rented most?"   # after Sprint 1
uv run uvicorn text2query.main:app --reload                       # after Sprint 5
```
