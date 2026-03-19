---
title: Edge Functions Security Fundamentals
impact: MEDIUM
impactDescription: Hardcoded secrets or missing JWT validation in edge functions bypass all application security
tags: edge-functions, secrets, jwt, deno
---

## Edge Functions Security Fundamentals

Supabase Edge Functions run on Deno and have access to project secrets (API keys, database URL) via environment variables. The gateway validates JWTs before function execution. Hardcoding secrets in function code or skipping JWT validation exposes credentials in version control and allows unauthenticated access.

**Incorrect (hardcoded secrets):**

```typescript
// NEVER hardcode secrets in function code
const supabase = createClient(
  'https://abc123.supabase.co',
  'eyJhbGciOiJIUzI1NiIsInR5...' // Exposed in source control
)
```

**Correct (environment variables for all secrets):**

```typescript
import { createClient } from 'npm:@supabase/supabase-js@2'

// User-context client (respects RLS)
const supabase = createClient(
  Deno.env.get('SUPABASE_URL')!,
  Deno.env.get('SUPABASE_ANON_KEY')!
)

// Admin client (bypasses RLS — use only for server-side operations)
const supabaseAdmin = createClient(
  Deno.env.get('SUPABASE_URL')!,
  Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!
)
```

**Default secrets available in Edge Functions:**

| Variable | Purpose | Exposure |
|----------|---------|----------|
| `SUPABASE_URL` | API gateway URL | Safe for client |
| `SUPABASE_ANON_KEY` | Public key (with RLS) | Safe for client |
| `SUPABASE_SERVICE_ROLE_KEY` | Admin key (bypasses RLS) | Server-only |
| `SUPABASE_DB_URL` | Direct Postgres connection | Server-only |

**Supabase-specific:** Never check `.env` files into Git. Use `supabase secrets set --env-file .env` for production deployment. For local development, place secrets in `supabase/functions/.env` (auto-loaded on `supabase start`). The `SUPABASE_SERVICE_ROLE_KEY` should NEVER be used in a browser or exposed to clients. Secrets deploy immediately without requiring function redeployment.

Reference: https://supabase.com/docs/guides/functions/secrets
