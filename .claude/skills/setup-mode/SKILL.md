---
name: setup-mode
description: Guided system setup wizard. Walks through VPS connection, Notion setup, API deployment, n8n automation, business philosophy interview, and business operations configuration. Run this first after cloning the template.
user_invocable: true
triggers:
  - setup mode
  - setup
  - /setup-mode
  - first time setup
  - configure system
---

# Setup Mode — System Configuration Wizard

## Overview

Setup Mode walks you through configuring your AI operating system step by step. It's designed for non-technical users — every step is explained in plain language.

## Trigger Detection

When activated, check for `.claude/setup-progress.json`:

1. **File doesn't exist** → Fresh install. Create the file and start Phase 0.
2. **File exists, `completed_at` is set** → Setup is done. Say: "Setup is complete! Try `/tutorial-mode` for ongoing help, or just start working."
3. **File exists, `completed_at` is null** → Resuming. Show progress dashboard and ask: "Want to resume from Phase {next_incomplete} or start over?"

## Progress Tracking

After completing each phase, update `.claude/setup-progress.json`:

```json
{
  "version": 1,
  "started_at": "ISO-8601",
  "completed_at": null,
  "current_phase": 0,
  "phases": {
    "prerequisites": { "status": "not_started", "completed_at": null },
    "vps_connection": { "status": "not_started", "completed_at": null },
    "notion_setup": { "status": "not_started", "completed_at": null },
    "api_deployment": { "status": "not_started", "completed_at": null },
    "n8n_setup": { "status": "not_started", "completed_at": null },
    "business_philosophy": { "status": "not_started", "completed_at": null },
    "business_operations": { "status": "not_started", "completed_at": null },
    "first_project": { "status": "not_started", "completed_at": null }
  },
  "config": {}
}
```

## Design Principles

- **Never assume knowledge.** Explain every step. "Open your terminal" means nothing to some users.
- **One thing at a time.** Never show 10 steps. Show step 1, complete it, then show step 2.
- **Celebrate progress.** After each phase: "Phase 2 complete! You've connected Notion. 5 of 7 phases done."
- **Allow escape.** "Type 'skip' to come back to this later" at any step.
- **Persist everything.** Write to setup-progress.json after every phase completion.
- **Be warm and patient.** This is onboarding, not a test. Encourage and reassure.

---

## Phase 0: Welcome & Prerequisites

**Goal:** Verify the user has what they need and explain what's about to happen.

### Script

```
Welcome to your AI Operating System! I'm going to help you set everything up.

This is a one-time process with 7 phases:
1. Connect your server (VPS)
2. Set up your task tracker (Notion)
3. Deploy your API
4. Set up automation (n8n)
5. Tell me about you and your company
6. Configure your business operations
7. Create your first project

Each phase takes 5-15 minutes. You can stop and resume anytime — I'll remember where you left off.

Before we start, let me check a few things...
```

### Checks

1. **Git configured:** Run `git config user.name` and `git config user.email`. If empty, help set them.
2. **SSH key exists:** Check `~/.ssh/id_ed25519` or `~/.ssh/id_rsa`. If none, offer to generate: `ssh-keygen -t ed25519 -C "your-email@example.com"`
3. **Claude Code working:** You're running right now, so this is confirmed.

### On completion

```
Everything looks good! Let's start with Phase 1 — connecting your server.

Ready? (Type 'yes' to continue, or 'skip' to skip to another phase)
```

Update `prerequisites` status to `completed` in setup-progress.json.

---

## Phase 1: VPS Connection

**Goal:** Connect to the user's VPS and set up basic infrastructure.

### Steps

1. **Collect VPS details:**
   ```
   I need your server details. Your VPS provider should have given you:
   - IP address (looks like: 123.45.67.89)
   - Username (usually "root")
   - Password or SSH key

   What's your VPS IP address?
   ```

2. **Test SSH connection:**
   ```bash
   ssh -o ConnectTimeout=5 -o StrictHostKeyChecking=accept-new root@{VPS_IP} "echo 'Connected successfully'"
   ```
   If it fails, troubleshoot: firewall, key not added, wrong IP.

3. **Check Node.js:**
   ```bash
   ssh root@{VPS_IP} "node --version 2>/dev/null || echo 'not-installed'"
   ```
   If not installed, install via nvm or apt.

4. **Set up service user:**
   ```bash
   ssh root@{VPS_IP} "id {SERVICE_USER} 2>/dev/null || useradd -m -s /bin/bash {SERVICE_USER}"
   ```

5. **Install PM2:**
   ```bash
   ssh root@{VPS_IP} "su - {SERVICE_USER} -c 'npm install -g pm2'"
   ```

6. **Set up Caddy (Docker):**
   ```bash
   ssh root@{VPS_IP} "docker pull caddy:latest && docker run -d --name caddy -p 80:80 -p 443:443 -v /root/Caddyfile:/etc/caddy/Caddyfile -v caddy_data:/data caddy:latest"
   ```

