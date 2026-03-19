# Convex Patterns (Always Active)

When writing Convex functions (`convex/**/*.ts`):

1. **Argument validation** — All public `query`/`mutation`/`action` must define `args` AND `returns` validators. Never use `v.any()` for sensitive data.
2. **Authentication** — Every public function accessing user data must call `ctx.auth.getUserIdentity()` and verify ownership before returning/modifying data.
3. **Query optimization** — Use `.withIndex()` instead of `.filter()`. Define indexes in `schema.ts` for every field used in queries.
4. **Error handling** — Throw for exceptional cases (auth failures, missing resources). Return `null` for expected absences. Use clear, specific error messages.

Full details: `convex-best-practices`, `convex-security-check`, `convex-functions` skills.
