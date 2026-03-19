# Notion Database Schema

> This file is populated during Setup Mode (`/setup-mode`, Phase 2). It maps your Notion workspace so agents can read and write correctly.

## Database IDs

| Database | ID | Notes |
|----------|-----|-------|
| Tasks | `{DB_ID_TASKS}` | Main task tracker |
| Projects | `{DB_ID_PROJECTS}` | Project portfolio |
| CRM | `{DB_ID_CRM}` | Client/contact management |
| Resources | `{DB_ID_RESOURCES}` | Documents and deliverables |
| Calendar | `{DB_ID_CALENDAR}` | Meetings and events |

## Property Formats

```json
Status:    {"Status": {"status": {"name": "IN PROGRESS"}}}
Select:    {"ASSIGNEE": {"select": {"name": "CLAUDE"}}}
Date:      {"Deadline": {"date": {"start": "2026-02-28"}}}
DateTime:  {"Scheduled": {"date": {"start": "2026-02-28T09:00:00+09:00", "end": "2026-02-28T10:00:00+09:00"}}}
Title:     {"Name": {"title": [{"text": {"content": "Task name"}}]}}
Relation:  {"Project": {"relation": [{"id": "page-id"}]}}
Rich Text: {"Notes": {"rich_text": [{"text": {"content": "Text"}}]}}
Checkbox:  {"Next Task": {"checkbox": true}}
```

## Task Statuses
INBOX | UPCOMING | IN PROGRESS | WAITING | COMPLETED

## Assignee Options
{FOUNDER_NAME} (default) | CLAUDE

## Relationship Map

```
Projects → Tasks (one-to-many)
Projects → CRM (many-to-many)
Projects → Resources (one-to-many)
Tasks → Tasks (Blocked by / Blocking)
CRM → Projects, Resources, Calendar
```

## Method Priority

1. **Your API** (`{API_URL}/tasks/*`, `/projects/*`, etc.) — Always try first
2. **Notion Proxy** (`{API_URL}/proxy/notion/v1/*`) — Raw Notion API passthrough
3. **Direct Notion API** — NEVER. All calls go through proxy.
