# Task Operations

All task CRUD, scheduling, and fetching operations.

## Create Task

```bash
curl -s -X POST {API_URL}/tasks \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{
    "name": "Task name",
    "status": "INBOX",
    "deadline": "2026-02-15",
    "projectId": "project-uuid-here",
    "assignee": "CLAUDE"
  }'
```

All fields except `name` are optional. Defaults: status=INBOX, assignee={FOUNDER_NAME}.

**Promise validation:** If a task has `Promise To` set, it MUST also have `Deadline` and `TIME`. Never create a promised task missing any of the three.

## Update Task Status

```bash
curl -s -X PATCH "{API_URL}/tasks/TASK_ID/status" \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{"status": "IN PROGRESS"}'
```

**Valid statuses:** `INBOX`, `UPCOMING`, `IN PROGRESS`, `WAITING`, `COMPLETED`

## Complete Task

```bash
curl -s -X POST "{API_URL}/tasks/TASK_ID/complete" \
  -H "X-API-Key: $API_KEY"
```

## Schedule Task (Time-Blocked)

```bash
curl -s -X PATCH "{API_URL}/tasks/TASK_ID/schedule" \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{"start": "2026-02-24T09:00:00+09:00", "end": "2026-02-24T10:00:00+09:00"}'
```

## Schedule Task (Date-Only)

```bash
curl -s -X PATCH "{API_URL}/tasks/TASK_ID/schedule" \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{"start": "2026-02-24"}'
```

## Clear Schedule

```bash
curl -s -X DELETE "{API_URL}/tasks/TASK_ID/schedule" \
  -H "X-API-Key: $API_KEY"
```

## Update Task Properties

```bash
curl -s -X PATCH "{API_URL}/page/TASK_ID" \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{"ASSIGNEE": {"select": {"name": "CLAUDE"}}, "Status": {"status": {"name": "IN PROGRESS"}}}'
```

See `SKILL.md` for full property format reference.

## Fetch Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /tasks/overdue` | Deadline < today, not completed |
| `GET /tasks/today` | Due today |
| `GET /tasks/week` | Due this week |
| `GET /tasks/in-progress` | Status = IN PROGRESS |
| `GET /tasks/inbox` | Status = INBOX |
| `GET /tasks/by-project/:id` | Tasks linked to a project |
| `GET /tasks/assigned/claude` | ASSIGNEE = CLAUDE |
| `GET /tasks/with-deadlines` | All incomplete tasks with deadlines |

All endpoints exclude COMPLETED by default.

## Task Property Schema

### Status Options

| Status | Group | Active? |
|--------|-------|---------|
| INBOX | To-do | YES |
| UPCOMING | To-do | YES |
| IN PROGRESS | In progress | YES |
| WAITING | In progress | YES |
| COMPLETED | Complete | NO |

### ASSIGNEE Options

- `{FOUNDER_NAME}` — The founder owns this task (default)
- `CLAUDE` — Claude owns this task and should execute autonomously

### TIME Estimates (Slot Duration)

| TIME Value | Meaning | Schedule Block |
|------------|---------|---------------|
| `> 10` | Under 10 minutes | 15 min block |
| `30` | 30 minutes | 30 min block |
| `1 hour` | 1 hour | 1 hour block |
| `2 hours` | 2 hours | 2 hour block |
| `3 hours` | 3 hours | 3 hour block |
| (empty) | Unknown | Default 1 hour |

### Promise To Options (Priority Boost)

- `God` — Highest commitment
- `My family` — Family commitment
- `Others` — External commitment
- `Myself` — Personal commitment

### Scheduled vs Deadline

| Property | Purpose | Can Claude Change? |
|----------|---------|-------------------|
| **Deadline** | Hard due date — MUST be done by this date | **NO** — requires the founder's confirmation |
| **Scheduled** | Planned work date/time | **YES** — Claude can reschedule freely |

- When rescheduling, only update **Scheduled**, never Deadline
- Default: schedule with time block (start + end), sized by TIME estimate
- Small tasks (TIME = `> 10`): can be date-only

### Next Task (Constraint-Based Focus)

**Property:** `Next Task` (checkbox)

**Rule:** Maximum ONE checked task per project at any time. This is THE bottleneck — the single thing blocking the project from moving forward, regardless of who it's assigned to.

**How it works:**
- **The founder sets it.** Claude suggests but does not check/uncheck without the founder's approval.
- When working on a project ("let's work on X"), the Next Task is always addressed first.
- When a Next Task is completed, Claude should proactively suggest the new bottleneck.

**During deep dives**, Claude should:
1. Look at all tasks + project context
2. Identify the critical path / biggest constraint
3. Suggest which task should be the Next Task (if none is set or current one seems wrong)
4. Flag dependency issues (e.g. "promoting the post won't help if the landing page isn't done")

**To update:**
```bash
curl -s -X PATCH "{API_URL}/page/TASK_ID" \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{"properties": {"Next Task": {"checkbox": true}}}'
```

### Priority Order (for scheduling)

1. **Promise + closest deadline** — Highest priority
2. **Promise (no deadline)** — High priority
3. **Closest deadline (no promise)** — Time-sensitive
4. **Everything else** — By project importance
