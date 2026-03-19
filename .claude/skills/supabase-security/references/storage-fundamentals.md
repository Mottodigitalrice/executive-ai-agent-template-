---
title: Storage Fundamentals
impact: HIGH
impactDescription: Misconfigured storage buckets expose private files to the public internet
tags: storage, rls, buckets, access-control
---

## Storage Fundamentals

Supabase Storage uses Postgres RLS to control file access. By default, no uploads are allowed without explicit RLS policies. Buckets are private by default. Public buckets serve files via CDN URLs accessible to anyone; private buckets require signed URLs or authenticated requests. Choosing the wrong bucket type for sensitive files means permanent public exposure.

**Incorrect (public bucket for sensitive files):**

```typescript
// Public bucket -- every file is accessible via direct URL forever
const { data } = await supabase.storage.createBucket('user-documents', {
  public: true, // anyone can access uploaded files
})

// Files accessible at:
// https://[project].supabase.co/storage/v1/object/public/user-documents/tax-return.pdf
```

**Correct (private bucket with RLS policies):**

```sql
-- Create private bucket (default)
insert into storage.buckets (id, name, public)
values ('user-documents', 'user-documents', false);

-- Users can only upload to their own folder
create policy "Users upload to own folder"
on storage.objects for insert to authenticated
with check (
  bucket_id = 'user-documents' and
  (storage.foldername(name))[1] = (select auth.jwt()->>'sub')
);

-- Users can only read their own files
create policy "Users read own files"
on storage.objects for select to authenticated
using (
  bucket_id = 'user-documents' and
  owner_id = (select auth.uid())
);
```

**Supabase-specific:** Storage operations map to Postgres permissions: upload = INSERT, download = SELECT, overwrite/upsert = SELECT + UPDATE + INSERT, delete = DELETE. The `service_role` key bypasses all RLS policies on storage. Private files are served via `/storage/v1/object/authenticated/` with an Authorization header, or via time-limited signed URLs.

Reference: https://supabase.com/docs/guides/storage/security/access-control
