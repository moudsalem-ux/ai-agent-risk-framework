# PanRecall — proposed assessment
Based on the 4 December 2026 technical handbook, PanRecall is a planned shared-memory and skills gateway for AI clients. This is an architectural assessment of intended features, not a verified implementation.

| Scenario | Inherent risk (example) | Proposed safeguard | Evidence needed |
|---|---:|---|---|
| Client reads another workspace | 3×5=15 | A01/A02 scoped memory | Cross-client negative tests |
| Malicious content becomes an approved skill | 4×4=16 | A06/A07 independent review | Injection and conflict tests |
| Agent invokes tool beyond its authority | 3×5=15 | A03/A04/A08 allowlist and approval | Policy and end-to-end tests |
| Revoked memory persists in derived skill | 3×4=12 | A06 deletion propagation | Retrieval and invalidation tests |
| Tool loop consumes resources | 3×3=9 | A11/A12 budgets, stop | Limit and stop drills |

Release recommendation: local synthetic-data development only until evidence is available. No residual score claimed.
