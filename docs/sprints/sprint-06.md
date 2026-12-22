# Sprint 6: Deploy & release v1.0.0
**Dates:** Mon 15 Mar – Fri 26 Mar 2027 · **Capacity:** ~20 pts
**Sprint goal:** v1.0.0 runs in a staging environment, deployed by CI/CD, load-tested, with a runbook. **Release: Fri 26 Mar 2027.**

| ID | Task | Pts | Due | Status |
|---|---|---|---|---|
| S6-T01 | Sprint planning | 1 | Mon 15 Mar | ☐ |
| S6-T02 | Production Dockerfile | 2 | Tue 16 Mar | ☐ |
| S6-T03 | Prod-like compose (api + db + redis) | 2 | Wed 17 Mar | ☐ |
| S6-T04 | CD pipeline to staging | 5 | Fri 19 Mar | ☐ |
| S6-T05 | Load test | 3 | Mon 22 Mar | ☐ |
| S6-T06 | Runbook + SLOs | 2 | Tue 23 Mar | ☐ |
| S6-T07 | Security review + dependency scanning | 2 | Wed 24 Mar | ☐ |
| S6-T08 | Tag v1.0.0, CHANGELOG, README polish | 1 | Thu 25 Mar | ☐ |
| S6-T09 | Final review + project retrospective | 2 | Fri 26 Mar | ☐ |

---
### S6-T02 Dockerfile
Multi-stage (uv build stage → slim runtime), non-root user, `HEALTHCHECK`, no secrets baked in. Image under 300 MB.

### S6-T04 CD
On a tag push: build → test → push the image to a registry (GHCR) → deploy to staging (pick one: Render, Fly.io, Railway,
AWS ECS, or Azure Container Apps; write ADR-0003 on why). Secrets come from the platform's secret store.

### S6-T05 Load test
k6 or Locust: 20 concurrent users, mixed cached/uncached questions. Record p95 latency and error rate. Find your bottleneck (it'll be the LLM).

### S6-T06 Runbook (`docs/RUNBOOK.md`)
How to deploy, roll back and rotate keys; what to do when Claude is down or the DB is slow. SLOs like "p95 under 10s, 99% success".

### S6-T07 Security
`pip-audit` / Dependabot, secret scanning, re-run `tests/security`. Ask Claude for a `/security-review` of the final diff.
