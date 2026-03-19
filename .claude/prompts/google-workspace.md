# Google Workspace System Prompt

## Google Calendar - ACTIVE

**Status:** Configured via OAuth2 with refresh token

### How It Works

Google Calendar is integrated into the API. Calendar endpoints now return **merged data** from both Notion Calendar and Google Calendar, sorted chronologically.

### Environment Variables

```
GOOGLE_CLIENT_ID=<OAuth2 client ID>
GOOGLE_CLIENT_SECRET=<OAuth2 client secret>
GOOGLE_REFRESH_TOKEN=<OAuth2 refresh token>
```

### API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /calendar/today` | Merged Notion + Google events for today |
| `GET /calendar/week` | Merged Notion + Google events this week |
| `GET /calendar/by-project/:id` | Notion project meetings only |
| `GET /calendar/google/today` | Google Calendar events today only |
| `GET /calendar/google/week` | Google Calendar events this week only |
| `GET /calendar/google/range?start=YYYY-MM-DD&end=YYYY-MM-DD` | Google events in date range |
| `GET /calendar/google/calendars` | List available Google calendars |
| `GET /calendar/google/status` | Check if Google Calendar is configured |
| `GET /calendar/busy?start=YYYY-MM-DD&end=YYYY-MM-DD` | Busy periods from blocking calendars (Meetings + MEETING BLOCK OFF) |
| `GET /calendar/availability?start=YYYY-MM-DD&end=YYYY-MM-DD` | Available time slots (subtracts busy + scheduled tasks from working hours) |
| `PATCH /tasks/:id/schedule` | Set scheduled datetime on a task `{start, end?}` |
| `DELETE /tasks/:id/schedule` | Clear the scheduled datetime from a task |

### Response Format

**Merged endpoints** (`/calendar/today`, `/calendar/week`) return:
```json
{
  "count": 5,
  "meetings": [
    {
      "id": "...",
      "description": "Team standup",
      "date": "2026-02-09T09:00:00",
      "type": "Internal meeting",
      "source": "notion"
    },
    {
      "id": "...",
      "summary": "Client call",
      "start": "2026-02-09T10:00:00+09:00",
      "end": "2026-02-09T11:00:00+09:00",
      "allDay": false,
      "location": null,
      "meetLink": "https://meet.google.com/...",
      "attendees": [{"email": "...", "name": "...", "response": "accepted"}],
      "source": "google"
    }
  ],
  "sources": { "notion": 1, "google": 4 }
}
```

### Google Event Fields

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Google event ID |
| `summary` | string | Event title |
| `description` | string | Event description |
| `start` | string | ISO datetime or date |
| `end` | string | ISO datetime or date |
| `allDay` | boolean | Whether it's an all-day event |
| `location` | string | Event location |
| `meetLink` | string | Google Meet link |
| `htmlLink` | string | Link to event in Google Calendar |
| `attendees` | array | List of attendees with email, name, response |
| `organizer` | object | Organizer email, name, self flag |
| `source` | string | Always `"google"` |

### Distinguishing Sources

Events from different sources have different field names:
- **Notion**: `description` (title), `date`, `type`
- **Google**: `summary` (title), `start`/`end`, `attendees`, `meetLink`

Both have a `source` field (`"notion"` or `"google"`) for easy filtering.

### Availability & Scheduling

**Blocking Calendars** (busy = unavailable):
- Meetings: `iab7f74gblmrenesm5cd202bj0@group.calendar.google.com`
- MEETING BLOCK OFF: `e96a8a2a26511849a94ff837f6bc277968794bbaba1fab189616dcbb80b49970@group.calendar.google.com`

**Working Hours (JST):**
- Mon-Thu: 7:00 - 17:00
- Friday: 7:00 - 14:00
- Sat-Sun: OFF

**Primary calendar does NOT block availability.** Scheduled Notion tasks also count as busy time.

**Availability Response Format:**
```json
{
  "days": [
    {
      "date": "2026-02-10",
      "dayOfWeek": "Tue",
      "slots": [{"start": "2026-02-10T07:00:00+09:00", "end": "2026-02-10T09:00:00+09:00", "hours": 2}],
      "totalHours": 8
    }
  ],
  "totalAvailableHours": 40,
  "timezone": "Asia/Tokyo"
}
```

### Setup Script

To authorize Google Calendar access:
```bash
node api/google-auth.js <CLIENT_ID> <CLIENT_SECRET>
```
This generates a refresh token to add to `.env`.

---

## Gmail (via gws CLI)

**Status:** Available via `gws` CLI (requires `gws auth login` with Gmail scopes)

### Common Commands

```bash
# List recent messages
gws gmail users.messages list --params '{"userId": "me", "maxResults": 10}'

# List with query (same syntax as Gmail search)
gws gmail users.messages list --params '{"userId": "me", "q": "from:client@example.com is:unread"}'

# Get a specific message
gws gmail users.messages get --params '{"userId": "me", "id": "<messageId>", "format": "full"}'

# Send an email (raw RFC 2822 base64url-encoded)
gws gmail users.messages send --params '{"userId": "me"}' --json '{"raw": "<base64url-encoded-message>"}'

# List labels
gws gmail users.labels list --params '{"userId": "me"}'

# Search drafts
gws gmail users.drafts list --params '{"userId": "me"}'
```

### Schema Discovery

```bash
# See all available Gmail methods
gws gmail --help

# See parameters for a specific method
gws schema gmail.users.messages.list
```

### Notes

