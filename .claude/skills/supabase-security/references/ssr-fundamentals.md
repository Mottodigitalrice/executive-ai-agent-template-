---
title: SSR Auth Fundamentals
impact: HIGH
impactDescription: Cached authenticated responses can leak sessions to other users
tags: auth, ssr, pkce, cookies, cache-control
---

## SSR Auth Fundamentals

Server-side rendering requires PKCE flow and cookie-based token storage (not localStorage, which is inaccessible server-side). The `@supabase/ssr` package handles this automatically. The critical danger is CDN caching: when Supabase refreshes a session server-side, it writes a `Set-Cookie` header. If a CDN caches that response and serves it to another user, that user's browser stores the cached token and is signed in as the wrong person.

**Incorrect (caching authenticated pages):**

```typescript
// No cache headers -- CDN may cache Set-Cookie responses
export async function GET(request: Request) {
  const supabase = createServerClient(/* ... */)
  const { data: { user } } = await supabase.auth.getUser()

  // Response may be cached with Set-Cookie header
  return NextResponse.json({ user })
  // Another user could receive this cached response + session cookie
}
```

**Correct (force-dynamic + no-store headers):**

```typescript
export async function GET(request: Request) {
  const response = NextResponse.next()
  const supabase = createServerClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!,
    { cookies: /* cookie handlers */ }
  )

  await supabase.auth.getUser()

  // Prevent CDN from caching authenticated responses
  response.headers.set('Cache-Control', 'private, no-store')
  return response
}
```

**Supabase-specific:** PKCE flow is supported on Magic Link, OAuth, Sign Up, and Password Recovery routes (`signInWithOtp`, `signInWithOAuth`, `signUp`, `resetPasswordForEmail`). The auth code arrives as a URL parameter and must be exchanged via `exchangeCodeForSession`. For CloudFront specifically, set Minimum TTL to 0 and use `Cache-Control: no-cache="Set-Cookie"` or disable caching entirely for authenticated routes.

Reference: https://supabase.com/docs/guides/auth/server-side-rendering
