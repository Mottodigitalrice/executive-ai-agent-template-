---
title: RLS Performance and Hardening
impact: CRITICAL
impactDescription: Naive RLS policies cause 100-1000x slowdowns and security definer misuse can bypass all protections
tags: rls, performance, security-definer, indexing, auth-uid-select-wrap
---

## RLS Performance and Hardening

RLS policies execute on every row access. Without optimization, a simple `auth.uid()` check can take 179ms per query. Wrapping it in `(select ...)` drops that to 9ms. For complex policies with joins, the difference is 11,000ms vs 7ms. These are not micro-optimizations — they determine whether your app is usable.

**Incorrect (direct auth.uid() call):**

```sql
-- SLOW: auth.uid() is re-evaluated for EVERY row in the table
create policy "Users read own data"
  on large_table for select
  to authenticated
  using ( auth.uid() = user_id );  -- 179ms per query
```

**Correct (wrapped in select):**

```sql
-- FAST: (select auth.uid()) is cached once per statement via initPlan
create policy "Users read own data"
  on large_table for select
  to authenticated
  using ( (select auth.uid()) = user_id );  -- 9ms per query (95% faster)
```

**Always index RLS policy columns:**

```sql
-- Without index: 171ms. With index: <0.1ms (99.94% improvement)
create index idx_large_table_user_id on large_table using btree (user_id);
```

**Security definer functions for complex checks:**

```sql
-- Place in a NON-EXPOSED schema (never public)
create function private.user_has_role(required_role text)
returns boolean
language plpgsql
security definer  -- runs with creator privileges, bypasses RLS for this query
set search_path = ''  -- prevent search_path injection
as $$
begin
  return exists (
    select 1 from public.user_roles
    where user_id = (select auth.uid())
      and role = required_role
  );
end;
$$;

-- Use in policy: 11,000ms without definer -> 7ms with (99.94% faster)
create policy "Admins read all"
  on sensitive_table for select
  to authenticated
  using ( (select private.user_has_role('admin')) );
```

**Minimize joins in policies:**

```sql
-- SLOW: joins source table to target (9,000ms)
create policy "Team access" on documents for select to authenticated
  using ( (select auth.uid()) in (
    select user_id from team_members where team_members.team_id = team_id
  ));

-- FAST: fetches user's teams first, no join (20ms)
create policy "Team access" on documents for select to authenticated
  using ( team_id in (
    select team_id from team_members where user_id = (select auth.uid())
  ));
```

**Always add client-side filters alongside RLS:**

```javascript
// Good: explicit filter helps Postgres build better query plans
const { data } = await supabase.from('todos').select().eq('user_id', userId)
// Without .eq(): 171ms. With .eq(): 9ms (95% faster)
```

**Supabase-specific:** Views bypass RLS by default (they run as the `postgres` role). On PostgreSQL 15+, use `create view ... with (security_invoker = true)` to enforce RLS. Never create security definer functions in the `public` schema — they would be callable via the REST API. Always specify roles with `TO` in policies to skip evaluation for non-matching roles.

Reference: https://supabase.com/docs/guides/database/postgres/row-level-security
