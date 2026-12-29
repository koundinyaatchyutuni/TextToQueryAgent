# Sprint 3: A real agent (tools, large schemas, follow-ups)
**Dates:** Mon 1 Feb – Fri 12 Feb 2027 · **Capacity:** ~21 pts
**Sprint goal:** Gemini explores the database through tools in a loop, works on schemas too big to fit in one prompt, and handles follow-up questions.

| ID | Task | Pts | Due | Status |
|---|---|---|---|---|
| S3-T01 | Sprint planning + read the function-calling docs | 1 | Mon 1 Feb | ☐ |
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
Write precise descriptions: the model chooses tools by reading them. Describe parameters with JSON schemas.
Write an ADR (ADR-0003) on why you chose these tools.

### S3-T03 Tool handlers
Each tool is a plain Python function you can unit-test without the LLM. `run_sql` **must** go through the validator.
Return errors as function results (with a clear error message) so the model can recover; don't raise them.

### S3-T04 The agent loop (`agent/orchestrator.py`)
Write the loop by hand: send the input → if the response has `function_call` steps, run **all** of them and return **all**
`function_result` items in the next request → repeat. Match each result to its call by ID, and resend `tools` every time.
Handle every way a response can end: normal answer, cut off by the token limit, blocked or refused.
If you manage history yourself, send the model's steps back unchanged, including their `signature` fields.
Docs: [function calling](https://aistudio.google.com/docs/function-calling).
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
Put stable content (system prompt, tool definitions, schema) first. Gemini caches repeated prefixes automatically (implicit
caching), so there is no breakpoint to mark. It is best-effort, and `gemini-helium` needs at least 4,096 input tokens.
Docs: [caching](https://aistudio.google.com/docs/caching).
**Done when:** repeated requests with the same 4,096+ token prefix show `usage.total_cached_tokens > 0` in your logs.

### S3-T08 Follow-ups
A `conversation_id` with an in-memory store now (Redis is in the backlog). Send the history so "now group it by month" works.
