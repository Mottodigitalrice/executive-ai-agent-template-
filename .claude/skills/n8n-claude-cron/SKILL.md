---
name: n8n-claude-cron
description: Build n8n cron workflows that trigger Claude Code in headless mode. Use when the user wants to schedule automated Claude tasks — daily briefings, task execution, weekly planning, alerts, or any recurring Claude-powered automation.
---

# n8n + Claude Code Cron Jobs

Build n8n workflows that run Claude Code on a schedule — no terminal needed.

## Architecture Overview

```
n8n Schedule Trigger → SSH to VPS → claude -p "prompt" → Parse Output → Deliver (Slack/Notion/Email)
```

Two patterns depending on complexity:

| Pattern | When to Use | Cost |
|---------|-------------|------|
| **API-Only** | Simple reads (briefings, alerts, status checks) | Free — no Claude tokens |
| **Claude Headless** | Intelligent work (triage, planning, execution, analysis) | Claude API cost per run |

**Default to API-Only** when possible. Use Claude Headless only when reasoning is needed.

---

## Pattern 1: API-Only (No Claude Tokens)

For tasks that just read data and format it. n8n does the formatting.

### n8n Workflow Structure

```
Schedule Trigger → HTTP Request (API) → Code Node (format) → Slack/Email
```

### HTTP Request Node Config

```json
{
  "method": "GET",
  "url": "https://{API_URL}/overview/today",
  "headers": {
    "X-API-Key": "{{ $env.API_KEY }}"
  }
}
```

### Common API-Only Cron Jobs

| Job | Endpoint | Schedule |
|-----|----------|----------|
| Daily task summary | `/overview/today` | `0 7 * * 1-5` (7 AM weekdays) |
| Overdue task alert | `/tasks/overdue` | `0 9 * * *` (9 AM daily) |
| Claude queue check | `/tasks/assigned/claude` | `0 10 * * 1-5` (10 AM weekdays) |
| Weekly overview | `/overview/week` | `0 8 * * 1` (8 AM Monday) |
| Stuck projects alert | `/projects/stuck` | `0 9 * * 1,4` (Mon + Thu) |
| GBP posting due | `/gbp/schedules/due` | `0 8 * * *` (8 AM daily) |
| Pipeline check | `/crm/pipeline` | `0 9 * * 1` (Monday 9 AM) |

### Formatting Code Node (JavaScript)

```javascript
// Example: Format daily overview for Slack
const data = $input.first().json;

const overdue = data.overdueTasks || [];
const today = data.todayTasks || [];
const meetings = data.meetings || [];

let message = `*Daily Briefing — ${new Date().toLocaleDateString('en-US', {weekday: 'long', month: 'short', day: 'numeric'})}*\n\n`;

if (overdue.length > 0) {
  message += `*:warning: Overdue (${overdue.length})*\n`;
  overdue.forEach((t, i) => {
    message += `${i + 1}. ${t.name} — *${t.project || 'No project'}* (Due: ${t.deadline})\n`;
  });
  message += '\n';
}

if (today.length > 0) {
  message += `*:calendar: Today (${today.length})*\n`;
  today.forEach((t, i) => {
    message += `${overdue.length + i + 1}. ${t.name} — *${t.project || 'No project'}* (${t.assignee})\n`;
  });
  message += '\n';
}

if (meetings.length > 0) {
  message += `*:clock1: Meetings*\n`;
  meetings.forEach(m => {
    message += `• ${m.time} — ${m.title}\n`;
  });
}

return [{ json: { text: message } }];
```

---

## Pattern 2: Claude Headless (Full AI Power)

For tasks that need reasoning — prioritization, triage, writing, analysis.

### Prerequisites on VPS

Claude Code must be installed and authenticated on the VPS:

```bash
# SSH to VPS and verify Claude is available
ssh root@{VPS_IP} "which claude && claude --version"

# If not installed:
ssh root@{VPS_IP} "npm install -g @anthropic-ai/claude-code"

# Auth (one-time, interactive):
ssh root@{VPS_IP} "claude auth login"
```

### n8n Workflow Structure

```
Schedule Trigger → SSH Node → claude -p "prompt" → Code Node (parse) → Deliver
```

### SSH Command Node — Basic

```bash
cd /opt/executive-assistant && claude -p "Run the daily briefing skill. Format output for Slack." --output-format text 2>/dev/null
```

### SSH Command Node — With JSON Output

```bash
cd /opt/executive-assistant && claude -p "Fetch today's overview and return a JSON object with keys: overdue, today, meetings, claude_queue, recommendations" --output-format json 2>/dev/null
```

### SSH Command Node — With Scoped Permissions

```bash
cd /opt/executive-assistant && claude -p "Check for overdue tasks and create a prioritized action plan" \
  --allowedTools "Bash(curl *),Read(*)" \
  --output-format text 2>/dev/null
```

### Common Claude Headless Cron Jobs

| Job | Prompt | Schedule | Why Claude? |
|-----|--------|----------|-------------|
| Intelligent daily briefing | "Run daily briefing. Prioritize by urgency, flag conflicts, recommend focus areas." | `0 7 * * 1-5` | Reasoning about priorities |
| Weekly planning | "Review next week's tasks and calendar. Suggest optimal scheduling. Flag risks." | `0 20 * * 0` (Sun 8 PM) | Planning + trade-offs |
| Task triage | "Check inbox tasks. Categorize, suggest projects, estimate time, recommend priority." | `0 10 * * 1-5` | Classification + judgment |
| Claude queue execution | "Pick up ASSIGNEE=CLAUDE tasks. Execute in priority order. Hand back when done." | `0 11 * * 1-5` | Actual task execution |
| End-of-day summary | "Summarize what changed today in Notion. Flag items needing attention tomorrow." | `0 18 * * 1-5` | Diff analysis + insight |
| Content calendar review | "Check content pipeline. Flag drafts due this week. Suggest topics for gaps." | `0 9 * * 1` | Creative + strategic |

