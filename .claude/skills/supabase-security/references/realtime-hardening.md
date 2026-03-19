---
title: Realtime Channel Hardening
impact: MEDIUM
impactDescription: Broadcasting sensitive data or missing write policies allows unauthorized message injection
tags: realtime, broadcast, presence, data-leaks
---

## Realtime Channel Hardening

Beyond basic authorization, realtime channels need write policies (to prevent message injection), data filtering (to avoid leaking sensitive fields), and proper separation of Broadcast/Presence/Postgres Changes authorization. Without write policies, any authenticated user who can read a channel can also broadcast to it.

**Incorrect (read-only policy — anyone authenticated can broadcast):**

```sql
-- Only checks SELECT, no INSERT policy
create policy "authenticated can read"
on "realtime"."messages"
for select to authenticated
using (true);
-- Missing INSERT policy means broadcast writes are uncontrolled
```

**Correct (separate read and write policies per feature):**

```sql
-- Read: users can listen to their rooms (Broadcast + Presence)
create policy "room members can listen"
on "realtime"."messages"
for select to authenticated
using (
  exists (
    select 1 from rooms_users
    where user_id = auth.uid()
    and room_topic = realtime.topic()
    and extension in ('broadcast', 'presence')
  )
);

-- Write: only room members can send broadcast messages
create policy "room members can broadcast"
on "realtime"."messages"
for insert to authenticated
with check (
  exists (
    select 1 from rooms_users
    where user_id = auth.uid()
    and room_topic = realtime.topic()
    and extension = 'broadcast'
  )
);
```

**Data filtering for Postgres Changes:**

```sql
-- RLS on source table controls what records are visible
-- Only show users their own orders via realtime
create policy "users see own orders"
on "public"."orders"
for select to authenticated
using (user_id = auth.uid());
-- Postgres Changes subscribers only receive matching rows
```

**Supabase-specific:** Authorization policies are cached for the duration of the WebSocket connection — the database is not queried for every message. Policies refresh when a client first subscribes or sends a new JWT via `access_token`. Use `realtime.topic()` in policies to reference the channel name. Use `extension in ('broadcast', 'presence')` to scope policies to specific features.

Reference: https://supabase.com/docs/guides/realtime/authorization
