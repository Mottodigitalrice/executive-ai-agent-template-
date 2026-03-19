---
title: Authentication Fundamentals
impact: CRITICAL
impactDescription: Misusing API keys or skipping auth exposes entire database to public access
tags: auth, jwt, api-keys, anon, service-role, supabase-client
---

## Authentication Fundamentals

Supabase Auth uses JWTs for authentication, with two API key types that control access. The `anon` key is safe for client-side use but provides no authorization without RLS. The `service_role` key bypasses RLS entirely and must never leave your server. Confusing these two keys is the most common Supabase security mistake.

**Incorrect (service_role key on client):**

```javascript
// DANGER: service_role key in browser code bypasses ALL RLS policies
import { createClient } from '@supabase/supabase-js'
const supabase = createClient(
  'https://xyz.supabase.co',
  'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...' // service_role key — full DB access
)
```

**Correct (anon key with RLS):**

```javascript
// Safe: anon key + RLS policies control access per-user
import { createClient } from '@supabase/supabase-js'
const supabase = createClient(
  'https://xyz.supabase.co',
  'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...' // anon key — respects RLS
)

// User signs in, SDK automatically attaches JWT to requests
const { data, error } = await supabase.auth.signInWithPassword({
  email: 'user@example.com',
  password: 'secure-password',
})

// Subsequent queries are scoped by RLS policies using the user's JWT
const { data: todos } = await supabase.from('todos').select('*')
```

**Key types summary:**
- `anon` key: Safe to expose. Maps to the `anon` Postgres role. Requires RLS for protection.
- `service_role` key: Server-only. Bypasses RLS. Never expose in browsers, source code, or mobile apps.
- Both are long-lived JWTs derived from your project's JWT secret.

**Supabase-specific:** The SDK automatically attaches the user's auth token to data requests. Combined with RLS, this provides row-level access control without manual token handling. Auth data lives in a dedicated `auth` schema in your Postgres database.

Reference: https://supabase.com/docs/guides/auth, https://supabase.com/docs/guides/api/api-keys
