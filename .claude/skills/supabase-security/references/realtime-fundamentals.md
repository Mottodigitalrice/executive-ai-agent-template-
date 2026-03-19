---
title: Realtime Authorization Fundamentals
impact: MEDIUM
impactDescription: Unsecured realtime channels leak data to any connected client
tags: realtime, rls, authorization, websocket
---

## Realtime Authorization Fundamentals

Supabase Realtime has three features (Broadcast, Presence, Postgres Changes), each with different authorization models. By default, channels are public. Without proper authorization, any authenticated (or anonymous) client can subscribe to channels and receive data they should not see. Postgres Changes respects RLS on the source tables, but Broadcast and Presence require separate channel-level authorization.

**Incorrect (public channel — any client can join):**

```typescript
// Anyone can subscribe and receive all broadcast messages
const channel = supabase.channel('private-room-123')
channel.on('broadcast', { event: 'message' }, (payload) => {
  console.log(payload) // Sensitive data exposed to all subscribers
})
channel.subscribe()
```

**Correct (private channel with RLS on realtime.messages):**

```sql
-- 1. Disable "Allow public access" in Realtime Settings
-- 2. Create RLS policy on realtime.messages
create policy "users can only join their rooms"
on "realtime"."messages"
for select
to authenticated
using (
  exists (
    select 1 from rooms_users
    where user_id = auth.uid()
    and room_topic = realtime.topic()
  )
);
```

```typescript
// Client must set private: true
const channel = supabase.channel('private-room-123', {
  config: { private: true },
})
channel.on('broadcast', { event: 'message' }, (payload) => {
  console.log(payload)
})
channel.subscribe()
```

**Supabase-specific:** Postgres Changes authorization is handled by RLS on the underlying database tables, NOT by channel authorization. The `private` flag and `realtime.messages` policies control Broadcast and Presence only. Authorization is checked when the client subscribes and when a new JWT is sent via `access_token` message. Keep JWT expiration windows short since policies are cached during the connection.

Reference: https://supabase.com/docs/guides/realtime/authorization
