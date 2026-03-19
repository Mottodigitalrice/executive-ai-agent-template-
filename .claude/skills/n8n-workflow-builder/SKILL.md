---
name: n8n-workflow-builder
description: "Orchestrator: end-to-end workflow building process. Use FIRST when a user wants to build, create, or automate with n8n. Coordinates all 7 specialist skills into a step-by-step workflow development process."
---

# n8n Workflow Builder (Orchestrator)

This is the **starting point** for building any n8n workflow. It coordinates the 7 specialist skills into a structured process.

---

## When to Use This vs Specialist Skills

| Situation | Use This Skill | Use Specialist Directly |
|-----------|:-:|:-:|
| "Build me a workflow that..." | X | |
| "Create an automation for..." | X | |
| "I want to automate..." | X | |
| "How do I write an expression?" | | X (`n8n-expression-syntax`) |
| "What's wrong with this validation error?" | | X (`n8n-validation-expert`) |
| "Show me Code node examples" | | X (`n8n-code-javascript/python`) |
| "How do I configure the Slack node?" | | X (`n8n-node-configuration`) |
| "What MCP tool do I use for X?" | | X (`n8n-mcp-tools-expert`) |

**Rule of thumb:** If the user wants an end-to-end workflow, start here. If they have a specific question about one aspect, go to that specialist skill directly.

---

## 11-Step Workflow Building Process

### Step 0: Identify Target Instance
**Skill:** None (conversation with user)

Before anything else, determine which n8n instance to target:

| User context | Target | MCP tools prefix |
|-------------|--------|------------------|
| Says "vps", "self-hosted", or references `{N8N_VPS_URL}` | VPS | `n8n-mcp` |
| Says "cloud", or references `{N8N_CLOUD_URL}` | Cloud | `n8n-mcp-cloud` |
| Ambiguous (just "n8n") | **Ask the user** | — |

All subsequent steps use the chosen instance's MCP tools. Workflow IDs, credentials, and deployed workflows are instance-specific and cannot be mixed.

### Step 1: Gather Requirements
**Skill:** None (conversation with user)

Ask the user:
- What **triggers** the workflow? (webhook, schedule, event, manual)
- What **data sources** are involved? (APIs, databases, Notion, Slack, email)
- What **output/action** should happen? (send message, update record, create file)
- Any **conditions or branching** logic?
- **Error handling** needs? (retry, notify, fallback)

### Step 2: Choose Pattern
**Skill:** `n8n-workflow-patterns`

Match requirements to one of the 5 core patterns:
1. **Webhook Processing** — Receive HTTP request, process, respond
2. **HTTP API Integration** — Fetch from APIs, transform, store
3. **Database Operations** — Read/write/sync database records
4. **AI Agent Workflow** — AI with tools and memory
5. **Scheduled Task** — Time-based triggers, batch processing

### Step 3: Discover Nodes
**Skill:** `n8n-mcp-tools-expert`

Use `search_nodes` to find the right nodes for each step:
```
search_nodes("slack send message")
search_nodes("webhook")
search_nodes("http request")
```

**Key format note:** Node types differ between search and workflow tools:
- Search results: `n8n-nodes-base.slack` (dot notation)
- Workflow JSON: `n8n-nodes-base.slack` (same in `type` field)
- But display names differ from type names — always verify with search

### Step 4: Design Structure
**Skill:** `n8n-workflow-patterns`

Map out the node chain:
```
Trigger → [Validate] → [Transform] → Action → [Error Handler]
```

Determine:
- Which nodes connect to which
- Where branching (IF/Switch) is needed
- Where error handling nodes go
- Node naming conventions (descriptive names, not defaults)

### Step 5: Create Skeleton Workflow
**Skill:** `n8n-mcp-tools-expert`

Use `create_workflow` to build the initial workflow structure:
- Set workflow name and tags
- Add all nodes with correct types and positions
- Wire connections between nodes
- Set the workflow to inactive (test first)

### Step 6: Configure Nodes
**Skills:** `n8n-node-configuration` + `n8n-mcp-tools-expert`

For each node:
1. Use `get_node` to check available properties and operations
2. Set the operation (e.g., `send` for Slack, `get` for HTTP)
3. Configure required parameters
4. Set credentials reference if needed

Common configuration patterns:
- **Webhook:** Set path, response mode, HTTP method
- **HTTP Request:** Set URL, method, headers, body
- **Slack:** Set channel, message text, auth
- **IF:** Set conditions with proper value types
- **Set:** Map fields for data transformation

### Step 7: Add Expressions
**Skill:** `n8n-expression-syntax`

Replace hardcoded values with dynamic expressions:
```
{{ $json.fieldName }}           — Access input data
{{ $node["NodeName"].json }}    — Access other node output
{{ $('NodeName').first().json}} — Preferred syntax
{{ $now.toISO() }}              — Current timestamp
{{ $if(condition, true, false)}} — Conditional value
```