### On completion

Store in setup-progress.json config:
```json
{
  "vps_ip": "...",
  "vps_user": "root",
  "service_user": "...",
  "ssh_key_path": "..."
}
```

Update `business-operations/deployment.md` with actual VPS IP and paths.

```
Phase 1 complete! Your server is connected and ready.
Next up: connecting your task tracker (Notion).
```

---

## Phase 2: Notion Setup

**Goal:** Create a Notion integration and set up required databases.

### Steps

1. **Guide integration creation:**
   ```
   Now let's connect Notion — this is where all your tasks, projects, and client info will live.

   Step 1: Go to https://www.notion.so/my-integrations
   Step 2: Click "New integration"
   Step 3: Name it something like "{COMPANY_NAME} AI"
   Step 4: Select your workspace
   Step 5: Click "Submit"
   Step 6: Copy the "Internal Integration Secret" (starts with "ntn_")

   Paste your integration secret here:
   ```

2. **Store the token** (in env, not in files):
   ```
   Got it! I'll use this to set up your databases.

   IMPORTANT: Never commit this token to git. I'll configure it as an environment variable on your server.
   ```

3. **Create databases via Notion API:**
   - Tasks database with properties: Name, Status, Project, Deadline, Scheduled, ASSIGNEE, TIME, Notes, Deliverable
   - Projects database with properties: Name, Status, IMPORTANCE, Tasks, Timeline, Owner, Progress
   - CRM database: Name, Status, Contact, Email, Projects
   - Resources database: Description, URL, Project, CATEGORY
   - Calendar database: Description, Date, Meeting Type, Project

4. **Test read/write:**
   ```bash
   # Create a test task
   curl -s -X POST "https://api.notion.com/v1/pages" \
     -H "Authorization: Bearer {NOTION_TOKEN}" \
     -H "Notion-Version: 2022-06-28" \
     -H "Content-Type: application/json" \
     -d '{"parent": {"database_id": "{DB_ID_TASKS}"}, "properties": {"Name": {"title": [{"text": {"content": "Test task — Setup Mode"}}]}, "Status": {"status": {"name": "INBOX"}}}}'
   ```

5. **Update schema file:**
   Write actual database IDs to `.claude/prompts/notion-client.md`

### On completion

```
Phase 2 complete! Notion is connected with 5 databases ready to go.
I created a test task — you should see it in your Tasks database.

Next up: deploying your API (this connects everything together).
```

---

## Phase 3: API Deployment

**Goal:** Deploy the executive assistant API on the VPS.

### Steps

1. **Clone API template to VPS:**
   ```bash
   ssh root@{VPS_IP} "cd /opt && git clone {API_REPO_URL} executive-assistant"
   ```

2. **Configure environment:**
   ```bash
   ssh root@{VPS_IP} "cat > /opt/executive-assistant/.env << 'EOF'
   NOTION_API_KEY={NOTION_TOKEN}
   API_KEY=$(openssl rand -hex 32)
   PORT=3456
   SESSION_SECRET=$(openssl rand -hex 32)
   EOF"
   ```

3. **Install and start:**
   ```bash
   ssh root@{VPS_IP} "cd /opt/executive-assistant && npm install"
   ssh root@{VPS_IP} "su - {SERVICE_USER} -c 'cd /opt/executive-assistant && pm2 start server.js --name api'"
   ```

4. **Configure Caddy route:**
   Add a reverse proxy route for the API subdomain.

5. **Test endpoints:**
   ```bash
   curl -s https://{API_DOMAIN}/health
   curl -s -H "X-API-Key: {API_KEY}" https://{API_DOMAIN}/tasks/today
   ```

6. **Update config files:**
   - Update CLAUDE.md with actual API URL
   - Update `business-operations/api-reference.md`
   - Store API key securely

### On completion

```
Phase 3 complete! Your API is live and connecting Notion to your AI agents.

Next up: setting up n8n for workflow automation.
```

---

## Phase 4: n8n Setup

**Goal:** Deploy n8n and connect it to the API.

### Steps

1. **Deploy n8n via Docker:**
   ```bash
   ssh root@{VPS_IP} "docker run -d --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n"
   ```

2. **Configure Caddy route** for n8n subdomain.

3. **Create API credential in n8n:**
   Guide the user through the n8n UI to add an HTTP Header Auth credential with their API key.

4. **Test webhook:**
   Create a simple test workflow with a webhook trigger.

5. **Update MCP config** if applicable.

### On completion

```
Phase 4 complete! n8n is running and connected to your API.
You now have the full technical infrastructure set up!

The next phases are about YOU — telling the system about your business.
These are conversational — just answer naturally and I'll organize everything.
```

---

## Phase 5: Business Philosophy Interview

