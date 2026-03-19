---
title: Production Security Checklist
impact: LOW
impactDescription: Consolidated pre-launch security checklist prevents common oversights
tags: production, checklist, hardening, launch
---

## Production Security Checklist

Consolidated checklist of security items to review before going to production. Each item addresses a specific attack vector or compliance requirement.

### Database Security
- [ ] Enable RLS on ALL tables (tables without RLS allow any client to read/modify data)
- [ ] Review RLS policies with Security Advisor in dashboard
- [ ] Enable SSL enforcement for database connections
- [ ] Apply network restrictions to limit database access
- [ ] Ensure no tables use `to public` or `to anon` without intentional reason

### Authentication
- [ ] Enable email confirmations (Settings > Auth)
- [ ] Set OTP expiry to 3600 seconds (1 hour) or less
- [ ] Configure custom SMTP server (emails from trusted domain)
- [ ] Implement MFA for high-security applications
- [ ] Uniform error messages (no account enumeration)
- [ ] Configure strict redirect URL allowlist (no broad wildcards)
- [ ] Change Site URL from `localhost:3000` to production domain

### Account Protection
- [ ] Enable MFA on Supabase dashboard account
- [ ] Enable MFA on GitHub account (if using GitHub auth)
- [ ] Designate multiple organization owners
- [ ] Enforce MFA across all organization users

### API Security
- [ ] Never expose `service_role` key to clients
- [ ] Use `anon` key with RLS for client-side operations
- [ ] Validate JWTs in Edge Functions
- [ ] Implement request rate limiting

### Rate Limits (review defaults)
| Endpoint | Default Limit |
|----------|--------------|
| OTP generation | 360/hour |
| Verification requests | 360/hour (30-burst) |
| Token refresh | 1800/hour (30-burst) |
| MFA challenges | 15/minute (30-burst) |
| Anonymous signups | 30/hour (30-burst) |

### Storage
- [ ] Enable RLS on storage buckets
- [ ] Set appropriate file size limits
- [ ] Restrict allowed MIME types per bucket
- [ ] Review public vs private bucket settings

### Edge Functions
- [ ] All secrets via environment variables (never hardcoded)
- [ ] CORS configured with specific origins
- [ ] Error responses sanitized (no stack traces)
- [ ] `.env` files in `.gitignore`

### Realtime
- [ ] Disable public channel access if using private data
- [ ] RLS policies on `realtime.messages` for Broadcast/Presence
- [ ] RLS on source tables for Postgres Changes

### Monitoring
- [ ] Review database security advisor regularly
- [ ] Monitor auth logs for suspicious patterns
- [ ] Set up spend caps to prevent abuse

Reference: https://supabase.com/docs/guides/platform/going-into-prod
