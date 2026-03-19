---
name: voice-brain-dump
description: Process a voice transcript about a project into a structured action plan, then execute approved changes
---

# Voice Brain Dump

The founder records themselves talking through a project — worries, concerns, tasks on their mind, ideas, priorities. They paste the transcript and Claude turns it into a structured action plan.

## Trigger Phrases
- "Here's my update on [project]" + transcript
- "Brain dump for [project]" + transcript
- "I recorded an update on [project]" + transcript
- `/voice-brain-dump [project name]` + transcript

## Steps

### Phase 1: Extract from Transcript

Parse the transcript and extract:

1. **Concerns & Worries** — Risks, stress points
2. **New Tasks** — Things that need doing but may not be tracked
3. **Task Updates** — Status changes, reprioritizations
4. **Decisions Made** — Conclusions
5. **Questions / Open Items** — Unsure, needs thought
6. **Priority Signals** — Urgent vs. can wait
7. **Delegation Hints** — What Claude or others should handle

Present a **Transcript Summary** (5-8 bullets) for the founder to confirm before proceeding.

### Phase 2: Deep Dive Current State

Follow the **Deep Dive Protocol** in `.claude/skills/notion/projects.md` to collect full project context. For each active task, read the full page content.

### Phase 3: Cross-Reference & Build Action Plan

Compare transcript against current project state:

1. **Match mentions to existing tasks** — Is the founder talking about something already tracked?
2. **Identify gaps** — Mentioned but no corresponding task
3. **Identify stale tasks** — Exist but not mentioned, may be outdated
4. **Identify priority mismatches** — Marked low but sounds urgent (or vice versa)
5. **Identify tasks Claude can handle** — Research, writing, analysis, code, automation

### Phase 4: Present Action Plan

```
## Voice Brain Dump: [PROJECT NAME]

### What I Heard (Transcript Summary)
- Bullet 1
- Bullet 2

### Current State Snapshot
- X active tasks (Y overdue, Z in progress)
- Key context from project page

### Proposed Actions

| # | Action | Task | Details | Claude? |
|---|--------|------|---------|---------|
| 1 | **ADD** | New task name | Why — what the founder said | Yes/No |
| 2 | **UPDATE** | Existing task | What changes | Yes/No |
| 3 | **DELAY** | Task name | Push to [date] | — |
| 4 | **DELETE** | Stale task | Reason | — |
| 5 | **REASSIGN** | Task name | To Claude/{FOUNDER_NAME} — reason | Yes/No |
| 6 | **COMPLETE** | Task name | Founder confirmed done | — |
| 7 | **APPEND** | Task name | Add notes from transcript | Yes/No |

### Claude's Suggested Pickup
1. Task — what I'd do
2. Task — what I'd do

### Questions for {FOUNDER_NAME}
- Anything unclear that affects the plan
```

**Approve all? Or tell me which numbers to change.**

### Phase 5: Execute Approved Actions

Process approvals batch-style ("approve all", "approve 1-5, skip 6", etc.):

| Action | API Call |
|--------|---------|
| **ADD** | `POST /tasks` — see `.claude/skills/notion/tasks.md` |
| **UPDATE** | `PATCH /page/:id` — see `.claude/skills/notion/pages-and-blocks.md` |
| **DELAY** | `PATCH /page/:id` with new deadline |
| **DELETE** | `PATCH /page/:id` with Status = ARCHIVED (reversible) |
| **REASSIGN** | `PATCH /page/:id` with new ASSIGNEE |
| **COMPLETE** | `POST /tasks/:id/complete` — see `.claude/skills/notion/tasks.md` |
| **APPEND** | Append to task page — see `.claude/skills/notion/pages-and-blocks.md` |

### Phase 6: Start Working on Claude Tasks

After administrative changes are made, pick up any Claude-assigned tasks:
1. Follow the **Dependency Analysis Protocol** in `.claude/skills/_shared/protocols.md`
2. Execute following the **Deliverable Protocol** (`.claude/skills/notion/pages-and-blocks.md`) and **Handoff Protocol** (`.claude/skills/notion/comments-and-handoff.md`)
3. Report out with summary of changes made + work completed

## Rules

1. **ALWAYS present the plan before executing** — Never make changes without the founder's approval
2. **ALWAYS do the deep dive** — Cross-reference transcript with actual Notion data
3. **Batch-style approvals** — Numbered references for quick approve/reject
4. **Archive, don't delete** — ARCHIVED status, not true deletion
5. **Don't over-interpret** — If the founder vaguely mentions something, flag as a question rather than creating a task
6. **Preserve existing task detail** — APPEND adds context, never overwrites
7. **Group related actions** — Multiple transcript mentions about the same task = one action row
8. **Follow Notion operations from `.claude/skills/notion/`** and dependency analysis from `.claude/skills/_shared/protocols.md`

## Agent Delegation

> **When running as the main orchestrator, delegate the following to sub-agents instead of executing directly.**

### Phase 1 (Extract): Main thread — parse the transcript directly (no delegation needed)

### Phase 2 (Deep Dive): Delegate to notion-ops
- Send: "Deep dive project [ID], full context. Return all tasks with statuses, page content, and resource summaries."
- Receive: Current project state for cross-referencing

### Phase 5 (Execute): Delegate to notion-ops
- Send batch of approved actions: creates, updates, delays, reassigns, completes, appends
- Each action maps to a specific API call

### Phase 6 (Claude Tasks): Delegate to notion-ops for reads/writes during task execution

**Orchestration stays in main thread:** Transcript parsing (Phase 1), cross-referencing and action plan building (Phase 3), plan presentation and approval flow (Phase 4), founder interaction.
