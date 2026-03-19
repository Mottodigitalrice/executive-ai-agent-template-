---
name: notion
description: Canonical Notion operations library — routing, method rules, database IDs, property formats
---

# Notion Operations Library

Single source of truth for all Notion operations. When any skill needs to read, write, or update Notion data, reference the appropriate sub-file.

## Routing Table

| Need to... | Read this file |
|------------|---------------|
| Create, update, fetch, or schedule **tasks** | `tasks.md` |
| Create, fetch, or deep-dive **projects** | `projects.md` |
| Create or append **resources** (two-step!) | `resources.md` |
| Read/update **pages**, manipulate **blocks**, write **deliverables** | `pages-and-blocks.md` |
| Create/read **comments**, run **handoff protocol** | `comments-and-handoff.md` |
| **Search**, **calendar**, **availability**, **TidyCal**, **CRM** | `search-and-calendar.md` |
| Analyze **task dependencies** before execution | `.claude/skills/_shared/protocols.md` (Dependency Analysis Protocol) |

## Method Priority

1. **API** (`{API_URL}`) — Always try first. Works from any environment.
2. **MCP tools** (`mcp__notion__*`) — Fallback for block operations and comments (no API endpoint).
3. **Direct Notion API** (`api.notion.com`) — Only for known MCP bugs (documented in `pages-and-blocks.md`).

**NEVER use `mcp__claude_ai_Notion__*` tools.** They are unauthorized ghost tools from a different MCP server.

## Auth Pattern

Every API call:
```bash
curl -s -H "X-API-Key: $API_KEY" "{API_URL}/ENDPOINT"
```

Write operations add:
```bash
curl -s -X POST/PATCH "{API_URL}/ENDPOINT" \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{ ... }'
```

## Database IDs

| Database | ID |
|----------|-----|
| Tasks | `{DB_ID_TASKS}` |
| Projects | `{DB_ID_PROJECTS}` |

> **Configure during Setup Mode:** Add your Notion database IDs here. Remove or add rows as needed for your workspace.

## Property Format Reference

When updating page properties via `PATCH /page/:id` or MCP `mcp__notion__API-patch-page`:

| Type | JSON Format | Example |
|------|-------------|---------|
| **status** | `{"Status": {"status": {"name": "VALUE"}}}` | `"IN PROGRESS"`, `"COMPLETED"` |
| **select** | `{"Field": {"select": {"name": "VALUE"}}}` | `"{FOUNDER_NAME}"`, `"CLAUDE"`, `"Clients"` (PJ TYPE) |
| **date** | `{"Field": {"date": {"start": "YYYY-MM-DD"}}}` | `"2026-02-15"` |
| **datetime** | `{"Field": {"date": {"start": "YYYY-MM-DDTHH:MM:SS+09:00", "end": "..."}}}` | ISO 8601 with timezone |
| **title** | `{"Name": {"title": [{"text": {"content": "VALUE"}}]}}` | Task/project name |
| **relation** | `{"Field": {"relation": [{"id": "UUID"}]}}` | Link to another page |
| **rich_text** | `{"Field": {"rich_text": [{"text": {"content": "VALUE"}}]}}` | Free text field |
| **url** | `{"Field": {"url": "https://..."}}` | URL field |
| **multi_select** | `{"Field": {"multi_select": [{"name": "A"}, {"name": "B"}]}}` | Tags |
| **number** | `{"Field": {"number": 42}}` | Numeric value |
| **checkbox** | `{"Field": {"checkbox": true}}` | `"Next Task"` |

## MCP Tool Names (Authorized)

Only use tools from the `notion` MCP server (prefix: `mcp__notion__`):

| Tool | Use For |
|------|---------|
| `mcp__notion__API-patch-page` | Update page properties (fallback) |
| `mcp__notion__API-post-page` | Create new pages (fallback) |
| `mcp__notion__API-get-block-children` | Read block content |
| `mcp__notion__API-patch-block-children` | Append blocks to a page/toggle |
| `mcp__notion__API-retrieve-a-block` | Read a single block |
| `mcp__notion__API-update-a-block` | Update a block |
| `mcp__notion__API-delete-a-block` | Delete a block |
| `mcp__notion__API-post-search` | Search pages (fallback) |
| `mcp__notion__API-create-a-comment` | Create a comment on a page |
| `mcp__notion__API-retrieve-a-comment` | Retrieve comments on a page |
