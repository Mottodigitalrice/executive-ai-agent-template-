# Project Work Protocol

**This is the mandatory protocol for ANY agent working on ANY project. No exceptions.**

## On Entry: Always Read the Overview

Before doing any work on a project, read `projects/{slug}/overview.md`. Every time. No skipping.

The overview tells you:
- What the project is and its current state
- Where the code lives (`DEVELOPMENT/` path)
- What context documents exist and when to read them
- Key decisions already made (so you don't re-litigate them)
- Who the stakeholders are

Based on the task at hand, decide which context documents to read in full. The overview gives you the map — use it.

## Folder Structure

Every project follows this structure:

```
projects/{slug}/
├── overview.md          # Read FIRST, every session
├── decisions.md         # Founder-confirmed decisions
├── context/             # Reference material (PRDs, briefs, research, images)
├── progress/            # Dated work logs (YYYY-MM-DD.md)
├── working-files/       # Temporary scratch for this project (migrate or delete when done)
└── tasks/
    └── active.md        # Local task board
```

### What Goes Where

| Content | Location |
|---------|----------|
| Project summary, key decisions, links to context | `overview.md` |
| PRDs, specs, briefs, research, screenshots, transcripts | `context/` |
| Daily work logs with details of what changed | `progress/YYYY-MM-DD.md` |
| Founder-confirmed decisions and their rationale | `decisions.md` |
| Local task tracking (In Progress / Queued / Blocked / Done) | `tasks/active.md` |
| Actual code and deliverables | `DEVELOPMENT/{slug}/` |
| Founder-facing task tracking | Notion (source of truth) |

**Nothing project-related goes in `working-files/` or scattered elsewhere.** If it's about a project, it lives in that project's folder.

## During Work: Log Progress

Every time you work on a project, maintain `progress/YYYY-MM-DD.md`. This is non-negotiable.

### Session Lifecycle

1. **Start of session:** Create today's progress file (or append with `---` separator if one exists). Note what you're about to work on.
2. **During session:** Log major changes, decisions, and milestones as they happen. Don't wait until the end — context gets lost.
3. **End of session:** Finalize the log with a clean summary of what was done, what's next, and any blockers. This is the handoff to the next session.

### What to Log

- **Context snapshot** (at session start) — what focus priorities, task source, files, and agent chain were active. This is your debug trail — if something goes wrong, the founder can see exactly what the agent knew when it decided.
- What was done (specific changes, not vague summaries)
- Decisions made and why
- Files created or modified (with paths)
- Blockers encountered
- What comes next

### Progress Log Template

```markdown
# YYYY-MM-DD — [Brief session focus]

## Context Loaded
- **Focus:** [What daily.md / weekly.md said at session start]
- **Task source:** [Notion task ID or local active.md item]
- **Files read:** [List of overview.md, context/ docs, operating rules loaded]
- **Agent chain:** [Who delegated to whom — e.g., Integrator → CTO → vps-ops]

## Action Required (Founder)
1. [What the founder needs to review/decide]
   `path/to/deliverable`

## What Was Done
- [Specific bullet list of completed work]

## Deliverables
- `path/to/file` — [description]

## Decisions Made
- [Choices that affect the project going forward]

## Blockers / Open Questions
- [Anything needing the founder or further investigation]

## Next Steps
- [What comes next]
```

If multiple sessions happen on the same day, append to the existing file with a `---` separator and a timestamp.

## Keeping the Overview Current

The overview is a living document. Update it when:

- A key decision is made that affects the project direction
- New context documents are added to `context/` (add them under `## Key Documents`)
- The project status or phase changes
- Code paths or repos change
- Current focus shifts

The overview should always reflect reality. If an agent reads it and gets a wrong picture, the overview has failed.

### Key Documents Section

When context files are added, the overview must reference them:

```markdown
## Key Documents
- [[context/prd-v1]] — Product requirements (v1)
- [[context/brief-client-requirements]] — Original client brief
- [[context/architecture-system-design]] — Technical architecture
```

This ensures agents know what reference material exists without listing the `context/` folder every time.

## Task Board (`tasks/active.md`)

A single, clean, active task file for agent-to-agent coordination. Not a replacement for Notion — Notion remains the founder's source of truth.

### Principles

- **One file, always current.** No historical versions — this is a living document.
- **Keep it clean.** Completed tasks can be removed once confirmed done. Don't let it accumulate cruft.
- **Promote important context.** If a completed task produced decisions, learnings, or context that future work depends on, move that information to `context/` before removing the task.
- **Sync with Notion.** When tasks are added or completed in Notion, reflect here. When agents complete work, update both.

```markdown
# Active Tasks

## In Progress
- [ ] Task description — [details, deadline if any]

## Queued
- [ ] Task description — [details]

## Blocked
- [ ] Task description — blocked by: [reason]
```

### Task Origin Tracking

When agents add tasks to `active.md`, tag the origin so the founder can trace how work was spawned:

```markdown
- [ ] Build auth middleware — via CTO, from "User login flow" task
- [ ] Write API docs — via CPO, from "API review" task, depth: 2
- [ ] Fix CORS headers — via CTO, self-identified during auth work
```

Format: `— via [AGENT], from [PARENT TASK or TRIGGER], depth: [N]`

- **via:** Which agent created this task
- **from:** The parent task or trigger that spawned it (omit if top-level founder assignment)
- **depth:** How many levels deep from the original assignment (omit if depth 1). Depth 2+ means an agent spawned a task that spawned another task.

This prevents orphan tasks that nobody can trace back to a goal. If a task has no origin tag, it was assigned directly by the founder.

Update this when starting or finishing work. Move tasks between sections as status changes. Remove done items to keep the file focused on what's actionable.

## Context Folder Rules

The `context/` folder is the project's guiding brain — big, important documents that shape decisions and direction. These are the documents agents read to deeply understand a project before doing substantive work.

### What goes in `context/`
- **PRDs and specs** — the product/project definition
- **Roadmaps** — phased plans and milestones
- **Meeting summaries** — key conversations where decisions were made
- **Decision logs** — general decision rationale documents (project-level decisions go in `decisions.md`)
- **Research findings** — competitor analysis, market research, technical investigations
- **Client briefs and requirements** — original scope and asks
- **Technical architecture docs** — system design, stack decisions
- **Screenshots, wireframes, design references** — visual context
- **Transcripts** — YouTube, calls, voice dumps (summarized, not raw)

### Naming convention
`[type]-[description].md` — e.g., `prd-v1.md`, `roadmap-phase-1.md`, `meeting-2026-03-08-kickoff.md`, `decision-pricing-model.md`, `research-competitor-analysis.md`

### When to add to context
- A significant decision is made that affects project direction
- A meeting produces actionable outcomes
- Research is completed that informs strategy
- A completed task produced important learnings (promote from tasks → context)
- The founder provides a brief, requirements doc, or strategic input

### What does NOT go here
- Deliverables (those go in `DEVELOPMENT/` or Notion)
- Work logs (those go in `progress/`)
- Task tracking (that goes in `tasks/`)
- Temporary scratch work (use `working-files/` then delete)

## Summary: The Non-Negotiables

1. **Read `overview.md` before touching anything** — every agent, every session
2. **Log progress daily** — `progress/YYYY-MM-DD.md` with real detail
3. **Keep the overview current** — update it when reality changes
4. **Put things in the right folder** — context in `context/`, logs in `progress/`, tasks in `tasks/`
5. **Code stays in `DEVELOPMENT/`** — project folders are for documentation only
