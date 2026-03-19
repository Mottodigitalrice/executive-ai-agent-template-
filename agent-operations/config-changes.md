# Config Change Log

When modifying `.claude/`, `.agents/`, `CLAUDE.md`, `AGENTS.md`, `CODEX.md`, `agent-operations/`, or `.mcp.json`:

## 1. Local Changelog (Always)
Append to `agent-operations/system-changelog/YYYY-MM-DD.md` with:
- Numbered entry with descriptive title
- **Files:** list of files changed
- **What:** what was changed
- **Why:** why it was changed

If the file doesn't exist yet for today, create it with a `# YYYY-MM-DD — [Theme]` header.

## 2. Git Tag (Before Risky Changes)
`git tag pre-[description]-v1` — so we can revert if needed.

## 3. Notion Resource (Optional, for Major Changes)
Create a resource in the **CLAUDE CODE SETUP** project (ID: `{NOTION_DB_ID}`).
Title format: `[Area] — YYYY-MM-DD [Summary]`
