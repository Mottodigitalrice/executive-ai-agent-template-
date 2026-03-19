---
title: API Hardening
impact: CRITICAL
impactDescription: Without API hardening, exposed endpoints are vulnerable to abuse, DoS, and unauthorized data access
tags: api, rate-limiting, cors, rpc, surface-area, db-pre-request
---

## API Hardening

The auto-generated API exposes every table and function in the `public` schema by default. Without restricting the API surface area and adding request-level checks, attackers can enumerate your schema, abuse unprotected endpoints, and overwhelm your database. PostgREST's `db_pre_request` hook enables server-side rate limiting and validation before queries execute.

**Incorrect (all tables exposed, no rate limiting):**

```sql
-- DANGER: Every table in public schema is auto-exposed via REST API
create table public.internal_logs (id serial, message text, user_email text);
create table public.admin_config (key text, value text);
-- Both tables are now queryable by anyone with the anon key
-- No rate limiting — attacker can hammer endpoints indefinitely
```

**Correct (restricted surface area with RPC functions):**

```sql
-- Move sensitive tables out of public schema
create schema private;
create table private.internal_logs (id serial, message text, user_email text);
create table private.admin_config (key text, value text);

-- Expose only what's needed via RPC functions with validation
create function public.get_my_logs()
returns setof private.internal_logs
language sql
security definer
set search_path = ''
as $$
  select * from private.internal_logs
  where user_email = (select auth.jwt()->>'email');
$$;
```

**Server-side rate limiting with db_pre_request:**

```sql
-- Track request rates in private schema
create table private.rate_limits (
  ip inet,
  request_at timestamp default now()
);

-- Create the pre-request check function
create or replace function public.check_request()
returns void
language plpgsql
as $$
declare
  req_method text := current_setting('request.method', true);
  req_ip inet := current_setting('request.headers', true)::json->>'x-forwarded-for';
begin
  -- Only rate-limit write operations (POST/PUT/PATCH/DELETE)
  if req_method in ('POST', 'PUT', 'PATCH', 'DELETE') then
    if (select count(*) from private.rate_limits
        where ip = req_ip and request_at > now() - interval '1 minute') > 10 then
      raise exception 'Rate limit exceeded' using hint = 'Too many requests';
    end if;
    insert into private.rate_limits (ip) values (req_ip);
  end if;
end;
$$;

-- Register the pre-request hook
alter role authenticator set pgrst.db_pre_request = 'public.check_request';
notify pgrst, 'reload config';
```

**Accessing request context in policies:**

```sql
-- Inspect headers, method, path, JWT claims in any function or policy
select current_setting('request.headers', true)::json->>'user-agent';
select current_setting('request.method', true);  -- GET, POST, etc.
select current_setting('request.path', true);     -- /rest/v1/todos
select current_setting('request.jwt', true)::json;
```

**Disable the Data API entirely** if you only use Supabase for auth/storage: toggle off in Dashboard under API Settings.

**Supabase-specific:** The `pgrst.db_pre_request` hook only works with the Data API (PostgREST). It does not protect Realtime, Storage, or Auth endpoints — those require separate security measures. GET/HEAD requests run in read-only mode and cannot be rate-limited via `db_pre_request`. For custom API key validation, store keys in a `private` schema table and check the `x-app-api-key` header in your pre-request function.

Reference: https://supabase.com/docs/guides/api/securing-your-api
