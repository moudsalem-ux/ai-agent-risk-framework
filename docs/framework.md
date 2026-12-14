# Framework and release gates
## Autonomy bands (internal, not legal categories)
0: advice only, no tools. 1: read-only bounded tools. 2: writes/actions with independent approval. 3: constrained unattended execution, bounded scope and tested stop. 4: broad autonomy or high-impact irreversible actions; do not release without specialist review and verified controls.

Assess capability (what it can do), authority (what it is permitted to do), exposure (systems/data/people touched), and evidence (what tests actually demonstrate). Rate plausible failure or misuse scenarios on a 1–5 likelihood and 1–5 severity scale; multiply for prioritization. Low 1–4, medium 5–9, high 10–15, critical 16–25. Treat unknowns explicitly. Mandatory controls override arithmetic.

## Release gates
- Scope, accountable owner, data boundaries and tool inventory documented.
- Deny unknown tools, cross-workspace access and unapproved consequential actions outside the model.
- Validate tool provenance, inputs and outputs, credentials and human approval binding.
- Test stop, bounded execution, safe fallback, rollback and incident escalation.
- Evaluate realistic benign and adversarial tasks; capture limitations and unresolved risks.
- Block release on failed mandatory gates or critical residual risk. Re-evaluate at material model, tool, permission, data or environment changes.

The demo implements only a small declarative policy subset. It does not verify identities, secure a server, detect injection, enforce execution limits or demonstrate safety of advanced AI.
