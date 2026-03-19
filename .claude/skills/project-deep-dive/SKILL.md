---
name: project-deep-dive
description: Get detailed status report on a specific project
---

# Project Deep Dive

Generate a comprehensive status report for a specific project. This is **read-only** — no task execution or status changes.

## Usage

`/project-deep-dive [project name]` — quick update (default)
`/project-deep-dive [project name] full` — full context deep dive

Also treat "full context", "deep dive", or "read everything" as full-context requests.

## Steps

1. **If no project specified, list active projects:**
   ```bash
   curl -s -H "X-API-Key: $API_KEY" "{API_URL}/projects/active"
   ```
   Then ask which project they want.

2. **Collect project data:**
   Follow the **Deep Dive Protocol** in `.claude/skills/notion/projects.md`.
   - Quick mode: project page + tasks only
   - Full mode: project page + tasks + resources (read each) + meetings (read each)

3. **Present report:**

### Quick Update Format

```
## Project: [NAME]

### Overview
| Field | Value |
|-------|-------|
| Status | [STATUS] |
| Client | [CLIENT or "Internal"] |
| PJ Type | [PJ TYPE] |
| Timeline | [TIMELINE] |
| Progress | [X% complete] |

### Task Breakdown
| Status | Count |
|--------|-------|
| COMPLETED | X |
| IN PROGRESS | X |
| UPCOMING | X |
| WAITING | X |
| INBOX | X |

### Active Tasks
| Task | Status | Deadline | Assignee |
|------|--------|----------|----------|
[Non-completed tasks]

### Blocked Items
[WAITING tasks or tasks with "Blocked by" relations]

### Related
- **OKR:** [Objective this rolls up to]
- **Resources:** [Count]
- **Meetings:** [Upcoming meetings]
```

### Full Context Format

```
## Project: [NAME] — Full Context

### Project Summary
- 3-6 bullets: state, goals, active work

### Key Decisions / Notes
- Important decisions from project page and meeting notes

### Commitments and Promises
- Explicit promises from meetings/notes
- Mark whether each is tracked as a task

### Points of Concern
- Promised but not tracked
- Blockers, risks, overdue items

### Open Tasks (Summary)
- Count by status + critical/overdue items

### Task Ownership
- {FOUNDER_NAME} vs CLAUDE task counts
- Unassigned tasks — flag for triage

### Active Resources (Summary)
- List with short descriptions

### Meetings (Summary)
- Dates with key follow-ups
```

4. **Conclude with analysis:**
   - Is progress on track?
   - What needs attention?
   - Recommendations

## Commitment Detection (Full Context)
Look for "we will", "I will", "promised", "agreed", "commit", "follow up", "send", "deliver" in meeting notes. If a commitment doesn't match an existing task, flag it in Points of Concern.

## Agent Delegation

> **When running as the main orchestrator, delegate the following to sub-agents instead of executing directly.**

### All Notion Reading: Delegate to notion-ops
- **Quick mode:** "Deep dive project [ID], quick mode — return project page properties, task breakdown by status, active tasks list, blocked items, and related resources/meetings count."
- **Full mode:** "Deep dive project [ID], full context — return project page with full body, all tasks with details, all resource pages with content, meeting notes with follow-ups. Identify commitments and promises."
- Receive: Structured data ready for report assembly

**Orchestration stays in main thread:** Report formatting (quick or full context), analysis and recommendations, commitment detection, progress assessment, founder interaction.
