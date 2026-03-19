---
title: Account Enumeration Prevention
impact: MEDIUM
impactDescription: Distinguishing between existing and non-existing accounts enables targeted credential attacks
tags: auth, enumeration, error-messages, security
---

## Account Enumeration Prevention

Account enumeration allows attackers to determine which email addresses have accounts, enabling targeted phishing and credential stuffing. Supabase Auth intentionally returns vague, uniform error messages that do not distinguish between "wrong password," "user does not exist," or "account uses social login only." Custom error handling that overrides this behavior re-introduces the vulnerability.

**Incorrect (custom error messages that leak user existence):**

```typescript
const { error } = await supabase.auth.signInWithPassword({ email, password })

if (error) {
  // These messages reveal whether the account exists
  if (error.message.includes('not found')) {
    showError('No account exists with this email') // Leaks: email not registered
  } else if (error.message.includes('Invalid')) {
    showError('Wrong password, try again') // Leaks: account exists
  }
}
```

**Correct (uniform error messages regardless of failure reason):**

```typescript
const { error } = await supabase.auth.signInWithPassword({ email, password })

if (error) {
  // Same message for all auth failures — attacker learns nothing
  showError('Invalid email or password')

  // Log the actual error server-side for debugging
  console.error('Auth error:', error.message)
}
```

**Additional enumeration vectors to block:**

```typescript
// Signup: don't reveal if email is already taken
const { error } = await supabase.auth.signUp({ email, password })
if (error) {
  // Don't say "Email already registered"
  showError('Check your email to continue')
}

// Password reset: don't confirm email exists
const { error } = await supabase.auth.resetPasswordForEmail(email)
// Always show success message regardless of whether email exists
showMessage('If an account exists, you will receive a reset link')
```

**Supabase-specific:** Supabase Auth returns uniform error messages by default to prevent enumeration. Do not parse error messages to provide more specific feedback to users. The signup flow may return a fake success for already-registered emails to prevent enumeration. For password reset, always show the same success message regardless of whether the email exists in the system.

Reference: https://supabase.com/docs/guides/auth
