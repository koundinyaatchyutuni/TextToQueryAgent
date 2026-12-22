"""HTTP routes.

TODO(S1-T02): GET /health (liveness) and GET /ready (DB reachable, so readiness).
TODO(S1-T08): POST /v1/query: QueryRequest in, QueryResponse out, calls the agent orchestrator.
TODO(S5-T05): GET /metrics.
Keep routes thin: no business logic here.
"""
