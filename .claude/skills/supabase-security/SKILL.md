---
name: supabase-security
description: Comprehensive Supabase application security covering authentication, RLS, API security, storage, realtime, edge functions, SSR, and production hardening. Use when building, reviewing, or auditing Supabase applications for security. Triggers on Supabase auth, RLS policies, API keys, JWT, session management, storage policies, or production security checklist.
license: MIT
metadata:
  author: {COMPANY_NAME}
  version: "1.0.0"
  organization: {COMPANY_NAME}
  date: March 2026
  abstract: Comprehensive Supabase security guide covering 14 security domains from authentication to production hardening. Each reference file includes incorrect/correct patterns with Supabase-specific guidance. All content sourced exclusively from official Supabase documentation.
---

# Supabase Security Best Practices

Comprehensive security guide for Supabase applications. Covers authentication, authorization, API security, storage, realtime, edge functions, and production hardening.

**For Postgres-level performance and security (indexes, RLS performance, privileges), see `supabase-postgres-best-practices`.**

## When to Apply

Reference these guidelines when:
- Implementing authentication or session management
- Writing or reviewing RLS policies
- Securing API endpoints or Edge Functions
- Configuring storage access controls
- Preparing a Supabase app for production
- Auditing an existing Supabase application for security issues
- Working with JWT tokens or API keys

## Security Domains by Priority

| Priority | Domain | Impact | Prefix |
|----------|--------|--------|--------|
| CRITICAL | Authentication | Account compromise | `auth-` |
| CRITICAL | Row Level Security | Data exposure | `rls-` |
| CRITICAL | API Security | Public attack surface | `api-` |
| HIGH | Session Management | Token theft/replay | `session-` |
| HIGH | Storage Security | File access control | `storage-` |
| HIGH | SSR Authentication | Server-side auth bypass | `ssr-` |
| HIGH | Tokens & Secrets | Credential compromise | `tokens-` |
| MEDIUM | Redirect URLs | Open redirect attacks | `redirect-` |
| MEDIUM | Realtime Security | Unauthorized subscriptions | `realtime-` |
| MEDIUM | Edge Functions | Server-side injection | `edge-` |
| MEDIUM | User Data Management | Data lifecycle issues | `user-data-` |
| MEDIUM | Account Enumeration | Information disclosure | `enumeration-` |
| LOW | Compliance | Audit readiness | `compliance-` |
| LOW | Production Hardening | Operational security | `production-` |

## How to Use

Read individual reference files for detailed patterns:

```
references/auth-fundamentals.md
references/rls-fundamentals.md
references/api-fundamentals.md
```

Each reference file contains:
- Why the security concern matters
- Incorrect code example with explanation
- Correct code example with explanation
- Supabase-specific guidance
- Link to official documentation

## Cross-References

- **Postgres security** (RLS performance, privileges, index security): See `supabase-postgres-best-practices`
- **Authentication patterns** (JWT, OAuth2, RBAC): See `auth-implementation-patterns`
- **GDPR compliance**: See `gdpr-data-handling`

## References

- https://supabase.com/docs/guides/auth
- https://supabase.com/docs/guides/database/postgres/row-level-security
- https://supabase.com/docs/guides/api
- https://supabase.com/docs/guides/storage
- https://supabase.com/docs/guides/realtime
- https://supabase.com/docs/guides/functions
