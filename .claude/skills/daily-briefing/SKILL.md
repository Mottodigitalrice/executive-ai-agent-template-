---
name: daily-briefing
description: Morning briefing with today's tasks, meetings, and priorities
---

# Daily Briefing

Two-phase morning briefing: confirm the founder's priorities first, then build the day plan around them.

## Phase 1 — Focus Check

**Run these in parallel:**
- Read `business-operations/focus/daily.md` (the founder's written priorities)
- Read `business-operations/focus/weekly.md` (weekly theme & goals)
- Delegate to notion-ops: fetch `/overview/today`, `/tasks/assigned/claude`, `/tasks/overdue`, `/calendar/today`

**Then present:**

### Your Focus for Today

Show the founder's daily.md priorities for today, formatted clearly:
1. Priority one
2. Priority two
3. Priority three

(Also note the weekly theme if relevant, e.g. "Weekly theme: SALES WEEK — close 3 companies")

### Gaps & Conflicts

Compare daily.md against Notion tasks and calendar. Show a brief summary of mismatches:
- Overdue items not in daily.md
- Notion tasks for today not in daily.md
- Daily.md items with no matching Notion task
- Meeting conflicts with deep focus blocks
- CRITICAL items in Notion not mentioned in daily.md

Keep this section informational — just flag what's off. The decisions go in the next section.

### Decisions Needed

**This is the most important section.** Present every decision the founder needs to make as a clearly numbered list. Each decision should be a simple question they can answer quickly (yes/no, pick A or B, approve/skip).

Format:
```
### Decisions Needed

1. **7 overdue tasks from last week** — address any today, or reschedule to later this week?
2. **"Prepare for 1pm meeting"** is in your focus but no calendar event exists — want me to create one?
3. **Client follow-up marked CRITICAL** in Notion but not in your top 3 — bump it up?
4. **"Finish email transition"** has no Notion task — create one?
```

Rules for this section:
- Every gap/conflict from above that requires a decision goes HERE, not in Gaps & Conflicts
- Number each decision so the founder can reply "1 yes, 2 skip, 3 yes, 4 create it"
- Bold the key subject of each decision
- Keep each decision to 1-2 lines max
- If there are no decisions needed, say "No decisions needed — your plan lines up with Notion."

### Canvas Dashboard (Phase 1)

Immediately after presenting Phase 1 text, push a visual dashboard to Canvas **Slot 1** using the canvas skill design standards. This canvas should include:

1. **Your Focus Today — THE FIRST THING** — the founder's daily.md priorities for today, prominently displayed at the very top with project badges. This grounds the entire briefing in what the founder actually wrote as their plan.
2. **Decisions Needed** — amber gradient border, pulsing indicator, numbered decision cards. Each decision MUST be granular enough to act on:
   - **Expandable details** — use `<details><summary>` HTML elements so the founder can click to see the full list (e.g., "7 overdue tasks" expands to show all 7 with project names)
   - Every decision must contain ALL the information the founder needs to make the call — no vague summaries that require them to go look things up
   - If a decision involves multiple items (overdue tasks, unmatched tasks, etc.), list every single one inside the expandable section
   - Footer CTA: "Reply with numbers: 1 yes, 2 skip, 3 create it..."
3. **Stats row** — 4 cards: Overdue (red), Today (amber), Meetings (blue), Claude Queue (green)
4. **Day Timeline** — vertical timeline with time blocks (deep focus morning, midday, afternoon) and tasks slotted in with badges (CRITICAL red, Founder purple, Quick Win green)
5. **Overdue section** — numbered list with project names
6. **Claude's Queue** — green-bordered cards

The canvas renders from the FIRST run so the founder can see everything visually while making decisions.

Share the public URL: `{CANVAS_URL}/canvas/canvas-1.html`

### Confirm

After canvas + text: **"Canvas is live at [URL]. Answer the decisions above and I'll replan the day."**

**STOP HERE. Wait for the founder to respond.**

Apply the founder's decisions and note any changes for Phase 2.

---

## Phase 2 — Full Day Plan

Only run after the founder confirms. Build the briefing around the confirmed priorities.

### Today's Plan

Present the confirmed priorities as the backbone, then layer in other tasks organized by time blocks (matching the founder's daily rhythm from daily.md, e.g. deep focus mornings, lighter afternoons):

**Deep Focus (morning)**
- Priority 1 from daily.md
- Priority 2 from daily.md

**Afternoon**
- Priority 3 from daily.md
- Quick wins from Notion that fit

### Overdue (Needs Attention)
Numbered list of overdue tasks not already in today's plan:
1. Task name — **PROJECT NAME** (Due: date)

### Today's Meetings
| Time | Meeting | Source | With |
|------|---------|--------|------|
[Calendar events — Notion, Google Calendar, TidyCal]

### Claude's Queue
[Tasks where ASSIGNEE = CLAUDE across all projects]
- Show project name, task name, status, deadline
- Offer: "Want me to start working on these while you focus?"

### Quick Wins (< 30 min)
[Tasks with TIME estimates under 30 minutes, not already in the plan]

### Recommendations
- Suggested order based on confirmed priorities
- Blockers to address
- What Claude can work on in parallel

### Refresh Canvas (Phase 2)

Update the Canvas Slot 1 dashboard to reflect the confirmed plan:
- Remove the Decisions Needed hero (decisions are resolved)
- Replace with a **"Confirmed Plan"** header showing the finalized priorities
- Update the timeline to reflect any changes the founder made
- Keep stats, overdue, and Claude's queue sections

Share the updated URL: `{CANVAS_URL}/canvas/canvas-1.html`

## Task Display Rules
- **Always use a numbered list** for tasks (not tables) — lets the founder quickly say "move 1-3 to Thursday" etc.
- **Always show the project name** next to each task in bold. If no project, show *No project*.
- Group by section but keep numbering continuous.

## Notes
- `daily.md` is the source of truth — it overrides Notion priorities when there's a conflict
- Highlight CRITICAL importance items
- Flag meetings starting within 2 hours
- Note any scheduling conflicts
- For endpoint details, see `.claude/skills/notion/search-and-calendar.md`
- For task operations, see `.claude/skills/notion/tasks.md`

## Agent Delegation

> **When running as the main orchestrator, delegate the following to sub-agents instead of executing directly.**

### Data Fetching (Phase 1): Delegate to notion-ops
- Send: "Fetch today's overview, Claude's assigned tasks, overdue tasks, and today's calendar. Return raw data for a morning briefing."
- Receive: Structured data (overdue tasks with projects, today's tasks, meetings, Claude's queue, quick wins)

### File Reading (Phase 1): Main thread
- Read `business-operations/focus/daily.md` and `weekly.md` directly (fast, no delegation needed)

### Gap Analysis & Presentation: Main thread
- Compare daily.md priorities against Notion data
- Format Phase 1 output and wait for confirmation
- After confirmation, format Phase 2 full briefing
