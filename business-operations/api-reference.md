# API Reference

> Full endpoint reference for your API. Updated during Setup Mode.

## Base URL
`{API_URL}`

## Authentication
- **Preferred:** `X-Session-Token: $SESSION_TOKEN`
- **Fallback:** `X-API-Key: $API_KEY`

## Endpoints

### Tasks
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks/today` | Today's tasks |
| GET | `/tasks/overdue` | Overdue tasks |
| GET | `/tasks/assigned/claude` | Claude-assigned tasks |
| POST | `/tasks` | Create task |
| PATCH | `/tasks/:id/status` | Update task status |

### Projects
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/projects/active` | Active projects |

### Calendar
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/calendar/today` | Today's calendar |
| GET | `/calendar/week` | This week's calendar |

### Proxy
| Method | Endpoint | Description |
|--------|----------|-------------|
| * | `/proxy/notion/v1/*` | Notion API passthrough |
| * | `/proxy/ssh/exec` | VPS SSH commands |
