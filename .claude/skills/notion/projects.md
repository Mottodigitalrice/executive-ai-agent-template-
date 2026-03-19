# Project Operations

Project CRUD, fetching, and the Deep Dive Protocol.

## Create Project

```bash
curl -s -X POST {API_URL}/projects \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{"name": "Project name", "status": "PLANNING"}'
```

## Fetch Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /projects/active` | All non-completed/archived |
| `GET /projects/in-progress` | Status = IN PROGRESS |
| `GET /projects/stuck` | Status = STUCK or WAITING |
| `GET /search/projects?q=NAME` | Search by name |
| `GET /tasks/by-project/:id` | All tasks for a project |
| `GET /resources/by-project/:id` | All resources for a project |
| `GET /calendar/by-project/:id` | All meetings for a project |

## Deep Dive Protocol

Collect full context for a project. Requires a PROJECT_ID (search first if you only have a name).

1. **Search** (if needed):
   ```bash
   curl -s -H "X-API-Key: $API_KEY" "{API_URL}/search/projects?q=PROJECT_NAME"
   ```

2. **Project page:**
   ```bash
   curl -s -H "X-API-Key: $API_KEY" "{API_URL}/page/PROJECT_ID"
   ```

3. **All tasks:**
   ```bash
   curl -s -H "X-API-Key: $API_KEY" "{API_URL}/tasks/by-project/PROJECT_ID"
   ```

4. **Resources:**
   ```bash
   curl -s -H "X-API-Key: $API_KEY" "{API_URL}/resources/by-project/PROJECT_ID"
   ```
   Read each resource page for full content when doing a full-context dive.

5. **Meetings:**
   ```bash
   curl -s -H "X-API-Key: $API_KEY" "{API_URL}/calendar/by-project/PROJECT_ID"
   ```

## Project Property Schema

### Status Options

| Status | Group | Active? |
|--------|-------|---------|
| INBOX | To-do | YES |
| IDEA | To-do | YES |
| PLANNING | To-do | YES |
| ONGOING | In progress | YES |
| IN PROGRESS | In progress | YES |
| WAITING | In progress | YES |
| STUCK | In progress | YES |
| COMPLETED | Complete | NO |
| ARCHIVE | Complete | NO |

### PJ TYPE Options

| PJ TYPE | Description |
|---------|-------------|
| `Clients` | Paying client work |
| `Management` | Business ops, compliance, internal tooling |
| `Potential Clients` | Targeting a specific prospect |
| `New Business` | General growth — products, outreach, pipeline |
| `Marketing and Sales` | Brand building, content, networking, sales activity |
| `Skill Up` | Learning & development |

**Filtering by PJ TYPE:**

When the founder asks for projects by category (e.g. "show me client projects", "new business overview"), filter active projects by PJ TYPE:

```bash
# All active projects already returned by /projects/active — filter client-side by PJ TYPE
curl -s -H "X-API-Key: $API_KEY" "{API_URL}/projects/active"
# Then filter results where properties.PJ TYPE.select.name == "Clients" (or other type)
```

To update a project's PJ TYPE:
```bash
curl -s -X PATCH "{API_URL}/page/PROJECT_ID" \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{"properties": {"PJ TYPE": {"select": {"name": "Clients"}}}}'
```

