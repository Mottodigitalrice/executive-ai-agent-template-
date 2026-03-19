# Task Handoff Protocol

## ASSIGNEE Property
- **{FOUNDER_NAME}** — The founder owns the task (default)
- **CLAUDE** — Claude owns and should execute it

## State Machine
| Action | ASSIGNEE | Status | When |
|--------|----------|--------|------|
| Claude picks up | CLAUDE | IN PROGRESS | Starting work |
| Claude finishes | {FOUNDER_NAME} | WAITING | Work done, needs review |
| Claude is blocked | {FOUNDER_NAME} | WAITING | Can't proceed |
| Founder approves | — | COMPLETED | "mark it done" / "complete it" |
| Founder reassigns | CLAUDE/{FOUNDER_NAME} | (unchanged) | "assign X to claude/me" |

## AUTOMATIC HANDOFF (Every Time, No Exceptions)
1. Write deliverable into the Deliverable toggle on the task page
2. Leave a Notion comment summarizing what was done
3. Set ASSIGNEE={FOUNDER_NAME}, Status=WAITING
4. Report work to the founder in chat
5. Do NOT ask "want me to update?" — just do it immediately

## SESSION DELIVERABLE HANDOFF
When a session produces deliverables outside of an existing Notion task (e.g. autonomous work, overnight builds, exploratory work the founder asked for ad-hoc):

1. Create a new task in the relevant project: "Review: [deliverable name]"
2. Set Status=WAITING, ASSIGNEE={FOUNDER_NAME}
3. Add a Notion comment listing:
   - File paths to review (each on its own line for easy copy)
   - What was built and how to test/open it
   - Decisions needed before proceeding (numbered list)
4. Write a work log at `projects/{project}/progress/YYYY-MM-DD.md`
5. Update local task board at `projects/{project}/tasks/active.md`
6. This applies at the END of any session that produced reviewable output — not just task-based work

This ensures the founder always has a Notion task to check, even for work that didn't start from a task.

### Sequencing Rule

**Handoff FIRST, then present.** Complete all handoff steps (Notion task, comment, work log, task board) BEFORE summarizing results to the founder in chat. Never present deliverables and treat the handoff as a follow-up — the handoff IS the deliverable from the founder's perspective. They review in Notion, not in chat.

## NEVER Mark COMPLETED
Only the founder can close tasks. "Looks good" does NOT mean mark done — only explicit "mark it done" / "complete it" / "mark X completed".

## Ball Comes Back (Round 2+)
1. Re-read the task page fresh from Notion
2. Read Notion comments for the founder's feedback
3. Do the work, update Deliverable toggle
4. Leave comment, hand back (ASSIGNEE={FOUNDER_NAME}, Status=WAITING)
