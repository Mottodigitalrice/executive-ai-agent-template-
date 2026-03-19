---
name: canvas
description: "Render data visually as an interactive HTML page on the self-hosted Canvas. Use when user says 'show me visually', 'visualize this', 'show me a visual view', 'canvas this', 'render this', 'make this visual', or any request to see data as a rich HTML dashboard/chart/view rather than plain text."
---

# Canvas — Visual HTML Renderer

Push rich HTML visualizations to the self-hosted Canvas. 5 rotating slots, authenticated write, public read.

> **Configure during Setup Mode:** Set `{CANVAS_URL}` to your canvas endpoint (e.g., `https://your-api.example.com`).

## When to Activate

Any time the founder wants to **see** something rather than read it:
- "show me this visually"
- "visualize my week / tasks / projects"
- "show me a visual view of..."
- "canvas this"
- "render this as a dashboard"
- "make this visual"
- Comparing data side-by-side
- Dashboards, timelines, calendars, org charts, status boards

## API Reference

**Base:** `{API_URL}`
**Auth:** `X-Session-Token: $SESSION_TOKEN`

| Method | Endpoint | Purpose |
|--------|----------|---------|
| `POST /canvas/` | Auto-pick best slot | `{ "html": "...", "title": "..." }` |
| `POST /canvas/:slot` | Write to specific slot (1-5) | `{ "html": "...", "title": "..." }` |
| `GET /canvas/slots` | List all slot metadata | Returns `{ slots: { 1: {...}, 2: null, ... } }` |
| `DELETE /canvas/:slot` | Clear a slot | |

**Public URLs (no auth):**
- `{CANVAS_URL}/canvas/canvas-{1-5}.html` — individual pages
- `{CANVAS_URL}/canvas/` — listing page

**Limits:** 2MB max per slot, 5 slots total. Oldest slot gets recycled when full.

## Build Process

1. **Gather data** — Fetch from API (`/overview/week`, `/tasks/today`, `/projects/active`, `/calendar/week`, etc.) or use data already in the conversation
2. **Build HTML** — Single self-contained HTML file. All CSS inline in `<style>`. No external dependencies.
3. **Push to canvas** — `POST /canvas/` (auto-slot) or `POST /canvas/:slot` (specific)
4. **Share the link** — Give the founder the public URL

## Design Standards

Every canvas page must be:
- **Dark theme** — `background: #0a0a0f`, light text (`#e4e4e7`, `#fafafa`)
- **Mobile-responsive** — CSS grid with breakpoints, usable on phone
- **Self-contained** — All styles inline, no CDN links, no external JS
- **Readable** — system-ui font stack, proper spacing, clear hierarchy
- **Branded** — subtle {COMPANY_NAME} footer, clean professional aesthetic

### Color Palette
| Use | Color |
|-----|-------|
| Background | `#0a0a0f` |
| Card background | `#18181b` |
| Card border | `#27272a` |
| Primary text | `#fafafa` |
| Secondary text | `#a1a1aa` |
| Muted text | `#71717a` |
| Accent (highlight/today) | `#f59e0b` (amber) |
| Info/meetings | `#3b82f6` / `#60a5fa` |
| Critical/urgent | `#ef4444` / `#f87171` |
| Founder-owned | `#7c3aed` / `#a78bfa` |
| Success | `#22c55e` / `#4ade80` |

### Layout Patterns
- **Week view:** 7-column grid (collapses to 2-col / 1-col on mobile)
- **Dashboard:** Stats row at top, then content grid below
- **Status board:** Kanban-style columns with cards
- **Timeline:** Vertical timeline with date markers
- **Comparison:** Side-by-side panels

### Badge System
```html
<span class='badge badge-founder'>Founder</span>     <!-- purple -->
<span class='badge badge-critical'>Critical</span> <!-- red -->
<span class='badge badge-meeting'>Meeting</span>   <!-- blue -->
```

## Slot Strategy

- **Slot 1:** Current week / daily dashboard (refreshed often)
- **Slot 2-4:** On-demand visualizations (project status, comparisons, etc.)
- **Slot 5:** Persistent / pinned content

Check `GET /canvas/slots` before writing to avoid overwriting something important. Use auto-slot (`POST /canvas/`) when unsure.

## Example: Week Dashboard

```bash
TOKEN=$(curl -s -X POST {API_URL}/auth/session \
  -H "Content-Type: application/json" \
  -d "{\"password\": \"$(cat ~/.proxy-password)\"}" \
  | python3 -c "import sys,json; print(json.load(sys.stdin).get('token',''))")

# Fetch data
WEEK=$(curl -s {API_URL}/overview/week -H "X-Session-Token: $TOKEN")

# Build and push (HTML constructed from $WEEK data)
curl -s -X POST {API_URL}/canvas/1 \
  -H "Content-Type: application/json" \
  -H "X-Session-Token: $TOKEN" \
  -d '{"html":"<!DOCTYPE html>...","title":"Week Dashboard"}'
```

## Do NOT
- Use external CDN links (Chart.js, D3, etc.) — keep it self-contained
- Forget the `<!DOCTYPE html>` declaration
- Exceed 2MB (keep HTML lean, no base64 images)
- Leave a slot dirty — clean up test data with DELETE
- Use light theme — always dark
