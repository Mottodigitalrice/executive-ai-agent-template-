# Resource Operations

Resource creation (TWO-STEP process) and fetching.

## Create Resource (TWO-STEP — Critical)

**Step 1 creates the page with properties. Step 2 writes the actual content. BOTH are required.**

### Step 1: Create Resource Page

```bash
curl -s -X POST "{API_URL}/resources" \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{
    "description": "Resource title",
    "projectId": "project-uuid-here",
    "categories": ["ACTIVE"],
    "types": ["READ"]
  }'
```

This sets the title, project link, categories, and types — but does **NOT** write any page body content.

### Step 2: Append Content (REQUIRED)

```bash
curl -s -X POST "{API_URL}/resources/RESOURCE_ID/append" \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{"content": "Full markdown content here..."}'
```

**If you skip Step 2, the resource page will be empty.**

## Append More Content

Use the same Step 2 endpoint to add more content to an existing resource. It's additive (appends, does not overwrite).

```bash
curl -s -X POST "{API_URL}/resources/RESOURCE_ID/append" \
  -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{"content": "Additional notes..."}'
```

## Fetch by Project

```bash
curl -s -H "X-API-Key: $API_KEY" "{API_URL}/resources/by-project/PROJECT_ID"
```

## CATEGORY Valid Values

- `ACTIVE` — Currently relevant
- `ARCHIVE` — Historical/old
- `BUSINESS LEARNING` — Business education
- `AI LEARNING` — AI/tech education
- `AI PROMPTS` — Prompt templates
- `JOB CONTRACTS` — Contracts/agreements

## TYPE Valid Values

- `DO AND LEARN` — Hands-on learning
- `READ` — Reading material
- `ARCHIVE` — Archived content
