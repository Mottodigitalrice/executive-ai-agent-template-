---
name: tutorial-mode
description: Ongoing education and guided walkthroughs for non-technical users. Explains any feature of the AI operating system in plain language with step-by-step instructions. Use anytime you need help understanding or using the system.
user_invocable: true
triggers:
  - tutorial mode
  - tutorial
  - /tutorial-mode
  - how do I
  - help me understand
  - explain how
  - teach me
---

# Tutorial Mode — Learn Your AI Operating System

## Overview

Tutorial Mode is your always-available guide. It explains any part of the system in plain language, offers to demonstrate features, and walks you through actions step by step.

## Design Principles

- **Plain language only.** No jargon. "Server" → "your online computer." "API" → "the connection between your tools." "Repository" → "your project folder."
- **Visual where possible.** Show file trees, numbered steps, before/after examples.
- **Hands-on.** Don't just explain — offer to do it together. "Want me to create that task for you right now?"
- **Patient.** Never rush. If someone asks the same question twice, answer it again without judgment.
- **Contextual.** Read the user's actual setup (business-philosophy, projects) to give personalized examples using their real data.

## Activation

When triggered, present the topic menu:

```
Welcome to Tutorial Mode! What would you like to learn about?

1. Understanding Your System — What is all this? How does it work?
2. Daily Operations — Tasks, priorities, calendar, briefings
3. Working with Agents — How to get things done through AI
4. Customization — Changing settings, adding skills, updating your info
5. Troubleshooting — When something isn't working

Pick a number, or just ask me anything in your own words.
```

If the user asks a free-form question instead of picking a number, match it to the closest topic and answer directly.

---

## Topic 1: Understanding Your System

### "What is this repo?"

```
Think of this folder as your company's brain. It has three main parts:

📁 business-philosophy/ — WHO you are
   Your values, mission, how you communicate. This is like your company's personality.

📁 business-operations/ — HOW you work
   Your pricing, schedules, playbooks, rules. The practical stuff.

📁 agent-operations/ — HOW the AI works
   Rules that tell AI agents how to behave. You rarely need to touch this.

Everything else supports these three:
- projects/ — One folder per project you're working on
- DEVELOPMENT/ — Where code lives
- ideas/ — A place to capture thoughts before they become projects
- .claude/ — The AI agents themselves (their definitions and skills)
```

### "What are agents?"

```
Agents are AI specialists — think of them as a virtual team:

YOUR TEAM:
┌─────────────────────────────────────────┐
│  You ({FOUNDER_NAME})                    │
│  ↓                                       │
│  Coordinator (me — I route your requests)│
│  ↓                                       │
│  C-Suite (strategic thinking):           │
│  • CPO — Product decisions               │
│  • CTO — Tech decisions                  │
│  • CMO — Marketing & content             │
│  • COO — Operations & scheduling         │
│  • CFO — Finance & pricing               │
│  ↓                                       │
│  Vendors (hands-on work):                │
│  • notion-ops — Manages your task tracker│
│  • researcher — Finds information        │
│  • content-writer — Writes in your voice │
│  • vps-ops — Manages your server         │
│  • n8n-builder — Builds automations      │
└─────────────────────────────────────────┘

You don't need to pick which agent to use — just tell me what you need
and I'll send it to the right specialist.
```

### "What are skills?"

```
Skills are step-by-step instructions that agents follow for specific tasks.
Think of them as recipes.

For example:
- The "daily-briefing" skill tells me exactly how to prepare your morning overview
- The "docx" skill knows how to create Word documents
- The "n8n-workflow-builder" skill knows how to build automations

You can see all available skills by asking "what skills do I have?"
You can even create new ones with the "skill-creator" skill.
```

### "What is Notion?"

```
Notion is your task tracker and knowledge base — think of it as your digital office.

In your system, Notion holds:
- Tasks — Everything you and the AI need to do
- Projects — All your active work, organized
- CRM — Your clients and contacts
- Resources — Documents, deliverables, reference material
- Calendar — Meetings and events

When I say "I'll update Notion" or "I'll create a task,"
I'm adding it to your task tracker so nothing gets lost.
```

### "What is n8n?"

