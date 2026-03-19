---
title: Redirect URL Hardening
impact: MEDIUM
impactDescription: Overly broad wildcard patterns expose preview and staging environments to token theft
tags: auth, redirect, deployment, open-redirect
---

## Redirect URL Hardening

Preview deployments (Netlify, Vercel) generate dynamic URLs that need redirect allowlisting. Overly broad patterns can allow attackers to create subdomains or deploy preview branches that intercept auth tokens. Production URLs must be isolated from wildcard patterns.

**Incorrect (wildcard matches any subdomain):**

```text
# Dashboard > URL Configuration > Redirect URLs
https://**--my_org.netlify.app/**
https://*.vercel.app/**
# Problem: attacker deploys malicious-branch--my_org.netlify.app
# or creates *.vercel.app site to intercept tokens
```

**Correct (scoped patterns per deployment platform):**

```text
# Development (local only)
http://localhost:3000/**

# Netlify previews (scoped to your org)
https://**--my_org.netlify.app/auth/callback

# Vercel previews (scoped to your team slug)
https://*-your-team-slug.vercel.app/auth/callback

# Production (exact URL, no wildcards)
https://myapp.com/auth/callback
```

**Mobile deep link isolation:**

```text
# Production deep links
com.myapp://login-callback/

# Staging deep links (separate scheme)
com.myapp.staging://login-callback/
```

**Supabase-specific:** Vercel deployments can use `NEXT_PUBLIC_VERCEL_URL` and `NEXT_PUBLIC_SITE_URL` environment variables for dynamic redirect URL configuration. Always scope wildcard patterns to specific callback paths (e.g., `/auth/callback`) rather than `/**`. Web3 wallet signing messages include the origin URL and Supabase Auth rejects messages signed for URLs not on the allowlist.

Reference: https://supabase.com/docs/guides/auth/redirect-urls
