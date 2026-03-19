# Agent Memory Policy

## What Goes Where

| Type | Location | Examples |
|------|----------|---------|
| Behavioral rules, corrections, SOPs | `operating-rules/` | Handoff sequencing, tool preferences, delegation patterns |
| Infrastructure facts any agent needs | `operating-rules/` or relevant skill docs | API endpoints, tool reliability, environment quirks |
| Ephemeral project state | `memory/MEMORY.md` | Notion IDs referenced often, current project %, active sprint context |

## Core Principle

If a learning would prevent a mistake from recurring, it's a **rule** — not a memory. Rules go in `operating-rules/` where they're:
- Version-controlled in git
- Visible to the founder from any environment
- Loaded by all agents, not just Claude Code
- Auditable and editable by the founder

Memory (`~/.claude/projects/.../memory/MEMORY.md`) is for ephemeral context that changes frequently and isn't worth codifying as a rule.

## Founder Visibility

The founder cannot see `~/.claude/` memory files from outside Claude Code (Codex, other tools, git). This is why behavioral learnings MUST go into `operating-rules/` — not into hidden local memory.

If the founder asks "show me your memory" — read and display `memory/MEMORY.md` contents.

## When a Correction Happens

When the founder corrects a behavior:
1. Identify whether the correction is a **rule gap** or a **one-off mistake**
2. If rule gap → update the relevant file in `operating-rules/` (or create a new one)
3. If one-off → no encoding needed, just don't repeat it
4. Never store behavioral corrections only in memory — if it's worth remembering, it's worth making visible
