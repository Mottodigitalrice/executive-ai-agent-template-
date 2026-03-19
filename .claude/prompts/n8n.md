# n8n Workflow Automation — Quick Reference

Loaded when user mentions: n8n, workflow, automate, automation, webhook, trigger, node.

---

## Instances

| Detail | VPS (Self-Hosted) | Cloud |
|--------|-------------------|-------|
| **URL** | `{N8N_VPS_URL}` | `{N8N_CLOUD_URL}` |
| **API Key** | `N8N_API_KEY` | `N8N_CLOUD_API_KEY` |
| **MCP Server** | `n8n-mcp` | `n8n-mcp-cloud` |
| **Infrastructure** | Docker on VPS (`n8n-n8n-1`) | n8n Cloud (managed) |

### Instance Selection Rules

| User says | Target |
|-----------|--------|
| "n8n vps" / "self-hosted" / "VPS instance" | `n8n-mcp` tools |
| "n8n cloud" / "cloud instance" / "cloud" | `n8n-mcp-cloud` tools |
| Just "n8n" (ambiguous) | **Ask which instance** |

**Key gotchas:**
- Workflow IDs are instance-specific — a VPS workflow ID won't work with cloud tools
- Credentials differ between VPS and Cloud (different configured integrations)
- Cloud has no SSH/Docker — cannot restart via command line, it's fully managed by n8n

### Cloud Instance Notes

- No SSH access, no Docker container — fully managed by n8n
- Manage via the n8n Cloud UI at `{N8N_CLOUD_URL}`
- Use `n8n-mcp-cloud` tools for all API operations (list, create, update workflows)
- If Cloud is unresponsive, check n8n status page — no server-side restart available

---

## Building Workflows

**For building new workflows, invoke the `n8n-workflow-builder` skill first.**
It orchestrates all 7 specialist skills into a 10-step process.

---

## Common Nodes

| Node | Type String | Use For |
|------|-------------|---------|
| Webhook | `n8n-nodes-base.webhook` | Receive HTTP requests |
| HTTP Request | `n8n-nodes-base.httpRequest` | Call external APIs |
| Slack | `n8n-nodes-base.slack` | Send/read Slack messages |
| Schedule Trigger | `n8n-nodes-base.scheduleTrigger` | Time-based triggers |
| IF | `n8n-nodes-base.if` | Conditional branching |
| Switch | `n8n-nodes-base.switch` | Multi-way branching |
| Set | `n8n-nodes-base.set` | Transform/map data fields |
| Code | `n8n-nodes-base.code` | Custom JS/Python logic |
| AI Agent | `@n8n/n8n-nodes-langchain.agent` | AI agent with tools |
| Merge | `n8n-nodes-base.merge` | Combine data from branches |
| No Operation | `n8n-nodes-base.noOp` | Placeholder / do nothing |

**nodeType format:** Search tools and workflow JSON both use the same format (e.g., `n8n-nodes-base.slack`), but display names differ from type names. Always use `search_nodes` to confirm the exact type string.

---

## 5 Core Workflow Patterns

1. **Webhook Processing** — Webhook → Validate → Transform → Respond/Notify
2. **HTTP API Integration** — Trigger → HTTP Request → Transform → Action → Error Handler
3. **Database Operations** — Schedule → Query → Transform → Write → Verify
4. **AI Agent Workflow** — Trigger → AI Agent (Model + Tools + Memory) → Output
5. **Scheduled Task** — Schedule → Fetch/Process → Action → Log

---

## VPS Management (Self-Hosted Only)

```bash
# Restart n8n (VPS only — Cloud has no SSH)
ssh root@{VPS_IP} "docker restart n8n-n8n-1"

# View logs
ssh root@{VPS_IP} "docker logs --tail 50 n8n-n8n-1"

# Check status
ssh root@{VPS_IP} "docker ps | grep n8n"
```

---

## Skills at a Glance

| Skill | Purpose |
|-------|---------|
| **n8n-workflow-builder** | Orchestrator — start here for new workflows |
| **n8n-workflow-patterns** | Architecture & pattern selection |
| **n8n-mcp-tools-expert** | MCP tool usage, workflow CRUD |
| **n8n-node-configuration** | Node setup & property reference |
| **n8n-expression-syntax** | Dynamic values, `{{ }}` syntax |
| **n8n-code-javascript** | JavaScript Code node patterns |
| **n8n-code-python** | Python Code node patterns |
| **n8n-validation-expert** | Error detection & validation loop |
