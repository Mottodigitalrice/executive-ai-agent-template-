---
name: security-review
description: "Orchestrator: run a security review on the current project. Detects tech stack (Convex, Supabase, Next.js, etc.) and coordinates relevant security skills into a structured audit. Use when user says 'security review', 'security audit', 'check security', 'is this secure', or before any production deployment."
---

# Security Review (Orchestrator)

Starting point for any security review. Coordinates specialist security
skills based on the detected tech stack.

## When to Use This vs Specialist Skills

| Situation | Use This | Use Specialist |
|-----------|:--------:|:--------------:|
| "Run a security review" | X | |
| "Audit this project for security" | X | |
| "Is this ready for production?" | X | |
| "Check my RLS policies" | | supabase-security |
| "Review my Convex auth" | | convex-security-check |
| "Help with JWT implementation" | | auth-implementation-patterns |

## Security Review Process

### Step 1: Stack Detection
**Skill:** None (codebase scan)

Scan the project to determine which security skills apply:

| Signal | Stack | Security Skills to Load |
|--------|-------|------------------------|
| `convex/` directory, convex imports | Convex | convex-security-check, convex-best-practices |
| @supabase/supabase-js, supabase client | Supabase | supabase-security, supabase-postgres-best-practices |
| next.config, app/ or pages/ directory | Next.js | next-best-practices (security sections), ssr patterns |
| Auth provider (Clerk, Auth0, WorkOS) | Auth | auth-implementation-patterns |
| .env files, CI/CD configs | Secrets | secrets-management |
| EU user data, consent forms | GDPR | gdpr-data-handling |
| SAST tools, security scanning configs | SAST | sast-configuration |

Report detected stack to user before proceeding.

### Step 2: Authentication & Authorization Review
**Skill:** Stack-dependent
- Convex → convex-security-check (auth checklist)
- Supabase → supabase-security (auth-fundamentals, auth-hardening)
- General → auth-implementation-patterns

Check:
- [ ] All sensitive endpoints require authentication
- [ ] Auth provider properly configured
- [ ] Token/session management follows best practices
- [ ] Role-based access control implemented where needed
- [ ] No auth bypass paths exist

### Step 3: Data Access Security
**Skill:** Stack-dependent
- Convex → convex-security-check (row-level access, function exposure)
- Supabase → supabase-security (rls-fundamentals, rls-hardening)
- Postgres → supabase-postgres-best-practices (security rules)

Check:
- [ ] Row-level security / ownership checks on all data access
- [ ] No public functions exposing sensitive operations
- [ ] Input validation on all user-facing functions
- [ ] No v.any() / untyped inputs on sensitive data

### Step 4: API & Network Security
**Skill:** Stack-dependent
- Supabase → supabase-security (api-fundamentals, api-hardening)
- Convex → convex-functions (HTTP actions section)
- General → api-design-principles

Check:
- [ ] API keys not exposed in client code
- [ ] service_role / admin keys server-side only
- [ ] CORS properly configured
- [ ] Rate limiting in place
- [ ] Webhook signatures verified

### Step 5: Storage & File Security
**Skill:** Stack-dependent
- Supabase → supabase-security (storage-fundamentals, storage-hardening)
- Convex → convex-file-storage

Check:
- [ ] File upload validation (type, size)
- [ ] Storage access policies configured
- [ ] No public buckets for sensitive files
- [ ] Signed URLs with appropriate expiration

### Step 6: Secrets & Environment
**Skill:** secrets-management

Check:
- [ ] No secrets in source code
- [ ] .env files in .gitignore
- [ ] Different credentials for dev/staging/prod
- [ ] API keys rotated on schedule
- [ ] No PUBLIC_ prefix on server-only secrets

### Step 7: SSR & Client Security (if Next.js)
**Skill:** supabase-security (ssr-fundamentals, ssr-hardening) + next-best-practices

Check:
- [ ] Server components don't leak tokens
- [ ] getUser() used for auth verification (not getSession())
- [ ] Cache-Control headers on auth routes
- [ ] No sensitive data in client bundles

### Step 8: Production Readiness
**Skill:** supabase-security (production-checklist) or convex-security-check

Consolidated go/no-go checklist covering all findings from steps 2-7.

## Output Format

### Security Review Report

For each finding:

| Severity | Category | Finding | Recommendation | Skill Reference |
|----------|----------|---------|----------------|-----------------|
| CRITICAL | Auth | Missing auth check on mutation X | Add getUserIdentity() | convex-security-check |
| HIGH | RLS | Table Y has no RLS policy | Enable RLS, add user policy | supabase-security:rls-fundamentals |
| MEDIUM | Secrets | API key in client bundle | Move to server-side env var | secrets-management |

Summary: X critical, Y high, Z medium findings.

## Agent Delegation

### For Convex projects: Spawn CTO sub-agent
- "Run convex-security-check against the convex/ directory. Report all findings."

### For Supabase projects: Spawn CTO sub-agent
- "Review all RLS policies using supabase-security skill. Check auth configuration using auth-fundamentals and auth-hardening references."

### For full-stack projects: Run sequentially
- Steps 2-7 in order, accumulating findings into the report table.
