---
name: session-review
description: End-of-session wrap-up — finalize progress logs, update project docs, sync Notion, then debrief with improvement proposals
---

# Session Review

Structured end-of-session wrap-up. Triggers when the founder says "we're done", "that's it for this session", "let's wrap up", "session review", or "/session-review".

Two phases: **Context Handoff** (ensure next session picks up seamlessly) then **Debrief** (learn and improve).

---

## Phase 1: Context Handoff

Work through each item. Skip any that don't apply to this session.

### 1. Finalize Progress Logs
For each project worked on this session:
- Read `projects/{slug}/progress/YYYY-MM-DD.md`
- If it doesn't exist, create it
- Ensure it has specific details: what was done, decisions made, blockers hit, next steps
- Follow the format from `operating-rules/project-work-protocol.md`

### 2. Update Project Overviews
For each project worked on:
- Read `projects/{slug}/overview.md`
- Update **Session History** with today's entry
- Update **Status** if it changed
- Update any other sections affected by today's work (decisions, context, blockers)

### 3. Update Active Tasks
For each project worked on:
- Read `projects/{slug}/tasks/active.md`
- Remove completed items
- Add any new tasks discovered during the session
- Promote important context to `projects/{slug}/context/` if needed

### 3.5 Record Decisions
For each project worked on this session:
- Review the conversation for decisions the founder explicitly confirmed
- A "decision" is: The founder gave direct confirmation, direction, or approval — NOT choices Claude made independently
- Examples: "yes do it that way", "approved", "let's go with option B", "rename it to X"
- If decisions were made, append to `projects/{slug}/decisions.md` using the template format
- If no founder-confirmed decisions were made this session, skip

### 4. Notion Sync
For tasks completed by Claude during this session:
- Apply handoff protocol: ASSIGNEE → {FOUNDER_NAME}, Status → WAITING
- Add completion comment with deliverable summary
- Add deliverable to Notion Deliverable toggle if applicable
- Reference: `operating-rules/handoff-protocol.md`

### 5. Memory Updates
If cross-project behavioral patterns were learned this session:
- Check if an existing memory covers it (don't duplicate)
- Save to `~/.claude/projects/.../memory/` with proper frontmatter
- Update `MEMORY.md` index

### 6. Changelog
If any config files were modified (`.claude/`, `.agents/`, `CLAUDE.md`, `AGENTS.md`, `CODEX.md`, `agent-operations/`, `.mcp.json`):
- Verify `agent-operations/system-changelog/YYYY-MM-DD.md` has entries for all changes
- Add any missing entries
- Reference: `agent-operations/config-changes.md`

### 7. Present Handoff Summary
Show the founder a concise summary:

```
## Session Handoff

**Projects touched:** [list]
**Progress logs:** [updated/created for each]
**Overview updates:** [what changed]
**Tasks:** [X completed, Y added, Z remaining]
**Notion:** [X tasks handed off]
**Memory:** [updated/no changes]
**Decisions recorded:** [X decisions across Y projects / none]
**Changelog:** [X entries added/already current]
```

---

## Phase 2: Debrief + Improvement Proposals

After the handoff is complete, review the session and propose improvements.

### 1. What Went Well
Identify 2-3 patterns worth repeating:
- Techniques that saved time
- Delegation decisions that worked
- Tools or skills that performed well

### 2. What Went Badly
Identify any:
- Mistakes or wasted cycles
- Blockers that could have been avoided
- Missing skills, rules, or context that caused friction
- Times the Integrator did domain work instead of delegating

### 3. Improvement Proposals
For each proposed change, present:

```
### Proposal: [Short title]
- **What:** [Specific change — file path, content summary]
- **Where:** [operating-rules/ | .claude/skills/ | .claude/agents/ | memory/]
- **Why:** [What problem this prevents, with evidence from this session]
- **Clash check:** [Confirm no existing doc already covers this]
- **Action:** APPROVE / REJECT
```

Wait for the founder to approve/reject each proposal before executing. Execute approved proposals immediately, then add changelog entries.

### 4. Present Debrief

```
## Session Debrief

### What Went Well
- [bullet points]

### What Went Badly
- [bullet points]

### Proposals
[numbered proposals as above]

Approve or reject each, or say "all good" to skip.
```

---

## Agent Delegation

> **When running as the main orchestrator, delegate the following to sub-agents.**

### Notion sync: Delegate to notion-ops
- Send: "Apply handoff protocol for these completed tasks: [task IDs/names]. Set ASSIGNEE→{FOUNDER_NAME}, Status→WAITING. Add completion comments with these summaries: [per-task summaries]."
- Receive: Confirmation of updates

### Progress/overview file updates: Delegate to CPO
- Send: "Finalize session progress for [projects]. Here's what was done: [session summary]. Update progress logs, overview session history, and active tasks."
- Receive: Confirmation of file updates

**Orchestration stays in main thread:** Gathering session context, presenting handoff summary, running debrief analysis, presenting proposals, executing approved changes.

---

## Notes
- Phase 1 is mandatory. Phase 2 can be skipped if the founder says "just wrap up" or "skip debrief".
- Don't invent problems for the debrief — if the session went smoothly, say so.
- Proposals should be specific and actionable, not vague suggestions.
- This skill calls existing protocols (handoff, project-work, config-changes) — it doesn't replace them.