**Critical rules:**
- Expressions go in `={{ }}` (note the `=` prefix in node parameters)
- Never use JavaScript template literals inside expressions
- Use `$input.first().json` not `$input.json` in Code nodes

### Step 8: Add Code Nodes (if needed)
**Skills:** `n8n-code-javascript` or `n8n-code-python`

Use Code nodes when built-in nodes can't handle the logic:
- Complex data transformations
- Custom API authentication
- Multi-step calculations
- Data aggregation across items

**JavaScript pattern:**
```javascript
const items = $input.all();
return items.map(item => ({
  json: {
    ...item.json,
    processed: true,
    timestamp: new Date().toISOString()
  }
}));
```

### Step 9: Validate
**Skill:** `n8n-validation-expert`

Run validation checks:
1. Use `validate_workflow` to catch structural issues
2. Check for common errors:
   - Missing credentials
   - Disconnected nodes
   - Invalid expressions
   - Wrong node versions
3. Fix any issues flagged by validation
4. Re-validate until clean

### Step 10: Test & Activate
**Skill:** `n8n-mcp-tools-expert`

1. **Test execution:** Use `execute_workflow` with test data
2. **Check output:** Review execution results for each node
3. **Fix issues:** Loop back to relevant step if problems found
4. **Activate:** Use `activate_workflow` once tests pass

---

## Troubleshooting Quick Reference

| Problem | Likely Cause | Skill to Fix |
|---------|-------------|--------------|
| "Expression evaluation failed" | Bad `{{ }}` syntax | `n8n-expression-syntax` |
| "Node type not found" | Wrong node type string | `n8n-mcp-tools-expert` (search_nodes) |
| Validation errors on save | Structural issues | `n8n-validation-expert` |
| Node "has no data" | Connection or execution order | `n8n-workflow-patterns` |
| Credential errors | Missing or wrong credential ref | `n8n-node-configuration` |
| Code node returns empty | Wrong return format | `n8n-code-javascript/python` |
| Webhook not receiving data | Path/method mismatch | `n8n-node-configuration` |
| IF node wrong branch | Condition type mismatch | `n8n-expression-syntax` |

---

## Skill Reference Matrix

| Skill | Purpose | Used in Steps |
|-------|---------|:---:|
| `n8n-workflow-patterns` | Architecture & patterns | 2, 4 |
| `n8n-mcp-tools-expert` | MCP tool usage & workflow CRUD | 0, 3, 5, 6, 10 |
| `n8n-node-configuration` | Node setup & properties | 6 |
| `n8n-expression-syntax` | Dynamic values & syntax | 7 |
| `n8n-code-javascript` | JS Code node patterns | 8 |
| `n8n-code-python` | Python Code node patterns | 8 |
| `n8n-validation-expert` | Error detection & fixes | 9 |

---

## Example Walkthrough: Slack Webhook Responder

**Goal:** Receive a webhook, fetch weather data, post to Slack.

**Step 1 — Requirements:** Webhook trigger, HTTP API call, Slack message output.

**Step 2 — Pattern:** Webhook Processing (receive → process → respond/notify).

**Step 3 — Discover Nodes:**
- `search_nodes("webhook")` → `n8n-nodes-base.webhook`
- `search_nodes("http request")` → `n8n-nodes-base.httpRequest`
- `search_nodes("slack send")` → `n8n-nodes-base.slack`

**Step 4 — Design:**
```
Webhook → HTTP Request (weather API) → Set (format message) → Slack (send)
```

**Step 5 — Create Skeleton:** Use `create_workflow` with 4 nodes wired in sequence.

**Step 6 — Configure:**
- Webhook: path=`/weather`, method=POST, responseMode=`lastNode`
- HTTP Request: url=`https://api.weather.com/...`, method=GET
- Set: Map temperature + location into message field
- Slack: channel=`#general`, text=expression from Set node

**Step 7 — Expressions:**
- HTTP Request URL: `=https://api.weather.com/current?city={{ $json.city }}`
- Slack message: `=Current weather in {{ $json.city }}: {{ $json.temperature }}F`

**Step 8 — Code:** Not needed for this workflow.

**Step 9 — Validate:** Run `validate_workflow`, fix any issues.

**Step 10 — Test:** Execute with test payload `{"city": "Tokyo"}`, verify Slack message, activate.

---

## Key Reminders

- **Always start with Step 0** — identify the target instance before building
- **One skill per step** — don't try to load all skills at once
- **Validate before activating** — Step 9 catches most issues before they hit production
- **Test with real-ish data** — use realistic payloads, not empty objects
- **Name your nodes** — `Format Weather Message` not `Set1`
- **Confirm before deploying** — template deployments target the chosen instance; confirm with user
- **Don't mix instances** — workflow IDs, credentials, and tools are instance-specific
