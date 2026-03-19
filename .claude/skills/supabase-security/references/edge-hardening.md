---
title: Edge Functions Hardening
impact: MEDIUM
impactDescription: Missing CORS config, raw error exposure, or unvalidated input enables XSS and information disclosure
tags: edge-functions, cors, error-handling, input-validation
---

## Edge Functions Hardening

Edge Functions need proper CORS headers for browser invocation, sanitized error responses to prevent information disclosure, and input validation to prevent injection attacks. Without CORS handling, browser requests fail. Without error sanitization, stack traces and internal details leak to attackers.

**Incorrect (raw error exposure, no CORS):**

```typescript
Deno.serve(async (req) => {
  try {
    const data = await riskyOperation(req)
    return new Response(JSON.stringify(data))
  } catch (error) {
    // Leaks internal error details, stack traces, DB schema
    return new Response(JSON.stringify({ error: error.message, stack: error.stack }), {
      status: 500,
    })
  }
  // Missing: CORS headers, OPTIONS handler, input validation
})
```

**Correct (CORS + sanitized errors + input validation):**

```typescript
const corsHeaders = {
  'Access-Control-Allow-Origin': 'https://myapp.com', // Specific origin, not *
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
}

Deno.serve(async (req) => {
  // Handle CORS preflight
  if (req.method === 'OPTIONS') {
    return new Response('ok', { headers: corsHeaders })
  }

  try {
    // Validate input
    const body = await req.json()
    if (!body.name || typeof body.name !== 'string' || body.name.length > 100) {
      return new Response(
        JSON.stringify({ error: 'Invalid input' }),
        { status: 400, headers: { ...corsHeaders, 'Content-Type': 'application/json' } }
      )
    }

    const data = await processRequest(body)
    return new Response(JSON.stringify(data), {
      headers: { ...corsHeaders, 'Content-Type': 'application/json' },
    })
  } catch (error) {
    // Log full error server-side, return generic message to client
    console.error('Function error:', error)
    return new Response(
      JSON.stringify({ error: 'Internal server error' }),
      { status: 500, headers: { ...corsHeaders, 'Content-Type': 'application/json' } }
    )
  }
})
```

**Supabase-specific:** SDK v2.95.0+ provides `import { corsHeaders } from '@supabase/supabase-js/cors'` with auto-updating headers. For older versions, define CORS headers manually in a shared `_shared/cors.ts` file. Always include CORS headers in both preflight AND actual responses. Use specific origins instead of `*` in production. For webhook verification (Stripe, GitHub), validate signatures before processing payloads.

Reference: https://supabase.com/docs/guides/functions/cors
