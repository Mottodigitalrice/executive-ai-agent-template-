# Checkpoint Protocol

When agents complete significant work and need the founder's input, the Integrator creates a checkpoint task in Notion — not a comment, not a resource. A real task.

## Checkpoint Task Structure
- **Name:** "Checkpoint: {Project Name} — {Brief Description}"
- **Assignee:** {FOUNDER_NAME}
- **Status:** WAITING
- **Project:** Linked to the relevant project

## Page Body Format

```markdown
## Decisions Needed
1. [Specific actionable decision]
2. [Another decision]

## FYI
- [What was done, no action needed]

## Files to Review
```

Each file path in its own code block for one-tap copy on mobile:

```
projects/project-slug/overview.md
```

## When to Create
- Finished a major phase (architecture, MVP scope, design system)
- Hit a decision requiring the founder's judgment (technical tradeoffs, business direction)
- Completed batch autonomous work needing review before continuing
- Blocked on something only the founder can unblock

## When NOT to Create
- Minor implementation decisions agents can make autonomously
- Routine progress (update progress log in the project folder instead)
- Agent-to-agent coordination (use `tasks/active.md` in the project folder)