- All responses are structured JSON
- Use `--format table` for human-readable output
- Gmail search operators work in the `q` parameter (same as Gmail web search)
- For sending emails, the `raw` field must be base64url-encoded RFC 2822 format

---

## Google Drive (via gws CLI)

**Status:** Available via `gws` CLI (requires `gws auth login` with Drive scopes)

### Common Commands

```bash
# List files (recent)
gws drive files list --params '{"pageSize": 10, "fields": "files(id,name,mimeType,webViewLink,modifiedTime)"}'

# Search files by name
gws drive files list --params '{"q": "name contains '\''quarterly report'\''", "fields": "files(id,name,mimeType,webViewLink)"}'

# Search by MIME type (e.g., spreadsheets only)
gws drive files list --params '{"q": "mimeType='\''application/vnd.google-apps.spreadsheet'\''", "fields": "files(id,name,webViewLink)"}'

# Get file metadata
gws drive files get --params '{"fileId": "<fileId>", "fields": "id,name,mimeType,webViewLink,size,modifiedTime"}'

# List files in a specific folder
gws drive files list --params '{"q": "'\''<folderId>'\'' in parents", "fields": "files(id,name,mimeType)"}'

# Export Google Doc as PDF
gws drive files export --params '{"fileId": "<fileId>", "mimeType": "application/pdf"}' > output.pdf
```

### Notes

- Drive search uses the [Google Drive query syntax](https://developers.google.com/drive/api/guides/search-files)
- Use `--page-all` for paginated results (returns NDJSON)
- File exports work for Google Docs/Sheets/Slides → PDF, DOCX, XLSX, etc.

---

## Google Docs (via gws CLI)

**Status:** Available via `gws` CLI (requires `gws auth login` with Docs scopes)

### Common Commands

```bash
# Get document content
gws docs documents get --params '{"documentId": "<documentId>"}'

# Get specific fields only
gws docs documents get --params '{"documentId": "<documentId>"}' --fields 'title,body'

# Create a new document
gws docs documents create --json '{"title": "New Document"}'
```

### Notes

- Google Docs API returns structured JSON representation of document content
- For simple text extraction, the body content is nested in `body.content[].paragraph.elements[].textRun.content`
- Creating/updating document content uses batch update requests — complex formatting requires multiple operations

---

## Google Sheets (via gws CLI)

**Status:** Available via `gws` CLI (requires `gws auth login` with Sheets scopes)

### Common Commands

```bash
# Get spreadsheet metadata
gws sheets spreadsheets get --params '{"spreadsheetId": "<spreadsheetId>"}'

# Read a range of cells
gws sheets spreadsheets.values get --params '{"spreadsheetId": "<spreadsheetId>", "range": "Sheet1!A1:Z100"}'

# Read multiple ranges at once
gws sheets spreadsheets.values batchGet --params '{"spreadsheetId": "<spreadsheetId>", "ranges": ["Sheet1!A:A", "Sheet1!C:C"]}'

# Write values to a range
gws sheets spreadsheets.values update --params '{"spreadsheetId": "<spreadsheetId>", "range": "Sheet1!A1", "valueInputOption": "USER_ENTERED"}' --json '{"values": [["Header1", "Header2"], ["Value1", "Value2"]]}'

# Append rows to a sheet
gws sheets spreadsheets.values append --params '{"spreadsheetId": "<spreadsheetId>", "range": "Sheet1!A:B", "valueInputOption": "USER_ENTERED"}' --json '{"values": [["New Row Col A", "New Row Col B"]]}'

# Create a new spreadsheet
gws sheets spreadsheets create --json '{"properties": {"title": "New Spreadsheet"}}'
```

### Notes

- `valueInputOption`: `USER_ENTERED` (parses formulas/dates) vs `RAW` (literal strings)
- Range notation: `Sheet1!A1:Z100`, `Sheet1!A:A` (full column), `Sheet1` (entire sheet)
- Append finds the last row with data and adds below it

---

## gws CLI — Global Reference

### Installation

```bash
npm install -g @googleworkspace/cli
```

### Authentication

```bash
gws auth setup    # One-time: configure OAuth app
gws auth login    # Interactive: grant scopes (Gmail, Drive, Sheets, Docs, Calendar)
gws auth status   # Check current auth state
```

### Environment Variables

```
GOOGLE_WORKSPACE_CLI_CONFIG_DIR=/opt/executive-assistant/.gws   # Config directory
GOOGLE_WORKSPACE_CLI_TOKEN=<token>                               # Direct token injection
GOOGLE_WORKSPACE_CLI_CREDENTIALS_FILE=<path>                     # Credentials file path
```

### Multi-Tenant (AIOS Clients)

For acting on behalf of client workspaces, set per-client config:
```bash
GOOGLE_WORKSPACE_CLI_CONFIG_DIR=/opt/.gws/clients/<client-slug> gws gmail ...
```

### Useful Flags

| Flag | Description |
|------|-------------|
| `--format json\|table\|yaml\|csv` | Output format (default: json) |
| `--page-all` | Paginate through all results (NDJSON output) |
| `--page-limit N` | Cap pagination at N pages |
| `--dry-run` | Show request without executing |
| `--fields '<field-mask>'` | Limit response fields |

### Schema Discovery

```bash
gws schema <service>.<resource>.<method>   # e.g., gws schema gmail.users.messages.list
gws <service> --help                        # List all resources/methods for a service
```

### Pre-v1.0 Notice

`gws` is currently v0.9.x and "not an officially supported Google product." Version-pin in production. Breaking changes possible before v1.0.
