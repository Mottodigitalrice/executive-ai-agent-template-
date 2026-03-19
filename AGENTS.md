# {COMPANY_NAME} — AI Operating System

## About

{COMPANY_NAME} uses an AI-powered executive operating system to coordinate all business operations through specialized AI agents. This repo is the executive operating system: it coordinates work through AI agents managed by founder {FOUNDER_NAME}.

The system follows an EOS (Entrepreneurial Operating System) pattern where a single Coordinator routes work to domain-specialist agents.

## How This System Works

```
Human ({FOUNDER_NAME})
  └── Coordinator (Integrator)
        ├── Strategic Agents (C-Suite: CPO, CTO, CMO, COO, CFO)
        │     └── Execution Specialists (Vendors: notion-ops, researcher, content-writer, vps-ops, n8n-builder)
        ├── Skills (workflow procedures in .claude/skills/)
        ├── Knowledge Base (business-philosophy/, business-operations/, agent-operations/)
        └── External Systems (Notion, n8n, VPS, Google Calendar)
```

All work flows through the Coordinator. Agents never bypass it or communicate directly.

## Core Rules

These apply regardless of which AI tool runs the system.

**Delegation:** The Coordinator routes work — it never does domain work directly. Before any substantive task, identify the agent who owns the domain and dispatch them. Exceptions: quick lookups (<30s), routing/triage, config changes, or the human says "just you and me."

**Handoff:** When an agent finishes a task: assign to human, set status WAITING, place deliverable in the task tracker. Never mark COMPLETED without explicit human approval.

**Task Management:** Number tasks continuously across date groups (Overdue, Today, Tomorrow...). Show project name. Inbox = status INBOX + no deadline + no project.

**Scheduling:** Deadline = hard promise (human-only, never change). Scheduled = work date (freely reschedulable). Promise Rule: promised tasks need Deadline + Promise To + TIME. Deep Focus morning block for tasks >1hr only.

**File Hygiene:** Task tracker (Notion) is source of truth for deliverables. Short deliverables go inline. Long deliverables go as linked resources. Never leave deliverables in temporary folders.

**Project Work:** Always read `projects/{slug}/overview.md` before any project work. Log progress daily in `progress/YYYY-MM-DD.md`. Keep overview current when decisions or status change. Code in `DEVELOPMENT/`, docs in `projects/`.

**File Placement:** Three layers, strict separation. `business-philosophy/` = WHY (values, identity). `business-operations/` = HOW the business runs (SOPs, playbooks). `agent-operations/` = HOW the AI system works (delegation, handoff). Never mix layers.

**Checkpoints:** When agents finish significant work needing human input, create a checkpoint task with: Decisions Needed, FYI, Files to Review.

**Config Changes:** After modifying agent config, operating rules, or system files, append an entry to `agent-operations/system-changelog/YYYY-MM-DD.md` before moving on.

**Ideas Pipeline:** Capture raw thoughts separately from task inbox. Route to project tasks or archive after triage.

## Folder Structure

```
├── business-philosophy/    # WHY — values, identity, beliefs (owner-controlled, read-only)
│   ├── founder.md          # Founder identity, values, communication style
│   ├── company.md          # Mission, vision, client criteria, differentiation
│   ├── philosophy.md       # Core principles, refusals, growth philosophy
│   └── {domain}/           # Domain philosophy (marketing, sales, product, technology)
├── business-operations/    # HOW the business runs — SOPs, playbooks, references
│   ├── focus/              # Daily/weekly/monthly/annual priorities (overrides task tracker)
│   ├── finance/            # Pricing, cost model, company info
│   ├── marketing/          # Content calendar, dos/donts
│   ├── sales/              # Client playbook, dos/donts
│   ├── product/            # Launch checklist, dos/donts
│   ├── technology/         # Stack, architecture decisions, dos/donts
│   ├── operations/         # Scheduling, founder working style
│   ├── deployment.md       # VPS, Vercel deploy procedures
│   └── api-reference.md    # API endpoints
├── agent-operations/       # HOW the AI system works — same for every client
│   ├── mandatory-delegation.md, handoff-protocol.md, task-management.md, ...
│   └── file-placement-rule.md
├── projects/               # Per-project documentation
├── DEVELOPMENT/            # Code templates + active builds
├── ideas/                  # Central idea capture and routing
└── .claude/                # Tool-specific wiring (agents, rules, skills, prompts)
```

## Project Structure

```
projects/{slug}/
├── overview.md             # Read FIRST, every session
├── decisions.md            # Human-confirmed decisions
├── context/                # PRDs, briefs, research, images
├── progress/               # Dated work logs (YYYY-MM-DD.md)
└── tasks/
    └── active.md           # Local task board
```

## Agent Roles

### Strategic (C-Suite)

| Agent | Domain |
|-------|--------|
| **CPO** | Product strategy, project management, task execution |
| **CTO** | Tech architecture, code quality, infrastructure |
| **CMO** | Marketing, content, outreach, brand voice |
| **COO** | Operations, scheduling, client management |
| **CFO** | Finance, budgets, pricing, financial analysis |

### Execution (Vendors — any C-suite agent can hire)

| Agent | Purpose |
|-------|---------|
| **notion-ops** | All task tracker reads/writes, deliverables, handoffs |
| **researcher** | Content ingestion (transcripts, web, books), structured summaries |
| **content-writer** | Written content, document generation, founder's voice |
| **vps-ops** | SSH, PM2, Docker, log analysis, deployments |
| **n8n-builder** | Build, debug, optimize n8n workflows |

### Delegation Flow
Human → Coordinator → C-Suite → Vendors

## Knowledge Base

| Path | Contains | Load When |
|------|----------|-----------|
| `business-operations/focus/` | Today's priorities (overrides task tracker) | **Every session start** |
| `business-philosophy/company.md` | Company identity, mission, values | Content, proposals |
| `business-philosophy/founder.md` | How the founder thinks and communicates | Writing in their voice |
| `business-philosophy/{domain}/` | Domain philosophy and principles | Domain-specific work |
| `business-operations/{dept}/` | Tactical playbooks, reference material | Execution work |
| `agent-operations/` | AI system SOPs (handoff, delegation, etc.) | When procedures needed |
| `projects/{slug}/` | Per-project docs, context, progress | Project work |
