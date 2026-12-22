"""Pydantic request/response models (the public API contract).

TODO(S1-T03): QueryRequest(question, conversation_id?)
TODO(S1-T03): QueryResponse(request_id, sql, explanation)
TODO(S2-T04): add columns, rows, truncated, duration_ms
TODO(S2-T05): add attempts
TODO(S4-T07): add status: answered | needs_clarification, clarification_options
TODO(S5-T08): add usage (tokens, cost)
"""
