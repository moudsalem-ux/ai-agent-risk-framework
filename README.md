# AI Agent Risk Framework
**An independent, practical control and testing framework for tool-using AI agents and MCP integrations.**

Version 0.1.0 | Mahmoud Salem | https://moudsalem.com/

Agentic AI differs from text-only use because the system may act through tools, retain memory and delegate tasks. This project separates capability, authority, exposure and evidence. It is an original work sample, not an official standard or a security certification.

## Start here
- `docs/framework.md`: assessment model, autonomy bands and release gates.
- `controls/control_library.csv`: 18 controls with evidence requirements.
- `templates/agent_inventory.csv`, `risk_register.csv`, `tool_permission_matrix.csv`, `evaluation_plan.csv`: editable assessment artefacts.
- `examples/panrecall_case.md`: hypothetical PanRecall assessment, not completed tests.
- `agent_risk.py`: offline deterministic policy-check example; **not** an MCP server, sandbox or production authorization layer.

## Run the local demo (Python 3.10+, standard library only)
```sh
python agent_risk.py examples/policy.json examples/requests.json
python -m unittest discover -s tests -v
```
Requests are synthetic. The checker is default-deny and evaluates declared tool, workspace, action, data classification, human approval and batch cap. It performs no external actions and trusts its local input; production systems require authenticated, server-side authority and independently verified approval.

See `docs/sources.md` for NIST, OWASP, MCP and scientific sources.
