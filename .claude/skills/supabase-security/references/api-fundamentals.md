---
title: API Security Fundamentals
impact: CRITICAL
impactDescription: The auto-generated REST API exposes all public schema tables — RLS is the only access control
tags: api, postgrest, anon-key, service-role, rest-api, jwt
---

## API Security Fundamentals

Supabase auto-generates a REST API via PostgREST for every table, view, and function in the `public` schema. This API is live immediately when you create a table. Without RLS, any table in the public schema is fully readable and writable by anyone who has the project URL and anon key — both of which are designed to be public.

**Incorrect (service_role key in client application):**

```javascript
// DANGER: service_role key bypasses ALL RLS — full database access
const supabase = createClient(SUPABASE_URL, process.env.SUPABASE_SERVICE_ROLE_KEY)

// This runs in a React component served to the browser
export function AdminPanel() {
  // Attacker extracts service_role from bundle → reads/writes entire database
  const { data } = await supabase.from('users').select('*')
}
```

**Correct (anon key on client, service_role on server only):**

```javascript
// Client-side: anon key, all access governed by RLS
const supabase = createClient(SUPABASE_URL, SUPABASE_ANON_KEY)

// Server-side only (Edge Function, API route, cron job):
import { createClient } from '@supabase/supabase-js'
const supabaseAdmin = createClient(
  process.env.SUPABASE_URL,
  process.env.SUPABASE_SERVICE_ROLE_KEY  // Never leaves the server
)
// Use for admin operations: user management, data migrations, etc.
```

**API key security rules:**
- `anon` key: Safe to expose publicly. Relies entirely on RLS for protection.
- `service_role` key: Never in browsers, source code, mobile apps, or CLI tools.
- Never pass either key in URLs or query parameters (they get logged).
- If `service_role` is compromised, rotate immediately via Dashboard.
- Both keys are long-lived JWTs (10-year expiry) tied to your JWT secret.

**How the API gateway works:**
1. Client sends request with API key (anon or service_role) in the Authorization header
2. Supabase API gateway validates the JWT
3. PostgREST connects to Postgres using the role encoded in the JWT
4. RLS policies filter data based on the user's auth token
5. Response returns only authorized rows

**Supabase-specific:** The REST API endpoint is `https://<project_ref>.supabase.co/rest/v1/`. Database changes are reflected in the API immediately — there is no build step. PostgREST supports CRUD, relationships, views, materialized views, foreign tables, and RPC function calls. The API is benchmarked at 300%+ faster than Firebase due to the thin PostgREST layer.

Reference: https://supabase.com/docs/guides/api, https://supabase.com/docs/guides/api/api-keys