### Timeout and Safety

Always set timeouts for headless Claude runs:

```bash
# 5-minute timeout for briefings
timeout 300 claude -p "Run daily briefing" --output-format text 2>/dev/null || echo "TIMEOUT: Claude briefing exceeded 5 minutes"

# 15-minute timeout for task execution
timeout 900 claude -p "Execute Claude queue tasks" --output-format text 2>/dev/null || echo "TIMEOUT: Claude execution exceeded 15 minutes"
```

### Cost Control

```bash
# Use haiku model for simple formatting tasks (cheaper)
claude -p "Format this data for Slack" --model haiku --output-format text

# Use sonnet for analysis (balanced)
claude -p "Analyze this week's progress" --model sonnet --output-format text

# Reserve opus for complex execution (most capable)
claude -p "Execute task queue" --output-format text
```

---

## Pattern 3: Hybrid (Recommended for Most Jobs)

API fetches the data, Claude only processes what needs reasoning.

### n8n Workflow Structure

```
Schedule Trigger → HTTP Request (API) → IF Node (needs reasoning?) →
  YES → SSH (claude -p "Given this data: {data}, analyze...") → Deliver
  NO  → Code Node (format) → Deliver
```

### Example: Smart Daily Briefing

```
Schedule Trigger (7 AM)
  → HTTP Request: GET /overview/today
  → IF: overdue.length > 0 OR meetings.length > 3
    → YES: SSH claude -p "Here is today's data: {{JSON.stringify($input)}}.
            Create a prioritized briefing. Flag conflicts. Recommend focus areas."
    → NO: Code Node (simple format, no Claude needed)
  → Slack Message
```

This way Claude only runs (and costs tokens) when the day actually needs intelligent analysis.

---

## Delivery Nodes

### Slack Message

```json
{
  "channel": "#daily-briefing",
  "text": "{{ $input.first().json.text }}",
  "unfurl_links": false
}
```

### Notion Task Creation (via API)

```json
{
  "method": "POST",
  "url": "https://{API_URL}/tasks",
  "headers": { "X-API-Key": "{{ $env.API_KEY }}", "Content-Type": "application/json" },
  "body": {
    "name": "{{ $input.first().json.taskName }}",
    "status": "INBOX"
  }
}
```

### Email (Gmail Node)

Use n8n's built-in Gmail node for email delivery.

---

## Environment Setup

### n8n Environment Variables

Set these in n8n Settings → Variables (or docker env):

```
API_KEY=<from .env>
VPS_SSH_HOST={VPS_IP}
VPS_SSH_USER=root
```

### n8n Credentials Needed

| Credential | Type | For |
|------------|------|-----|
| VPS SSH | SSH Key | Running Claude headless on VPS |
| Slack Bot | OAuth2 | Sending messages |
| API | Header Auth | API calls |

---

## Cron Schedule Reference

| Expression | Meaning |
|------------|---------|
| `0 7 * * 1-5` | 7:00 AM, weekdays only |
| `0 9 * * *` | 9:00 AM, every day |
| `0 20 * * 0` | 8:00 PM, Sundays |
| `0 8 * * 1` | 8:00 AM, Mondays |
| `0 */4 * * *` | Every 4 hours |
| `30 17 * * 1-5` | 5:30 PM, weekdays |

**Timezone:** All schedules should use `Asia/Tokyo` (JST) in the n8n Schedule Trigger node settings.

---

## Step-by-Step: Setting Up a New Cron Job

When the founder says "set up a cron job for X":

1. **Determine the pattern** — Can the API provide the data directly? If yes → API-Only. If reasoning is needed → Claude Headless or Hybrid.

2. **Choose the schedule** — Ask the founder when and how often. Default to weekday mornings for briefings, evenings for summaries.

3. **Choose the n8n instance** — Ask: "n8n Cloud or self-hosted VPS?" Default to VPS for SSH-based Claude jobs (Cloud can't SSH).

4. **Build the workflow:**
   - Create Schedule Trigger node with cron expression + `Asia/Tokyo` timezone
   - Add data source node (HTTP Request or SSH)
   - Add formatting/processing node
   - Add delivery node (Slack, Notion, Email)
   - Test with manual trigger first

5. **Set error handling:**
   - Add Error Trigger workflow for failures
   - Set timeout on SSH commands
   - Add fallback: if Claude fails, send raw API data instead

6. **Activate** — Enable the workflow and confirm first scheduled run time.

---

## Agent Delegation

> **When running as the main orchestrator, delegate to sub-agents.**

### Workflow Building: Delegate to n8n-builder
- Send: "Build an n8n cron workflow. Pattern: [API-Only/Claude Headless/Hybrid]. Schedule: [cron]. Task: [description]. Delivery: [Slack/Notion/Email]. Instance: [VPS/Cloud]."
- The n8n-builder agent has all n8n skills and MCP tools to create the workflow.

### VPS Setup: Delegate to vps-ops
- Send: "Verify Claude Code is installed and authenticated on VPS. Check: `which claude`, `claude --version`, and test `claude -p 'hello' --output-format text`."
- The vps-ops agent handles all SSH operations.

**Orchestration stays in main thread:** Pattern selection, schedule decisions, founder interaction, testing confirmation.
