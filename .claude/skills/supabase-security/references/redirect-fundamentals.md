---
title: Redirect URL Fundamentals
impact: MEDIUM
impactDescription: Open redirects enable phishing attacks by redirecting users to malicious sites after authentication
tags: auth, redirect, configuration
---

## Redirect URL Fundamentals

Supabase Auth uses a Site URL and redirect allowlist to control where users are sent after authentication flows (email confirmations, password resets, OAuth callbacks). If the allowlist is too permissive, attackers can craft authentication links that redirect users to phishing sites while appearing legitimate.

**Incorrect (no allowlist — accepts any redirect):**

```typescript
// Client-side: attacker crafts a password reset link with malicious redirect
const { error } = await supabase.auth.resetPasswordForEmail(email, {
  redirectTo: 'https://evil-site.com/steal-token', // No server-side validation
})
```

**Correct (strict allowlist with specific domains):**

```typescript
// Dashboard: URL Configuration > Redirect URLs
// Add ONLY specific paths:
//   https://myapp.com/auth/callback
//   https://myapp.com/auth/reset-password
//
// Client-side: redirectTo must match an allowlist entry
const { error } = await supabase.auth.resetPasswordForEmail(email, {
  redirectTo: 'https://myapp.com/auth/reset-password',
})
```

**Glob pattern reference:**

| Pattern | Matches | Use Case |
|---------|---------|----------|
| `*` | Non-separator characters (not `.` or `/`) | Single path segment |
| `**` | Any characters including separators | Multiple path segments |
| `?` | Single non-separator character | Single character wildcard |

**Supabase-specific:** The Site URL is the default redirect when no `redirectTo` is provided. Change it from the default `http://localhost:3000` to your production URL. Set exact redirect URL paths in production rather than relying on glob patterns. Authentication failures still redirect to the specified URL with error details as query fragments.

Reference: https://supabase.com/docs/guides/auth/redirect-urls
