# Sprint 3: A real agent (tools, large schemas, follow-ups)
**Dates:** Mon 1 Feb – Fri 12 Feb 2027 · **Capacity:** ~21 pts
**Sprint goal:** Claude explores the database through tools in a loop, works on schemas too big to fit in one prompt, and handles follow-up questions.

| ID | Task | Pts | Due | Status |
|---|---|---|---|---|
| S3-T01 | Sprint planning + read the tool-use docs | 1 | Mon 1 Feb | ☐ |
| S3-T02 | Design the tool set | 2 | Tue 2 Feb | ☐ |
| S3-T03 | Implement tool handlers | 3 | Thu 4 Feb | ☐ |
| S3-T04 | Manual agent loop | 5 | Mon 8 Feb | ☐ |
| S3-T05 | Schema retrieval | 3 | Tue 9 Feb | ☐ |
| S3-T06 | Business glossary (semantic layer) | 2 | Wed 10 Feb | ☐ |
| S3-T07 | Prompt caching | 2 | Thu 11 Feb | ☐ |
| S3-T08 | Conversations / follow-ups | 2 | Thu 11 Feb | ☐ |
| S3-T09 | Review + retro | 1 | Fri 12 Feb | ☐ |

---
### S3-T02 Tool design (`agent/tools.py`)
Suggested tools: `list_tables`, `describe_tables(names)`, `get_sample_values(table, column)`, `run_sql(sql)`.
Write precise descriptions: the model chooses tools by reading them. Use JSON schemas with `strict: true`.
Write an ADR (ADR-0002) on why you chose these tools.

### S3-T03 Tool handlers
Each tool is a plain Python function you can unit-test without the LLM. `run_sql` **must** go through the validator.
Return errors as tool results (`is_error: true`) so the model can recover; don't raise them.

### S3-T04 The agent loop (`agent/orchestrator.py`)
Write the loop by hand: send messages → if `stop_reason == "tool_use"`, run **all** tool calls and return **all**
results in a single user message → repeat. Handle every stop reason (`end_turn`, `max_tokens`, `refusal`…).
Guard rails: max iterations, total timeout, token budget.
**Learn:** this loop is the heart of every agent. Once you've written it yourself, frameworks stop being magic.
**Done when:** a 3-table join question works, and the trace shows the tools that were called.

### S3-T05 Schema retrieval (`schema/retriever.py`)
For big schemas: rank tables by relevance to the question (start simple: keyword/BM25 over table names, column names
and comments; then add embeddings if needed). Include FK neighbours of the selected tables.
**Done when:** with the schema text excluded, the right tables are still found for 8 of 10 test questions.

### S3-T06 Glossary (`schema/glossary.py`, `config/glossary.yaml`)
Business definitions ("revenue = sum(payment.amount)", "active customer = rented in last 30 days"). Inject the relevant ones into the prompt.

### S3-T07 Prompt caching
Put stable content (system prompt, tool definitions, schema) first and mark a cache breakpoint.
**Done when:** the second identical-schema request shows `cache_read_input_tokens > 0` in your logs.

### S3-T08 Follow-ups
A `conversation_id` with an in-memory store now (Redis in S5). Send the history so "now group it by month" works.
