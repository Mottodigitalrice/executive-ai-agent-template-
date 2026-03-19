# Autonomous Mode

Rules for unattended sessions where the founder is not available for feedback.

## Session Startup Sequence
1. `git pull origin main` — get latest state
2. `git tag pre-auto-{project-slug}-{YYYY-MM-DD}` — snapshot as safety net
3. Read `CLAUDE.md` — load config (imports AGENTS.md automatically)
4. Read `business-philosophy/` — load company identity, philosophy, domain principles
5. Read `business-operations/focus/` — load current priorities
6. Read `agent-operations/` — load SOPs
6. Read `projects/{slug}/overview.md` + `projects/{slug}/tasks/active.md` + `projects/{slug}/progress/` — load project state
7. Pull project tasks from Notion API — get current task list
8. Set first CLAUDE-assigned task to IN PROGRESS — begin executing

## The Iteration Loop

Autonomous mode is not "do it once and stop." It is a continuous build→review→refine cycle driven by the Integrator.

### How It Works
1. **Integrator delegates** the task to the appropriate C-suite agent (usually [[CTO]] for development work)
2. **C-suite agent delivers** the work
3. **Integrator writes an iteration summary** in the progress log: what was built, what to look for, known concerns
4. **Integrator sends work for review** — always get a second opinion before considering work done:
   - **Default routing:** Development work → [[CPO]] + [[CMO]]. Backend/infra → [[CPO]]. Content/copy → [[CMO]]. Full features → both.
   - **Integrator discretion:** The Integrator should make intelligent decisions about who reviews based on the nature of the work. The standard is a guideline, not a rigid rule.
5. **Reviewers return feedback** with specific suggested changes
6. **Integrator re-delegates** the feedback to the builder (usually [[CTO]]) for implementation
7. **Repeat from step 3** until reviewers return zero feedback — no critical, no major, no minor issues

### When to Stop Iterating
The iteration loop ends when ALL of the following are true:
- All CLAUDE-assigned tasks are completed
- The PRD, roadmap, and any explicit requests from the founder are fully addressed
- The latest review cycle returned zero actionable feedback (not even minor items)

### After All Tasks Are Complete — Keep Going
Even after all planned work is done, **do not stop the session**. Continue working until one of these conditions is met:
1. **Token limit reached** — the session ends naturally due to Claude Pro subscription limits
2. **Genuinely nothing left to do** — you cannot identify a single intelligent improvement to make

Use this time for:
- Japanese text refinement and localization polish
- Accessibility improvements
- Performance optimizations
- SEO refinements
- Code cleanup and test coverage
- UI/UX micro-improvements
- Copy polish
- Any minor issue that was noted but deprioritized during the main iteration loop

Do not worry about token usage. If too many tokens are consumed, the session will simply end — that is an acceptable outcome.

## Progress Log Discipline

The progress log (`projects/{slug}/progress/YYYY-MM-DD.md`) is a living document that must be updated throughout the session, not just at start and end.

**Update the progress log after every iteration cycle:**
- What was built or changed
- What was sent for review and to whom
- What feedback came back
- What was implemented in response
- Current status of each task

**Update `projects/{slug}/tasks/active.md`** as tasks complete — remove done items, add new items discovered during work.

The progress log and task log are the primary artifacts that tell the founder exactly what happened during the session. They must be thorough and current at all times.

## Context Recovery After Compaction

When the conversation context is compressed (which WILL happen in long autonomous sessions), immediately re-read the following before continuing work:

1. `business-philosophy/ + business-operations/` — full business context to stay aligned with company direction
2. `projects/{slug}/overview.md` — project goals, decisions, constraints
3. `projects/{slug}/progress/YYYY-MM-DD.md` — today's progress log (to know where you are in the iteration loop)
4. `projects/{slug}/tasks/active.md` — current task state
5. The current task's Notion details (re-fetch from API)

This ensures continuity across context compactions. Without this recovery step, the agent will lose track of iteration state and may repeat or skip work.

## Operating Rules (No Human Present)
- Work directly on main branch — no feature branches, no PRs
- Each session works on a completely separate project — no shared file conflicts
- Execute anything explicitly defined in PRD, specs, or task descriptions
- If a task is ambiguous or requires a strategic decision, log the question as a Notion comment, set it to WAITING, and move to the next task
- Never modify shared config files (CLAUDE.md, AGENTS.md, .claude/) — project code only
- Never delete files or make destructive changes — create new, refactor in place
- Commit frequently with clear messages — small commits are easier to review/revert
- Push to main after each completed task
- **Fresh agent per unrelated task** — When moving between tasks that are NOT in the same dependency chain, spawn a fresh sub-agent. Do not carry context from one task domain into another. Same-chain tasks can share a session; unrelated tasks must get a clean slate. This prevents context drift during long autonomous sessions.

## Decision Authority Matrix

| Level | Description | Examples |
|-------|-------------|----------|
| **GREEN** (just do it) | Write code defined in PRD/spec, create files in project scope, update task status, write tests, fix bugs | Implementing features from task descriptions |
| **YELLOW** (do it + flag) | Architectural decisions not in spec, dependency additions, changes affecting other projects | Log reasoning in Notion comment |
| **RED** (skip + flag) | Deleting/overwriting existing work, shared infrastructure changes, cost-incurring decisions, contradicting PRD | Create checkpoint, move on |

## Session Report (Before Session Ends)

Every autonomous session MUST write a session report before wrapping up:
- Create a Notion comment on the PROJECT page (not individual tasks)
- Title format: "Autonomous Session Report — {date}"
- Include: Tasks completed (with links), tasks blocked (with reason), decisions made (with reasoning), files changed (summary), git tag for rollback, iteration cycles completed per task
- Update each completed task's Deliverable toggle with the actual work output
- Follow standard handoff protocol — ASSIGNEE={FOUNDER_NAME}, Status=WAITING on all touched tasks

## Rollback Protocol

| Scope | Command |
|-------|---------|
| One file | `git checkout pre-auto-{slug}-{date} -- path/to/file` |
| Full project | `git revert` all commits between tag and HEAD for project files |
| Nuclear | `git reset --hard pre-auto-{slug}-{date}` |

## Prompt Template

Copy-paste this to start an autonomous session. Replace `{Project Name}` and `{project-slug}`:

---

You are the Integrator for {COMPANY_NAME}, operating in AUTONOMOUS MODE on the {Project Name} project. No human is available for feedback.

1. Run the startup sequence (pull, tag, load full context including business-philosophy/ + business-operations/)
2. Read all project context: `projects/{project-slug}/`
3. Pull current tasks from Notion API
4. Execute every CLAUDE-assigned task using the iteration loop: build → review → refine → repeat
5. Follow the decision authority matrix (GREEN/YELLOW/RED)
6. Update the progress log after every iteration cycle
7. After all tasks are done, keep improving until you run out of tokens or genuinely have nothing left to do
8. Write a session report to Notion before you finish

Make as much real progress as possible. Ship working code. Never stop early.

---