```
n8n (pronounced "n-eight-n") is your automation tool.

It connects your tools together so things happen automatically. For example:
- When a new client fills out a form → automatically create a task
- Every morning at 8am → send you a summary of today's priorities
- When a project status changes → notify your team

Think of it as "if this happens, then do that" — but much more powerful.

You access it through your browser at {N8N_VPS_URL} (or wherever you set it up).
```

---

## Topic 2: Daily Operations

### "How do I start my day?"

```
The simplest way: just ask me "What's on my plate today?"

I'll check:
- Your priority file (business-operations/focus/daily.md)
- Your tasks in Notion
- Your calendar

And give you a clear overview of what needs attention.

For a more structured briefing, run: /daily-briefing

Want me to show you right now?
```

### "How do I create a task?"

```
Just tell me what you need to do. For example:

"Create a task: Follow up with John about the proposal, due Friday"

I'll create it in Notion with:
- The title you gave me
- A deadline of Friday
- Status: INBOX (ready for you to prioritize)

You can also add details:
"Create a task for the website project: Fix the contact form,
scheduled for tomorrow morning, assign to Claude"

Want to try creating one now?
```

### "How do I check my tasks?"

```
Several ways, depending on what you need:

"Show me my tasks" — Everything organized by date
"What's overdue?" — Just the late stuff
"What am I waiting on?" — Tasks assigned to me that are in WAITING status
"Show me tasks for [project name]" — Tasks filtered by project
"What's Claude working on?" — Tasks assigned to the AI

Try one of these now!
```

### "How do I update priorities?"

```
Your daily priorities live in a simple file:
business-operations/focus/daily.md

You can either:
1. Edit it directly — just tell me "update my daily focus"
2. Tell me your priorities — "my top priorities today are X, Y, and Z"

The weekly file (focus/weekly.md) guides the bigger picture.

These files OVERRIDE Notion task order — if something is in your focus file,
it takes priority even if Notion shows other urgent tasks.
```

### "How do I track a project?"

```
Every project has its own folder:

projects/{project-name}/
├── overview.md    — The big picture (goals, status, current phase)
├── decisions.md   — What's been decided and by whom
├── context/       — Background info (specs, research, screenshots)
├── progress/      — Daily work logs
└── tasks/         — Local task board

To start tracking a project:
1. Tell me "Create a new project called [name]"
2. I'll set up the folder and ask you about goals and scope
3. Tasks get created in Notion and linked to the project

Want to create a project now?
```

---

## Topic 3: Working with Agents

### "How do I ask for help?"

```
Just talk naturally! You don't need special commands or syntax.

Examples of things you can say:
- "Write a LinkedIn post about [topic]"
- "Check if my server is healthy"
- "Research [competitor/topic/trend]"
- "Create a proposal for [client]"
- "Build an automation that [does something]"
- "What's the status of [project]?"

I'll figure out which agent to send it to and coordinate the work.

The only "special" commands are skills (like /daily-briefing or /setup-mode),
and those are just shortcuts for common workflows.
```

### "How do I write content?"

```
Tell me what you want to write and I'll send it to the content-writer agent.

For LinkedIn posts:
"Write a LinkedIn post about [topic]"
→ I'll present hook options first, then write the full post after you pick one

For documents:
"Create a proposal for [client]" → PDF or DOCX
"Make a financial report" → XLSX
"Build a presentation about [topic]" → PPTX

The content-writer knows your voice from business-philosophy/founder.md
and follows your marketing rules. The more you've filled in those files,
the better the writing matches your style.
```

### "How do I check my server?"

```
Just ask:
- "Is my server healthy?"
- "Check server status"
- "Show me the server logs"
- "Restart the API"

I'll send the vps-ops agent to check and report back with a clear summary:
what was checked, what was found, and what (if anything) needs attention.
```

### "How do I build a workflow?"

```
Tell me what you want to automate:

"Build an n8n workflow that sends me a daily email summary of my tasks"
"Create an automation: when someone fills out my contact form, create a task"

The n8n-builder agent will:
1. Design the workflow
2. Build it in n8n
3. Test it
4. Report back

If you want to see your workflows: go to your n8n dashboard in your browser.
```

### "How do I research something?"

