---
title: SSR Auth Hardening
impact: HIGH
impactDescription: Using getSession() instead of getUser() allows forged JWTs to bypass auth
tags: auth, ssr, getUser, middleware, validation
---

## SSR Auth Hardening

The most common SSR auth mistake is trusting `getSession()` for server-side authorization. `getSession()` only validates the JWT locally (signature + expiration) but does not confirm the session is still active on the auth server. A user who signed out or had their session revoked will still pass `getSession()` checks until the token expires. Only `getUser()` makes a round-trip to the auth server to confirm the session is valid.

**Incorrect (trusting getSession() for authorization):**

```typescript
// middleware.ts -- INSECURE
export async function middleware(request: NextRequest) {
  const supabase = createServerClient(/* ... */)

  // getSession() only checks JWT locally -- does NOT verify with auth server
  const { data: { session } } = await supabase.auth.getSession()

  if (!session) {
    return NextResponse.redirect('/login')
  }
  // User may have signed out -- session is stale but JWT is still valid
  return NextResponse.next()
}
```

**Correct (getUser() for server-side validation):**

```typescript
// middleware.ts -- SECURE
export async function middleware(request: NextRequest) {
  const response = NextResponse.next()
  const supabase = createServerClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!,
    { cookies: /* cookie handlers */ }
  )

  // getUser() contacts the auth server -- confirms session is truly active
  const { data: { user } } = await supabase.auth.getUser()

  if (!user) {
    return NextResponse.redirect(new URL('/login', request.url))
  }

  response.headers.set('Cache-Control', 'private, no-store')
  return response
}
```

**Supabase-specific:** Register `onAuthStateChange` early in your application lifecycle -- late registration causes stale refresh tokens on the browser side. On Vercel Fluid Compute (or any warm-server environment), always initialize the Supabase client inside the request handler, never at module level. A module-level client persists state across requests and can leak sessions between users.

Reference: https://supabase.com/docs/guides/auth/server-side-rendering
