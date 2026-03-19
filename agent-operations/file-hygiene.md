# File Hygiene

## Source of Truth
- **Notion** is the single source of truth for documents, analyses, reports, and reference material
- **`working-files/`** is temporary only — migrate to Notion or delete when done
- **Repo** is for code, config, skills, agents, prompts, deployed web assets only

## Task Deliverable Rule (CRITICAL)
- **Short content** (< 2000 words): Write directly into the **Deliverable toggle** on the task page
- **Long content** (> 2000 words): Create Notion resource via `POST /resources` + `POST /resources/:id/append`, then link from Deliverable toggle
- **Code files** are the only exception — but still link from the task page
- **NEVER** put deliverables in `working-files/`, create markdown files, or leave output only in chat
- **Use Notion comments** for handoff notes and status updates — not the page body

## On SYNCUP
- Flag any loose document files outside `working-files/` for cleanup
