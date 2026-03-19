---
title: User Data Hardening
impact: MEDIUM
impactDescription: Failed auth triggers block all signups; storage ownership prevents user deletion
tags: auth, triggers, user-deletion, testing
---

## User Data Hardening

Auth triggers that fail will block user signups entirely. Storage object ownership prevents user deletion. These are production-breaking issues that must be tested before deployment. Defensive trigger code, proper error handling, and understanding deletion constraints are essential.

**Incorrect (trigger with unhandled error blocks signups):**

```sql
create function public.handle_new_user()
returns trigger language plpgsql
security definer set search_path = ''
as $$
begin
  -- If this INSERT fails (constraint violation, null error, etc.),
  -- the ENTIRE signup transaction rolls back. No user is created.
  insert into public.profiles (id, full_name, avatar_url)
  values (
    new.id,
    new.raw_user_meta_data ->> 'full_name',
    new.raw_user_meta_data ->> 'avatar_url'
  );
  return new;
end;
$$;
```

**Correct (defensive trigger with error handling):**

```sql
create function public.handle_new_user()
returns trigger language plpgsql
security definer set search_path = ''
as $$
begin
  insert into public.profiles (id, full_name)
  values (
    new.id,
    coalesce(new.raw_user_meta_data ->> 'full_name', '')
  );
  return new;
exception
  when others then
    -- Log error but don't block signup
    raise warning 'Profile creation failed for user %: %', new.id, sqlerrm;
    return new;
end;
$$;
```

**User deletion constraints:**

```sql
-- Problem: cannot delete user who owns storage objects
-- Solution: delete storage objects first, then delete user

-- Check for owned objects before deletion
select * from storage.objects where owner = 'user-uuid-here';

-- Delete objects, then delete user via admin API
-- supabase.auth.admin.deleteUser(userId)
```

**Supabase-specific:** If a trigger on `auth.users` fails, the entire signup transaction is rolled back and no user is created. Always test triggers in a staging environment before deploying to production. Deleting a user from `auth.users` does NOT automatically sign them out — their JWT remains valid until it expires. You cannot delete a user who owns storage objects; remove their objects first. Use `coalesce()` for optional metadata fields to prevent null constraint violations.

Reference: https://supabase.com/docs/guides/auth/managing-user-data
