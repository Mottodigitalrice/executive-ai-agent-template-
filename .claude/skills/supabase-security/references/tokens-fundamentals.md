---
title: JWT Token Fundamentals
impact: HIGH
impactDescription: Misunderstanding JWT roles enables privilege escalation via RLS bypass
tags: auth, jwt, claims, roles, verification
---

## JWT Token Fundamentals

Supabase JWTs carry claims that Postgres uses for Row Level Security. The `role` claim determines which Postgres role executes queries: `anon` for unauthenticated, `authenticated` for signed-in users, and `service_role` for admin operations that bypass RLS entirely. The `sub` claim contains the user's UUID, used in RLS policies via `auth.uid()`. Misunderstanding these roles leads to policies that either block legitimate access or allow unauthorized access.

**Incorrect (HS256 shared secret verification):**

```typescript
// Shared secret verification -- if secret leaks, anyone can forge tokens
import jwt from 'jsonwebtoken'

const decoded = jwt.verify(token, process.env.SUPABASE_JWT_SECRET!)
// HS256 shared secret means the same key signs AND verifies
// A leaked secret allows forging tokens with any role/sub
```

**Correct (asymmetric JWKS verification):**

```typescript
import { createRemoteJWKSSet, jwtVerify } from 'jose'

// Public-key verification -- signing key never leaves Supabase
const JWKS = createRemoteJWKSSet(
  new URL('https://[project-id].supabase.co/auth/v1/.well-known/jwks.json')
)

const { payload } = await jwtVerify(token, JWKS)
// payload.sub = user UUID
// payload.role = 'authenticated' | 'anon'
// payload.exp = expiration timestamp
```

**Supabase-specific:** The JWKS endpoint (`/auth/v1/.well-known/jwks.json`) returns asymmetric public keys cached by Supabase Edge for 10 minutes. Legacy API keys (`anon`, `service_role`) use HS256 with a 10-year expiry and shared secret signing -- Supabase recommends migrating to modern publishable/secret API keys with short-lived JWTs. Use `supabase.auth.getClaims()` for Supabase-issued JWTs only (it validates signature and expiration locally).

Reference: https://supabase.com/docs/guides/auth/jwts
