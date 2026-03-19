---
title: JWT Token Hardening
impact: HIGH
impactDescription: Exposed service_role keys grant full database access bypassing all RLS
tags: auth, jwt, service-role, key-rotation, security
---

## JWT Token Hardening

The `service_role` key bypasses all Row Level Security policies and grants unrestricted database access. It must never appear in client-side code, version control, or `PUBLIC_`-prefixed environment variables. JWT expiration should be tuned to balance security and performance -- values below 5 minutes cause excessive auth server load and clock skew issues. When rotating JWT secrets, allow at least 20 minutes before revoking old keys since JWKS responses are cached for 10 minutes at the edge.

**Incorrect (service_role key exposed client-side):**

```typescript
// CATASTROPHIC -- service_role in client bundle bypasses ALL RLS
const supabase = createClient(
  process.env.NEXT_PUBLIC_SUPABASE_URL!,
  process.env.NEXT_PUBLIC_SUPABASE_SERVICE_ROLE_KEY! // NEVER do this
)

// Also wrong: committing to version control
// .env
NEXT_PUBLIC_SERVICE_KEY=eyJhbGciOiJIUzI1... // PUBLIC_ prefix = in client bundle
```

**Correct (service_role server-side only, anon key client-side):**

```typescript
// Client-side: anon key only (subject to RLS)
const supabase = createBrowserClient(
  process.env.NEXT_PUBLIC_SUPABASE_URL!,
  process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY! // safe for client
)

// Server-side only: service_role for admin operations
// In API route / server action / Edge Function only
import { createClient } from '@supabase/supabase-js'

const adminClient = createClient(
  process.env.SUPABASE_URL!, // no PUBLIC_ prefix
  process.env.SUPABASE_SERVICE_ROLE_KEY! // no PUBLIC_ prefix
)
```

**Supabase-specific:** Never set custom `Authorization` headers -- use the `accessToken` option instead. Legacy API keys have a 10-year expiry; migrate to modern publishable/secret keys with short-lived JWTs. Keep JWT expiration between 5 minutes and 1 hour (default 1 hour). Configure in Project Settings > Auth > JWT Keys. When rotating keys, wait at least 20 minutes before revoking old ones due to JWKS edge caching (10-minute cache + propagation buffer).

Reference: https://supabase.com/docs/guides/auth/jwts
