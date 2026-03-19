---
title: Session Hardening
impact: HIGH
impactDescription: Without session limits, compromised tokens grant indefinite access
tags: auth, sessions, refresh-tokens, timeout
---

## Session Hardening

Supabase provides three session enforcement mechanisms (Pro plan+): time-boxed sessions, inactivity timeouts, and single-session-per-user. These checks are enforced only when a session is refreshed, so the actual session duration equals configured timeout plus JWT expiration time. Refresh token reuse detection terminates entire sessions when stolen tokens are replayed outside the 10-second grace window.

**Incorrect (sessions never expire):**

```typescript
// No session limits configured -- tokens refresh indefinitely
const supabase = createClient(url, anonKey, {
  auth: {
    autoRefreshToken: true,
    // No inactivity timeout, no time-box
    // A stolen refresh token grants permanent access
  },
})
```

**Correct (time-boxed sessions with inactivity timeout):**

```sql
-- Configure in Supabase Dashboard > Auth > Settings (Pro plan+)
-- Time-box: 8 hours (session dies after 8 hours regardless)
-- Inactivity timeout: 1 hour (session dies if not refreshed within 1 hour)
-- Single session per user: enabled (new sign-in revokes previous session)

-- Verify active sessions server-side for sensitive actions:
select * from auth.sessions
where user_id = auth.uid()
  and not_after > now();
```

**Supabase-specific:** Refresh token reuse detection uses a 10-second grace window (do not change this). If a parent refresh token is reused within the window, the active token is returned (handles network retries). Outside the window, the entire session is terminated and all refresh tokens for that session are revoked. This protects against tokens exposed in logs or compromised servers.

Reference: https://supabase.com/docs/guides/auth/sessions
