---
title: Row Level Security Fundamentals
impact: CRITICAL
impactDescription: Tables without RLS in the public schema are fully accessible to anyone with the anon key
tags: rls, postgres, policies, auth-uid, using, with-check
---

## Row Level Security Fundamentals

RLS is the primary authorization mechanism in Supabase. Any table in the `public` schema without RLS enabled is fully accessible to the public via the anon key. Once enabled, no data is accessible until you create explicit policies. Missing or misconfigured policies are the most dangerous Supabase vulnerability.

**Incorrect (table without RLS):**

```sql
-- DANGER: This table is fully readable/writable by anyone with the anon key
create table user_data (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users,
  secret_notes text
);
-- Forgot to enable RLS — entire table exposed via REST API
```

**Correct (RLS with per-operation policies):**

```sql
create table user_data (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users,
  secret_notes text
);

alter table user_data enable row level security;

-- SELECT: users see only their own rows
create policy "Users read own data"
  on user_data for select
  to authenticated
  using ( (select auth.uid()) = user_id );

-- INSERT: users can only insert rows assigned to themselves
create policy "Users insert own data"
  on user_data for insert
  to authenticated
  with check ( (select auth.uid()) = user_id );

-- UPDATE: users can only update their own rows
create policy "Users update own data"
  on user_data for update
  to authenticated
  using ( (select auth.uid()) = user_id )
  with check ( (select auth.uid()) = user_id );

-- DELETE: users can only delete their own rows
create policy "Users delete own data"
  on user_data for delete
  to authenticated
  using ( (select auth.uid()) = user_id );
```

**USING vs WITH CHECK:**
- `USING` — filters which existing rows are visible (SELECT, UPDATE, DELETE)
- `WITH CHECK` — validates new/modified row data (INSERT, UPDATE)
- UPDATE needs both: `USING` checks the old row, `WITH CHECK` validates the new row

**Role targeting with TO:**

```sql
-- Public read access for anon users, write access for authenticated only
create policy "Public read" on profiles for select to anon, authenticated using (true);
create policy "Auth write" on profiles for insert to authenticated with check ((select auth.uid()) = user_id);
```

**Supabase-specific:** Supabase maps API requests to two Postgres roles: `anon` (unauthenticated) and `authenticated` (logged in). Always specify `to authenticated` or `to anon` in policies. The `auth.uid()` function returns NULL when no valid session exists, and `null = user_id` evaluates to false in SQL, denying access by default.

Reference: https://supabase.com/docs/guides/database/postgres/row-level-security
