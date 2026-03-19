---
name: context-hub
description: Fetch up-to-date API docs via Context Hub before writing integration code
---

# Context Hub — API Documentation Fetcher

Use Context Hub (`chub`) to get curated, versioned API documentation before writing code against external APIs. This prevents hallucinated endpoints, deprecated parameters, and outdated SDK patterns.

## When To Use

- Before writing code that calls an external API (Notion, Stripe, Clerk, OpenAI, Vercel, LINE, etc.)
- When an agent is unsure about current API signatures or SDK patterns
- When onboarding a new API integration
- When a build fails due to API changes

## Prerequisites

Context Hub must be installed globally:

```bash
npm list -g @aisuite/chub 2>/dev/null || npm install -g @aisuite/chub
```

Node.js 18+ required.

## Steps

### 0. Self-Update Check (runs first, every time)

Before any search or fetch, ensure `chub` is installed and current:

```bash
# Install if missing, update if stale
if ! command -v chub &>/dev/null; then
  npm install -g @aisuite/chub
else
  # Check for updates (compares local vs registry version)
  LOCAL_VER=$(chub --version 2>/dev/null || echo "0.0.0")
  LATEST_VER=$(npm view @aisuite/chub version 2>/dev/null || echo "$LOCAL_VER")
  if [ "$LOCAL_VER" != "$LATEST_VER" ]; then
    echo "Updating chub: $LOCAL_VER → $LATEST_VER"
    npm update -g @aisuite/chub
  fi
fi
```

**If `chub` warns about stale content for a specific provider** (e.g., "notion docs last updated 6+ months ago"), run `chub update <provider>` before proceeding. Never code against docs that `chub` flags as outdated.

### 1. Search for Available Docs

```bash
chub search [api-name]
```

Examples:
- `chub search notion` — find Notion API docs
- `chub search stripe` — find Stripe SDK docs
- `chub search clerk` — find Clerk auth docs

### 2. Fetch the Documentation

```bash
chub get <doc-id> --lang js   # or --lang py
```

- Use `--lang` to get only the language variant you need (saves tokens)
- Use `--full` for complete docs or `--file` for incremental fetching on large docs

### 3. Write Code Using the Fetched Docs

Use the retrieved documentation as ground truth for:
- Endpoint URLs and methods
- Request/response schemas
- Authentication patterns
- SDK initialization and method signatures
- Error handling patterns

### 4. Annotate Gaps or Workarounds

If you discover something missing or a workaround:

```bash
chub annotate <doc-id> "Note: [your finding]"
```

Annotations persist locally across sessions — future agents will see them automatically.

### 5. Rate Documentation Quality

```bash
chub feedback <doc-id> up    # accurate and helpful
chub feedback <doc-id> down  # outdated or wrong
```

## Covered APIs (68+)

Includes docs for APIs the team regularly uses:
- **Auth:** Clerk, Auth0, Firebase Auth
- **Database:** Supabase, Prisma, MongoDB, Firebase
- **Payments:** Stripe
- **Productivity:** Notion, Google Workspace
- **AI:** Anthropic, OpenAI, Replicate
- **Deploy:** Vercel, AWS S3, Cloudflare
- **Testing:** Playwright, Vitest
- **Frontend:** Next.js, React, Tailwind

Full list: `chub search ""`

## Rules

1. **Always search before coding** — If the API is covered, use the docs. Don't guess.
2. **Self-update before use** — Always run Step 0. If `chub` flags stale content, update before proceeding. Never code against outdated docs.
3. **Language-specific fetch** — Always use `--lang` to minimize token waste.
4. **Annotate discoveries** — If you find an undocumented behavior or workaround, annotate it for future sessions.
5. **Don't skip for familiar APIs** — Even well-known APIs change. The docs are versioned and current.
6. **Fall back gracefully** — If `chub` isn't installed or the API isn't covered, fall back to `.claude/prompts/` for internal APIs. Proceed normally but flag it in the work log.

## Reference

- **Repo:** https://github.com/andrewyng/context-hub
- **Creator:** Andrew Ng (DeepLearning.AI)
- **Package:** `@aisuite/chub`
- **License:** MIT
