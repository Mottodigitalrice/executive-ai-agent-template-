---
title: User Data Security Fundamentals
impact: MEDIUM
impactDescription: Exposing user data without RLS or misusing auth schema leads to unauthorized data access
tags: auth, user-data, rls, triggers
---

## User Data Security Fundamentals

Supabase enforces a security boundary: the `auth.users` table is NOT exposed through the auto-generated API. Developers must create custom user tables in the `public` schema with foreign keys to `auth.users` and RLS enabled. Without RLS on these tables, any client with the anon key can read all user data.

**Incorrect (user table without RLS):**

```sql
create table public.profiles (
  id uuid references auth.users,
  full_name text,
  email text,
  phone text
);
-- No RLS = any client can SELECT * FROM profiles and see all user data
```

**Correct (user table with RLS and cascade deletion):**

```sql
create table public.profiles (
  id uuid not null references auth.users on delete cascade,
  full_name text,
  phone text,
  primary key (id)
);

alter table public.profiles enable row level security;

create policy "users can view own profile"
on public.profiles for select
to authenticated
using (id = auth.uid());

create policy "users can update own profile"
on public.profiles for update
to authenticated
using (id = auth.uid());
```

**Auto-populate via trigger:**

```sql
create function public.handle_new_user()
returns trigger language plpgsql
security definer set search_path = ''
as $$
begin
  insert into public.profiles (id, full_name)
  values (new.id, new.raw_user_meta_data ->> 'full_name');
  return new;
end;
$$;

create trigger on_auth_user_created
  after insert on auth.users
  for each row execute procedure public.handle_new_user();
```

**Supabase-specific:** Only use primary keys as foreign key references for `auth.users` — other columns may change without notice. The `on delete cascade` ensures profile cleanup when users are deleted. Use `security definer` with `set search_path = ''` on triggers that access the `auth` schema. The `auth` schema is managed by Supabase; never modify it directly.

Reference: https://supabase.com/docs/guides/auth/managing-user-data
