# Search, Calendar & CRM

Search endpoints, calendar, availability, TidyCal, and CRM endpoints.

## Search Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /search?q=KEYWORD` | Search across all databases |
| `GET /search/tasks?q=KEYWORD` | Search tasks only |
| `GET /search/projects?q=KEYWORD` | Search projects only |
| `GET /search/crm?q=KEYWORD` | Search CRM only |

```bash
curl -s -H "X-API-Key: $API_KEY" "{API_URL}/search?q=keyword"
```

## Calendar Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /calendar/today` | Today's meetings |
| `GET /calendar/week` | This week's meetings |
| `GET /calendar/by-project/:id` | Meetings for a project |

```bash
curl -s -H "X-API-Key: $API_KEY" "{API_URL}/calendar/today"
```

## Availability

```bash
curl -s -H "X-API-Key: $API_KEY" "{API_URL}/calendar/availability?start=YYYY-MM-DD&end=YYYY-MM-DD"
```

Returns free time slots within working hours. Accounts for Google Calendar events, Notion scheduled tasks, and TidyCal bookings.

## Busy Times

```bash
curl -s -H "X-API-Key: $API_KEY" "{API_URL}/calendar/busy?start=YYYY-MM-DD&end=YYYY-MM-DD"
```

Returns all busy periods (meetings, blocked time, TidyCal bookings).

## Overview Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /overview/today` | Overdue + today's tasks + meetings |
| `GET /overview/week` | Weekly tasks + meetings + project status |

```bash
curl -s -H "X-API-Key: $API_KEY" "{API_URL}/overview/today"
```

## TidyCal Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /tidycal/status` | TidyCal integration status |
| `GET /tidycal/me` | Account info |
| `GET /tidycal/bookings/upcoming` | Upcoming bookings (next 30 days) |
| `GET /tidycal/booking-types` | All booking types (scheduling links) |
| `GET /tidycal/booking-types/:id/timeslots?date=YYYY-MM-DD&timezone=Asia/Tokyo` | Available slots for a type |
| `GET /tidycal/bookings?starts_at=YYYY-MM-DD&ends_at=YYYY-MM-DD` | Bookings in date range |
| `GET /tidycal/contacts` | TidyCal contacts |
| `PATCH /tidycal/bookings/:id/cancel` | Cancel a booking |

```bash
curl -s -H "X-API-Key: $API_KEY" "{API_URL}/tidycal/bookings/upcoming"
```

TidyCal bookings are automatically merged into `/calendar/today`, `/calendar/week`, and `/overview/*` endpoints (tagged `source: 'tidycal'`).

## CRM Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /crm/clients` | Active clients (Status = CLIENT) |
| `GET /crm/pipeline` | Active sales prospects |

```bash
curl -s -H "X-API-Key: $API_KEY" "{API_URL}/crm/clients"
```
