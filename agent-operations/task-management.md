# Task Management

## Task Lists
- **Always numbered** — continuous numbering across date sections (Overdue 1-5, Today 6-9, etc.)
- **Always show project name** in bold next to each task. No project = *No project*
- **Group by date section** — Overdue, Due Today, Tomorrow, This Week, etc.
- Continuous numbers let the user batch-reference: "move 1-3 to Thursday, mark 4 done"

## Task Creation Defaults
- **Every task MUST have a Project relation** — always attach to the relevant project. If unclear, ask the founder which project.
- **Every task MUST have a Deadline** — set a reasonable deadline based on context. If unclear, ask the founder.
- Only omit project or deadline if the founder explicitly says otherwise.

## Inbox Rules
- **True inbox** = ALL three: status INBOX + no deadline + no Project relation
- Verify via `/page/:id` — exclude tasks that belong to a project (those are project backlog)
- **Always show body/content** of each inbox task for triage context
- Format as numbered headings with content quoted below each
