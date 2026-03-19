---
title: Session Fundamentals
impact: HIGH
impactDescription: Misconfigured sessions expose users to token theft and session hijacking
tags: auth, sessions, tokens, cookies
---

## Session Fundamentals

Supabase sessions consist of a short-lived access token (JWT) and a single-use refresh token. The access token default expiry is 1 hour and should never be set below 5 minutes. Refresh tokens never expire but can only be used once -- exchanging one produces a new access/refresh pair. Understanding this lifecycle is critical for preventing token replay and session fixation attacks.

**Incorrect (localStorage token storage):**

```typescript
// Tokens in localStorage are accessible to any JS on the page (XSS risk)
const supabase = createClient(url, anonKey, {
  auth: {
    storage: window.localStorage, // vulnerable to XSS
    flowType: 'implicit', // implicit flow exposes tokens in URL fragments
  },
})
```

**Correct (cookie-based storage with @supabase/ssr):**

```typescript
import { createBrowserClient } from '@supabase/ssr'

// @supabase/ssr uses cookies by default, accessible server-side
const supabase = createBrowserClient(
  process.env.NEXT_PUBLIC_SUPABASE_URL!,
  process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!
)
// Uses PKCE flow automatically, stores tokens in cookies
```

**Supabase-specific:** Access tokens contain a `session_id` claim (UUID) linking to `auth.sessions`. Set cookie `Expires`/`Max-Age` to far-future values and let Supabase Auth control token validity. Sessions are deleted from the database 24 hours after they expire.

Reference: https://supabase.com/docs/guides/auth/sessions
