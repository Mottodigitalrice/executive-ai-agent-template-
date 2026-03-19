# File Placement Rule

Three layers, strict separation:
- `business-philosophy/` — WHY (values, identity, beliefs). Owner-controlled, read-only.
- `business-operations/` — HOW the business runs (SOPs, playbooks, pricing, stack). By department.
- `agent-operations/` — HOW the AI system works (delegation, handoff, file hygiene). Same for every client.

Never mix layers. Never duplicate across layers. Full details: `agent-operations/file-placement-rule.md`
