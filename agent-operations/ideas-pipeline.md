# Ideas Pipeline

Central system for capturing, researching, evaluating, and routing ideas and possibilities. This is **separate from the [[Notion]] task inbox** — the task-triage system handles tasks; this handles raw thoughts and "what if" items that aren't tasks yet.

---

## Flow

```
CAPTURE → RESEARCH → EVALUATE → ROUTE
```

All stages happen centrally in `ideas/` at the repo root. Each idea is a single markdown file.

### Routing Destinations
1. **Project task** — fits an existing project → create in `tasks/active.md` + [[Notion]] task. Or big enough → scaffold new project.
2. **Ideas archive** — stays in `ideas/` with WATCHING status. A living watchlist to revisit.

---

## Capture — Two Input Methods

### 1. In-Chat Capture
The founder says "add this to ideas" (or similar) during a conversation.

**Action:** Immediately create `ideas/[kebab-case-name].md` using `_template.md`. Fill in what's known — at minimum: date, source, raw idea, and any related projects. Set status to `INBOX`.

### 2. Notion Ideas Page
**Page ID:** `{NOTION_DB_ID}`

The founder dumps raw thoughts on this dedicated [[Notion]] page throughout the day/week via mobile or desktop. This is a scratch pad — not the task inbox.

**Triggered by:** The founder says "process my ideas inbox" or "process ideas."

**Process:**
1. Fetch page content: `GET /proxy/notion/v1/blocks/{NOTION_DB_ID}/children`
2. Parse each block/item as a raw idea or thought
3. Walk through each item with the founder — ask clarifying questions to understand context, intent, and urgency
4. For each item, determine what it is:
   - **Idea** → create `ideas/[name].md`, continue through pipeline
   - **Actually a task** → create directly in [[Notion]] task DB via existing task-creation flow (not this pipeline)
   - **Already handled / irrelevant** → skip
5. Research items that need it (spawn researcher agent)
6. Evaluate against current projects and priorities
7. Route: project task OR WATCHING
8. Clear processed items from the Notion page (so it's ready for the next batch)

---

## Statuses

| Status | Meaning |
|--------|---------|
| `INBOX` | Just captured, no research yet |
| `RESEARCHED` | Dug into it, findings attached |
| `WATCHING` | Good but not now — revisit later |
| `ARCHIVED` | Evaluated and passed on — kept for reference |

Ideas that get routed to a project task or context are simply moved out of `ideas/` — no separate status needed.

---

## File Structure

```
ideas/
├── _template.md              ← standard template for new ideas
├── inbox/                    ← just captured, no research yet
├── researched/               ← findings attached, ready for evaluation
├── watching/                 ← good but not now — revisit later
└── archived/                 ← passed on, kept for reference
```

Ideas move between subfolders as they progress. When routed to a project task or context, the file is removed from `ideas/` entirely.

### Naming Convention
- Kebab-case, descriptive: `cli-anything.md`, `auto-youtube-scanner.md`
- No date prefix — the date is inside the file metadata
- Keep names short but recognizable

### Template Sections
Every idea file has:
- **Metadata:** Date, Source, Status, Related Projects
- **Raw Idea:** 1-2 sentence description
- **Research:** Findings (filled during research phase)
- **Evaluation:** Fit assessment, effort, timing
- **Decision:** Route + reasoning

---

## When to Process

**On-demand only.** The founder triggers processing explicitly:
- "Process my ideas inbox" — pull from Notion ideas page
- "Add this to ideas" — in-chat capture
- "Research that idea" — dig into a specific idea
- "What's in our ideas backlog?" — review WATCHING items

Not automatic. Not part of weekly planning (unless the founder adds it later).

---

## Relationship to Existing Systems

| System | Handles | Trigger |
|--------|---------|---------|
| **Task Inbox** (Notion, `task-triage` skill) | Tasks needing triage (deadline, project assignment) | "Triage my inbox" |
| **Ideas Pipeline** (local `ideas/`, this protocol) | Raw thoughts, possibilities, "what if" items | "Process my ideas inbox" / "Add to ideas" |
| **Project Tasks** (`projects/{slug}/tasks/active.md`) | Actionable work within a project | Project work sessions |

Ideas flow **into** project tasks when routed. They never replace or bypass the task inbox.
