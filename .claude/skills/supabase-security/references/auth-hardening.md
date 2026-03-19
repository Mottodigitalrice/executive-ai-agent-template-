---
title: Authentication Hardening
impact: CRITICAL
impactDescription: Weak auth config enables account takeover, credential stuffing, and brute force attacks
tags: auth, mfa, password-security, rate-limiting, account-enumeration
---

## Authentication Hardening

Supabase provides several hardening features that are not enabled by default. Without MFA, strong password requirements, and proper error handling, auth endpoints are vulnerable to brute force attacks, credential stuffing, and account enumeration.

**Incorrect (leaking user existence):**

```javascript
// DANGER: Custom error handling that reveals whether an email is registered
const { error } = await supabase.auth.signInWithPassword({ email, password })
if (error.message.includes('not found')) {
  showError('No account exists with this email') // Attacker now knows valid emails
} else {
  showError('Wrong password') // Confirms the account DOES exist
}
```

**Correct (vague error messages):**

```javascript
// Supabase intentionally returns vague errors — pass them through as-is
const { error } = await supabase.auth.signInWithPassword({ email, password })
if (error) {
  showError('Invalid login credentials') // Same message regardless of cause
}
```

**MFA enforcement via RLS policy:**

```sql
-- Require MFA (aal2) for sensitive table access
create policy "Require MFA for sensitive data"
  on sensitive_table
  as restrictive
  to authenticated
  using ((select auth.jwt()->>'aal') = 'aal2');
```

**MFA enrollment (client-side):**

```javascript
// Enroll user in TOTP-based MFA
const { data, error } = await supabase.auth.mfa.enroll({ factorType: 'totp' })
// data.totp.qr_code — display to user for authenticator app scanning
// data.totp.uri — otpauth:// URI for manual entry

// Verify the factor
const { data: challenge } = await supabase.auth.mfa.challenge({ factorId: data.id })
await supabase.auth.mfa.verify({ factorId: data.id, challengeId: challenge.id, code: userCode })
```

**Password strength (Dashboard configuration):**
- Minimum length: 8+ characters recommended
- Require: digits, uppercase, lowercase, special characters
- Enable HaveIBeenPwned integration (Pro Plan) to reject leaked passwords
- Passwords are stored as bcrypt hashes with random salt

**Supabase-specific:** Supabase returns intentionally vague auth errors to prevent account enumeration. The JWT `aal` claim tracks assurance level (`aal1` = password only, `aal2` = MFA verified). Use `as restrictive` policies to layer MFA requirements on top of existing RLS. Password policy changes apply to new signups/changes only — existing users keep their current passwords until next change.

Reference: https://supabase.com/docs/guides/auth/auth-mfa, https://supabase.com/docs/guides/auth/password-security
