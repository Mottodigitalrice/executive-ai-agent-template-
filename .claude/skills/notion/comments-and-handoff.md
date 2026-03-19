# Comments & Handoff Protocol

Comment create/retrieve and the task handoff workflow.

## Create Comment

```
Tool: mcp__notion__API-create-a-comment
parent: {"page_id": "TASK_ID"}
rich_text: [{"text": {"content": "[Claude] Done — summary of work. Your turn."}}]
```

## Retrieve Comments

```
Tool: mcp__notion__API-retrieve-a-comment
block_id: "TASK_ID"
```

**Always read comments before acting on a task** — the founder may have left feedback there.

---

## Handoff Protocol

Follow `.claude/rules/handoff-protocol.md` exactly. Quick reference:

### Pick Up a Task

Set Status = IN PROGRESS (ASSIGNEE already = CLAUDE):
```bash
curl -s -X PATCH "{API_URL}/tasks/TASK_ID/status" \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{"status": "IN PROGRESS"}'
```

### Deliver

Write into the Deliverable toggle — see `pages-and-blocks.md > Deliverable Protocol`.

### Comment

Leave a Notion comment summarizing what was done:
```
Tool: mcp__notion__API-create-a-comment
parent: {"page_id": "TASK_ID"}
rich_text: [{"text": {"content": "[Claude] Done — summary. Your turn."}}]
```

### Hand Back

Set ASSIGNEE = {FOUNDER_NAME}, Status = WAITING:
```bash
curl -s -X PATCH "{API_URL}/page/TASK_ID" \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{"ASSIGNEE": {"select": {"name": "{FOUNDER_NAME}"}}, "Status": {"status": {"name": "WAITING"}}}'
```

### Report in Chat

Brief summary of what was delivered.

### NEVER Mark COMPLETED

Only the founder can close tasks. Even "looks good" doesn't mean mark done — only explicit "mark it done" / "complete it" / "mark X completed".

---

## Full Handoff Sequence (Every Time)

1. Write deliverable into Deliverable toggle (`pages-and-blocks.md`)
2. Leave Notion comment summarizing work (this file)
3. Set ASSIGNEE={FOUNDER_NAME}, Status=WAITING (this file)
4. Report in chat
5. Do NOT ask "want me to update?" — just do it immediately

---

## Ball Comes Back (Round 2+)

When the founder says "ball's back", "your turn", or similar:

1. **Re-read the task page** fresh from Notion:
   ```bash
   curl -s -H "X-API-Key: $API_KEY" "{API_URL}/page/TASK_ID"
   ```
2. **Read Notion comments** — the founder's feedback is there:
   ```
   Tool: mcp__notion__API-retrieve-a-comment
   block_id: "TASK_ID"
   ```
3. **Do the work** based on feedback
4. **Update the Deliverable toggle** with revised output
5. **Leave a Notion comment** summarizing what changed
6. **Hand back** (ASSIGNEE={FOUNDER_NAME}, Status=WAITING)
