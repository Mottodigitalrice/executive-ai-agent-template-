# Config Change Log

Canonical source: `agent-operations/config-changes.md`

**HARD RULE:** After modifying ANY file in `.claude/`, `.agents/`, `CLAUDE.md`, `AGENTS.md`, `CODEX.md`, `agent-operations/`, or `.mcp.json`, you MUST append an entry to `agent-operations/system-changelog/YYYY-MM-DD.md` BEFORE moving on. No exceptions.

Entry format:
- Numbered entry with descriptive title
- **Files:** list of files changed
- **What:** what was changed
- **Why:** why it was changed

If today's file doesn't exist, create it with `# YYYY-MM-DD — [Theme]` header.

This is a completion gate — the config change is not done until the changelog entry exists.