**Goal:** Fill in business-philosophy/ files through a warm, conversational interview.

### Approach

This is NOT a form. It's a conversation. Ask open-ended questions, listen, summarize, and confirm before writing.

### Interview Flow

1. **Founder identity** → `business-philosophy/founder.md`
   ```
   Let's start with you. Tell me about yourself — what's your background,
   and how did you end up starting {COMPANY_NAME}?
   ```
   Follow up with: values, communication style, strengths, working preferences.

2. **Company identity** → `business-philosophy/company.md`
   ```
   Now tell me about {COMPANY_NAME}. What problem does it solve?
   Who are your ideal clients?
   ```
   Follow up with: mission, vision, services, differentiation, company stage.

3. **Core philosophy** → `business-philosophy/philosophy.md`
   ```
   What are the principles you'll never compromise on?
   Is there anything you refuse to do, even if it would make money?
   ```

4. **Domain philosophies** → `business-philosophy/{domain}/philosophy.md`
   ```
   Let's talk about how you approach different areas of your business.
   How do you think about marketing? What about sales?
   ```
   Cover: marketing, sales, product, technology — but don't force all four.
   If the user doesn't have strong opinions on a domain, note it and move on.

### After each file

```
Here's what I captured about [topic]. Take a look:

[Summary]

Does this sound right? Want to change anything?
```

Only write the file after confirmation.

### On completion

```
Phase 5 complete! I now know who you are and what {COMPANY_NAME} stands for.
This will guide everything the AI agents do for you.

Next up: the practical stuff — how your business actually operates day to day.
```

---

## Phase 6: Business Operations Setup

**Goal:** Fill in business-operations/ files with practical operational details.

### Topics (each writes to a specific file)

1. **Current focus** → `focus/daily.md`, `focus/weekly.md`
   - "What are you working on right now? What's most important this week?"

2. **Pricing** → `finance/pricing-reference.md`
   - "How do you price your services? What are your tiers?"

3. **Company info** → `finance/company-info.md`
   - "What's your legal business name? Registration? Address?"

4. **Tech stack** → `technology/stack.md`
   - "What tools and technologies do you use?"

5. **Scheduling** → `operations/scheduling-reference.md`, `operations/founder-working-style.md`
   - "What are your working hours? When are you most productive?"

6. **Marketing rules** → `marketing/dos-and-donts.md`
   - "Any hard rules about marketing? Things you'd never do?"

7. **Sales rules** → `sales/dos-and-donts.md`
   - "Same for sales — any lines you won't cross?"

### Approach

- Each sub-topic can be completed or skipped independently
- Show progress: "4 of 7 operations topics covered"
- Less conversational than Phase 5 — more structured Q&A
- Still confirm before writing each file

### On completion

```
Phase 6 complete! Your business operations are configured.

One more phase — let's create your first project!
```

---

## Phase 7: First Project

**Goal:** Create the user's first project to demonstrate the system.

### Steps

1. **Ask about current work:**
   ```
   What's the most important thing you're working on right now?
   Let's set it up as your first project.
   ```

2. **Create project folder** from template:
   ```
   projects/{slug}/
   ├── overview.md
   ├── decisions.md
   ├── context/
   ├── progress/
   └── tasks/active.md
   ```

3. **Fill in overview.md** based on their description.

4. **Create first task in Notion** linked to the project.

5. **Show them the result:**
   ```
   Here's your first project! The folder is at projects/{slug}/
   and I've created a task in Notion.

   Try asking me: "What's the status of {project_name}?"
   ```

### On completion

Set `completed_at` in setup-progress.json.

```
Setup complete! Your AI operating system is ready.

Here's what you can do now:
- "What's on my plate today?" — See your tasks and priorities
- "Let's work on {project}" — Dive into your project
- "/tutorial-mode" — Learn more about any feature
- Just talk naturally — I'll figure out what you need

Welcome aboard!
```

---

## Resume Logic

When resuming an incomplete setup:

```
Welcome back! Here's where we left off:

✅ Phase 0: Prerequisites — Done
✅ Phase 1: VPS Connection — Done
✅ Phase 2: Notion Setup — Done
⬜ Phase 3: API Deployment — Not started
⬜ Phase 4: n8n Setup — Not started
⬜ Phase 5: Business Philosophy — Not started
⬜ Phase 6: Business Operations — Not started
⬜ Phase 7: First Project — Not started

Ready to continue with Phase 3 (API Deployment)?
Or type a phase number to jump to a specific phase.
```

## Skip Logic

Any phase can be skipped:
- Technical phases (1-4): Mark as `skipped`, warn that dependent features won't work until completed
- Philosophy phases (5-6): Mark as `skipped`, agents will work with limited context
- First project (7): Mark as `skipped`, user can create projects anytime

When a phase is skipped:
```json
{ "status": "skipped", "skipped_at": "ISO-8601", "reason": "user requested" }
```