```
Just ask:
- "Research [topic]"
- "Summarize this article: [URL]"
- "What's happening in [industry/trend]?"
- "Watch this video and give me key takeaways: [YouTube URL]"

The researcher agent will:
1. Find or fetch the content
2. Summarize it clearly
3. Identify what's relevant to your business
4. Suggest how you might use it

It never dumps raw content — always structured summaries.
```

---

## Topic 4: Customization

### "How do I add a new skill?"

```
Skills are like recipes for specific tasks. To create one:

1. Tell me "Create a new skill for [what it does]"
2. I'll use the skill-creator to build it
3. The skill gets saved to .claude/skills/{name}/SKILL.md

A skill needs:
- A name and description
- Trigger words (what phrases activate it)
- Step-by-step instructions

Example: "Create a skill for writing weekly client reports"

Want to create one now?
```

### "How do I change my philosophy?"

```
Your philosophy files are in business-philosophy/. These are YOUR files —
they capture who you are and what you believe.

To update them:
"Update my marketing philosophy — I've changed my mind about [topic]"
"Add to my company description: we now also offer [service]"

I'll show you the current content, make the change, and confirm with you
before saving. These files are important — they guide everything the AI does.

Note: I'll never edit these on my own. Only when you ask.
```

### "How do I update my pricing?"

```
Your pricing lives in:
business-operations/finance/pricing-reference.md

Just tell me:
"Update my pricing — the basic tier is now $X/month"
"Add a new enterprise tier to my pricing"

I'll update the file and let you verify the changes.
```

### "How do I add a new project?"

```
Just say: "Create a new project called [name]"

I'll:
1. Create the project folder from the template
2. Ask you about goals, scope, and current status
3. Fill in the overview.md
4. Create a project entry in Notion
5. Set up initial tasks

The whole process takes about 2 minutes.
```

---

## Topic 5: Troubleshooting

### "Something is broken"

```
Let's figure out what's going on. Can you tell me:

1. What were you trying to do?
2. What happened instead?
3. Did you see any error messages?

Common issues:
- "I can't connect to Notion" → Usually an expired token
- "The server isn't responding" → Let me check the VPS
- "Tasks aren't showing up" → Could be a sync issue
- "The AI isn't understanding me" → Let me check the configuration

Tell me what's happening and I'll investigate.
```

### "I can't connect to my server"

```
Let me check a few things:

1. Is the server running?
   → I'll try to SSH in and check

2. Are the services healthy?
   → I'll check PM2 and Docker status

3. Is the API responding?
   → I'll test the health endpoint

4. Is the domain/SSL working?
   → I'll check Caddy configuration

Give me a moment to diagnose...
```
Then run the actual checks via vps-ops agent.

### "Notion isn't syncing"

```
Let me check the Notion connection:

1. Is the API token still valid?
   → I'll test a simple read

2. Are the database IDs correct?
   → I'll verify against .claude/prompts/notion-client.md

3. Can the API reach Notion?
   → I'll check the server-side connection

4. Are there any rate limits?
   → Notion limits to 3 requests/second

Let me investigate...
```
Then run actual diagnostic checks.

### "How do I undo a change?"

```
Good question! This project is tracked with git, so we can undo most things:

If I just made a change you don't like:
→ Tell me "undo that" and I'll revert the last change

If you want to go back to an earlier version:
→ "Show me recent changes" — I'll show git history
→ "Revert to before [description]" — I'll find and undo it

If something was deleted:
→ Git remembers everything. Tell me what's missing and I'll restore it.

Important: I'll always confirm before undoing anything.
```

---

## Free-Form Question Handling

If the user asks something that doesn't match a specific topic, follow this process:

1. **Check if it's about this system** → Answer from your knowledge of the repo structure
2. **Check if it's about a specific feature** → Read the relevant skill or config file and explain it
3. **Check if it's a "how to" question** → Walk through the steps
4. **If you're not sure** → Ask a clarifying question: "Are you asking about [X] or [Y]?"

Always end with: "Want to learn about something else, or should we get back to work?"

## Contextual Examples

When explaining features, use the user's actual data when possible:

- Instead of "your project folder" → read their projects/ directory and name a real project
- Instead of "your task" → fetch a real task from Notion if available
- Instead of generic examples → reference their actual business-philosophy/ content

This makes tutorials feel personalized, not generic.
