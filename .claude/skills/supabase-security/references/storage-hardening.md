---
title: Storage Hardening
impact: HIGH
impactDescription: Unrestricted uploads enable malware hosting and storage abuse
tags: storage, uploads, mime-types, signed-urls, validation
---

## Storage Hardening

Beyond RLS policies, Supabase buckets support content-type restrictions and file size limits enforced at upload time. Signed URLs for private files should use short expiration times. Uploads should target new paths rather than overwriting existing files, since CDN propagation delays can serve stale content. Server-side validation is the only reliable defense -- client-side checks are trivially bypassed.

**Incorrect (accepting any file type, no size limit):**

```typescript
// No restrictions -- users can upload executables, huge files, anything
const { data } = await supabase.storage.createBucket('uploads', {
  public: false,
  // No allowedMimeTypes -- accepts .exe, .sh, .php
  // No fileSizeLimit -- accepts multi-GB files
})

// Signed URL with excessive expiration
const { data: url } = await supabase.storage
  .from('uploads')
  .createSignedUrl('file.pdf', 604800) // 7 days -- too long
```

**Correct (restricted MIME types, size limits, short-lived signed URLs):**

```typescript
// Bucket with content-type and size restrictions
const { data } = await supabase.storage.createBucket('uploads', {
  public: false,
  allowedMimeTypes: ['image/jpeg', 'image/png', 'application/pdf'],
  fileSizeLimit: '5MB',
})

// Short-lived signed URL (1 hour)
const { data: url } = await supabase.storage
  .from('uploads')
  .createSignedUrl('file.pdf', 3600) // 1 hour expiration

// Upload to unique paths instead of overwriting
const path = `${userId}/${crypto.randomUUID()}.pdf`
await supabase.storage.from('uploads').upload(path, file, {
  contentType: 'application/pdf',
  upsert: false, // reject if path exists (default)
})
```

**Supabase-specific:** The `allowedMimeTypes` parameter supports wildcards (e.g., `['image/*']`). Uploads violating MIME type or size restrictions are rejected server-side with an error. Standard uploads work for files up to 6MB; use TUS resumable uploads for larger files. With `upsert: false` (default), concurrent uploads to the same path result in only the first succeeding -- others get a `400 Asset Already Exists` error.

Reference: https://supabase.com/docs/guides/storage/buckets/creating-buckets
