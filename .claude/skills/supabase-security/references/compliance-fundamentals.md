---
title: Compliance Fundamentals
impact: LOW
impactDescription: Understanding shared responsibility boundaries prevents compliance gaps
tags: compliance, soc2, hipaa, encryption, shared-responsibility
---

## Compliance Fundamentals

Supabase provides infrastructure-level security certifications, but application-level security is the developer's responsibility. Understanding what Supabase covers versus what you must implement prevents compliance gaps and audit failures.

**Supabase certifications and controls:**

| Area | What Supabase Provides |
|------|----------------------|
| **SOC 2 Type 2** | Certified. Full report available to Enterprise and Team plan customers via dashboard |
| **HIPAA** | Supported via Business Associate Agreement (BAA). Enterprise and Team plans. Customer must meet their own HIPAA obligations |
| **Encryption at rest** | AES-256 on all customer data |
| **Encryption in transit** | TLS for all connections |
| **Sensitive data** | Access tokens and cryptographic keys receive application-level encryption before database storage |
| **Payment data** | Processed by Stripe; no credit card data stored by Supabase |
| **Penetration testing** | Regular testing with industry experts |
| **Vulnerability scanning** | Automated via GitHub, Vanta, and Snyk |
| **DDoS protection** | Cloudflare CDN + fail2ban for brute-force prevention |
| **Backups** | Daily automated backups (paid plans), Point-in-Time Recovery (Pro+) |

**Developer responsibilities (shared responsibility model):**

- Enable and maintain RLS policies on all tables
- Secure application-level authentication flows
- Manage API key exposure and rotation
- Implement proper storage bucket policies
- Configure redirect URL allowlists
- Set appropriate rate limits
- Handle user data privacy (GDPR, CCPA) at the application layer
- Sign BAA and meet HIPAA obligations if handling PHI

**Supabase-specific:** SOC 2 and HIPAA compliance reports are accessible through the Supabase dashboard for qualifying plans. HIPAA requires executing a BAA before storing Protected Health Information. Supabase provides the infrastructure security; you provide the application security. Rate limiting and spend caps are customizable to prevent abuse.

Reference: https://supabase.com/security
