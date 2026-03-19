---
name: ideas-inbox
description: Process the Notion ideas inbox — parse raw thoughts, triage with the founder, route to ideas files or tasks, then clear the page. Use when user says 'process my ideas inbox', 'process ideas', 'check my ideas page', or 'ideas inbox'.
---

# Ideas Inbox Processor

Process raw thoughts from the Notion ideas inbox page, triage each item with the founder, and route them appropriately.

## Triggers

- "Process my ideas inbox" / "Process ideas" / "Check my ideas page"
- "Ideas inbox"

## Protocol

Full pipeline rules: `operating-rules/ideas-pipeline.md`
Task creation rules: `operating-rules/task-management.md`

## Steps

### 1. Fetch Inbox Content

```bash
curl -s "https://{API_URL}/proxy/notion/v1/blocks/{IDEAS_INBOX_PAGE_ID}/children" \
  -H "X-Session-Token: $SESSION_TOKEN" \
  -H "Content-Type: application/json"
```

Parse all block types (paragraphs, lists, headings, to-dos, etc.) into readable text. Group related blocks into logical items — consecutive paragraphs about the same topic form one idea.

### 2. Present Items to the Founder — Two-Path Triage

Show each distinct idea/thought with context. For each item, determine which path it takes:

#### Path A: Idea → Ideas Funnel
Raw thoughts, "what if" items, possibilities that aren't actionable tasks yet.
- Create file in `ideas/inbox/[kebab-case].md` using `ideas/_template.md`
- Status starts as `INBOX`
- Optionally spawn researcher agent → move to `ideas/researched/` when done
- The founder decides later → `ideas/watching/`, `ideas/archived/`, or route out to a project task (file removed from `ideas/`)

#### Path B: Task → Notion Task DB
Actionable work items that belong in the task system.
- Create via `POST /tasks` (delegate to notion-ops agent)
- **Mandatory fields:** Project relation + Deadline (per `operating-rules/task-management.md`)
- If project or deadline isn't obvious from context, ask the founder before creating

#### Path C: Skip
Already handled or irrelevant → discard.

### 3. Execute Routing

**For ideas (Path A):**
1. Create file in `ideas/inbox/` using `ideas/_template.md`
2. If research needed → spawn researcher agent → move file to `ideas/researched/`
3. If The founder decides immediately → move to `ideas/watching/` or route out

**For tasks (Path B):**
1. Delegate to notion-ops to create Notion task
2. Must include: title, project relation, deadline, assignee, body content
3. Follow all rules in `operating-rules/task-management.md`

### 4. Clear the Inbox Page — CRITICAL

Delete **ALL blocks** from the page **except** the callout header block (`{IDEAS_CALLOUT_BLOCK_ID}`).

**Important:** The Notion API returns blocks in mixed types. You must delete ALL of them — paragraphs, dividers, empty paragraphs, headings, lists, etc. Do not filter by text content or block type.

**Procedure:**
1. Fetch all children of the page
2. Filter to `archived == false` blocks only
3. Exclude the callout block ID `{IDEAS_CALLOUT_BLOCK_ID}`
4. Delete every remaining block via `DELETE /proxy/notion/v1/blocks/:id`
5. **Verify** — fetch children again and confirm only the callout remains
6. If stragglers remain (Notion can lag), delete those too
7. Blocks returning 400 "archived" errors are already deleted — safe to ignore

```bash
# Example clearing logic
TOKEN=$(cat /tmp/session_token)
KEEP_ID="{IDEAS_CALLOUT_BLOCK_ID}"

# Get all non-archived block IDs except the callout
BLOCK_IDS=$(curl -s "https://{API_URL}/proxy/notion/v1/blocks/{IDEAS_INBOX_PAGE_ID}/children" \
  -H "X-Session-Token: $TOKEN" -H "Content-Type: application/json" \
  | jq -r "[.results[] | select(.archived == false) | select(.id != \"$KEEP_ID\") | .id] | .[]")

# Delete each block
for id in $BLOCK_IDS; do
  curl -s -o /dev/null -X DELETE "https://{API_URL}/proxy/notion/v1/blocks/$id" \
    -H "X-Session-Token: $TOKEN" -H "Content-Type: application/json"
done

# Verify clean
curl -s "https://{API_URL}/proxy/notion/v1/blocks/{IDEAS_INBOX_PAGE_ID}/children" \
  -H "X-Session-Token: $TOKEN" -H "Content-Type: application/json" \
  | jq '[.results[] | select(.archived == false) | {id, type}]'
```

### 5. Commit

Commit any new `ideas/**/*.md` files to the repo.

## Ideas Funnel Stages

```
ideas/
├── _template.md              ← standard template for new ideas
├── inbox/                    ← just captured, no research yet (INBOX)
├── researched/               ← findings attached, ready for evaluation (RESEARCHED)
├── watching/                 ← good but not now — revisit later (WATCHING)
└── archived/                 ← passed on, kept for reference (ARCHIVED)
```

Ideas move between subfolders as they progress through the funnel:
- `INBOX → RESEARCHED`: after researcher agent completes findings
- `RESEARCHED → WATCHING`: The founder says "not now, but keep an eye on it"
- `RESEARCHED → routed out`: The founder says "make this a project task" — file removed from `ideas/`
- `Any → ARCHIVED`: idea evaluated and passed on

## Agent Delegation

- **Notion reads/writes** → notion-ops agent
- **Research** → researcher agent (when the founder wants an idea researched)
- **Task creation** → notion-ops agent (with mandatory project + deadline)
- **Orchestration + triage conversation** → stays in main thread

## Key IDs

- **Ideas inbox page:** `{IDEAS_INBOX_PAGE_ID}`
- **Callout header block (KEEP):** `{IDEAS_CALLOUT_BLOCK_ID}`
- **Ideas template:** `ideas/_template.md`
